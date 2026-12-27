# PR Annotation: 3122564816

## 📊 PR Metadata

- **PR ID:** 3122564816
- **PR Number:** #2222
- **Agent:** GitHub Copilot
- **Task Type:** Bug Fix
- **GitHub URL:** https://github.com/microsoft/perfview/pull/2222

## 📈 Code Change Statistics

- **Files Changed:** 1
  - Source files: 1
  - Test files: 0
  - Doc files: 0
  - Config files: 0
- **Lines:** +79 / -45 (total churn: 124)
- **File types:** .cs:1

---

## 📝 PR Title

```
Fix TraceEvent CaptureState API to work with keywords not previously enabled in session
```

## 📄 PR Description (Body)

```
The `TraceEventSession.CaptureState` API was not working correctly when called with keywords that hadn't already been enabled for the provider in the current ETW session. This caused CaptureState events to not be triggered, even though the API call appeared to succeed.

## Problem

When a provider was enabled with specific keywords and then `CaptureState` was called with different keywords, the capture state events would not be generated:

```csharp
// Enable provider with one set of keywords
const long MICROSOFT_KEYWORD_MEASURES = 0x0000400000000000;
session.EnableProvider(Microsoft_ML_ONNXRuntime_Provider, TraceEventLevel.Verbose, MICROSOFT_KEYWORD_MEASURES);

// CaptureState with different keywords - this would fail silently
const ulong ORTTraceLoggingKeyword_Session = 0x1;
session.CaptureState(Microsoft_ML_ONNXRuntime_Provider, ORTTraceLoggingKeyword_Session);
```

## Solution

The fix queries the ETW session to determine the currently enabled keywords for the provider and merges them with the requested capture state keywords before sending the command:

1. **Query existing keywords**: Uses the existing `GetEnabledKeywordsForProviderAndSession` method to retrieve currently enabled keywords
2. **Merge keywords**: Combines existing keywords with requested keywords using bitwise OR
3. **Re-enable provider**: If existing keywords are found, first re-enables the provider with merged keywords
4. **Send capture state**: Sends the CAPTURE_STATE command with the merged keywords

This ensures that CaptureState works consistently regardless of previously enabled keywords, matching the behavior of tools like xperf:

```bash
# This works in xperf regardless of previously enabled keywords
xperf -capturestate SessionName 3a26b1ff-7484-7484-7484-15261f42614d:1:5
```

## Changes

- Modified `TraceEventSession.CaptureState` method to query and merge existing provider keywords
- Maintained backward compatibility - no breaking changes to the public API
- Added keyword merging logic before sending ETW commands
- Preserved all existing error handling and parameter validation

Fixes #2132.

---

💡 You can make Copilot smarter by setting up custom instructions, customizing its development environment and configuring Model Context Protocol (MCP) servers. Learn more [Copilot coding agent tips](https://gh.io/copilot-coding-agent-tips) in the docs.
```

---

## 📁 Files Changed

src/TraceEvent/TraceEventSession.cs

---

## 🔧 Code Patches (Full Diffs)

@@ -1116,6 +1116,22 @@ public void CaptureState(Guid providerGuid, ulong matchAnyKeywords = ulong.MaxVa
                     asArray[6] = (byte)(longVal >> 48);
                     asArray[7] = (byte)(longVal >> 56);
                 }
+                // Query existing keywords and merge them with requested keywords before capture state
+                ulong mergedKeywords = matchAnyKeywords;
+                Guid* providerPtr = stackalloc Guid[1];
+                *providerPtr = providerGuid;
+                long? existingKeywords = GetEnabledKeywordsForProviderAndSession(providerPtr, (ulong)m_SessionId);
+                if (existingKeywords.HasValue)
+                {
+                    mergedKeywords = matchAnyKeywords | (ulong)existingKeywords.Value;
+                    
+                    // Enable the provider with merged keywords first
+                    int enableHr = TraceEventNativeMethods.EnableTraceEx2(
+                        m_SessionHandle, providerGuid, TraceEventNativeMethods.EVENT_CONTROL_CODE_ENABLE_PROVIDER,
+                        TraceEventLevel.Verbose, mergedKeywords, 0, EnableProviderTimeoutMSec, parameters);
+                    Marshal.ThrowExceptionForHR(TraceEventNativeMethods.GetHRFromWin32(enableHr));
+                }
+
                 fixed (byte* filterDataPtr = asArray)
                 {
                     if (asArray != null)
@@ -1125,9 +1141,10 @@ public void CaptureState(Guid providerGuid, ulong matchAnyKeywords = ulong.MaxVa
                         filter.Size = asArray.Length;
                         filter.Ptr = filterDataPtr;
                     }
+
                     int hr = TraceEventNativeMethods.EnableTraceEx2(
                         m_SessionHandle, providerGuid, TraceEventNativeMethods.EVENT_CONTROL_CODE_CAPTURE_STATE,
-                        TraceEventLevel.Verbose, matchAnyKeywords, 0, EnableProviderTimeoutMSec, parameters);
+                        TraceEventLevel.Verbose, mergedKeywords, 0, EnableProviderTimeoutMSec, parameters);
                     Marshal.ThrowExceptionForHR(TraceEventNativeMethods.GetHRFromWin32(hr));
                 }
             }
