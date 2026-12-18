# PR Annotation: 3147314582

## 📊 PR Metadata

- **PR ID:** 3147314582
- **PR Number:** #781
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/mochilang/mochi/pull/781

## 📈 Code Change Statistics

- **Files Changed:** 1
  - Source files: 1
  - Test files: 0
  - Doc files: 0
  - Config files: 0
- **Lines:** +38 / -0 (total churn: 38)
- **File types:** .mochi:1

---

## 📝 PR Title

```
Add LeetCode 168 example
```

## 📄 PR Description (Body)

```
## Summary
- add a new solution for LeetCode problem 168 under `examples/leetcode/168`
- include three tests matching the problem statement
- document common Mochi pitfalls in comments

## Testing
- `./bin/mochi test 168/excel-sheet-column-title.mochi`

------
https://chatgpt.com/codex/tasks/task_e_684e9899c9348320851ac07065258be6
```

---

## 📁 Files Changed

examples/leetcode/168/excel-sheet-column-title.mochi

---

## 🔧 Code Patches (Full Diffs)

@@ -0,0 +1,38 @@
+fun convertToTitle(columnNumber: int): string {
+  let letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
+  var n = columnNumber
+  var result = ""
+  while n > 0 {
+    n = n - 1
+    let idx = n % 26
+    result = letters[idx:idx+1] + result
+    n = n / 26
+  }
+  return result
+}
+
+test "example 1" {
+  expect convertToTitle(1) == "A"
+}
+
+test "example 2" {
+  expect convertToTitle(28) == "AB"
+}
+
+test "example 3" {
+  expect convertToTitle(701) == "ZY"
+}
+
+/*
+Common Mochi language errors and how to fix them:
+1. Forgetting to subtract 1 before taking the modulus causes off-by-one errors.
+   let idx = columnNumber % 26  // ❌ gives wrong letter for multiples of 26
+   Fix: subtract 1 from n before modulo as shown above.
+2. Using '+=' to append characters to a string.
+   result += ch                  // ❌ not supported
+   Fix: result = result + ch
+3. Trying to mutate a value declared with 'let'.
+   let n = columnNumber
+   n = n - 1                     // ❌ cannot reassign
+   Fix: use 'var n = columnNumber'
+*/

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The PR description matches the code exactly: a new LeetCode 168 solution file is added with the convertToTitle function, three test cases matching the examples, and comments documenting common Mochi pitfalls.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Code implementation perfectly matches the PR description - the solution function, three tests, and educational comments about Mochi language pitfalls are all present as described.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR description and code implementation are fully aligned.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
