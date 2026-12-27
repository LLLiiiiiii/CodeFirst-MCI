# PR Annotation: 3235857607

## 📊 PR Metadata

- **PR ID:** 3235857607
- **PR Number:** #8911
- **Agent:** OpenAI Codex
- **Task Type:** Bug Fix
- **GitHub URL:** https://github.com/mochilang/mochi/pull/8911

## 📈 Code Change Statistics

- **Files Changed:** 64
  - Source files: 1
  - Test files: 62
  - Doc files: 1
  - Config files: 0
- **Lines:** +164 / -137 (total churn: 301)
- **File types:** .rb:55|.error:7|.go:1|.md:1

---

## 📝 PR Title

```
Run partial rosetta ruby tests
```

## 📄 PR Description (Body)

```
## Summary
- avoid panics in the Ruby compiler by checking for nil expressions
- regenerate some Rosetta Code Ruby outputs
- document latest work in TASKS

## Testing
- `go test ./tools/rosetta -run TestMochiToRuby/100-doors -tags=slow -count=1 -v`
- `go test ./tools/rosetta -run TestMochiToRuby -tags=slow -count=1 -v` *(fails: signal interrupt)*

------
https://chatgpt.com/codex/tasks/task_e_687795c8d2d88320b2f13e930b534e02
```

---

## 📁 Files Changed

compiler/x/rb/TASKS.md|compiler/x/rb/compiler.go|tests/rosetta/out/Ruby/100-doors-2.rb|tests/rosetta/out/Ruby/100-doors-3.rb|tests/rosetta/out/Ruby/100-doors.rb|tests/rosetta/out/Ruby/15-puzzle-solver.error|tests/rosetta/out/Ruby/15-puzzle-solver.rb|tests/rosetta/out/Ruby/4-rings-or-4-squares-puzzle.rb|tests/rosetta/out/Ruby/9-billion-names-of-god-the-integer.rb|tests/rosetta/out/Ruby/99-bottles-of-beer-2.error|tests/rosetta/out/Ruby/99-bottles-of-beer.rb|tests/rosetta/out/Ruby/abbreviations-automatic.rb|tests/rosetta/out/Ruby/abbreviations-easy.rb|tests/rosetta/out/Ruby/abbreviations-simple.rb|tests/rosetta/out/Ruby/abc-problem.rb|tests/rosetta/out/Ruby/abelian-sandpile-model-identity.rb|tests/rosetta/out/Ruby/abelian-sandpile-model.rb|tests/rosetta/out/Ruby/abstract-type.rb|tests/rosetta/out/Ruby/abundant-deficient-and-perfect-number-classifications.rb|tests/rosetta/out/Ruby/abundant-odd-numbers.error|tests/rosetta/out/Ruby/accumulator-factory.rb|tests/rosetta/out/Ruby/achilles-numbers.rb|tests/rosetta/out/Ruby/ackermann-function-2.rb|tests/rosetta/out/Ruby/ackermann-function-3.error|tests/rosetta/out/Ruby/ackermann-function.rb|tests/rosetta/out/Ruby/active-directory-connect.rb|tests/rosetta/out/Ruby/active-directory-search-for-a-user.rb|tests/rosetta/out/Ruby/active-object.rb|tests/rosetta/out/Ruby/additive-primes.rb|tests/rosetta/out/Ruby/address-of-a-variable.rb|tests/rosetta/out/Ruby/aks-test-for-primes.rb|tests/rosetta/out/Ruby/algebraic-data-types.rb|tests/rosetta/out/Ruby/align-columns.rb|tests/rosetta/out/Ruby/aliquot-sequence-classifications.rb|tests/rosetta/out/Ruby/almost-prime.rb|tests/rosetta/out/Ruby/amb.rb|tests/rosetta/out/Ruby/amicable-pairs.rb|tests/rosetta/out/Ruby/anagrams-deranged-anagrams.rb|tests/rosetta/out/Ruby/anagrams.rb|tests/rosetta/out/Ruby/angle-difference-between-two-bearings-1.rb|tests/rosetta/out/Ruby/angle-difference-between-two-bearings-2.rb|tests/rosetta/out/Ruby/angles-geometric-normalization-and-conversion.rb|tests/rosetta/out/Ruby/animate-a-pendulum.rb|tests/rosetta/out/Ruby/animation.rb|tests/rosetta/out/Ruby/anonymous-recursion-1.rb|tests/rosetta/out/Ruby/anonymous-recursion-2.rb|tests/rosetta/out/Ruby/anonymous-recursion.rb|tests/rosetta/out/Ruby/anti-primes.error|tests/rosetta/out/Ruby/append-a-record-to-the-end-of-a-text-file.rb|tests/rosetta/out/Ruby/apply-a-callback-to-an-array-1.rb|tests/rosetta/out/Ruby/apply-a-callback-to-an-array-2.rb|tests/rosetta/out/Ruby/apply-a-digital-filter-direct-form-ii-transposed-.rb|tests/rosetta/out/Ruby/approximate-equality.rb|tests/rosetta/out/Ruby/arbitrary-precision-integers-included-.error|tests/rosetta/out/Ruby/archimedean-spiral.rb|tests/rosetta/out/Ruby/arena-storage-pool.rb|tests/rosetta/out/Ruby/arithmetic-complex.error|tests/rosetta/out/Ruby/arithmetic-complex.rb|tests/rosetta/out/Ruby/arithmetic-derivative.rb|tests/rosetta/out/Ruby/arithmetic-geometric-mean-calculate-pi.rb|tests/rosetta/out/Ruby/arithmetic-geometric-mean.rb|tests/rosetta/out/Ruby/arithmetic-integer-1.rb|tests/rosetta/out/Ruby/arithmetic-integer-2.rb|tests/rosetta/out/Ruby/arithmetic-numbers.rb

---

## 🔧 Code Patches (Full Diffs)

@@ -5,6 +5,8 @@
 - Recompiled all `tests/vm/valid` programs with the new header.
 - Verified `tpc-h/q1.mochi` compiles and runs successfully.
 - Verified `tpc-h/q2.mochi` and `tpc-h/q3.mochi` compile and run successfully.
