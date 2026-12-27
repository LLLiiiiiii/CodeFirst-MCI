# PR Annotation: 3204643957

## 📊 PR Metadata

- **PR ID:** 3204643957
- **PR Number:** #5168
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/mochilang/mochi/pull/5168

## 📈 Code Change Statistics

- **Files Changed:** 5
  - Source files: 1
  - Test files: 4
  - Doc files: 0
  - Config files: 0
- **Lines:** +64 / -12 (total churn: 76)
- **File types:** .error:2|.mochi:2|.go:1

---

## 📝 PR Title

```
Improve any2mochi Go translation
```

## 📄 PR Description (Body)

```
## Summary
- support map membership assignments in Go converter
- update golden outputs for Go tests

## Testing
- `go test ./tools/any2mochi -run TestConvertGo_Golden -tags slow`
- `go test ./...`

------
https://chatgpt.com/codex/tasks/task_e_6868ee03cfe0832090279c6755d1a1ed
```

---

## 📁 Files Changed

tests/any2mochi/go/map_ops.go.error|tests/any2mochi/go/map_ops.go.mochi|tests/any2mochi/go/while_membership.go.error|tests/any2mochi/go/while_membership.go.mochi|tools/any2mochi/go_translator.go

---

## 🔧 Code Patches (Full Diffs)

@@ -1,6 +0,0 @@
-tests/compiler/go/map_ops.go.out:13: unsupported assignment
->>> 12:    _tmp1 := m
-13:>>> _, _tmp2 := _tmp1[_tmp0]
-14:    if _tmp2 {
-15:    fmt.Println(m[1])
-
---FILE---
@@ -0,0 +1,11 @@
+var m = {}
+m[1] = 10
+m[2] = 20
+let _tmp0 = 1
+let _tmp1 = m
+let _tmp2 = _tmp0 in _tmp1
+if _tmp2 {
+  print(str(m[1]))
+}
+print(str(m[2]))
+
---FILE---
@@ -1,6 +0,0 @@
-tests/compiler/go/while_membership.go.out:17: unsupported assignment
->>> 16:    _tmp1 := set
-17:>>> _, _tmp2 := _tmp1[_tmp0]
-18:    if !(_tmp2) {
-19:    break
-
---FILE---
@@ -0,0 +1,18 @@
+var set = {}
+for n in [1, 2, 3] {
+  set[n] = true
+}
+var i = 1
+var count = 0
+while true {
+  let _tmp0 = i
+  let _tmp1 = set
+  let _tmp2 = _tmp0 in _tmp1
+  if !_tmp2 {
+  break
+}
+  i = (i + 1)
+  count = (count + 1)
+}
+print(str(count))
+
---FILE---
@@ -229,6 +229,41 @@ func (c *converter) translateStmt(s ast.Stmt) (string, error) {
 	case *ast.ExprStmt:
 		return c.translateExprStmt(st)
 	case *ast.AssignStmt:
+		if len(st.Lhs) == 2 && len(st.Rhs) == 1 {
+			// Handle map lookup with existence check: v, ok := m[k]
+			idx, ok := st.Rhs[0].(*ast.IndexExpr)
+			if ok {
+				mapExpr, err := c.translateExpr(idx.X)
+				if err != nil {
+					return "", err
+				}
+				keyExpr, err := c.translateExpr(idx.Index)
+				if err != nil {
+					return "", err
+				}
+				var lines []string
+				if id, ok := st.Lhs[0].(*ast.Ident); ok && id.Name != "_" {
+					target := fmt.Sprintf("%s[%s]", mapExpr, keyExpr)
+					if st.Tok == token.DEFINE {
+						lines = append(lines, fmt.Sprintf("let %s = %s", id.Name, target))
+					} else if st.Tok == token.ASSIGN {
+						lines = append(lines, fmt.Sprintf("%s = %s", id.Name, target))
+					} else {
+						return "", c.errorf(st, "unsupported assign op %s", st.Tok)
+					}
+				}
+				if id, ok := st.Lhs[1].(*ast.Ident); ok && id.Name != "_" {
+					cond := fmt.Sprintf("%s in %s", keyExpr, mapExpr)
+					if st.Tok == token.DEFINE {
+						lines = append(lines, fmt.Sprintf("let %s = %s", id.Name, cond))
+					} else if st.Tok == token.ASSIGN {
+						lines = append(lines, fmt.Sprintf("%s = %s", id.Name, cond))
+					}
+				}
+				return strings.Join(lines, "\n"), nil
+			}
+			return "", c.errorf(st, "unsupported assignment")
+		}
 		if len(st.Lhs) != 1 || len(st.Rhs) != 1 {
 			return "", c.errorf(st, "unsupported assignment")
 		}

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Converter changes add support for Go map membership assignments with updated golden tests, matching the stated feature.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Implementation handles v, ok := m[k] translation and adjusts test outputs consistent with the PR summary.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotations agree the new translation logic and updated golden files implement the described map membership support.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
