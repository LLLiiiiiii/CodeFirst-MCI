# PR Annotation: 3123367684

## 📊 PR Metadata

- **PR ID:** 3123367684
- **PR Number:** #9722
- **Agent:** GitHub Copilot
- **Task Type:** Bug Fix
- **GitHub URL:** https://github.com/dotnet/aspire/pull/9722

## 📈 Code Change Statistics

- **Files Changed:** 2
  - Source files: 1
  - Test files: 1
  - Doc files: 0
  - Config files: 0
- **Lines:** +81 / -0 (total churn: 81)
- **File types:** .cs:2

---

## 📝 PR Title

```
Fix dashboard resource filtering for custom OpenTelemetry service names
```

## 📄 PR Description (Body)

```
## Problem

When users configure OpenTelemetry with custom service names using `.ConfigureResource(b => b.AddService(builder.Environment.ApplicationName))`, the dashboard resource filtering dropdowns fail to work correctly. Only the "All" option shows data, while selecting specific resources shows empty results. For Metrics, which has no "All" option, this makes metrics completely inaccessible.

## Root Cause

The issue occurs due to a mismatch between:
1. **Resource names in dashboard URLs** - derived from app host configuration (e.g., "myapp")
2. **Application names in telemetry data** - derived from custom OpenTelemetry service names (e.g., "MyCustomService")

When navigating from the Resources page to Metrics/Traces/Logs, the URL contains the original app host resource name, but the telemetry applications are keyed by the custom service name. The `ApplicationsSelectHelpers.GetApplication` method fails to find a match and returns the fallback ("All"), causing empty results.

## Solution

Added a fallback strategy to `ApplicationsSelectHelpers.GetApplication`: when no exact matches are found and there's only one application available, return that application instead of the fallback. This handles the common case where users have a single service with a custom name while preserving existing behavior for multiple applications.

```csharp
// When no matches found, try single application fallback
if (allowedMatches.Count == 1)
{
    return allowedMatches[0];
}
```

## Testing

- Added comprehensive tests covering both single and multiple application scenarios
- Verified all existing tests still pass (no regressions)
- Confirmed fix applies to all dashboard pages: Metrics, Traces, StructuredLogs, and ConsoleLogs

## Impact

- ✅ Fixes resource filtering for users with custom OpenTelemetry service names
- ✅ Maintains backward compatibility 
- ✅ Avoids false positives with multiple applications
- ✅ Minimal change with clear documentation

Fixes #9632.

---

💡 You can make Copilot smarter by setting up custom instructions, customizing its development environment and configuring Model Context Protocol (MCP) servers. Learn more [Copilot coding agent tips](https://gh.io/copilot-coding-agent-tips) in the docs.
```

---

## 📁 Files Changed

src/Aspire.Dashboard/Model/Otlp/ApplicationsSelectHelpers.cs|tests/Aspire.Dashboard.Tests/Model/ApplicationsSelectHelpersTests.cs

---

## 🔧 Code Patches (Full Diffs)

@@ -33,6 +33,16 @@ public static SelectViewModel<ResourceTypeDetails> GetApplication(this ICollecti
             }
             else if (replicaSetMatches.Count == 0)
             {
+                // No matches found. As a last resort, if there's only one application available,
+                // return it. This handles the case where users have customized the OpenTelemetry
+                // service name (e.g., via .ConfigureResource(b => b.AddService(...))), causing
+                // a mismatch between the resource name in the URL and the telemetry application name.
+                // See https://github.com/dotnet/aspire/issues/9632
+                if (allowedMatches.Count == 1)
+                {
+                    return allowedMatches[0];
+                }
+                
                 // No matches found so return the passed in fallback.
                 return fallback;
             }
---FILE---
@@ -202,6 +202,62 @@ public void GetApplication_SelectGroup_Enabled_ReturnGroup()
         Assert.Equal(OtlpApplicationType.ResourceGrouping, app.Id!.Type);
     }
 
