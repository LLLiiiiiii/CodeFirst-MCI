# PR Annotation: 3242920569

## 📊 PR Metadata

- **PR ID:** 3242920569
- **PR Number:** #9700
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/mochilang/mochi/pull/9700

## 📈 Code Change Statistics

- **Files Changed:** 1
  - Source files: 1
  - Test files: 0
  - Doc files: 0
  - Config files: 0
- **Lines:** +19 / -0 (total churn: 19)
- **File types:** .go:1

---

## 📝 PR Title

```
Add basic input and time builtins for Java compiler
```

## 📄 PR Description (Body)

```
## Summary
- extend Java compiler with `input` and `now` built-ins
- expose a shared `Scanner` when input is used

## Testing
- `go vet ./...`
- `go test ./compiler/x/java -run Test -tags slow -c`

------
https://chatgpt.com/codex/tasks/task_e_687a2b43a7dc832092d597233ea2e528
```

---

## 📁 Files Changed

compiler/x/java/compiler.go

---

## 🔧 Code Patches (Full Diffs)

@@ -283,6 +283,9 @@ func (c *Compiler) Compile(prog *parser.Program) ([]byte, error) {
 	}
 	c.writeln(fmt.Sprintf("public class %s {", c.className))
 	c.indent++
+	if c.helpers["scanner"] {
+		c.writeln("static java.util.Scanner scanner = new java.util.Scanner(System.in);")
+	}
 	// global declarations
 	for _, s := range prog.Statements {
 		switch {
@@ -1042,6 +1045,10 @@ func (c *Compiler) inferType(e *parser.Expr) string {
 			return "String"
 		case "substring":
 			return "String"
+		case "now":
+			return "long"
+		case "input":
+			return "String"
 		case "concat":
 			if len(p.Call.Args) == 0 {
 				return "List<?>"
@@ -2804,6 +2811,18 @@ func (c *Compiler) compilePrimary(p *parser.Primary) (string, error) {
 				return fmt.Sprintf("%s.substring(%s, %s)", target, start, end), nil
 			}
 			return fmt.Sprintf("%s.substring(%s)", target, start), nil
+		case "now":
+			if len(p.Call.Args) != 0 {
+				return "", fmt.Errorf("now expects no arguments at line %d", p.Pos.Line)
+			}
+			return "System.currentTimeMillis()", nil
+		case "input":
+			if len(p.Call.Args) != 0 {
+				return "", fmt.Errorf("input expects no arguments at line %d", p.Pos.Line)
+			}
+			c.helpers["scanner"] = true
+			c.needUtilImports = true
+			return "scanner.nextLine()", nil
 		case "append":
 			if len(p.Call.Args) != 2 {
 				return "", fmt.Errorf("append expects 2 arguments at line %d", p.Pos.Line)

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Both `input` and `now` built-ins were added to the Java compiler with correct type inference and compilation logic, and a shared Scanner is exposed when input is used as described.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR description accurately matches the implementation - input and now built-ins added with proper Java code generation, and Scanner is conditionally declared when input is used.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR description perfectly matches the code changes, with both built-ins correctly implemented and Scanner handling as described.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
