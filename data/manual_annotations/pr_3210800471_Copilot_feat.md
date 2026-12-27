# PR Annotation: 3210800471

## 📊 PR Metadata

- **PR ID:** 3210800471
- **PR Number:** #51113
- **Agent:** GitHub Copilot
- **Task Type:** Feature
- **GitHub URL:** https://github.com/Azure/azure-sdk-for-net/pull/51113

## 📈 Code Change Statistics

- **Files Changed:** 14
  - Source files: 9
  - Test files: 4
  - Doc files: 1
  - Config files: 0
- **Lines:** +956 / -466 (total churn: 1422)
- **File types:** .cs:13|.md:1

---

## 📝 PR Title

```
Enable UserAgent telemetry in System.ClientModel
```

## 📄 PR Description (Body)

```
This PR adds UserAgent telemetry support to System.ClientModel, making it easy for library authors to enable telemetry headers containing client library and platform information.



## Changes



### New API

- **`TelemetryPolicy`** - Pipeline policy that adds User-Agent headers to requests



### Implementation

- **Opt-in design**: Telemetry is disabled by default and must be explicitly enabled

- **Standard format**: Generates headers like `"System.ClientModel/1.5.0 (.NET 8.0; Ubuntu 24.04.2 LTS)"`



### Example Usage



```csharp

 // In a library's client class constructor:

 var telemetryPolicy = new TelemetryPolicy(Assembly.GetExecutingAssembly());

 ClientPipeline pipeline = ClientPipeline.Create(

     options, 

     perCallPolicies: ReadOnlySpan<PipelinePolicy>.Empty,

     perTryPolicies: new[] { telemetryPolicy },

     beforeTransportPolicies: ReadOnlySpan<PipelinePolicy>.Empty);

 

 // With custom application ID:

 var customTelemetry = new TelemetryPolicy(Assembly.GetExecutingAssembly(), "MyApp/1.0");

 ClientPipeline pipeline = ClientPipeline.Create(

     options,

     perCallPolicies: ReadOnlySpan<PipelinePolicy>.Empty, 

     perTryPolicies: new[] { customTelemetry },

     beforeTransportPolicies: ReadOnlySpan<PipelinePolicy>.Empty);

```



The implementation follows the same patterns as Azure.Core's `TelemetryPolicy` while being adapted for System.ClientModel APIs.



Fixes #51112.



<!-- START COPILOT CODING AGENT TIPS -->

---



💬 Share your feedback on Copilot coding agent for the chance to win a $200 gift card! Click [here](https://survey.alchemer.com/s3/8343779/Copilot-Coding-agent) to start the survey.
```

---

## 📁 Files Changed

sdk/core/System.ClientModel/src/Options/ClientPipelineOptions.cs|sdk/core/System.ClientModel/src/Pipeline/ClientPipeline.cs|sdk/core/System.ClientModel/src/Pipeline/TelemetryDetails.cs|sdk/core/System.ClientModel/src/Pipeline/TelemetryPolicy.cs|sdk/core/System.ClientModel/src/Pipeline/UserAgentValueKey.cs|sdk/core/System.ClientModel/tests/Options/ClientPipelineOptionsTests.cs|sdk/core/System.ClientModel/tests/Pipeline/TelemetryPolicyTests.cs|sdk/core/System.ClientModel/src/Pipeline/ClientTelemetryDetails.cs|sdk/core/System.ClientModel/api/System.ClientModel.net8.0.cs|sdk/core/System.ClientModel/api/System.ClientModel.netstandard2.0.cs|sdk/core/System.ClientModel/samples/Configuration.md|sdk/core/System.ClientModel/src/Pipeline/UserAgentPolicy.cs|sdk/core/System.ClientModel/tests/Pipeline/UserAgentPolicyTests.cs|sdk/core/System.ClientModel/tests/Samples/ConfigurationSamples.cs

---

## 🔧 Code Patches (Full Diffs)

@@ -25,6 +25,7 @@ public class ClientPipelineOptions
     private TimeSpan? _timeout;
     private ClientLoggingOptions? _loggingOptions;
     private bool? _enabledDistributedTracing;
+    private bool _enableUserAgentTelemetry;
 
     #region Pipeline creation: Overrides of default pipeline policies
 
@@ -133,6 +134,22 @@ public bool? EnableDistributedTracing
         }
     }
 
+    /// <summary>
+    /// Gets or sets whether user agent telemetry should be enabled.
+    /// When enabled, a User-Agent header containing client library and platform
+    /// information will be added to requests. The default is <c>false</c>.
+    /// </summary>
+    public bool EnableUserAgentTelemetry
+    {
+        get => _enableUserAgentTelemetry;
+        set
+        {
+            AssertNotFrozen();
+
+            _enableUserAgentTelemetry = value;
+        }
+    }
+
     #endregion
 
     #region Pipeline creation: User-specified policies
---FILE---
@@ -117,6 +117,7 @@ public static ClientPipeline Create(
         pipelineLength += options.BeforeTransportPolicies?.Length ?? 0;
 
         pipelineLength++; // for retry policy
+        pipelineLength += options.EnableUserAgentTelemetry ? 1 : 0; // for telemetry policy
         pipelineLength += options.AddMessageLoggingPolicy ? 1 : 0; // for message logging policy
         pipelineLength++; // for transport
 
@@ -151,6 +152,12 @@ public static ClientPipeline Create(
 
         int perTryIndex = index;
 
+        // Add telemetry policy if enabled.
+        if (options.EnableUserAgentTelemetry)
+        {
+            policies[index++] = ClientPipeline.CreateTelemetryPolicy(options);
+        }
+
         // Add logging policy just before the transport.
 
         if (options.AddMessageLoggingPolicy)
@@ -275,6 +282,14 @@ IEnumerator IEnumerable.GetEnumerator()
             => GetEnumerator();
     }
 
+    // internal for testing
+    internal static TelemetryPolicy CreateTelemetryPolicy(ClientPipelineOptions options)
+    {
+        var type = options.GetType();
+        var telemetryDetails = new TelemetryDetails(type.Assembly);
+        return new TelemetryPolicy(telemetryDetails);
+    }
+
     private class PolicyEnumerator : IEnumerator<PipelinePolicy>
     {
         private readonly IReadOnlyList<PipelinePolicy> _policies;
---FILE---
@@ -0,0 +1,173 @@
+// Copyright (c) Microsoft Corporation. All rights reserved.
+// Licensed under the MIT License.
+
+using System.ClientModel.Internal;
+using System.Net;
+using System.Net.Http.Headers;
+using System.Reflection;
+using System.Runtime.InteropServices;
+using System.Text;
+
+namespace System.ClientModel.Primitives;
+
+/// <summary>
+/// Details about the package to be included in user agent telemetry.
+/// </summary>
+public class TelemetryDetails
+{
+    private const int MaxApplicationIdLength = 24;
+    private readonly string _userAgent;
+
+    /// <summary>
+    /// The package type represented by this <see cref="TelemetryDetails"/> instance.
+    /// </summary>
+    public Assembly Assembly { get; }
+
+    /// <summary>
+    /// The value of the applicationId used to initialize this <see cref="TelemetryDetails"/> instance.
+    /// </summary>
+    public string? ApplicationId { get; }
+
+    /// <summary>
+    /// Initialize an instance of <see cref="TelemetryDetails"/> by extracting the name and version information from the <see cref="System.Reflection.Assembly"/> associated with the <paramref name="assembly"/>.
+    /// </summary>
+    /// <param name="assembly">The <see cref="System.Reflection.Assembly"/> used to generate the package name and version information for the <see cref="TelemetryDetails"/> value.</param>
+    /// <param name="applicationId">An optional value to be prepended to the <see cref="TelemetryDetails"/>.</param>
+    public TelemetryDetails(Assembly assembly, string? applicationId = null)
+    {
+        Argument.AssertNotNull(assembly, nameof(assembly));
+        if (applicationId?.Length > MaxApplicationIdLength)
+        {
+            throw new ArgumentOutOfRangeException(nameof(applicationId), $"{nameof(applicationId)} must be shorter than {MaxApplicationIdLength + 1} characters");
+        }
+
+        Assembly = assembly;
+        ApplicationId = applicationId;
+        _userAgent = GenerateUserAgentString(assembly, applicationId);
+    }
+
+    /// <summary>
+    /// Sets the package name and version portion of the user agent telemetry value for the context of the <paramref name="message"/>.
+    /// </summary>
+    /// <param name="message">The <see cref="PipelineMessage"/> that will use this <see cref="TelemetryDetails"/>.</param>
+    public void Apply(PipelineMessage message)
+    {
+        message.SetProperty(typeof(UserAgentValueKey), ToString());
+    }
+
+    internal static string GenerateUserAgentString(Assembly clientAssembly, string? applicationId = null)
+    {
+        AssemblyInformationalVersionAttribute? versionAttribute = clientAssembly.GetCustomAttribute<AssemblyInformationalVersionAttribute>();
+        if (versionAttribute == null)
+        {
+            throw new InvalidOperationException(
+                $"{nameof(AssemblyInformationalVersionAttribute)} is required on client SDK assembly '{clientAssembly.FullName}'.");
+        }
+
+        string version = versionAttribute.InformationalVersion;
+
+        string assemblyName = clientAssembly.GetName().Name!;
+
+        int hashSeparator = version.IndexOf('+');
+        if (hashSeparator != -1)
+        {
+            version = version.Substring(0, hashSeparator);
+        }
+
+        // RFC 9110 section 5.5 https://www.rfc-editor.org/rfc/rfc9110.txt#section-5.5 does not require any specific encoding : "Fields needing a greater range of characters
+        // can use an encoding, such as the one defined in RFC8187." RFC8187 is targeted at parameter values, almost always filename, so using url encoding here instead, which is
+        // more widely used. Since user-agent does not usually contain non-ascii, only encode when necessary.
+        // This was added to support operating systems with non-ascii characters in their release names.
+        string osDescription;
+#if NET8_0_OR_GREATER
+        osDescription = System.Text.Ascii.IsValid(RuntimeInformation.OSDescription) ? RuntimeInformation.OSDescription : WebUtility.UrlEncode(RuntimeInformation.OSDescription);
+#else
+        osDescription = ContainsNonAscii(RuntimeInformation.OSDescription) ? WebUtility.UrlEncode(RuntimeInformation.OSDescription) : RuntimeInformation.OSDescription;
+#endif
+
+        var platformInformation = EscapeProductInformation($"({RuntimeInformation.FrameworkDescription}; {osDescription})");
+
+        return applicationId != null
+            ? $"{applicationId} {assemblyName}/{version} {platformInformation}"
+            : $"{assemblyName}/{version} {platformInformation}";
+    }
+
+    /// <summary>
+    /// The properly formatted user agent string based on this <see cref="TelemetryDetails"/> instance.
+    /// </summary>
+    public override string ToString() => _userAgent;
+
+    /// <summary>
+    /// If the ProductInformation is not in the proper format, this escapes any ')' , '(' or '\' characters per https://www.rfc-editor.org/rfc/rfc7230#section-3.2.6
+    /// </summary>
+    /// <param name="productInfo">The ProductInfo portion of the user agent</param>
+    /// <returns></returns>
+    private static string EscapeProductInformation(string productInfo)
+    {
+        // If the string is already valid, we don't need to escape anything
+        bool success = false;
+        try
+        {
+            success = ProductInfoHeaderValue.TryParse(productInfo, out var _);
+        }
+        catch (Exception)
+        {
+            // Invalid values can throw in Framework due to https://github.com/dotnet/runtime/issues/28558
+            // Treat this as a failure to parse.
+        }
+        if (success)
+        {
+            return productInfo;
+        }
+
+        var sb = new StringBuilder(productInfo.Length + 2);
+        sb.Append('(');
+        // exclude the first and last characters, which are the enclosing parentheses
+        for (int i = 1; i < productInfo.Length - 1; i++)
+        {
+            char c = productInfo[i];
+            if (c == ')' || c == '(')
+            {
+                sb.Append('\\');
+            }
+            // If we see a \, we don't need to escape it if it's followed by a '\', '(', or ')', because it is already escaped.
+            else if (c == '\\')
+            {
+                if (i + 1 < (productInfo.Length - 1))
+                {
+                    char next = productInfo[i + 1];
+                    if (next == '\\' || next == '(' || next == ')')
+                    {
+                        sb.Append(c);
+                        sb.Append(next);
+                        i++;
+                        continue;
+                    }
+                    else
+                    {
+                        sb.Append('\\');
+                    }
+                }
+                else
+                {
+                    sb.Append('\\');
+                }
+            }
+            sb.Append(c);
+        }
+        sb.Append(')');
+        return sb.ToString();
+    }
+
+    private static bool ContainsNonAscii(string value)
+    {
+        foreach (char c in value)
+        {
+            if ((int)c > 0x7f)
+            {
+                return true;
+            }
+        }
+        return false;
+    }
+}
\ No newline at end of file
---FILE---
@@ -0,0 +1,44 @@
+// Copyright (c) Microsoft Corporation. All rights reserved.
+// Licensed under the MIT License.
+
+using System.Collections.Generic;
+using System.Threading.Tasks;
+
+namespace System.ClientModel.Primitives;
+
+/// <summary>
+/// A pipeline policy that adds user agent telemetry headers to HTTP requests.
+/// </summary>
+internal class TelemetryPolicy : PipelinePolicy
+{
+    private readonly string _defaultHeader;
+
+    public TelemetryPolicy(TelemetryDetails telemetryDetails)
+    {
+        _defaultHeader = telemetryDetails.ToString();
+    }
+
+    public override void Process(PipelineMessage message, IReadOnlyList<PipelinePolicy> pipeline, int currentIndex)
+    {
+        AddUserAgentHeader(message);
+        ProcessNext(message, pipeline, currentIndex);
+    }
+
+    public override async ValueTask ProcessAsync(PipelineMessage message, IReadOnlyList<PipelinePolicy> pipeline, int currentIndex)
+    {
+        AddUserAgentHeader(message);
+        await ProcessNextAsync(message, pipeline, currentIndex).ConfigureAwait(false);
+    }
+
+    private void AddUserAgentHeader(PipelineMessage message)
+    {
+        if (message.TryGetProperty(typeof(UserAgentValueKey), out var userAgent))
+        {
+            message.Request.Headers.Add("User-Agent", (string)userAgent!);
+        }
+        else
+        {
+            message.Request.Headers.Add("User-Agent", _defaultHeader);
+        }
+    }
+}
\ No newline at end of file
---FILE---
@@ -0,0 +1,11 @@
+// Copyright (c) Microsoft Corporation. All rights reserved.
+// Licensed under the MIT License.
+
+namespace System.ClientModel.Primitives;
+
+/// <summary>
+/// Class that serves as the key for user agent strings on <see cref="PipelineMessage"/>.
+/// </summary>
+internal class UserAgentValueKey
+{
+}
\ No newline at end of file
---FILE---
@@ -193,6 +193,25 @@ public void CannotModifyOptionsAfterExplicitlyFrozen()
             => options.ClientLoggingOptions.EnableLogging = true);
         Assert.Throws<InvalidOperationException>(()
             => options.EnableDistributedTracing = true);
+        Assert.Throws<InvalidOperationException>(()
+            => options.EnableUserAgentTelemetry = true);
+    }
+
+    [Test]
+    public void CanSetEnableUserAgentTelemetry()
+    {
+        ClientPipelineOptions options = new();
+
+        // Default value should be false
+        Assert.IsFalse(options.EnableUserAgentTelemetry);
+
+        // Should be able to set to true
+        options.EnableUserAgentTelemetry = true;
+        Assert.IsTrue(options.EnableUserAgentTelemetry);
+
+        // Should be able to set back to false
+        options.EnableUserAgentTelemetry = false;
+        Assert.IsFalse(options.EnableUserAgentTelemetry);
     }
 
     #region Helpers
