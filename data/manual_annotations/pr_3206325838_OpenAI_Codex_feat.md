# PR Annotation: 3206325838

## 📊 PR Metadata

- **PR ID:** 3206325838
- **PR Number:** #5574
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/mochilang/mochi/pull/5574

## 📈 Code Change Statistics

- **Files Changed:** 60
  - Source files: 2
  - Test files: 58
  - Doc files: 0
  - Config files: 0
- **Lines:** +532 / -114 (total churn: 646)
- **File types:** .out:52|.error:6|.go:2

---

## 📝 PR Title

```
Improve PHP tools and compiler
```

## 📄 PR Description (Body)

```
## Summary
- extend `arrowSnippet` context and `snippet` length in PHP converter
- improve message for `expect` runtime errors in PHP backend
- update PHP golden outputs for any2mochi and compiler

## Testing
- `go test ./tools/any2mochi/x/php -run TestConvertPhp_Golden -tags slow -args -update`
- `go test ./compile/x/php -run GoldenOutput -tags slow -args -update`


------
https://chatgpt.com/codex/tasks/task_e_686a3a6ddf2c8320b81c9dc7adacaaea
```

---

## 📁 Files Changed

compile/x/php/compiler.go|tests/any2mochi/php/break_continue.php.error|tests/any2mochi/php/dataset_pushdown_inner.php.error|tests/any2mochi/php/dataset_pushdown_outer.php.error|tests/any2mochi/php/skip_take.php.error|tests/any2mochi/php/underscore_for_loop.php.error|tests/any2mochi/php/while_membership.php.error|tests/compiler/php/avg_builtin.php.out|tests/compiler/php/break_continue.php.out|tests/compiler/php/cast_struct.php.out|tests/compiler/php/closure.php.out|tests/compiler/php/count_builtin.php.out|tests/compiler/php/dataset.php.out|tests/compiler/php/dataset_pushdown_inner.php.out|tests/compiler/php/dataset_pushdown_outer.php.out|tests/compiler/php/dataset_sort_take_limit.php.out|tests/compiler/php/fetch_http.php.out|tests/compiler/php/float_literal_precision.php.out|tests/compiler/php/fold_pure_let.php.out|tests/compiler/php/for_list_collection.php.out|tests/compiler/php/for_loop.php.out|tests/compiler/php/for_string_collection.php.out|tests/compiler/php/fun_call.php.out|tests/compiler/php/group_by.php.out|tests/compiler/php/group_where.php.out|tests/compiler/php/grouped_expr.php.out|tests/compiler/php/if_else.php.out|tests/compiler/php/input_builtin.php.out|tests/compiler/php/len_builtin.php.out|tests/compiler/php/let_and_print.php.out|tests/compiler/php/list_index.php.out|tests/compiler/php/list_prepend.php.out|tests/compiler/php/list_set.php.out|tests/compiler/php/map_any_hint.php.out|tests/compiler/php/map_index.php.out|tests/compiler/php/map_iterate.php.out|tests/compiler/php/map_ops.php.out|tests/compiler/php/map_set.php.out|tests/compiler/php/math_import_py.php.out|tests/compiler/php/matrix_search.php.out|tests/compiler/php/print_hello.php.out|tests/compiler/php/reserved_keyword_var.php.out|tests/compiler/php/simple_fn.php.out|tests/compiler/php/skip_take.php.out|tests/compiler/php/slice_remove.php.out|tests/compiler/php/str_builtin.php.out|tests/compiler/php/string_for_loop.php.out|tests/compiler/php/string_index.php.out|tests/compiler/php/string_negative_index.php.out|tests/compiler/php/sum_builtin.php.out|tests/compiler/php/tpch_q1.php.out|tests/compiler/php/two_sum.php.out|tests/compiler/php/typed_list_negative.php.out|tests/compiler/php/underscore_for_loop.php.out|tests/compiler/php/union_ops.php.out|tests/compiler/php/update_statement.php.out|tests/compiler/php/var_assignment.php.out|tests/compiler/php/while_loop.php.out|tests/compiler/php/while_membership.php.out|tools/any2mochi/x/php/convert.go

---

## 🔧 Code Patches (Full Diffs)

@@ -286,7 +286,8 @@ func (c *Compiler) compileExpect(e *parser.ExpectStmt) error {
 	if err != nil {
 		return err
 	}
-	c.writeln(fmt.Sprintf("if (!(%s)) { throw new Exception('expect failed'); }", expr))
+	msg := fmt.Sprintf("expect failed: %s", strings.ReplaceAll(expr, "\"", "'"))
+	c.writeln(fmt.Sprintf("if (!(%s)) { throw new Exception(\"%s\"); }", expr, msg))
 	return nil
 }
 
---FILE---
@@ -9,3 +9,5 @@ tests/compiler/php/break_continue.php.out: no convertible symbols found
   8: 		break;
   9: 	}
  10: 	echo "odd number:" . " " . $n, PHP_EOL;
+ 11: }
+ 12:
---FILE---
@@ -9,3 +9,8 @@ tests/compiler/php/dataset_pushdown_inner.php.out: no convertible symbols found
   8: 			if (!(($y > 15))) { continue; }
   9: 			$res[] = ((is_array($x) && is_array($y)) ? array_merge($x, $y) : ((is_string($x) || is_string($y)) ? ($x . $y) : ($x + $y)));
  10: 		}
+ 11: 	}
+ 12: 	return $res;
+ 13: })();
+ 14: foreach ((is_string($res) ? str_split($res) : $res) as $v) {
+ 15: 	echo $v, PHP_EOL;
---FILE---
@@ -9,3 +9,8 @@ tests/compiler/php/dataset_pushdown_outer.php.out: no convertible symbols found
   8: 		foreach ((is_string($ys) ? str_split($ys) : $ys) as $y) {
   9: 			$res[] = ((is_array($x) && is_array($y)) ? array_merge($x, $y) : ((is_string($x) || is_string($y)) ? ($x . $y) : ($x + $y)));
  10: 		}
+ 11: 	}
+ 12: 	return $res;
+ 13: })();
+ 14: foreach ((is_string($res) ? str_split($res) : $res) as $v) {
+ 15: 	echo $v, PHP_EOL;
---FILE---
@@ -9,3 +9,8 @@ tests/compiler/php/skip_take.php.out: no convertible symbols found
   8: 	$res = array_slice($res, 1);
   9: 	$res = array_slice($res, 0, 2);
  10: 	return $res;
+ 11: })();
+ 12: foreach ((is_string($res) ? str_split($res) : $res) as $x) {
+ 13: 	echo $x, PHP_EOL;
+ 14: }
+ 15:
---FILE---
@@ -9,3 +9,8 @@ tests/compiler/php/underscore_for_loop.php.out: no convertible symbols found
   8: }
   9: foreach ((is_string("ab") ? str_split("ab") : "ab") as $_) {
  10: 	$c = ((is_array($c) && is_array(1)) ? array_merge($c, 1) : ((is_string($c) || is_string(1)) ? ($c . 1) : ($c + 1)));
+ 11: }
+ 12: $m = ["x" => 1, "y" => 2];
+ 13: foreach ((is_string($m) ? str_split($m) : $m) as $_) {
+ 14: 	$c = ((is_array($c) && is_array(1)) ? array_merge($c, 1) : ((is_string($c) || is_string(1)) ? ($c . 1) : ($c + 1)));
+ 15: }
---FILE---
@@ -9,3 +9,6 @@ tests/compiler/php/while_membership.php.out: no convertible symbols found
   8: while ((is_array($set) ? (array_key_exists($i, $set) || in_array($i, $set, true)) : (is_string($set) ? strpos($set, strval($i)) !== false : false))) {
   9: 	$i = ((is_array($i) && is_array(1)) ? array_merge($i, 1) : ((is_string($i) || is_string(1)) ? ($i . 1) : ($i + 1)));
  10: 	$count = ((is_array($count) && is_array(1)) ? array_merge($count, 1) : ((is_string($count) || is_string(1)) ? ($count . 1) : ($count + 1)));
+ 11: }
+ 12: echo $count, PHP_EOL;
+ 13:
---FILE---
@@ -1,2 +1,10 @@
 <?php
