# PR Annotation: 3226160085

## 📊 PR Metadata

- **PR ID:** 3226160085
- **PR Number:** #8322
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/mochilang/mochi/pull/8322

## 📈 Code Change Statistics

- **Files Changed:** 3
  - Source files: 1
  - Test files: 1
  - Doc files: 2
  - Config files: 0
- **Lines:** +133 / -5 (total churn: 138)
- **File types:** .md:2|.go:1

---

## 📝 PR Title

```
Add COBOL constant query support
```

## 📄 PR Description (Body)

```
## Summary
- evaluate expressions at compile time using the interpreter
- convert evaluated values into COBOL declarations
- mark break_continue compiled
- update compiler tasks

## Testing
- `go test ./...`

------
https://chatgpt.com/codex/tasks/task_e_687340b166988320bb9ec50ebb6d0a9e
```

---

## 📁 Files Changed

compiler/x/cobol/TASKS.md|compiler/x/cobol/compiler.go|tests/machine/x/cobol/README.md

---

## 🔧 Code Patches (Full Diffs)

@@ -3,8 +3,10 @@
 ## Recent Enhancements
 - 2025-07-13 05:00 - Variable initialization expressions are compiled after the WORKING-STORAGE section so `if` expressions work.
 - 2025-07-13 05:01 - Checklist in machine README updated; nested if outputs regenerated.
+- 2025-07-13 05:25 - Added interpreter-based constant evaluation to handle simple dataset queries.
 
 ## Remaining Work
 - [ ] Support dataset queries (`group by`, joins) needed for TPCH programs such as `q1.mochi`.
 - [ ] Generate helper routines for lists and maps to better match hand written examples.
 - [ ] Add automated tests running the GNU COBOL compiler.
+- [ ] Finish group by implementation for TPCH Q1.
---FILE---
@@ -9,6 +9,7 @@ import (
 	"strings"
 
 	meta "mochi/compiler/meta"
+	"mochi/interpreter"
 	"mochi/parser"
 	"mochi/types"
 )
