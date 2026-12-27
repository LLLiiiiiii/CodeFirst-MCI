# PR Annotation: 3238767869

## 📊 PR Metadata

- **PR ID:** 3238767869
- **PR Number:** #9276
- **Agent:** OpenAI Codex
- **Task Type:** Refactor
- **GitHub URL:** https://github.com/mochilang/mochi/pull/9276

## 📈 Code Change Statistics

- **Files Changed:** 103
  - Source files: 1
  - Test files: 101
  - Doc files: 1
  - Config files: 0
- **Lines:** +212 / -138 (total churn: 350)
- **File types:** .erl:100|.md:1|.go:1|.out:1

---

## 📝 PR Title

```
Improve Erlang map inference
```

## 📄 PR Description (Body)

```
## Summary
- refine type inference for struct casts and lists
- infer element types in loops
- regenerate Erlang machine outputs
- note update in Erlang TASKS

## Testing
- `go test -tags slow ./compiler/x/erlang -run TestCompilePrograms -count=1`

------
https://chatgpt.com/codex/tasks/task_e_6878b9bc2d888320b812e2f387dda14b
```

---

## 📁 Files Changed

compiler/x/erlang/TASKS.md|compiler/x/erlang/compiler.go|tests/machine/x/erlang/append_builtin.erl|tests/machine/x/erlang/avg_builtin.erl|tests/machine/x/erlang/basic_compare.erl|tests/machine/x/erlang/binary_precedence.erl|tests/machine/x/erlang/bool_chain.erl|tests/machine/x/erlang/break_continue.erl|tests/machine/x/erlang/cast_string_to_int.erl|tests/machine/x/erlang/cast_struct.erl|tests/machine/x/erlang/closure.erl|tests/machine/x/erlang/count_builtin.erl|tests/machine/x/erlang/cross_join.erl|tests/machine/x/erlang/cross_join_filter.erl|tests/machine/x/erlang/cross_join_triple.erl|tests/machine/x/erlang/dataset_sort_take_limit.erl|tests/machine/x/erlang/dataset_where_filter.erl|tests/machine/x/erlang/exists_builtin.erl|tests/machine/x/erlang/for_list_collection.erl|tests/machine/x/erlang/for_loop.erl|tests/machine/x/erlang/for_map_collection.erl|tests/machine/x/erlang/fun_call.erl|tests/machine/x/erlang/fun_expr_in_let.erl|tests/machine/x/erlang/fun_three_args.erl|tests/machine/x/erlang/go_auto.erl|tests/machine/x/erlang/group_by.erl|tests/machine/x/erlang/group_by_conditional_sum.erl|tests/machine/x/erlang/group_by_having.erl|tests/machine/x/erlang/group_by_join.erl|tests/machine/x/erlang/group_by_left_join.erl|tests/machine/x/erlang/group_by_multi_join.erl|tests/machine/x/erlang/group_by_multi_join_sort.erl|tests/machine/x/erlang/group_by_sort.erl|tests/machine/x/erlang/group_items_iteration.erl|tests/machine/x/erlang/if_else.erl|tests/machine/x/erlang/if_then_else.erl|tests/machine/x/erlang/if_then_else_nested.erl|tests/machine/x/erlang/in_operator.erl|tests/machine/x/erlang/in_operator_extended.erl|tests/machine/x/erlang/inner_join.erl|tests/machine/x/erlang/join_multi.erl|tests/machine/x/erlang/json_builtin.erl|tests/machine/x/erlang/left_join.erl|tests/machine/x/erlang/left_join_multi.erl|tests/machine/x/erlang/len_builtin.erl|tests/machine/x/erlang/len_map.erl|tests/machine/x/erlang/len_string.erl|tests/machine/x/erlang/let_and_print.erl|tests/machine/x/erlang/list_assign.erl|tests/machine/x/erlang/list_index.erl|tests/machine/x/erlang/list_nested_assign.erl|tests/machine/x/erlang/list_set_ops.erl|tests/machine/x/erlang/load_yaml.erl|tests/machine/x/erlang/map_assign.erl|tests/machine/x/erlang/map_in_operator.erl|tests/machine/x/erlang/map_index.erl|tests/machine/x/erlang/map_int_key.erl|tests/machine/x/erlang/map_literal_dynamic.erl|tests/machine/x/erlang/map_membership.erl|tests/machine/x/erlang/map_nested_assign.erl|tests/machine/x/erlang/match_expr.erl|tests/machine/x/erlang/match_full.erl|tests/machine/x/erlang/math_ops.erl|tests/machine/x/erlang/membership.erl|tests/machine/x/erlang/min_max_builtin.erl|tests/machine/x/erlang/nested_function.erl|tests/machine/x/erlang/order_by_map.erl|tests/machine/x/erlang/order_by_map.out|tests/machine/x/erlang/outer_join.erl|tests/machine/x/erlang/partial_application.erl|tests/machine/x/erlang/print_hello.erl|tests/machine/x/erlang/pure_fold.erl|tests/machine/x/erlang/pure_global_fold.erl|tests/machine/x/erlang/python_auto.erl|tests/machine/x/erlang/python_math.erl|tests/machine/x/erlang/query_sum_select.erl|tests/machine/x/erlang/record_assign.erl|tests/machine/x/erlang/right_join.erl|tests/machine/x/erlang/save_jsonl_stdout.erl|tests/machine/x/erlang/short_circuit.erl|tests/machine/x/erlang/slice.erl|tests/machine/x/erlang/sort_stable.erl|tests/machine/x/erlang/str_builtin.erl|tests/machine/x/erlang/string_compare.erl|tests/machine/x/erlang/string_concat.erl|tests/machine/x/erlang/string_contains.erl|tests/machine/x/erlang/string_in_operator.erl|tests/machine/x/erlang/string_index.erl|tests/machine/x/erlang/string_prefix_slice.erl|tests/machine/x/erlang/substring_builtin.erl|tests/machine/x/erlang/sum_builtin.erl|tests/machine/x/erlang/tail_recursion.erl|tests/machine/x/erlang/test_block.erl|tests/machine/x/erlang/tree_sum.erl|tests/machine/x/erlang/two-sum.erl|tests/machine/x/erlang/typed_let.erl|tests/machine/x/erlang/typed_var.erl|tests/machine/x/erlang/unary_neg.erl|tests/machine/x/erlang/update_stmt.erl|tests/machine/x/erlang/user_type_literal.erl|tests/machine/x/erlang/values_builtin.erl|tests/machine/x/erlang/var_assignment.erl|tests/machine/x/erlang/while_loop.erl

