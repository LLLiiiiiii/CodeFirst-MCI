# PR Annotation: 3144361462

## 📊 PR Metadata

- **PR ID:** 3144361462
- **PR Number:** #509
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/mochilang/mochi/pull/509

## 📈 Code Change Statistics

- **Files Changed:** 1
  - Source files: 1
  - Test files: 0
  - Doc files: 0
  - Config files: 0
- **Lines:** +48 / -0 (total churn: 48)
- **File types:** .mochi:1

---

## 📝 PR Title

```
Add LeetCode 3Sum example
```

## 📄 PR Description (Body)

```
## Summary
- implement LeetCode problem 15 in examples

## Testing
- `make test`

------
https://chatgpt.com/codex/tasks/task_e_684c6269d35c8320a56be159483a3230
```

---

## 📁 Files Changed

examples/leetcode/15/three-sum.mochi

---

## 🔧 Code Patches (Full Diffs)

@@ -0,0 +1,48 @@
+fun threeSum(nums: list<int>): list<list<int>> {
+  let sorted = from x in nums sort by x select x
+  let n = len(sorted)
+  var res: list<list<int>> = []
+  var i = 0
+  while i < n {
+    if i > 0 && sorted[i] == sorted[i-1] {
+      i = i + 1
+      continue
+    }
+    var left = i + 1
+    var right = n - 1
+    while left < right {
+      let sum = sorted[i] + sorted[left] + sorted[right]
+      if sum == 0 {
+        res = res + [[sorted[i], sorted[left], sorted[right]]]
+        left = left + 1
+        while left < right && sorted[left] == sorted[left-1] {
+          left = left + 1
+        }
+        right = right - 1
+        while left < right && sorted[right] == sorted[right+1] {
+          right = right - 1
+        }
+      } else if sum < 0 {
+        left = left + 1
+      } else {
+        right = right - 1
+      }
+    }
+    i = i + 1
+  }
+  return res
+}
+
+// Test cases from LeetCode
+
+test "example 1" {
+  expect threeSum([-1,0,1,2,-1,-4]) == [[-1,-1,2],[-1,0,1]]
+}
+
+test "example 2" {
+  expect threeSum([0,1,1]) == []
+}
+
+test "example 3" {
+  expect threeSum([0,0,0]) == [[0,0,0]]
+}

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR text states it adds a LeetCode 3Sum example and tests, which matches the new example implementation and three test cases in the diff.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Code file introduces the threeSum function and LeetCode-style tests exactly as described, with no extra unrelated behavior.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotations agree that the feature description and the added example code and tests are fully consistent.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
