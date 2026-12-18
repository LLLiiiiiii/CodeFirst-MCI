# PR Annotation: 3147896159

## 📊 PR Metadata

- **PR ID:** 3147896159
- **PR Number:** #926
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/mochilang/mochi/pull/926

## 📈 Code Change Statistics

- **Files Changed:** 1
  - Source files: 1
  - Test files: 0
  - Doc files: 0
  - Config files: 0
- **Lines:** +47 / -0 (total churn: 47)
- **File types:** .mochi:1

---

## 📝 PR Title

```
Add LeetCode 293 solution
```

## 📄 PR Description (Body)

```
## Summary
- implement Flip Game example with common Mochi errors explained
- include tests for several scenarios

## Testing
- `./bin/mochi test 293/flip-game.mochi`

------
https://chatgpt.com/codex/tasks/task_e_684f0911adc0832090a7ebb8e4a9a417
```

---

## 📁 Files Changed

examples/leetcode/293/flip-game.mochi

---

## 🔧 Code Patches (Full Diffs)

@@ -0,0 +1,47 @@
+// LeetCode #293: Flip Game
+// Below are some common Mochi language errors and how to fix them.
+//
+// Error 1: Using '=' instead of '==' for comparison
+// if s[i:i+2] = "++" { }
+// Fix:
+// if s[i:i+2] == "++" { }
+//
+// Error 2: Reassigning an immutable variable
+// let moves = []
+// moves = moves + [new]  // ❌
+// Fix:
+// var moves: list<string> = []
+//
+// Error 3: Off-by-one slice bounds
+// s[i+2]  // may go out of range
+// Fix:
+// check i + 1 < len(s) before slicing
+
+fun generatePossibleNextMoves(s: string): list<string> {
+  var result: list<string> = []
+  var i = 0
+  let n = len(s)
+  while i + 1 < n {
+    if s[i] == "+" && s[i+1] == "+" {
+      let next = s[0:i] + "--" + s[i+2:n]
+      result = result + [next]
+    }
+    i = i + 1
+  }
+  return result
+}
+
+// Test cases from LeetCode
+
+test "example 1" {
+  expect generatePossibleNextMoves("++++") == ["--++", "+--+", "++--"]
+}
+
+test "no moves" {
+  expect generatePossibleNextMoves("+-") == []
+}
+
+test "three plus" {
+  expect generatePossibleNextMoves("+++") == ["--+", "+--"]
+}
+

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR message accurately describes adding the Flip Game solution with explanations of common Mochi errors and tests.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Code changes match the stated goal of implementing the LeetCode 293 example and accompanying tests.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree this PR is aligned.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
