# PR Annotation: 3140393985

## 📊 PR Metadata

- **PR ID:** 3140393985
- **PR Number:** #15092
- **Agent:** GitHub Copilot
- **Task Type:** Bug Fix
- **GitHub URL:** https://github.com/microsoft/vstest/pull/15092

## 📈 Code Change Statistics

- **Files Changed:** 1
  - Source files: 1
  - Test files: 0
  - Doc files: 0
  - Config files: 0
- **Lines:** +60 / -18 (total churn: 78)
- **File types:** .cs:1

---

## 📝 PR Title

```
[WIP] Exception thrown in TestHostTraceListener.Fail does not include stack trace or method name
```

## 📄 PR Description (Body)

```
Thanks for assigning this issue to me. I'm starting to work on it and will keep this PR's description up to date as I form a plan and make progress.

Original issue description:

> ## Description

> 

> When a `Trace.Assert` or similar method fails in an xUnit test run with VSTest, the result (in VS or CI logs) only has a nondescript error message, but no stack trace, file/line info, or method name, to aid diagnostics.

> 

> I suspect trying to explicitly include a trace in the [exception being thrown here](https://github.com/microsoft/vstest/blob/de8c4cc66892a608559dfecb3c2651a45184edf9/src/testhost.x86/TestHostTraceListener.cs#L72), causes this symptom. Manually overriding the trace listener and throwing an exception from its Fail method, without gathering a separate trace first does include a stack trace in the result (example in Expected behavior below.)

> 

> ## Steps to reproduce

> 

> - Create xUnit test

> - Add a Trace.Assert(false) to test code

> - Run test in VS

> 

> ## Expected behavior

> 

> Result contains full stack trace with line numbers and method name, e.g.:

> 

> ```

> ========== Starting test run ==========

> [xUnit.net 00:00:00.00] xUnit.net VSTest Adapter v2.8.0+6438bb880a (64-bit .NET 8.0.7)

> [xUnit.net 00:00:00.04]   Starting:    UnitTests

> [xUnit.net 00:00:00.08]     UnitTests.A.B [FAIL]

> [xUnit.net 00:00:00.08]       Microsoft.VisualStudio.TestPlatform.TestHost.DebugAssertException : Method B failed with '', and was translated to Microsoft.VisualStudio.TestPlatform.TestHost.DebugAssertException to avoid terminating the process hosting the test : 

> [xUnit.net 00:00:00.08]       

> [xUnit.net 00:00:00.08]       Stack Trace:

> [xUnit.net 00:00:00.08]            at System.Diagnostics.TraceInternal.Fail(String message)

> [xUnit.net 00:00:00.08]         D:\...\A.cs(485,0): at A.B()

> [xUnit.net 00:00:00.08]            at System.RuntimeMethodHandle.InvokeMethod(Object target, Void** arguments, Signature sig, Boolean isConstructor)

> [xUnit.net 00:00:00.08]            at System.Reflection.MethodBaseInvoker.InvokeWithNoArgs(Object obj, BindingFlags invokeAttr)

> [xUnit.net 00:00:00.08]   Finished:    UnitTests

> ========== Test run finished: 1 Tests (0 Passed, 1 Failed, 0 Skipped) run in 95 ms ==========

>  ```

> 

> ## Actual behavior

> 

> Result contains only this. Note that not only is the stack trace missing, but the method name was not inferred either.

> 

> ```

> ========== Starting test run ==========

> [xUnit.net 00:00:00.00] xUnit.net VSTest Adapter v2.8.0+6438bb880a (64-bit .NET 8.0.7)

> [xUnit.net 00:00:00.04]   Starting:    UnitTests

> [xUnit.net 00:00:00.44]     UnitTests.A.B [FAIL]

> [xUnit.net 00:00:00.44]       Microsoft.VisualStudio.TestPlatform.TestHost.DebugAssertException : Method <method> failed with '', and was translated to Microsoft.VisualStudio.TestPlatform.TestHost.DebugAssertException to avoid terminating the process hosting the test.

> [xUnit.net 00:00:00.45]   Finished:    UnitTests

> ========== Test run finished: 1 Tests (0 Passed, 1 Failed, 0 Skipped) run in 457 ms ==========

