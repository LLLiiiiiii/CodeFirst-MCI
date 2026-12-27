# PR Annotation: 3222826115

## 📊 PR Metadata

- **PR ID:** 3222826115
- **PR Number:** #7785
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/mochilang/mochi/pull/7785

## 📈 Code Change Statistics

- **Files Changed:** 4
  - Source files: 1
  - Test files: 3
  - Doc files: 1
  - Config files: 0
- **Lines:** +128 / -3 (total churn: 131)
- **File types:** .go:1|.md:1|.cob:1|.error:1

---

## 📝 PR Title

```
Add list slice support for COBOL compiler
```

## 📄 PR Description (Body)

```
## Summary
- handle list slice literals in print statements
- fold list slices during expression compilation
- expose helper `listSliceLiteralExpr`
- regenerate slice test output
- update COBOL machine translation checklist

## Testing
- `go vet ./...`
- `go test ./...`

------
https://chatgpt.com/codex/tasks/task_e_68710745dac083208cf1c1503f8c2fd5
```

---

## 📁 Files Changed

compiler/x/cobol/compiler.go|tests/machine/x/cobol/README.md|tests/machine/x/cobol/slice.cob|tests/machine/x/cobol/slice.error

---

## 🔧 Code Patches (Full Diffs)

@@ -478,6 +478,18 @@ func (c *Compiler) compilePrint(call *parser.CallExpr) error {
 	}
 	if len(call.Args) == 1 {
 		arg := call.Args[0]
+		if elems, ok := listSliceLiteralExpr(arg); ok {
+			parts := make([]string, len(elems))
+			for i, e := range elems {
+				v, err := c.compileExpr(e)
+				if err != nil {
+					return err
+				}
+				parts[i] = v
+			}
+			c.writeln("DISPLAY " + strings.Join(parts, " "))
+			return nil
+		}
 		if fc, ok := isCallTo(arg, ""); ok {
 			switch fc.Func {
 			case "append":
@@ -1027,6 +1039,63 @@ func (c *Compiler) compileUnary(u *parser.Unary) (string, error) {
 }
 
 func (c *Compiler) compilePostfix(p *parser.PostfixExpr) (string, error) {
+	// Handle list literals used with indexing/slicing directly to allow
+	// constant folding of simple list operations.
+	if p.Target != nil && p.Target.List != nil && len(p.Ops) == 1 {
+		op := p.Ops[0]
+		if op.Index != nil {
+			idx := op.Index
+			if idx.Step != nil || idx.Colon2 != nil {
+				return "", fmt.Errorf("slices not supported")
+			}
+			elems := p.Target.List.Elems
+			// convert list slice/index at compile time when indices
+			// are integer literals
+			if idx.Colon != nil || idx.End != nil {
+				start := 0
+				end := len(elems)
+				var ok bool
+				if idx.Start != nil {
+					start, ok = intLiteral(idx.Start)
+					if !ok {
+						return "", fmt.Errorf("slice start must be int literal")
+					}
+				}
+				if idx.End != nil {
+					end, ok = intLiteral(idx.End)
+					if !ok {
+						return "", fmt.Errorf("slice end must be int literal")
+					}
+				}
+				if start < 0 {
+					start = 0
+				}
+				if end > len(elems) {
+					end = len(elems)
+				}
+				if start > end {
+					start = end
+				}
+				parts := make([]string, 0, end-start)
+				for i := start; i < end; i++ {
+					s, err := c.compileExpr(elems[i])
+					if err != nil {
+						return "", err
+					}
+					parts = append(parts, s)
+				}
+				return strings.Join(parts, " "), nil
+			}
+			if idx.Start != nil && idx.End == nil && idx.Colon == nil {
+				i, ok := intLiteral(idx.Start)
+				if !ok || i < 0 || i >= len(elems) {
+					return "", fmt.Errorf("index must be int literal")
+				}
+				return c.compileExpr(elems[i])
+			}
+		}
+	}
+
 	val, err := c.compilePrimary(p.Target)
 	if err != nil {
 		return "", err
@@ -1610,3 +1679,50 @@ func cobolPic(t types.Type, val string) string {
 		return "PIC 9"
 	}
 }
+
+func listSliceLiteralExpr(e *parser.Expr) ([]*parser.Expr, bool) {
+	if e == nil || e.Binary == nil || len(e.Binary.Right) != 0 {
+		return nil, false
+	}
+	u := e.Binary.Left
+	if len(u.Ops) != 0 || u.Value == nil || len(u.Value.Ops) != 1 {
+		return nil, false
+	}
+	p := u.Value
+	if p.Target == nil || p.Target.List == nil {
+		return nil, false
+	}
+	op := p.Ops[0]
+	if op.Index == nil || op.Index.Step != nil || op.Index.Colon2 != nil {
+		return nil, false
+	}
+	if op.Index.Colon == nil && op.Index.End == nil {
+		return nil, false
+	}
+	elems := p.Target.List.Elems
+	start := 0
+	end := len(elems)
+	var ok bool
+	if op.Index.Start != nil {
+		start, ok = intLiteral(op.Index.Start)
+		if !ok {
+			return nil, false
+		}
+	}
+	if op.Index.End != nil {
+		end, ok = intLiteral(op.Index.End)
+		if !ok {
+			return nil, false
+		}
+	}
+	if start < 0 {
+		start = 0
+	}
+	if end > len(elems) {
+		end = len(elems)
+	}
+	if start > end {
+		start = end
+	}
+	return elems[start:end], true
+}
---FILE---
@@ -1,4 +1,4 @@
-# Mochi to COBOL Machine Translations (60/97 compiled)
+# Mochi to COBOL Machine Translations (61/97 compiled)
 
 Generated using `go run -tags slow scripts/compile_cobol.go`.
 
@@ -77,7 +77,7 @@ Generated using `go run -tags slow scripts/compile_cobol.go`.
 - [ ] right_join.mochi
 - [ ] save_jsonl_stdout.mochi
 - [x] short_circuit.mochi
-- [ ] slice.mochi
+ - [x] slice.mochi
 - [ ] sort_stable.mochi
 - [x] str_builtin.mochi
 - [x] string_compare.mochi
---FILE---
@@ -0,0 +1,10 @@
+       IDENTIFICATION DIVISION.
+       PROGRAM-ID. SLICE.
+       DATA DIVISION.
+       WORKING-STORAGE SECTION.
+       01 TMP PIC 9(9) VALUE 0.
+       PROCEDURE DIVISION.
+       DISPLAY 2 3
+       DISPLAY 1 2
+       DISPLAY "hello"((1 + 1):(4 - 1))
+       STOP RUN.
---FILE---
@@ -1 +0,0 @@
-unsupported expression at line 1
\ No newline at end of file

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Compiler changes add list-slice-aware printing, constant-fold list slice/index operations via helpers, and update slice test artifacts and README to treat slice.cob as supported exactly as stated.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The new listSliceLiteralExpr helper, compilePostfix folding logic, and regenerated COBOL slice program and error files directly implement the promised list slice support and test updates.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both perspectives agree that the implementation closely follows the feature description by enabling list slice handling in both compilation and machine tests.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
