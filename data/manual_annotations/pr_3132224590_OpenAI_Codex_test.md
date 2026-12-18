# PR Annotation: 3132224590

## 📊 PR Metadata

- **PR ID:** 3132224590
- **PR Number:** #303
- **Agent:** OpenAI Codex
- **Task Type:** Test
- **GitHub URL:** https://github.com/mochilang/mochi/pull/303

## 📈 Code Change Statistics

- **Files Changed:** 12
  - Source files: 0
  - Test files: 12
  - Doc files: 0
  - Config files: 0
- **Lines:** +87 / -0 (total churn: 87)
- **File types:** .mochi:6|.err:4|.out:2

---

## 📝 PR Title

```
Add join interpreter tests
```

## 📄 PR Description (Body)

```
## Summary
- add cross join triple test
- add inner join valid test
- cover join runtime errors

## Testing
- `go test ./interpreter -count=1`
- `go test ./...`

------
https://chatgpt.com/codex/tasks/task_e_6847c236aa588320b5b21d8e692ff09b
```

---

## 📁 Files Changed

tests/interpreter/errors/cross_join_invalid_source.err|tests/interpreter/errors/cross_join_invalid_source.mochi|tests/interpreter/errors/inner_join_invalid_source.err|tests/interpreter/errors/inner_join_invalid_source.mochi|tests/interpreter/errors/left_join_null_field.err|tests/interpreter/errors/left_join_null_field.mochi|tests/interpreter/errors/right_join_null_field.err|tests/interpreter/errors/right_join_null_field.mochi|tests/interpreter/valid/cross_join_triple.mochi|tests/interpreter/valid/cross_join_triple.out|tests/interpreter/valid/inner_join.mochi|tests/interpreter/valid/inner_join.out

---

## 🔧 Code Patches (Full Diffs)

@@ -0,0 +1 @@
+join source must be list, got int
---FILE---
@@ -0,0 +1,6 @@
+let src: any = 42
+let xs = [1]
+let ys: list<any> = src
+let result = from x in xs
+             from y in ys
+             select x + 1
---FILE---
@@ -0,0 +1 @@
+join source must be list, got int
---FILE---
@@ -0,0 +1,6 @@
+let src: any = 42
+let customers: list<any> = src
+let orders = [{id:100}]
+let result = from o in orders
+             join from c in customers on true
+             select o.id
---FILE---
@@ -0,0 +1,8 @@
+error[I007]: cannot access field `name` on non-object of type <nil>
+  --> tests/interpreter/errors/left_join_null_field.mochi:9:21
+
+  9 |              select c.name
+    |                     ^
+
+help:
+  Access fields only on objects or maps.
---FILE---
@@ -0,0 +1,9 @@
+let customers = [
+  { id: 1, name: "Alice" }
+]
+let orders = [
+  { id: 101, customerId: 2 }
+]
+let result = from o in orders
+             left join c in customers on o.customerId == c.id
+             select c.name
---FILE---
@@ -0,0 +1,8 @@
+error[I007]: cannot access field `name` on non-object of type <nil>
+  --> tests/interpreter/errors/right_join_null_field.mochi:5:21
+
+  5 |              select c.name
+    |                     ^
+
+help:
+  Access fields only on objects or maps.
---FILE---
@@ -0,0 +1,5 @@
+let customers = [{ id: 1, name: "Alice" }]
+let orders = [{ id: 100, customerId: 2 }]
+let result = from c in customers
+             right join o in orders on o.customerId == c.id
+             select c.name
---FILE---
@@ -0,0 +1,11 @@
+let nums = [1, 2]
+let letters = ["A", "B"]
+let bools = [true, false]
+let combos = from n in nums
+             from l in letters
+             from b in bools
+             select {n: n, l: l, b: b}
+print("--- Cross Join of three lists ---")
+for c in combos {
+  print(c.n, c.l, c.b)
+}
---FILE---
@@ -0,0 +1,9 @@
+--- Cross Join of three lists ---
+1 A true
+1 A false
+1 B true
+1 B false
+2 A true
+2 A false
+2 B true
+2 B false
---FILE---
@@ -0,0 +1,19 @@
+// inner_join.mochi
+let customers = [
+  { id: 1, name: "Alice" },
+  { id: 2, name: "Bob" },
+  { id: 3, name: "Charlie" }
+]
+let orders = [
+  { id: 100, customerId: 1, total: 250 },
+  { id: 101, customerId: 2, total: 125 },
+  { id: 102, customerId: 1, total: 300 },
+  { id: 103, customerId: 4, total: 80 }
+]
+let result = from o in orders
+             join from c in customers on o.customerId == c.id
+             select { orderId: o.id, customerName: c.name, total: o.total }
+print("--- Orders with customer info ---")
+for entry in result {
+  print("Order", entry.orderId, "by", entry.customerName, "- $", entry.total)
+}
---FILE---
@@ -0,0 +1,4 @@
+--- Orders with customer info ---
+Order 100 by Alice - $ 250
+Order 101 by Bob - $ 125
+Order 102 by Alice - $ 300

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The added tests cover cross join triples, inner join behavior, and join error cases exactly as summarized in the PR description.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** All modified files are interpreter tests and their contents match the described valid and error join scenarios.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both reviewers see full agreement between the described join interpreter tests and the implemented test cases.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
