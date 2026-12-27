# PR Annotation: 3168743104

## 📊 PR Metadata

- **PR ID:** 3168743104
- **PR Number:** #2733
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/mochilang/mochi/pull/2733

## 📈 Code Change Statistics

- **Files Changed:** 70
  - Source files: 6
  - Test files: 64
  - Doc files: 0
  - Config files: 0
- **Lines:** +126 / -31 (total churn: 157)
- **File types:** .mochi:35|.golden:28|.err:4|.go:3

---

## 📝 PR Title

```
Add boolean ops to core/mochi
```

## 📄 PR Description (Body)

```
## Summary
- extend `core/mochi` parser with precedence rules for comparisons and logical operators
- update interpreter to evaluate comparison and logical operators
- update type checker for boolean results
- rename `tests/mochi_checker` -> `tests/mochi_typechecker`
- add boolean operator tests for parser, interpreter and typechecker
- reorganize self-hosted tests under `tests/mochi_in_mochi/`

## Testing
- `go test ./parser -update`
- `go test ./interpreter -update`
- `go test ./types -update`
- `go test ./...`


------
https://chatgpt.com/codex/tasks/task_e_6859759d96408320a98d39b0790a30d4
```

---

## 📁 Files Changed

core/mochi/interpreter/interpreter.mochi|core/mochi/parser/parser.mochi|core/mochi/types/check.mochi|interpreter/mochi_interpreter_test.go|parser/mochi_parser_test.go|tests/mochi_in_mochi/interpreter/errors/assign_unknown.err|tests/mochi_in_mochi/interpreter/errors/assign_unknown.mochi|tests/mochi_in_mochi/interpreter/errors/unknown.err|tests/mochi_in_mochi/interpreter/errors/unknown.mochi|tests/mochi_in_mochi/interpreter/valid/assign.golden|tests/mochi_in_mochi/interpreter/valid/assign.mochi|tests/mochi_in_mochi/interpreter/valid/boolean.golden|tests/mochi_in_mochi/interpreter/valid/boolean.mochi|tests/mochi_in_mochi/interpreter/valid/division.golden|tests/mochi_in_mochi/interpreter/valid/division.mochi|tests/mochi_in_mochi/interpreter/valid/fun_call.golden|tests/mochi_in_mochi/interpreter/valid/fun_call.mochi|tests/mochi_in_mochi/interpreter/valid/modulo.golden|tests/mochi_in_mochi/interpreter/valid/modulo.mochi|tests/mochi_in_mochi/interpreter/valid/negative.golden|tests/mochi_in_mochi/interpreter/valid/negative.mochi|tests/mochi_in_mochi/interpreter/valid/simple.golden|tests/mochi_in_mochi/interpreter/valid/simple.mochi|tests/mochi_in_mochi/interpreter/valid/unary.golden|tests/mochi_in_mochi/interpreter/valid/unary.mochi|tests/mochi_in_mochi/parser/assign.golden|tests/mochi_in_mochi/parser/assign.mochi|tests/mochi_in_mochi/parser/boolean.golden|tests/mochi_in_mochi/parser/boolean.mochi|tests/mochi_in_mochi/parser/division.golden|tests/mochi_in_mochi/parser/division.mochi|tests/mochi_in_mochi/parser/fun_call.golden|tests/mochi_in_mochi/parser/fun_call.mochi|tests/mochi_in_mochi/parser/math.golden|tests/mochi_in_mochi/parser/math.mochi|tests/mochi_in_mochi/parser/modulo.golden|tests/mochi_in_mochi/parser/modulo.mochi|tests/mochi_in_mochi/parser/multi.golden|tests/mochi_in_mochi/parser/multi.mochi|tests/mochi_in_mochi/parser/negative.golden|tests/mochi_in_mochi/parser/negative.mochi|tests/mochi_in_mochi/parser/parens.golden|tests/mochi_in_mochi/parser/parens.mochi|tests/mochi_in_mochi/parser/simple.golden|tests/mochi_in_mochi/parser/simple.mochi|tests/mochi_in_mochi/parser/unary.golden|tests/mochi_in_mochi/parser/unary.mochi|tests/mochi_in_mochi/parser/var.golden|tests/mochi_in_mochi/parser/var.mochi|tests/mochi_in_mochi/types/errors/assign_unknown.err|tests/mochi_in_mochi/types/errors/assign_unknown.mochi|tests/mochi_in_mochi/types/errors/unknown.err|tests/mochi_in_mochi/types/errors/unknown.mochi|tests/mochi_in_mochi/types/valid/assign.golden|tests/mochi_in_mochi/types/valid/assign.mochi|tests/mochi_in_mochi/types/valid/boolean.golden|tests/mochi_in_mochi/types/valid/boolean.mochi|tests/mochi_in_mochi/types/valid/division.golden|tests/mochi_in_mochi/types/valid/division.mochi|tests/mochi_in_mochi/types/valid/fun_call.golden|tests/mochi_in_mochi/types/valid/fun_call.mochi|tests/mochi_in_mochi/types/valid/modulo.golden|tests/mochi_in_mochi/types/valid/modulo.mochi|tests/mochi_in_mochi/types/valid/negative.golden|tests/mochi_in_mochi/types/valid/negative.mochi|tests/mochi_in_mochi/types/valid/simple.golden|tests/mochi_in_mochi/types/valid/simple.mochi|tests/mochi_in_mochi/types/valid/unary.golden|tests/mochi_in_mochi/types/valid/unary.mochi|types/mochi_typechecker_test.go

