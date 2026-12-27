# PR Annotation: 3151583587

## 📊 PR Metadata

- **PR ID:** 3151583587
- **PR Number:** #1219
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/mochilang/mochi/pull/1219

## 📈 Code Change Statistics

- **Files Changed:** 4
  - Source files: 1
  - Test files: 3
  - Doc files: 0
  - Config files: 0
- **Lines:** +151 / -2 (total churn: 153)
- **File types:** .out:2|.mochi:1|.go:1

---

## 📝 PR Title

```
Enable Go compiler to run leetcode 304
```

## 📄 PR Description (Body)

```
## Summary
- teach `types.Check` to process type declarations first so functions can reference later types
- add golden compiler test for leetcode problem 304

## Testing
- `go test ./compile/go -run TestGoCompiler_GoldenOutput/leetcode_304 -count=1 -v`
- `go test ./...`

------
https://chatgpt.com/codex/tasks/task_e_6850a396d6c08320b1ba00ec8a575873
```

---

## 📁 Files Changed

tests/compiler/go/leetcode_304.go.out|tests/compiler/go/leetcode_304.mochi|tests/compiler/go/leetcode_304.out|types/check.go

---

## 🔧 Code Patches (Full Diffs)

@@ -0,0 +1,70 @@
+package main
+
+func expect(cond bool) {
+	if !cond { panic("expect failed") }
+}
+
+type NumMatrix struct {
+	Sums [][]int `json:"sums"`
+}
+
+func newNumMatrix(matrix [][]int) NumMatrix {
+	var rows int = len(matrix)
+	if (rows == 0) {
+		return NumMatrix{Sums: [][]int{}}
+	}
+	var cols int = len(matrix[0])
+	var sums [][]int = [][]int{}
+	var r int = 0
+	for {
+		if !((r <= rows)) {
+			break
+		}
+		var row []int = []int{}
+		var c int = 0
+		for {
+			if !((c <= cols)) {
+				break
+			}
+			row = append(append([]int{}, row...), []int{0}...)
+			c = (c + 1)
+		}
+		sums = append(append([][]int{}, sums...), [][]int{row}...)
+		r = (r + 1)
+	}
+	r = 1
+	for {
+		if !((r <= rows)) {
+			break
+		}
+		var c int = 1
+		for {
+			if !((c <= cols)) {
+				break
+			}
+			var val int = matrix[(r - 1)][(c - 1)]
+			sums[r][c] = (((sums[(r - 1)][c] + sums[r][(c - 1)]) - sums[(r - 1)][(c - 1)]) + val)
+			c = (c + 1)
+		}
+		r = (r + 1)
+	}
+	return NumMatrix{Sums: sums}
+}
+
+func sumRegion(nm NumMatrix, row1 int, col1 int, row2 int, col2 int) int {
+	var s [][]int = nm.Sums
+	return (((s[(row2 + 1)][(col2 + 1)] - s[row1][(col2 + 1)]) - s[(row2 + 1)][col1]) + s[row1][col1])
+}
+
+func example() {
+	var nm NumMatrix = newNumMatrix([][]int{[]int{3, 0, 1, 4, 2}, []int{5, 6, 3, 2, 1}, []int{1, 2, 0, 1, 5}, []int{4, 1, 0, 1, 7}, []int{1, 0, 3, 0, 5}})
+	_ = nm
+	expect((sumRegion(nm, 2, 1, 4, 3) == 8))
+	expect((sumRegion(nm, 1, 1, 2, 2) == 11))
+	expect((sumRegion(nm, 1, 2, 2, 4) == 12))
+}
+
+func main() {
+	example()
+}
+
---FILE---
@@ -0,0 +1,66 @@
+// Solution for LeetCode problem 304 - Range Sum Query 2D - Immutable
+//
+// This implementation builds a prefix sum matrix so each query runs in O(1).
+fun newNumMatrix(matrix: list<list<int>>): NumMatrix {
+  let rows = len(matrix)
+  if rows == 0 {
+    return NumMatrix { sums: [] as list<list<int>> }
+  }
+  let cols = len(matrix[0])
+  // allocate (rows+1) x (cols+1) array initialized with zeros
+  var sums: list<list<int>> = []
+  var r = 0
+  while r <= rows {
+    var row: list<int> = []
+    var c = 0
+    while c <= cols {
+      row = row + [0]
+      c = c + 1
+    }
+    sums = sums + [row]
+    r = r + 1
+  }
+  r = 1
+  while r <= rows {
+    var c = 1
+    while c <= cols {
+      let val = matrix[r-1][c-1]
+      sums[r][c] = sums[r-1][c] + sums[r][c-1] - sums[r-1][c-1] + val
+      c = c + 1
+    }
+    r = r + 1
+  }
+  return NumMatrix { sums: sums }
+}
+
+type NumMatrix {
+  sums: list<list<int>>
+}
+
+fun sumRegion(nm: NumMatrix, row1: int, col1: int, row2: int, col2: int): int {
+  let s = nm.sums
+  return s[row2+1][col2+1] - s[row1][col2+1] - s[row2+1][col1] + s[row1][col1]
+}
+
+// Tests based on the LeetCode examples
+
+test "example" {
+  var nm = newNumMatrix([
+    [3,0,1,4,2],
+    [5,6,3,2,1],
+    [1,2,0,1,5],
+    [4,1,0,1,7],
+    [1,0,3,0,5],
+  ])
+  expect sumRegion(nm, 2, 1, 4, 3) == 8
+  expect sumRegion(nm, 1, 1, 2, 2) == 11
+  expect sumRegion(nm, 1, 2, 2, 4) == 12
+}
+
+/*
+Common Mochi language errors and how to fix them:
+1. Forgetting to initialize the prefix sum matrix with an extra row and column.
+   This causes index errors when computing sums.
+2. Using '=' instead of '==' in comparisons or expect statements.
+3. Trying to use union types or 'match' when simple 'if' logic works.
+*/
---FILE---
@@ -382,9 +382,22 @@ func Check(prog *parser.Program, env *Env) []error {
 	}, false)
 
 	var errs []error
+
+	// First process all type declarations so functions can reference them
+	// regardless of their order in the source file.
 	for _, stmt := range prog.Statements {
-		if err := checkStmt(stmt, env, VoidType{}); err != nil {
-			errs = append(errs, err)
+		if stmt.Type != nil {
+			if err := checkStmt(stmt, env, VoidType{}); err != nil {
+				errs = append(errs, err)
+			}
+		}
+	}
+
+	for _, stmt := range prog.Statements {
+		if stmt.Type == nil {
+			if err := checkStmt(stmt, env, VoidType{}); err != nil {
+				errs = append(errs, err)
+			}
 		}
 	}
 	return errs

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The new type-checker pass ordering and added golden tests exactly implement the described support for leetcode 304 and forward references.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Changes to `Check` and the added Go and Mochi test fixtures match the feature summary and testing section without extra scope.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotations agree that the implementation and tests directly reflect the stated goal of enabling the Go compiler to handle leetcode 304 via reordered type processing.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
