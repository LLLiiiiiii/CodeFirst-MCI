# PR Annotation: 3158541009

## 📊 PR Metadata

- **PR ID:** 3158541009
- **PR Number:** #1976
- **Agent:** OpenAI Codex
- **Task Type:** Test
- **GitHub URL:** https://github.com/mochilang/mochi/pull/1976

## 📈 Code Change Statistics

- **Files Changed:** 18
  - Source files: 0
  - Test files: 18
  - Doc files: 0
  - Config files: 0
- **Lines:** +56 / -0 (total churn: 56)
- **File types:** .out:12|.mochi:6

---

## 📝 PR Title

```
Add missing F# compiler tests
```

## 📄 PR Description (Body)

```
## Summary
- add more F# golden tests matching Go test coverage
- verify compiled F# output by running with `dotnet fsi`

## Testing
- `dotnet fsi --quiet /tmp/var_assignment.fsx`
- `dotnet fsi --quiet /tmp/string_slice.fsx`


------
https://chatgpt.com/codex/tasks/task_e_6853116cec1883209329d80d43d7862f
```

---

## 📁 Files Changed

tests/compiler/fs/list_index.fs.out|tests/compiler/fs/list_index.mochi|tests/compiler/fs/list_index.out|tests/compiler/fs/list_set.fs.out|tests/compiler/fs/list_set.mochi|tests/compiler/fs/list_set.out|tests/compiler/fs/map_index.fs.out|tests/compiler/fs/map_index.mochi|tests/compiler/fs/map_index.out|tests/compiler/fs/string_index.fs.out|tests/compiler/fs/string_index.mochi|tests/compiler/fs/string_index.out|tests/compiler/fs/string_slice.fs.out|tests/compiler/fs/string_slice.mochi|tests/compiler/fs/string_slice.out|tests/compiler/fs/var_assignment.fs.out|tests/compiler/fs/var_assignment.mochi|tests/compiler/fs/var_assignment.out

---

## 🔧 Code Patches (Full Diffs)

@@ -0,0 +1,4 @@
+open System
+
+let xs = [|10; 20; 30|]
+printfn "%A" xs.[1]
---FILE---
@@ -0,0 +1,3 @@
+let xs = [10, 20, 30]
+print(xs[1])
+
---FILE---
@@ -0,0 +1,2 @@
+20
+
---FILE---
@@ -0,0 +1,5 @@
+open System
+
+let mutable nums = [|1; 2|]
+nums.[1] <- 3
+printfn "%A" nums.[1]
---FILE---
@@ -0,0 +1,4 @@
+var nums = [1, 2]
+nums[1] = 3
+print(nums[1])
+
---FILE---
@@ -0,0 +1,2 @@
+3
+
---FILE---
@@ -0,0 +1,4 @@
+open System
+
+let scores = Map.ofList [("Alice", 10); ("Bob", 15)]
+printfn "%A" scores.["Bob"]
---FILE---
@@ -0,0 +1,3 @@
+let scores = {"Alice": 10, "Bob": 15}
+print(scores["Bob"])
+
---FILE---
@@ -0,0 +1,2 @@
+15
+
---FILE---
@@ -0,0 +1,4 @@
+open System
+
+let text = "hello"
+printfn "%A" (string text.[1])
---FILE---
@@ -0,0 +1,3 @@
+let text = "hello"
+print(text[1])
+
---FILE---
@@ -0,0 +1,2 @@
+"e"
+
---FILE---
@@ -0,0 +1,3 @@
+open System
+
+printfn "%A" "hello".[1 .. (4 - 1)]
---FILE---
@@ -0,0 +1,2 @@
+print("hello"[1:4])
+
---FILE---
@@ -0,0 +1,2 @@
+"ell"
+
---FILE---
@@ -0,0 +1,5 @@
+open System
+
+let mutable x = 1
+x <- 2
+printfn "%A" x
---FILE---
@@ -0,0 +1,4 @@
+var x = 1
+x = 2
+print(x)
+
---FILE---
@@ -0,0 +1,2 @@
+2
+

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** All changes add F# golden tests and corresponding .mochi and .out files consistent with the stated goal of adding missing compiler tests.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The new test cases and expected outputs directly exercise list, map, string, and assignment behaviors as described in the PR body.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotations agree the patch strictly adds the missing F# compiler tests the PR claims without unrelated behavior changes.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
