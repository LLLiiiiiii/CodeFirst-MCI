# PR Annotation: 3202736891

## 📊 PR Metadata

- **PR ID:** 3202736891
- **PR Number:** #5058
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/mochilang/mochi/pull/5058

## 📈 Code Change Statistics

- **Files Changed:** 2
  - Source files: 2
  - Test files: 0
  - Doc files: 0
  - Config files: 0
- **Lines:** +114 / -2 (total churn: 116)
- **File types:** .go:2

---

## 📝 PR Title

```
Inline python helper ops
```

## 📄 PR Description (Body)

```
## Summary
- add `isNumeric` helper
- inline operations in the Python backend when types are known

## Testing
- `go test ./... --vet=off`

------
https://chatgpt.com/codex/tasks/task_e_6867d2d2783c8320854504a9f536b715
```

---

## 📁 Files Changed

compile/py/compiler.go|compile/py/helpers.go

---

## 🔧 Code Patches (Full Diffs)

@@ -749,28 +749,96 @@ func (c *Compiler) compileCallExpr(call *parser.CallExpr) (string, error) {
 	case "input":
 		return "input()", nil
 	case "count":
+               if len(args) == 1 {
+                       t := c.inferExprType(call.Args[0])
+                       switch t.(type) {
+                       case types.ListType:
+                               return fmt.Sprintf("len(%s)", args[0]), nil
+                       case types.GroupType:
+                               return fmt.Sprintf("len(%s.Items)", args[0]), nil
+                       case types.MapType, types.StringType:
+                               return fmt.Sprintf("len(%s)", args[0]), nil
+                       }
+		}
 		c.use("_count")
 		return fmt.Sprintf("_count(%s)", argStr), nil
 	case "exists":
+               if len(args) == 1 {
+                       t := c.inferExprType(call.Args[0])
+                       switch t.(type) {
+                       case types.ListType:
+                               return fmt.Sprintf("(len(%s) > 0)", args[0]), nil
+                       case types.GroupType:
+                               return fmt.Sprintf("(len(%s.Items) > 0)", args[0]), nil
+                       case types.MapType, types.StringType:
+                               return fmt.Sprintf("(len(%s) > 0)", args[0]), nil
+                       }
+		}
 		c.use("_exists")
 		return fmt.Sprintf("_exists(%s)", argStr), nil
 	case "avg":
+		if len(args) == 1 {
+			t := c.inferExprType(call.Args[0])
+			switch tt := t.(type) {
+			case types.ListType:
+				if isNumeric(tt.Elem) {
+					return fmt.Sprintf("(sum(%s)/len(%s) if %s else 0)", args[0], args[0], args[0]), nil
+				}
+			case types.GroupType:
+				if isNumeric(tt.Elem) {
+					return fmt.Sprintf("(sum(%s.Items)/len(%s.Items) if %s.Items else 0)", args[0], args[0], args[0]), nil
+				}
+			}
+		}
 		c.use("_avg")
 		return fmt.Sprintf("_avg(%s)", argStr), nil
 	case "sum":
 		if len(args) == 1 {
+			t := c.inferExprType(call.Args[0])
+			switch tt := t.(type) {
+			case types.ListType:
+				if isNumeric(tt.Elem) {
+					return fmt.Sprintf("sum(%s)", args[0]), nil
+				}
+			case types.GroupType:
+				if isNumeric(tt.Elem) {
+					return fmt.Sprintf("sum(%s.Items)", args[0]), nil
+				}
+			}
 			c.use("_sum")
 			return fmt.Sprintf("_sum(%s)", args[0]), nil
 		}
 		return fmt.Sprintf("sum(%s)", argStr), nil
 	case "min":
 		if len(args) == 1 {
+			t := c.inferExprType(call.Args[0])
+			switch tt := t.(type) {
+			case types.ListType:
+				if isNumeric(tt.Elem) {
+					return fmt.Sprintf("(min([it for it in %s if it is not None]) if %s else 0)", args[0], args[0]), nil
+				}
+			case types.GroupType:
+				if isNumeric(tt.Elem) {
+					return fmt.Sprintf("(min([it for it in %s.Items if it is not None]) if %s.Items else 0)", args[0], args[0]), nil
+				}
+			}
 			c.use("_min")
 			return fmt.Sprintf("_min(%s)", args[0]), nil
 		}
 		return fmt.Sprintf("min(%s)", argStr), nil
 	case "max":
 		if len(args) == 1 {
+			t := c.inferExprType(call.Args[0])
+			switch tt := t.(type) {
+			case types.ListType:
+				if isNumeric(tt.Elem) {
+					return fmt.Sprintf("(max([it for it in %s if it is not None]) if %s else 0)", args[0], args[0]), nil
+				}
+			case types.GroupType:
+				if isNumeric(tt.Elem) {
+					return fmt.Sprintf("(max([it for it in %s.Items if it is not None]) if %s.Items else 0)", args[0], args[0]), nil
+				}
+			}
 			c.use("_max")
 			return fmt.Sprintf("_max(%s)", args[0]), nil
 		}
@@ -789,28 +857,56 @@ func (c *Compiler) compileCallExpr(call *parser.CallExpr) (string, error) {
 		if len(args) == 0 {
 			return "[]", nil
 		}
+		allLists := true
+		for _, a := range call.Args {
+			if _, ok := c.inferExprType(a).(types.ListType); !ok {
+				allLists = false
+				break
+			}
+		}
 		expr := args[0]
 		for _, a := range args[1:] {
-			c.use("_union_all")
-			expr = fmt.Sprintf("_union_all(%s, %s)", expr, a)
+			if allLists {
+				expr = fmt.Sprintf("%s + %s", expr, a)
+			} else {
+				c.use("_union_all")
+				expr = fmt.Sprintf("_union_all(%s, %s)", expr, a)
+			}
 		}
 		return expr, nil
 	case "substr", "substring":
 		if len(args) != 3 {
 			return "", fmt.Errorf("substr expects 3 args")
 		}
+		t := c.inferExprType(call.Args[0])
+		if _, ok := t.(types.StringType); ok {
+			return fmt.Sprintf("%s[%s:%s]", args[0], args[1], args[2]), nil
+		}
+		if _, ok := t.(types.ListType); ok {
+			return fmt.Sprintf("%s[%s:%s]", args[0], args[1], args[2]), nil
+		}
 		c.use("_slice")
 		return fmt.Sprintf("_slice(%s, %s, %s)", args[0], args[1], args[2]), nil
 	case "reverse":
 		if len(args) != 1 {
 			return "", fmt.Errorf("reverse expects 1 arg")
 		}
+		t := c.inferExprType(call.Args[0])
+		switch t.(type) {
+		case types.ListType:
+			return fmt.Sprintf("list(reversed(%s))", args[0]), nil
+		case types.StringType:
+			return fmt.Sprintf("%s[::-1]", args[0]), nil
+		}
 		c.use("_reverse")
 		return fmt.Sprintf("_reverse(%s)", args[0]), nil
 	case "append":
 		if len(args) != 2 {
 			return "", fmt.Errorf("append expects 2 args")
 		}
+		if _, ok := c.inferExprType(call.Args[0]).(types.ListType); ok {
+			return fmt.Sprintf("%s + [%s]", args[0], args[1]), nil
+		}
 		c.use("_append")
 		return fmt.Sprintf("_append(%s, %s)", args[0], args[1]), nil
 	case "strings.ToUpper":
@@ -827,12 +923,24 @@ func (c *Compiler) compileCallExpr(call *parser.CallExpr) (string, error) {
 		if len(args) != 2 {
 			return "", fmt.Errorf("contains expects 2 args")
 		}
+		t := c.inferExprType(call.Args[0])
+		switch t.(type) {
+		case types.ListType:
+			return fmt.Sprintf("(%s in %s)", args[1], args[0]), nil
+		case types.StringType:
+			return fmt.Sprintf("(str(%s) in %s)", args[1], args[0]), nil
+		case types.MapType:
+			return fmt.Sprintf("(str(%s) in %s)", args[1], args[0]), nil
+		}
 		c.use("_contains")
 		return fmt.Sprintf("_contains(%s, %s)", args[0], args[1]), nil
 	case "values":
 		if len(args) != 1 {
 			return "", fmt.Errorf("values expects 1 arg")
 		}
+		if _, ok := c.inferExprType(call.Args[0]).(types.MapType); ok {
+			return fmt.Sprintf("list(%s.values())", args[0]), nil
+		}
 		c.use("_values")
 		return fmt.Sprintf("_values(%s)", args[0]), nil
 	case "eval":
---FILE---
@@ -145,6 +145,10 @@ func isFloat(t types.Type) bool {
 	return ok
 }
 
+func isNumeric(t types.Type) bool {
+	return isInt(t) || isFloat(t)
+}
+
 func isBool(t types.Type) bool {
 	_, ok := t.(types.BoolType)
 	return ok

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The PR description accurately states both changes: adding the `isNumeric` helper function and inlining operations when types are known, which matches the extensive code changes that add type inference checks to inline Python operations.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The code implements exactly what the description claims: adds `isNumeric` helper and inlines operations for multiple functions (count, exists, avg, sum, min, max, etc.) when types can be inferred, replacing helper function calls with direct Python operations.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR message accurately describes the implementation, with the code adding the `isNumeric` helper and implementing type-based inlining for numerous operations as described.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