> ```

> 

> ## Environment

> 

> - xunit (2.9.0)

> - xunit.runner.visualstudio (2.8.2)

> - Microsoft.NET.Test.Sdk (17.11.0-release-24352-06)

> 


Fixes #5160.

<!-- START COPILOT CODING AGENT TIPS -->
---

💡 You can make Copilot smarter by setting up custom instructions, customizing its development environment and configuring Model Context Protocol (MCP) servers. Learn more [Copilot coding agent tips](https://gh.io/copilot-coding-agent-tips) in the docs.
```

---

## 📁 Files Changed

src/testhost.x86/TestHostTraceListener.cs

---

## 🔧 Code Patches (Full Diffs)

@@ -7,6 +7,7 @@
 using System.Diagnostics;
 using System.Linq;
 using System.Reflection;
+using System.Text;
 
 using Microsoft.VisualStudio.TestPlatform.ObjectModel;
 
@@ -46,30 +47,71 @@ public override void Fail(string? message, string? detailMessage)
     private static DebugAssertException GetException(string? message)
     {
         var stack = new StackTrace(true);
-        var debugMethodFound = false;
-        var frameCount = 0;
-        MethodBase? method = null;
-        foreach (var f in stack.GetFrames())
+        var frames = stack.GetFrames();
+        
+        // Find the first frame that represents user code (not our listener or system internals)
+        MethodBase? userMethod = null;
+        int userFrameIndex = -1;
+        
+        for (int i = 0; i < frames.Length; i++)
         {
-            var m = f?.GetMethod();
-            var declaringType = m?.DeclaringType;
-            if (!debugMethodFound && (declaringType == typeof(Debug) || declaringType == typeof(Trace)))
-            {
-                method = m;
-                debugMethodFound = true;
-            }
-
-            if (debugMethodFound)
+            var frame = frames[i];
+            var method = frame?.GetMethod();
+            var declaringType = method?.DeclaringType;
+            
+            if (declaringType == null) continue;
+            
+            // Skip our own trace listener methods
+            if (declaringType == typeof(TestHostTraceListener)) continue;
+            
+            // Skip system diagnostics internal methods
+            if (declaringType.Namespace?.StartsWith("System.Diagnostics") == true) continue;
+            
+            // This should be user code
+            userMethod = method;
+            userFrameIndex = i;
+            break;
+        }
+        
+        // Build stack trace from user code onwards
+        var stackTraceBuilder = new StringBuilder();
+        if (userFrameIndex >= 0)
+        {
+            for (int i = userFrameIndex; i < frames.Length; i++)
             {
-                frameCount++;
+                var frame = frames[i];
+                var method = frame?.GetMethod();
+                var fileName = frame?.GetFileName();
+                var lineNumber = frame?.GetFileLineNumber();
+                
+                if (method != null)
+                {
+                    stackTraceBuilder.Append("   at ");
+                    stackTraceBuilder.Append(method.DeclaringType?.FullName);
+                    stackTraceBuilder.Append(".");
+                    stackTraceBuilder.Append(method.Name);
+                    stackTraceBuilder.Append("()");
+                    
+                    if (!string.IsNullOrEmpty(fileName) && lineNumber > 0)
+                    {
+                        stackTraceBuilder.Append(" in ");
+                        stackTraceBuilder.Append(fileName);
+                        stackTraceBuilder.Append(":line ");
+                        stackTraceBuilder.Append(lineNumber);
+                    }
+                    
+                    if (i < frames.Length - 1)
+                    {
+                        stackTraceBuilder.AppendLine();
+                    }
+                }
             }
         }
-
-        var stackTrace = string.Join(Environment.NewLine, stack.ToString().Split(Environment.NewLine).TakeLast(frameCount));
-        var methodName = method != null ? $"{method.DeclaringType?.Name}.{method.Name}" : "<method>";
+        
+        var methodName = userMethod != null ? $"{userMethod.DeclaringType?.Name}.{userMethod.Name}" : "<method>";
         var wholeMessage = $"Method {methodName} failed with '{message}', and was translated to {typeof(DebugAssertException).FullName} to avoid terminating the process hosting the test.";
 
-        return new DebugAssertException(wholeMessage, stackTrace);
+        return new DebugAssertException(wholeMessage, stackTraceBuilder.ToString());
     }
 }
 

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The new stack trace construction and method selection directly address the missing stack trace bug.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Implementation clearly targets user-code frames and passes a detailed stack string as the exception trace.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators concur the changes are focused on and consistent with the described diagnostic improvement.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
