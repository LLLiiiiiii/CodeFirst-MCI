# PR Annotation: 3122436728

## 📊 PR Metadata

- **PR ID:** 3122436728
- **PR Number:** #2221
- **Agent:** GitHub Copilot
- **Task Type:** Bug Fix
- **GitHub URL:** https://github.com/microsoft/perfview/pull/2221

## 📈 Code Change Statistics

- **Files Changed:** 0
  - Source files: 0
  - Test files: 0
  - Doc files: 0
  - Config files: 0
- **Lines:** +0 / -0 (total churn: 0)
- **File types:** nan

---

## 📝 PR Title

```
[WIP] TraceEvent - CaptureState API does not seem to work when using keywords that have not already been enabled in the session
```

## 📄 PR Description (Body)

```
Thanks for assigning this issue to me. I'm starting to work on it and will keep this PR's description up to date as I form a plan and make progress.

Original issue description:

> TraceEvent - CaptureState API does not seem to work when using keywords that have not already been enabled in the session.
> 
> Repro:
> 1. Enable a provider with keywords
> ```
> public const long MICROSOFT_KEYWORD_MEASURES = 0x0000400000000000;
> public static readonly Guid Microsoft_ML_ONNXRuntime_Provider = new Guid("3a26b1ff-7484-7484-7484-15261f42614d"); // Microsoft.ML.ONNXRuntime
> session.EnableProvider(Microsoft_ML_ONNXRuntime_Provider, TraceEventLevel.Verbose, MICROSOFT_KEYWORD_MEASURES);
> ```
> 2. Call CaptureState with a different set of keywords
> ```
> const ulong ORTTraceLoggingKeyword_Session = 0x1;
> session.CaptureState(Microsoft_ML_ONNXRuntime_Provider, ORTTraceLoggingKeyword_Session);
> ```
> 3. CaptureState will appear to succeed but the CaptureState events are not triggered. It appears that the session needs to have the keyword set before
> 
> This does not seem to be a limitation of say xperf, which will trigger the captureState regardless using the same settings of CaptureState()
> xperf -capturestate SessionName 3a26b1ff-7484-7484-7484-15261f42614d:1:5
> 
> Workaround: In EnableProvider() set the same keywords as CaptureState()
> Suggested fix: Query the session and provider first and merge & enable the keywords required for CaptureState() prior to calling ETW EnableTraceEx2()


Fixes #2132.

---

💡 You can make Copilot smarter by setting up custom instructions, customizing its development environment and configuring Model Context Protocol (MCP) servers. Learn more [Copilot coding agent tips](https://gh.io/copilot-coding-agent-tips) in the docs.
```

---

## 📁 Files Changed



---

## 🔧 Code Patches (Full Diffs)



---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** misaligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR description describes a specific bug fix with suggested implementation, but no code changes were committed despite being marked as a fix task.

---

### Annotator 2

**Label (aligned / partial / misaligned):** misaligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** WIP PR with detailed bug description and fix suggestion, but zero files changed indicates no implementation was delivered.

---

### Consensus (after discussion)

**Consensus Label:** misaligned

**Consensus Notes:** Description outlines a concrete bug fix with implementation guidance, but the absence of any code changes creates a clear mismatch between stated intent and delivered work.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