+    [Fact]
+    public void GetApplication_CustomServiceName_ReproducesBug()
+    {
+        // This test reproduces the issue in #9632:
+        // When users configure OpenTelemetry with custom service names using
+        // .ConfigureResource(b => b.AddService(builder.Environment.ApplicationName)),
+        // the dashboard filtering fails to match resources correctly.
+        
+        // Arrange - Create an application with custom service name
+        var customServiceName = "MyCustomService";
+        var instanceId = "instance1";
+        var originalAppName = "myapp"; // This would be the original app name from app host
+        
+        var appVMs = ApplicationsSelectHelpers.CreateApplications(new List<OtlpApplication>
+        {
+            CreateOtlpApplicationWithCustomServiceName(customServiceName, instanceId)
+        });
+
+        Assert.Single(appVMs);
+        Assert.Equal(customServiceName, appVMs[0].Name);
+        Assert.Equal(OtlpApplicationType.Singleton, appVMs[0].Id!.Type);
+        Assert.Equal($"{customServiceName}-{instanceId}", appVMs[0].Id!.InstanceId);
+
+        // Act - Try to get application using original app name (this reproduces the bug scenario)
+        var fallback = new SelectViewModel<ResourceTypeDetails> { Id = null, Name = "All" };
+        var appByOriginalName = appVMs.GetApplication(NullLogger.Instance, originalAppName, canSelectGrouping: false, fallback);
+
+        // Assert - With the fix, when there's only one application and no exact match is found,
+        // it should return that single application instead of falling back to "All"
+        Assert.NotEqual(fallback, appByOriginalName);
+        Assert.Equal(customServiceName, appByOriginalName.Name);
+    }
+
+    [Fact]
+    public void GetApplication_CustomServiceName_MultipleApps_ShouldReturnFallback()
+    {
+        // This test ensures that when there are multiple applications and no exact match,
+        // we still return the fallback to avoid false positives
+        
+        // Arrange - Create multiple applications with custom service names
+        var appVMs = ApplicationsSelectHelpers.CreateApplications(new List<OtlpApplication>
+        {
+            CreateOtlpApplicationWithCustomServiceName("ServiceA", "instance1"),
+            CreateOtlpApplicationWithCustomServiceName("ServiceB", "instance2")
+        });
+
+        Assert.Equal(2, appVMs.Count);
+
+        // Act - Try to get application using an unmatched name
+        var fallback = new SelectViewModel<ResourceTypeDetails> { Id = null, Name = "All" };
+        var appByUnmatchedName = appVMs.GetApplication(NullLogger.Instance, "UnmatchedService", canSelectGrouping: false, fallback);
+
+        // Assert - Should return fallback when multiple apps exist and no match is found
+        Assert.Equal(fallback, appByUnmatchedName);
+    }
+
     private static OtlpApplication CreateOtlpApplication(string name, string instanceId)
     {
         var resource = new Resource
@@ -216,4 +272,19 @@ private static OtlpApplication CreateOtlpApplication(string name, string instanc
 
         return new OtlpApplication(applicationKey.Name, applicationKey.InstanceId!, uninstrumentedPeer: false, TelemetryTestHelpers.CreateContext());
     }
+    
+    private static OtlpApplication CreateOtlpApplicationWithCustomServiceName(string customServiceName, string instanceId)
+    {
+        var resource = new Resource
+        {
+            Attributes =
+                {
+                    new KeyValue { Key = "service.name", Value = new AnyValue { StringValue = customServiceName } },
+                    new KeyValue { Key = "service.instance.id", Value = new AnyValue { StringValue = instanceId } }
+                }
+        };
+        var applicationKey = OtlpHelpers.GetApplicationKey(resource);
+
+        return new OtlpApplication(applicationKey.Name, applicationKey.InstanceId!, uninstrumentedPeer: false, TelemetryTestHelpers.CreateContext());
+    }
 }

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The description explains adding a single-application fallback in GetApplication plus tests for custom service names, and the diffs introduce exactly that fallback logic and corresponding unit tests.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Changes in the helper select code and new tests match the bug scenario and solution described for custom OpenTelemetry service names without extra unrelated modifications.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both perspectives agree that the implementation directly addresses the custom service name filtering bug in the way the PR text describes.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
