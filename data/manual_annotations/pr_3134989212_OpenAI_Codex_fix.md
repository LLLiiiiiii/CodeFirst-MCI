# PR Annotation: 3134989212

## 📊 PR Metadata

- **PR ID:** 3134989212
- **PR Number:** #466
- **Agent:** OpenAI Codex
- **Task Type:** Bug Fix
- **GitHub URL:** https://github.com/elixir-lsp/vscode-elixir-ls/pull/466

## 📈 Code Change Statistics

- **Files Changed:** 1
  - Source files: 1
  - Test files: 0
  - Doc files: 0
  - Config files: 0
- **Lines:** +1 / -1 (total churn: 2)
- **File types:** .ts:1

---

## 📝 PR Title

```
Fix terminal link regex
```

## 📄 PR Description (Body)

```
## Summary
- properly escape dots in terminal link provider to match version numbers
- allow optional pre-release suffixes like `-rc.0`

## Testing
- `npx biome check src/terminalLinkProvider.ts`
- `npm test --silent` *(fails: Test run terminated with signal SIGSEGV)*

------
https://chatgpt.com/codex/tasks/task_e_6848b1b5396483219b2ece65ea8e03f6
```

---

## 📁 Files Changed

src/terminalLinkProvider.ts

---

## 🔧 Code Patches (Full Diffs)

@@ -27,7 +27,7 @@ export function configureTerminalLinkProvider(
       _token: vscode.CancellationToken,
     ): vscode.ProviderResult<TerminalLinkWithData[]> => {
       const regex =
-        /(?:\((?<app>[_a-z0-9]+) \d+.\d+.\d+\) )(?<file>[_a-z0-9/]*[_a-z0-9]+.ex):(?<line>\d+)/;
+        /(?:\((?<app>[_a-z0-9]+) \d+\.\d+\.\d+(?:-[0-9A-Za-z.-]+)?\) )(?<file>[_a-z0-9/]*[_a-z0-9]+\.ex):(?<line>\d+)/;
       const matches = context.line.match(regex);
       if (matches === null) {
         return [];

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The updated regex precisely escapes dots and adds an optional pre-release suffix as described in the summary.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Code change is a minimal one-line regex fix that matches the stated intent to handle version numbers with optional `-rc` style suffixes.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotations agree the PR message and the small regex modification are fully consistent.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