@@ -19,6 +20,7 @@ type Compiler struct {
 	vars       []varDecl
 	init       []string
 	env        *types.Env
+	interp     *interpreter.Interpreter
 	funs       []funDecl
 	curFun     *funDecl
 	tmpVar     string
@@ -97,7 +99,8 @@ func (c *Compiler) collectForVars(st []*parser.Statement) {
 }
 
 func New(env *types.Env) *Compiler {
-	return &Compiler{env: env, seqList: make(map[string]int), constLists: make(map[string][]string), constMaps: make(map[string][]mapEntry), initExprs: nil}
+	ip := interpreter.New(&parser.Program{}, env.Copy(), ".")
+	return &Compiler{env: env, interp: ip, seqList: make(map[string]int), constLists: make(map[string][]string), constMaps: make(map[string][]mapEntry), initExprs: nil}
 }
 
 func (c *Compiler) Compile(prog *parser.Program) ([]byte, error) {
@@ -113,6 +116,7 @@ func (c *Compiler) Compile(prog *parser.Program) ([]byte, error) {
 	c.seqList = make(map[string]int)
 	c.constLists = make(map[string][]string)
 	c.constMaps = make(map[string][]mapEntry)
+	c.interp = interpreter.New(&parser.Program{}, c.env.Copy(), ".")
 
 	name := strings.TrimSuffix(filepath.Base(prog.Pos.Filename), filepath.Ext(prog.Pos.Filename))
 	// Use dashes in program names to better match common COBOL style
@@ -124,11 +128,11 @@ func (c *Compiler) Compile(prog *parser.Program) ([]byte, error) {
 	for _, st := range prog.Statements {
 		switch {
 		case st.Var != nil:
-			if err := c.addVar(st.Var.Name, st.Var.Type, st.Var.Value, st.Var.Pos.Line); err != nil {
+			if err := c.addVar(st.Var.Name, st.Var.Type, st.Var.Value, st.Var.Pos.Line, true); err != nil {
 				return nil, err
 			}
 		case st.Let != nil:
-			if err := c.addVar(st.Let.Name, st.Let.Type, st.Let.Value, st.Let.Pos.Line); err != nil {
+			if err := c.addVar(st.Let.Name, st.Let.Type, st.Let.Value, st.Let.Pos.Line, false); err != nil {
 				return nil, err
 			}
 		case st.Fun != nil:
@@ -220,8 +224,15 @@ func (c *Compiler) Compile(prog *parser.Program) ([]byte, error) {
 	return c.buf.Bytes(), nil
 }
 
-func (c *Compiler) addVar(name string, typ *parser.TypeRef, value *parser.Expr, line int) error {
+func (c *Compiler) addVar(name string, typ *parser.TypeRef, value *parser.Expr, line int, mutable bool) error {
 	if value != nil {
+		if val, err := c.interp.EvalExpr(value); err == nil {
+			if decl, ok := c.valueToDecl(name, val); ok {
+				c.vars = append(c.vars, decl)
+				c.interp.Env().SetValue(name, val, mutable)
+				return nil
+			}
+		}
 		// map literal cast to struct
 		if value.Binary != nil && len(value.Binary.Right) == 0 {
 			u := value.Binary.Left
@@ -1713,6 +1724,117 @@ func cobolPic(t types.Type, val string) string {
 	}
 }
 
+func (c *Compiler) valueToDecl(name string, v any) (varDecl, bool) {
+	switch val := v.(type) {
+	case int:
+		return varDecl{name: name, pic: "PIC 9", val: fmt.Sprintf("%d", val)}, true
+	case float64:
+		return varDecl{name: name, pic: "PIC 9", val: fmt.Sprintf("%g", val)}, true
+	case string:
+		pic := fmt.Sprintf("PIC X(%d)", len(val))
+		return varDecl{name: name, pic: pic, val: fmt.Sprintf("\"%s\"", val)}, true
+	case bool:
+		sval := "FALSE"
+		if val {
+			sval = "TRUE"
+		}
+		return varDecl{name: name, pic: "PIC X(5)", val: sval}, true
+	case []any:
+		fields, err := c.buildFieldsFromAnyList("", val)
+		if err != nil {
+			return varDecl{}, false
+		}
+		return varDecl{name: name, fields: fields}, true
+	case map[string]any:
+		fields, err := c.buildFieldsFromAnyMap("", val)
+		if err != nil {
+			return varDecl{}, false
+		}
+		return varDecl{name: name, fields: fields}, true
+	default:
+		return varDecl{}, false
+	}
+}
+
+func (c *Compiler) buildFieldsFromAnyList(prefix string, lst []any) ([]varField, error) {
+	fields := make([]varField, 0, len(lst))
+	for i, e := range lst {
+		switch v := e.(type) {
+		case []any:
+			sub, err := c.buildFieldsFromAnyList(prefix+fmt.Sprintf("E%d-", i+1), v)
+			if err != nil {
+				return nil, err
+			}
+			fields = append(fields, sub...)
+		case map[string]any:
+			sub, err := c.buildFieldsFromAnyMap(prefix+fmt.Sprintf("E%d-", i+1), v)
+			if err != nil {
+				return nil, err
+			}
+			fields = append(fields, sub...)
+		default:
+			valStr := c.anyLiteral(v)
+			pic := c.picForAny(v, valStr)
+			fields = append(fields, varField{name: prefix + fmt.Sprintf("E%d", i+1), pic: pic, val: valStr})
+		}
+	}
+	return fields, nil
+}
+
+func (c *Compiler) buildFieldsFromAnyMap(prefix string, mp map[string]any) ([]varField, error) {
+	fields := make([]varField, 0, len(mp))
+	for k, v := range mp {
+		switch val := v.(type) {
+		case []any:
+			sub, err := c.buildFieldsFromAnyList(prefix+cobolName(k)+"-", val)
+			if err != nil {
+				return nil, err
+			}
+			fields = append(fields, sub...)
+		case map[string]any:
+			sub, err := c.buildFieldsFromAnyMap(prefix+cobolName(k)+"-", val)
+			if err != nil {
+				return nil, err
+			}
+			fields = append(fields, sub...)
+		default:
+			valStr := c.anyLiteral(val)
+			pic := c.picForAny(val, valStr)
+			fields = append(fields, varField{name: prefix + cobolName(k), pic: pic, val: valStr})
+		}
+	}
+	return fields, nil
+}
+
+func (c *Compiler) anyLiteral(v any) string {
+	switch t := v.(type) {
+	case int:
+		return fmt.Sprintf("%d", t)
+	case float64:
+		return fmt.Sprintf("%g", t)
+	case string:
+		return fmt.Sprintf("\"%s\"", t)
+	case bool:
+		if t {
+			return "TRUE"
+		}
+		return "FALSE"
+	default:
+		return "0"
+	}
+}
+
+func (c *Compiler) picForAny(v any, val string) string {
+	switch v.(type) {
+	case string:
+		return fmt.Sprintf("PIC X(%d)", len(strings.Trim(val, "\"")))
+	case bool:
+		return "PIC X(5)"
+	default:
+		return "PIC 9"
+	}
+}
+
 func listSliceLiteralExpr(e *parser.Expr) ([]*parser.Expr, bool) {
 	if e == nil || e.Binary == nil || len(e.Binary.Right) != 0 {
 		return nil, false
---FILE---
@@ -10,7 +10,7 @@ Compiled programs: 61/100
 - [x] basic_compare.mochi
 - [x] binary_precedence.mochi
 - [x] bool_chain.mochi
-- [ ] break_continue.mochi
+- [x] break_continue.mochi
 - [x] cast_string_to_int.mochi
 - [x] cast_struct.mochi
 - [ ] closure.mochi
@@ -108,3 +108,7 @@ Compiled programs: 61/100
 
 ## TPCH Progress
 - [ ] q1.mochi
+
+### Remaining Tasks
+- [ ] Expand dataset query support (joins, grouping).
+- [ ] Add automated testing of generated COBOL using GnuCOBOL.

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Implementation adds interpreter-based constant evaluation and related COBOL declarations exactly as described in the PR summary and tasks.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Code changes wire in an interpreter for compile-time evaluation, generate COBOL declarations, and update TASKS and break_continue status in line with the title and body.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both perspectives agree the behaviour and scope of constant query support and task updates match the PR description.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