---FILE---
@@ -1118,17 +1118,19 @@ public void CaptureState(Guid providerGuid, ulong matchAnyKeywords = ulong.MaxVa
                 }
                 // Query existing keywords and merge them with requested keywords before capture state
                 ulong mergedKeywords = matchAnyKeywords;
+                TraceEventLevel levelToUse = TraceEventLevel.Verbose;
                 Guid* providerPtr = stackalloc Guid[1];
                 *providerPtr = providerGuid;
-                long? existingKeywords = GetEnabledKeywordsForProviderAndSession(providerPtr, (ulong)m_SessionId);
-                if (existingKeywords.HasValue)
+                EnabledProviderInfo? existingInfo = GetEnabledInfoForProviderAndSession(providerPtr, (ulong)m_SessionId);
+                if (existingInfo.HasValue)
                 {
-                    mergedKeywords = matchAnyKeywords | (ulong)existingKeywords.Value;
+                    mergedKeywords = matchAnyKeywords | existingInfo.Value.Keywords;
+                    levelToUse = existingInfo.Value.Level;
                     
                     // Enable the provider with merged keywords first
                     int enableHr = TraceEventNativeMethods.EnableTraceEx2(
                         m_SessionHandle, providerGuid, TraceEventNativeMethods.EVENT_CONTROL_CODE_ENABLE_PROVIDER,
-                        TraceEventLevel.Verbose, mergedKeywords, 0, EnableProviderTimeoutMSec, parameters);
+                        levelToUse, mergedKeywords, 0, EnableProviderTimeoutMSec, parameters);
                     Marshal.ThrowExceptionForHR(TraceEventNativeMethods.GetHRFromWin32(enableHr));
                 }
 
@@ -2571,17 +2573,23 @@ private static unsafe Dictionary<Guid, ulong> GetEnabledProvidersForSession(ulon
             for (int i = 0; &providerGuids[i] < bufferEnd; i++)
             {
                 Guid* providerId = &providerGuids[i];
-                long? matchAnyKeyword = GetEnabledKeywordsForProviderAndSession(providerId, sessionId);
-                if (matchAnyKeyword != null)
+                EnabledProviderInfo? enabledInfo = GetEnabledInfoForProviderAndSession(providerId, sessionId);
+                if (enabledInfo != null)
                 {
-                    ret.Add(*providerId, (ulong)matchAnyKeyword);
+                    ret.Add(*providerId, enabledInfo.Value.Keywords);
                 }
             }
 
             return ret;
         }
 
-        private static unsafe long? GetEnabledKeywordsForProviderAndSession(Guid *providerId, ulong sessionId)
+        private struct EnabledProviderInfo
+        {
+            public ulong Keywords;
+            public TraceEventLevel Level;
+        }
+
+        private static unsafe EnabledProviderInfo? GetEnabledInfoForProviderAndSession(Guid *providerId, ulong sessionId)
         {
             int buffSize = 256;     // An initial guess that probably works most of the time.
             byte* buffer;
@@ -2602,7 +2610,7 @@ private static unsafe Dictionary<Guid, ulong> GetEnabledProvidersForSession(ulon
                 }
             }
 
-            long? matchAnyKeyword = null;
+            EnabledProviderInfo? result = null;
 
             TraceEventNativeMethods.TRACE_GUID_INFO* guidInfo = (TraceEventNativeMethods.TRACE_GUID_INFO*)buffer;
             byte *pCurrent = buffer + sizeof(TraceEventNativeMethods.TRACE_GUID_INFO);