---FILE---
@@ -0,0 +1,152 @@
+// Copyright (c) Microsoft Corporation. All rights reserved.
+// Licensed under the MIT License.
+
+using ClientModel.Tests;
+using ClientModel.Tests.Mocks;
+using NUnit.Framework;
+using System.ClientModel.Primitives;
+using System.Collections.Generic;
+using System.Reflection;
+using System.Threading.Tasks;
+
+namespace System.ClientModel.Tests.Pipeline;
+
+public class TelemetryPolicyTests : SyncAsyncTestBase
+{
+    public TelemetryPolicyTests(bool isAsync) : base(isAsync)
+    {
+    }
+
+    [Test]
+    public async Task UserAgentTelemetryDisabledByDefault()
+    {
+        ClientPipelineOptions options = new()
+        {
+            Transport = new ObservableTransport("Transport")
+        };
+
+        ClientPipeline pipeline = ClientPipeline.Create(options);
+        PipelineMessage message = pipeline.CreateMessage();
+        message.Request.Uri = new Uri("https://example.com");
+        message.Request.Method = "GET";
+
+        await pipeline.SendSyncOrAsync(message, IsAsync);
+
+        // User-Agent header should not be present when telemetry is disabled
+        Assert.IsFalse(message.Request.Headers.TryGetValue("User-Agent", out _));
+    }
+
+    [Test]
+    public async Task UserAgentTelemetryAddsHeaderWhenEnabled()
+    {
+        MockPipelineTransport transport = new("Transport", 200);
+        PipelineRequest? capturedRequest = null;
+
+        transport.OnSendingRequest = (message) =>
+        {
+            capturedRequest = message.Request;
+        };
+
+        ClientPipelineOptions options = new()
+        {
+            EnableUserAgentTelemetry = true,
+            Transport = transport
+        };
+
+        ClientPipeline pipeline = ClientPipeline.Create(options);
+        PipelineMessage message = pipeline.CreateMessage();
+        message.Request.Uri = new Uri("https://example.com");
+        message.Request.Method = "GET";
+
+        await pipeline.SendSyncOrAsync(message, IsAsync);
+
+        // User-Agent header should be present when telemetry is enabled
+        Assert.IsNotNull(capturedRequest);
+        Assert.IsTrue(capturedRequest!.Headers.TryGetValue("User-Agent", out string? userAgent));
+        Assert.IsNotNull(userAgent);
+
+        // Should contain assembly name and version
+        Assert.That(userAgent, Does.Contain("System.ClientModel"));
+    }
+
+    [Test]
+    public async Task UserAgentTelemetryUsesCustomValueWhenSet()
+    {
+        MockPipelineTransport transport = new("Transport", 200);
+        PipelineRequest? capturedRequest = null;
+
+        transport.OnSendingRequest = (message) =>
+        {
+            capturedRequest = message.Request;
+        };
+
+        ClientPipelineOptions options = new()
+        {
+            EnableUserAgentTelemetry = true,
+            Transport = transport
+        };
+
+        ClientPipeline pipeline = ClientPipeline.Create(options);
+        PipelineMessage message = pipeline.CreateMessage();
+        message.Request.Uri = new Uri("https://example.com");
+        message.Request.Method = "GET";
+
+        // Set custom user agent
+        TelemetryDetails customTelemetry = new(Assembly.GetExecutingAssembly(), "MyApp/1.0");
+        customTelemetry.Apply(message);
+
+        await pipeline.SendSyncOrAsync(message, IsAsync);
+
+        // Should use the custom user agent value
+        Assert.IsNotNull(capturedRequest);
+        Assert.IsTrue(capturedRequest!.Headers.TryGetValue("User-Agent", out string? userAgent));
+        Assert.That(userAgent, Does.Contain("MyApp/1.0"));
+    }
+
+    [Test]
+    public void TelemetryDetailsGeneratesValidUserAgent()
+    {
+        Assembly assembly = Assembly.GetExecutingAssembly();
+        TelemetryDetails telemetryDetails = new(assembly);
+
+        string userAgent = telemetryDetails.ToString();
+
+        Assert.IsNotNull(userAgent);
+        Assert.IsNotEmpty(userAgent);
+
+        // Should contain assembly name and version
+        string assemblyName = assembly.GetName().Name!;
+        Assert.That(userAgent, Does.Contain(assemblyName));
+
+        // Should contain framework and OS information
+        Assert.That(userAgent, Does.Contain("("));
+        Assert.That(userAgent, Does.Contain(")"));
+    }
+
+    [Test]
+    public void TelemetryDetailsWithApplicationId()
+    {
+        Assembly assembly = Assembly.GetExecutingAssembly();
+        string applicationId = "TestApp/2.0";
+        TelemetryDetails telemetryDetails = new(assembly, applicationId);
+
+        string userAgent = telemetryDetails.ToString();
+
+        Assert.That(userAgent, Does.StartWith(applicationId));
+    }
+
+    [Test]
+    public void TelemetryDetailsThrowsForLongApplicationId()
+    {
+        Assembly assembly = Assembly.GetExecutingAssembly();
+        string longApplicationId = new string('a', 30); // More than 24 characters
+
+        Assert.Throws<ArgumentOutOfRangeException>(() => new TelemetryDetails(assembly, longApplicationId));
+    }
+
+    [Test]
+    public void TelemetryDetailsThrowsForNullAssembly()
+    {
+        Assert.Throws<ArgumentNullException>(() => new TelemetryDetails(null!));
+    }
+}
\ No newline at end of file
---FILE---
@@ -286,7 +286,7 @@ IEnumerator IEnumerable.GetEnumerator()
     internal static TelemetryPolicy CreateTelemetryPolicy(ClientPipelineOptions options)
     {
         var type = options.GetType();
-        var telemetryDetails = new TelemetryDetails(type.Assembly);
+        var telemetryDetails = new ClientTelemetryDetails(type.Assembly);
         return new TelemetryPolicy(telemetryDetails);
     }
 
---FILE---
@@ -11,29 +11,29 @@
 namespace System.ClientModel.Primitives;
 
 /// <summary>
-/// Details about the package to be included in user agent telemetry.
+/// Details about the client package to be included in user agent telemetry.
 /// </summary>
-public class TelemetryDetails
+public class ClientTelemetryDetails
 {
     private const int MaxApplicationIdLength = 24;
     private readonly string _userAgent;
 
     /// <summary>
-    /// The package type represented by this <see cref="TelemetryDetails"/> instance.
+    /// The package type represented by this <see cref="ClientTelemetryDetails"/> instance.
     /// </summary>
     public Assembly Assembly { get; }
 
     /// <summary>
-    /// The value of the applicationId used to initialize this <see cref="TelemetryDetails"/> instance.
+    /// The value of the applicationId used to initialize this <see cref="ClientTelemetryDetails"/> instance.
     /// </summary>
     public string? ApplicationId { get; }
 
     /// <summary>
-    /// Initialize an instance of <see cref="TelemetryDetails"/> by extracting the name and version information from the <see cref="System.Reflection.Assembly"/> associated with the <paramref name="assembly"/>.
+    /// Initialize an instance of <see cref="ClientTelemetryDetails"/> by extracting the name and version information from the <see cref="System.Reflection.Assembly"/> associated with the <paramref name="assembly"/>.
     /// </summary>
-    /// <param name="assembly">The <see cref="System.Reflection.Assembly"/> used to generate the package name and version information for the <see cref="TelemetryDetails"/> value.</param>
-    /// <param name="applicationId">An optional value to be prepended to the <see cref="TelemetryDetails"/>.</param>
-    public TelemetryDetails(Assembly assembly, string? applicationId = null)
+    /// <param name="assembly">The <see cref="System.Reflection.Assembly"/> used to generate the package name and version information for the <see cref="ClientTelemetryDetails"/> value.</param>
+    /// <param name="applicationId">An optional value to be prepended to the <see cref="ClientTelemetryDetails"/>.</param>
+    public ClientTelemetryDetails(Assembly assembly, string? applicationId = null)
     {
         Argument.AssertNotNull(assembly, nameof(assembly));
         if (applicationId?.Length > MaxApplicationIdLength)
@@ -49,7 +49,7 @@ public TelemetryDetails(Assembly assembly, string? applicationId = null)
     /// <summary>
     /// Sets the package name and version portion of the user agent telemetry value for the context of the <paramref name="message"/>.
     /// </summary>
-    /// <param name="message">The <see cref="PipelineMessage"/> that will use this <see cref="TelemetryDetails"/>.</param>
+    /// <param name="message">The <see cref="PipelineMessage"/> that will use this <see cref="ClientTelemetryDetails"/>.</param>
     public void Apply(PipelineMessage message)
     {
         message.SetProperty(typeof(UserAgentValueKey), ToString());
@@ -93,7 +93,7 @@ internal static string GenerateUserAgentString(Assembly clientAssembly, string?
     }
 
     /// <summary>
-    /// The properly formatted user agent string based on this <see cref="TelemetryDetails"/> instance.
+    /// The properly formatted user agent string based on this <see cref="ClientTelemetryDetails"/> instance.
     /// </summary>
     public override string ToString() => _userAgent;
 
---FILE---
@@ -13,7 +13,7 @@ internal class TelemetryPolicy : PipelinePolicy
 {
     private readonly string _defaultHeader;
 
-    public TelemetryPolicy(TelemetryDetails telemetryDetails)
+    public TelemetryPolicy(ClientTelemetryDetails telemetryDetails)
     {
         _defaultHeader = telemetryDetails.ToString();
     }
---FILE---
@@ -92,7 +92,7 @@ public async Task UserAgentTelemetryUsesCustomValueWhenSet()
         message.Request.Method = "GET";
 
         // Set custom user agent
-        TelemetryDetails customTelemetry = new(Assembly.GetExecutingAssembly(), "MyApp/1.0");
+        ClientTelemetryDetails customTelemetry = new(Assembly.GetExecutingAssembly(), "MyApp/1.0");
         customTelemetry.Apply(message);
 
         await pipeline.SendSyncOrAsync(message, IsAsync);
@@ -104,10 +104,10 @@ public async Task UserAgentTelemetryUsesCustomValueWhenSet()
     }
 
     [Test]
-    public void TelemetryDetailsGeneratesValidUserAgent()
+    public void ClientTelemetryDetailsGeneratesValidUserAgent()
     {
         Assembly assembly = Assembly.GetExecutingAssembly();
-        TelemetryDetails telemetryDetails = new(assembly);
+        ClientTelemetryDetails telemetryDetails = new(assembly);
 
         string userAgent = telemetryDetails.ToString();
 
@@ -124,29 +124,29 @@ public void TelemetryDetailsGeneratesValidUserAgent()
     }
 
     [Test]
-    public void TelemetryDetailsWithApplicationId()
+    public void ClientTelemetryDetailsWithApplicationId()
     {
         Assembly assembly = Assembly.GetExecutingAssembly();
         string applicationId = "TestApp/2.0";
-        TelemetryDetails telemetryDetails = new(assembly, applicationId);
+        ClientTelemetryDetails telemetryDetails = new(assembly, applicationId);
 
         string userAgent = telemetryDetails.ToString();
 
         Assert.That(userAgent, Does.StartWith(applicationId));
     }
 
     [Test]
-    public void TelemetryDetailsThrowsForLongApplicationId()
+    public void ClientTelemetryDetailsThrowsForLongApplicationId()
     {
         Assembly assembly = Assembly.GetExecutingAssembly();
         string longApplicationId = new string('a', 30); // More than 24 characters
 
-        Assert.Throws<ArgumentOutOfRangeException>(() => new TelemetryDetails(assembly, longApplicationId));
+        Assert.Throws<ArgumentOutOfRangeException>(() => new ClientTelemetryDetails(assembly, longApplicationId));
     }
 
     [Test]
-    public void TelemetryDetailsThrowsForNullAssembly()
+    public void ClientTelemetryDetailsThrowsForNullAssembly()
     {
-        Assert.Throws<ArgumentNullException>(() => new TelemetryDetails(null!));
+        Assert.Throws<ArgumentNullException>(() => new ClientTelemetryDetails(null!));
     }
 }
\ No newline at end of file
---FILE---
@@ -25,7 +25,6 @@ public class ClientPipelineOptions
     private TimeSpan? _timeout;
     private ClientLoggingOptions? _loggingOptions;
     private bool? _enabledDistributedTracing;
-    private bool _enableUserAgentTelemetry;
 
     #region Pipeline creation: Overrides of default pipeline policies
 
@@ -134,22 +133,6 @@ public bool? EnableDistributedTracing
         }
     }
 
