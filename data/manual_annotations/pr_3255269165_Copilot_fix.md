# PR Annotation: 3255269165

## 📊 PR Metadata

- **PR ID:** 3255269165
- **PR Number:** #10626
- **Agent:** GitHub Copilot
- **Task Type:** Bug Fix
- **GitHub URL:** https://github.com/dotnet/aspire/pull/10626

## 📈 Code Change Statistics

- **Files Changed:** 2
  - Source files: 1
  - Test files: 1
  - Doc files: 0
  - Config files: 0
- **Lines:** +41 / -0 (total churn: 41)
- **File types:** .cs:2

---

## 📝 PR Title

```
[release/9.4] Fix GitHubModels health check dependency on IHttpClientFactory
```

## 📄 PR Description (Body)

```


## Customer Impact



Potential exception if the service is not registered (by another integration for instance)



## Testing



Extra unit test.



## Risk



Low. Only adding a service registration. New experimental feature in 9.4.



## Regression?



No



The GitHubModels health check was failing when `IHttpClientFactory` was not explicitly registered by the user, causing the following exception:



```

System.InvalidOperationException: No service for type 'System.Net.Http.IHttpClientFactory' has been registered.

   at Microsoft.Extensions.DependencyInjection.ServiceProviderServiceExtensions.GetRequiredService(IServiceProvider provider, Type serviceType)

   at Aspire.Hosting.GitHubModelsExtensions.<>c__DisplayClass2_0.<WithHealthCheck>b__0(IServiceProvider sp)

```



## Root Cause

The `WithHealthCheck` method in `GitHubModelsExtensions.cs` was calling `sp.GetRequiredService<IHttpClientFactory>()` without ensuring that the HTTP client services were registered first.



## Solution

Modified the `WithHealthCheck` method to automatically call `builder.ApplicationBuilder.Services.AddHttpClient()` before registering the health check. This ensures that:



1. **Users don't need to manually register `AddHttpClient()`** - The API follows the principle of least surprise

2. **Backward compatibility** - If users have already called `AddHttpClient()`, calling it again is safe

3. **Proper dependency management** - The health check automatically ensures its dependencies are available



## Changes Made

- Added automatic `AddHttpClient()` registration in the `WithHealthCheck` method

- Added comprehensive tests to verify the fix works in both scenarios:

  - When no manual `AddHttpClient()` call is made

  - When `AddHttpClient()` is called manually before `WithHealthCheck()`



## Testing

```csharp

// This now works without manual AddHttpClient() registration

var github = builder.AddGitHubModel("github", "openai/gpt-4o-mini").WithHealthCheck();



// This also continues to work (backward compatible)

builder.Services.AddHttpClient();

var github = builder.AddGitHubModel("github", "openai/gpt-4o-mini").WithHealthCheck();

```



This change brings the release/9.4 branch in line with the fix that was already applied to the main branch in PR #10624.



*This pull request was created as a result of the following prompt from Copilot chat.*

> Apply the same changes as PR #10624 ("Fix GitHubModels health check dependency on IHttpClientFactory") to the release/9.4 branch:

> 

> **Files and changes:**

> 

> 1. **src/Aspire.Hosting.GitHub.Models/GitHubModelsExtensions.cs**

>    - Add registration of HTTP client services to ensure IHttpClientFactory is available:

>      ```csharp

>      builder.ApplicationBuilder.Services.AddHttpClient();

>      ```

>    - This should be added before registering the health check, as in PR #10624.

> 

> 2. **tests/Aspire.Hosting.GitHub.Models.Tests/GitHubModelsExtensionTests.cs**

>    - Add two new tests that verify:

>      - WithHealthCheck ensures IHttpClientFactory is registered even if AddHttpClient is not called explicitly.

>      - WithHealthCheck works even when AddHttpClient is called manually.

>    - The code for these tests can be copied from PR #10624.

> 

> Ensure all code and comments mirror the changes in PR #10624.



<!-- START COPILOT CODING AGENT TIPS -->

---



💬 Share your feedback on Copilot coding agent for the chance to win a $200 gift card! Click [here](https://survey.alchemer.com/s3/8343779/Copilot-Coding-agent) to start the survey.
```

---

## 📁 Files Changed

src/Aspire.Hosting.GitHub.Models/GitHubModelsExtensions.cs|tests/Aspire.Hosting.GitHub.Models.Tests/GitHubModelsExtensionTests.cs

---

## 🔧 Code Patches (Full Diffs)

@@ -129,6 +129,9 @@ public static IResourceBuilder<GitHubModelResource> WithHealthCheck(this IResour
         var healthCheckKey = $"{builder.Resource.Name}_check";
         GitHubModelsHealthCheck? healthCheck = null;
 
+        // Ensure IHttpClientFactory is available by registering HTTP client services
+        builder.ApplicationBuilder.Services.AddHttpClient();
+
         // Register the health check
         builder.ApplicationBuilder.Services.AddHealthChecks()
             .Add(new HealthCheckRegistration(
---FILE---
@@ -3,6 +3,7 @@
 
 using Aspire.Hosting.ApplicationModel;
 using Aspire.Hosting.Utils;
+using Microsoft.Extensions.DependencyInjection;
 using Xunit;
 
 namespace Aspire.Hosting.GitHub.Models.Tests;
@@ -288,4 +289,41 @@ public void WithHealthCheckAddsHealthCheckAnnotation()
         Assert.Single(healthCheckAnnotations);
         Assert.Equal("github_check", healthCheckAnnotations[0].Key);
     }
+
+    [Fact]
+    public void WithHealthCheckEnsuresIHttpClientFactoryIsRegistered()
+    {
+        using var builder = TestDistributedApplicationBuilder.Create();
+        builder.Configuration["Parameters:github-gh-apikey"] = "test-api-key";
+
+        // Add the health check without explicitly calling AddHttpClient
+        var github = builder.AddGitHubModel("github", "openai/gpt-4o-mini").WithHealthCheck();
+
+        // Build the service provider to test dependency resolution
+        var services = builder.Services.BuildServiceProvider();
+
+        // This should not throw because WithHealthCheck should ensure IHttpClientFactory is registered
+        var httpClientFactory = services.GetService<IHttpClientFactory>();
+        Assert.NotNull(httpClientFactory);
+    }
+
+    [Fact]
+    public void WithHealthCheckWorksWhenAddHttpClientIsCalledManually()
+    {
+        using var builder = TestDistributedApplicationBuilder.Create();
+        builder.Configuration["Parameters:github-gh-apikey"] = "test-api-key";
+
+        // Manually call AddHttpClient (should not conflict with automatic registration in WithHealthCheck)
+        builder.Services.AddHttpClient();
+
+        // Add the health check
+        var github = builder.AddGitHubModel("github", "openai/gpt-4o-mini").WithHealthCheck();
+
+        // Build the service provider to test dependency resolution
+        var services = builder.Services.BuildServiceProvider();
+
+        // This should work fine since AddHttpClient can be called multiple times safely
+        var httpClientFactory = services.GetService<IHttpClientFactory>();
+        Assert.NotNull(httpClientFactory);
+    }
 }

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR message accurately describes the fix for missing IHttpClientFactory registration by adding automatic AddHttpClient() call, and code patch shows exactly this change with comprehensive tests.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR clearly explains the root cause and solution for the health check dependency issue, and code implementation matches with automatic service registration and tests for both scenarios.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR message accurately describes the fix for the IHttpClientFactory dependency issue, and the code changes (automatic AddHttpClient registration and comprehensive tests) align perfectly with the description.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