+- 2025-07-16 12:23 - Added nil checks in expression compilation to avoid
+  panics during Rosetta runs and regenerated outputs.
 
 ## Progress (2025-07-15 04:48)
 - Recompiled `tpc-h` queries `q4`-`q22` using the updated compiler.
---FILE---
@@ -1428,7 +1428,12 @@ func (c *Compiler) compileQueryExpr(q *parser.QueryExpr) (string, error) {
 }
 
 // --- Expressions ---
-func (c *Compiler) compileExpr(e *parser.Expr) (string, error) { return c.compileBinaryExpr(e.Binary) }
+func (c *Compiler) compileExpr(e *parser.Expr) (string, error) {
+	if e == nil {
+		return "", fmt.Errorf("nil expr")
+	}
+	return c.compileBinaryExpr(e.Binary)
+}
 
 func (c *Compiler) compileExprKey(e *parser.Expr) (string, error) {
 	saved := c.inKeyContext
@@ -1532,6 +1537,9 @@ func (c *Compiler) compileBinaryExpr(b *parser.BinaryExpr) (string, error) {
 }
 
 func (c *Compiler) compileUnary(u *parser.Unary) (string, error) {
+	if u == nil {
+		return "", fmt.Errorf("nil unary expr")
+	}
 	val, err := c.compilePostfix(u.Value)
 	if err != nil {
 		return "", err
@@ -1543,6 +1551,9 @@ func (c *Compiler) compileUnary(u *parser.Unary) (string, error) {
 }
 
 func (c *Compiler) compilePostfix(p *parser.PostfixExpr) (string, error) {
+	if p == nil {
+		return "", fmt.Errorf("nil postfix expr")
+	}
 	expr, err := c.compilePrimary(p.Target)
 	if err != nil {
 		return "", err
@@ -1642,6 +1653,9 @@ func (c *Compiler) compilePostfix(p *parser.PostfixExpr) (string, error) {
 }
 
 func (c *Compiler) compilePrimary(p *parser.Primary) (string, error) {
+	if p == nil {
+		return "", fmt.Errorf("nil primary expr")
+	}
 	switch {
 	case p.Match != nil:
 		return c.compileMatchExpr(p.Match)
---FILE---
@@ -1,4 +1,4 @@
-# Generated by Mochi compiler v0.10.26 on 2025-07-16T09:43:04Z
+# Generated by Mochi compiler v0.10.26 on 2025-07-16T12:21:44Z
 $door = 1
 $incrementer = 0
 (1...101).each do |current|
---FILE---
@@ -1,4 +1,4 @@
-# Generated by Mochi compiler v0.10.26 on 2025-07-16T09:43:04Z
+# Generated by Mochi compiler v0.10.26 on 2025-07-16T12:21:44Z
 $result = ""
 (1...101).each do |i|
 	j = 1
---FILE---
@@ -1,4 +1,4 @@
-# Generated by Mochi compiler v0.10.26 on 2025-07-16T09:43:04Z
+# Generated by Mochi compiler v0.10.26 on 2025-07-16T12:21:44Z
 $doors = []
 (0...100).each do |i|
 	$doors = ($doors + [false])
---FILE---
@@ -1,5 +1,5 @@
 run error: exit status 1
-/workspace/mochi/tests/rosetta/out/Ruby/15-puzzle-solver.rb:4:in `<main>': undefined method `FifteenPuzzleExample' for #<struct Add=#<Proc:0x00007f56418f9320 /workspace/mochi/tests/rosetta/out/Ruby/15-puzzle-solver.rb:2 (lambda)>, Pi=3.14, Answer=42> (NoMethodError)
+/workspace/mochi/tests/rosetta/out/Ruby/15-puzzle-solver.rb:4:in `<main>': undefined method `FifteenPuzzleExample' for #<struct Add=#<Proc:0x00007f72dfba9470 /workspace/mochi/tests/rosetta/out/Ruby/15-puzzle-solver.rb:2 (lambda)>, Pi=3.14, Answer=42> (NoMethodError)
 
 puts(testpkg.FifteenPuzzleExample.call())
             ^^^^^^^^^^^^^^^^^^^^^
---FILE---
@@ -1,4 +1,4 @@
-# Generated by Mochi compiler v0.10.26 on 2025-07-16T09:43:04Z
+# Generated by Mochi compiler v0.10.26 on 2025-07-16T12:21:45Z
 testpkg = Struct.new(:Add, :Pi, :Answer).new(->(a,b){ a + b }, 3.14, 42)
 
 puts(testpkg.FifteenPuzzleExample.call())
---FILE---
@@ -1,4 +1,4 @@
-# Generated by Mochi compiler v0.10.26 on 2025-07-16T09:43:04Z
+# Generated by Mochi compiler v0.10.26 on 2025-07-16T12:21:45Z
 def validComb(a, b, c, d, e, f, g)
 	square1 = (a + b)
 	square2 = ((b + c) + d)
---FILE---
@@ -1,4 +1,4 @@
-# Generated by Mochi compiler v0.10.26 on 2025-07-16T09:43:04Z
+# Generated by Mochi compiler v0.10.26 on 2025-07-16T12:21:45Z
 def bigTrim(a)
 	n = (a).length
 	while ((n > 1) && (a[(n - 1)] == 0))
---FILE---
@@ -0,0 +1,8 @@
+type error: error[T007]: argument 2: expected int, got bigint
+  --> /workspace/mochi/tests/rosetta/x/Mochi/99-bottles-of-beer-2.mochi:98:11
+
+ 98 |   s = s + substring(p, len(p) - 1, len(p))
+    |           ^
+
+help:
+  Ensure the argument type matches the function’s signature.
\ No newline at end of file
---FILE---
@@ -1,4 +1,4 @@
-# Generated by Mochi compiler v0.10.26 on 2025-07-16T09:43:15Z
+# Generated by Mochi compiler v0.10.26 on 2025-07-16T12:21:53Z
 def bottles(n)
 	if (n == 0)
 		return "No more bottles"
---FILE---
@@ -1,4 +1,4 @@
-# Generated by Mochi compiler v0.10.26 on 2025-07-16T09:43:16Z
+# Generated by Mochi compiler v0.10.26 on 2025-07-16T12:21:53Z
 def _sliceString(s, i, j)
   start = i
   finish = j
---FILE---
@@ -1,4 +1,4 @@
-# Generated by Mochi compiler v0.10.26 on 2025-07-16T09:43:16Z
+# Generated by Mochi compiler v0.10.26 on 2025-07-16T12:21:54Z
 def _joinStrings(parts, sep)
   raise 'join expects list' unless parts.is_a?(Array)
   parts.map(&:to_s).join(sep)
---FILE---
@@ -1,4 +1,4 @@
-# Generated by Mochi compiler v0.10.26 on 2025-07-16T09:43:16Z
+# Generated by Mochi compiler v0.10.26 on 2025-07-16T12:21:54Z
 def _joinStrings(parts, sep)
   raise 'join expects list' unless parts.is_a?(Array)
   parts.map(&:to_s).join(sep)
---FILE---
@@ -1,4 +1,4 @@
-# Generated by Mochi compiler v0.10.26 on 2025-07-16T09:43:16Z
+# Generated by Mochi compiler v0.10.26 on 2025-07-16T12:21:54Z
 def fields(s)
 	res = []
 	cur = ""
---FILE---
@@ -1,4 +1,4 @@
-# Generated by Mochi compiler v0.10.26 on 2025-07-16T09:43:16Z
+# Generated by Mochi compiler v0.10.26 on 2025-07-16T12:21:54Z
 def neighborsList()
 	return [[1, 3], [0, 2, 4], [1, 5], [0, 4, 6], [1, 3, 5, 7], [2, 4, 8], [3, 7], [4, 6, 8], [5, 7]]
 end
---FILE---
@@ -1,4 +1,4 @@
-# Generated by Mochi compiler v0.10.26 on 2025-07-16T09:43:16Z
+# Generated by Mochi compiler v0.10.26 on 2025-07-16T12:21:54Z
 def newPile(d)
 	b = []
 	y = 0
---FILE---
@@ -1,4 +1,4 @@
-# Generated by Mochi compiler v0.10.26 on 2025-07-16T09:43:17Z
+# Generated by Mochi compiler v0.10.26 on 2025-07-16T12:21:54Z
 module Beast; end
 Dog = Struct.new(:kind, :name, keyword_init: true) do
 	include Beast
---FILE---
@@ -1,4 +1,4 @@
-# Generated by Mochi compiler v0.10.26 on 2025-07-16T09:43:17Z
+# Generated by Mochi compiler v0.10.26 on 2025-07-16T12:21:55Z
 def pfacSum(i)
 	sum = 0
 	p = 1
---FILE---
@@ -1,67 +1,8 @@
-output mismatch
--- got --
-The first 25 abundant odd numbers are:
- 1.   945 < 1 + 3 + 5 + 7 + 9 + 15 + 21 + 27 + 35 + 45 + 63 + 105 + 135 + 189 + 315 = 975.0
- 2.  1575 < 1 + 3 + 5 + 7 + 9 + 15 + 21 + 25 + 35 + 45 + 63 + 75 + 105 + 175 + 225 + 315 + 525 = 1649.0
- 3.  2205 < 1 + 3 + 5 + 7 + 9 + 15 + 21 + 35 + 45 + 49 + 63 + 105 + 147 + 245 + 315 + 441 + 735 = 2241.0
- 4.  2835 < 1 + 3 + 5 + 7 + 9 + 15 + 21 + 27 + 35 + 45 + 63 + 81 + 105 + 135 + 189 + 315 + 405 + 567 + 945 = 2973.0
- 5.  3465 < 1 + 3 + 5 + 7 + 9 + 11 + 15 + 21 + 33 + 35 + 45 + 55 + 63 + 77 + 99 + 105 + 165 + 231 + 315 + 385 + 495 + 693 + 1155 = 4023.0
- 6.  4095 < 1 + 3 + 5 + 7 + 9 + 13 + 15 + 21 + 35 + 39 + 45 + 63 + 65 + 91 + 105 + 117 + 195 + 273 + 315 + 455 + 585 + 819 + 1365 = 4641.0
- 7.  4725 < 1 + 3 + 5 + 7 + 9 + 15 + 21 + 25 + 27 + 35 + 45 + 63 + 75 + 105 + 135 + 175 + 189 + 225 + 315 + 525 + 675 + 945 + 1575 = 5195.0
- 8.  5355 < 1 + 3 + 5 + 7 + 9 + 15 + 17 + 21 + 35 + 45 + 51 + 63 + 85 + 105 + 119 + 153 + 255 + 315 + 357 + 595 + 765 + 1071 + 1785 = 5877.0
- 9.  5775 < 1 + 3 + 5 + 7 + 11 + 15 + 21 + 25 + 33 + 35 + 55 + 75 + 77 + 105 + 165 + 175 + 231 + 275 + 385 + 525 + 825 + 1155 + 1925 = 6129.0
-10.  5985 < 1 + 3 + 5 + 7 + 9 + 15 + 19 + 21 + 35 + 45 + 57 + 63 + 95 + 105 + 133 + 171 + 285 + 315 + 399 + 665 + 855 + 1197 + 1995 = 6495.0
-11.  6435 < 1 + 3 + 5 + 9 + 11 + 13 + 15 + 33 + 39 + 45 + 55 + 65 + 99 + 117 + 143 + 165 + 195 + 429 + 495 + 585 + 715 + 1287 + 2145 = 6669.0
-12.  6615 < 1 + 3 + 5 + 7 + 9 + 15 + 21 + 27 + 35 + 45 + 49 + 63 + 105 + 135 + 147 + 189 + 245 + 315 + 441 + 735 + 945 + 1323 + 2205 = 7065.0
-13.  6825 < 1 + 3 + 5 + 7 + 13 + 15 + 21 + 25 + 35 + 39 + 65 + 75 + 91 + 105 + 175 + 195 + 273 + 325 + 455 + 525 + 975 + 1365 + 2275 = 7063.0
-14.  7245 < 1 + 3 + 5 + 7 + 9 + 15 + 21 + 23 + 35 + 45 + 63 + 69 + 105 + 115 + 161 + 207 + 315 + 345 + 483 + 805 + 1035 + 1449 + 2415 = 7731.0
-15.  7425 < 1 + 3 + 5 + 9 + 11 + 15 + 25 + 27 + 33 + 45 + 55 + 75 + 99 + 135 + 165 + 225 + 275 + 297 + 495 + 675 + 825 + 1485 + 2475 = 7455.0
-16.  7875 < 1 + 3 + 5 + 7 + 9 + 15 + 21 + 25 + 35 + 45 + 63 + 75 + 105 + 125 + 175 + 225 + 315 + 375 + 525 + 875 + 1125 + 1575 + 2625 = 8349.0
-17.  8085 < 1 + 3 + 5 + 7 + 11 + 15 + 21 + 33 + 35 + 49 + 55 + 77 + 105 + 147 + 165 + 231 + 245 + 385 + 539 + 735 + 1155 + 1617 + 2695 = 8331.0
-18.  8415 < 1 + 3 + 5 + 9 + 11 + 15 + 17 + 33 + 45 + 51 + 55 + 85 + 99 + 153 + 165 + 187 + 255 + 495 + 561 + 765 + 935 + 1683 + 2805 = 8433.0
-19.  8505 < 1 + 3 + 5 + 7 + 9 + 15 + 21 + 27 + 35 + 45 + 63 + 81 + 105 + 135 + 189 + 243 + 315 + 405 + 567 + 945 + 1215 + 1701 + 2835 = 8967.0
-20.  8925 < 1 + 3 + 5 + 7 + 15 + 17 + 21 + 25 + 35 + 51 + 75 + 85 + 105 + 119 + 175 + 255 + 357 + 425 + 525 + 595 + 1275 + 1785 + 2975 = 8931.0
-21.  9135 < 1 + 3 + 5 + 7 + 9 + 15 + 21 + 29 + 35 + 45 + 63 + 87 + 105 + 145 + 203 + 261 + 315 + 435 + 609 + 1015 + 1305 + 1827 + 3045 = 9585.0
-22.  9555 < 1 + 3 + 5 + 7 + 13 + 15 + 21 + 35 + 39 + 49 + 65 + 91 + 105 + 147 + 195 + 245 + 273 + 455 + 637 + 735 + 1365 + 1911 + 3185 = 9597.0
-23.  9765 < 1 + 3 + 5 + 7 + 9 + 15 + 21 + 31 + 35 + 45 + 63 + 93 + 105 + 155 + 217 + 279 + 315 + 465 + 651 + 1085 + 1395 + 1953 + 3255 = 10203.0
-24. 10395 < 1 + 3 + 5 + 7 + 9 + 11 + 15 + 21 + 27 + 33 + 35 + 45 + 55 + 63 + 77 + 99 + 105 + 135 + 165 + 189 + 231 + 297 + 315 + 385 + 495 + 693 + 945 + 1155 + 1485 + 2079 + 3465 = 12645.0
-25. 11025 < 1 + 3 + 5 + 7 + 9 + 15 + 21 + 25 + 35 + 45 + 49 + 63 + 75 + 105 + 147 + 175 + 225 + 245 + 315 + 441 + 525 + 735 + 1225 + 1575 + 2205 + 3675 = 11946.0
+type error: error[T007]: argument 3: expected int, got bigint
+  --> /workspace/mochi/tests/rosetta/x/Mochi/abundant-odd-numbers.mochi:41:10
 
-The one thousandth abundant odd number is:
-492975 < 1 + 3 + 5 + 7 + 9 + 15 + 21 + 25 + 35 + 45 + 63 + 75 + 105 + 175 + 225 + 313 + 315 + 525 + 939 + 1565 + 1575 + 2191 + 2817 + 4695 + 6573 + 7825 + 10955 + 14085 + 19719 + 23475 + 32865 + 54775 + 70425 + 98595 + 164325 = 519361.0
+ 41 |   return substring(s, 0, len(s) - 3)
+    |          ^
 
-The first abundant odd number above one billion is:
-1000000575 < 1 + 3 + 5 + 7 + 9 + 15 + 21 + 25 + 35 + 45 + 49 + 63 + 75 + 105 + 147 + 175 + 225 + 245 + 315 + 441 + 525 + 735 + 1225 + 1575 + 2205 + 3675 + 11025 + 90703 + 272109 + 453515 + 634921 + 816327 + 1360545 + 1904763 + 2267575 + 3174605 + 4081635 + 4444447 + 5714289 + 6802725 + 9523815 + 13333341 + 15873025 + 20408175 + 22222235 + 28571445 + 40000023 + 47619075 + 66666705 + 111111175 + 142857225 + 200000115 + 333333525 = 1083561009.0
--- want --
-The first 25 abundant odd numbers are:
- 1.   945 < 1 + 3 + 5 + 7 + 9 + 15 + 21 + 27 + 35 + 45 + 63 + 105 + 135 + 189 + 315 = 975
- 2.  1575 < 1 + 3 + 5 + 7 + 9 + 15 + 21 + 25 + 35 + 45 + 63 + 75 + 105 + 175 + 225 + 315 + 525 = 1649
- 3.  2205 < 1 + 3 + 5 + 7 + 9 + 15 + 21 + 35 + 45 + 49 + 63 + 105 + 147 + 245 + 315 + 441 + 735 = 2241
- 4.  2835 < 1 + 3 + 5 + 7 + 9 + 15 + 21 + 27 + 35 + 45 + 63 + 81 + 105 + 135 + 189 + 315 + 405 + 567 + 945 = 2973
- 5.  3465 < 1 + 3 + 5 + 7 + 9 + 11 + 15 + 21 + 33 + 35 + 45 + 55 + 63 + 77 + 99 + 105 + 165 + 231 + 315 + 385 + 495 + 693 + 1155 = 4023
- 6.  4095 < 1 + 3 + 5 + 7 + 9 + 13 + 15 + 21 + 35 + 39 + 45 + 63 + 65 + 91 + 105 + 117 + 195 + 273 + 315 + 455 + 585 + 819 + 1365 = 4641
- 7.  4725 < 1 + 3 + 5 + 7 + 9 + 15 + 21 + 25 + 27 + 35 + 45 + 63 + 75 + 105 + 135 + 175 + 189 + 225 + 315 + 525 + 675 + 945 + 1575 = 5195
- 8.  5355 < 1 + 3 + 5 + 7 + 9 + 15 + 17 + 21 + 35 + 45 + 51 + 63 + 85 + 105 + 119 + 153 + 255 + 315 + 357 + 595 + 765 + 1071 + 1785 = 5877
- 9.  5775 < 1 + 3 + 5 + 7 + 11 + 15 + 21 + 25 + 33 + 35 + 55 + 75 + 77 + 105 + 165 + 175 + 231 + 275 + 385 + 525 + 825 + 1155 + 1925 = 6129
-10.  5985 < 1 + 3 + 5 + 7 + 9 + 15 + 19 + 21 + 35 + 45 + 57 + 63 + 95 + 105 + 133 + 171 + 285 + 315 + 399 + 665 + 855 + 1197 + 1995 = 6495
-11.  6435 < 1 + 3 + 5 + 9 + 11 + 13 + 15 + 33 + 39 + 45 + 55 + 65 + 99 + 117 + 143 + 165 + 195 + 429 + 495 + 585 + 715 + 1287 + 2145 = 6669
-12.  6615 < 1 + 3 + 5 + 7 + 9 + 15 + 21 + 27 + 35 + 45 + 49 + 63 + 105 + 135 + 147 + 189 + 245 + 315 + 441 + 735 + 945 + 1323 + 2205 = 7065
-13.  6825 < 1 + 3 + 5 + 7 + 13 + 15 + 21 + 25 + 35 + 39 + 65 + 75 + 91 + 105 + 175 + 195 + 273 + 325 + 455 + 525 + 975 + 1365 + 2275 = 7063
-14.  7245 < 1 + 3 + 5 + 7 + 9 + 15 + 21 + 23 + 35 + 45 + 63 + 69 + 105 + 115 + 161 + 207 + 315 + 345 + 483 + 805 + 1035 + 1449 + 2415 = 7731
-15.  7425 < 1 + 3 + 5 + 9 + 11 + 15 + 25 + 27 + 33 + 45 + 55 + 75 + 99 + 135 + 165 + 225 + 275 + 297 + 495 + 675 + 825 + 1485 + 2475 = 7455
-16.  7875 < 1 + 3 + 5 + 7 + 9 + 15 + 21 + 25 + 35 + 45 + 63 + 75 + 105 + 125 + 175 + 225 + 315 + 375 + 525 + 875 + 1125 + 1575 + 2625 = 8349
-17.  8085 < 1 + 3 + 5 + 7 + 11 + 15 + 21 + 33 + 35 + 49 + 55 + 77 + 105 + 147 + 165 + 231 + 245 + 385 + 539 + 735 + 1155 + 1617 + 2695 = 8331
-18.  8415 < 1 + 3 + 5 + 9 + 11 + 15 + 17 + 33 + 45 + 51 + 55 + 85 + 99 + 153 + 165 + 187 + 255 + 495 + 561 + 765 + 935 + 1683 + 2805 = 8433
-19.  8505 < 1 + 3 + 5 + 7 + 9 + 15 + 21 + 27 + 35 + 45 + 63 + 81 + 105 + 135 + 189 + 243 + 315 + 405 + 567 + 945 + 1215 + 1701 + 2835 = 8967
-20.  8925 < 1 + 3 + 5 + 7 + 15 + 17 + 21 + 25 + 35 + 51 + 75 + 85 + 105 + 119 + 175 + 255 + 357 + 425 + 525 + 595 + 1275 + 1785 + 2975 = 8931
-21.  9135 < 1 + 3 + 5 + 7 + 9 + 15 + 21 + 29 + 35 + 45 + 63 + 87 + 105 + 145 + 203 + 261 + 315 + 435 + 609 + 1015 + 1305 + 1827 + 3045 = 9585
-22.  9555 < 1 + 3 + 5 + 7 + 13 + 15 + 21 + 35 + 39 + 49 + 65 + 91 + 105 + 147 + 195 + 245 + 273 + 455 + 637 + 735 + 1365 + 1911 + 3185 = 9597
-23.  9765 < 1 + 3 + 5 + 7 + 9 + 15 + 21 + 31 + 35 + 45 + 63 + 93 + 105 + 155 + 217 + 279 + 315 + 465 + 651 + 1085 + 1395 + 1953 + 3255 = 10203
-24. 10395 < 1 + 3 + 5 + 7 + 9 + 11 + 15 + 21 + 27 + 33 + 35 + 45 + 55 + 63 + 77 + 99 + 105 + 135 + 165 + 189 + 231 + 297 + 315 + 385 + 495 + 693 + 945 + 1155 + 1485 + 2079 + 3465 = 12645
-25. 11025 < 1 + 3 + 5 + 7 + 9 + 15 + 21 + 25 + 35 + 45 + 49 + 63 + 75 + 105 + 147 + 175 + 225 + 245 + 315 + 441 + 525 + 735 + 1225 + 1575 + 2205 + 3675 = 11946
-
-The one thousandth abundant odd number is:
-492975 < 1 + 3 + 5 + 7 + 9 + 15 + 21 + 25 + 35 + 45 + 63 + 75 + 105 + 175 + 225 + 313 + 315 + 525 + 939 + 1565 + 1575 + 2191 + 2817 + 4695 + 6573 + 7825 + 10955 + 14085 + 19719 + 23475 + 32865 + 54775 + 70425 + 98595 + 164325 = 519361
-
-The first abundant odd number above one billion is:
-1000000575 < 1 + 3 + 5 + 7 + 9 + 15 + 21 + 25 + 35 + 45 + 49 + 63 + 75 + 105 + 147 + 175 + 225 + 245 + 315 + 441 + 525 + 735 + 1225 + 1575 + 2205 + 3675 + 11025 + 90703 + 272109 + 453515 + 634921 + 816327 + 1360545 + 1904763 + 2267575 + 3174605 + 4081635 + 4444447 + 5714289 + 6802725 + 9523815 + 13333341 + 15873025 + 20408175 + 22222235 + 28571445 + 40000023 + 47619075 + 66666705 + 111111175 + 142857225 + 200000115 + 333333525 = 1083561009
\ No newline at end of file
+help:
+  Ensure the argument type matches the function’s signature.
\ No newline at end of file
---FILE---
@@ -1,4 +1,4 @@
-# Generated by Mochi compiler v0.10.26 on 2025-07-16T09:43:28Z
+# Generated by Mochi compiler v0.10.26 on 2025-07-16T12:21:58Z
 def accumulator(sum)
 	store = [sum]
 	add = ->(nv){
---FILE---
@@ -1,4 +1,4 @@
-# Generated by Mochi compiler v0.10.26 on 2025-07-16T09:43:28Z
+# Generated by Mochi compiler v0.10.26 on 2025-07-16T12:21:58Z
 def pow10(exp)
 	n = 1
 	i = 0
---FILE---
@@ -1,4 +1,4 @@
-# Generated by Mochi compiler v0.10.26 on 2025-07-16T09:43:32Z
+# Generated by Mochi compiler v0.10.26 on 2025-07-16T12:22:01Z
 def pow(base, exp)
 	result = 1
 	i = 0
---FILE---
@@ -1,8 +1 @@
-parse error: error[P999]: /workspace/mochi/tests/rosetta/x/Mochi/ackermann-function-3.mochi:57:3: unexpected token "}" (expected PostfixExpr)
-  --> /workspace/mochi/tests/rosetta/x/Mochi/ackermann-function-3.mochi:57:3
-
- 57 |   }
-    |   ^
-
-help:
-  Parse error occurred. Check syntax near this location.
\ No newline at end of file
+compile error: nil expr
\ No newline at end of file
---FILE---
@@ -1,4 +1,4 @@
-# Generated by Mochi compiler v0.10.26 on 2025-07-16T09:43:32Z
+# Generated by Mochi compiler v0.10.26 on 2025-07-16T12:22:01Z
 def ackermann(m, n)
 	if (m == 0)
 		return (n + 1)
---FILE---
@@ -1,4 +1,4 @@
-# Generated by Mochi compiler v0.10.26 on 2025-07-16T09:43:32Z
+# Generated by Mochi compiler v0.10.26 on 2025-07-16T12:22:01Z
 LDAPClient = Struct.new(:Base, :Host, :Port, :UseSSL, :BindDN, :BindPassword, :UserFilter, :GroupFilter, :Attributes, keyword_init: true)
 
 def connect(client)
---FILE---
@@ -1,4 +1,4 @@
-# Generated by Mochi compiler v0.10.26 on 2025-07-16T09:43:33Z
+# Generated by Mochi compiler v0.10.26 on 2025-07-16T12:22:01Z
 def search_user(directory, username)
 	return directory[username]
 end
---FILE---
@@ -1,4 +1,4 @@
-# Generated by Mochi compiler v0.10.26 on 2025-07-16T09:43:33Z
+# Generated by Mochi compiler v0.10.26 on 2025-07-16T12:22:02Z
 def sinApprox(x)
 	term = x
 	sum = x
---FILE---
@@ -1,4 +1,4 @@
-# Generated by Mochi compiler v0.10.26 on 2025-07-16T09:43:33Z
+# Generated by Mochi compiler v0.10.26 on 2025-07-16T12:22:02Z
 def _sliceString(s, i, j)
   start = i
   finish = j
---FILE---
@@ -1,4 +1,4 @@
-# Generated by Mochi compiler v0.10.26 on 2025-07-16T09:43:33Z
+# Generated by Mochi compiler v0.10.26 on 2025-07-16T12:22:02Z
 $myVar = 3.14
 puts(["value as float:", $myVar].join(" "))
 puts("address: <not available>")
---FILE---
@@ -1,4 +1,4 @@
-# Generated by Mochi compiler v0.10.26 on 2025-07-16T09:43:33Z
+# Generated by Mochi compiler v0.10.26 on 2025-07-16T12:22:02Z
 def poly(p)
 	s = ""
 	coef = 1
---FILE---
@@ -1,4 +1,4 @@
-# Generated by Mochi compiler v0.10.26 on 2025-07-16T09:43:33Z
+# Generated by Mochi compiler v0.10.26 on 2025-07-16T12:22:02Z
 def node(cl, le, aa, ri)
 	return {"cl" => cl, "le" => le, "aa" => aa, "ri" => ri}
 end
---FILE---
@@ -1,4 +1,4 @@
-# Generated by Mochi compiler v0.10.26 on 2025-07-16T09:43:33Z
+# Generated by Mochi compiler v0.10.26 on 2025-07-16T12:22:02Z
 def _sliceString(s, i, j)
   start = i
   finish = j
---FILE---
@@ -1,4 +1,4 @@
-# Generated by Mochi compiler v0.10.26 on 2025-07-16T09:43:33Z
+# Generated by Mochi compiler v0.10.26 on 2025-07-16T12:22:02Z
 def indexOf(xs, value)
 	i = 0
 	while (i < (xs).length)
---FILE---
@@ -1,4 +1,4 @@
-# Generated by Mochi compiler v0.10.26 on 2025-07-16T09:43:34Z
+# Generated by Mochi compiler v0.10.26 on 2025-07-16T12:22:03Z
 def kPrime(n, k)
 	nf = 0
 	i = 2
---FILE---
@@ -1,4 +1,4 @@
-# Generated by Mochi compiler v0.10.26 on 2025-07-16T09:43:35Z
+# Generated by Mochi compiler v0.10.26 on 2025-07-16T12:22:03Z
 def _sliceString(s, i, j)
   start = i
   finish = j
---FILE---
@@ -1,4 +1,4 @@
-# Generated by Mochi compiler v0.10.26 on 2025-07-16T09:43:35Z
+# Generated by Mochi compiler v0.10.26 on 2025-07-16T12:22:03Z
 def pfacSum(i)
 	sum = 0
 	p = 1
---FILE---
@@ -1,4 +1,4 @@
-# Generated by Mochi compiler v0.10.26 on 2025-07-16T09:43:40Z
+# Generated by Mochi compiler v0.10.26 on 2025-07-16T12:22:06Z
 def sortRunes(s)
 	arr = []
 	i = 0
---FILE---
@@ -1,4 +1,4 @@
-# Generated by Mochi compiler v0.10.26 on 2025-07-16T09:43:40Z
+# Generated by Mochi compiler v0.10.26 on 2025-07-16T12:22:07Z
 def sortRunes(s)
 	arr = []
 	i = 0
---FILE---
@@ -1,4 +1,4 @@
-# Generated by Mochi compiler v0.10.26 on 2025-07-16T09:43:40Z
+# Generated by Mochi compiler v0.10.26 on 2025-07-16T12:22:07Z
 def angleDiff(b1, b2)
 	d = (b2 - b1)
 	if (d < (0 - 180.0))
---FILE---
@@ -1,4 +1,4 @@
-# Generated by Mochi compiler v0.10.26 on 2025-07-16T09:43:41Z
+# Generated by Mochi compiler v0.10.26 on 2025-07-16T12:22:07Z
 def angleDiff(b1, b2)
 	diff = (b2 - b1)
 	return (((((((diff % 360.0) + 360.0) + 180.0)) % 360.0)) - 180.0)
---FILE---
@@ -1,4 +1,4 @@
-# Generated by Mochi compiler v0.10.26 on 2025-07-16T09:43:41Z
+# Generated by Mochi compiler v0.10.26 on 2025-07-16T12:22:07Z
 def d2d(d)
 	return (d % 360.0)
 end
---FILE---
@@ -1,4 +1,4 @@
-# Generated by Mochi compiler v0.10.26 on 2025-07-16T09:43:41Z
+# Generated by Mochi compiler v0.10.26 on 2025-07-16T12:22:07Z
 def sinApprox(x)
 	term = x
 	sum = x
---FILE---
@@ -1,4 +1,4 @@
-# Generated by Mochi compiler v0.10.26 on 2025-07-16T09:43:41Z
+# Generated by Mochi compiler v0.10.26 on 2025-07-16T12:22:07Z
 def _sliceString(s, i, j)
   start = i
   finish = j
---FILE---
@@ -1,4 +1,4 @@
-# Generated by Mochi compiler v0.10.26 on 2025-07-16T09:43:41Z
+# Generated by Mochi compiler v0.10.26 on 2025-07-16T12:22:07Z
 def fib(n)
 	if (n < 2)
 		return n
---FILE---
@@ -1,4 +1,4 @@
-# Generated by Mochi compiler v0.10.26 on 2025-07-16T09:43:41Z
+# Generated by Mochi compiler v0.10.26 on 2025-07-16T12:22:07Z
 def fib(n)
 	if (n < 2)
 		return n
---FILE---
@@ -1,4 +1,4 @@
-# Generated by Mochi compiler v0.10.26 on 2025-07-16T09:43:41Z
+# Generated by Mochi compiler v0.10.26 on 2025-07-16T12:22:07Z
 def fib(n)
 	if (n < 2)
 		return n
---FILE---
@@ -0,0 +1,8 @@
+type error: error[T007]: argument 3: expected int, got bigint
+  --> /workspace/mochi/tests/rosetta/x/Mochi/anti-primes.mochi:27:10
+
+ 27 |   line = substring(line, 0, len(line) - 1)
+    |          ^
+
+help:
+  Ensure the argument type matches the function’s signature.
\ No newline at end of file
---FILE---
@@ -1,4 +1,4 @@
-# Generated by Mochi compiler v0.10.26 on 2025-07-16T09:43:42Z
+# Generated by Mochi compiler v0.10.26 on 2025-07-16T12:22:07Z
 def writeTwo()
 	return ["jsmith:x:1001:1000:Joe Smith,Room 1007,(234)555-8917,(234)555-0077,jsmith@rosettacode.org:/home/jsmith:/bin/bash", "jdoe:x:1002:1000:Jane Doe,Room 1004,(234)555-8914,(234)555-0044,jdoe@rosettacode.org:/home/jsmith:/bin/bash"]
 end
---FILE---
@@ -1,4 +1,4 @@
-# Generated by Mochi compiler v0.10.26 on 2025-07-16T09:43:42Z
+# Generated by Mochi compiler v0.10.26 on 2025-07-16T12:22:08Z
 [1, 2, 3, 4, 5].each do |i|
 	puts(((i * i)).to_s)
 end
---FILE---
@@ -1,4 +1,4 @@
-# Generated by Mochi compiler v0.10.26 on 2025-07-16T09:43:43Z
+# Generated by Mochi compiler v0.10.26 on 2025-07-16T12:22:08Z
 def each(xs, f)
 	xs.each do |x|
 		f.call(x)
---FILE---
@@ -1,4 +1,4 @@
-# Generated by Mochi compiler v0.10.26 on 2025-07-16T09:43:43Z
+# Generated by Mochi compiler v0.10.26 on 2025-07-16T12:22:08Z
 def applyFilter(input, a, b)
 	out = []
 	scale = (1.0 / a[0])
---FILE---
@@ -1,4 +1,4 @@
-# Generated by Mochi compiler v0.10.26 on 2025-07-16T09:43:43Z
+# Generated by Mochi compiler v0.10.26 on 2025-07-16T12:22:08Z
 def abs(x)
 	if (x < 0.0)
 		return (-x)
---FILE---
@@ -0,0 +1,8 @@
+type error: error[T007]: argument 2: expected int, got bigint
+  --> /workspace/mochi/tests/rosetta/x/Mochi/arbitrary-precision-integers-included-.mochi:32:73
+
+ 32 | print("5^(4^(3^2)) has", len(s), "digits:", substring(s, 0, 20), "...", substring(s, len(s)-20, len(s)))
+    |                                                                         ^
+
+help:
+  Ensure the argument type matches the function’s signature.
\ No newline at end of file
---FILE---
@@ -1,4 +1,4 @@
-# Generated by Mochi compiler v0.10.26 on 2025-07-16T09:43:43Z
+# Generated by Mochi compiler v0.10.26 on 2025-07-16T12:22:08Z
 def sinApprox(x)
 	term = x
 	sum = x
---FILE---
@@ -1,4 +1,4 @@
-# Generated by Mochi compiler v0.10.26 on 2025-07-16T09:43:44Z
+# Generated by Mochi compiler v0.10.26 on 2025-07-16T12:22:08Z
 def poolPut(p, x)
 	return (p + [x])
 end
---FILE---
@@ -1,8 +1,18 @@
-parse error: error[P040]: /workspace/mochi/tests/rosetta/x/Mochi/arithmetic-complex.mochi:1:1: lexer: invalid input text "# Mochi implemen..."
-  --> /workspace/mochi/tests/rosetta/x/Mochi/arithmetic-complex.mochi:1:1
-
-  1 | # Mochi implementation of Rosetta "Arithmetic/Complex" task
-    | ^
-
-help:
-  String literals must be properly closed with a `"`.
\ No newline at end of file
+output mismatch
+-- got --
+/workspace/mochi/tests/rosetta/out/Ruby/arithmetic-complex.rb:2: warning: already initialized constant Complex
+a:       (1.0+1.0i)
+b:       (3.14159+1.25i)
+a + b:   (4.14159+2.25i)
+a * b:   (1.8915899999999999+4.39159i)
+-a:      (-1.0-1.0i)
+1 / a:   (0.5-0.5i)
+a̅:       (1.0-1.0i)
+-- want --
+a:       (1+1i)
+b:       (3.14159+1.25i)
+a + b:   (4.14159+2.25i)
+a * b:   (1.8915899999999999+4.39159i)
+-a:      (-1-1i)
+1 / a:   (0.5-0.5i)
+a̅:       (1-1i)
\ No newline at end of file
---FILE---
@@ -0,0 +1,43 @@
+# Generated by Mochi compiler v0.10.26 on 2025-07-16T12:22:08Z
+Complex = Struct.new(:re, :im, keyword_init: true)
+
+def add(a, b)
+	return Complex.new(re: (a.re + b.re), im: (a.im + b.im))
+end
+
+def mul(a, b)
+	return Complex.new(re: ((a.re * b.re) - (a.im * b.im)), im: ((a.re * b.im) + (a.im * b.re)))
+end
+
+def neg(a)
+	return Complex.new(re: (-a.re), im: (-a.im))
+end
+
+def inv(a)
+	denom = ((a.re * a.re) + (a.im * a.im))
+	return Complex.new(re: (a.re / denom), im: ((-a.im) / denom))
+end
+
+def conj(a)
+	return Complex.new(re: a.re, im: (-a.im))
+end
+
+def cstr(a)
+	s = ("(" + (a.re).to_s)
+	if (a.im >= 0)
+		s = (((s + "+") + (a.im).to_s) + "i)")
+	else
+		s = ((s + (a.im).to_s) + "i)")
+	end
+	return s
+end
+
+$a = Complex.new(re: 1.0, im: 1.0)
+$b = Complex.new(re: 3.14159, im: 1.25)
+puts(("a:       " + cstr($a)))
+puts(("b:       " + cstr($b)))
+puts(("a + b:   " + cstr(add($a, $b))))
+puts(("a * b:   " + cstr(mul($a, $b))))
+puts(("-a:      " + cstr(neg($a))))
+puts(("1 / a:   " + cstr(inv($a))))
+puts(("a̅:       " + cstr(conj($a))))
---FILE---
@@ -1,4 +1,4 @@
-# Generated by Mochi compiler v0.10.26 on 2025-07-16T09:43:44Z
+# Generated by Mochi compiler v0.10.26 on 2025-07-16T12:22:09Z
 def primeFactors(n)
 	factors = []
 	x = n
---FILE---
@@ -1,4 +1,4 @@
-# Generated by Mochi compiler v0.10.26 on 2025-07-16T09:43:44Z
+# Generated by Mochi compiler v0.10.26 on 2025-07-16T12:22:09Z
 def abs(x)
 	if (x < 0.0)
 		return (-x)
---FILE---
@@ -1,4 +1,4 @@
-# Generated by Mochi compiler v0.10.26 on 2025-07-16T09:43:44Z
+# Generated by Mochi compiler v0.10.26 on 2025-07-16T12:22:09Z
 def abs(x)
 	if (x < 0.0)
 		return (-x)
---FILE---
@@ -1,4 +1,4 @@
-# Generated by Mochi compiler v0.10.26 on 2025-07-16T09:43:44Z
+# Generated by Mochi compiler v0.10.26 on 2025-07-16T12:22:09Z
 def main()
 	a = 12
 	b = 8
---FILE---
@@ -1,4 +1,4 @@
-# Generated by Mochi compiler v0.10.26 on 2025-07-16T09:43:44Z
+# Generated by Mochi compiler v0.10.26 on 2025-07-16T12:22:09Z
 def main()
 	a = 12345678
 	b = 98765
---FILE---
@@ -1,4 +1,4 @@
-# Generated by Mochi compiler v0.10.26 on 2025-07-16T09:43:44Z
+# Generated by Mochi compiler v0.10.26 on 2025-07-16T12:22:09Z
 def _sliceString(s, i, j)
   start = i
   finish = j

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Description accurately documents nil expression checks added to compiler functions and regeneration of Rosetta outputs, matching code patches.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Code changes show nil checks in compileExpr, compileUnary, compilePostfix, and compilePrimary functions, plus TASKS documentation update and regenerated test outputs, matching description.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the description accurately reflects the nil check additions and test regeneration work.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