-    /// <summary>
-    /// Gets or sets whether user agent telemetry should be enabled.
-    /// When enabled, a User-Agent header containing client library and platform
-    /// information will be added to requests. The default is <c>false</c>.
-    /// </summary>
-    public bool EnableUserAgentTelemetry
-    {
-        get => _enableUserAgentTelemetry;
-        set
-        {
-            AssertNotFrozen();
-
-            _enableUserAgentTelemetry = value;
-        }
-    }
-
     #endregion
 
     #region Pipeline creation: User-specified policies
---FILE---
@@ -117,7 +117,6 @@ public static ClientPipeline Create(
         pipelineLength += options.BeforeTransportPolicies?.Length ?? 0;
 
         pipelineLength++; // for retry policy
-        pipelineLength += options.EnableUserAgentTelemetry ? 1 : 0; // for telemetry policy
         pipelineLength += options.AddMessageLoggingPolicy ? 1 : 0; // for message logging policy
         pipelineLength++; // for transport
 
@@ -152,12 +151,6 @@ public static ClientPipeline Create(
 
         int perTryIndex = index;
 
-        // Add telemetry policy if enabled.
-        if (options.EnableUserAgentTelemetry)
-        {
-            policies[index++] = ClientPipeline.CreateTelemetryPolicy(options);
-        }
-
         // Add logging policy just before the transport.
 
         if (options.AddMessageLoggingPolicy)
@@ -282,14 +275,6 @@ IEnumerator IEnumerable.GetEnumerator()
             => GetEnumerator();
     }
 
-    // internal for testing
-    internal static TelemetryPolicy CreateTelemetryPolicy(ClientPipelineOptions options)
-    {
-        var type = options.GetType();
-        var telemetryDetails = new ClientTelemetryDetails(type.Assembly);
-        return new TelemetryPolicy(telemetryDetails);
-    }
-
     private class PolicyEnumerator : IEnumerator<PipelinePolicy>
     {
         private readonly IReadOnlyList<PipelinePolicy> _policies;
---FILE---
@@ -9,21 +9,38 @@ namespace System.ClientModel.Primitives;
 /// <summary>
 /// A pipeline policy that adds user agent telemetry headers to HTTP requests.
 /// </summary>
-internal class TelemetryPolicy : PipelinePolicy
+public class TelemetryPolicy : PipelinePolicy
 {
     private readonly string _defaultHeader;
 
+    /// <summary>
+    /// Initializes a new instance of the <see cref="TelemetryPolicy"/> class.
+    /// </summary>
+    /// <param name="telemetryDetails">The telemetry details to include in the User-Agent header.</param>
     public TelemetryPolicy(ClientTelemetryDetails telemetryDetails)
     {
         _defaultHeader = telemetryDetails.ToString();
     }
 
+    /// <summary>
+    /// Process the pipeline message synchronously.
+    /// </summary>
+    /// <param name="message">The pipeline message to process.</param>
+    /// <param name="pipeline">The remaining pipeline policies.</param>
+    /// <param name="currentIndex">The current index in the pipeline.</param>
     public override void Process(PipelineMessage message, IReadOnlyList<PipelinePolicy> pipeline, int currentIndex)
     {
         AddUserAgentHeader(message);
         ProcessNext(message, pipeline, currentIndex);
     }
 
+    /// <summary>
+    /// Process the pipeline message asynchronously.
+    /// </summary>
+    /// <param name="message">The pipeline message to process.</param>
+    /// <param name="pipeline">The remaining pipeline policies.</param>
+    /// <param name="currentIndex">The current index in the pipeline.</param>
+    /// <returns>A ValueTask representing the asynchronous operation.</returns>
     public override async ValueTask ProcessAsync(PipelineMessage message, IReadOnlyList<PipelinePolicy> pipeline, int currentIndex)
     {
         AddUserAgentHeader(message);
---FILE---
@@ -193,25 +193,6 @@ public void CannotModifyOptionsAfterExplicitlyFrozen()
             => options.ClientLoggingOptions.EnableLogging = true);
         Assert.Throws<InvalidOperationException>(()
             => options.EnableDistributedTracing = true);
-        Assert.Throws<InvalidOperationException>(()
-            => options.EnableUserAgentTelemetry = true);
-    }
-
-    [Test]
-    public void CanSetEnableUserAgentTelemetry()
-    {
-        ClientPipelineOptions options = new();
-
-        // Default value should be false
-        Assert.IsFalse(options.EnableUserAgentTelemetry);
-
-        // Should be able to set to true
-        options.EnableUserAgentTelemetry = true;
-        Assert.IsTrue(options.EnableUserAgentTelemetry);
-
-        // Should be able to set back to false
-        options.EnableUserAgentTelemetry = false;
-        Assert.IsFalse(options.EnableUserAgentTelemetry);
     }
 
     #region Helpers
---FILE---
@@ -18,7 +18,7 @@ public TelemetryPolicyTests(bool isAsync) : base(isAsync)
     }
 
     [Test]
-    public async Task UserAgentTelemetryDisabledByDefault()
+    public async Task UserAgentTelemetryNotIncludedByDefault()
     {
         ClientPipelineOptions options = new()
         {
@@ -32,12 +32,12 @@ public async Task UserAgentTelemetryDisabledByDefault()
 
         await pipeline.SendSyncOrAsync(message, IsAsync);
 
-        // User-Agent header should not be present when telemetry is disabled
+        // User-Agent header should not be present when telemetry policy is not added
         Assert.IsFalse(message.Request.Headers.TryGetValue("User-Agent", out _));
     }
 
     [Test]
-    public async Task UserAgentTelemetryAddsHeaderWhenEnabled()
+    public async Task UserAgentTelemetryAddsHeaderWhenPolicyIncluded()
     {
         MockPipelineTransport transport = new("Transport", 200);
         PipelineRequest? capturedRequest = null;
@@ -49,24 +49,28 @@ public async Task UserAgentTelemetryAddsHeaderWhenEnabled()
 
         ClientPipelineOptions options = new()
         {
-            EnableUserAgentTelemetry = true,
             Transport = transport
         };
 
+        // Library author explicitly adds telemetry policy
+        var telemetryDetails = new ClientTelemetryDetails(Assembly.GetExecutingAssembly());
+        var telemetryPolicy = new TelemetryPolicy(telemetryDetails);
+        options.AddPolicy(telemetryPolicy, PipelinePosition.PerTry);
+
         ClientPipeline pipeline = ClientPipeline.Create(options);
         PipelineMessage message = pipeline.CreateMessage();
         message.Request.Uri = new Uri("https://example.com");
         message.Request.Method = "GET";
 
         await pipeline.SendSyncOrAsync(message, IsAsync);
 
-        // User-Agent header should be present when telemetry is enabled
+        // User-Agent header should be present when telemetry policy is included
         Assert.IsNotNull(capturedRequest);
         Assert.IsTrue(capturedRequest!.Headers.TryGetValue("User-Agent", out string? userAgent));
         Assert.IsNotNull(userAgent);
 
         // Should contain assembly name and version
-        Assert.That(userAgent, Does.Contain("System.ClientModel"));
+        Assert.That(userAgent, Does.Contain("ClientModel.Tests"));
     }
 
     [Test]
@@ -82,10 +86,14 @@ public async Task UserAgentTelemetryUsesCustomValueWhenSet()
 
         ClientPipelineOptions options = new()
         {
-            EnableUserAgentTelemetry = true,
             Transport = transport
         };
 
+        // Library author explicitly adds telemetry policy
+        var telemetryDetails = new ClientTelemetryDetails(Assembly.GetExecutingAssembly());
+        var telemetryPolicy = new TelemetryPolicy(telemetryDetails);
+        options.AddPolicy(telemetryPolicy, PipelinePosition.PerTry);
+
         ClientPipeline pipeline = ClientPipeline.Create(options);
         PipelineMessage message = pipeline.CreateMessage();
         message.Request.Uri = new Uri("https://example.com");
---FILE---
@@ -46,15 +46,6 @@ public ClientTelemetryDetails(Assembly assembly, string? applicationId = null)
         _userAgent = GenerateUserAgentString(assembly, applicationId);
     }
 
-    /// <summary>
-    /// Sets the package name and version portion of the user agent telemetry value for the context of the <paramref name="message"/>.
-    /// </summary>
-    /// <param name="message">The <see cref="PipelineMessage"/> that will use this <see cref="ClientTelemetryDetails"/>.</param>
-    public void Apply(PipelineMessage message)
-    {
-        message.SetProperty(typeof(UserAgentValueKey), ToString());
-    }
-
     internal static string GenerateUserAgentString(Assembly clientAssembly, string? applicationId = null)
     {
         AssemblyInformationalVersionAttribute? versionAttribute = clientAssembly.GetCustomAttribute<AssemblyInformationalVersionAttribute>();
---FILE---
@@ -49,13 +49,6 @@ public override async ValueTask ProcessAsync(PipelineMessage message, IReadOnlyL
 
     private void AddUserAgentHeader(PipelineMessage message)
     {
-        if (message.TryGetProperty(typeof(UserAgentValueKey), out var userAgent))
-        {
-            message.Request.Headers.Add("User-Agent", (string)userAgent!);
-        }
-        else
-        {
-            message.Request.Headers.Add("User-Agent", _defaultHeader);
-        }
+        message.Request.Headers.Add("User-Agent", _defaultHeader);
     }
 }
\ No newline at end of file
---FILE---
@@ -1,11 +0,0 @@
-// Copyright (c) Microsoft Corporation. All rights reserved.
-// Licensed under the MIT License.
-
-namespace System.ClientModel.Primitives;
-
-/// <summary>
-/// Class that serves as the key for user agent strings on <see cref="PipelineMessage"/>.
-/// </summary>
-internal class UserAgentValueKey
-{
-}
\ No newline at end of file
---FILE---
@@ -73,44 +73,6 @@ public async Task UserAgentTelemetryAddsHeaderWhenPolicyIncluded()
         Assert.That(userAgent, Does.Contain("ClientModel.Tests"));
     }
 
-    [Test]
-    public async Task UserAgentTelemetryUsesCustomValueWhenSet()
-    {
-        MockPipelineTransport transport = new("Transport", 200);
-        PipelineRequest? capturedRequest = null;
-
-        transport.OnSendingRequest = (message) =>
-        {
-            capturedRequest = message.Request;
-        };
-
-        ClientPipelineOptions options = new()
-        {
-            Transport = transport
-        };
-
-        // Library author explicitly adds telemetry policy
-        var telemetryDetails = new ClientTelemetryDetails(Assembly.GetExecutingAssembly());
-        var telemetryPolicy = new TelemetryPolicy(telemetryDetails);
-        options.AddPolicy(telemetryPolicy, PipelinePosition.PerTry);
-
-        ClientPipeline pipeline = ClientPipeline.Create(options);
-        PipelineMessage message = pipeline.CreateMessage();
-        message.Request.Uri = new Uri("https://example.com");
-        message.Request.Method = "GET";
-
-        // Set custom user agent
-        ClientTelemetryDetails customTelemetry = new(Assembly.GetExecutingAssembly(), "MyApp/1.0");
-        customTelemetry.Apply(message);
-
-        await pipeline.SendSyncOrAsync(message, IsAsync);
-
-        // Should use the custom user agent value
-        Assert.IsNotNull(capturedRequest);
-        Assert.IsTrue(capturedRequest!.Headers.TryGetValue("User-Agent", out string? userAgent));
-        Assert.That(userAgent, Does.Contain("MyApp/1.0"));
-    }
-
     [Test]
     public void ClientTelemetryDetailsGeneratesValidUserAgent()
     {
---FILE---
@@ -205,6 +205,13 @@ public sealed override void Process(System.ClientModel.Primitives.PipelineMessag
         protected virtual void Wait(System.TimeSpan time, System.Threading.CancellationToken cancellationToken) { }
         protected virtual System.Threading.Tasks.Task WaitAsync(System.TimeSpan time, System.Threading.CancellationToken cancellationToken) { throw null; }
     }
+    public partial class ClientTelemetryDetails
+    {
+        public ClientTelemetryDetails(System.Reflection.Assembly assembly, string? applicationId = null) { }
+        public string? ApplicationId { get { throw null; } }
+        public System.Reflection.Assembly Assembly { get { throw null; } }
+        public override string ToString() { throw null; }
+    }
     public abstract partial class CollectionResult
     {
         protected CollectionResult() { }
@@ -438,4 +445,10 @@ protected void AssertNotFrozen() { }
         public virtual void Freeze() { }
         public void SetHeader(string name, string value) { }
     }
+    public partial class TelemetryPolicy : System.ClientModel.Primitives.PipelinePolicy
+    {
+        public TelemetryPolicy(System.ClientModel.Primitives.ClientTelemetryDetails telemetryDetails) { }
+        public override void Process(System.ClientModel.Primitives.PipelineMessage message, System.Collections.Generic.IReadOnlyList<System.ClientModel.Primitives.PipelinePolicy> pipeline, int currentIndex) { }
+        public override System.Threading.Tasks.ValueTask ProcessAsync(System.ClientModel.Primitives.PipelineMessage message, System.Collections.Generic.IReadOnlyList<System.ClientModel.Primitives.PipelinePolicy> pipeline, int currentIndex) { throw null; }
+    }
 }
---FILE---
@@ -204,6 +204,13 @@ public sealed override void Process(System.ClientModel.Primitives.PipelineMessag
         protected virtual void Wait(System.TimeSpan time, System.Threading.CancellationToken cancellationToken) { }
         protected virtual System.Threading.Tasks.Task WaitAsync(System.TimeSpan time, System.Threading.CancellationToken cancellationToken) { throw null; }
     }
+    public partial class ClientTelemetryDetails
+    {
+        public ClientTelemetryDetails(System.Reflection.Assembly assembly, string? applicationId = null) { }
+        public string? ApplicationId { get { throw null; } }
+        public System.Reflection.Assembly Assembly { get { throw null; } }
+        public override string ToString() { throw null; }
+    }
     public abstract partial class CollectionResult
     {
         protected CollectionResult() { }
@@ -436,4 +443,10 @@ protected void AssertNotFrozen() { }
         public virtual void Freeze() { }
         public void SetHeader(string name, string value) { }
     }
+    public partial class TelemetryPolicy : System.ClientModel.Primitives.PipelinePolicy
+    {
+        public TelemetryPolicy(System.ClientModel.Primitives.ClientTelemetryDetails telemetryDetails) { }
+        public override void Process(System.ClientModel.Primitives.PipelineMessage message, System.Collections.Generic.IReadOnlyList<System.ClientModel.Primitives.PipelinePolicy> pipeline, int currentIndex) { }
+        public override System.Threading.Tasks.ValueTask ProcessAsync(System.ClientModel.Primitives.PipelineMessage message, System.Collections.Generic.IReadOnlyList<System.ClientModel.Primitives.PipelinePolicy> pipeline, int currentIndex) { throw null; }
+    }
 }