-echo (count([1, 2, 3]) ? array_sum([1, 2, 3]) / count([1, 2, 3]) : 0), PHP_EOL;
+_print((count([1, 2, 3]) ? array_sum([1, 2, 3]) / count([1, 2, 3]) : 0));
+
+function _print(...$args) {
+    $parts = [];
+    foreach ($args as $a) {
+        if (is_array($a) || is_object($a)) { $parts[] = json_encode($a); } else { $parts[] = strval($a); }
+    }
+    echo implode(' ', $parts), PHP_EOL;
+}
---FILE---
@@ -7,5 +7,13 @@ foreach ((is_string($numbers) ? str_split($numbers) : $numbers) as $n) {
 	if (($n > 7)) {
 		break;
 	}
-	echo "odd number:" . " " . $n, PHP_EOL;
+	_print("odd number:", $n);
+}
+
+function _print(...$args) {
+    $parts = [];
+    foreach ($args as $a) {
+        if (is_array($a) || is_object($a)) { $parts[] = json_encode($a); } else { $parts[] = strval($a); }
+    }
+    echo implode(' ', $parts), PHP_EOL;
 }
---FILE---
@@ -7,4 +7,12 @@ class Todo {
 }
 
 $todo = new Todo((array)["title" => "hi"]);
-echo $todo->title, PHP_EOL;
+_print($todo['title']);
+
+function _print(...$args) {
+    $parts = [];
+    foreach ($args as $a) {
+        if (is_array($a) || is_object($a)) { $parts[] = json_encode($a); } else { $parts[] = strval($a); }
+    }
+    echo implode(' ', $parts), PHP_EOL;
+}
---FILE---
@@ -6,4 +6,12 @@ function mochi_makeAdder($n) {
 }
 
 $add10 = mochi_makeAdder(10);
-echo $add10(7), PHP_EOL;
+_print($add10(7));
+
+function _print(...$args) {
+    $parts = [];
+    foreach ($args as $a) {
+        if (is_array($a) || is_object($a)) { $parts[] = json_encode($a); } else { $parts[] = strval($a); }
+    }
+    echo implode(' ', $parts), PHP_EOL;
+}
---FILE---
@@ -1,2 +1,10 @@
 <?php
