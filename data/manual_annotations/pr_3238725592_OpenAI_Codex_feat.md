# PR Annotation: 3238725592

## 📊 PR Metadata

- **PR ID:** 3238725592
- **PR Number:** #9254
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/mochilang/mochi/pull/9254

## 📈 Code Change Statistics

- **Files Changed:** 3
  - Source files: 1
  - Test files: 1
  - Doc files: 2
  - Config files: 0
- **Lines:** +11 / -0 (total churn: 11)
- **File types:** .md:2|.go:1

---

## 📝 PR Title

```
Improve Fortran compiler constant folding
```

## 📄 PR Description (Body)

```
## Summary
- inline constant results for `len` and `count` when called on list literals
- document new behaviour in TASKS and machine README

## Testing
- `go test ./compiler/x/fortran -run VMValid_Golden -tags slow -count=1`

------
https://chatgpt.com/codex/tasks/task_e_6878b73f3d3c8320b491a00a2c87115b
```

---

## 📁 Files Changed

compiler/x/fortran/TASKS.md|compiler/x/fortran/compiler.go|tests/machine/x/fortran/README.md

---

## 🔧 Code Patches (Full Diffs)

@@ -44,6 +44,8 @@
   compilation checklist in `tests/machine/x/fortran/README.md`.
 - 2025-07-17 07:00: The compiler runs the type checker before emitting code so
   variables inferred from external functions use the correct Fortran types.
+- 2025-07-17 08:30: `len` and `count` constant-fold list literals to numeric
+  literals during code generation, avoiding runtime size checks.
 
 ## Remaining Work
 - [x] Support query compilation with joins and group-by for TPC-H `q1.mochi`.
---FILE---
@@ -1167,6 +1167,9 @@ func (c *Compiler) compileCall(call *parser.CallExpr) (string, error) {
 		if len(call.Args) != 1 {
 			return "", fmt.Errorf("len expects 1 arg")
 		}
+		if lst := listLiteral(call.Args[0]); lst != nil {
+			return fmt.Sprintf("%d", len(lst.Elems)), nil
+		}
 		if types.IsStringExpr(call.Args[0], c.env) {
 			return fmt.Sprintf("len(%s)", args[0]), nil
 		}
@@ -1196,6 +1199,9 @@ func (c *Compiler) compileCall(call *parser.CallExpr) (string, error) {
 		if len(call.Args) != 1 {
 			return "", fmt.Errorf("count expects 1 arg")
 		}
+		if lst := listLiteral(call.Args[0]); lst != nil {
+			return fmt.Sprintf("%d", len(lst.Elems)), nil
+		}
 		return fmt.Sprintf("size(%s)", args[0]), nil
 	case "str":
 		if len(call.Args) != 1 {
---FILE---
@@ -2,6 +2,9 @@
 
 The Fortran backend compiles each Mochi program under `tests/vm/valid`. This directory stores the generated `.f90` source files and their runtime output. No `.error` files are present because all examples compile successfully.
 
+List literal lengths are now computed at compile time so programs using `len` or
+`count` on constant arrays avoid runtime helper code.
+
 Compiled programs: 100/100
 
 Checklist:

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The PR description accurately describes constant folding optimization for `len` and `count` on list literals, and the code implementation matches exactly with checks for list literals returning compile-time constants.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The implementation correctly adds compile-time constant folding for list literal lengths, matching the described optimization goal and documentation updates.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR description precisely matches the code changes implementing constant folding for list literals in `len` and `count` functions.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