---FILE---
@@ -205,13 +205,7 @@ public sealed override void Process(System.ClientModel.Primitives.PipelineMessag
         protected virtual void Wait(System.TimeSpan time, System.Threading.CancellationToken cancellationToken) { }
         protected virtual System.Threading.Tasks.Task WaitAsync(System.TimeSpan time, System.Threading.CancellationToken cancellationToken) { throw null; }
     }
-    public partial class ClientTelemetryDetails
-    {
-        public ClientTelemetryDetails(System.Reflection.Assembly assembly, string? applicationId = null) { }
-        public string? ApplicationId { get { throw null; } }
-        public System.Reflection.Assembly Assembly { get { throw null; } }
-        public override string ToString() { throw null; }
-    }
+
     public abstract partial class CollectionResult
     {
         protected CollectionResult() { }
@@ -447,7 +441,9 @@ public void SetHeader(string name, string value) { }
     }
     public partial class TelemetryPolicy : System.ClientModel.Primitives.PipelinePolicy
     {
-        public TelemetryPolicy(System.ClientModel.Primitives.ClientTelemetryDetails telemetryDetails) { }
+        public TelemetryPolicy(System.Reflection.Assembly assembly, string? applicationId = null) { }
+        public string? ApplicationId { get { throw null; } }
+        public System.Reflection.Assembly Assembly { get { throw null; } }
         public override void Process(System.ClientModel.Primitives.PipelineMessage message, System.Collections.Generic.IReadOnlyList<System.ClientModel.Primitives.PipelinePolicy> pipeline, int currentIndex) { }
         public override System.Threading.Tasks.ValueTask ProcessAsync(System.ClientModel.Primitives.PipelineMessage message, System.Collections.Generic.IReadOnlyList<System.ClientModel.Primitives.PipelinePolicy> pipeline, int currentIndex) { throw null; }
     }
---FILE---
@@ -204,13 +204,7 @@ public sealed override void Process(System.ClientModel.Primitives.PipelineMessag
         protected virtual void Wait(System.TimeSpan time, System.Threading.CancellationToken cancellationToken) { }
         protected virtual System.Threading.Tasks.Task WaitAsync(System.TimeSpan time, System.Threading.CancellationToken cancellationToken) { throw null; }
     }
-    public partial class ClientTelemetryDetails
-    {
-        public ClientTelemetryDetails(System.Reflection.Assembly assembly, string? applicationId = null) { }
-        public string? ApplicationId { get { throw null; } }
-        public System.Reflection.Assembly Assembly { get { throw null; } }
-        public override string ToString() { throw null; }
-    }
+
     public abstract partial class CollectionResult
     {
         protected CollectionResult() { }
@@ -445,7 +439,9 @@ public void SetHeader(string name, string value) { }
     }
     public partial class TelemetryPolicy : System.ClientModel.Primitives.PipelinePolicy
     {
-        public TelemetryPolicy(System.ClientModel.Primitives.ClientTelemetryDetails telemetryDetails) { }
+        public TelemetryPolicy(System.Reflection.Assembly assembly, string? applicationId = null) { }
+        public string? ApplicationId { get { throw null; } }
+        public System.Reflection.Assembly Assembly { get { throw null; } }
         public override void Process(System.ClientModel.Primitives.PipelineMessage message, System.Collections.Generic.IReadOnlyList<System.ClientModel.Primitives.PipelinePolicy> pipeline, int currentIndex) { }
         public override System.Threading.Tasks.ValueTask ProcessAsync(System.ClientModel.Primitives.PipelineMessage message, System.Collections.Generic.IReadOnlyList<System.ClientModel.Primitives.PipelinePolicy> pipeline, int currentIndex) { throw null; }
     }
---FILE---
@@ -1,164 +0,0 @@
-// Copyright (c) Microsoft Corporation. All rights reserved.
-// Licensed under the MIT License.
-
-using System.ClientModel.Internal;
-using System.Net;
-using System.Net.Http.Headers;
-using System.Reflection;
-using System.Runtime.InteropServices;
-using System.Text;
-
-namespace System.ClientModel.Primitives;
-
-/// <summary>
-/// Details about the client package to be included in user agent telemetry.
-/// </summary>
-public class ClientTelemetryDetails
-{
-    private const int MaxApplicationIdLength = 24;
-    private readonly string _userAgent;
-
-    /// <summary>
-    /// The package type represented by this <see cref="ClientTelemetryDetails"/> instance.
-    /// </summary>
-    public Assembly Assembly { get; }
-
-    /// <summary>
-    /// The value of the applicationId used to initialize this <see cref="ClientTelemetryDetails"/> instance.
-    /// </summary>
-    public string? ApplicationId { get; }
-
-    /// <summary>
-    /// Initialize an instance of <see cref="ClientTelemetryDetails"/> by extracting the name and version information from the <see cref="System.Reflection.Assembly"/> associated with the <paramref name="assembly"/>.
-    /// </summary>
-    /// <param name="assembly">The <see cref="System.Reflection.Assembly"/> used to generate the package name and version information for the <see cref="ClientTelemetryDetails"/> value.</param>
-    /// <param name="applicationId">An optional value to be prepended to the <see cref="ClientTelemetryDetails"/>.</param>
-    public ClientTelemetryDetails(Assembly assembly, string? applicationId = null)
-    {
-        Argument.AssertNotNull(assembly, nameof(assembly));
-        if (applicationId?.Length > MaxApplicationIdLength)
-        {
-            throw new ArgumentOutOfRangeException(nameof(applicationId), $"{nameof(applicationId)} must be shorter than {MaxApplicationIdLength + 1} characters");
-        }
-
-        Assembly = assembly;
-        ApplicationId = applicationId;
-        _userAgent = GenerateUserAgentString(assembly, applicationId);
-    }
-
-    internal static string GenerateUserAgentString(Assembly clientAssembly, string? applicationId = null)
-    {
-        AssemblyInformationalVersionAttribute? versionAttribute = clientAssembly.GetCustomAttribute<AssemblyInformationalVersionAttribute>();
-        if (versionAttribute == null)
-        {
-            throw new InvalidOperationException(
-                $"{nameof(AssemblyInformationalVersionAttribute)} is required on client SDK assembly '{clientAssembly.FullName}'.");
-        }
-
-        string version = versionAttribute.InformationalVersion;
-
-        string assemblyName = clientAssembly.GetName().Name!;
-
-        int hashSeparator = version.IndexOf('+');
-        if (hashSeparator != -1)
-        {
-            version = version.Substring(0, hashSeparator);
-        }
-
-        // RFC 9110 section 5.5 https://www.rfc-editor.org/rfc/rfc9110.txt#section-5.5 does not require any specific encoding : "Fields needing a greater range of characters
-        // can use an encoding, such as the one defined in RFC8187." RFC8187 is targeted at parameter values, almost always filename, so using url encoding here instead, which is
-        // more widely used. Since user-agent does not usually contain non-ascii, only encode when necessary.
-        // This was added to support operating systems with non-ascii characters in their release names.
-        string osDescription;
-#if NET8_0_OR_GREATER
-        osDescription = System.Text.Ascii.IsValid(RuntimeInformation.OSDescription) ? RuntimeInformation.OSDescription : WebUtility.UrlEncode(RuntimeInformation.OSDescription);
-#else
-        osDescription = ContainsNonAscii(RuntimeInformation.OSDescription) ? WebUtility.UrlEncode(RuntimeInformation.OSDescription) : RuntimeInformation.OSDescription;
-#endif
-
-        var platformInformation = EscapeProductInformation($"({RuntimeInformation.FrameworkDescription}; {osDescription})");
-
-        return applicationId != null
-            ? $"{applicationId} {assemblyName}/{version} {platformInformation}"
-            : $"{assemblyName}/{version} {platformInformation}";
-    }
-
-    /// <summary>
-    /// The properly formatted user agent string based on this <see cref="ClientTelemetryDetails"/> instance.
-    /// </summary>
-    public override string ToString() => _userAgent;
-
-    /// <summary>
-    /// If the ProductInformation is not in the proper format, this escapes any ')' , '(' or '\' characters per https://www.rfc-editor.org/rfc/rfc7230#section-3.2.6
-    /// </summary>
-    /// <param name="productInfo">The ProductInfo portion of the user agent</param>
-    /// <returns></returns>
-    private static string EscapeProductInformation(string productInfo)
-    {
-        // If the string is already valid, we don't need to escape anything
-        bool success = false;
-        try
-        {
-            success = ProductInfoHeaderValue.TryParse(productInfo, out var _);
-        }
-        catch (Exception)
-        {
-            // Invalid values can throw in Framework due to https://github.com/dotnet/runtime/issues/28558
-            // Treat this as a failure to parse.
-        }
-        if (success)
-        {
-            return productInfo;
-        }
-
-        var sb = new StringBuilder(productInfo.Length + 2);
-        sb.Append('(');
-        // exclude the first and last characters, which are the enclosing parentheses
-        for (int i = 1; i < productInfo.Length - 1; i++)
-        {
-            char c = productInfo[i];
-            if (c == ')' || c == '(')
-            {
-                sb.Append('\\');
-            }
-            // If we see a \, we don't need to escape it if it's followed by a '\', '(', or ')', because it is already escaped.
-            else if (c == '\\')
-            {
-                if (i + 1 < (productInfo.Length - 1))
-                {
-                    char next = productInfo[i + 1];
-                    if (next == '\\' || next == '(' || next == ')')
-                    {
-                        sb.Append(c);
-                        sb.Append(next);
-                        i++;
-                        continue;
-                    }
-                    else
-                    {
-                        sb.Append('\\');
-                    }
-                }
-                else
-                {
-                    sb.Append('\\');
-                }
-            }
-            sb.Append(c);
-        }
-        sb.Append(')');
-        return sb.ToString();
-    }
-
-    private static bool ContainsNonAscii(string value)
-    {
-        foreach (char c in value)
-        {
-            if ((int)c > 0x7f)
-            {
-                return true;
-            }
-        }
-        return false;
-    }
-}
\ No newline at end of file
---FILE---
@@ -1,7 +1,13 @@
 // Copyright (c) Microsoft Corporation. All rights reserved.
 // Licensed under the MIT License.
 
