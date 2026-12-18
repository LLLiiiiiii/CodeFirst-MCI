# PR Annotation: 3206262666

## 📊 PR Metadata

- **PR ID:** 3206262666
- **PR Number:** #5535
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/mochilang/mochi/pull/5535

## 📈 Code Change Statistics

- **Files Changed:** 43
  - Source files: 3
  - Test files: 40
  - Doc files: 0
  - Config files: 0
- **Lines:** +212 / -90 (total churn: 302)
- **File types:** .mochi:40|.go:3

---

## 📝 PR Title

```
Improve Dart converter typed vars
```

## 📄 PR Description (Body)

```
## Summary
- support typed variable declarations in Dart converter
- extend dartast helper to emit Mochi types for typed variables
- show line numbers in `unifiedDiff` for better .error context
- update generated Dart conversion results

## Testing
- `go test ./tools/any2mochi/x/dart -tags slow -run TestConvertDart_Golden -update`

------
https://chatgpt.com/codex/tasks/task_e_686a278422e48320a58f2b5dd83de9d6
```

---

## 📁 Files Changed

cmd/dartast/main.go|tests/any2mochi/dart/avg_builtin.dart.mochi|tests/any2mochi/dart/break_continue.dart.mochi|tests/any2mochi/dart/cast_struct.dart.mochi|tests/any2mochi/dart/closure.dart.mochi|tests/any2mochi/dart/cross_join.dart.mochi|tests/any2mochi/dart/cross_join_triple.dart.mochi|tests/any2mochi/dart/dataset.dart.mochi|tests/any2mochi/dart/dataset_distinct.dart.mochi|tests/any2mochi/dart/dataset_sort_take_limit.dart.mochi|tests/any2mochi/dart/fun_expr_in_let.dart.mochi|tests/any2mochi/dart/generate_struct.dart.mochi|tests/any2mochi/dart/input_builtin.dart.mochi|tests/any2mochi/dart/join.dart.mochi|tests/any2mochi/dart/list_index.dart.mochi|tests/any2mochi/dart/list_set.dart.mochi|tests/any2mochi/dart/list_set_ops.dart.mochi|tests/any2mochi/dart/load_csv_to_json.dart.mochi|tests/any2mochi/dart/load_json.dart.mochi|tests/any2mochi/dart/load_jsonl_to_csv.dart.mochi|tests/any2mochi/dart/local_recursion.dart.mochi|tests/any2mochi/dart/map_any_hint.dart.mochi|tests/any2mochi/dart/map_index.dart.mochi|tests/any2mochi/dart/map_ops.dart.mochi|tests/any2mochi/dart/map_set.dart.mochi|tests/any2mochi/dart/match_expr.dart.mochi|tests/any2mochi/dart/matrix_search.dart.mochi|tests/any2mochi/dart/model_decl.dart.mochi|tests/any2mochi/dart/nested_type.dart.mochi|tests/any2mochi/dart/reserved_keyword_var.dart.mochi|tests/any2mochi/dart/save_json_stdout.dart.mochi|tests/any2mochi/dart/string_index.dart.mochi|tests/any2mochi/dart/string_negative_index.dart.mochi|tests/any2mochi/dart/tpch_q1.dart.mochi|tests/any2mochi/dart/two_sum.dart.mochi|tests/any2mochi/dart/typed_list_negative.dart.mochi|tests/any2mochi/dart/underscore_for_loop.dart.mochi|tests/any2mochi/dart/update_statement.dart.mochi|tests/any2mochi/dart/var_assignment.dart.mochi|tests/any2mochi/dart/while_loop.dart.mochi|tests/any2mochi/dart/while_membership.dart.mochi|tools/any2mochi/py/cmd/runall/main.go|tools/any2mochi/x/dart/convert.go

---

## 🔧 Code Patches (Full Diffs)

@@ -9,6 +9,8 @@ import (
 	"strings"
 )
 