@@ -2615,20 +2623,31 @@ private static unsafe Dictionary<Guid, ulong> GetEnabledProvidersForSession(ulon
                     TraceEventNativeMethods.TRACE_ENABLE_INFO* pEnableInfo = &((TraceEventNativeMethods.TRACE_ENABLE_INFO*)pCurrent)[j];
                     if (pEnableInfo->LoggerId == sessionId)
                     {
-                        if (matchAnyKeyword == null)
+                        if (result == null)
                         {
-                            matchAnyKeyword = pEnableInfo->MatchAnyKeyword;
+                            result = new EnabledProviderInfo
+                            {
+                                Keywords = (ulong)pEnableInfo->MatchAnyKeyword,
+                                Level = (TraceEventLevel)pEnableInfo->Level
+                            };
                         }
                         else
                         {
-                            matchAnyKeyword |= pEnableInfo->MatchAnyKeyword;
+                            var current = result.Value;
+                            current.Keywords |= (ulong)pEnableInfo->MatchAnyKeyword;
+                            // Use the higher (more verbose) level
+                            if (pEnableInfo->Level > (byte)current.Level)
+                            {
+                                current.Level = (TraceEventLevel)pEnableInfo->Level;
+                            }
+                            result = current;
                         }
                     }
                 }
                 pCurrent += sizeof(TraceEventNativeMethods.TRACE_ENABLE_INFO) * pInstanceInfo->EnableCount;
             }
 
-            return matchAnyKeyword;
+            return result;
         }
 
         private static unsafe void CopyStringToPtr(char* toPtr, string str)