+using System.ClientModel.Internal;
 using System.Collections.Generic;
+using System.Net;
+using System.Net.Http.Headers;
+using System.Reflection;
+using System.Runtime.InteropServices;
+using System.Text;
 using System.Threading.Tasks;
 
 namespace System.ClientModel.Primitives;
@@ -11,15 +17,35 @@ namespace System.ClientModel.Primitives;
 /// </summary>
 public class TelemetryPolicy : PipelinePolicy
 {
+    private const int MaxApplicationIdLength = 24;
     private readonly string _defaultHeader;
 
     /// <summary>
-    /// Initializes a new instance of the <see cref="TelemetryPolicy"/> class.
+    /// The package type represented by this <see cref="TelemetryPolicy"/> instance.
     /// </summary>
-    /// <param name="telemetryDetails">The telemetry details to include in the User-Agent header.</param>
-    public TelemetryPolicy(ClientTelemetryDetails telemetryDetails)
+    public Assembly Assembly { get; }
+
+    /// <summary>
+    /// The value of the applicationId used to initialize this <see cref="TelemetryPolicy"/> instance.
+    /// </summary>
+    public string? ApplicationId { get; }
+
+    /// <summary>
+    /// Initialize an instance of <see cref="TelemetryPolicy"/> by extracting the name and version information from the <see cref="System.Reflection.Assembly"/> associated with the <paramref name="assembly"/>.
+    /// </summary>
+    /// <param name="assembly">The <see cref="System.Reflection.Assembly"/> used to generate the package name and version information for the telemetry.</param>
+    /// <param name="applicationId">An optional value to be prepended to the user agent string.</param>
+    public TelemetryPolicy(Assembly assembly, string? applicationId = null)
     {
-        _defaultHeader = telemetryDetails.ToString();
+        Argument.AssertNotNull(assembly, nameof(assembly));
+        if (applicationId?.Length > MaxApplicationIdLength)
+        {
+            throw new ArgumentOutOfRangeException(nameof(applicationId), $"{nameof(applicationId)} must be shorter than {MaxApplicationIdLength + 1} characters");
+        }
+
+        Assembly = assembly;
+        ApplicationId = applicationId;
+        _defaultHeader = GenerateUserAgentString(assembly, applicationId);
     }
 
     /// <summary>
@@ -51,4 +77,115 @@ private void AddUserAgentHeader(PipelineMessage message)
     {
         message.Request.Headers.Add("User-Agent", _defaultHeader);
     }
+
+    internal static string GenerateUserAgentString(Assembly clientAssembly, string? applicationId = null)
+    {
+        AssemblyInformationalVersionAttribute? versionAttribute = clientAssembly.GetCustomAttribute<AssemblyInformationalVersionAttribute>();
+        if (versionAttribute == null)
+        {
+            throw new InvalidOperationException(
+                $"{nameof(AssemblyInformationalVersionAttribute)} is required on client SDK assembly '{clientAssembly.FullName}'.");
+        }
+
+        string version = versionAttribute.InformationalVersion;
+
+        string assemblyName = clientAssembly.GetName().Name!;
+
+        int hashSeparator = version.IndexOf('+');
+        if (hashSeparator != -1)
+        {
+            version = version.Substring(0, hashSeparator);
+        }
+
+        // RFC 9110 section 5.5 https://www.rfc-editor.org/rfc/rfc9110.txt#section-5.5 does not require any specific encoding : "Fields needing a greater range of characters
+        // can use an encoding, such as the one defined in RFC8187." RFC8187 is targeted at parameter values, almost always filename, so using url encoding here instead, which is
+        // more widely used. Since user-agent does not usually contain non-ascii, only encode when necessary.
+        // This was added to support operating systems with non-ascii characters in their release names.
+        string osDescription;
+#if NET8_0_OR_GREATER
+        osDescription = System.Text.Ascii.IsValid(RuntimeInformation.OSDescription) ? RuntimeInformation.OSDescription : WebUtility.UrlEncode(RuntimeInformation.OSDescription);
+#else
+        osDescription = ContainsNonAscii(RuntimeInformation.OSDescription) ? WebUtility.UrlEncode(RuntimeInformation.OSDescription) : RuntimeInformation.OSDescription;
+#endif
+
+        var platformInformation = EscapeProductInformation($"({RuntimeInformation.FrameworkDescription}; {osDescription})");
+
+        return applicationId != null
+            ? $"{applicationId} {assemblyName}/{version} {platformInformation}"
+            : $"{assemblyName}/{version} {platformInformation}";
+    }
+
+    /// <summary>
+    /// If the ProductInformation is not in the proper format, this escapes any ')' , '(' or '\' characters per https://www.rfc-editor.org/rfc/rfc7230#section-3.2.6
+    /// </summary>
+    /// <param name="productInfo">The ProductInfo portion of the user agent</param>
+    /// <returns></returns>
+    private static string EscapeProductInformation(string productInfo)
+    {
+        // If the string is already valid, we don't need to escape anything
+        bool success = false;
+        try
+        {
+            success = ProductInfoHeaderValue.TryParse(productInfo, out var _);
+        }
+        catch (Exception)
+        {
+            // Invalid values can throw in Framework due to https://github.com/dotnet/runtime/issues/28558
+            // Treat this as a failure to parse.
+        }
+        if (success)
+        {
+            return productInfo;
+        }
+
+        var sb = new StringBuilder(productInfo.Length + 2);
+        sb.Append('(');
+        // exclude the first and last characters, which are the enclosing parentheses
+        for (int i = 1; i < productInfo.Length - 1; i++)
+        {
+            char c = productInfo[i];
+            if (c == ')' || c == '(')
+            {
+                sb.Append('\\');
+            }
+            // If we see a \, we don't need to escape it if it's followed by a '\', '(', or ')', because it is already escaped.
+            else if (c == '\\')
+            {
+                if (i + 1 < (productInfo.Length - 1))
+                {
+                    char next = productInfo[i + 1];
+                    if (next == '\\' || next == '(' || next == ')')
+                    {
+                        sb.Append(c);
+                        sb.Append(next);
+                        i++;
+                        continue;
+                    }
+                    else
+                    {
+                        sb.Append('\\');
+                    }
+                }
+                else
+                {
+                    sb.Append('\\');
+                }
+            }
+            sb.Append(c);
+        }
+        sb.Append(')');
+        return sb.ToString();
+    }
+
+    private static bool ContainsNonAscii(string value)
+    {
+        foreach (char c in value)
+        {
+            if ((int)c > 0x7f)
+            {
+                return true;
+            }
+        }
+        return false;
+    }
 }
\ No newline at end of file
---FILE---
@@ -53,8 +53,7 @@ public async Task UserAgentTelemetryAddsHeaderWhenPolicyIncluded()
         };
 
         // Library author explicitly adds telemetry policy
-        var telemetryDetails = new ClientTelemetryDetails(Assembly.GetExecutingAssembly());
-        var telemetryPolicy = new TelemetryPolicy(telemetryDetails);
+        var telemetryPolicy = new TelemetryPolicy(Assembly.GetExecutingAssembly());
         options.AddPolicy(telemetryPolicy, PipelinePosition.PerTry);
 
         ClientPipeline pipeline = ClientPipeline.Create(options);
@@ -74,13 +73,36 @@ public async Task UserAgentTelemetryAddsHeaderWhenPolicyIncluded()
     }
 
     [Test]
-    public void ClientTelemetryDetailsGeneratesValidUserAgent()
+    public void TelemetryPolicyGeneratesValidUserAgent()
     {
         Assembly assembly = Assembly.GetExecutingAssembly();
-        ClientTelemetryDetails telemetryDetails = new(assembly);
+        TelemetryPolicy telemetryPolicy = new(assembly);
 
-        string userAgent = telemetryDetails.ToString();
+        // Create a mock transport and add telemetry policy to verify behavior
+        MockPipelineTransport transport = new("Transport", 200);
+        PipelineRequest? capturedRequest = null;
+
+        transport.OnSendingRequest = (message) =>
+        {
+            capturedRequest = message.Request;
+        };
+
+        ClientPipelineOptions options = new()
+        {
+            Transport = transport
+        };
+        options.AddPolicy(telemetryPolicy, PipelinePosition.PerTry);
 
+        ClientPipeline pipeline = ClientPipeline.Create(options);
+        PipelineMessage message = pipeline.CreateMessage();
+        message.Request.Uri = new Uri("https://example.com");
+        message.Request.Method = "GET";
+
+        // Send through pipeline to test telemetry functionality
+        pipeline.Send(message);
+
+        Assert.IsNotNull(capturedRequest);
+        Assert.IsTrue(capturedRequest!.Headers.TryGetValue("User-Agent", out string? userAgent));
         Assert.IsNotNull(userAgent);
         Assert.IsNotEmpty(userAgent);
 
@@ -94,29 +116,54 @@ public void ClientTelemetryDetailsGeneratesValidUserAgent()
     }
 
     [Test]
-    public void ClientTelemetryDetailsWithApplicationId()
+    public void TelemetryPolicyWithApplicationId()
     {
         Assembly assembly = Assembly.GetExecutingAssembly();
         string applicationId = "TestApp/2.0";
-        ClientTelemetryDetails telemetryDetails = new(assembly, applicationId);
+        TelemetryPolicy telemetryPolicy = new(assembly, applicationId);
 
-        string userAgent = telemetryDetails.ToString();
+        // Verify the application ID is used by checking the properties
+        Assert.AreEqual(applicationId, telemetryPolicy.ApplicationId);
 
+        // Also verify by processing a message and checking the header through the pipeline
+        MockPipelineTransport transport = new("Transport", 200);
+        PipelineRequest? capturedRequest = null;
+
+        transport.OnSendingRequest = (message) =>
+        {
+            capturedRequest = message.Request;
+        };
+
+        ClientPipelineOptions options = new()
+        {
+            Transport = transport
+        };
+        options.AddPolicy(telemetryPolicy, PipelinePosition.PerTry);
+
+        ClientPipeline pipeline = ClientPipeline.Create(options);
+        PipelineMessage message = pipeline.CreateMessage();
+        message.Request.Uri = new Uri("https://example.com");
+        message.Request.Method = "GET";
+
+        pipeline.Send(message);
+
+        Assert.IsNotNull(capturedRequest);
+        Assert.IsTrue(capturedRequest!.Headers.TryGetValue("User-Agent", out string? userAgent));
         Assert.That(userAgent, Does.StartWith(applicationId));
     }
 
     [Test]
-    public void ClientTelemetryDetailsThrowsForLongApplicationId()
+    public void TelemetryPolicyThrowsForLongApplicationId()
     {
         Assembly assembly = Assembly.GetExecutingAssembly();
         string longApplicationId = new string('a', 30); // More than 24 characters
 
-        Assert.Throws<ArgumentOutOfRangeException>(() => new ClientTelemetryDetails(assembly, longApplicationId));
+        Assert.Throws<ArgumentOutOfRangeException>(() => new TelemetryPolicy(assembly, longApplicationId));
     }
 
     [Test]
-    public void ClientTelemetryDetailsThrowsForNullAssembly()
+    public void TelemetryPolicyThrowsForNullAssembly()
     {
-        Assert.Throws<ArgumentNullException>(() => new ClientTelemetryDetails(null!));
+        Assert.Throws<ArgumentNullException>(() => new TelemetryPolicy(null!));
     }
 }
\ No newline at end of file
---FILE---
@@ -52,11 +52,13 @@ public async Task UserAgentTelemetryAddsHeaderWhenPolicyIncluded()
             Transport = transport
         };
 
-        // Library author explicitly adds telemetry policy
+        // Library author explicitly adds telemetry policy when creating pipeline
         var telemetryPolicy = new TelemetryPolicy(Assembly.GetExecutingAssembly());
-        options.AddPolicy(telemetryPolicy, PipelinePosition.PerTry);
-
-        ClientPipeline pipeline = ClientPipeline.Create(options);
+        ClientPipeline pipeline = ClientPipeline.Create(
+            options,
+            perCallPolicies: ReadOnlySpan<PipelinePolicy>.Empty,
+            perTryPolicies: new[] { telemetryPolicy },
+            beforeTransportPolicies: ReadOnlySpan<PipelinePolicy>.Empty);
         PipelineMessage message = pipeline.CreateMessage();
         message.Request.Uri = new Uri("https://example.com");
         message.Request.Method = "GET";
@@ -91,9 +93,12 @@ public void TelemetryPolicyGeneratesValidUserAgent()
         {
             Transport = transport
         };
-        options.AddPolicy(telemetryPolicy, PipelinePosition.PerTry);
 
-        ClientPipeline pipeline = ClientPipeline.Create(options);
+        ClientPipeline pipeline = ClientPipeline.Create(
+            options,
+            perCallPolicies: ReadOnlySpan<PipelinePolicy>.Empty,
+            perTryPolicies: new[] { telemetryPolicy },
+            beforeTransportPolicies: ReadOnlySpan<PipelinePolicy>.Empty);
         PipelineMessage message = pipeline.CreateMessage();
         message.Request.Uri = new Uri("https://example.com");
         message.Request.Method = "GET";
@@ -138,9 +143,12 @@ public void TelemetryPolicyWithApplicationId()
         {
             Transport = transport
         };
