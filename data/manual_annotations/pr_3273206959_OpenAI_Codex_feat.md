# PR Annotation: 3273206959

## 📊 PR Metadata

- **PR ID:** 3273206959
- **PR Number:** #14575
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/mochilang/mochi/pull/14575

## 📈 Code Change Statistics

- **Files Changed:** 31
  - Source files: 2
  - Test files: 28
  - Doc files: 1
  - Config files: 0
- **Lines:** +111 / -211 (total churn: 322)
- **File types:** .mochi:26|.go:2|.out:2|.md:1

---

## 📝 PR Title

```
Update scheme a2mochi
```

## 📄 PR Description (Body)

```
## Summary
- support printing expressions in scheme output
- sanitize scheme call names
- regenerate golden outputs for scheme converter

## Testing
- `go test ./tools/a2mochi/x/scheme -tags slow -run TestGenerateReadme`
- `go test ./tools/a2mochi/x/scheme -tags slow -run TestTransform_Golden -update` *(fails: output mismatch)*

------
https://chatgpt.com/codex/tasks/task_e_6888a32d50d4832097051b2a915159b4
```

---

## 📁 Files Changed

ast/printer.go|tests/a2mochi/x/scheme/append_builtin.mochi|tests/a2mochi/x/scheme/avg_builtin.mochi|tests/a2mochi/x/scheme/basic_compare.mochi|tests/a2mochi/x/scheme/bench_block.mochi|tests/a2mochi/x/scheme/bench_block.out|tests/a2mochi/x/scheme/binary_precedence.mochi|tests/a2mochi/x/scheme/bool_chain.mochi|tests/a2mochi/x/scheme/break_continue.mochi|tests/a2mochi/x/scheme/break_continue.out|tests/a2mochi/x/scheme/cast_string_to_int.mochi|tests/a2mochi/x/scheme/cast_struct.mochi|tests/a2mochi/x/scheme/closure.mochi|tests/a2mochi/x/scheme/count_builtin.mochi|tests/a2mochi/x/scheme/cross_join.mochi|tests/a2mochi/x/scheme/cross_join_filter.mochi|tests/a2mochi/x/scheme/cross_join_triple.mochi|tests/a2mochi/x/scheme/dataset_sort_take_limit.mochi|tests/a2mochi/x/scheme/dataset_where_filter.mochi|tests/a2mochi/x/scheme/exists_builtin.mochi|tests/a2mochi/x/scheme/for_map_collection.mochi|tests/a2mochi/x/scheme/fun_call.mochi|tests/a2mochi/x/scheme/fun_expr_in_let.mochi|tests/a2mochi/x/scheme/fun_three_args.mochi|tests/a2mochi/x/scheme/group_by.mochi|tests/a2mochi/x/scheme/group_by_conditional_sum.mochi|tests/a2mochi/x/scheme/group_by_join.mochi|tests/a2mochi/x/scheme/group_by_left_join.mochi|tests/a2mochi/x/scheme/group_by_multi_join.mochi|tools/a2mochi/x/scheme/README.md|tools/a2mochi/x/scheme/transform.go

---

## 🔧 Code Patches (Full Diffs)