+var typedVarRe = regexp.MustCompile(`^(?:final|const)?\s*([A-Za-z_][A-Za-z0-9_<>,\[\]\? ]*)\s+([A-Za-z_][A-Za-z0-9_]*)\s*(=.*)?$`)
+
 type dartParam struct {
 	Name string `json:"name"`
 	Type string `json:"type"`
@@ -77,6 +79,24 @@ func parseStatements(body string) []string {
 				out = append(out, strings.Repeat("  ", indent)+"for "+head+" {")
 			}
 			indent++
+		case !strings.HasPrefix(l, "var ") && !strings.HasPrefix(l, "return ") && typedVarRe.MatchString(l):
+			m := typedVarRe.FindStringSubmatch(l)
+			typ := strings.TrimSpace(m[1])
+			name := m[2]
+			val := strings.TrimSpace(strings.TrimPrefix(m[3], "="))
+			stmt := "let " + name
+			mt := toMochiType(typ)
+			if mt != "" && mt != "any" {
+				stmt += ": " + mt
+			}
+			if strings.Contains(val, ".length") {
+				parts := strings.SplitN(val, ".length", 2)
+				val = "len(" + strings.TrimSpace(parts[0]) + ")"
+			}
+			if val != "" {
+				stmt += " = " + val
+			}
+			out = append(out, strings.Repeat("  ", indent)+stmt)
 		case strings.HasPrefix(l, "var "):
 			stmt := strings.TrimSpace(strings.TrimPrefix(l, "var "))
 			if strings.Contains(stmt, "=") && strings.Contains(stmt, ".length") {
@@ -156,6 +176,86 @@ func parse(src string) []dartFunc {
 	return funcs
 }
 
+func splitArgs(s string) []string {
+	var parts []string
+	depth := 0
+	start := 0
+	for i, r := range s {
+		switch r {
+		case '<':
+			depth++
+		case '>':
+			if depth > 0 {
+				depth--
+			}
+		case ',':
+			if depth == 0 {
+				parts = append(parts, strings.TrimSpace(s[start:i]))
+				start = i + 1
+			}
+		}
+	}
+	if start < len(s) {
+		parts = append(parts, strings.TrimSpace(s[start:]))
+	}
+	return parts
+}
+
+func toMochiType(t string) string {
+	t = strings.TrimSpace(t)
+	if strings.HasSuffix(t, "?") {
+		t = strings.TrimSuffix(t, "?")
+	}
+	switch t {
+	case "", "dynamic", "Object":
+		return "any"
+	case "int":
+		return "int"
+	case "double", "num":
+		return "float"
+	case "bool":
+		return "bool"
+	case "String":
+		return "string"
+	case "void":
+		return ""
+	}
+	if strings.HasSuffix(t, ">") {
+		if open := strings.Index(t, "<"); open != -1 {
+			outer := strings.TrimSpace(t[:open])
+			inner := strings.TrimSuffix(t[open+1:], ">")
+			args := splitArgs(inner)
+			switch outer {
+			case "List", "Iterable", "Set":
+				a := "any"
+				if len(args) > 0 {
+					if at := toMochiType(args[0]); at != "" {
+						a = at
+					}
+				}
+				return "list<" + a + ">"
+			case "Map":
+				if len(args) == 2 {
+					k := toMochiType(args[0])
+					if k == "" {
+						k = "any"
+					}
+					v := toMochiType(args[1])
+					if v == "" {
+						v = "any"
+					}
+					return "map<" + k + ", " + v + ">"
+				}
+			case "Future":
+				if len(args) == 1 {
+					return toMochiType(args[0])
+				}
+			}
+		}
+	}
+	return t
+}
+
 func main() {
 	data, err := ioutil.ReadAll(os.Stdin)
 	if err != nil {
---FILE---
@@ -2,7 +2,7 @@ fun main() {
   print(_avg([1, 2, 3]))
 }
 fun _avg(v: any): float {
-  List<dynamic>? list
+  let list: list<any>
   if (v is List) list = v
   else if (v is Map && v['items'] is List) list = (v['items'] as List)
   else if (v is Map && v['Items'] is List) list = (v['Items'] as List)
---FILE---
@@ -1,5 +1,5 @@
 fun main() {
-  dynamic numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]
+  let numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]
   for (var n in numbers) {
     if (((n % 2) == 0)) {
       continue
---FILE---
@@ -1,4 +1,4 @@
 fun main() {
-  dynamic todo = {"title": "hi"}
+  let todo = {"title": "hi"}
   print(todo.title)
 }
---FILE---
@@ -2,6 +2,6 @@ fun makeAdder(n: any): any {
   return (x) => (x + n)
 }
 fun main() {
-  dynamic add10 = makeAdder(10)
+  let add10 = makeAdder(10)
   print(add10(7))
 }
---FILE---
@@ -1,7 +1,7 @@
 fun main() {
-  dynamic customers = [Customer(id: 1, name: "Alice"), Customer(id: 2, name: "Bob"), Customer(id: 3, name: "Charlie")]
-  dynamic orders = [Order(id: 100, customerId: 1, total: 250), Order(id: 101, customerId: 2, total: 125), Order(id: 102, customerId: 1, total: 300)]
-  dynamic result = (() {
+  let customers = [Customer(id: 1, name: "Alice"), Customer(id: 2, name: "Bob"), Customer(id: 3, name: "Charlie")]
+  let orders = [Order(id: 100, customerId: 1, total: 250), Order(id: 101, customerId: 2, total: 125), Order(id: 102, customerId: 1, total: 300)]
+  let result = (() {
   let _res = []
   for (var o in orders) {
     for (var c in customers) {
---FILE---
@@ -1,8 +1,8 @@
 fun main() {
-  dynamic nums = [1, 2]
-  dynamic letters = ["A", "B"]
-  dynamic bools = [true, false]
-  dynamic combos = (() {
+  let nums = [1, 2]
+  let letters = ["A", "B"]
+  let bools = [true, false]
+  let combos = (() {
   let _res = []
   for (var n in nums) {
     for (var l in letters) {
---FILE---
@@ -1,6 +1,6 @@
 fun main() {
-  List<Person> people = [Person(name: "Alice", age: 30), Person(name: "Bob", age: 15), Person(name: "Charlie", age: 65)]
-  List<String> names = (() {
+  let people: list<Person> = [Person(name: "Alice", age: 30), Person(name: "Bob", age: 15), Person(name: "Charlie", age: 65)]
+  let names: list<string> = (() {
   let _res = []
   let _src = (people).where((p) => (p.age >= 18)).toList()
   for (var p in _src) {
---FILE---
@@ -1,6 +1,6 @@
 fun main() {
-  List<int> nums = [1, 2, 2, 3, 1, 3]
-  List<int> unique = (() {
+  let nums: list<int> = [1, 2, 2, 3, 1, 3]
+  let unique: list<int> = (() {
   let _res = []
   for (var n in nums) {
     _res.add(n)
---FILE---
@@ -1,6 +1,6 @@
 fun main() {
-  dynamic products = [Product(name: "Laptop", price: 1500), Product(name: "Smartphone", price: 900), Product(name: "Tablet", price: 600), Product(name: "Monitor", price: 300), Product(name: "Keyboard", price: 100), Product(name: "Mouse", price: 50), Product(name: "Headphones", price: 200)]
-  dynamic expensive = (() {
+  let products = [Product(name: "Laptop", price: 1500), Product(name: "Smartphone", price: 900), Product(name: "Tablet", price: 600), Product(name: "Monitor", price: 300), Product(name: "Keyboard", price: 100), Product(name: "Mouse", price: 50), Product(name: "Headphones", price: 200)]
+  let expensive = (() {
   let _res = []
   for (var p in products) {
     _res.add(p)
---FILE---
@@ -1,4 +1,4 @@
 fun main() {
-  dynamic square = (x) => (x * x)
+  let square = (x) => (x * x)
   print(square(6))
 }
---FILE---
@@ -1,4 +1,4 @@
 fun main() {
-  Info info = _genStruct<Info>("{\"msg\": \"hello\"}", "", null)
+  let info: Info = _genStruct<Info>("{\"msg\": \"hello\"}", "", null)
   print(info.msg)
 }
---FILE---
@@ -1,7 +1,7 @@
 fun main() {
   print("Enter first input:")
-  dynamic input1 = stdin.readLineSync() ?? ''
+  let input1 = stdin.readLineSync() ?? ''
   print("Enter second input:")
-  dynamic input2 = stdin.readLineSync() ?? ''
+  let input2 = stdin.readLineSync() ?? ''
   print(["You entered:".toString(), input1.toString(), ",".toString(), input2.toString()].join(' '))
 }
---FILE---
@@ -1,7 +1,7 @@
 fun main() {
-  dynamic customers = [Customer(id: 1, name: "Alice"), Customer(id: 2, name: "Bob"), Customer(id: 3, name: "Charlie")]
-  dynamic orders = [Order(id: 100, customerId: 1, total: 250), Order(id: 101, customerId: 2, total: 125), Order(id: 102, customerId: 1, total: 300), Order(id: 103, customerId: 4, total: 80)]
-  dynamic result = (() {
+  let customers = [Customer(id: 1, name: "Alice"), Customer(id: 2, name: "Bob"), Customer(id: 3, name: "Charlie")]
+  let orders = [Order(id: 100, customerId: 1, total: 250), Order(id: 101, customerId: 2, total: 125), Order(id: 102, customerId: 1, total: 300), Order(id: 103, customerId: 4, total: 80)]
+  let result = (() {
   let _res = []
   for (var o in orders) {
     for (var c in customers) {
---FILE---
@@ -1,4 +1,4 @@
 fun main() {
-  dynamic xs = [10, 20, 30]
+  let xs = [10, 20, 30]
   print(xs[1])
 }
---FILE---
@@ -1,5 +1,5 @@
 fun main() {
-  dynamic nums = [1, 2]
+  let nums = [1, 2]
   nums[1] = 3
   print(nums[1])
 }
---FILE---
@@ -1,6 +1,6 @@
 fun main() {
-  List<int> a = [1, 2, 3]
-  List<int> b = [3, 4]
+  let a: list<int> = [1, 2, 3]
+  let b: list<int> = [3, 4]
   print(_union(a, b))
   print(_except(a, b))
   print(_intersect(a, b))
---FILE---
@@ -1,5 +1,5 @@
 fun main() {
-  List<Person> people = _load("../tests/interpreter/valid/people.csv", null)
+  let people: list<Person> = _load("../tests/interpreter/valid/people.csv", null)
   _save(people, "-", {"format": "json"})
 }
 fun _load(path: string, Map<String: any, opts: dynamic>): list<map<string, any>> {
@@ -8,7 +8,7 @@ fun _load(path: string, Map<String: any, opts: dynamic>): list<map<string, any>>
   let delim = (opts?['delimiter'] ?? ',').toString()
   if (delim.isEmpty) delim = ','
   if (format == 'tsv') delim = '	'
-  String text
+  let text: string
   if (path == null || path == '' || path == '-') {
     let lines = <String>[]
     while (true) {
@@ -38,7 +38,7 @@ fun _load(path: string, Map<String: any, opts: dynamic>): list<map<string, any>>
   if (format != 'csv') return <Map<String,dynamic>>[]
   let lines = text.trim().split(RegExp('\r?\n')).where((l) => l.isNotEmpty).toList()
   if (lines.isEmpty) return <Map<String,dynamic>>[]
-  List<String> headers
+  let headers: list<string>
   if (header) {
     headers = lines[0].split(delim)
     } else {
@@ -62,7 +62,7 @@ fun _save(List<Map<String: any, rows: dynamic>>, path: string, Map<String: any,
   let delim = (opts?['delimiter'] ?? ',').toString()
   if (delim.isEmpty) delim = ','
   if (format == 'tsv') delim = '	'
-  String text
+  let text: string
   if (format == 'json') {
     text = jsonEncode(rows)
     } else if (format == 'jsonl') {
---FILE---
@@ -1,6 +1,6 @@
 fun main() {
-  List<Person> people = _load("../clj/people.json", {"format": "json"})
-  List<Map<String, String>> adults = (() {
+  let people: list<Person> = _load("../clj/people.json", {"format": "json"})
+  let adults: list<map<string, string>> = (() {
   let _res = []
   let _src = (people).where((p) => (p.age >= 18)).toList()
   for (var p in _src) {
@@ -18,7 +18,7 @@ fun _load(path: string, Map<String: any, opts: dynamic>): list<map<string, any>>
   let delim = (opts?['delimiter'] ?? ',').toString()
   if (delim.isEmpty) delim = ','
   if (format == 'tsv') delim = '	'
-  String text
+  let text: string
   if (path == null || path == '' || path == '-') {
     let lines = <String>[]
     while (true) {
@@ -48,7 +48,7 @@ fun _load(path: string, Map<String: any, opts: dynamic>): list<map<string, any>>
   if (format != 'csv') return <Map<String,dynamic>>[]
   let lines = text.trim().split(RegExp('\r?\n')).where((l) => l.isNotEmpty).toList()
   if (lines.isEmpty) return <Map<String,dynamic>>[]
-  List<String> headers
+  let headers: list<string>
   if (header) {
     headers = lines[0].split(delim)
     } else {
---FILE---
@@ -1,5 +1,5 @@
 fun main() {
-  List<Person> people = _load("../tests/interpreter/valid/people.jsonl", {"format": "jsonl"})
+  let people: list<Person> = _load("../tests/interpreter/valid/people.jsonl", {"format": "jsonl"})
   _save(people, "-", {"format": "csv", "header": true})
 }
 fun _load(path: string, Map<String: any, opts: dynamic>): list<map<string, any>> {
@@ -8,7 +8,7 @@ fun _load(path: string, Map<String: any, opts: dynamic>): list<map<string, any>>
   let delim = (opts?['delimiter'] ?? ',').toString()
   if (delim.isEmpty) delim = ','
   if (format == 'tsv') delim = '	'
-  String text
+  let text: string
   if (path == null || path == '' || path == '-') {
     let lines = <String>[]
     while (true) {
@@ -38,7 +38,7 @@ fun _load(path: string, Map<String: any, opts: dynamic>): list<map<string, any>>
   if (format != 'csv') return <Map<String,dynamic>>[]
   let lines = text.trim().split(RegExp('\r?\n')).where((l) => l.isNotEmpty).toList()
   if (lines.isEmpty) return <Map<String,dynamic>>[]
-  List<String> headers
+  let headers: list<string>
   if (header) {
     headers = lines[0].split(delim)
     } else {
@@ -62,7 +62,7 @@ fun _save(List<Map<String: any, rows: dynamic>>, path: string, Map<String: any,
   let delim = (opts?['delimiter'] ?? ',').toString()
   if (delim.isEmpty) delim = ','
   if (format == 'tsv') delim = '	'
-  String text
+  let text: string
   if (format == 'json') {
     text = jsonEncode(rows)
     } else if (format == 'jsonl') {
---FILE---
@@ -4,7 +4,7 @@ fun helper(lo: any, hi: any): any {
   if ((lo >= hi)) {
     return Leaf()
   }
-  dynamic mid = (((lo + hi)) ~/ 2)
+  let mid = (((lo + hi)) ~/ 2)
   return Node(left: helper(lo, mid), value: nums[mid], right: helper((mid + 1), hi))
 }
 fun inorder(t: any): any {
---FILE---
@@ -5,6 +5,6 @@ fun Node(left: any, value: any, right: any): any {
   return {"__name": "Node", "left": left, "value": value, "right": right}
 }
 fun main() {
-  dynamic tree = Node(Leaf(), 1, Leaf())
+  let tree = Node(Leaf(), 1, Leaf())
   print((tree["left"])["__name"])
 }
---FILE---
@@ -1,4 +1,4 @@
 fun main() {
-  dynamic scores = {"Alice": 10, "Bob": 15}
+  let scores = {"Alice": 10, "Bob": 15}
   print(scores["Bob"])
 }
---FILE---
@@ -1,5 +1,5 @@
 fun main() {
-  dynamic m = {}
+  let m = {}
   m[1] = 10
   m[2] = 20
   if ((m.containsKey(1))) {
---FILE---
@@ -1,5 +1,5 @@
 fun main() {
-  dynamic scores = {"a": 1}
+  let scores = {"a": 1}
   scores["b"] = 2
   print(scores["b"])
 }
---FILE---
@@ -1,6 +1,6 @@
 fun main() {
-  dynamic x = 2
-  dynamic label = (() {
+  let x = 2
+  let label = (() {
   let _t = x
   if (_t == 1) { return "one"; }
   if (_t == 2) { return "two"; }
---FILE---
@@ -1,16 +1,16 @@
 fun searchMatrix(matrix: any, target: any): any {
-  dynamic m = matrix.length
+  let m = len(matrix)
   if ((m == 0)) {
     return false
   }
-  dynamic n = matrix[0].length
-  dynamic left = 0
-  dynamic right = ((m * n) - 1)
+  let n = len(matrix[0])
+  let left = 0
+  let right = ((m * n) - 1)
   while ((left <= right)) {
-    dynamic mid = (left + (((right - left)) ~/ 2))
-    dynamic row = (mid ~/ n)
-    dynamic col = (mid % n)
-    dynamic value = matrix[row][col]
+    let mid = (left + (((right - left)) ~/ 2))
+    let row = (mid ~/ n)
+    let col = (mid % n)
+    let value = matrix[row][col]
     if ((value == target)) {
       return true
       } else
---FILE---
@@ -1,6 +1,6 @@
 fun main() {
   _models["quick"] = {"provider": "openai"}
-  String x = _genText("hi", "quick", null)
+  let x: string = _genText("hi", "quick", null)
   print(x)
 }
 fun _genText(prompt: string, model: string, Map<String: any, params: dynamic>): string {
---FILE---
@@ -1,14 +1,14 @@
 fun sumPoint(): int {
   class Point {
-  int x
-  int y
+  let x: int
+  let y: int
   Point({required this.x, required this.y})
   factory Point.fromJson(Map<String,dynamic> m) {
   return Point(x: m['x'] as int, y: m['y'] as int)
 }
 }
 _structParsers['Point'] = (m) => Point.fromJson(m)
-dynamic p = Point(x: 2, y: 3)
+let p = Point(x: 2, y: 3)
 return (p.x + p.y)
 }
 fun main() {
---FILE---
@@ -1,4 +1,4 @@
 fun main() {
-  dynamic map = {"a": 1}
+  let map = {"a": 1}
   print(map["a"])
 }
---FILE---
@@ -1,5 +1,5 @@
 fun main() {
-  List<Map<String, dynamic>> people = [{"name": "Alice", "age": 30}, {"name": "Bob", "age": 25}]
+  let people: list<map<string, any>> = [{"name": "Alice", "age": 30}, {"name": "Bob", "age": 25}]
   _save(people, "-", {"format": "json"})
 }
 fun _save(List<Map<String: any, rows: dynamic>>, path: string, Map<String: any, opts: dynamic>) {
@@ -8,7 +8,7 @@ fun _save(List<Map<String: any, rows: dynamic>>, path: string, Map<String: any,
   let delim = (opts?['delimiter'] ?? ',').toString()
   if (delim.isEmpty) delim = ','
   if (format == 'tsv') delim = '	'
-  String text
+  let text: string
   if (format == 'json') {
     text = jsonEncode(rows)
     } else if (format == 'jsonl') {
---FILE---
@@ -1,5 +1,5 @@
 fun main() {
-  String text = "hello"
+  let text: string = "hello"
   print(_indexString(text, 1))
 }
 fun _indexString(s: string, i: int): string {
---FILE---
@@ -1,5 +1,5 @@
 fun main() {
-  String text = "hello"
+  let text: string = "hello"
   print(_indexString(text, (-1).toInt()))
 }
 fun _indexString(s: string, i: int): string {
---FILE---
@@ -2,9 +2,9 @@ fun test_Q1_aggregates_revenue_and_quantity_by_returnflag___linestatus() {
   if (!(_equal(result, [{"returnflag": "N", "linestatus": "O", "sum_qty": 53, "sum_base_price": 3000, "sum_disc_price": (950 + 1800), "sum_charge": (((950 * 1.07)) + ((1800 * 1.05))), "avg_qty": 26.5, "avg_price": 1500, "avg_disc": 0.07500000000000001, "count_order": 2}]))) { throw Exception('expect failed'); }
 }
 fun main() {
-  int failures = 0
-  List<Map<String, dynamic>> lineitem = [{"l_quantity": 17, "l_extendedprice": 1000, "l_discount": 0.05, "l_tax": 0.07, "l_returnflag": "N", "l_linestatus": "O", "l_shipdate": "1998-08-01"}, {"l_quantity": 36, "l_extendedprice": 2000, "l_discount": 0.1, "l_tax": 0.05, "l_returnflag": "N", "l_linestatus": "O", "l_shipdate": "1998-09-01"}, {"l_quantity": 25, "l_extendedprice": 1500, "l_discount": 0, "l_tax": 0.08, "l_returnflag": "R", "l_linestatus": "F", "l_shipdate": "1998-09-03"}]
-  List<Map<String, dynamic>> result = (() {
+  let failures: int = 0
+  let lineitem: list<map<string, any>> = [{"l_quantity": 17, "l_extendedprice": 1000, "l_discount": 0.05, "l_tax": 0.07, "l_returnflag": "N", "l_linestatus": "O", "l_shipdate": "1998-08-01"}, {"l_quantity": 36, "l_extendedprice": 2000, "l_discount": 0.1, "l_tax": 0.05, "l_returnflag": "N", "l_linestatus": "O", "l_shipdate": "1998-09-01"}, {"l_quantity": 25, "l_extendedprice": 1500, "l_discount": 0, "l_tax": 0.08, "l_returnflag": "R", "l_linestatus": "F", "l_shipdate": "1998-09-03"}]
+  let result: list<map<string, any>> = (() {
   let groups = <String,_Group>{}
   let order = <String>[]
   for (var row in lineitem) {
@@ -74,7 +74,7 @@ fun main() {
   }
 }
 fun _avg(v: any): float {
-  List<dynamic>? list
+  let list: list<any>
   if (v is List) list = v
   else if (v is Map && v['items'] is List) list = (v['items'] as List)
   else if (v is Map && v['Items'] is List) list = (v['Items'] as List)
@@ -115,7 +115,7 @@ fun _json(v: any) {
   print(jsonEncode(v))
 }
 fun _sum(v: any): float {
-  List<dynamic>? list
+  let list: list<any>
   if (v is List) list = v
   else if (v is Map && v['items'] is List) list = (v['items'] as List)
   else if (v is Map && v['Items'] is List) list = (v['Items'] as List)
---FILE---
@@ -1,5 +1,5 @@
 fun twoSum(nums: any, target: any): any {
-  dynamic n = nums.length
+  let n = len(nums)
   for i in 0..n {
     for j in (i + 1)..n {
       if (((nums[i] + nums[j]) == target)) {
@@ -10,7 +10,7 @@ fun twoSum(nums: any, target: any): any {
   return [-1, -1]
 }
 fun main() {
-  dynamic result = twoSum([2, 7, 11, 15], 9)
+  let result = twoSum([2, 7, 11, 15], 9)
   print(result[0])
   print(result[1])
 }
---FILE---
@@ -1,3 +1,3 @@
 fun main() {
-  dynamic xs = [(-1), 0, 1]
+  let xs = [(-1), 0, 1]
 }
---FILE---
@@ -1,5 +1,5 @@
 fun main() {
-  dynamic c = 0
+  let c = 0
   for _tmp0 in 0..2 {
     c = (c + 1)
   }
@@ -10,7 +10,7 @@ fun main() {
   for (var _tmp2 in _tmp3.runes) {
     c = (c + 1)
   }
-  dynamic m = {"x": 1, "y": 2}
+  let m = {"x": 1, "y": 2}
   let _tmp5 = m
   for (var _tmp4 in _tmp5.values) {
     c = (c + 1)
---FILE---
@@ -2,8 +2,8 @@ fun test_update_adult_status() {
   if (!(_equal(people, [Person(name: "Alice", age: 17, status: "minor"), Person(name: "Bob", age: 26, status: "adult"), Person(name: "Charlie", age: 19, status: "adult"), Person(name: "Diana", age: 16, status: "minor")]))) { throw Exception('expect failed'); }
 }
 fun main() {
-  int failures = 0
-  List<Person> people = [Person(name: "Alice", age: 17, status: "minor"), Person(name: "Bob", age: 25, status: "unknown"), Person(name: "Charlie", age: 18, status: "unknown"), Person(name: "Diana", age: 16, status: "minor")]
+  let failures: int = 0
+  let people: list<Person> = [Person(name: "Alice", age: 17, status: "minor"), Person(name: "Bob", age: 25, status: "unknown"), Person(name: "Charlie", age: 18, status: "unknown"), Person(name: "Diana", age: 16, status: "minor")]
   for _tmp0 in 0..people.length {
     let _tmp1 = people[_tmp0]
     let name = _tmp1.name
---FILE---
@@ -1,5 +1,5 @@
 fun main() {
-  dynamic x = 1
+  let x = 1
   x = 2
   print(x)
 }
---FILE---
@@ -1,5 +1,5 @@
 fun main() {
-  dynamic i = 0
+  let i = 0
   while ((i < 3)) {
     print(i)
     i = (i + 1)
---FILE---
@@ -1,10 +1,10 @@
 fun main() {
-  dynamic set = {}
+  let set = {}
   for (var n in [1, 2, 3]) {
     set[n] = true
   }
-  dynamic i = 1
-  dynamic count = 0
+  let i = 1
+  let count = 0
   while ((set.containsKey(i))) {
     i = (i + 1)
     count = (count + 1)
---FILE---
@@ -59,16 +59,23 @@ func unifiedDiff(a, b string) string {
 	var buf bytes.Buffer
 	al := strings.Split(a, "\n")
 	bl := strings.Split(b, "\n")
-	for i := range al {
-		if i >= len(bl) || al[i] != bl[i] {
-			fmt.Fprintf(&buf, "- %s\n", al[i])
-			if i < len(bl) {
-				fmt.Fprintf(&buf, "+ %s\n", bl[i])
-			}
-		}
+	max := len(al)
+	if len(bl) > max {
+		max = len(bl)
 	}
-	for i := len(al); i < len(bl); i++ {
-		fmt.Fprintf(&buf, "+ %s\n", bl[i])
+	for i := 0; i < max; i++ {
+		av := ""
+		if i < len(al) {
+			av = al[i]
+		}
+		bv := ""
+		if i < len(bl) {
+			bv = bl[i]
+		}
+		if av != bv {
+			fmt.Fprintf(&buf, "-%3d| %s\n", i+1, av)
+			fmt.Fprintf(&buf, "+%3d| %s\n", i+1, bv)
+		}
 	}
 	return buf.String()
 }
---FILE---
@@ -10,6 +10,8 @@ import (
 	"unicode"
 )
 
+var typedVarRe = regexp.MustCompile(`^(?:final|const)?\s*([A-Za-z_][A-Za-z0-9_<>,\[\]\? ]*)\s+([A-Za-z_][A-Za-z0-9_]*)\s*(=.*)?$`)
+
 // Convert converts Dart source code to Mochi.
 func Convert(src string) ([]byte, error) {
 	funcs, err := parseCLI(src)
@@ -432,6 +434,19 @@ func parseStatements(body string) []string {
 				out = append(out, strings.Repeat("  ", indent)+"for "+head+" {")
 			}
 			indent++
+		case !strings.HasPrefix(l, "var ") && !strings.HasPrefix(l, "return ") && typedVarRe.MatchString(l):
+			m := typedVarRe.FindStringSubmatch(l)
+			typ := toMochiType(strings.TrimSpace(m[1]))
+			name := m[2]
+			val := strings.TrimSpace(strings.TrimPrefix(m[3], "="))
+			stmt := "let " + name
+			if typ != "" && typ != "any" {
+				stmt += ": " + typ
+			}
+			if val != "" {
+				stmt += " = " + val
+			}
+			out = append(out, strings.Repeat("  ", indent)+stmt)
 		case strings.HasPrefix(l, "var "):
 			stmt := strings.TrimSpace(strings.TrimPrefix(l, "var "))
 			if strings.Contains(stmt, "=") && strings.Contains(stmt, ".length") {

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The converter adds typed variable parsing, type mapping helpers, and line-numbered unified diffs, with regenerated Dart fixtures reflecting typed `let` bindings as promised.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Implementation converts Dart typed declarations into Mochi types and improves diff formatting for .error context, matching the described feature improvements.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both assessments see the same targeted enhancements to typed vars and diagnostics that align well with the PR message.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