-        options.AddPolicy(telemetryPolicy, PipelinePosition.PerTry);
 
-        ClientPipeline pipeline = ClientPipeline.Create(options);
+        ClientPipeline pipeline = ClientPipeline.Create(
+            options,
+            perCallPolicies: ReadOnlySpan<PipelinePolicy>.Empty,
+            perTryPolicies: new[] { telemetryPolicy },
+            beforeTransportPolicies: ReadOnlySpan<PipelinePolicy>.Empty);
         PipelineMessage message = pipeline.CreateMessage();
         message.Request.Uri = new Uri("https://example.com");
         message.Request.Method = "GET";
---FILE---
@@ -56,8 +56,8 @@ public async Task UserAgentTelemetryAddsHeaderWhenPolicyIncluded()
         var telemetryPolicy = new TelemetryPolicy(Assembly.GetExecutingAssembly());
         ClientPipeline pipeline = ClientPipeline.Create(
             options,
-            perCallPolicies: ReadOnlySpan<PipelinePolicy>.Empty,
-            perTryPolicies: new[] { telemetryPolicy },
+            perCallPolicies: new[] { telemetryPolicy },
+            perTryPolicies: ReadOnlySpan<PipelinePolicy>.Empty,
             beforeTransportPolicies: ReadOnlySpan<PipelinePolicy>.Empty);
         PipelineMessage message = pipeline.CreateMessage();
         message.Request.Uri = new Uri("https://example.com");
@@ -96,8 +96,8 @@ public void TelemetryPolicyGeneratesValidUserAgent()
 
         ClientPipeline pipeline = ClientPipeline.Create(
             options,
-            perCallPolicies: ReadOnlySpan<PipelinePolicy>.Empty,
-            perTryPolicies: new[] { telemetryPolicy },
+            perCallPolicies: new[] { telemetryPolicy },
+            perTryPolicies: ReadOnlySpan<PipelinePolicy>.Empty,
             beforeTransportPolicies: ReadOnlySpan<PipelinePolicy>.Empty);
         PipelineMessage message = pipeline.CreateMessage();
         message.Request.Uri = new Uri("https://example.com");
@@ -146,8 +146,8 @@ public void TelemetryPolicyWithApplicationId()
 
         ClientPipeline pipeline = ClientPipeline.Create(
             options,
-            perCallPolicies: ReadOnlySpan<PipelinePolicy>.Empty,
-            perTryPolicies: new[] { telemetryPolicy },
+            perCallPolicies: new[] { telemetryPolicy },
+            perTryPolicies: ReadOnlySpan<PipelinePolicy>.Empty,
             beforeTransportPolicies: ReadOnlySpan<PipelinePolicy>.Empty);
         PipelineMessage message = pipeline.CreateMessage();
         message.Request.Uri = new Uri("https://example.com");
---FILE---
@@ -205,7 +205,6 @@ public sealed override void Process(System.ClientModel.Primitives.PipelineMessag
         protected virtual void Wait(System.TimeSpan time, System.Threading.CancellationToken cancellationToken) { }
         protected virtual System.Threading.Tasks.Task WaitAsync(System.TimeSpan time, System.Threading.CancellationToken cancellationToken) { throw null; }
     }
-
     public abstract partial class CollectionResult
     {
         protected CollectionResult() { }
---FILE---
@@ -204,7 +204,6 @@ public sealed override void Process(System.ClientModel.Primitives.PipelineMessag
         protected virtual void Wait(System.TimeSpan time, System.Threading.CancellationToken cancellationToken) { }
         protected virtual System.Threading.Tasks.Task WaitAsync(System.TimeSpan time, System.Threading.CancellationToken cancellationToken) { throw null; }
     }
-
     public abstract partial class CollectionResult
     {
         protected CollectionResult() { }
---FILE---
@@ -443,6 +443,9 @@ public partial class TelemetryPolicy : System.ClientModel.Primitives.PipelinePol
         public TelemetryPolicy(System.Reflection.Assembly assembly, string? applicationId = null) { }
         public string? ApplicationId { get { throw null; } }
         public System.Reflection.Assembly Assembly { get { throw null; } }
+        public static bool ContainsNonAscii(string value) { throw null; }
+        public static string EscapeProductInformation(string productInfo) { throw null; }
+        public static string GenerateUserAgentString(System.Reflection.Assembly clientAssembly, string? applicationId = null) { throw null; }
         public override void Process(System.ClientModel.Primitives.PipelineMessage message, System.Collections.Generic.IReadOnlyList<System.ClientModel.Primitives.PipelinePolicy> pipeline, int currentIndex) { }
         public override System.Threading.Tasks.ValueTask ProcessAsync(System.ClientModel.Primitives.PipelineMessage message, System.Collections.Generic.IReadOnlyList<System.ClientModel.Primitives.PipelinePolicy> pipeline, int currentIndex) { throw null; }
     }
---FILE---
@@ -441,6 +441,9 @@ public partial class TelemetryPolicy : System.ClientModel.Primitives.PipelinePol
         public TelemetryPolicy(System.Reflection.Assembly assembly, string? applicationId = null) { }
         public string? ApplicationId { get { throw null; } }
         public System.Reflection.Assembly Assembly { get { throw null; } }
+        public static bool ContainsNonAscii(string value) { throw null; }
+        public static string EscapeProductInformation(string productInfo) { throw null; }
+        public static string GenerateUserAgentString(System.Reflection.Assembly clientAssembly, string? applicationId = null) { throw null; }
         public override void Process(System.ClientModel.Primitives.PipelineMessage message, System.Collections.Generic.IReadOnlyList<System.ClientModel.Primitives.PipelinePolicy> pipeline, int currentIndex) { }
         public override System.Threading.Tasks.ValueTask ProcessAsync(System.ClientModel.Primitives.PipelineMessage message, System.Collections.Generic.IReadOnlyList<System.ClientModel.Primitives.PipelinePolicy> pipeline, int currentIndex) { throw null; }
     }
---FILE---
@@ -78,7 +78,13 @@ private void AddUserAgentHeader(PipelineMessage message)
         message.Request.Headers.Add("User-Agent", _defaultHeader);
     }
 