---FILE---
@@ -1119,19 +1119,21 @@ public void CaptureState(Guid providerGuid, ulong matchAnyKeywords = ulong.MaxVa
                 // Query existing keywords and merge them with requested keywords before capture state
                 ulong mergedKeywords = matchAnyKeywords;
                 TraceEventLevel levelToUse = TraceEventLevel.Verbose;
-                Guid* providerPtr = stackalloc Guid[1];
-                *providerPtr = providerGuid;
-                EnabledProviderInfo? existingInfo = GetEnabledInfoForProviderAndSession(providerPtr, (ulong)m_SessionId);
-                if (existingInfo.HasValue)
+                Guid[] guidArray = { providerGuid };
+                fixed (Guid* providerPtr = guidArray)
                 {
-                    mergedKeywords = matchAnyKeywords | existingInfo.Value.Keywords;
-                    levelToUse = existingInfo.Value.Level;
-                    
-                    // Enable the provider with merged keywords first
-                    int enableHr = TraceEventNativeMethods.EnableTraceEx2(
-                        m_SessionHandle, providerGuid, TraceEventNativeMethods.EVENT_CONTROL_CODE_ENABLE_PROVIDER,
-                        levelToUse, mergedKeywords, 0, EnableProviderTimeoutMSec, parameters);
-                    Marshal.ThrowExceptionForHR(TraceEventNativeMethods.GetHRFromWin32(enableHr));
+                    EnabledProviderInfo? existingInfo = GetEnabledInfoForProviderAndSession(providerPtr, (ulong)m_SessionId);
+                    if (existingInfo.HasValue)
+                    {
+                        mergedKeywords = matchAnyKeywords | existingInfo.Value.Keywords;
+                        levelToUse = existingInfo.Value.Level;
+                        
+                        // Enable the provider with merged keywords first
+                        int enableHr = TraceEventNativeMethods.EnableTraceEx2(
+                            m_SessionHandle, providerGuid, TraceEventNativeMethods.EVENT_CONTROL_CODE_ENABLE_PROVIDER,
+                            levelToUse, mergedKeywords, 0, EnableProviderTimeoutMSec, parameters);
+                        Marshal.ThrowExceptionForHR(TraceEventNativeMethods.GetHRFromWin32(enableHr));
+                    }
                 }
 
                 fixed (byte* filterDataPtr = asArray)
---FILE---
@@ -1119,23 +1119,19 @@ public void CaptureState(Guid providerGuid, ulong matchAnyKeywords = ulong.MaxVa
                 // Query existing keywords and merge them with requested keywords before capture state
                 ulong mergedKeywords = matchAnyKeywords;
                 TraceEventLevel levelToUse = TraceEventLevel.Verbose;
-                Guid[] guidArray = { providerGuid };
-                fixed (Guid* providerPtr = guidArray)
+                EnabledProviderInfo? existingInfo = GetEnabledInfoForProviderAndSession(&providerGuid, (ulong)m_SessionId);
+                if (existingInfo.HasValue)
                 {
-                    EnabledProviderInfo? existingInfo = GetEnabledInfoForProviderAndSession(providerPtr, (ulong)m_SessionId);
-                    if (existingInfo.HasValue)
-                    {
-                        mergedKeywords = matchAnyKeywords | existingInfo.Value.Keywords;
-                        levelToUse = existingInfo.Value.Level;
-                        
-                        // Enable the provider with merged keywords first
-                        int enableHr = TraceEventNativeMethods.EnableTraceEx2(
-                            m_SessionHandle, providerGuid, TraceEventNativeMethods.EVENT_CONTROL_CODE_ENABLE_PROVIDER,
-                            levelToUse, mergedKeywords, 0, EnableProviderTimeoutMSec, parameters);
-                        Marshal.ThrowExceptionForHR(TraceEventNativeMethods.GetHRFromWin32(enableHr));
-                    }
+                    mergedKeywords = matchAnyKeywords | existingInfo.Value.MatchAnyKeywords;
+                    levelToUse = existingInfo.Value.Level;
                 }
 
+                // Enable the provider with merged keywords first
+                int enableHr = TraceEventNativeMethods.EnableTraceEx2(
+                    m_SessionHandle, providerGuid, TraceEventNativeMethods.EVENT_CONTROL_CODE_ENABLE_PROVIDER,
+                    levelToUse, mergedKeywords, 0, EnableProviderTimeoutMSec, parameters);
+                Marshal.ThrowExceptionForHR(TraceEventNativeMethods.GetHRFromWin32(enableHr));
+
                 fixed (byte* filterDataPtr = asArray)
                 {
                     if (asArray != null)
@@ -2578,7 +2574,7 @@ private static unsafe Dictionary<Guid, ulong> GetEnabledProvidersForSession(ulon
                 EnabledProviderInfo? enabledInfo = GetEnabledInfoForProviderAndSession(providerId, sessionId);
                 if (enabledInfo != null)
                 {
-                    ret.Add(*providerId, enabledInfo.Value.Keywords);
+                    ret.Add(*providerId, enabledInfo.Value.MatchAnyKeywords);
                 }
             }
 
@@ -2587,7 +2583,7 @@ private static unsafe Dictionary<Guid, ulong> GetEnabledProvidersForSession(ulon
 
         private struct EnabledProviderInfo
         {
-            public ulong Keywords;
+            public ulong MatchAnyKeywords;
             public TraceEventLevel Level;
         }
 
@@ -2629,14 +2625,14 @@ private struct EnabledProviderInfo
                         {
                             result = new EnabledProviderInfo
                             {
-                                Keywords = (ulong)pEnableInfo->MatchAnyKeyword,
+                                MatchAnyKeywords = (ulong)pEnableInfo->MatchAnyKeyword,
                                 Level = (TraceEventLevel)pEnableInfo->Level
                             };
                         }
                         else
                         {
                             var current = result.Value;
-                            current.Keywords |= (ulong)pEnableInfo->MatchAnyKeyword;
+                            current.MatchAnyKeywords |= (ulong)pEnableInfo->MatchAnyKeyword;
                             // Use the higher (more verbose) level
                             if (pEnableInfo->Level > (byte)current.Level)
                             {
---FILE---
@@ -1122,7 +1122,7 @@ public void CaptureState(Guid providerGuid, ulong matchAnyKeywords = ulong.MaxVa
                 EnabledProviderInfo? existingInfo = GetEnabledInfoForProviderAndSession(&providerGuid, (ulong)m_SessionId);
                 if (existingInfo.HasValue)
                 {
-                    mergedKeywords = matchAnyKeywords | existingInfo.Value.MatchAnyKeywords;
+                    mergedKeywords |= existingInfo.Value.MatchAnyKeywords;
                     levelToUse = existingInfo.Value.Level;
                 }
 

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Description focuses on fixing CaptureState by merging existing provider keywords with requested ones, and the code changes implement exactly this behavior including the new helper and level handling.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Code updates capture state to OR existing keywords with requested ones and adjust the provider enable call, which matches the bug description and examples given.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both views agree that the implementation matches the described CaptureState keyword merge fix with no extra unrelated behavior.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