---

## 🔧 Code Patches (Full Diffs)

@@ -7,12 +7,12 @@ import "core/mochi/parser/parser.mochi" as mp
 // % with variable declarations.
 
 type EvalResult {
-  val: int
+  val: any
   errs: list<string>
 }
 
 type ProgResult {
-  env: map<string,int>
+  env: map<string,any>
   errs: list<string>
 }
 
@@ -49,7 +49,7 @@ fun parseInt(str: string): int {
   return n
 }
 
-fun evalExpr(node: any, env: map<string,int>, funcs: map<string,FunDef>): EvalResult {
+fun evalExpr(node: any, env: map<string,any>, funcs: map<string,FunDef>): EvalResult {
   if node.kind == "int" {
     return EvalResult{ val: parseInt(node.value), errs: [] }
   }
@@ -64,6 +64,7 @@ fun evalExpr(node: any, env: map<string,int>, funcs: map<string,FunDef>): EvalRe
     let inner = evalExpr(node.children[0], env, funcs)
     var val = inner.val
     if op == "neg" { val = -val }
+    else if op == "not" { val = !inner.val }
     else { return EvalResult{ val: val, errs: inner.errs + ["unsupported unary: " + op] } }
     return EvalResult{ val: val, errs: inner.errs }
   }
@@ -72,19 +73,27 @@ fun evalExpr(node: any, env: map<string,int>, funcs: map<string,FunDef>): EvalRe
     let l = evalExpr(node.children[0], env, funcs)
     let r = evalExpr(node.children[1], env, funcs)
     var errs = l.errs + r.errs
-    var v = 0
+    var v: any = 0
     if op == "+" { v = l.val + r.val }
     else if op == "-" { v = l.val - r.val }
     else if op == "*" { v = l.val * r.val }
     else if op == "/" { v = l.val / r.val }
     else if op == "%" { v = l.val % r.val }
+    else if op == "==" { v = l.val == r.val }
+    else if op == "!=" { v = l.val != r.val }
+    else if op == "<" { v = l.val < r.val }
+    else if op == "<=" { v = l.val <= r.val }
+    else if op == ">" { v = l.val > r.val }
+    else if op == ">=" { v = l.val >= r.val }
+    else if op == "&&" { v = l.val && r.val }
+    else if op == "||" { v = l.val || r.val }
     else { errs = errs + ["unsupported operator: " + op] }
     return EvalResult{ val: v, errs: errs }
   }
   if node.kind == "call" {
     if node.value in funcs {
       let fn = funcs[node.value]
-      var local: map<string,int> = {}
+      var local: map<string,any> = {}
       var i = 0
       var errs: list<string> = []
       while i < count(fn.params) {
@@ -101,7 +110,7 @@ fun evalExpr(node: any, env: map<string,int>, funcs: map<string,FunDef>): EvalRe
   return EvalResult{ val: 0, errs: ["unsupported expr: " + node.kind] }
 }
 
-fun runBlock(stmts: list<any>, env: map<string,int>, funcs: map<string,FunDef>): EvalResult {
+fun runBlock(stmts: list<any>, env: map<string,any>, funcs: map<string,FunDef>): EvalResult {
   var local = env
   var errs: list<string> = []
   var ret = 0
@@ -123,7 +132,7 @@ fun runBlock(stmts: list<any>, env: map<string,int>, funcs: map<string,FunDef>):
 }
 
 fun runProg(node: any): ProgResult {
-  var env: map<string,int> = {}
+  var env: map<string,any> = {}
   var funcs: map<string,FunDef> = {}
   var errs: list<string> = []
   for stmt in node.children {
@@ -176,7 +185,7 @@ fun sortStrings(xs: list<string>): list<string> {
   return res
 }
 
-fun mapKeys(m: map<string,int>): list<string> {
+fun mapKeys(m: map<string,any>): list<string> {
   var ks: list<string> = []
   for k in m {
     ks = ks + [k]
---FILE---
@@ -89,7 +89,7 @@ fun tokenize(src: string): list<Token> {
       var j = i
       while j < len(src) && isAlphaNum(src[j]) { j = j + 1 }
       let ident = src[i:j]
-  if ident == "let" || ident == "var" || ident == "fun" || ident == "return" {
+      if ident == "let" || ident == "var" || ident == "fun" || ident == "return" {
         toks = toks + [Token { kind: "kw", value: ident }]
       } else {
         toks = toks + [Token { kind: "ident", value: ident }]
@@ -104,6 +104,26 @@ fun tokenize(src: string): list<Token> {
       i = j
       continue
     }
+    if ch == "&" && i + 1 < len(src) && src[i+1] == "&" {
+      toks = toks + [Token { kind: "&&", value: "&&" }]
+      i = i + 2
+      continue
+    }
+    if ch == "|" && i + 1 < len(src) && src[i+1] == "|" {
+      toks = toks + [Token { kind: "||", value: "||" }]
+      i = i + 2
+      continue
+    }
+    if (ch == "=" || ch == "!" || ch == "<" || ch == ">") && i + 1 < len(src) && src[i+1] == "=" {
+      toks = toks + [Token { kind: str(ch) + "=", value: str(ch) + "=" }]
+      i = i + 2
+      continue
+    }
+    if ch == "!" || ch == "<" || ch == ">" {
+      toks = toks + [Token { kind: str(ch), value: str(ch) }]
+      i = i + 1
+      continue
+    }
     if ch == "+" || ch == "-" || ch == "*" || ch == "/" || ch == "%" || ch == "=" || ch == "(" || ch == ")" || ch == "," || ch == "{" || ch == "}" {
       toks = toks + [Token { kind: str(ch), value: str(ch) }]
       i = i + 1
@@ -120,16 +140,10 @@ fun tokenize(src: string): list<Token> {
 fun parseTokens(toks: list<Token>): Node {
   var idx = 0
 
-  fun parseFactor(): Node {
+  fun parsePrimary(): Node {
     let tok = toks[idx]
     idx = idx + 1
-    if tok.kind == "-" {
-      let expr = parseFactor()
-      return newNode("unary", "neg", [expr])
-    }
-    if tok.kind == "int" {
-      return newNode("int", tok.value, [])
-    }
+    if tok.kind == "int" { return newNode("int", tok.value, []) }
     if tok.kind == "(" {
       let expr = parseExpr()
       idx = idx + 1 // skip ')'
@@ -159,19 +173,31 @@ fun parseTokens(toks: list<Token>): Node {
     return newNode("ident", tok.value, [])
   }
 
+  fun parseUnary(): Node {
+    let tok = toks[idx]
+    if tok.kind == "-" || tok.kind == "!" {
+      idx = idx + 1
+      let expr = parseUnary()
+      var op = "neg"
+      if tok.kind == "!" { op = "not" }
+      return newNode("unary", op, [expr])
+    }
+    return parsePrimary()
+  }
+
   fun parseTerm(): Node {
-    var left = parseFactor()
+    var left = parseUnary()
     while idx < count(toks) {
       let tk = toks[idx]
       if tk.kind != "*" && tk.kind != "/" && tk.kind != "%" { break }
       idx = idx + 1
-      let right = parseFactor()
+      let right = parseUnary()
       left = newNode("binary", tk.value, [left, right])
     }
     return left
   }
 
-  fun parseExpr(): Node {
+  fun parseAdd(): Node {
     var left = parseTerm()
     while idx < count(toks) {
       let tk = toks[idx]
@@ -183,6 +209,42 @@ fun parseTokens(toks: list<Token>): Node {
     return left
   }
 
+  fun parseCompare(): Node {
+    var left = parseAdd()
+    while idx < count(toks) {
+      let tk = toks[idx]
+      if tk.kind != "==" && tk.kind != "!=" && tk.kind != "<" && tk.kind != "<=" && tk.kind != ">" && tk.kind != ">=" { break }
+      idx = idx + 1
+      let right = parseAdd()
+      left = newNode("binary", tk.value, [left, right])
+    }
+    return left
+  }
+
+  fun parseAnd(): Node {
+    var left = parseCompare()
+    while idx < count(toks) {
+      let tk = toks[idx]
+      if tk.kind != "&&" { break }
+      idx = idx + 1
+      let right = parseCompare()
+      left = newNode("binary", tk.value, [left, right])
+    }
+    return left
+  }
+
+  fun parseExpr(): Node {
+    var left = parseAnd()
+    while idx < count(toks) {
+      let tk = toks[idx]
+      if tk.kind != "||" { break }
+      idx = idx + 1
+      let right = parseAnd()
+      left = newNode("binary", tk.value, [left, right])
+    }
+    return left
+  }
+
   fun parseLet(): Node {
     let kw = toks[idx]
     idx = idx + 1 // skip 'let' or 'var'
---FILE---
@@ -13,8 +13,8 @@ type FunInfo {
 }
 
 // Simple type checker for the toy AST used by parser.mochi.
-// It supports integers, unary negation and the operators +, -, *, /, % with
-// variable declarations.
+// It supports integers, booleans, unary negation/! and the operators +, -, *, /, %,
+// comparison and logical operators with variable declarations.
 
 fun exprType(node: any, env: map<string,string>, funcs: map<string,FunInfo>): Result {
   if node.kind == "int" {
@@ -29,8 +29,10 @@ fun exprType(node: any, env: map<string,string>, funcs: map<string,FunInfo>): Re
   }
   if node.kind == "unary" {
     let res = exprType(node.children[0], env, funcs)
-    if res.typ == "int" {
-      return Result{ typ: "int", errs: res.errs }
+    if node.value == "neg" {
+      if res.typ == "int" { return Result{ typ: "int", errs: res.errs } }
+    } else if node.value == "not" {
+      if res.typ == "bool" { return Result{ typ: "bool", errs: res.errs } }
     }
     return Result{ typ: "any", errs: res.errs + ["type mismatch around unary " + node.value] }
   }
@@ -39,8 +41,14 @@ fun exprType(node: any, env: map<string,string>, funcs: map<string,FunInfo>): Re
     let resL = exprType(node.children[0], env, funcs)
     let resR = exprType(node.children[1], env, funcs)
     var errs = resL.errs + resR.errs
-    if resL.typ == "int" && resR.typ == "int" {
-      return Result{ typ: "int", errs: errs }
+    if op == "+" || op == "-" || op == "*" || op == "/" || op == "%" {
+      if resL.typ == "int" && resR.typ == "int" { return Result{ typ: "int", errs: errs } }
+    } else if op == "==" || op == "!=" {
+      if resL.typ == resR.typ { return Result{ typ: "bool", errs: errs } }
+    } else if op == "<" || op == "<=" || op == ">" || op == ">=" {
+      if resL.typ == "int" && resR.typ == "int" { return Result{ typ: "bool", errs: errs } }
+    } else if op == "&&" || op == "||" {
+      if resL.typ == "bool" && resR.typ == "bool" { return Result{ typ: "bool", errs: errs } }
     }
     errs = errs + ["type mismatch around operator " + op]
     return Result{ typ: "any", errs: errs }
---FILE---
@@ -36,13 +36,13 @@ func runPureInterpreter(src string) ([]byte, error) {
 }
 
 func TestPureInterpreterValid(t *testing.T) {
-	golden.Run(t, "tests/mochi_interpreter/valid", ".mochi", ".golden", func(src string) ([]byte, error) {
+	golden.Run(t, "tests/mochi_in_mochi/interpreter/valid", ".mochi", ".golden", func(src string) ([]byte, error) {
 		return runPureInterpreter(src)
 	})
 }
 
 func TestPureInterpreterErrors(t *testing.T) {
-	golden.Run(t, "tests/mochi_interpreter/errors", ".mochi", ".err", func(src string) ([]byte, error) {
+	golden.Run(t, "tests/mochi_in_mochi/interpreter/errors", ".mochi", ".err", func(src string) ([]byte, error) {
 		return runPureInterpreter(src)
 	})
 }
---FILE---
@@ -39,7 +39,7 @@ func runMochiParser(src string) ([]byte, error) {
 }
 
 func TestMochiParser(t *testing.T) {
-	golden.Run(t, "tests/mochi_parser", ".mochi", ".golden", func(src string) ([]byte, error) {
+	golden.Run(t, "tests/mochi_in_mochi/parser", ".mochi", ".golden", func(src string) ([]byte, error) {
 		return runMochiParser(src)
 	})
 }
---FILE---
@@ -0,0 +1 @@
+x = true
---FILE---
@@ -0,0 +1 @@
+let x = 1 < 2 && 3 >= 3 || 4 != 5
---FILE---
@@ -0,0 +1,11 @@
+(program
+  (let x
+    (binary ||
+      (binary &&
+        (binary < (int 1) (int 2))
+        (binary >= (int 3) (int 3))
+      )
+      (binary != (int 4) (int 5))
+    )
+  )
+)
---FILE---
@@ -0,0 +1 @@
+let x = 1 < 2 && 3 >= 3 || 4 != 5
---FILE---
@@ -0,0 +1 @@
+let x = 1 < 2 && 3 >= 3 || 4 != 5
---FILE---
@@ -0,0 +1 @@
+✅ Type Check Passed
---FILE---
@@ -36,13 +36,13 @@ func runMochiCheck(src string) ([]byte, error) {
 }
 
 func TestMochiTypeCheckerValid(t *testing.T) {
-	golden.Run(t, "tests/mochi_checker/valid", ".mochi", ".golden", func(src string) ([]byte, error) {
+	golden.Run(t, "tests/mochi_in_mochi/types/valid", ".mochi", ".golden", func(src string) ([]byte, error) {
 		return runMochiCheck(src)
 	})
 }
 
 func TestMochiTypeCheckerErrors(t *testing.T) {
-	golden.Run(t, "tests/mochi_checker/errors", ".mochi", ".err", func(src string) ([]byte, error) {
+	golden.Run(t, "tests/mochi_in_mochi/types/errors", ".mochi", ".err", func(src string) ([]byte, error) {
 		return runMochiCheck(src)
 	})
 }

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Parser, interpreter, and typechecker changes plus new tests all implement the described boolean operators and test reorganization.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Code adds unary not, comparison and logical ops, updates types and moves tests exactly as outlined in the summary.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotations see full correspondence between the feature description and implemented boolean operation support.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
