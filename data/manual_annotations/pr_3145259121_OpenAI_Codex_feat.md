# PR Annotation: 3145259121

## 📊 PR Metadata

- **PR ID:** 3145259121
- **PR Number:** #564
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/mochilang/mochi/pull/564

## 📈 Code Change Statistics

- **Files Changed:** 1
  - Source files: 1
  - Test files: 0
  - Doc files: 0
  - Config files: 0
- **Lines:** +100 / -0 (total churn: 100)
- **File types:** .mochi:1

---

## 📝 PR Title

```
Add Mochi solution for LeetCode 68
```

## 📄 PR Description (Body)

```
## Summary
- add Text Justification solution in `examples/leetcode/68`
- include tests from the LeetCode problem statement
- document frequent Mochi mistakes in comments

## Testing
- `make test` *(fails: unable to download Mochi binary)*

------
https://chatgpt.com/codex/tasks/task_e_684cd0f38be0832099651b5dda8473f2
```

---

## 📁 Files Changed

examples/leetcode/68/text-justification.mochi

---

## 🔧 Code Patches (Full Diffs)

@@ -0,0 +1,100 @@
+fun fullJustify(words: list<string>, maxWidth: int): list<string> {
+  var result: list<string> = []
+  var i = 0
+  while i < len(words) {
+    var j = i
+    var lineLen = 0
+    // find how many words fit into the current line
+    while j < len(words) && lineLen + len(words[j]) + (j - i) <= maxWidth {
+      lineLen = lineLen + len(words[j])
+      j = j + 1
+    }
+
+    var line = ""
+    let numWords = j - i
+    if j == len(words) || numWords == 1 {
+      // left justify
+      var k = i
+      while k < j {
+        line = line + words[k]
+        if k < j - 1 {
+          line = line + " "
+        }
+        k = k + 1
+      }
+      while len(line) < maxWidth {
+        line = line + " "
+      }
+    } else {
+      let totalSpaces = maxWidth - lineLen
+      let gaps = numWords - 1
+      let spaceEach = totalSpaces / gaps
+      var extra = totalSpaces % gaps
+      var k = i
+      while k < j {
+        line = line + words[k]
+        if k < j - 1 {
+          var s = 0
+          while s < spaceEach {
+            line = line + " "
+            s = s + 1
+          }
+          if extra > 0 {
+            line = line + " "
+            extra = extra - 1
+          }
+        }
+        k = k + 1
+      }
+    }
+    result = result + [line]
+    i = j
+  }
+  return result
+}
+
+// Test cases from LeetCode
+
+test "example 1" {
+  let words = ["This","is","an","example","of","text","justification."]
+  expect fullJustify(words, 16) == [
+    "This    is    an",
+    "example  of text",
+    "justification.  "
+  ]
+}
+
+test "example 2" {
+  let words = ["What","must","be","acknowledgment","shall","be"]
+  expect fullJustify(words, 16) == [
+    "What   must   be",
+    "acknowledgment  ",
+    "shall be        "
+  ]
+}
+
+test "example 3" {
+  let words = ["Science","is","what","we","understand","well","enough","to","explain","to","a","computer.","Art","is","everything","else","we","do"]
+  expect fullJustify(words, 20) == [
+    "Science  is  what we",
+    "understand   well",
+    "enough to explain to",
+    "a computer.  Art is",
+    "everything else  we",
+    "do                  "
+  ]
+}
+
+/*
+Common Mochi errors and fixes:
+1. Using '=' instead of '==' for comparisons leads to assignment errors.
+   if len(words) = 0 { ... }   // ❌ will not compile
+   if len(words) == 0 { ... }  // ✅ correct
+2. Forgetting to declare a variable as 'var' when you need to modify it.
+   let line = ""               // ❌ immutable
+   line = line + word
+   // Fix: use 'var line = ""' for a mutable string.
+3. Off-by-one mistakes in loops when building lines can cause index errors.
+   while k <= j { ... }        // ❌ runs past end
+   while k < j { ... }         // ✅ correct bound
+*/

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Implementation, tests, and comments exactly match the described LeetCode 68 solution feature.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Code adds only the text justification function with problem-sourced tests and guidance as the PR message states.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both views agree the feature and tests fully correspond to the PR description.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