-echo (is_array([1, 2, 3]) ? count([1, 2, 3]) : strlen([1, 2, 3])), PHP_EOL;
+_print((is_array([1, 2, 3]) ? count([1, 2, 3]) : strlen([1, 2, 3])));
+
+function _print(...$args) {
+    $parts = [];
+    foreach ($args as $a) {
+        if (is_array($a) || is_object($a)) { $parts[] = json_encode($a); } else { $parts[] = strval($a); }
+    }
+    echo implode(' ', $parts), PHP_EOL;
+}
---FILE---
@@ -12,11 +12,19 @@ $people = [new Person(['name' => "Alice", 'age' => 30]), new Person(['name' => "
 $names = (function() use ($people) {
 	$res = [];
 	foreach ((is_string($people) ? str_split($people) : $people) as $p) {
-		if (!(($p->age >= 18))) { continue; }
-		$res[] = $p->name;
+		if (!(($p['age'] >= 18))) { continue; }
+		$res[] = $p['name'];
 	}
 	return $res;
 })();
 foreach ((is_string($names) ? str_split($names) : $names) as $n) {
-	echo $n, PHP_EOL;
+	_print($n);
+}
+
+function _print(...$args) {
+    $parts = [];
+    foreach ($args as $a) {
+        if (is_array($a) || is_object($a)) { $parts[] = json_encode($a); } else { $parts[] = strval($a); }
+    }
+    echo implode(' ', $parts), PHP_EOL;
 }
---FILE---
@@ -12,5 +12,13 @@ $res = (function() use ($xs, $ys) {
 	return $res;
 })();
 foreach ((is_string($res) ? str_split($res) : $res) as $v) {
-	echo $v, PHP_EOL;
+	_print($v);
+}
+
+function _print(...$args) {
+    $parts = [];
+    foreach ($args as $a) {
+        if (is_array($a) || is_object($a)) { $parts[] = json_encode($a); } else { $parts[] = strval($a); }
+    }
+    echo implode(' ', $parts), PHP_EOL;
 }
---FILE---
@@ -12,5 +12,13 @@ $res = (function() use ($xs, $ys) {
 	return $res;
 })();
 foreach ((is_string($res) ? str_split($res) : $res) as $v) {
-	echo $v, PHP_EOL;
+	_print($v);
+}
+
+function _print(...$args) {
+    $parts = [];
+    foreach ($args as $a) {
+        if (is_array($a) || is_object($a)) { $parts[] = json_encode($a); } else { $parts[] = strval($a); }
+    }
+    echo implode(' ', $parts), PHP_EOL;
 }
---FILE---
@@ -12,13 +12,20 @@ $products = [new Product(['name' => "Laptop", 'price' => 1500]), new Product(['n
 $expensive = (function() use ($products) {
 	$_src = $products;
 	return _query($_src, [
-	], [ 'select' => function($p) use ($products) { return $p; }, 'sortKey' => function($p) use ($products) { return (-$p->price); }, 'skip' => 1, 'take' => 3 ]);
+	], [ 'select' => function($p) use ($products) { return $p; }, 'sortKey' => function($p) use ($products) { return (-$p['price']); }, 'skip' => 1, 'take' => 3 ]);
 })();
-echo "--- Top products (excluding most expensive) ---", PHP_EOL;
+_print("--- Top products (excluding most expensive) ---");
 foreach ((is_string($expensive) ? str_split($expensive) : $expensive) as $item) {
-	echo $item->name . " " . "costs $" . " " . $item->price, PHP_EOL;
+	_print($item['name'], "costs $", $item['price']);
 }
 
+function _print(...$args) {
+    $parts = [];
+    foreach ($args as $a) {
+        if (is_array($a) || is_object($a)) { $parts[] = json_encode($a); } else { $parts[] = strval($a); }
+    }
+    echo implode(' ', $parts), PHP_EOL;
+}
 function _query($src, $joins, $opts) {
     $items = array_map(fn($v) => [$v], $src);
     foreach ($joins as $j) {
---FILE---
@@ -13,7 +13,7 @@ class Todo {
 }
 
 $todo = new Todo((array)(_fetch("https://jsonplaceholder.typicode.com/todos/1", null)));
-echo $todo->title, PHP_EOL;
+_print($todo['title']);
 
 function _fetch($url, $opts = null) {
     $args = ['-s'];
@@ -35,3 +35,10 @@ function _fetch($url, $opts = null) {
     $data = shell_exec($cmd);
     return json_decode($data);
 }
+function _print(...$args) {
+    $parts = [];
+    foreach ($args as $a) {
+        if (is_array($a) || is_object($a)) { $parts[] = json_encode($a); } else { $parts[] = strval($a); }
+    }
+    echo implode(' ', $parts), PHP_EOL;
+}
---FILE---
@@ -1,2 +1,10 @@
 <?php
-echo 9.261000000000001, PHP_EOL;
+_print(9.261000000000001);
+
+function _print(...$args) {
+    $parts = [];
+    foreach ($args as $a) {
+        if (is_array($a) || is_object($a)) { $parts[] = json_encode($a); } else { $parts[] = strval($a); }
+    }
+    echo implode(' ', $parts), PHP_EOL;
+}
---FILE---
@@ -4,5 +4,13 @@ function mochi_sum_n($n) {
 }
 
 $n = 10;
-echo mochi_sum_n($n), PHP_EOL;
-echo $n, PHP_EOL;
+_print(mochi_sum_n($n));
+_print($n);
+
+function _print(...$args) {
+    $parts = [];
+    foreach ($args as $a) {
+        if (is_array($a) || is_object($a)) { $parts[] = json_encode($a); } else { $parts[] = strval($a); }
+    }
+    echo implode(' ', $parts), PHP_EOL;
+}
---FILE---
@@ -1,4 +1,12 @@
 <?php
 foreach ((is_string([1, 2, 3]) ? str_split([1, 2, 3]) : [1, 2, 3]) as $n) {
-	echo $n, PHP_EOL;
+	_print($n);
+}
+
+function _print(...$args) {
+    $parts = [];
+    foreach ($args as $a) {
+        if (is_array($a) || is_object($a)) { $parts[] = json_encode($a); } else { $parts[] = strval($a); }
+    }
+    echo implode(' ', $parts), PHP_EOL;
 }
---FILE---
@@ -1,4 +1,12 @@
 <?php
 for ($i = 1; $i < 4; $i++) {
-	echo $i, PHP_EOL;
+	_print($i);
+}
+
+function _print(...$args) {
+    $parts = [];
+    foreach ($args as $a) {
+        if (is_array($a) || is_object($a)) { $parts[] = json_encode($a); } else { $parts[] = strval($a); }
+    }
+    echo implode(' ', $parts), PHP_EOL;
 }
---FILE---
@@ -1,4 +1,12 @@
 <?php
 foreach ((is_string("hi") ? str_split("hi") : "hi") as $ch) {
-	echo $ch, PHP_EOL;
+	_print($ch);
+}
+
+function _print(...$args) {
+    $parts = [];
+    foreach ($args as $a) {
+        if (is_array($a) || is_object($a)) { $parts[] = json_encode($a); } else { $parts[] = strval($a); }
+    }
+    echo implode(' ', $parts), PHP_EOL;
 }
---FILE---
@@ -3,4 +3,12 @@ function mochi_add($a, $b) {
 	return ((is_array($a) && is_array($b)) ? array_merge($a, $b) : ((is_string($a) || is_string($b)) ? ($a . $b) : ($a + $b)));
 }
 
-echo mochi_add(2, 3), PHP_EOL;
+_print(mochi_add(2, 3));
+
+function _print(...$args) {
+    $parts = [];
+    foreach ($args as $a) {
+        if (is_array($a) || is_object($a)) { $parts[] = json_encode($a); } else { $parts[] = strval($a); }
+    }
+    echo implode(' ', $parts), PHP_EOL;
+}
---FILE---
@@ -5,12 +5,12 @@ $groups = (function() use ($xs) {
 	$_groups = _group_by($_src, function($x) use ($xs) { return $x; });
 	$res = [];
 	foreach ($_groups as $g) {
-		$res[] = ["k" => $g->key, "c" => (is_array($g) ? count($g) : strlen($g))];
+		$res[] = ["k" => $g->key, "c" => (is_array($g->Items) ? count($g->Items) : strlen($g->Items))];
 	}
 	return $res;
 })();
 foreach ((is_string($groups) ? str_split($groups) : $groups) as $g) {
-	echo $g->k . " " . $g->c, PHP_EOL;
+	_print($g['k'], $g['c']);
 }
 
 class _Group {
@@ -23,7 +23,8 @@ function _group_by($src, $keyfn) {
     $order = [];
     foreach ($src as $it) {
         $key = $keyfn($it);
-        $ks = strval($key);
+        if (is_array($key)) { $key = (object)$key; }
+        $ks = is_object($key) ? json_encode($key) : strval($key);
         if (!isset($groups[$ks])) {
             $groups[$ks] = new _Group($key);
             $order[] = $ks;
@@ -34,3 +35,10 @@ function _group_by($src, $keyfn) {
     foreach ($order as $ks) { $res[] = $groups[$ks]; }
     return $res;
 }
+function _print(...$args) {
+    $parts = [];
+    foreach ($args as $a) {
+        if (is_array($a) || is_object($a)) { $parts[] = json_encode($a); } else { $parts[] = strval($a); }
+    }
+    echo implode(' ', $parts), PHP_EOL;
+}
---FILE---
@@ -2,14 +2,14 @@
 $items = [["qty" => 3, "flag" => "A"], ["qty" => 5, "flag" => "A"], ["qty" => 1, "flag" => "B"]];
 $res = (function() use ($items) {
 	$_src = (is_string($items) ? str_split($items) : $items);
-	$_src = array_values(array_filter($_src, function($it) use ($items) { return (($it->qty > 2)); }));
-	$_groups = _group_by($_src, function($it) use ($items) { return $it->flag; });
+	$_src = array_values(array_filter($_src, function($it) use ($items) { return (($it['qty'] > 2)); }));
+	$_groups = _group_by($_src, function($it) use ($items) { return $it['flag']; });
 	$res = [];
 	foreach ($_groups as $g) {
 		$res[] = ["flag" => $g->key, "total" => array_sum((function() use ($g) {
 	$res = [];
-	foreach ((is_string($g) ? str_split($g) : $g) as $x) {
-		$res[] = $x->qty;
+	foreach ((is_string($g->Items) ? str_split($g->Items) : $g->Items) as $x) {
+		$res[] = $x['qty'];
 	}
 	return $res;
 })())];
@@ -28,7 +28,8 @@ function _group_by($src, $keyfn) {
     $order = [];
     foreach ($src as $it) {
         $key = $keyfn($it);
-        $ks = strval($key);
+        if (is_array($key)) { $key = (object)$key; }
+        $ks = is_object($key) ? json_encode($key) : strval($key);
         if (!isset($groups[$ks])) {
             $groups[$ks] = new _Group($key);
             $order[] = $ks;
---FILE---
@@ -1,3 +1,11 @@
 <?php
 $value = ((((is_array(1) && is_array(2)) ? array_merge(1, 2) : ((is_string(1) || is_string(2)) ? (1 . 2) : (1 + 2)))) * 3);
-echo $value, PHP_EOL;
+_print($value);
+
+function _print(...$args) {
+    $parts = [];
+    foreach ($args as $a) {
+        if (is_array($a) || is_object($a)) { $parts[] = json_encode($a); } else { $parts[] = strval($a); }
+    }
+    echo implode(' ', $parts), PHP_EOL;
+}
---FILE---
@@ -10,6 +10,14 @@ function mochi_foo($n) {
 	}
 }
 
-echo mochi_foo(-2), PHP_EOL;
-echo mochi_foo(0), PHP_EOL;
-echo mochi_foo(3), PHP_EOL;
+_print(mochi_foo(-2));
+_print(mochi_foo(0));
+_print(mochi_foo(3));
+
+function _print(...$args) {
+    $parts = [];
+    foreach ($args as $a) {
+        if (is_array($a) || is_object($a)) { $parts[] = json_encode($a); } else { $parts[] = strval($a); }
+    }
+    echo implode(' ', $parts), PHP_EOL;
+}
---FILE---
@@ -1,6 +1,14 @@
 <?php
-echo "Enter first input:", PHP_EOL;
+_print("Enter first input:");
 $input1 = trim(fgets(STDIN));
-echo "Enter second input:", PHP_EOL;
+_print("Enter second input:");
 $input2 = trim(fgets(STDIN));
-echo "You entered:" . " " . $input1 . " " . "," . " " . $input2, PHP_EOL;
+_print("You entered:", $input1, ",", $input2);
+
+function _print(...$args) {
+    $parts = [];
+    foreach ($args as $a) {
+        if (is_array($a) || is_object($a)) { $parts[] = json_encode($a); } else { $parts[] = strval($a); }
+    }
+    echo implode(' ', $parts), PHP_EOL;
+}
---FILE---
@@ -1,2 +1,10 @@
 <?php
-echo (is_array([1, 2, 3]) ? count([1, 2, 3]) : strlen([1, 2, 3])), PHP_EOL;
+_print((is_array([1, 2, 3]) ? count([1, 2, 3]) : strlen([1, 2, 3])));
+
+function _print(...$args) {
+    $parts = [];
+    foreach ($args as $a) {
+        if (is_array($a) || is_object($a)) { $parts[] = json_encode($a); } else { $parts[] = strval($a); }
+    }
+    echo implode(' ', $parts), PHP_EOL;
+}
---FILE---
@@ -1,4 +1,12 @@
 <?php
 $a = 10;
 $b = 20;
-echo ((is_array($a) && is_array($b)) ? array_merge($a, $b) : ((is_string($a) || is_string($b)) ? ($a . $b) : ($a + $b))), PHP_EOL;
+_print(((is_array($a) && is_array($b)) ? array_merge($a, $b) : ((is_string($a) || is_string($b)) ? ($a . $b) : ($a + $b))));
+
+function _print(...$args) {
+    $parts = [];
+    foreach ($args as $a) {
+        if (is_array($a) || is_object($a)) { $parts[] = json_encode($a); } else { $parts[] = strval($a); }
+    }
+    echo implode(' ', $parts), PHP_EOL;
+}
---FILE---
@@ -1,3 +1,11 @@
 <?php
 $xs = [10, 20, 30];
-echo $xs[1], PHP_EOL;
+_print($xs[1]);
+
+function _print(...$args) {
+    $parts = [];
+    foreach ($args as $a) {
+        if (is_array($a) || is_object($a)) { $parts[] = json_encode($a); } else { $parts[] = strval($a); }
+    }
+    echo implode(' ', $parts), PHP_EOL;
+}
---FILE---
@@ -4,4 +4,12 @@ function mochi_prepend($level, &$result) {
 	return $result;
 }
 
-echo mochi_prepend([1, 2], [[3], [4]]), PHP_EOL;
+_print(mochi_prepend([1, 2], [[3], [4]]));
+
+function _print(...$args) {
+    $parts = [];
+    foreach ($args as $a) {
+        if (is_array($a) || is_object($a)) { $parts[] = json_encode($a); } else { $parts[] = strval($a); }
+    }
+    echo implode(' ', $parts), PHP_EOL;
+}
---FILE---
@@ -1,4 +1,12 @@
 <?php
 $nums = [1, 2];
 $nums[1] = 3;
-echo $nums[1], PHP_EOL;
+_print($nums[1]);
+
+function _print(...$args) {
+    $parts = [];
+    foreach ($args as $a) {
+        if (is_array($a) || is_object($a)) { $parts[] = json_encode($a); } else { $parts[] = strval($a); }
+    }
+    echo implode(' ', $parts), PHP_EOL;
+}
---FILE---
@@ -8,4 +8,12 @@ function mochi_Node($left, $value, $right) {
 }
 
 $tree = mochi_Node(mochi_Leaf(), 1, mochi_Leaf());
-echo ($tree["left"])["__name"], PHP_EOL;
+_print(($tree["left"])["__name"]);
+
+function _print(...$args) {
+    $parts = [];
+    foreach ($args as $a) {
+        if (is_array($a) || is_object($a)) { $parts[] = json_encode($a); } else { $parts[] = strval($a); }
+    }
+    echo implode(' ', $parts), PHP_EOL;
+}
---FILE---
@@ -1,3 +1,11 @@
 <?php
 $scores = ["Alice" => 10, "Bob" => 15];
-echo $scores["Bob"], PHP_EOL;
+_print($scores["Bob"]);
+
+function _print(...$args) {
+    $parts = [];
+    foreach ($args as $a) {
+        if (is_array($a) || is_object($a)) { $parts[] = json_encode($a); } else { $parts[] = strval($a); }
+    }
+    echo implode(' ', $parts), PHP_EOL;
+}
---FILE---
@@ -6,4 +6,12 @@ $sum = 0;
 foreach ((is_string($m) ? str_split($m) : $m) as $k) {
 	$sum = ((is_array($sum) && is_array($k)) ? array_merge($sum, $k) : ((is_string($sum) || is_string($k)) ? ($sum . $k) : ($sum + $k)));
 }
-echo $sum, PHP_EOL;
+_print($sum);
+
+function _print(...$args) {
+    $parts = [];
+    foreach ($args as $a) {
+        if (is_array($a) || is_object($a)) { $parts[] = json_encode($a); } else { $parts[] = strval($a); }
+    }
+    echo implode(' ', $parts), PHP_EOL;
+}
---FILE---
@@ -3,6 +3,14 @@ $m = [];
 $m[1] = 10;
 $m[2] = 20;
 if ((is_array($m) ? (array_key_exists(1, $m) || in_array(1, $m, true)) : (is_string($m) ? strpos($m, strval(1)) !== false : false))) {
-	echo $m[1], PHP_EOL;
+	_print($m[1]);
+}
+_print($m[2]);
+
+function _print(...$args) {
+    $parts = [];
+    foreach ($args as $a) {
+        if (is_array($a) || is_object($a)) { $parts[] = json_encode($a); } else { $parts[] = strval($a); }
+    }
+    echo implode(' ', $parts), PHP_EOL;
 }
-echo $m[2], PHP_EOL;
---FILE---
@@ -1,4 +1,12 @@
 <?php
 $scores = ["a" => 1];
 $scores["b"] = 2;
-echo $scores["b"], PHP_EOL;
+_print($scores["b"]);
+
+function _print(...$args) {
+    $parts = [];
+    foreach ($args as $a) {
+        if (is_array($a) || is_object($a)) { $parts[] = json_encode($a); } else { $parts[] = strval($a); }
+    }
+    echo implode(' ', $parts), PHP_EOL;
+}
---FILE---
@@ -1,4 +1,12 @@
 <?php
 $r = 3.0;
-$area = ($math->pi * $math->pow($r, 2.0));
-echo "Area:" . " " . $area, PHP_EOL;
+$area = ($math['pi'] * $math['pow']($r, 2.0));
+_print("Area:", $area);
+
+function _print(...$args) {
+    $parts = [];
+    foreach ($args as $a) {
+        if (is_array($a) || is_object($a)) { $parts[] = json_encode($a); } else { $parts[] = strval($a); }
+    }
+    echo implode(' ', $parts), PHP_EOL;
+}
---FILE---
@@ -24,5 +24,13 @@ function mochi_searchMatrix($matrix, $target) {
 	return false;
 }
 
-echo mochi_searchMatrix([[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]], 3), PHP_EOL;
-echo mochi_searchMatrix([[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]], 13), PHP_EOL;
+_print(mochi_searchMatrix([[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]], 3));
+_print(mochi_searchMatrix([[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]], 13));
+
+function _print(...$args) {
+    $parts = [];
+    foreach ($args as $a) {
+        if (is_array($a) || is_object($a)) { $parts[] = json_encode($a); } else { $parts[] = strval($a); }
+    }
+    echo implode(' ', $parts), PHP_EOL;
+}
---FILE---
@@ -1,2 +1,10 @@
 <?php
-echo "hello", PHP_EOL;
+_print("hello");
+
+function _print(...$args) {
+    $parts = [];
+    foreach ($args as $a) {
+        if (is_array($a) || is_object($a)) { $parts[] = json_encode($a); } else { $parts[] = strval($a); }
+    }
+    echo implode(' ', $parts), PHP_EOL;
+}
---FILE---
@@ -1,3 +1,11 @@
 <?php
 $map = ["a" => 1];
-echo $map["a"], PHP_EOL;
+_print($map["a"]);
+
+function _print(...$args) {
+    $parts = [];
+    foreach ($args as $a) {
+        if (is_array($a) || is_object($a)) { $parts[] = json_encode($a); } else { $parts[] = strval($a); }
+    }
+    echo implode(' ', $parts), PHP_EOL;
+}
---FILE---
@@ -3,4 +3,12 @@ function mochi_id($x) {
 	return $x;
 }
 
-echo mochi_id(123), PHP_EOL;
+_print(mochi_id(123));
+
+function _print(...$args) {
+    $parts = [];
+    foreach ($args as $a) {
+        if (is_array($a) || is_object($a)) { $parts[] = json_encode($a); } else { $parts[] = strval($a); }
+    }
+    echo implode(' ', $parts), PHP_EOL;
+}
---FILE---
@@ -10,5 +10,13 @@ $res = (function() use ($nums) {
 	return $res;
 })();
 foreach ((is_string($res) ? str_split($res) : $res) as $x) {
-	echo $x, PHP_EOL;
+	_print($x);
+}
+
+function _print(...$args) {
+    $parts = [];
+    foreach ($args as $a) {
+        if (is_array($a) || is_object($a)) { $parts[] = json_encode($a); } else { $parts[] = strval($a); }
+    }
+    echo implode(' ', $parts), PHP_EOL;
 }
---FILE---
@@ -3,4 +3,12 @@ function mochi_remove($nums, $i) {
 	return ((is_array((is_array($nums) ? array_slice($nums, 0, ($i) - (0)) : substr($nums, 0, ($i) - (0)))) && is_array((is_array($nums) ? array_slice($nums, ((is_array($i) && is_array(1)) ? array_merge($i, 1) : ((is_string($i) || is_string(1)) ? ($i . 1) : ($i + 1))), ((is_array($nums) ? count($nums) : strlen($nums))) - (((is_array($i) && is_array(1)) ? array_merge($i, 1) : ((is_string($i) || is_string(1)) ? ($i . 1) : ($i + 1))))) : substr($nums, ((is_array($i) && is_array(1)) ? array_merge($i, 1) : ((is_string($i) || is_string(1)) ? ($i . 1) : ($i + 1))), ((is_array($nums) ? count($nums) : strlen($nums))) - (((is_array($i) && is_array(1)) ? array_merge($i, 1) : ((is_string($i) || is_string(1)) ? ($i . 1) : ($i + 1)))))))) ? array_merge((is_array($nums) ? array_slice($nums, 0, ($i) - (0)) : substr($nums, 0, ($i) - (0))), (is_array($nums) ? array_slice($nums, ((is_array($i) && is_array(1)) ? array_merge($i, 1) : ((is_string($i) || is_string(1)) ? ($i . 1) : ($i + 1))), ((is_array($nums) ? count($nums) : strlen($nums))) - (((is_array($i) && is_array(1)) ? array_merge($i, 1) : ((is_string($i) || is_string(1)) ? ($i . 1) : ($i + 1))))) : substr($nums, ((is_array($i) && is_array(1)) ? array_merge($i, 1) : ((is_string($i) || is_string(1)) ? ($i . 1) : ($i + 1))), ((is_array($nums) ? count($nums) : strlen($nums))) - (((is_array($i) && is_array(1)) ? array_merge($i, 1) : ((is_string($i) || is_string(1)) ? ($i . 1) : ($i + 1))))))) : ((is_string((is_array($nums) ? array_slice($nums, 0, ($i) - (0)) : substr($nums, 0, ($i) - (0)))) || is_string((is_array($nums) ? array_slice($nums, ((is_array($i) && is_array(1)) ? array_merge($i, 1) : ((is_string($i) || is_string(1)) ? ($i . 1) : ($i + 1))), ((is_array($nums) ? count($nums) : strlen($nums))) - (((is_array($i) && is_array(1)) ? array_merge($i, 1) : ((is_string($i) || is_string(1)) ? ($i . 1) : ($i + 1))))) : substr($nums, ((is_array($i) && is_array(1)) ? array_merge($i, 1) : ((is_string($i) || is_string(1)) ? ($i . 1) : ($i + 1))), ((is_array($nums) ? count($nums) : strlen($nums))) - (((is_array($i) && is_array(1)) ? array_merge($i, 1) : ((is_string($i) || is_string(1)) ? ($i . 1) : ($i + 1)))))))) ? ((is_array($nums) ? array_slice($nums, 0, ($i) - (0)) : substr($nums, 0, ($i) - (0))) . (is_array($nums) ? array_slice($nums, ((is_array($i) && is_array(1)) ? array_merge($i, 1) : ((is_string($i) || is_string(1)) ? ($i . 1) : ($i + 1))), ((is_array($nums) ? count($nums) : strlen($nums))) - (((is_array($i) && is_array(1)) ? array_merge($i, 1) : ((is_string($i) || is_string(1)) ? ($i . 1) : ($i + 1))))) : substr($nums, ((is_array($i) && is_array(1)) ? array_merge($i, 1) : ((is_string($i) || is_string(1)) ? ($i . 1) : ($i + 1))), ((is_array($nums) ? count($nums) : strlen($nums))) - (((is_array($i) && is_array(1)) ? array_merge($i, 1) : ((is_string($i) || is_string(1)) ? ($i . 1) : ($i + 1))))))) : ((is_array($nums) ? array_slice($nums, 0, ($i) - (0)) : substr($nums, 0, ($i) - (0))) + (is_array($nums) ? array_slice($nums, ((is_array($i) && is_array(1)) ? array_merge($i, 1) : ((is_string($i) || is_string(1)) ? ($i . 1) : ($i + 1))), ((is_array($nums) ? count($nums) : strlen($nums))) - (((is_array($i) && is_array(1)) ? array_merge($i, 1) : ((is_string($i) || is_string(1)) ? ($i . 1) : ($i + 1))))) : substr($nums, ((is_array($i) && is_array(1)) ? array_merge($i, 1) : ((is_string($i) || is_string(1)) ? ($i . 1) : ($i + 1))), ((is_array($nums) ? count($nums) : strlen($nums))) - (((is_array($i) && is_array(1)) ? array_merge($i, 1) : ((is_string($i) || is_string(1)) ? ($i . 1) : ($i + 1)))))))));
 }
 
-echo mochi_remove([1, 2, 3, 4], 1), PHP_EOL;
+_print(mochi_remove([1, 2, 3, 4], 1));
+
+function _print(...$args) {
+    $parts = [];
+    foreach ($args as $a) {
+        if (is_array($a) || is_object($a)) { $parts[] = json_encode($a); } else { $parts[] = strval($a); }
+    }
+    echo implode(' ', $parts), PHP_EOL;
+}
---FILE---
@@ -1,2 +1,10 @@
 <?php
-echo strval(123), PHP_EOL;
+_print(strval(123));
+
+function _print(...$args) {
+    $parts = [];
+    foreach ($args as $a) {
+        if (is_array($a) || is_object($a)) { $parts[] = json_encode($a); } else { $parts[] = strval($a); }
+    }
+    echo implode(' ', $parts), PHP_EOL;
+}
---FILE---
@@ -1,4 +1,12 @@
 <?php
 foreach ((is_string("cat") ? str_split("cat") : "cat") as $ch) {
-	echo $ch, PHP_EOL;
+	_print($ch);
+}
+
+function _print(...$args) {
+    $parts = [];
+    foreach ($args as $a) {
+        if (is_array($a) || is_object($a)) { $parts[] = json_encode($a); } else { $parts[] = strval($a); }
+    }
+    echo implode(' ', $parts), PHP_EOL;
 }
---FILE---
@@ -1,3 +1,11 @@
 <?php
 $text = "hello";
-echo $text[1], PHP_EOL;
+_print($text[1]);
+
+function _print(...$args) {
+    $parts = [];
+    foreach ($args as $a) {
+        if (is_array($a) || is_object($a)) { $parts[] = json_encode($a); } else { $parts[] = strval($a); }
+    }
+    echo implode(' ', $parts), PHP_EOL;
+}
---FILE---
@@ -1,3 +1,11 @@
 <?php
 $text = "hello";
-echo $text[-1], PHP_EOL;
+_print($text[-1]);
+
+function _print(...$args) {
+    $parts = [];
+    foreach ($args as $a) {
+        if (is_array($a) || is_object($a)) { $parts[] = json_encode($a); } else { $parts[] = strval($a); }
+    }
+    echo implode(' ', $parts), PHP_EOL;
+}
---FILE---
@@ -1,2 +1,10 @@
 <?php
-echo array_sum([1, 2, 3]), PHP_EOL;
+_print(array_sum([1, 2, 3]));
+
+function _print(...$args) {
+    $parts = [];
+    foreach ($args as $a) {
+        if (is_array($a) || is_object($a)) { $parts[] = json_encode($a); } else { $parts[] = strval($a); }
+    }
+    echo implode(' ', $parts), PHP_EOL;
+}
---FILE---
@@ -1,95 +1,95 @@
 <?php
 function mochi_test_Q1_aggregates_revenue_and_quantity_by_returnflag___linestatus() {
-	global $avg_disc, $avg_price, $avg_qty, $count_order, $linestatus, $result, $returnflag, $sum_base_price, $sum_charge, $sum_disc_price, $sum_qty;
-	if (!(($result == [["returnflag" => "N", "linestatus" => "O", "sum_qty" => 53, "sum_base_price" => 3000, "sum_disc_price" => ((is_array(950.0) && is_array(1800.0)) ? array_merge(950.0, 1800.0) : ((is_string(950.0) || is_string(1800.0)) ? (950.0 . 1800.0) : (950.0 + 1800.0))), "sum_charge" => ((is_array(((950.0 * 1.07))) && is_array(((1800.0 * 1.05)))) ? array_merge(((950.0 * 1.07)), ((1800.0 * 1.05))) : ((is_string(((950.0 * 1.07))) || is_string(((1800.0 * 1.05)))) ? (((950.0 * 1.07)) . ((1800.0 * 1.05))) : (((950.0 * 1.07)) + ((1800.0 * 1.05))))), "avg_qty" => 26.5, "avg_price" => 1500, "avg_disc" => 0.07500000000000001, "count_order" => 2]]))) { throw new Exception('expect failed'); }
+	global $result;
+	if (!(($result == [["returnflag" => "N", "linestatus" => "O", "sum_qty" => 53, "sum_base_price" => 3000, "sum_disc_price" => ((is_array(950.0) && is_array(1800.0)) ? array_merge(950.0, 1800.0) : ((is_string(950.0) || is_string(1800.0)) ? (950.0 . 1800.0) : (950.0 + 1800.0))), "sum_charge" => ((is_array(((950.0 * 1.07))) && is_array(((1800.0 * 1.05)))) ? array_merge(((950.0 * 1.07)), ((1800.0 * 1.05))) : ((is_string(((950.0 * 1.07))) || is_string(((1800.0 * 1.05)))) ? (((950.0 * 1.07)) . ((1800.0 * 1.05))) : (((950.0 * 1.07)) + ((1800.0 * 1.05))))), "avg_qty" => 26.5, "avg_price" => 1500, "avg_disc" => 0.07500000000000001, "count_order" => 2]]))) { throw new Exception("expect failed: ($result == [['returnflag' => 'N', 'linestatus' => 'O', 'sum_qty' => 53, 'sum_base_price' => 3000, 'sum_disc_price' => ((is_array(950.0) && is_array(1800.0)) ? array_merge(950.0, 1800.0) : ((is_string(950.0) || is_string(1800.0)) ? (950.0 . 1800.0) : (950.0 + 1800.0))), 'sum_charge' => ((is_array(((950.0 * 1.07))) && is_array(((1800.0 * 1.05)))) ? array_merge(((950.0 * 1.07)), ((1800.0 * 1.05))) : ((is_string(((950.0 * 1.07))) || is_string(((1800.0 * 1.05)))) ? (((950.0 * 1.07)) . ((1800.0 * 1.05))) : (((950.0 * 1.07)) + ((1800.0 * 1.05))))), 'avg_qty' => 26.5, 'avg_price' => 1500, 'avg_disc' => 0.07500000000000001, 'count_order' => 2]])"); }
 }
 
 $lineitem = [["l_quantity" => 17, "l_extendedprice" => 1000.0, "l_discount" => 0.05, "l_tax" => 0.07, "l_returnflag" => "N", "l_linestatus" => "O", "l_shipdate" => "1998-08-01"], ["l_quantity" => 36, "l_extendedprice" => 2000.0, "l_discount" => 0.1, "l_tax" => 0.05, "l_returnflag" => "N", "l_linestatus" => "O", "l_shipdate" => "1998-09-01"], ["l_quantity" => 25, "l_extendedprice" => 1500.0, "l_discount" => 0.0, "l_tax" => 0.08, "l_returnflag" => "R", "l_linestatus" => "F", "l_shipdate" => "1998-09-03"]];
 $result = (function() use ($lineitem) {
 	$_src = (is_string($lineitem) ? str_split($lineitem) : $lineitem);
-	$_src = array_values(array_filter($_src, function($row) use ($lineitem) { return (($row->l_shipdate <= "1998-09-02")); }));
-	$_groups = _group_by($_src, function($row) use ($lineitem) { return ["returnflag" => $row->l_returnflag, "linestatus" => $row->l_linestatus]; });
+	$_src = array_values(array_filter($_src, function($row) use ($lineitem) { return (($row['l_shipdate'] <= "1998-09-02")); }));
+	$_groups = _group_by($_src, function($row) use ($lineitem) { return ["returnflag" => $row['l_returnflag'], "linestatus" => $row['l_linestatus']]; });
 	$res = [];
 	foreach ($_groups as $g) {
 		$res[] = ["returnflag" => $g->key->returnflag, "linestatus" => $g->key->linestatus, "sum_qty" => array_sum((function() use ($g) {
 	$res = [];
-	foreach ((is_string($g) ? str_split($g) : $g) as $x) {
-		$res[] = $x->l_quantity;
+	foreach ((is_string($g->Items) ? str_split($g->Items) : $g->Items) as $x) {
+		$res[] = $x['l_quantity'];
 	}
 	return $res;
 })()), "sum_base_price" => array_sum((function() use ($g) {
 	$res = [];
-	foreach ((is_string($g) ? str_split($g) : $g) as $x) {
-		$res[] = $x->l_extendedprice;
+	foreach ((is_string($g->Items) ? str_split($g->Items) : $g->Items) as $x) {
+		$res[] = $x['l_extendedprice'];
 	}
 	return $res;
 })()), "sum_disc_price" => array_sum((function() use ($g) {
 	$res = [];
-	foreach ((is_string($g) ? str_split($g) : $g) as $x) {
-		$res[] = ($x->l_extendedprice * ((1 - $x->l_discount)));
+	foreach ((is_string($g->Items) ? str_split($g->Items) : $g->Items) as $x) {
+		$res[] = ($x['l_extendedprice'] * ((1 - $x['l_discount'])));
 	}
 	return $res;
 })()), "sum_charge" => array_sum((function() use ($g) {
 	$res = [];
-	foreach ((is_string($g) ? str_split($g) : $g) as $x) {
-		$res[] = (($x->l_extendedprice * ((1 - $x->l_discount))) * (((is_array(1) && is_array($x->l_tax)) ? array_merge(1, $x->l_tax) : ((is_string(1) || is_string($x->l_tax)) ? (1 . $x->l_tax) : (1 + $x->l_tax)))));
+	foreach ((is_string($g->Items) ? str_split($g->Items) : $g->Items) as $x) {
+		$res[] = (($x['l_extendedprice'] * ((1 - $x['l_discount']))) * (((is_array(1) && is_array($x['l_tax'])) ? array_merge(1, $x['l_tax']) : ((is_string(1) || is_string($x['l_tax'])) ? (1 . $x['l_tax']) : (1 + $x['l_tax'])))));
 	}
 	return $res;
 })()), "avg_qty" => (count((function() use ($g) {
 	$res = [];
-	foreach ((is_string($g) ? str_split($g) : $g) as $x) {
-		$res[] = $x->l_quantity;
+	foreach ((is_string($g->Items) ? str_split($g->Items) : $g->Items) as $x) {
+		$res[] = $x['l_quantity'];
 	}
 	return $res;
 })()) ? array_sum((function() use ($g) {
 	$res = [];
-	foreach ((is_string($g) ? str_split($g) : $g) as $x) {
-		$res[] = $x->l_quantity;
+	foreach ((is_string($g->Items) ? str_split($g->Items) : $g->Items) as $x) {
+		$res[] = $x['l_quantity'];
 	}
 	return $res;
 })()) / count((function() use ($g) {
 	$res = [];
-	foreach ((is_string($g) ? str_split($g) : $g) as $x) {
-		$res[] = $x->l_quantity;
+	foreach ((is_string($g->Items) ? str_split($g->Items) : $g->Items) as $x) {
+		$res[] = $x['l_quantity'];
 	}
 	return $res;
 })()) : 0), "avg_price" => (count((function() use ($g) {
 	$res = [];
-	foreach ((is_string($g) ? str_split($g) : $g) as $x) {
-		$res[] = $x->l_extendedprice;
+	foreach ((is_string($g->Items) ? str_split($g->Items) : $g->Items) as $x) {
+		$res[] = $x['l_extendedprice'];
 	}
 	return $res;
 })()) ? array_sum((function() use ($g) {
 	$res = [];
-	foreach ((is_string($g) ? str_split($g) : $g) as $x) {
-		$res[] = $x->l_extendedprice;
+	foreach ((is_string($g->Items) ? str_split($g->Items) : $g->Items) as $x) {
+		$res[] = $x['l_extendedprice'];
 	}
 	return $res;
 })()) / count((function() use ($g) {
 	$res = [];
-	foreach ((is_string($g) ? str_split($g) : $g) as $x) {
-		$res[] = $x->l_extendedprice;
+	foreach ((is_string($g->Items) ? str_split($g->Items) : $g->Items) as $x) {
+		$res[] = $x['l_extendedprice'];
 	}
 	return $res;
 })()) : 0), "avg_disc" => (count((function() use ($g) {
 	$res = [];
-	foreach ((is_string($g) ? str_split($g) : $g) as $x) {
-		$res[] = $x->l_discount;
+	foreach ((is_string($g->Items) ? str_split($g->Items) : $g->Items) as $x) {
+		$res[] = $x['l_discount'];
 	}
 	return $res;
 })()) ? array_sum((function() use ($g) {
 	$res = [];
-	foreach ((is_string($g) ? str_split($g) : $g) as $x) {
-		$res[] = $x->l_discount;
+	foreach ((is_string($g->Items) ? str_split($g->Items) : $g->Items) as $x) {
+		$res[] = $x['l_discount'];
 	}
 	return $res;
 })()) / count((function() use ($g) {
 	$res = [];
-	foreach ((is_string($g) ? str_split($g) : $g) as $x) {
-		$res[] = $x->l_discount;
+	foreach ((is_string($g->Items) ? str_split($g->Items) : $g->Items) as $x) {
+		$res[] = $x['l_discount'];
 	}
 	return $res;
-})()) : 0), "count_order" => (is_array($g) ? count($g) : strlen($g))];
+})()) : 0), "count_order" => (is_array($g->Items) ? count($g->Items) : strlen($g->Items))];
 	}
 	return $res;
 })();
@@ -106,7 +106,8 @@ function _group_by($src, $keyfn) {
     $order = [];
     foreach ($src as $it) {
         $key = $keyfn($it);
-        $ks = strval($key);
+        if (is_array($key)) { $key = (object)$key; }
+        $ks = is_object($key) ? json_encode($key) : strval($key);
         if (!isset($groups[$ks])) {
             $groups[$ks] = new _Group($key);
             $order[] = $ks;
---FILE---
@@ -12,5 +12,13 @@ function mochi_twoSum($nums, $target) {
 }
 
 $result = mochi_twoSum([2, 7, 11, 15], 9);
-echo $result[0], PHP_EOL;
-echo $result[1], PHP_EOL;
+_print($result[0]);
+_print($result[1]);
+
+function _print(...$args) {
+    $parts = [];
+    foreach ($args as $a) {
+        if (is_array($a) || is_object($a)) { $parts[] = json_encode($a); } else { $parts[] = strval($a); }
+    }
+    echo implode(' ', $parts), PHP_EOL;
+}
---FILE---
@@ -1,11 +1,19 @@
 <?php
 function mochi_test_values() {
 	global $xs;
-	if (!(($xs[0] == (-1)))) { throw new Exception('expect failed'); }
-	if (!(($xs[1] == 0))) { throw new Exception('expect failed'); }
-	if (!(($xs[2] == 1))) { throw new Exception('expect failed'); }
-	echo "done", PHP_EOL;
+	if (!(($xs[0] == (-1)))) { throw new Exception("expect failed: ($xs[0] == (-1))"); }
+	if (!(($xs[1] == 0))) { throw new Exception("expect failed: ($xs[1] == 0)"); }
+	if (!(($xs[2] == 1))) { throw new Exception("expect failed: ($xs[2] == 1)"); }
+	_print("done");
 }
 
 $xs = [(-1), 0, 1];
 mochi_test_values();
+
+function _print(...$args) {
+    $parts = [];
+    foreach ($args as $a) {
+        if (is_array($a) || is_object($a)) { $parts[] = json_encode($a); } else { $parts[] = strval($a); }
+    }
+    echo implode(' ', $parts), PHP_EOL;
+}
---FILE---
@@ -13,4 +13,12 @@ $m = ["x" => 1, "y" => 2];
 foreach ((is_string($m) ? str_split($m) : $m) as $_) {
 	$c = ((is_array($c) && is_array(1)) ? array_merge($c, 1) : ((is_string($c) || is_string(1)) ? ($c . 1) : ($c + 1)));
 }
-echo $c, PHP_EOL;
+_print($c);
+
+function _print(...$args) {
+    $parts = [];
+    foreach ($args as $a) {
+        if (is_array($a) || is_object($a)) { $parts[] = json_encode($a); } else { $parts[] = strval($a); }
+    }
+    echo implode(' ', $parts), PHP_EOL;
+}
---FILE---
@@ -1,7 +1,15 @@
 <?php
 $a = [1, 2, 3];
 $b = [3, 4];
-echo (is_array(array_values(array_unique(array_merge($a, $b), SORT_REGULAR))) ? count(array_values(array_unique(array_merge($a, $b), SORT_REGULAR))) : strlen(array_values(array_unique(array_merge($a, $b), SORT_REGULAR)))), PHP_EOL;
-echo (is_array(array_merge($a, $b)) ? count(array_merge($a, $b)) : strlen(array_merge($a, $b))), PHP_EOL;
-echo (is_array(array_values(array_diff($a, $b))) ? count(array_values(array_diff($a, $b))) : strlen(array_values(array_diff($a, $b)))), PHP_EOL;
-echo (is_array(array_values(array_intersect($a, $b))) ? count(array_values(array_intersect($a, $b))) : strlen(array_values(array_intersect($a, $b)))), PHP_EOL;
+_print((is_array(array_values(array_unique(array_merge($a, $b), SORT_REGULAR))) ? count(array_values(array_unique(array_merge($a, $b), SORT_REGULAR))) : strlen(array_values(array_unique(array_merge($a, $b), SORT_REGULAR)))));
+_print((is_array(array_merge($a, $b)) ? count(array_merge($a, $b)) : strlen(array_merge($a, $b))));
+_print((is_array(array_values(array_diff($a, $b))) ? count(array_values(array_diff($a, $b))) : strlen(array_values(array_diff($a, $b)))));
+_print((is_array(array_values(array_intersect($a, $b))) ? count(array_values(array_intersect($a, $b))) : strlen(array_values(array_intersect($a, $b)))));
+
+function _print(...$args) {
+    $parts = [];
+    foreach ($args as $a) {
+        if (is_array($a) || is_object($a)) { $parts[] = json_encode($a); } else { $parts[] = strval($a); }
+    }
+    echo implode(' ', $parts), PHP_EOL;
+}
---FILE---
@@ -12,15 +12,15 @@ class Person {
 
 function mochi_test_update_adult_status() {
 	global $people;
-	if (!(($people == [new Person(['name' => "Alice", 'age' => 17, 'status' => "minor"]), new Person(['name' => "Bob", 'age' => 26, 'status' => "adult"]), new Person(['name' => "Charlie", 'age' => 19, 'status' => "adult"]), new Person(['name' => "Diana", 'age' => 16, 'status' => "minor"])]))) { throw new Exception('expect failed'); }
+	if (!(($people == [new Person(['name' => "Alice", 'age' => 17, 'status' => "minor"]), new Person(['name' => "Bob", 'age' => 26, 'status' => "adult"]), new Person(['name' => "Charlie", 'age' => 19, 'status' => "adult"]), new Person(['name' => "Diana", 'age' => 16, 'status' => "minor"])]))) { throw new Exception("expect failed: ($people == [new Person(['name' => 'Alice', 'age' => 17, 'status' => 'minor']), new Person(['name' => 'Bob', 'age' => 26, 'status' => 'adult']), new Person(['name' => 'Charlie', 'age' => 19, 'status' => 'adult']), new Person(['name' => 'Diana', 'age' => 16, 'status' => 'minor'])])"); }
 	_print("done");
 }
 
 $people = [new Person(['name' => "Alice", 'age' => 17, 'status' => "minor"]), new Person(['name' => "Bob", 'age' => 25, 'status' => "unknown"]), new Person(['name' => "Charlie", 'age' => 18, 'status' => "unknown"]), new Person(['name' => "Diana", 'age' => 16, 'status' => "minor"])];
 for ($_i = 0; $_i < count($people); $_i++) {
 	$_item = $people[$_i];
-	$age = is_array($_item) ? ($_item['age'] ?? null) : $_item->age;
 	$status = is_array($_item) ? ($_item['status'] ?? null) : $_item->status;
+	$age = is_array($_item) ? ($_item['age'] ?? null) : $_item->age;
 	if (($age >= 18)) {
 		if (is_array($_item)) { $_item['status'] = "adult"; } else { $_item->status = "adult"; }
 		if (is_array($_item)) { $_item['age'] = ((is_array($age) && is_array(1)) ? array_merge($age, 1) : ((is_string($age) || is_string(1)) ? ($age . 1) : ($age + 1))); } else { $_item->age = ((is_array($age) && is_array(1)) ? array_merge($age, 1) : ((is_string($age) || is_string(1)) ? ($age . 1) : ($age + 1))); }
---FILE---
@@ -1,4 +1,12 @@
 <?php
 $x = 1;
 $x = 2;
-echo $x, PHP_EOL;
+_print($x);
+
+function _print(...$args) {
+    $parts = [];
+    foreach ($args as $a) {
+        if (is_array($a) || is_object($a)) { $parts[] = json_encode($a); } else { $parts[] = strval($a); }
+    }
+    echo implode(' ', $parts), PHP_EOL;
+}
---FILE---
@@ -1,6 +1,14 @@
 <?php
 $i = 0;
 while (($i < 3)) {
-	echo $i, PHP_EOL;
+	_print($i);
 	$i = ((is_array($i) && is_array(1)) ? array_merge($i, 1) : ((is_string($i) || is_string(1)) ? ($i . 1) : ($i + 1)));
 }
+
+function _print(...$args) {
+    $parts = [];
+    foreach ($args as $a) {
+        if (is_array($a) || is_object($a)) { $parts[] = json_encode($a); } else { $parts[] = strval($a); }
+    }
+    echo implode(' ', $parts), PHP_EOL;
+}
---FILE---
@@ -9,4 +9,12 @@ while ((is_array($set) ? (array_key_exists($i, $set) || in_array($i, $set, true)
 	$i = ((is_array($i) && is_array(1)) ? array_merge($i, 1) : ((is_string($i) || is_string(1)) ? ($i . 1) : ($i + 1)));
 	$count = ((is_array($count) && is_array(1)) ? array_merge($count, 1) : ((is_string($count) || is_string(1)) ? ($count . 1) : ($count + 1)));
 }
-echo $count, PHP_EOL;
+_print($count);
+
+function _print(...$args) {
+    $parts = [];
+    foreach ($args as $a) {
+        if (is_array($a) || is_object($a)) { $parts[] = json_encode($a); } else { $parts[] = strval($a); }
+    }
+    echo implode(' ', $parts), PHP_EOL;
+}
---FILE---
@@ -84,8 +84,8 @@ func Convert(src string) ([]byte, error) {
 
 func snippet(src string) string {
 	lines := strings.Split(src, "\n")
-	if len(lines) > 10 {
-		lines = lines[:10]
+	if len(lines) > 15 {
+		lines = lines[:15]
 	}
 	for i, l := range lines {
 		lines[i] = fmt.Sprintf("%3d: %s", i+1, l)
@@ -127,11 +127,11 @@ func formatError(path, src string, err error) error {
 
 func arrowSnippet(src string, line int) string {
 	lines := strings.Split(src, "\n")
-	start := line - 2
+	start := line - 3
 	if start < 0 {
 		start = 0
 	}
-	end := line + 1
+	end := line + 2
 	if end > len(lines) {
 		end = len(lines)
 	}

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Compiler now produces richer expect messages and the PHP tools expand snippets and outputs with helper printing and grouping changes, consistent with the summary.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Code introduces custom `_print` utilities, adjusts group handling, and tweaks error snippets exactly to improve PHP converter context and runtime expect diagnostics as claimed.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both views find the PHP converter and compiler modifications directly support clearer diagnostics and updated golden outputs per the PR description.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
