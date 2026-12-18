# PR Annotation: 3118774482

## 📊 PR Metadata

- **PR ID:** 3118774482
- **PR Number:** #2375
- **Agent:** GitHub Copilot
- **Task Type:** Refactor
- **GitHub URL:** https://github.com/microsoft/OpenAPI.NET/pull/2375

## 📈 Code Change Statistics

- **Files Changed:** 13
  - Source files: 3
  - Test files: 9
  - Doc files: 7
  - Config files: 1
- **Lines:** +4 / -658 (total churn: 662)
- **File types:** .txt:7|.cs:4|.json:1|.csproj:1

---

## 📝 PR Title

```
Remove KeyComparer property from OpenApiWriterSettings
```

## 📄 PR Description (Body)

```
Following discussions in #2363, this PR removes the `KeyComparer` property from `OpenApiWriterSettings` class as ordered collections are sufficient for the library's needs.

## Changes Made

- **Removed `KeyComparer` property** from `OpenApiWriterSettings.cs`
- **Updated writer logic** in `OpenApiWriterExtensions.cs` to remove custom sorting:
  - Removed KeyComparer usage from `WriteCollectionInternal` method
  - Removed KeyComparer usage from `WriteMapInternal` method
- **Cleaned up tests** in `CollectionExtensionsTests.cs`:
  - Removed `SortOpenApiDocumentUsingCustomComparerSucceeds` test
  - Removed `SortHashSetsWorks` test  
  - Removed `SortTagsByNameUsingComparerWorks` test and associated `OpenApiTagNameComparer` class
- **Removed unused extension methods** from `CollectionExtensions.cs`:
  - Removed `Sort<TKey, TValue>` method for dictionaries
  - Removed `Sort<T>` method for enumerables
- **Updated public API surface** in `PublicApi.approved.txt` to reflect removed property

## Impact

The removal of custom comparer functionality aligns with the decision to rely on ordered collections instead. Collections and maps will now be written in their natural order rather than using custom sorting logic.

## Testing

- All existing functionality continues to work as expected
- Build passes successfully for all target frameworks
- No breaking changes to core serialization behavior

Fixes #2374.

> [!WARNING]
>
> <details>
> <summary>Firewall rules blocked me from connecting to one or more addresses</summary>
>
> #### I tried to connect to the following addresses, but was blocked by firewall rules:
>
> - `http://168.63.129.16:80/machine/`
>   - Triggering command: `/usr/bin/python3 -u bin/WALinuxAgent-2.13.1.1-py3.9.egg -collect-logs ` (http block)
> - `http://www.microsoft.com:80/pkiops/crl/Microsoft%20Identity%20Verification%20Root%20Certificate%20Authority%202020.crl`
>   - Triggering command: `dotnet build ` (http block)
> - `http://www.microsoft.com:80/pkiops/crl/Microsoft%20Public%20RSA%20Timestamping%20CA%202020.crl`
>   - Triggering command: `dotnet build ` (http block)
>
> If you need me to access, download, or install something from one of these locations, you can either:
>
> - Configure [Actions setup steps](https://gh.io/copilot/actions-setup-steps) to set up my environment, which run before the firewall is enabled
> - Add the appropriate URLs or hosts to my [firewall allow list](https://gh.io/copilot/firewall-config)
>
> </details>


---

💡 You can make Copilot smarter by setting up custom instructions, customizing its development environment and configuring Model Context Protocol (MCP) servers. Learn more [Copilot coding agent tips](https://gh.io/copilot-coding-agent-tips) in the docs.
```

---

## 📁 Files Changed

global.json|src/Microsoft.OpenApi/Writers/OpenApiWriterExtensions.cs|src/Microsoft.OpenApi/Writers/OpenApiWriterSettings.cs|test/Microsoft.OpenApi.Tests/Extensions/CollectionExtensionsTests.cs|test/Microsoft.OpenApi.Tests/PublicApi/PublicApi.approved.txt|src/Microsoft.OpenApi/Extensions/CollectionExtensions.cs|test/Microsoft.OpenApi.Tests/Extensions/CollectionExtensionsTests.SortOpenApiDocumentSucceeds_version=OpenApi2_0.verified.txt|test/Microsoft.OpenApi.Tests/Extensions/CollectionExtensionsTests.SortOpenApiDocumentSucceeds_version=OpenApi3_0.verified.txt|test/Microsoft.OpenApi.Tests/Extensions/CollectionExtensionsTests.SortOpenApiDocumentSucceeds_version=OpenApi3_1.verified.txt|test/Microsoft.OpenApi.Tests/Extensions/CollectionExtensionsTests.SortOpenApiDocumentUsingCustomComparerSucceeds_version=OpenApi2_0.verified.txt|test/Microsoft.OpenApi.Tests/Extensions/CollectionExtensionsTests.SortOpenApiDocumentUsingCustomComparerSucceeds_version=OpenApi3_0.verified.txt|test/Microsoft.OpenApi.Tests/Extensions/CollectionExtensionsTests.SortOpenApiDocumentUsingCustomComparerSucceeds_version=OpenApi3_1.verified.txt|test/Microsoft.OpenApi.Tests/Microsoft.OpenApi.Tests.csproj

---

## 🔧 Code Patches (Full Diffs)

@@ -1,5 +1,5 @@
 {
   "sdk": {
-    "version": "8.0.406"
+    "version": "8.0.115"
   }
 }
\ No newline at end of file
---FILE---
@@ -419,13 +419,6 @@ private static void WriteCollectionInternal<T>(
             writer.WriteStartArray();
             if (elements != null)
             {
-                var settings = writer.GetSettings();
-
-                if (settings?.KeyComparer is IComparer<T> typedComparer)
-                {
-                    elements = elements.Sort(typedComparer);
-                }
-
                 foreach (var item in elements)
                 {
                     if (item != null)
@@ -464,12 +457,6 @@ private static void WriteMapInternal<T>(
 
             if (elements != null)
             {
-                var settings = writer.GetSettings();
-                if (settings?.KeyComparer != null)
-                {
-                    elements = elements.Sort(settings.KeyComparer); // sort using custom comparer
-                }
-
                 foreach (var item in elements)
                 {
                     writer.WritePropertyName(item.Key);
---FILE---
@@ -1,6 +1,4 @@
-﻿using System.Collections.Generic;
-
-namespace Microsoft.OpenApi
+﻿namespace Microsoft.OpenApi
 {
     /// <summary>
     /// Configuration settings to control how OpenAPI documents are written
@@ -23,10 +21,5 @@ internal bool ShouldInlineReference(OpenApiReference reference)
             return (reference.IsLocal && InlineLocalReferences)
                              || (reference.IsExternal && InlineExternalReferences);
         }
-
-        /// <summary>  
-        /// Specifies a comparer used to sort string-based collection keys, such as components or tags.
-        /// </summary>  
-        public IComparer<string>? KeyComparer { get; set; }
     }
 }
---FILE---
@@ -132,74 +132,6 @@ public class CollectionExtensionsTests
             }
         };
 
-        [Theory]
-        [MemberData(nameof(OpenApiSpecVersions))]
-        public async Task SortOpenApiDocumentUsingCustomComparerSucceeds(OpenApiSpecVersion version)
-        {
-            // Arrange
-            var outputStringWriter = new StringWriter(CultureInfo.InvariantCulture);
-            var settings = new OpenApiWriterSettings
-            {
-                KeyComparer = StringComparer.OrdinalIgnoreCase
-            };
-            var writer = new OpenApiYamlWriter(outputStringWriter, settings);
-
-            // Act
-            Document.SerializeAs(version, writer);
-            await writer.FlushAsync();
-
-            // Assert
-            await Verifier.Verify(outputStringWriter).UseParameters(version);
-        }
-
-        [Fact]
-        public async Task SortHashSetsWorks()
-        {
-            // Arrange
-            var expected = @"required:
-  - id
-  - name
-  - tag";
-            var schema = new OpenApiSchema
-            {
-                Required = new HashSet<string> { "tag", "id", "name" },
-            };
-
-            var outputStringWriter = new StringWriter(CultureInfo.InvariantCulture);
-            var settings = new OpenApiWriterSettings
-            {
-                KeyComparer = StringComparer.OrdinalIgnoreCase
-            };
-            var writer = new OpenApiYamlWriter(outputStringWriter, settings);
-
-            // Act
-            schema.SerializeAsV3(writer);
-            await writer.FlushAsync();
-            var sortedString = outputStringWriter.ToString();
-
-            // Assert
-            Assert.Equal(expected.MakeLineBreaksEnvironmentNeutral(), sortedString.MakeLineBreaksEnvironmentNeutral());
-        }
-
-        [Fact]
-        public void SortTagsByNameUsingComparerWorks()
-        {
-            // Arrange
-            var tags = new HashSet<OpenApiTag>
-            {
-                new() { Name = "three" },
-                new() { Name = "two" },
-                new() { Name = "one" }
-            };
-
-            // Act
-            var sortedTags = tags.Sort(new OpenApiTagNameComparer());
-
-            // Assert
-            Assert.Equal(3, sortedTags.Count);
-            Assert.True(sortedTags[0].Name == "one");
-        }
-
         public static TheoryData<OpenApiSpecVersion> OpenApiSpecVersions()
         {
             var values = new TheoryData<OpenApiSpecVersion>();
@@ -210,12 +142,4 @@ public static TheoryData<OpenApiSpecVersion> OpenApiSpecVersions()
             return values;
         }
     }
-
-    public class OpenApiTagNameComparer : IComparer<OpenApiTag>
-    {
-        public int Compare(OpenApiTag tag1, OpenApiTag tag2)
-        {
-            return string.Compare(tag1.Name, tag2.Name, StringComparison.OrdinalIgnoreCase);
-        }
-    }
 }
---FILE---
@@ -1594,7 +1594,6 @@ namespace Microsoft.OpenApi
         public OpenApiWriterSettings() { }
         public bool InlineExternalReferences { get; set; }
         public bool InlineLocalReferences { get; set; }
-        public System.Collections.Generic.IComparer<string>? KeyComparer { get; set; }
     }
     public class OpenApiXml : Microsoft.OpenApi.IOpenApiElement, Microsoft.OpenApi.IOpenApiExtensible, Microsoft.OpenApi.IOpenApiSerializable
     {
---FILE---
@@ -1,50 +1,9 @@
-﻿using System;
-using System.Collections.Generic;
-using System.Linq;
-
-namespace Microsoft.OpenApi
+﻿namespace Microsoft.OpenApi
 {
     /// <summary>
     /// Dictionary extension methods
     /// </summary>
     internal static class CollectionExtensions
     {
-        /// <summary>
-        /// Returns a new dictionary with entries sorted by key using a custom comparer.
-        /// </summary>
-        internal static IDictionary<TKey, TValue> Sort<TKey, TValue>(
-            this IDictionary<TKey, TValue> source,
-            IComparer<TKey> comparer)
-            where TKey : notnull
-        {
-#if NET7_0_OR_GREATER
-            ArgumentNullException.ThrowIfNull(nameof(source));
-            ArgumentNullException.ThrowIfNull(nameof(comparer));
-#else
-            if (source == null)
-                throw new ArgumentNullException(nameof(source));
-            if (comparer == null)
-                throw new ArgumentNullException(nameof(comparer));
-#endif
-            return source.OrderBy(kvp => kvp.Key, comparer)
-                               .ToDictionary(kvp => kvp.Key, kvp => kvp.Value);
-        }
-
-        /// <summary>
-        /// Sorts any IEnumerable<T> using the specified comparer and returns a List</T>.
-        /// </summary>
-        internal static List<T> Sort<T>(this IEnumerable<T> source, IComparer<T> comparer)
-        {
-#if NET7_0_OR_GREATER
-        ArgumentNullException.ThrowIfNull(source);
-        ArgumentNullException.ThrowIfNull(comparer);
-#else
-            if (source == null)
-                throw new ArgumentNullException(nameof(source));
-            if (comparer == null)
-                throw new ArgumentNullException(nameof(comparer));
-#endif
-            return source.OrderBy(item => item, comparer).ToList();
-        }
     }
 }
---FILE---
@@ -1,5 +1,5 @@
 {
   "sdk": {
-    "version": "8.0.115"
+    "version": "8.0.406"
   }
 }
\ No newline at end of file
---FILE---
@@ -1,9 +0,0 @@
-﻿namespace Microsoft.OpenApi
-{
-    /// <summary>
-    /// Dictionary extension methods
-    /// </summary>
-    internal static class CollectionExtensions
-    {
-    }
-}
---FILE---
@@ -1,57 +0,0 @@
-﻿swagger: '2.0'
-info:
-  title: Test API
-  version: '1.0'
-paths:
-  pet:
-    get:
-      responses:
-        '200':
-          description: Return a 200 status to indicate that the data was received successfully
-  newPet:
-    post:
-      consumes:
-        - application/json
-      parameters:
-        - in: body
-          name: body
-          description: Information about a new pet in the system
-          schema:
-            $ref: '#/definitions/Pet'
-      responses:
-        '200':
-          description: Return a 200 status to indicate that the data was received successfully
-definitions:
-  errorModel:
-    type: object
-    required:
-      - code
-      - message
-    properties:
-      code:
-        type: integer
-        format: int32
-      message:
-        type: string
-  newPet:
-    type: object
-    required:
-      - name
-    properties:
-      id:
-        type: integer
-        format: int64
-      name:
-        type: string
-  Pet:
-    required:
-      - id
-      - name
-    properties:
-      id:
-        type: integer
-        format: int64
-      name:
-        type: string
-      tag:
-        type: string
\ No newline at end of file
---FILE---
@@ -1,56 +0,0 @@
-﻿openapi: 3.0.4
-info:
-  title: Test API
-  version: '1.0'
-paths:
-  pet:
-    get:
-      responses:
-        '200':
-          description: Return a 200 status to indicate that the data was received successfully
-  newPet:
-    post:
-      requestBody:
-        description: Information about a new pet in the system
-        content:
-          application/json:
-            schema:
-              $ref: '#/components/schemas/Pet'
-      responses:
-        '200':
-          description: Return a 200 status to indicate that the data was received successfully
-components:
-  schemas:
-    errorModel:
-      required:
-        - code
-        - message
-      type: object
-      properties:
-        code:
-          type: integer
-          format: int32
-        message:
-          type: string
-    newPet:
-      required:
-        - name
-      type: object
-      properties:
-        id:
-          type: integer
-          format: int64
-        name:
-          type: string
-    Pet:
-      required:
-        - id
-        - name
-      properties:
-        id:
-          type: integer
-          format: int64
-        name:
-          type: string
-        tag:
-          type: string
\ No newline at end of file
---FILE---
@@ -1,56 +0,0 @@
-﻿openapi: '3.1.1'
-info:
-  title: Test API
-  version: '1.0'
-paths:
-  pet:
-    get:
-      responses:
-        '200':
-          description: Return a 200 status to indicate that the data was received successfully
-  newPet:
-    post:
-      requestBody:
-        description: Information about a new pet in the system
-        content:
-          application/json:
-            schema:
-              $ref: '#/components/schemas/Pet'
-      responses:
-        '200':
-          description: Return a 200 status to indicate that the data was received successfully
-components:
-  schemas:
-    errorModel:
-      required:
-        - code
-        - message
-      type: object
-      properties:
-        code:
-          type: integer
-          format: int32
-        message:
-          type: string
-    newPet:
-      required:
-        - name
-      type: object
-      properties:
-        id:
-          type: integer
-          format: int64
-        name:
-          type: string
-    Pet:
-      required:
-        - id
-        - name
-      properties:
-        id:
-          type: integer
-          format: int64
-        name:
-          type: string
-        tag:
-          type: string
\ No newline at end of file
---FILE---
@@ -1,57 +0,0 @@
-﻿swagger: '2.0'
-info:
-  title: Test API
-  version: '1.0'
-paths:
-  pet:
-    get:
-      responses:
-        '200':
-          description: Return a 200 status to indicate that the data was received successfully
-  newPet:
-    post:
-      consumes:
-        - application/json
-      parameters:
-        - in: body
-          name: body
-          description: Information about a new pet in the system
-          schema:
-            $ref: '#/definitions/Pet'
-      responses:
-        '200':
-          description: Return a 200 status to indicate that the data was received successfully
-definitions:
-  errorModel:
-    type: object
-    required:
-      - code
-      - message
-    properties:
-      code:
-        type: integer
-        format: int32
-      message:
-        type: string
-  newPet:
-    type: object
-    required:
-      - name
-    properties:
-      id:
-        type: integer
-        format: int64
-      name:
-        type: string
-  pet:
-    required:
-      - id
-      - name
-    properties:
-      id:
-        type: integer
-        format: int64
-      name:
-        type: string
-      tag:
-        type: string
\ No newline at end of file
---FILE---
@@ -1,56 +0,0 @@
-﻿openapi: 3.0.4
-info:
-  title: Test API
-  version: '1.0'
-paths:
-  pet:
-    get:
-      responses:
-        '200':
-          description: Return a 200 status to indicate that the data was received successfully
-  newPet:
-    post:
-      requestBody:
-        description: Information about a new pet in the system
-        content:
-          application/json:
-            schema:
-              $ref: '#/components/schemas/Pet'
-      responses:
-        '200':
-          description: Return a 200 status to indicate that the data was received successfully
-components:
-  schemas:
-    errorModel:
-      required:
-        - code
-        - message
-      type: object
-      properties:
-        code:
-          type: integer
-          format: int32
-        message:
-          type: string
-    newPet:
-      required:
-        - name
-      type: object
-      properties:
-        id:
-          type: integer
-          format: int64
-        name:
-          type: string
-    pet:
-      required:
-        - id
-        - name
-      properties:
-        id:
-          type: integer
-          format: int64
-        name:
-          type: string
-        tag:
-          type: string
\ No newline at end of file
---FILE---
@@ -1,56 +0,0 @@
-﻿openapi: '3.1.1'
-info:
-  title: Test API
-  version: '1.0'
-paths:
-  pet:
-    get:
-      responses:
-        '200':
-          description: Return a 200 status to indicate that the data was received successfully
-  newPet:
-    post:
-      requestBody:
-        description: Information about a new pet in the system
-        content:
-          application/json:
-            schema:
-              $ref: '#/components/schemas/Pet'
-      responses:
-        '200':
-          description: Return a 200 status to indicate that the data was received successfully
-components:
-  schemas:
-    errorModel:
-      required:
-        - code
-        - message
-      type: object
-      properties:
-        code:
-          type: integer
-          format: int32
-        message:
-          type: string
-    newPet:
-      required:
-        - name
-      type: object
-      properties:
-        id:
-          type: integer
-          format: int64
-        name:
-          type: string
-    pet:
-      required:
-        - id
-        - name
-      properties:
-        id:
-          type: integer
-          format: int64
-        name:
-          type: string
-        tag:
-          type: string
\ No newline at end of file
---FILE---
@@ -1,145 +0,0 @@
-﻿using System;
-using System.Collections.Generic;
-using System.Globalization;
-using System.IO;
-using System.Net.Http;
-using System.Threading.Tasks;
-using VerifyXunit;
-using Xunit;
-
-namespace Microsoft.OpenApi.Tests.Extensions
-{
-    public class CollectionExtensionsTests
-    {
-        public static readonly OpenApiDocument Document = new OpenApiDocument
-        {
-            Info = new OpenApiInfo { Title = "Test API", Version = "1.0" },
-            Paths = new OpenApiPaths
-            {
-                ["pet"] = new OpenApiPathItem
-                {
-                    Operations = new ()
-                    {
-                        [HttpMethod.Get] = new OpenApiOperation
-                        {
-                            Responses = new OpenApiResponses
-                            {
-                                ["200"] = new OpenApiResponse
-                                {
-                                    Description = "Return a 200 status to indicate that the data was received successfully"
-                                }
-                            }
-                        }
-                    }
-                },
-                ["newPet"] = new OpenApiPathItem
-                {
-                    Operations = new()
-                    {
-                        [HttpMethod.Post] = new OpenApiOperation
-                        {
-                            RequestBody = new OpenApiRequestBody
-                            {
-                                Description = "Information about a new pet in the system",
-                                Content = new Dictionary<string, OpenApiMediaType>()
-                                {
-                                    ["application/json"] = new OpenApiMediaType
-                                    {
-                                        Schema = new OpenApiSchemaReference("Pet", null)
-                                    }
-                                }
-                            },
-                            Responses = new OpenApiResponses
-                            {
-                                ["200"] = new OpenApiResponse
-                                {
-                                    Description = "Return a 200 status to indicate that the data was received successfully"
-                                }
-                            }
-                        }
-                    }
-                }
-            },
-            Components = new OpenApiComponents
-            {
-                Schemas = new Dictionary<string, IOpenApiSchema>()
-                {
-                    ["pet"] = new OpenApiSchema()
-                    {
-                        Required = new HashSet<string>
-                        {
-                            "id", "name"
-                        },
-                        Properties = new Dictionary<string, IOpenApiSchema>()
-                        {
-                            ["name"] = new OpenApiSchema()
-                            {
-                                Type = JsonSchemaType.String
-                            },
-                            ["id"] = new OpenApiSchema()
-                            {
-                                Type = JsonSchemaType.Integer,
-                                Format = "int64"
-                            },
-                            ["tag"] = new OpenApiSchema()
-                            {
-                                Type = JsonSchemaType.String
-                            }
-                        },
-                    },
-                    ["newPet"] = new OpenApiSchema()
-                    {
-                        Type = JsonSchemaType.Object,
-                        Required = new HashSet<string>
-                        {
-                            "name"
-                        },
-                        Properties = new Dictionary<string, IOpenApiSchema>()
-                        {
-                            ["name"] = new OpenApiSchema()
-                            {
-                                Type = JsonSchemaType.String
-                            },
-                            ["id"] = new OpenApiSchema()
-                            {
-                                Type = JsonSchemaType.Integer,
-                                Format = "int64"
-                            }
-                        }
-                    },
-                    ["errorModel"] = new OpenApiSchema()
-                    {
-                        Type = JsonSchemaType.Object,
-                        Required = new HashSet<string>
-                        {
-                            "code",
-                            "message"
-                        },
-                        Properties = new Dictionary<string, IOpenApiSchema>()
-                        {
-                            ["message"] = new OpenApiSchema()
-                            {
-                                Type = JsonSchemaType.String
-                            },
-                            ["code"] = new OpenApiSchema()
-                            {
-                                Type = JsonSchemaType.Integer,
-                                Format = "int32"
-                            }
-                        }
-                    }
-                }
-            }
-        };
-
-        public static TheoryData<OpenApiSpecVersion> OpenApiSpecVersions()
-        {
-            var values = new TheoryData<OpenApiSpecVersion>();
-            foreach (var value in Enum.GetValues<OpenApiSpecVersion>())
-            {
-                values.Add(value);
-            }
-            return values;
-        }
-    }
-}
---FILE---
@@ -39,30 +39,6 @@
 
   <ItemGroup>
       
-    <None Update="Extensions\CollectionExtensionsTests.SortOpenApiDocumentSucceeds_version=OpenApi2_0.verified.txt">
-      <DependentUpon>CollectionExtensionsTests.cs</DependentUpon>
-    </None>
-      
-    <None Update="Extensions\CollectionExtensionsTests.SortOpenApiDocumentSucceeds_version=OpenApi3_0.verified.txt">
-      <DependentUpon>CollectionExtensionsTests.cs</DependentUpon>
-    </None>
-      
-    <None Update="Extensions\CollectionExtensionsTests.SortOpenApiDocumentSucceeds_version=OpenApi3_1.verified.txt">
-      <DependentUpon>CollectionExtensionsTests.cs</DependentUpon>
-    </None>
-      
-    <None Update="Extensions\CollectionExtensionsTests.SortOpenApiDocumentUsingCustomComparerSucceeds_version=OpenApi2_0.verified.txt">
-      <DependentUpon>CollectionExtensionsTests.cs</DependentUpon>
-    </None>
-      
-    <None Update="Extensions\CollectionExtensionsTests.SortOpenApiDocumentUsingCustomComparerSucceeds_version=OpenApi3_0.verified.txt">
-      <DependentUpon>CollectionExtensionsTests.cs</DependentUpon>
-    </None>
-      
-    <None Update="Extensions\CollectionExtensionsTests.SortOpenApiDocumentUsingCustomComparerSucceeds_version=OpenApi3_1.verified.txt">
-      <DependentUpon>CollectionExtensionsTests.cs</DependentUpon>
-    </None>
-      
     <None Update="Models\References\OpenApiCallbackReferenceTests.SerializeReferencedCallbackAsV3JsonWorks_produceTerseOutput=False.verified.txt">
       <DependentUpon>OpenApiCallbackReferenceTests.cs</DependentUpon>
     </None>

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The PR description accurately documents the removal of KeyComparer property and all related sorting logic, test removals, and extension method deletions as implemented in the code changes.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The PR message precisely matches the code changes: KeyComparer property removal, sorting logic removal from writer methods, test cleanup, and extension method removal are all correctly described.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR description accurately reflects all code changes, including property removal, logic changes, test deletions, and public API updates.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
