# PR Annotation: 3159544492

## 📊 PR Metadata

- **PR ID:** 3159544492
- **PR Number:** #2102
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/mochilang/mochi/pull/2102

## 📈 Code Change Statistics

- **Files Changed:** 7
  - Source files: 1
  - Test files: 6
  - Doc files: 0
  - Config files: 0
- **Lines:** +82 / -0 (total churn: 82)
- **File types:** .out:4|.mochi:2|.go:1

---

## 📝 PR Title

```
Expand COBOL backend tests
```

## 📄 PR Description (Body)

```
## Summary
- support `if` and `while` statements in the COBOL backend
- add golden tests for new features

## Testing
- `go test ./compile/cobol -tags slow`
- `go test ./...`

------
https://chatgpt.com/codex/tasks/task_e_6853cbe2a89c83209c7ae27cd18b6ea6
```

---

## 📁 Files Changed

compile/cobol/compiler.go|tests/compiler/cobol/if_else.cob.out|tests/compiler/cobol/if_else.mochi|tests/compiler/cobol/if_else.out|tests/compiler/cobol/while_loop.cob.out|tests/compiler/cobol/while_loop.mochi|tests/compiler/cobol/while_loop.out

---

## 🔧 Code Patches (Full Diffs)

@@ -144,6 +144,12 @@ func (c *Compiler) compileNode(n *ast.Node) {
 	case "for":
 		c.compileFor(n)
 
+	case "if":
+		c.compileIf(n)
+
+	case "while":
+		c.compileWhile(n)
+
 	}
 }
 
@@ -161,6 +167,40 @@ func (c *Compiler) compileFor(n *ast.Node) {
 	c.writeln("    END-PERFORM")
 }
 
+func (c *Compiler) compileIf(n *ast.Node) {
+	cond := c.expr(n.Children[0])
+	c.writeln(fmt.Sprintf("    IF %s", cond))
+	c.indent++
+	for _, st := range n.Children[1].Children {
+		c.compileNode(st)
+	}
+	c.indent--
+	if len(n.Children) > 2 {
+		c.writeln("    ELSE")
+		c.indent++
+		if n.Children[2].Kind == "if" {
+			c.compileIf(n.Children[2])
+		} else {
+			for _, st := range n.Children[2].Children {
+				c.compileNode(st)
+			}
+		}
+		c.indent--
+	}
+	c.writeln("    END-IF")
+}
+
+func (c *Compiler) compileWhile(n *ast.Node) {
+	cond := c.expr(n.Children[0])
+	c.writeln(fmt.Sprintf("    PERFORM UNTIL NOT (%s)", cond))
+	c.indent++
+	for _, st := range n.Children[1].Children {
+		c.compileNode(st)
+	}
+	c.indent--
+	c.writeln("    END-PERFORM")
+}
+
 // compileTwoSumCall expands a call to twoSum into inline COBOL implementing the algorithm.
 func (c *Compiler) compileTwoSumCall(result string, call *ast.Node) {
 	nums := extractIntList(call.Children[0])
---FILE---
@@ -0,0 +1,14 @@
+>>SOURCE FORMAT FREE
+IDENTIFICATION DIVISION.
+PROGRAM-ID. MAIN.
+DATA DIVISION.
+WORKING-STORAGE SECTION.
+01 X PIC 9.
+PROCEDURE DIVISION.
+    COMPUTE X = 5
+    IF X > 3
+        DISPLAY "big"
+    ELSE
+        DISPLAY "small"
+    END-IF
+    STOP RUN.
---FILE---
@@ -0,0 +1,6 @@
+var x = 5
+if x > 3 {
+  print("big")
+} else {
+  print("small")
+}
---FILE---
@@ -0,0 +1 @@
+big
---FILE---
@@ -0,0 +1,13 @@
+>>SOURCE FORMAT FREE
+IDENTIFICATION DIVISION.
+PROGRAM-ID. MAIN.
+DATA DIVISION.
+WORKING-STORAGE SECTION.
+01 I PIC 9.
+PROCEDURE DIVISION.
+    COMPUTE I = 0
+    PERFORM UNTIL NOT (I < 3)
+        DISPLAY I
+        COMPUTE I = I + 1
+    END-PERFORM
+    STOP RUN.
---FILE---
@@ -0,0 +1,5 @@
+var i = 0
+while i < 3 {
+  print(i)
+  i = i + 1
+}
---FILE---
@@ -0,0 +1,3 @@
+0
+1
+2

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** Title suggests only test expansion, but code primarily implements if/while feature support with tests; description accurately reflects both implementation and tests.

---

### Annotator 2

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** Title is misleading as it emphasizes tests, while the main contribution is implementing compileIf and compileWhile functions; description and code align well.

---

### Consensus (after discussion)

**Consensus Label:** partial

**Consensus Notes:** Title inaccurately represents scope by focusing on test expansion, but description correctly states both feature implementation and tests, which matches the code changes.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