---

## 🔧 Code Patches (Full Diffs)

@@ -1,6 +1,7 @@
 # Erlang Compiler Tasks
 
 ## Recent updates
+- [2025-07-17 08:59] Improved type inference for struct casts and list iteration variables, eliminating more `mochi_get` calls. Regenerated machine outputs.
 - [2025-07-17 08:49] Used type inference to emit `maps:get` for known map fields,
   removing unnecessary `mochi_get` calls. Regenerated machine outputs.
 - [2025-07-17 07:14] Changed Erlang comment prefix to `%%` for generated
---FILE---
@@ -682,6 +682,28 @@ func collectMutations(sts []*parser.Statement, mutated map[string]bool) {
 }
 
 func (c *Compiler) compileFor(fr *parser.ForStmt) (string, error) {
+	elemType := listElemType(fr.Source)
+	if elemType == "" && fr.Source.Binary != nil {
+		u := fr.Source.Binary.Left
+		if u.Value != nil && u.Value.Target.Selector != nil {
+			t := c.types[u.Value.Target.Selector.Root]
+			if t == "list_map" {
+				elemType = "map"
+			}
+		}
+	}
+	prevType, ok := c.types[fr.Name]
+	if elemType != "" {
+		c.types[fr.Name] = elemType
+	}
+	defer func() {
+		if ok {
+			c.types[fr.Name] = prevType
+		} else {
+			delete(c.types, fr.Name)
+		}
+	}()
+
 	mutated := map[string]bool{}
 	collectMutations(fr.Body, mutated)
 
@@ -2057,6 +2079,41 @@ func (c *Compiler) smartGet(key, expr string) string {
 	return fmt.Sprintf("mochi_get(%s, %s)", key, expr)
 }
 
+func listElemType(e *parser.Expr) string {
+	t := inferExprTypeShallow(e)
+	if t == "list_map" {
+		return "map"
+	}
+	if e == nil || e.Binary == nil || len(e.Binary.Right) > 0 {
+		return ""
+	}
+	u := e.Binary.Left
+	if len(u.Ops) > 0 || u.Value == nil || len(u.Value.Ops) > 0 {
+		return ""
+	}
+	if l := u.Value.Target.List; l != nil && len(l.Elems) > 0 {
+		return inferExprTypeShallow(l.Elems[0])
+	}
+	return ""
+}
+
+func inferExprTypeShallow(e *parser.Expr) string {
+	switch {
+	case isStructCastExpr(e):
+		return "map"
+	case isMapLiteralExpr(e):
+		return "map"
+	case isListMapLiteralExpr(e):
+		return "list_map"
+	case isListLiteralExpr(e):
+		return "list"
+	case isStringLiteralExpr(e):
+		return "string"
+	default:
+		return ""
+	}
+}
+
 func isMapLiteralExpr(e *parser.Expr) bool {
 	if e == nil || e.Binary == nil || len(e.Binary.Right) > 0 {
 		return false
@@ -2065,7 +2122,7 @@ func isMapLiteralExpr(e *parser.Expr) bool {
 	if len(u.Ops) > 0 || u.Value == nil || len(u.Value.Ops) > 0 {
 		return false
 	}
-	return u.Value.Target.Map != nil
+	return u.Value.Target.Map != nil || u.Value.Target.Struct != nil
 }
 
 func isListLiteralExpr(e *parser.Expr) bool {
@@ -2091,6 +2148,47 @@ func isStringLiteralExpr(e *parser.Expr) bool {
 	return lit != nil && lit.Str != nil
 }
 
+func isStructCastExpr(e *parser.Expr) bool {
+	if e == nil || e.Binary == nil || len(e.Binary.Right) > 0 {
+		return false
+	}
+	u := e.Binary.Left
+	if len(u.Ops) > 0 || u.Value == nil {
+		return false
+	}
+	p := u.Value
+	if len(p.Ops) == 0 {
+		return false
+	}
+	op := p.Ops[len(p.Ops)-1]
+	if op.Cast == nil || op.Cast.Type == nil {
+		return false
+	}
+	t := op.Cast.Type
+	if t.Struct != nil {
+		return true
+	}
+	if t.Simple != nil {
+		name := *t.Simple
+		if name != "" && unicode.IsUpper(rune(name[0])) {
+			return true
+		}
+	}
+	return false
+}
+
+func isListMapLiteralExpr(e *parser.Expr) bool {
+	if !isListLiteralExpr(e) {
+		return false
+	}
+	u := e.Binary.Left
+	l := u.Value.Target.List
+	if len(l.Elems) == 0 {
+		return false
+	}
+	return isMapLiteralExpr(l.Elems[0]) || isStructCastExpr(l.Elems[0])
+}
+
 func isLiteralExpr(e *parser.Expr) bool {
 	if e == nil || e.Binary == nil || len(e.Binary.Right) > 0 {
 		return false
@@ -2161,16 +2259,7 @@ func typeNameFromRef(tr *parser.TypeRef) string {
 }
 
 func (c *Compiler) inferExprType(e *parser.Expr) string {
-	switch {
-	case isMapLiteralExpr(e):
-		return "map"
-	case isListLiteralExpr(e):
-		return "list"
-	case isStringLiteralExpr(e):
-		return "string"
-	default:
-		return ""
-	}
+	return inferExprTypeShallow(e)
 }
 
 func (c *Compiler) typeOfPrimary(p *parser.Primary) string {
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:11Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:09Z
 % append_builtin.erl - generated from append_builtin.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:12Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:10Z
 % avg_builtin.erl - generated from avg_builtin.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:12Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:10Z
 % basic_compare.erl - generated from basic_compare.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:12Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:11Z
 % binary_precedence.erl - generated from binary_precedence.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:13Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:12Z
 % bool_chain.erl - generated from bool_chain.mochi
 
 boom() ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:13Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:12Z
 % break_continue.erl - generated from break_continue.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:14Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:13Z
 % cast_string_to_int.erl - generated from cast_string_to_int.mochi
 
 main(_) ->
---FILE---
@@ -1,31 +1,15 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:14Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:13Z
 % cast_struct.erl - generated from cast_struct.mochi
 
 main(_) ->
     Todo = mochi_struct_cast(#{"title" => "hi"}),
-    io:format("~p~n", [mochi_get(title, Todo)]).
+    io:format("~p~n", [maps:get(title, Todo, undefined)]).
 
-mochi_get(K, M) ->
-    case maps:find(K, M) of
-        {ok, V} -> V;
-        error ->
-            Name = atom_to_list(K),
-            case string:tokens(Name, "_") of
-                [Pref|_] ->
-                    P = list_to_atom(Pref),
-                    case maps:find(P, M) of
-                        {ok, Sub} when is_map(Sub) -> maps:get(K, Sub, undefined);
-                        _ -> undefined
-                    end;
-                _ -> undefined
-            end
-        end.
-    
-    mochi_to_atom_key(K) when is_atom(K) -> K;
-    mochi_to_atom_key(K) when is_binary(K) -> list_to_atom(binary_to_list(K));
-    mochi_to_atom_key(K) when is_list(K) -> list_to_atom(K);
-    mochi_to_atom_key(K) -> K.
-    
-    mochi_struct_cast(M) ->
-        maps:from_list([{mochi_to_atom_key(K), V} || {K,V} <- maps:to_list(M)]).
+mochi_to_atom_key(K) when is_atom(K) -> K;
+mochi_to_atom_key(K) when is_binary(K) -> list_to_atom(binary_to_list(K));
+mochi_to_atom_key(K) when is_list(K) -> list_to_atom(K);
+mochi_to_atom_key(K) -> K.
+
+mochi_struct_cast(M) ->
+    maps:from_list([{mochi_to_atom_key(K), V} || {K,V} <- maps:to_list(M)]).
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:15Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:13Z
 % closure.erl - generated from closure.mochi
 
 makeAdder(N) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:15Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:14Z
 % count_builtin.erl - generated from count_builtin.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:16Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:15Z
 % cross_join.erl - generated from cross_join.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:16Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:15Z
 % cross_join_filter.erl - generated from cross_join_filter.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:17Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:16Z
 % cross_join_triple.erl - generated from cross_join_triple.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:17Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:16Z
 % dataset_sort_take_limit.erl - generated from dataset_sort_take_limit.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:17Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:17Z
 % dataset_where_filter.erl - generated from dataset_where_filter.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:18Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:17Z
 % exists_builtin.erl - generated from exists_builtin.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:18Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:18Z
 % for_list_collection.erl - generated from for_list_collection.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:19Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:18Z
 % for_loop.erl - generated from for_loop.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:19Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:18Z
 % for_map_collection.erl - generated from for_map_collection.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:19Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:19Z
 % fun_call.erl - generated from fun_call.mochi
 
 add(A, B) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:20Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:19Z
 % fun_expr_in_let.erl - generated from fun_expr_in_let.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:21Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:20Z
 % fun_three_args.erl - generated from fun_three_args.mochi
 
 sum3(A, B, C) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:21Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:21Z
 % go_auto.erl - generated from go_auto.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:22Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:21Z
 % group_by.erl - generated from group_by.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:22Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:22Z
 % group_by_conditional_sum.erl - generated from group_by_conditional_sum.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:23Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:23Z
 % group_by_having.erl - generated from group_by_having.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:23Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:23Z
 % group_by_join.erl - generated from group_by_join.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:23Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:23Z
 % group_by_left_join.erl - generated from group_by_left_join.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:24Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:24Z
 % group_by_multi_join.erl - generated from group_by_multi_join.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:24Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:24Z
 % group_by_multi_join_sort.erl - generated from group_by_multi_join_sort.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:25Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:25Z
 % group_by_sort.erl - generated from group_by_sort.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:25Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:25Z
 % group_items_iteration.erl - generated from group_items_iteration.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:26Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:26Z
 % if_else.erl - generated from if_else.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:26Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:27Z
 % if_then_else.erl - generated from if_then_else.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:27Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:27Z
 % if_then_else_nested.erl - generated from if_then_else_nested.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:27Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:28Z
 % in_operator.erl - generated from in_operator.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:27Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:28Z
 % in_operator_extended.erl - generated from in_operator_extended.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:28Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:29Z
 % inner_join.erl - generated from inner_join.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:28Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:29Z
 % join_multi.erl - generated from join_multi.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:29Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:30Z
 % json_builtin.erl - generated from json_builtin.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:29Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:30Z
 % left_join.erl - generated from left_join.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:30Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:31Z
 % left_join_multi.erl - generated from left_join_multi.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:30Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:31Z
 % len_builtin.erl - generated from len_builtin.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:30Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:32Z
 % len_map.erl - generated from len_map.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:31Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:33Z
 % len_string.erl - generated from len_string.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:31Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:33Z
 % let_and_print.erl - generated from let_and_print.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:32Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:34Z
 % list_assign.erl - generated from list_assign.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:32Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:34Z
 % list_index.erl - generated from list_index.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:33Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:35Z
 % list_nested_assign.erl - generated from list_nested_assign.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:33Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:35Z
 % list_set_ops.erl - generated from list_set_ops.mochi
 
 main(_) ->
---FILE---
@@ -1,9 +1,9 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:34Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:35Z
 % load_yaml.erl - generated from load_yaml.mochi
 
 main(_) ->
-    People = [#{"__name" => "Person", email => "alice@example.com", name => "Alice", age => 30}, #{"__name" => "Person", name => "Bob", age => 15, email => "bob@example.com"}, #{"__name" => "Person", age => 20, email => "charlie@example.com", name => "Charlie"}],
+    People = [#{"__name" => "Person", name => "Alice", age => 30, email => "alice@example.com"}, #{"__name" => "Person", name => "Bob", age => 15, email => "bob@example.com"}, #{"__name" => "Person", age => 20, email => "charlie@example.com", name => "Charlie"}],
     Adults = [#{name => mochi_get(name, P), email => mochi_get(email, P)} || P <- People, (mochi_get(age, P) >= 18)],
     lists:foreach(fun(A) -> io:format("~p ~p~n", [mochi_get(name, A), mochi_get(email, A)]) end, Adults).
 
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:34Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:36Z
 % map_assign.erl - generated from map_assign.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:35Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:36Z
 % map_in_operator.erl - generated from map_in_operator.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:35Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:37Z
 % map_index.erl - generated from map_index.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:35Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:38Z
 % map_int_key.erl - generated from map_int_key.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:36Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:39Z
 % map_literal_dynamic.erl - generated from map_literal_dynamic.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:36Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:39Z
 % map_membership.erl - generated from map_membership.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:37Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:39Z
 % map_nested_assign.erl - generated from map_nested_assign.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:37Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:40Z
 % match_expr.erl - generated from match_expr.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:38Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:40Z
 % match_full.erl - generated from match_full.mochi
 
 classify(N) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:38Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:41Z
 % math_ops.erl - generated from math_ops.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:38Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:41Z
 % membership.erl - generated from membership.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:39Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:42Z
 % min_max_builtin.erl - generated from min_max_builtin.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:39Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:42Z
 % nested_function.erl - generated from nested_function.mochi
 
 outer(X) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:40Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:43Z
 % order_by_map.erl - generated from order_by_map.mochi
 
 main(_) ->
---FILE---
@@ -1 +1 @@
-[#{b => 5,a => 0},#{b => 1,a => 1},#{b => 2,a => 1}]
\ No newline at end of file
+[#{a => 0,b => 5},#{a => 1,b => 1},#{a => 1,b => 2}]
\ No newline at end of file
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:40Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:44Z
 % outer_join.erl - generated from outer_join.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:41Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:44Z
 % partial_application.erl - generated from partial_application.mochi
 
 add(A, B) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:41Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:45Z
 % print_hello.erl - generated from print_hello.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:42Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:45Z
 % pure_fold.erl - generated from pure_fold.mochi
 
 triple(X) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:42Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:46Z
 % pure_global_fold.erl - generated from pure_global_fold.mochi
 
 inc(X) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:43Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:46Z
 % python_auto.erl - generated from python_auto.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:43Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:47Z
 % python_math.erl - generated from python_math.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:44Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:47Z
 % query_sum_select.erl - generated from query_sum_select.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:44Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:48Z
 % record_assign.erl - generated from record_assign.mochi
 
 inc(C) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:45Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:48Z
 % right_join.erl - generated from right_join.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:45Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:49Z
 % save_jsonl_stdout.erl - generated from save_jsonl_stdout.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:46Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:50Z
 % short_circuit.erl - generated from short_circuit.mochi
 
 boom(A, B) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:46Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:51Z
 % slice.erl - generated from slice.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:47Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:51Z
 % sort_stable.erl - generated from sort_stable.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:48Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:51Z
 % str_builtin.erl - generated from str_builtin.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:48Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:52Z
 % string_compare.erl - generated from string_compare.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:49Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:52Z
 % string_concat.erl - generated from string_concat.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:49Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:53Z
 % string_contains.erl - generated from string_contains.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:49Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:53Z
 % string_in_operator.erl - generated from string_in_operator.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:50Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:54Z
 % string_index.erl - generated from string_index.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:50Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:54Z
 % string_prefix_slice.erl - generated from string_prefix_slice.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:51Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:55Z
 % substring_builtin.erl - generated from substring_builtin.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:51Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:56Z
 % sum_builtin.erl - generated from sum_builtin.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:51Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:57Z
 % tail_recursion.erl - generated from tail_recursion.mochi
 
 sum_rec(N, Acc) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:52Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:57Z
 % test_block.erl - generated from test_block.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:52Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:57Z
 % tree_sum.erl - generated from tree_sum.mochi
 
 sum_tree(T) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:53Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:58Z
 % two-sum.erl - generated from two-sum.mochi
 
 twoSum(Nums, Target) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:54Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:58Z
 % typed_let.erl - generated from typed_let.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:54Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:59Z
 % typed_var.erl - generated from typed_var.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:55Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:58:59Z
 % unary_neg.erl - generated from unary_neg.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:55Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:59:00Z
 % update_stmt.erl - generated from update_stmt.mochi
 
 main(_) ->
---FILE---
@@ -1,10 +1,10 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:55Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:59:00Z
 % user_type_literal.erl - generated from user_type_literal.mochi
 
 main(_) ->
     Book = #{"__name" => "Book", title => "Go", author => #{"__name" => "Person", name => "Bob", age => 42}},
-    io:format("~p~n", [mochi_get(name, mochi_get(author, Book))]).
+    io:format("~p~n", [mochi_get(name, maps:get(author, Book, undefined))]).
 
 mochi_get(K, M) ->
     case maps:find(K, M) of
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:56Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:59:01Z
 % values_builtin.erl - generated from values_builtin.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:56Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:59:02Z
 % var_assignment.erl - generated from var_assignment.mochi
 
 main(_) ->
---FILE---
@@ -1,5 +1,5 @@
 #!/usr/bin/env escript
-%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:48:57Z
+%% Generated by Mochi compiler v0.10.27 on 2025-07-17T08:59:03Z
 % while_loop.erl - generated from while_loop.mochi
 
 main(_) ->

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR description accurately details type inference improvements for struct casts, lists, and loop variables, but the title focuses only on map inference while changes extend to broader type inference enhancements.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Code changes implement exactly what the description states: improved type inference for struct casts and lists, element type inference in loops, and regenerated outputs, with the title being a reasonable summary despite being slightly narrow.

---

### Consensus (after discussion)

**Consensus Label:** partial

**Consensus Notes:** While the implementation matches the description well, the title "Improve Erlang map inference" understates the scope which includes struct casts, list element types, and loop variable inference beyond just maps.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
