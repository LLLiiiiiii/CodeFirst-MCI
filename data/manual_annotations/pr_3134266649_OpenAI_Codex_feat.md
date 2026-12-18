# PR Annotation: 3134266649

## 📊 PR Metadata

- **PR ID:** 3134266649
- **PR Number:** #351
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/mochilang/mochi/pull/351

## 📈 Code Change Statistics

- **Files Changed:** 12
  - Source files: 5
  - Test files: 7
  - Doc files: 0
  - Config files: 0
- **Lines:** +125 / -1 (total churn: 126)
- **File types:** .go:4|.mochi:4|.golden:2|.out:1|.jsonl:1

---

## 📝 PR Title

```
Add JSONL loader with options
```

## 📄 PR Description (Body)

```
## Summary
- extend `load` syntax to accept `with { ... }` options
- allow interpreter to load JSONL via `format: "jsonl"`
- add `LoadJSONL` helper in runtime
- add example for loading JSONL with options
- test parser, type checker, and interpreter with new functionality

## Testing
- `go test ./...`

------
https://chatgpt.com/codex/tasks/task_e_6848606dbf248320b311f3ceed88e64d
```

---

## 📁 Files Changed

ast/convert.go|examples/load_with.mochi|interpreter/interpreter.go|parser/parser.go|runtime/data/jsonl.go|tests/interpreter/valid/load_jsonl.mochi|tests/interpreter/valid/load_jsonl.out|tests/interpreter/valid/people.jsonl|tests/parser/valid/load_with_expr.golden|tests/parser/valid/load_with_expr.mochi|tests/types/valid/load_with.golden|tests/types/valid/load_with.mochi

---

## 🔧 Code Patches (Full Diffs)

@@ -455,6 +455,9 @@ func FromPrimary(p *parser.Primary) *Node {
 		if p.Load.Type != nil {
 			n.Children = append(n.Children, FromTypeRef(p.Load.Type))
 		}
+		if p.Load.With != nil {
+			n.Children = append(n.Children, FromExpr(p.Load.With))
+		}
 		return n
 
 	case p.Lit != nil:
---FILE---
@@ -0,0 +1,16 @@
+// load_with.mochi
+// Load JSONL file into a typed list with options
+
+extern type Person {
+  name: string,
+  age: int,
+  email: string
+}
+
+let people = load "people.jsonl" as Person with {
+  format: "jsonl"
+}
+
+for p in people {
+  print(p.name, "is", p.age, "years old. Email:", p.email)
+}
---FILE---
@@ -1044,7 +1044,28 @@ func (i *Interpreter) evalPrimary(p *parser.Primary) (any, error) {
 		return mhttp.FetchWith(urlStr, opts)
 
 	case p.Load != nil:
-		rows, err := data.LoadCSV(p.Load.Path)
+		format := "csv"
+		if p.Load.With != nil {
+			v, err := i.evalExpr(p.Load.With)
+			if err != nil {
+				return nil, err
+			}
+			opts := toAnyMap(v)
+			if f, ok := opts["format"].(string); ok {
+				format = f
+			}
+		}
+
+		var (
+			rows []map[string]any
+			err  error
+		)
+		switch format {
+		case "jsonl":
+			rows, err = data.LoadJSONL(p.Load.Path)
+		default:
+			rows, err = data.LoadCSV(p.Load.Path)
+		}
 		if err != nil {
 			return nil, err
 		}
---FILE---
@@ -325,6 +325,7 @@ type LoadExpr struct {
 	Pos  lexer.Position
 	Path string   `parser:"'load' @String 'as'"`
 	Type *TypeRef `parser:"@@"`
+	With *Expr    `parser:"[ 'with' @@ ]"`
 }
 
 type QueryExpr struct {
---FILE---
@@ -0,0 +1,33 @@
+package data
+
+import (
+	"bufio"
+	"encoding/json"
+	"os"
+)
+
+// LoadJSONL reads a JSON lines file and returns its rows as a slice of maps.
+func LoadJSONL(path string) ([]map[string]any, error) {
+	f, err := os.Open(path)
+	if err != nil {
+		return nil, err
+	}
+	defer f.Close()
+	scanner := bufio.NewScanner(f)
+	out := []map[string]any{}
+	for scanner.Scan() {
+		line := scanner.Bytes()
+		if len(line) == 0 {
+			continue
+		}
+		var m map[string]any
+		if err := json.Unmarshal(line, &m); err != nil {
+			return nil, err
+		}
+		out = append(out, m)
+	}
+	if err := scanner.Err(); err != nil {
+		return nil, err
+	}
+	return out, nil
+}
---FILE---
@@ -0,0 +1,13 @@
+type Person {
+  name: string
+  age: int
+  email: string
+}
+
+let people = load "../tests/interpreter/valid/people.jsonl" as Person with { format: "jsonl" }
+let adults = from p in people
+             where p.age >= 18
+             select { name: p.name, email: p.email }
+for a in adults {
+  print(a.name, a.email)
+}
---FILE---
@@ -0,0 +1,2 @@
+Alice alice@example.com
+Charlie charlie@example.com
---FILE---
@@ -0,0 +1,3 @@
+{"name":"Alice","age":30,"email":"alice@example.com"}
+{"name":"Bob","age":15,"email":"bob@example.com"}
+{"name":"Charlie","age":20,"email":"charlie@example.com"}
---FILE---
@@ -0,0 +1,17 @@
+(program
+  (type Person
+    (field name (type string))
+    (field age (type int))
+    (field email (type string))
+  )
+  (let people
+    (load
+      (string people.jsonl)
+      (type Person)
+      (map
+        (entry (selector format) (string jsonl))
+      )
+    )
+  )
+)
+
---FILE---
@@ -0,0 +1,7 @@
+type Person {
+  name: string
+  age: int
+  email: string
+}
+
+let people = load "people.jsonl" as Person with { format: "jsonl" }
---FILE---
@@ -0,0 +1 @@
+✅ Type Check Passed
---FILE---
@@ -0,0 +1,7 @@
+type Person {
+  name: string
+  age: int
+  email: string
+}
+
+let people = load "people.jsonl" as Person with { format: "jsonl" }

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The description accurately lists all components: extending load syntax with `with` options, adding JSONL format support, implementing LoadJSONL helper, and adding tests across parser, type checker, and interpreter, which all match the code changes.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The PR description correctly documents the feature addition of JSONL loading with options, and the implementation matches with parser extensions, runtime helper function, interpreter changes, and comprehensive test coverage.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR description accurately reflects the feature implementation: extending the load syntax to accept `with { ... }` options, adding JSONL format support via the `LoadJSONL` helper, and including tests for parser, type checker, and interpreter functionality.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
