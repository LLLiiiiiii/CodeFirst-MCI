# PR Annotation: 3148948418

## 📊 PR Metadata

- **PR ID:** 3148948418
- **PR Number:** #1045
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/mochilang/mochi/pull/1045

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
Add LeetCode 378 solution
```

## 📄 PR Description (Body)

```
## Summary
- add example solution for LeetCode problem 378
- include simple tests and a section describing common Mochi mistakes

## Testing
- `examples/leetcode/bin/mochi test examples/leetcode/378/kth-smallest-element-in-a-sorted-matrix.mochi`

------
https://chatgpt.com/codex/tasks/task_e_684fc9e1c91c8320bd295c49b3218190
```

---

## 📁 Files Changed

examples/leetcode/378/kth-smallest-element-in-a-sorted-matrix.mochi

---

## 🔧 Code Patches (Full Diffs)

@@ -0,0 +1,38 @@
+// LeetCode 378 - Kth Smallest Element in a Sorted Matrix
+
+// Flatten the matrix, sort all numbers and return the k-th smallest.
+fun kthSmallest(matrix: list<list<int>>, k: int): int {
+  var flat: list<int> = []
+  for row in matrix {
+    flat = flat + row
+  }
+  let nums = from n in flat sort by n select n
+  return nums[k - 1]
+}
+
+// Example from LeetCode
+let example = [
+  [1,5,9],
+  [10,11,13],
+  [12,13,15]
+]
+
+// Tests
+
+test "example" {
+  expect kthSmallest(example, 8) == 13
+}
+
+test "single value" {
+  expect kthSmallest([[7]], 1) == 7
+}
+
+/*
+Common Mochi language errors and how to fix them:
+1. Off-by-one when indexing. The k-th smallest uses index k-1 because
+   lists are zero-based.
+2. Forgetting to indent the query properly. Each clause should be on
+   its own line starting with the keyword `from`, `sort by`, or `select`.
+3. Attempting Python syntax like `matrix.flatten()` or `sorted(...)`.
+   Use Mochi's query expressions instead, as shown above.
+*/

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The code adds the LeetCode 378 solution, tests, and a section on common Mochi mistakes exactly as the description states.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Implementation, examples, and explanatory comments closely follow the PR title and summary without extra scope.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotations agree that the LeetCode 378 implementation, tests, and Mochi mistake notes fully match the stated PR intent.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
