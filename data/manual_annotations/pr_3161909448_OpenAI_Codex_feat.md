# PR Annotation: 3161909448

## 📊 PR Metadata

- **PR ID:** 3161909448
- **PR Number:** #2215
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/mochilang/mochi/pull/2215

## 📈 Code Change Statistics

- **Files Changed:** 2
  - Source files: 1
  - Test files: 0
  - Doc files: 1
  - Config files: 0
- **Lines:** +44 / -4 (total churn: 48)
- **File types:** .md:1|.go:1

---

## 📝 PR Title

```
Add if expression support to COBOL backend
```

## 📄 PR Description (Body)

```
## Summary
- expand COBOL backend to handle `if` expressions
- document remaining unsupported features in COBOL README

## Testing
- `go test ./...`

------
https://chatgpt.com/codex/tasks/task_e_6854e616d40c8320b7c2783a4ec03214
```

---

## 📁 Files Changed

compile/cobol/README.md|compile/cobol/compiler.go

---

## 🔧 Code Patches (Full Diffs)

@@ -155,10 +155,12 @@ Only a narrow slice of Mochi is recognised by this backend. Missing
 capabilities include:
 
 - Nested function definitions
-- `continue` statements in loops
 - Structs, unions and other complex types
+- Map literals and indexing operations
+- Match expressions
 - Query expressions such as `from`/`sort by`/`select`
-- Streams, LLM helpers and extern objects
+- Agents, streams and extern objects
+- LLM helpers, load/save/fetch and other I/O features
 
 Programs using these constructs will fail to compile.
 
@@ -173,9 +175,10 @@ for production use.
 The COBOL backend implements only a tiny portion of Mochi. Features that remain
 unsupported include:
 
-- `break` and `continue` statements in loops
 - Map literals and indexing operations
+- Match expressions
 - Dataset query expressions like `from ... sort by ...`
-- LLM helpers and concurrency primitives
+- Agents, stream handling, and concurrency primitives
+- LLM helpers and other advanced runtime features
 
 Programs relying on these constructs will fail to compile.
---FILE---
@@ -628,10 +628,47 @@ func (c *Compiler) expr(n *ast.Node) string {
 			return inner
 		}
 		return "(" + inner + ")"
+	case "if_expr":
+		return c.compileIfExpr(n)
 	}
 	return "0"
 }
 
+func (c *Compiler) compileIfExpr(n *ast.Node) string {
+	cond := c.expr(n.Children[0])
+	thenExpr := c.expr(n.Children[1])
+	tmp := c.newTemp()
+	c.declare(fmt.Sprintf("01 %s %s", tmp, c.picForExpr(n.Children[1])))
+	var elseExpr string
+	if len(n.Children) > 2 {
+		if n.Children[2].Kind == "if_expr" {
+			elseExpr = c.compileIfExpr(n.Children[2])
+		} else {
+			elseExpr = c.expr(n.Children[2])
+		}
+	}
+	c.writeln(fmt.Sprintf("    IF %s", cond))
+	c.indent++
+	if c.isStringExpr(n.Children[1]) {
+		c.writeln(fmt.Sprintf("    MOVE %s TO %s", thenExpr, tmp))
+	} else {
+		c.writeln(fmt.Sprintf("    COMPUTE %s = %s", tmp, thenExpr))
+	}
+	c.indent--
+	if elseExpr != "" {
+		c.writeln("    ELSE")
+		c.indent++
+		if c.isStringExpr(n.Children[2]) || (n.Children[2].Kind == "if_expr" && c.isStringExpr(n.Children[2])) {
+			c.writeln(fmt.Sprintf("    MOVE %s TO %s", elseExpr, tmp))
+		} else {
+			c.writeln(fmt.Sprintf("    COMPUTE %s = %s", tmp, elseExpr))
+		}
+		c.indent--
+	}
+	c.writeln("    END-IF")
+	return tmp
+}
+
 func extractInt(n *ast.Node) int {
 	if n.Kind == "int" {
 		switch v := n.Value.(type) {

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The PR advertises adding if-expression support and updating docs, and the diff wires a new `if_expr` case with a dedicated compiler function plus COBOL README edits about other unsupported features.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The new `compileIfExpr` logic and `if_expr` branch match the described backend expansion, while README changes strictly clarify limitations without claiming implemented behavior.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both reviewers agree the implementation and documentation changes align tightly with the stated goal of supporting if expressions in the COBOL backend.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