-    internal static string GenerateUserAgentString(Assembly clientAssembly, string? applicationId = null)
+    /// <summary>
+    /// Generates a user agent string from the provided assembly and optional application ID.
+    /// </summary>
+    /// <param name="clientAssembly">The client assembly to extract name and version information from.</param>
+    /// <param name="applicationId">An optional application ID to prepend to the user agent string.</param>
+    /// <returns>A formatted user agent string.</returns>
+    public static string GenerateUserAgentString(Assembly clientAssembly, string? applicationId = null)
     {
         AssemblyInformationalVersionAttribute? versionAttribute = clientAssembly.GetCustomAttribute<AssemblyInformationalVersionAttribute>();
         if (versionAttribute == null)
@@ -119,8 +125,8 @@ internal static string GenerateUserAgentString(Assembly clientAssembly, string?
     /// If the ProductInformation is not in the proper format, this escapes any ')' , '(' or '\' characters per https://www.rfc-editor.org/rfc/rfc7230#section-3.2.6
     /// </summary>
     /// <param name="productInfo">The ProductInfo portion of the user agent</param>
-    /// <returns></returns>
-    private static string EscapeProductInformation(string productInfo)
+    /// <returns>The escaped product information string.</returns>
+    public static string EscapeProductInformation(string productInfo)
     {
         // If the string is already valid, we don't need to escape anything
         bool success = false;
@@ -177,7 +183,12 @@ private static string EscapeProductInformation(string productInfo)
         return sb.ToString();
     }
 
-    private static bool ContainsNonAscii(string value)
+    /// <summary>
+    /// Checks if a string contains any non-ASCII characters.
+    /// </summary>
+    /// <param name="value">The string to check.</param>
+    /// <returns>True if the string contains non-ASCII characters, false otherwise.</returns>
+    public static bool ContainsNonAscii(string value)
     {
         foreach (char c in value)
         {
---FILE---
@@ -174,4 +174,87 @@ public void TelemetryPolicyThrowsForNullAssembly()
     {
         Assert.Throws<ArgumentNullException>(() => new TelemetryPolicy(null!));
     }
+
+    [Test]
+    public void GenerateUserAgentString_ProducesValidUserAgent()
+    {
+        Assembly assembly = Assembly.GetExecutingAssembly();
+
+        // Test without application ID
+        string userAgent = TelemetryPolicy.GenerateUserAgentString(assembly);
+        Assert.IsNotNull(userAgent);
+        Assert.IsNotEmpty(userAgent);
+
+        // Should contain assembly name and version
+        string assemblyName = assembly.GetName().Name!;
+        Assert.That(userAgent, Does.Contain(assemblyName));
+
+        // Should contain framework and OS information in parentheses
+        Assert.That(userAgent, Does.Contain("("));
+        Assert.That(userAgent, Does.Contain(")"));
+    }
+
+    [Test]
+    public void GenerateUserAgentString_WithApplicationId_ProducesValidUserAgent()
+    {
+        Assembly assembly = Assembly.GetExecutingAssembly();
+        string applicationId = "TestApp/1.0";
+
+        string userAgent = TelemetryPolicy.GenerateUserAgentString(assembly, applicationId);
+        Assert.IsNotNull(userAgent);
+        Assert.IsNotEmpty(userAgent);
+
+        // Should start with application ID
+        Assert.That(userAgent, Does.StartWith(applicationId));
+
+        // Should contain assembly name and version
+        string assemblyName = assembly.GetName().Name!;
+        Assert.That(userAgent, Does.Contain(assemblyName));
+    }
+
+    [Test]
+    public void EscapeProductInformation_HandlesValidInput()
+    {
+        string validInput = "(.NET 8.0; Windows 10)";
+        string result = TelemetryPolicy.EscapeProductInformation(validInput);
+
+        // Valid input should be returned unchanged
+        Assert.AreEqual(validInput, result);
+    }
+
+    [Test]
+    public void EscapeProductInformation_EscapesInvalidCharacters()
+    {
+        string inputWithParentheses = "(Test (nested) info)";
+        string result = TelemetryPolicy.EscapeProductInformation(inputWithParentheses);
+
+        // The method may return the input unchanged if it's already valid according to ProductInfoHeaderValue.TryParse
+        // or it may escape characters if needed. The main thing is that it returns a non-null, non-empty result.
+        Assert.IsNotNull(result);
+        Assert.IsNotEmpty(result);
+
+        // If escaping occurred, check for escaped characters
+        if (result != inputWithParentheses)
+        {
+            Assert.That(result, Does.Contain("\\"));
+        }
+    }
+
+    [Test]
+    public void ContainsNonAscii_ReturnsFalseForAsciiString()
+    {
+        string asciiString = "Hello World 123!";
+        bool result = TelemetryPolicy.ContainsNonAscii(asciiString);
+
+        Assert.IsFalse(result);
+    }
+
+    [Test]
+    public void ContainsNonAscii_ReturnsTrueForNonAsciiString()
+    {
+        string nonAsciiString = "Hello 世界";
+        bool result = TelemetryPolicy.ContainsNonAscii(nonAsciiString);
+
+        Assert.IsTrue(result);
+    }
 }
\ No newline at end of file
---FILE---
@@ -443,8 +443,6 @@ public partial class TelemetryPolicy : System.ClientModel.Primitives.PipelinePol
         public TelemetryPolicy(System.Reflection.Assembly assembly, string? applicationId = null) { }
         public string? ApplicationId { get { throw null; } }
         public System.Reflection.Assembly Assembly { get { throw null; } }
-        public static bool ContainsNonAscii(string value) { throw null; }
-        public static string EscapeProductInformation(string productInfo) { throw null; }
         public static string GenerateUserAgentString(System.Reflection.Assembly clientAssembly, string? applicationId = null) { throw null; }
         public override void Process(System.ClientModel.Primitives.PipelineMessage message, System.Collections.Generic.IReadOnlyList<System.ClientModel.Primitives.PipelinePolicy> pipeline, int currentIndex) { }
         public override System.Threading.Tasks.ValueTask ProcessAsync(System.ClientModel.Primitives.PipelineMessage message, System.Collections.Generic.IReadOnlyList<System.ClientModel.Primitives.PipelinePolicy> pipeline, int currentIndex) { throw null; }
---FILE---
@@ -441,8 +441,6 @@ public partial class TelemetryPolicy : System.ClientModel.Primitives.PipelinePol
         public TelemetryPolicy(System.Reflection.Assembly assembly, string? applicationId = null) { }
         public string? ApplicationId { get { throw null; } }
         public System.Reflection.Assembly Assembly { get { throw null; } }
-        public static bool ContainsNonAscii(string value) { throw null; }
-        public static string EscapeProductInformation(string productInfo) { throw null; }
         public static string GenerateUserAgentString(System.Reflection.Assembly clientAssembly, string? applicationId = null) { throw null; }
         public override void Process(System.ClientModel.Primitives.PipelineMessage message, System.Collections.Generic.IReadOnlyList<System.ClientModel.Primitives.PipelinePolicy> pipeline, int currentIndex) { }
         public override System.Threading.Tasks.ValueTask ProcessAsync(System.ClientModel.Primitives.PipelineMessage message, System.Collections.Generic.IReadOnlyList<System.ClientModel.Primitives.PipelinePolicy> pipeline, int currentIndex) { throw null; }
---FILE---
@@ -126,7 +126,7 @@ public static string GenerateUserAgentString(Assembly clientAssembly, string? ap
     /// </summary>
     /// <param name="productInfo">The ProductInfo portion of the user agent</param>
     /// <returns>The escaped product information string.</returns>
-    public static string EscapeProductInformation(string productInfo)
+    private static string EscapeProductInformation(string productInfo)
     {
         // If the string is already valid, we don't need to escape anything
         bool success = false;
@@ -188,7 +188,7 @@ public static string EscapeProductInformation(string productInfo)
     /// </summary>
     /// <param name="value">The string to check.</param>
     /// <returns>True if the string contains non-ASCII characters, false otherwise.</returns>
-    public static bool ContainsNonAscii(string value)
+    private static bool ContainsNonAscii(string value)
     {
         foreach (char c in value)
         {
---FILE---
@@ -211,50 +211,4 @@ public void GenerateUserAgentString_WithApplicationId_ProducesValidUserAgent()
         string assemblyName = assembly.GetName().Name!;
         Assert.That(userAgent, Does.Contain(assemblyName));
     }
-
-    [Test]
-    public void EscapeProductInformation_HandlesValidInput()
-    {
-        string validInput = "(.NET 8.0; Windows 10)";
-        string result = TelemetryPolicy.EscapeProductInformation(validInput);
-
-        // Valid input should be returned unchanged
-        Assert.AreEqual(validInput, result);
-    }
-
-    [Test]
-    public void EscapeProductInformation_EscapesInvalidCharacters()
-    {
-        string inputWithParentheses = "(Test (nested) info)";
-        string result = TelemetryPolicy.EscapeProductInformation(inputWithParentheses);
-
-        // The method may return the input unchanged if it's already valid according to ProductInfoHeaderValue.TryParse
-        // or it may escape characters if needed. The main thing is that it returns a non-null, non-empty result.
-        Assert.IsNotNull(result);
-        Assert.IsNotEmpty(result);
-
-        // If escaping occurred, check for escaped characters
-        if (result != inputWithParentheses)
-        {
-            Assert.That(result, Does.Contain("\\"));
-        }
-    }
-
-    [Test]
-    public void ContainsNonAscii_ReturnsFalseForAsciiString()
-    {
-        string asciiString = "Hello World 123!";
-        bool result = TelemetryPolicy.ContainsNonAscii(asciiString);
-
-        Assert.IsFalse(result);
-    }
-
-    [Test]
-    public void ContainsNonAscii_ReturnsTrueForNonAsciiString()
-    {
-        string nonAsciiString = "Hello 世界";
-        bool result = TelemetryPolicy.ContainsNonAscii(nonAsciiString);
-
-        Assert.IsTrue(result);
-    }
 }
\ No newline at end of file
---FILE---
@@ -438,9 +438,9 @@ protected void AssertNotFrozen() { }
         public virtual void Freeze() { }
         public void SetHeader(string name, string value) { }
     }
-    public partial class TelemetryPolicy : System.ClientModel.Primitives.PipelinePolicy
+    public partial class UserAgentPolicy : System.ClientModel.Primitives.PipelinePolicy
     {
-        public TelemetryPolicy(System.Reflection.Assembly assembly, string? applicationId = null) { }
+        public UserAgentPolicy(System.Reflection.Assembly assembly, string? applicationId = null) { }
         public string? ApplicationId { get { throw null; } }
         public System.Reflection.Assembly Assembly { get { throw null; } }
         public static string GenerateUserAgentString(System.Reflection.Assembly clientAssembly, string? applicationId = null) { throw null; }
---FILE---
@@ -436,9 +436,9 @@ protected void AssertNotFrozen() { }
         public virtual void Freeze() { }
         public void SetHeader(string name, string value) { }
     }
-    public partial class TelemetryPolicy : System.ClientModel.Primitives.PipelinePolicy
+    public partial class UserAgentPolicy : System.ClientModel.Primitives.PipelinePolicy
     {
-        public TelemetryPolicy(System.Reflection.Assembly assembly, string? applicationId = null) { }
+        public UserAgentPolicy(System.Reflection.Assembly assembly, string? applicationId = null) { }
         public string? ApplicationId { get { throw null; } }
         public System.Reflection.Assembly Assembly { get { throw null; } }
         public static string GenerateUserAgentString(System.Reflection.Assembly clientAssembly, string? applicationId = null) { throw null; }
---FILE---
@@ -96,3 +96,27 @@ MapsClientOptions options = new()
     Transport = new HttpClientPipelineTransport(httpClient)
 };
 ```
+
+## Configure User-Agent headers
+
+Library authors can add User-Agent headers to their client requests by including a `UserAgentPolicy` in the client pipeline. This policy automatically generates headers containing the client library name, version, and platform information.
+
+```C# Snippet:ConfigurationUserAgent
+// In a library's client class constructor:
+var userAgentPolicy = new UserAgentPolicy(Assembly.GetExecutingAssembly());
+ClientPipeline pipeline = ClientPipeline.Create(
+    options, 
+    perCallPolicies: new[] { userAgentPolicy },
+    perTryPolicies: ReadOnlySpan<PipelinePolicy>.Empty,
+    beforeTransportPolicies: ReadOnlySpan<PipelinePolicy>.Empty);
+
+// With custom application ID:
+var customUserAgent = new UserAgentPolicy(Assembly.GetExecutingAssembly(), "MyApp/1.0");
+ClientPipeline pipeline = ClientPipeline.Create(
+    options,
+    perCallPolicies: new[] { customUserAgent }, 
+    perTryPolicies: ReadOnlySpan<PipelinePolicy>.Empty,
+    beforeTransportPolicies: ReadOnlySpan<PipelinePolicy>.Empty);
+```
+
+The generated User-Agent header follows the format: `"LibraryName/Version (.NET Framework; OS Information)"` or `"ApplicationId LibraryName/Version (.NET Framework; OS Information)"` when an application ID is provided.
---FILE---
@@ -13,29 +13,29 @@
 namespace System.ClientModel.Primitives;
 
 /// <summary>
-/// A pipeline policy that adds user agent telemetry headers to HTTP requests.
+/// A pipeline policy that adds user agent headers to HTTP requests.
 /// </summary>
-public class TelemetryPolicy : PipelinePolicy
+public class UserAgentPolicy : PipelinePolicy
 {
     private const int MaxApplicationIdLength = 24;
     private readonly string _defaultHeader;
 
     /// <summary>
-    /// The package type represented by this <see cref="TelemetryPolicy"/> instance.
+    /// The package type represented by this <see cref="UserAgentPolicy"/> instance.
     /// </summary>
     public Assembly Assembly { get; }
 
     /// <summary>
-    /// The value of the applicationId used to initialize this <see cref="TelemetryPolicy"/> instance.
+    /// The value of the applicationId used to initialize this <see cref="UserAgentPolicy"/> instance.
     /// </summary>
     public string? ApplicationId { get; }
 
     /// <summary>
-    /// Initialize an instance of <see cref="TelemetryPolicy"/> by extracting the name and version information from the <see cref="System.Reflection.Assembly"/> associated with the <paramref name="assembly"/>.
+    /// Initialize an instance of <see cref="UserAgentPolicy"/> by extracting the name and version information from the <see cref="System.Reflection.Assembly"/> associated with the <paramref name="assembly"/>.
     /// </summary>
-    /// <param name="assembly">The <see cref="System.Reflection.Assembly"/> used to generate the package name and version information for the telemetry.</param>
+    /// <param name="assembly">The <see cref="System.Reflection.Assembly"/> used to generate the package name and version information for the user agent.</param>
     /// <param name="applicationId">An optional value to be prepended to the user agent string.</param>
-    public TelemetryPolicy(Assembly assembly, string? applicationId = null)
+    public UserAgentPolicy(Assembly assembly, string? applicationId = null)
     {
         Argument.AssertNotNull(assembly, nameof(assembly));
         if (applicationId?.Length > MaxApplicationIdLength)
---FILE---
@@ -11,9 +11,9 @@
 
 namespace System.ClientModel.Tests.Pipeline;
 
-public class TelemetryPolicyTests : SyncAsyncTestBase
+public class UserAgentPolicyTests : SyncAsyncTestBase
 {
-    public TelemetryPolicyTests(bool isAsync) : base(isAsync)
+    public UserAgentPolicyTests(bool isAsync) : base(isAsync)
     {
     }
 
@@ -32,7 +32,7 @@ public async Task UserAgentTelemetryNotIncludedByDefault()
 
         await pipeline.SendSyncOrAsync(message, IsAsync);
 
-        // User-Agent header should not be present when telemetry policy is not added
+        // User-Agent header should not be present when user agent policy is not added
         Assert.IsFalse(message.Request.Headers.TryGetValue("User-Agent", out _));
     }
 
@@ -52,11 +52,11 @@ public async Task UserAgentTelemetryAddsHeaderWhenPolicyIncluded()
             Transport = transport
         };
 
-        // Library author explicitly adds telemetry policy when creating pipeline
-        var telemetryPolicy = new TelemetryPolicy(Assembly.GetExecutingAssembly());
+        // Library author explicitly adds user agent policy when creating pipeline
+        var userAgentPolicy = new UserAgentPolicy(Assembly.GetExecutingAssembly());
         ClientPipeline pipeline = ClientPipeline.Create(
             options,
-            perCallPolicies: new[] { telemetryPolicy },
+            perCallPolicies: new[] { userAgentPolicy },
             perTryPolicies: ReadOnlySpan<PipelinePolicy>.Empty,
             beforeTransportPolicies: ReadOnlySpan<PipelinePolicy>.Empty);
         PipelineMessage message = pipeline.CreateMessage();
@@ -65,7 +65,7 @@ public async Task UserAgentTelemetryAddsHeaderWhenPolicyIncluded()
 
         await pipeline.SendSyncOrAsync(message, IsAsync);
 
-        // User-Agent header should be present when telemetry policy is included
+        // User-Agent header should be present when user agent policy is included
         Assert.IsNotNull(capturedRequest);
         Assert.IsTrue(capturedRequest!.Headers.TryGetValue("User-Agent", out string? userAgent));
         Assert.IsNotNull(userAgent);
@@ -75,12 +75,12 @@ public async Task UserAgentTelemetryAddsHeaderWhenPolicyIncluded()
     }
 
     [Test]
-    public void TelemetryPolicyGeneratesValidUserAgent()
+    public void UserAgentPolicyGeneratesValidUserAgent()
     {
         Assembly assembly = Assembly.GetExecutingAssembly();
-        TelemetryPolicy telemetryPolicy = new(assembly);
+        UserAgentPolicy userAgentPolicy = new(assembly);
 
-        // Create a mock transport and add telemetry policy to verify behavior
+        // Create a mock transport and add user agent policy to verify behavior
         MockPipelineTransport transport = new("Transport", 200);
         PipelineRequest? capturedRequest = null;
 
@@ -96,14 +96,14 @@ public void TelemetryPolicyGeneratesValidUserAgent()
 
         ClientPipeline pipeline = ClientPipeline.Create(
             options,
-            perCallPolicies: new[] { telemetryPolicy },
+            perCallPolicies: new[] { userAgentPolicy },
             perTryPolicies: ReadOnlySpan<PipelinePolicy>.Empty,
             beforeTransportPolicies: ReadOnlySpan<PipelinePolicy>.Empty);
         PipelineMessage message = pipeline.CreateMessage();
         message.Request.Uri = new Uri("https://example.com");
         message.Request.Method = "GET";
 
-        // Send through pipeline to test telemetry functionality
+        // Send through pipeline to test user agent functionality
         pipeline.Send(message);
 
         Assert.IsNotNull(capturedRequest);
@@ -121,14 +121,14 @@ public void TelemetryPolicyGeneratesValidUserAgent()
     }
 
     [Test]
-    public void TelemetryPolicyWithApplicationId()
+    public void UserAgentPolicyWithApplicationId()
     {
         Assembly assembly = Assembly.GetExecutingAssembly();
         string applicationId = "TestApp/2.0";
-        TelemetryPolicy telemetryPolicy = new(assembly, applicationId);
+        UserAgentPolicy userAgentPolicy = new(assembly, applicationId);
 
         // Verify the application ID is used by checking the properties
-        Assert.AreEqual(applicationId, telemetryPolicy.ApplicationId);
+        Assert.AreEqual(applicationId, userAgentPolicy.ApplicationId);
 
         // Also verify by processing a message and checking the header through the pipeline
         MockPipelineTransport transport = new("Transport", 200);
@@ -146,7 +146,7 @@ public void TelemetryPolicyWithApplicationId()
 
         ClientPipeline pipeline = ClientPipeline.Create(
             options,
-            perCallPolicies: new[] { telemetryPolicy },
+            perCallPolicies: new[] { userAgentPolicy },
             perTryPolicies: ReadOnlySpan<PipelinePolicy>.Empty,
             beforeTransportPolicies: ReadOnlySpan<PipelinePolicy>.Empty);
         PipelineMessage message = pipeline.CreateMessage();
@@ -161,18 +161,18 @@ public void TelemetryPolicyWithApplicationId()
     }
 
     [Test]
-    public void TelemetryPolicyThrowsForLongApplicationId()
+    public void UserAgentPolicyThrowsForLongApplicationId()
     {
         Assembly assembly = Assembly.GetExecutingAssembly();
         string longApplicationId = new string('a', 30); // More than 24 characters
 
-        Assert.Throws<ArgumentOutOfRangeException>(() => new TelemetryPolicy(assembly, longApplicationId));
+        Assert.Throws<ArgumentOutOfRangeException>(() => new UserAgentPolicy(assembly, longApplicationId));
     }
 
     [Test]
-    public void TelemetryPolicyThrowsForNullAssembly()
+    public void UserAgentPolicyThrowsForNullAssembly()
     {
-        Assert.Throws<ArgumentNullException>(() => new TelemetryPolicy(null!));
+        Assert.Throws<ArgumentNullException>(() => new UserAgentPolicy(null!));
     }
 
     [Test]
@@ -181,7 +181,7 @@ public void GenerateUserAgentString_ProducesValidUserAgent()
         Assembly assembly = Assembly.GetExecutingAssembly();
 
         // Test without application ID
-        string userAgent = TelemetryPolicy.GenerateUserAgentString(assembly);
+        string userAgent = UserAgentPolicy.GenerateUserAgentString(assembly);
         Assert.IsNotNull(userAgent);
         Assert.IsNotEmpty(userAgent);
 
@@ -200,7 +200,7 @@ public void GenerateUserAgentString_WithApplicationId_ProducesValidUserAgent()
         Assembly assembly = Assembly.GetExecutingAssembly();
         string applicationId = "TestApp/1.0";
 
-        string userAgent = TelemetryPolicy.GenerateUserAgentString(assembly, applicationId);
+        string userAgent = UserAgentPolicy.GenerateUserAgentString(assembly, applicationId);
         Assert.IsNotNull(userAgent);
         Assert.IsNotEmpty(userAgent);
 
---FILE---
@@ -102,6 +102,8 @@ MapsClientOptions options = new()
 Library authors can add User-Agent headers to their client requests by including a `UserAgentPolicy` in the client pipeline. This policy automatically generates headers containing the client library name, version, and platform information.
 
 ```C# Snippet:ConfigurationUserAgent
+MapsClientOptions options = new();
+
 // In a library's client class constructor:
 var userAgentPolicy = new UserAgentPolicy(Assembly.GetExecutingAssembly());
 ClientPipeline pipeline = ClientPipeline.Create(
@@ -112,7 +114,7 @@ ClientPipeline pipeline = ClientPipeline.Create(
 
 // With custom application ID:
 var customUserAgent = new UserAgentPolicy(Assembly.GetExecutingAssembly(), "MyApp/1.0");
-ClientPipeline pipeline = ClientPipeline.Create(
+ClientPipeline pipeline2 = ClientPipeline.Create(
     options,
     perCallPolicies: new[] { customUserAgent }, 
     perTryPolicies: ReadOnlySpan<PipelinePolicy>.Empty,
---FILE---
@@ -5,6 +5,7 @@
 using System.Collections.Generic;
 using System.Diagnostics;
 using System.Net.Http;
+using System.Reflection;
 using System.Threading.Tasks;
 using Maps;
 using NUnit.Framework;
@@ -116,4 +117,29 @@ public void ConfigurationCustomHttpClient()
         };
         #endregion
     }
+
+    [Test]
+    [Ignore("Used for documentation")]
+    public void ConfigurationUserAgent()
+    {
+        #region Snippet:ConfigurationUserAgent
+        MapsClientOptions options = new();
+        
+        // In a library's client class constructor:
+        var userAgentPolicy = new UserAgentPolicy(Assembly.GetExecutingAssembly());
+        ClientPipeline pipeline = ClientPipeline.Create(
+            options, 
+            perCallPolicies: new[] { userAgentPolicy },
+            perTryPolicies: ReadOnlySpan<PipelinePolicy>.Empty,
+            beforeTransportPolicies: ReadOnlySpan<PipelinePolicy>.Empty);
+
+        // With custom application ID:
+        var customUserAgent = new UserAgentPolicy(Assembly.GetExecutingAssembly(), "MyApp/1.0");
+        ClientPipeline pipeline2 = ClientPipeline.Create(
+            options,
+            perCallPolicies: new[] { customUserAgent }, 
+            perTryPolicies: ReadOnlySpan<PipelinePolicy>.Empty,
+            beforeTransportPolicies: ReadOnlySpan<PipelinePolicy>.Empty);
+        #endregion
+    }
 }
---FILE---
@@ -124,11 +124,11 @@ public void ConfigurationUserAgent()
     {
         #region Snippet:ConfigurationUserAgent
         MapsClientOptions options = new();
-        
+
         // In a library's client class constructor:
         var userAgentPolicy = new UserAgentPolicy(Assembly.GetExecutingAssembly());
         ClientPipeline pipeline = ClientPipeline.Create(
-            options, 
+            options,
             perCallPolicies: new[] { userAgentPolicy },
             perTryPolicies: ReadOnlySpan<PipelinePolicy>.Empty,
             beforeTransportPolicies: ReadOnlySpan<PipelinePolicy>.Empty);
@@ -137,7 +137,7 @@ public void ConfigurationUserAgent()
         var customUserAgent = new UserAgentPolicy(Assembly.GetExecutingAssembly(), "MyApp/1.0");
         ClientPipeline pipeline2 = ClientPipeline.Create(
             options,
-            perCallPolicies: new[] { customUserAgent }, 
+            perCallPolicies: new[] { customUserAgent },
             perTryPolicies: ReadOnlySpan<PipelinePolicy>.Empty,
             beforeTransportPolicies: ReadOnlySpan<PipelinePolicy>.Empty);
         #endregion
---FILE---
@@ -440,7 +440,7 @@ public void SetHeader(string name, string value) { }
     }
     public partial class UserAgentPolicy : System.ClientModel.Primitives.PipelinePolicy
     {
-        public UserAgentPolicy(System.Reflection.Assembly assembly, string? applicationId = null) { }
+        public UserAgentPolicy(System.Reflection.Assembly callerAssembly, string? applicationId = null) { }
         public string? ApplicationId { get { throw null; } }
         public System.Reflection.Assembly Assembly { get { throw null; } }
         public static string GenerateUserAgentString(System.Reflection.Assembly clientAssembly, string? applicationId = null) { throw null; }
---FILE---
@@ -438,7 +438,7 @@ public void SetHeader(string name, string value) { }
     }
     public partial class UserAgentPolicy : System.ClientModel.Primitives.PipelinePolicy
     {
-        public UserAgentPolicy(System.Reflection.Assembly assembly, string? applicationId = null) { }
+        public UserAgentPolicy(System.Reflection.Assembly callerAssembly, string? applicationId = null) { }
         public string? ApplicationId { get { throw null; } }
         public System.Reflection.Assembly Assembly { get { throw null; } }
         public static string GenerateUserAgentString(System.Reflection.Assembly clientAssembly, string? applicationId = null) { throw null; }
---FILE---
@@ -31,21 +31,21 @@ public class UserAgentPolicy : PipelinePolicy
     public string? ApplicationId { get; }
 
     /// <summary>
-    /// Initialize an instance of <see cref="UserAgentPolicy"/> by extracting the name and version information from the <see cref="System.Reflection.Assembly"/> associated with the <paramref name="assembly"/>.
+    /// Initialize an instance of <see cref="UserAgentPolicy"/> by extracting the name and version information from the <see cref="System.Reflection.Assembly"/> associated with the <paramref name="callerAssembly"/>.
     /// </summary>
-    /// <param name="assembly">The <see cref="System.Reflection.Assembly"/> used to generate the package name and version information for the user agent.</param>
+    /// <param name="callerAssembly">The <see cref="System.Reflection.Assembly"/> used to generate the package name and version information for the user agent.</param>
     /// <param name="applicationId">An optional value to be prepended to the user agent string.</param>
-    public UserAgentPolicy(Assembly assembly, string? applicationId = null)
+    public UserAgentPolicy(Assembly callerAssembly, string? applicationId = null)
     {
-        Argument.AssertNotNull(assembly, nameof(assembly));
+        Argument.AssertNotNull(callerAssembly, nameof(callerAssembly));
         if (applicationId?.Length > MaxApplicationIdLength)
         {
             throw new ArgumentOutOfRangeException(nameof(applicationId), $"{nameof(applicationId)} must be shorter than {MaxApplicationIdLength + 1} characters");
         }
 
-        Assembly = assembly;
+        Assembly = callerAssembly;
         ApplicationId = applicationId;
-        _defaultHeader = GenerateUserAgentString(assembly, applicationId);
+        _defaultHeader = GenerateUserAgentString(callerAssembly, applicationId);
     }
 
     /// <summary>
---FILE---
@@ -443,7 +443,7 @@ public partial class UserAgentPolicy : System.ClientModel.Primitives.PipelinePol
         public UserAgentPolicy(System.Reflection.Assembly callerAssembly, string? applicationId = null) { }
         public string? ApplicationId { get { throw null; } }
         public System.Reflection.Assembly Assembly { get { throw null; } }
-        public static string GenerateUserAgentString(System.Reflection.Assembly clientAssembly, string? applicationId = null) { throw null; }
+        public static string GenerateUserAgentString(System.Reflection.Assembly callerAssembly, string? applicationId = null) { throw null; }
         public override void Process(System.ClientModel.Primitives.PipelineMessage message, System.Collections.Generic.IReadOnlyList<System.ClientModel.Primitives.PipelinePolicy> pipeline, int currentIndex) { }
         public override System.Threading.Tasks.ValueTask ProcessAsync(System.ClientModel.Primitives.PipelineMessage message, System.Collections.Generic.IReadOnlyList<System.ClientModel.Primitives.PipelinePolicy> pipeline, int currentIndex) { throw null; }
     }
---FILE---
@@ -441,7 +441,7 @@ public partial class UserAgentPolicy : System.ClientModel.Primitives.PipelinePol
         public UserAgentPolicy(System.Reflection.Assembly callerAssembly, string? applicationId = null) { }
         public string? ApplicationId { get { throw null; } }
         public System.Reflection.Assembly Assembly { get { throw null; } }
-        public static string GenerateUserAgentString(System.Reflection.Assembly clientAssembly, string? applicationId = null) { throw null; }
+        public static string GenerateUserAgentString(System.Reflection.Assembly callerAssembly, string? applicationId = null) { throw null; }
         public override void Process(System.ClientModel.Primitives.PipelineMessage message, System.Collections.Generic.IReadOnlyList<System.ClientModel.Primitives.PipelinePolicy> pipeline, int currentIndex) { }
         public override System.Threading.Tasks.ValueTask ProcessAsync(System.ClientModel.Primitives.PipelineMessage message, System.Collections.Generic.IReadOnlyList<System.ClientModel.Primitives.PipelinePolicy> pipeline, int currentIndex) { throw null; }
     }
---FILE---
@@ -81,21 +81,21 @@ private void AddUserAgentHeader(PipelineMessage message)
     /// <summary>
     /// Generates a user agent string from the provided assembly and optional application ID.
     /// </summary>
-    /// <param name="clientAssembly">The client assembly to extract name and version information from.</param>
+    /// <param name="callerAssembly">The caller assembly to extract name and version information from.</param>
     /// <param name="applicationId">An optional application ID to prepend to the user agent string.</param>
     /// <returns>A formatted user agent string.</returns>
-    public static string GenerateUserAgentString(Assembly clientAssembly, string? applicationId = null)
+    public static string GenerateUserAgentString(Assembly callerAssembly, string? applicationId = null)
     {
-        AssemblyInformationalVersionAttribute? versionAttribute = clientAssembly.GetCustomAttribute<AssemblyInformationalVersionAttribute>();
+        AssemblyInformationalVersionAttribute? versionAttribute = callerAssembly.GetCustomAttribute<AssemblyInformationalVersionAttribute>();
         if (versionAttribute == null)
         {
             throw new InvalidOperationException(
-                $"{nameof(AssemblyInformationalVersionAttribute)} is required on client SDK assembly '{clientAssembly.FullName}'.");
+                $"{nameof(AssemblyInformationalVersionAttribute)} is required on client SDK assembly '{callerAssembly.FullName}'.");
         }
 
         string version = versionAttribute.InformationalVersion;
 
-        string assemblyName = clientAssembly.GetName().Name!;
+        string assemblyName = callerAssembly.GetName().Name!;
 
         int hashSeparator = version.IndexOf('+');
         if (hashSeparator != -1)
---FILE---
@@ -190,6 +190,9 @@ private static string EscapeProductInformation(string productInfo)
     /// <returns>True if the string contains non-ASCII characters, false otherwise.</returns>
     private static bool ContainsNonAscii(string value)
     {
+#if NET8_0_OR_GREATER
+        return !System.Text.Ascii.IsValid(value);
+#else
         foreach (char c in value)
         {
             if ((int)c > 0x7f)
@@ -198,5 +201,6 @@ private static bool ContainsNonAscii(string value)
             }
         }
         return false;
+#endif
     }
 }
\ No newline at end of file

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The PR description accurately describes the addition of UserAgent telemetry support through TelemetryPolicy, and the code changes implement exactly this functionality with opt-in design, standard format, and proper integration into the pipeline.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The implementation matches the description: TelemetryPolicy adds User-Agent headers, TelemetryDetails generates the strings, opt-in via EnableUserAgentTelemetry property, and comprehensive tests validate the behavior.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR description accurately reflects the code changes - the core feature of adding UserAgent telemetry support is fully implemented as described, with proper opt-in mechanism and standard formatting.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
