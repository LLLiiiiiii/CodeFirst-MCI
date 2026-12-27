# PR Annotation: 3148951832

## 📊 PR Metadata

- **PR ID:** 3148951832
- **PR Number:** #1053
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/mochilang/mochi/pull/1053

## 📈 Code Change Statistics

- **Files Changed:** 1
  - Source files: 1
  - Test files: 0
  - Doc files: 0
  - Config files: 0
- **Lines:** +63 / -0 (total churn: 63)
- **File types:** .mochi:1

---

## 📝 PR Title

```
Add solution for LeetCode 386
```

## 📄 PR Description (Body)

```
## Summary
- add new Lexicographical Numbers example in `examples/leetcode/386`
- include tests and notes on common Mochi errors

## Testing
- `../bin/mochi test lexicographical-numbers.mochi`

------
https://chatgpt.com/codex/tasks/task_e_684fcaf9e09083209b74267d13f5dec9
```

---

## 📁 Files Changed

examples/leetcode/386/lexicographical-numbers.mochi

---

## 🔧 Code Patches (Full Diffs)

@@ -0,0 +1,63 @@
+// Solution for LeetCode problem 386 - Lexicographical Numbers
+
+fun lexicalOrder(n: int): list<int> {
+  var result: list<int> = []
+  var curr = 1
+  var i = 0
+  // i iterates n times generating numbers in lexicographical order
+  while i < n {
+    result = result + [curr]
+    if curr * 10 <= n {
+      curr = curr * 10
+    } else {
+      if curr >= n {
+        curr = curr / 10
+      }
+      curr = curr + 1
+      while curr % 10 == 0 {
+        curr = curr / 10
+      }
+    }
+    i = i + 1
+  }
+  return result
+}
+
+// Test cases from LeetCode
+
+test "example 1" {
+  expect lexicalOrder(13) == [1,10,11,12,13,2,3,4,5,6,7,8,9]
+}
+
+test "example 2" {
+  expect lexicalOrder(2) == [1,2]
+}
+
+test "example 3" {
+  expect lexicalOrder(1) == [1]
+}
+
+// Additional edge case
+
+test "hundred" {
+  // just check start and end of the list
+  let out = lexicalOrder(20)
+  expect len(out) == 20
+  expect out[0] == 1
+  expect out[len(out)-1] == 9
+}
+
+/*
+Common Mochi language errors and how to fix them:
+1. Using `let` for a variable that is reassigned:
+   let curr = 1
+   curr = curr + 1         // ❌ cannot reassign
+   var curr = 1            // ✅ declare with `var` if it will change
+2. Forgetting to initialize a list before appending:
+   var result: list<int>
+   result = result + [1]   // ❌ result is undefined
+   var result: list<int> = [] // ✅ start with an empty list
+3. Off-by-one errors in loops:
+   while i <= n { }        // ❌ runs one time too many
+   while i < n { }         // ✅ loop exactly n times
+*/

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The PR adds the Lexicographical Numbers example, tests, and notes on common Mochi errors exactly as advertised.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Implementation and test coverage stay within the scope described in the summary without unexpected changes.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotations agree that the LeetCode 386 example, its tests, and the error notes align cleanly with the PR title and summary.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