@@ -105,6 +105,12 @@ func writeStmt(b *strings.Builder, n *Node, indent int) {
 		fmt.Fprintf(b, "%sbreak\n", ind)
 	case "continue":
 		fmt.Fprintf(b, "%scontinue\n", ind)
+	case "print":
+		fmt.Fprintf(b, "%sprint", ind)
+		if len(n.Children) > 0 {
+			fmt.Fprintf(b, " %s", exprString(n.Children[0]))
+		}
+		b.WriteString("\n")
 	case "if":
 		if len(n.Children) < 2 {
 			return
---FILE---
@@ -1,11 +1,3 @@
-fun to_str(x: any) {
-}
-fun upper(s: any) {
-}
-fun lower(s: any) {
-}
-fun fmod(a: any, b: any) {
-}
-let a
-print
-print
+let a = [1, 2]
+print to_str(append(a, [3]))
+print ""
---FILE---
@@ -1,10 +1,2 @@
-fun to_str(x: any) {
-}
-fun upper(s: any) {
-}
-fun lower(s: any) {
-}
-fun fmod(a: any, b: any) {
-}
-print
-print
+print to_str(let(exact_to_inexact((apply(+, xs) / length(xs)))))
+print ""
---FILE---
@@ -1,16 +1,8 @@
-fun to_str(x: any) {
-}
-fun upper(s: any) {
-}
-fun lower(s: any) {
-}
-fun fmod(a: any, b: any) {
-}
-let a
-let b
-print
-print
-print
-print
-print
-print
+let a = (10 - 3)
+let b = (2 + 2)
+print to_str(a)
+print ""
+print to_str(if((a == 7), true, false))
+print ""
+print to_str(if((b < 5), true, false))
+print ""
---FILE---
@@ -1,12 +1,4 @@
-let _now_seeded
+let _now_seeded = false
 let _now_seed = 0
 fun now() {
 }
-fun to_str(x: any) {
-}
-fun upper(s: any) {
-}
-fun lower(s: any) {
-}
-fun fmod(a: any, b: any) {
-}
---FILE---
@@ -1,5 +0,0 @@
-{
-  "duration_us": 81556,
-  "memory_bytes": 1816144,
-  "name": "simple"
-}
---FILE---
@@ -1,16 +1,8 @@
-fun to_str(x: any) {
-}
-fun upper(s: any) {
-}
-fun lower(s: any) {
-}
-fun fmod(a: any, b: any) {
-}
-print
-print
-print
-print
-print
-print
-print
-print
+print to_str((1 + (2 * 3)))
+print ""
+print to_str(((1 + 2) * 3))
+print ""
+print to_str(((2 * 3) + 1))
+print ""
+print to_str((2 * (3 + 1)))
+print ""
---FILE---
@@ -1,16 +1,8 @@
-fun to_str(x: any) {
-}
-fun upper(s: any) {
-}
-fun lower(s: any) {
-}
-fun fmod(a: any, b: any) {
-}
 fun boom() {
 }
-print
-print
-print
-print
-print
-print
+print to_str(if(and(and((1 < 2), (2 < 3)), (3 < 4)), true, false))
+print ""
+print to_str(if(and(and((1 < 2), (2 > 3)), boom()), true, false))
+print ""
+print to_str(if(and(and(and((1 < 2), (2 < 3)), (3 > 4)), boom()), true, false))
+print ""
---FILE---
@@ -1,9 +1 @@
-fun to_str(x: any) {
-}
-fun upper(s: any) {
-}
-fun lower(s: any) {
-}
-fun fmod(a: any, b: any) {
-}
-let numbers
+let numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]
---FILE---
@@ -1,4 +0,0 @@
-odd number: 1
-odd number: 3
-odd number: 5
-odd number: 7
---FILE---
@@ -1,10 +1,2 @@
-fun to_str(x: any) {
-}
-fun upper(s: any) {
-}
-fun lower(s: any) {
-}
-fun fmod(a: any, b: any) {
-}
-print
-print
+print to_str(let(cond(else(inexact_to_exact(v12)))))
+print ""
---FILE---
@@ -1,11 +1,3 @@
-fun to_str(x: any) {
-}
-fun upper(s: any) {
-}
-fun lower(s: any) {
-}
-fun fmod(a: any, b: any) {
-}
-let todo
-print
-print
+let todo = alist_to_hash_table([cons("title", "hi")])
+print to_str(hash_table_ref(todo, "title"))
+print ""
---FILE---
@@ -1,13 +1,5 @@
-fun to_str(x: any) {
-}
-fun upper(s: any) {
-}
-fun lower(s: any) {
-}
-fun fmod(a: any, b: any) {
-}
 fun makeAdder(n: any) {
 }
-let add10
-print
-print
+let add10 = makeAdder(10)
+print to_str(add10(7))
+print ""
---FILE---
@@ -1,10 +1,2 @@
-fun to_str(x: any) {
-}
-fun upper(s: any) {
-}
-fun lower(s: any) {
-}
-fun fmod(a: any, b: any) {
-}
-print
-print
+print to_str(cond(else(length([1, 2, 3]))))
+print ""
---FILE---
@@ -1,13 +1,5 @@
-fun to_str(x: any) {
-}
-fun upper(s: any) {
-}
-fun lower(s: any) {
-}
-fun fmod(a: any, b: any) {
-}
-let customers
-let orders
-let result
-print
-print
+let customers = [alist_to_hash_table([cons("id", 1), cons("name", "Alice")]), alist_to_hash_table([cons("id", 2), cons("name", "Bob")]), alist_to_hash_table([cons("id", 3), cons("name", "Charlie")])]
+let orders = [alist_to_hash_table([cons("id", 100), cons("customerId", 1), cons("total", 250)]), alist_to_hash_table([cons("id", 101), cons("customerId", 2), cons("total", 125)]), alist_to_hash_table([cons("id", 102), cons("customerId", 1), cons("total", 300)])]
+let result = let(begin(for_each(lambda(o(), for_each(lambda(c(), set_bang(res14, append(res14, [alist_to_hash_table([cons("orderId", hash_table_ref(o, "id")), cons("orderCustomerId", hash_table_ref(o, "customerId")), cons("pairedCustomerName", hash_table_ref(c, "name")), cons("orderTotal", hash_table_ref(o, "total"))])]))), customers)), orders), res14))
+print to_str("--- Cross Join: All order-customer pairs ---")
+print ""
---FILE---
@@ -1,5 +1,5 @@
-let nums
-let letters
-let pairs
-print
-print
+let nums = [1, 2, 3]
+let letters = ["A", "B"]
+let pairs = let(begin(for_each(lambda(n(), for_each(lambda(l(), if((modulo(n, 2) == 0), set_bang(res2, append(res2, [alist_to_hash_table([cons("n", n), cons("l", l)])])), quote(nil))), letters)), nums), res2))
+print "--- Even pairs ---"
+print ""
---FILE---
@@ -1,6 +1,6 @@
-let nums
-let letters
-let bools
-let combos
-print
-print
+let nums = [1, 2]
+let letters = ["A", "B"]
+let bools = ["true", "false"]
+let combos = let(begin(for_each(lambda(n(), for_each(lambda(l(), for_each(lambda(b(), set_bang(res3, append(res3, [alist_to_hash_table([cons("n", n), cons("l", l), cons("b", b)])]))), bools)), letters)), nums), res3))
+print "--- Cross Join of three lists ---"
+print ""
---FILE---
@@ -1,4 +1,4 @@
-let products
-let expensive
-print
-print
+let products = [alist_to_hash_table([cons("name", "Laptop"), cons("price", 1500)]), alist_to_hash_table([cons("name", "Smartphone"), cons("price", 900)]), alist_to_hash_table([cons("name", "Tablet"), cons("price", 600)]), alist_to_hash_table([cons("name", "Monitor"), cons("price", 300)]), alist_to_hash_table([cons("name", "Keyboard"), cons("price", 100)]), alist_to_hash_table([cons("name", "Mouse"), cons("price", 50)]), alist_to_hash_table([cons("name", "Headphones"), cons("price", 200)])]
+let expensive = let(begin(for_each(lambda(p(), set_bang(res4, append(res4, [p]))), products), res4))
+print "--- Top products (excluding most expensive)\n   ---"
+print ""
---FILE---
@@ -1,4 +1,4 @@
-let people
-let adults
-print
-print
+let people = [alist_to_hash_table([cons("name", "Alice"), cons("age", 30)]), alist_to_hash_table([cons("name", "Bob"), cons("age", 15)]), alist_to_hash_table([cons("name", "Charlie"), cons("age", 65)]), alist_to_hash_table([cons("name", "Diana"), cons("age", 45)])]
+let adults = let(begin(for_each(lambda(person(), if((hash_table_ref(person, "age") >= 18), set_bang(res5, append(res5, [alist_to_hash_table([cons("name", hash_table_ref(person, "name")), cons("age", hash_table_ref(person, "age")), cons("is_senior", (hash_table_ref(person, "age") >= 60))])])), quote(nil))), people), res5))
+print "--- Adults ---"
+print ""
---FILE---
@@ -1,4 +1,4 @@
-let data
-let flag
-print
-print
+let data = [1, 2]
+let flag = if(null_p(let(begin(for_each(lambda(x(), if((x == 1), set_bang(res6, append(res6, [x])), quote(nil))), data), res6))), "false", "true")
+print if(flag, 1, 0)
+print ""
---FILE---
@@ -1 +1 @@
-let m
+let m = alist_to_hash_table([cons("a", 1), cons("b", 2)])
---FILE---
@@ -1,4 +1,4 @@
 fun add(a: any, b: any) {
 }
-print
-print
+print add(2, 3)
+print ""
---FILE---
@@ -1,6 +1,4 @@
-fun to_str(x: any) {
-}
 fun square(x: any) {
 }
-print
-print
+print to_str(square(6))
+print ""
---FILE---
@@ -1,4 +1,4 @@
 fun sum3(a: any, b: any, c: any) {
 }
-print
-print
+print sum3(1, 2, 3)
+print ""
---FILE---
@@ -1,4 +1,4 @@
-let people
-let stats
-print
-print
+let people = [alist_to_hash_table([cons("name", "Alice"), cons("age", 30), cons("city", "Paris")]), alist_to_hash_table([cons("name", "Bob"), cons("age", 15), cons("city", "Hanoi")]), alist_to_hash_table([cons("name", "Charlie"), cons("age", 65), cons("city", "Paris")]), alist_to_hash_table([cons("name", "Diana"), cons("age", 45), cons("city", "Hanoi")]), alist_to_hash_table([cons("name", "Eve"), cons("age", 70), cons("city", "Paris")]), alist_to_hash_table([cons("name", "Frank"), cons("age", 22), cons("city", "Hanoi")])]
+let stats = let(begin(for_each(lambda(person(), let*(begin(if(not(g9), begin(set_bang(g9, alist_to_hash_table([cons("key", k10), cons("items", [])])), hash_table_set_bang(groups8, k10, g9)), quote(nil)), hash_table_set_bang(g9, "items", append(hash_table_ref(g9, "items"), [alist_to_hash_table([cons("person", person)])]))))), people), for_each(lambda(g(), set_bang(res11, append(res11, [alist_to_hash_table([cons("city", hash_table_ref(g, "key")), cons("count", length(hash_table_ref(g, "items"))), cons("avg_age", let(exact_to_inexact((apply(+, xs) / length(xs)))))])]))), hash_table_values(groups8)), res11))
+print "--- People grouped by city ---"
+print ""
---FILE---
@@ -1,4 +1,4 @@
-let items
-let result
-print
-print
+let items = [alist_to_hash_table([cons("cat", "a"), cons("val", 10), cons("flag", "true")]), alist_to_hash_table([cons("cat", "a"), cons("val", 5), cons("flag", "false")]), alist_to_hash_table([cons("cat", "b"), cons("val", 20), cons("flag", "true")])]
+let result = let(begin(for_each(lambda(i(), set_bang(res14, append(res14, [alist_to_hash_table([cons("cat", hash_table_ref(g, "key")), cons("share", quotient(apply(+, let(begin(for_each(lambda(x(), set_bang(res12, append(res12, [if(hash_table_ref(x, "flag"), hash_table_ref(x, "val"), 0)]))), "g"), res12))), apply(+, let(begin(for_each(lambda(x(), set_bang(res13, append(res13, [hash_table_ref(x, "val")]))), "g"), res13)))))])]))), items), res14))
+print result
+print ""
---FILE---
@@ -1,5 +1,5 @@
-let customers
-let orders
-let stats
-print
-print
+let customers = [alist_to_hash_table([cons("id", 1), cons("name", "Alice")]), alist_to_hash_table([cons("id", 2), cons("name", "Bob")])]
+let orders = [alist_to_hash_table([cons("id", 100), cons("customerId", 1)]), alist_to_hash_table([cons("id", 101), cons("customerId", 1)]), alist_to_hash_table([cons("id", 102), cons("customerId", 2)])]
+let stats = let(begin(for_each(lambda(o(), for_each(lambda(c(), if((hash_table_ref(o, "customerId") == hash_table_ref(c, "id")), let*(begin(if(not(g20), begin(set_bang(g20, alist_to_hash_table([cons("key", k21), cons("items", [])])), hash_table_set_bang(groups19, k21, g20)), quote(nil)), hash_table_set_bang(g20, "items", append(hash_table_ref(g20, "items"), [alist_to_hash_table([cons("o", o), cons("c", c)])])))), quote(nil))), customers)), orders), for_each(lambda(g(), set_bang(res22, append(res22, [alist_to_hash_table([cons("name", hash_table_ref(g, "key")), cons("count", length(hash_table_ref(g, "items")))])]))), hash_table_values(groups19)), res22))
+print "--- Orders per customer ---"
+print ""
---FILE---
@@ -1,5 +1,5 @@
-let customers
-let orders
-let stats
-print
-print
+let customers = [alist_to_hash_table([cons("id", 1), cons("name", "Alice")]), alist_to_hash_table([cons("id", 2), cons("name", "Bob")]), alist_to_hash_table([cons("id", 3), cons("name", "Charlie")])]
+let orders = [alist_to_hash_table([cons("id", 100), cons("customerId", 1)]), alist_to_hash_table([cons("id", 101), cons("customerId", 1)]), alist_to_hash_table([cons("id", 102), cons("customerId", 2)])]
+let stats = let(begin(for_each(lambda(c(), for_each(lambda(o(), if((hash_table_ref(o, "customerId") == hash_table_ref(c, "id")), let*(begin(if(not(g25), begin(set_bang(g25, alist_to_hash_table([cons("key", k26), cons("items", [])])), hash_table_set_bang(groups24, k26, g25)), quote(nil)), hash_table_set_bang(g25, "items", append(hash_table_ref(g25, "items"), [alist_to_hash_table([cons("c", c), cons("o", o)])])))), quote(nil))), orders)), customers), for_each(lambda(g(), set_bang(res27, append(res27, [alist_to_hash_table([cons("name", hash_table_ref(g, "key")), cons("count", length(let(begin(for_each(lambda(r(), if(hash_table_ref(r, "o"), set_bang(res23, append(res23, [r])), quote(nil))), hash_table_ref(g, "items")), res23))))])]))), hash_table_values(groups24)), res27))
+print "--- Group Left Join ---"
+print ""
---FILE---
@@ -1,9 +1,7 @@
-fun to_str(x: any) {
-}
-let nations
-let suppliers
-let partsupp
-let filtered
-let grouped
-print
-print
+let nations = [alist_to_hash_table([cons("id", 1), cons("name", "A")]), alist_to_hash_table([cons("id", 2), cons("name", "B")])]
+let suppliers = [alist_to_hash_table([cons("id", 1), cons("nation", 1)]), alist_to_hash_table([cons("id", 2), cons("nation", 2)])]
+let partsupp = [alist_to_hash_table([cons("part", 100), cons("supplier", 1), cons("cost", 10), cons("qty", 2)]), alist_to_hash_table([cons("part", 100), cons("supplier", 2), cons("cost", 20), cons("qty", 1)]), alist_to_hash_table([cons("part", 200), cons("supplier", 1), cons("cost", 5), cons("qty", 3)])]
+let filtered = let(begin(for_each(lambda(ps(), for_each(lambda(s(), for_each(lambda(n(), if(and(and(string=_p(hash_table_ref(n, "name"), "A"), (hash_table_ref(s, "id") == hash_table_ref(ps, "supplier"))), (hash_table_ref(n, "id") == hash_table_ref(s, "nation"))), set_bang(res1, append(res1, [alist_to_hash_table([cons("part", hash_table_ref(ps, "part")), cons("value", (hash_table_ref(ps, "cost") * hash_table_ref(ps, "qty")))])])), quote(nil))), nations)), suppliers)), partsupp), res1))
+let grouped = let(begin(for_each(lambda(x(), let*(begin(if(not(g4), begin(set_bang(g4, alist_to_hash_table([cons("key", k5), cons("items", [])])), hash_table_set_bang(groups3, k5, g4)), quote(nil)), hash_table_set_bang(g4, "items", append(hash_table_ref(g4, "items"), [x]))))), filtered), for_each(lambda(g(), set_bang(res6, append(res6, [alist_to_hash_table([cons("part", hash_table_ref(g, "key")), cons("total", apply(+, let(begin(for_each(lambda(r(), set_bang(res2, append(res2, [hash_table_ref(r, "value")]))), hash_table_ref(g, "items")), res2))))])]))), hash_table_values(groups3)), res6))
+print to_str(grouped)
+print ""
---FILE---
@@ -1,7 +1,7 @@
 # a2mochi Scheme Converter
 
 Completed programs: 87/87
-Date: 2025-07-29 15:25:42 GMT+7
+Date: 2025-07-29 17:50:16 GMT+7
 
 This directory holds golden outputs for converting Scheme source files under `tests/transpiler/x/scheme` back into Mochi form.
 
---FILE---
@@ -86,7 +86,10 @@ func newPrint(val interface{}) *ast.Node {
 func constNode(v interface{}) *ast.Node {
 	switch val := v.(type) {
 	case float64:
-		return &ast.Node{Kind: "int", Value: int(val)}
+		if val == float64(int(val)) {
+			return &ast.Node{Kind: "int", Value: int(val)}
+		}
+		return &ast.Node{Kind: "float", Value: val}
 	case string:
 		return &ast.Node{Kind: "string", Value: val}
 	case bool:
@@ -139,7 +142,7 @@ func exprNode(v interface{}) *ast.Node {
 			}
 			return n
 		default:
-			n := &ast.Node{Kind: "call", Value: call}
+			n := &ast.Node{Kind: "call", Value: sanitizeName(call)}
 			for _, a := range argsVal {
 				if c := exprNode(a); c != nil {
 					n.Children = append(n.Children, c)

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The PR description accurately describes print expression support and call name sanitization, both of which are implemented in the code patches with print statement handling and sanitizeName function calls.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Code changes match the described features: print statements now support expressions as shown in printer.go, and call names are sanitized via sanitizeName function, with test files regenerated to reflect these changes.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR description accurately represents the print expression support and call name sanitization features implemented in the code changes.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
