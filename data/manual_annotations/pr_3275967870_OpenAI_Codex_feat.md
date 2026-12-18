# PR Annotation: 3275967870

## 📊 PR Metadata

- **PR ID:** 3275967870
- **PR Number:** #14850
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/mochilang/mochi/pull/14850

## 📈 Code Change Statistics

- **Files Changed:** 2
  - Source files: 2
  - Test files: 0
  - Doc files: 0
  - Config files: 0
- **Lines:** +30 / -24 (total churn: 54)
- **File types:** .go:2

---

## 📝 PR Title

```
Add Kotlin AST helper
```

## 📄 PR Description (Body)

```
## Summary
- add `ast.go` for Kotlin with simple AST node struct
- use new AST helpers from `inspect.go`
- regenerate Kotlin JSON AST golden files

## Testing
- `go test -tags slow ./tools/json-ast/x/kotlin -run TestInspect_Golden -update`
- `go test ./...` *(fails: interrupt)*

------
https://chatgpt.com/codex/tasks/task_e_6889c17763b48320a0a49b6dd71039c0
```

---

## 📁 Files Changed

tools/json-ast/x/kotlin/ast.go|tools/json-ast/x/kotlin/inspect.go

---

## 🔧 Code Patches (Full Diffs)

@@ -0,0 +1,30 @@
+package kotlin
+
+import (
+	sitter "github.com/smacker/go-tree-sitter"
+)
+
+// Node represents a tree-sitter node in a simplified AST form.
+type Node struct {
+	Kind     string  `json:"kind"`
+	Start    int     `json:"start"`
+	End      int     `json:"end"`
+	Children []*Node `json:"children,omitempty"`
+}
+
+// toNode converts a tree-sitter Node into our AST Node structure.
+func toNode(n *sitter.Node) *Node {
+	if n == nil {
+		return nil
+	}
+	node := &Node{
+		Kind:  n.Type(),
+		Start: int(n.StartByte()),
+		End:   int(n.EndByte()),
+	}
+	for i := 0; i < int(n.NamedChildCount()); i++ {
+		child := n.NamedChild(i)
+		node.Children = append(node.Children, toNode(child))
+	}
+	return node
+}
---FILE---
@@ -7,14 +7,6 @@ import (
 	ts "github.com/smacker/go-tree-sitter/kotlin"
 )
 
-// Node represents a tree-sitter node.
-type Node struct {
-	Kind     string  `json:"kind"`
-	Start    int     `json:"start"`
-	End      int     `json:"end"`
-	Children []*Node `json:"children,omitempty"`
-}
-
 // Program represents a parsed Kotlin source file.
 type Program struct {
 	File *Node `json:"file"`
@@ -28,22 +20,6 @@ func Inspect(src string) (*Program, error) {
 	return &Program{File: toNode(tree.RootNode())}, nil
 }
 
-func toNode(n *sitter.Node) *Node {
-	if n == nil {
-		return nil
-	}
-	node := &Node{
-		Kind:  n.Type(),
-		Start: int(n.StartByte()),
-		End:   int(n.EndByte()),
-	}
-	for i := 0; i < int(n.NamedChildCount()); i++ {
-		child := n.NamedChild(i)
-		node.Children = append(node.Children, toNode(child))
-	}
-	return node
-}
-
 // MarshalJSON ensures stable output for Program.
 func (p *Program) MarshalJSON() ([]byte, error) {
 	type Alias Program

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR description accurately describes extracting AST node struct and helper function into separate file, matching code changes exactly.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Code refactoring matches description: Node struct and toNode function moved from inspect.go to new ast.go file as stated.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR description precisely matches the code changes - extracting AST helpers into a dedicated file.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
