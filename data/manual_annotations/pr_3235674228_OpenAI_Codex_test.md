# PR Annotation: 3235674228

## 📊 PR Metadata

- **PR ID:** 3235674228
- **PR Number:** #8877
- **Agent:** OpenAI Codex
- **Task Type:** Test
- **GitHub URL:** https://github.com/mochilang/mochi/pull/8877

## 📈 Code Change Statistics

- **Files Changed:** 298
  - Source files: 1
  - Test files: 296
  - Doc files: 1
  - Config files: 0
- **Lines:** +6533 / -79 (total churn: 6612)
- **File types:** .java:161|.error:134|.md:1|.go:1|.out:1

---

## 📝 PR Title

```
Run Java Rosetta golden tests
```

## 📄 PR Description (Body)

```
## Summary
- update Java compiler with generic cast fallback
- regenerate Java golden files for Rosetta examples
- note improvement in Java TASKS

## Testing
- `go test ./tools/rosetta -run TestMochiToJava -tags slow`

------
https://chatgpt.com/codex/tasks/task_e_68778cada7c88320bd7fa69fd03ef39a
```

---

## 📁 Files Changed

compiler/x/java/TASKS.md|compiler/x/java/compiler.go|tests/rosetta/out/Java/100-doors-2.error|tests/rosetta/out/Java/100-doors-2.java|tests/rosetta/out/Java/100-doors-3.error|tests/rosetta/out/Java/100-doors-3.java|tests/rosetta/out/Java/100-doors.error|tests/rosetta/out/Java/100-doors.java|tests/rosetta/out/Java/15-puzzle-solver.error|tests/rosetta/out/Java/15-puzzle-solver.java|tests/rosetta/out/Java/4-rings-or-4-squares-puzzle.error|tests/rosetta/out/Java/4-rings-or-4-squares-puzzle.java|tests/rosetta/out/Java/9-billion-names-of-god-the-integer.error|tests/rosetta/out/Java/9-billion-names-of-god-the-integer.java|tests/rosetta/out/Java/99-bottles-of-beer-2.error|tests/rosetta/out/Java/99-bottles-of-beer.java|tests/rosetta/out/Java/99-bottles-of-beer.out|tests/rosetta/out/Java/abbreviations-automatic.error|tests/rosetta/out/Java/abbreviations-automatic.java|tests/rosetta/out/Java/abbreviations-easy.error|tests/rosetta/out/Java/abbreviations-easy.java|tests/rosetta/out/Java/abbreviations-simple.error|tests/rosetta/out/Java/abbreviations-simple.java|tests/rosetta/out/Java/abc-problem.error|tests/rosetta/out/Java/abc-problem.java|tests/rosetta/out/Java/abelian-sandpile-model-identity.error|tests/rosetta/out/Java/abelian-sandpile-model-identity.java|tests/rosetta/out/Java/abelian-sandpile-model.error|tests/rosetta/out/Java/abelian-sandpile-model.java|tests/rosetta/out/Java/abstract-type.error|tests/rosetta/out/Java/abstract-type.java|tests/rosetta/out/Java/abundant-deficient-and-perfect-number-classifications.java|tests/rosetta/out/Java/abundant-odd-numbers.error|tests/rosetta/out/Java/accumulator-factory.error|tests/rosetta/out/Java/accumulator-factory.java|tests/rosetta/out/Java/achilles-numbers.error|tests/rosetta/out/Java/achilles-numbers.java|tests/rosetta/out/Java/ackermann-function-2.java|tests/rosetta/out/Java/ackermann-function-3.error|tests/rosetta/out/Java/ackermann-function.java|tests/rosetta/out/Java/active-directory-connect.java|tests/rosetta/out/Java/active-directory-search-for-a-user.error|tests/rosetta/out/Java/active-directory-search-for-a-user.java|tests/rosetta/out/Java/active-object.error|tests/rosetta/out/Java/active-object.java|tests/rosetta/out/Java/additive-primes.error|tests/rosetta/out/Java/additive-primes.java|tests/rosetta/out/Java/address-of-a-variable.java|tests/rosetta/out/Java/aks-test-for-primes.error|tests/rosetta/out/Java/aks-test-for-primes.java|tests/rosetta/out/Java/algebraic-data-types.error|tests/rosetta/out/Java/algebraic-data-types.java|tests/rosetta/out/Java/align-columns.error|tests/rosetta/out/Java/align-columns.java|tests/rosetta/out/Java/aliquot-sequence-classifications.error|tests/rosetta/out/Java/aliquot-sequence-classifications.java|tests/rosetta/out/Java/almost-prime.error|tests/rosetta/out/Java/almost-prime.java|tests/rosetta/out/Java/amb.error|tests/rosetta/out/Java/amb.java|tests/rosetta/out/Java/amicable-pairs.error|tests/rosetta/out/Java/amicable-pairs.java|tests/rosetta/out/Java/anagrams-deranged-anagrams.error|tests/rosetta/out/Java/anagrams-deranged-anagrams.java|tests/rosetta/out/Java/anagrams.error|tests/rosetta/out/Java/anagrams.java|tests/rosetta/out/Java/angle-difference-between-two-bearings-1.error|tests/rosetta/out/Java/angle-difference-between-two-bearings-1.java|tests/rosetta/out/Java/angle-difference-between-two-bearings-2.error|tests/rosetta/out/Java/angle-difference-between-two-bearings-2.java|tests/rosetta/out/Java/angles-geometric-normalization-and-conversion.error|tests/rosetta/out/Java/angles-geometric-normalization-and-conversion.java|tests/rosetta/out/Java/animate-a-pendulum.error|tests/rosetta/out/Java/animate-a-pendulum.java|tests/rosetta/out/Java/animation.java|tests/rosetta/out/Java/anonymous-recursion-1.java|tests/rosetta/out/Java/anonymous-recursion-2.java|tests/rosetta/out/Java/anonymous-recursion.java|tests/rosetta/out/Java/anti-primes.error|tests/rosetta/out/Java/append-a-record-to-the-end-of-a-text-file.java|tests/rosetta/out/Java/apply-a-callback-to-an-array-1.java|tests/rosetta/out/Java/apply-a-callback-to-an-array-2.error|tests/rosetta/out/Java/apply-a-callback-to-an-array-2.java|tests/rosetta/out/Java/apply-a-digital-filter-direct-form-ii-transposed-.error|tests/rosetta/out/Java/apply-a-digital-filter-direct-form-ii-transposed-.java|tests/rosetta/out/Java/approximate-equality.error|tests/rosetta/out/Java/approximate-equality.java|tests/rosetta/out/Java/arbitrary-precision-integers-included-.error|tests/rosetta/out/Java/archimedean-spiral.error|tests/rosetta/out/Java/archimedean-spiral.java|tests/rosetta/out/Java/arena-storage-pool.error|tests/rosetta/out/Java/arena-storage-pool.java|tests/rosetta/out/Java/arithmetic-complex.error|tests/rosetta/out/Java/arithmetic-complex.java|tests/rosetta/out/Java/arithmetic-derivative.error|tests/rosetta/out/Java/arithmetic-derivative.java|tests/rosetta/out/Java/arithmetic-geometric-mean-calculate-pi.java|tests/rosetta/out/Java/arithmetic-geometric-mean.java|tests/rosetta/out/Java/arithmetic-integer-1.error|tests/rosetta/out/Java/arithmetic-integer-1.java|tests/rosetta/out/Java/arithmetic-integer-2.error|tests/rosetta/out/Java/arithmetic-integer-2.java|tests/rosetta/out/Java/arithmetic-numbers.error|tests/rosetta/out/Java/arithmetic-numbers.java|tests/rosetta/out/Java/arithmetic-rational.error|tests/rosetta/out/Java/arithmetic-rational.java|tests/rosetta/out/Java/array-concatenation.error|tests/rosetta/out/Java/array-concatenation.java|tests/rosetta/out/Java/array-length.error|tests/rosetta/out/Java/array-length.java|tests/rosetta/out/Java/arrays.error|tests/rosetta/out/Java/arrays.java|tests/rosetta/out/Java/ascii-art-diagram-converter.java|tests/rosetta/out/Java/assertions.java|tests/rosetta/out/Java/associative-array-creation.error|tests/rosetta/out/Java/associative-array-creation.java|tests/rosetta/out/Java/associative-array-iteration.error|tests/rosetta/out/Java/associative-array-merging.error|tests/rosetta/out/Java/associative-array-merging.java|tests/rosetta/out/Java/atomic-updates.error|tests/rosetta/out/Java/atomic-updates.java|tests/rosetta/out/Java/attractive-numbers.error|tests/rosetta/out/Java/attractive-numbers.java|tests/rosetta/out/Java/average-loop-length.error|tests/rosetta/out/Java/average-loop-length.java|tests/rosetta/out/Java/averages-arithmetic-mean.error|tests/rosetta/out/Java/averages-arithmetic-mean.java|tests/rosetta/out/Java/averages-mean-time-of-day.error|tests/rosetta/out/Java/averages-median-1.error|tests/rosetta/out/Java/averages-median-1.java|tests/rosetta/out/Java/averages-median-2.error|tests/rosetta/out/Java/averages-median-2.java|tests/rosetta/out/Java/averages-median-3.error|tests/rosetta/out/Java/averages-median-3.java|tests/rosetta/out/Java/averages-mode.error|tests/rosetta/out/Java/averages-mode.java|tests/rosetta/out/Java/averages-pythagorean-means.java|tests/rosetta/out/Java/averages-root-mean-square.java|tests/rosetta/out/Java/averages-simple-moving-average.error|tests/rosetta/out/Java/averages-simple-moving-average.java|tests/rosetta/out/Java/avl-tree.error|tests/rosetta/out/Java/avl-tree.java|tests/rosetta/out/Java/b-zier-curves-intersections.error|tests/rosetta/out/Java/babbage-problem.java|tests/rosetta/out/Java/babylonian-spiral.error|tests/rosetta/out/Java/babylonian-spiral.java|tests/rosetta/out/Java/balanced-ternary.error|tests/rosetta/out/Java/balanced-ternary.java|tests/rosetta/out/Java/barnsley-fern.error|tests/rosetta/out/Java/barnsley-fern.java|tests/rosetta/out/Java/base64-decode-data.error|tests/rosetta/out/Java/base64-decode-data.java|tests/rosetta/out/Java/benfords-law.error|tests/rosetta/out/Java/benfords-law.java|tests/rosetta/out/Java/best-shuffle.error|tests/rosetta/out/Java/best-shuffle.java|tests/rosetta/out/Java/bifid-cipher.error|tests/rosetta/out/Java/bifid-cipher.java|tests/rosetta/out/Java/bin-given-limits.error|tests/rosetta/out/Java/bin-given-limits.java|tests/rosetta/out/Java/binary-digits.error|tests/rosetta/out/Java/binary-digits.java|tests/rosetta/out/Java/binary-strings.error|tests/rosetta/out/Java/bioinformatics-base-count.error|tests/rosetta/out/Java/bioinformatics-base-count.java|tests/rosetta/out/Java/bioinformatics-global-alignment.error|tests/rosetta/out/Java/bioinformatics-global-alignment.java|tests/rosetta/out/Java/bioinformatics-sequence-mutation.error|tests/rosetta/out/Java/bioinformatics-sequence-mutation.java|tests/rosetta/out/Java/biorhythms.error|tests/rosetta/out/Java/biorhythms.java|tests/rosetta/out/Java/bitmap-b-zier-curves-cubic.error|tests/rosetta/out/Java/bitmap-b-zier-curves-cubic.java|tests/rosetta/out/Java/bitmap-b-zier-curves-quadratic.error|tests/rosetta/out/Java/bitmap-b-zier-curves-quadratic.java|tests/rosetta/out/Java/bitmap-bresenhams-line-algorithm.error|tests/rosetta/out/Java/bitmap-flood-fill.error|tests/rosetta/out/Java/bitmap-flood-fill.java|tests/rosetta/out/Java/bitmap-histogram.error|tests/rosetta/out/Java/bitmap-histogram.java|tests/rosetta/out/Java/bitmap-midpoint-circle-algorithm.error|tests/rosetta/out/Java/bitmap-midpoint-circle-algorithm.java|tests/rosetta/out/Java/bitmap-ppm-conversion-through-a-pipe.error|tests/rosetta/out/Java/bitmap-ppm-conversion-through-a-pipe.java|tests/rosetta/out/Java/bitmap-read-a-ppm-file.error|tests/rosetta/out/Java/bitmap-read-a-ppm-file.java|tests/rosetta/out/Java/bitmap-read-an-image-through-a-pipe.error|tests/rosetta/out/Java/bitmap-read-an-image-through-a-pipe.java|tests/rosetta/out/Java/bitmap-write-a-ppm-file.error|tests/rosetta/out/Java/bitmap-write-a-ppm-file.java|tests/rosetta/out/Java/bitmap.error|tests/rosetta/out/Java/bitmap.java|tests/rosetta/out/Java/bitwise-operations.error|tests/rosetta/out/Java/bitwise-operations.java|tests/rosetta/out/Java/blum-integer.error|tests/rosetta/out/Java/blum-integer.java|tests/rosetta/out/Java/boolean-values.error|tests/rosetta/out/Java/boolean-values.java|tests/rosetta/out/Java/box-the-compass.error|tests/rosetta/out/Java/box-the-compass.java|tests/rosetta/out/Java/boyer-moore-string-search.error|tests/rosetta/out/Java/boyer-moore-string-search.java|tests/rosetta/out/Java/brazilian-numbers.error|tests/rosetta/out/Java/brazilian-numbers.java|tests/rosetta/out/Java/break-oo-privacy.java|tests/rosetta/out/Java/burrows-wheeler-transform.error|tests/rosetta/out/Java/burrows-wheeler-transform.java|tests/rosetta/out/Java/caesar-cipher-1.java|tests/rosetta/out/Java/caesar-cipher-2.java|tests/rosetta/out/Java/calculating-the-value-of-e.error|tests/rosetta/out/Java/call-a-foreign-language-function.java|tests/rosetta/out/Java/call-a-function-11.java|tests/rosetta/out/Java/call-a-function-12.java|tests/rosetta/out/Java/call-a-function-5.error|tests/rosetta/out/Java/call-a-function-5.java|tests/rosetta/out/Java/call-a-function-6.java|tests/rosetta/out/Java/call-an-object-method-1.error|tests/rosetta/out/Java/call-an-object-method-1.java|tests/rosetta/out/Java/call-an-object-method-2.error|tests/rosetta/out/Java/call-an-object-method-2.java|tests/rosetta/out/Java/call-an-object-method-3.error|tests/rosetta/out/Java/call-an-object-method-3.java|tests/rosetta/out/Java/call-an-object-method.error|tests/rosetta/out/Java/call-an-object-method.java|tests/rosetta/out/Java/camel-case-and-snake-case.error|tests/rosetta/out/Java/camel-case-and-snake-case.java|tests/rosetta/out/Java/canny-edge-detector.error|tests/rosetta/out/Java/canny-edge-detector.java|tests/rosetta/out/Java/canonicalize-cidr.error|tests/rosetta/out/Java/canonicalize-cidr.java|tests/rosetta/out/Java/cantor-set.error|tests/rosetta/out/Java/carmichael-3-strong-pseudoprimes.error|tests/rosetta/out/Java/carmichael-3-strong-pseudoprimes.java|tests/rosetta/out/Java/cartesian-product-of-two-or-more-lists-1.error|tests/rosetta/out/Java/cartesian-product-of-two-or-more-lists-1.java|tests/rosetta/out/Java/cartesian-product-of-two-or-more-lists-2.error|tests/rosetta/out/Java/cartesian-product-of-two-or-more-lists-2.java|tests/rosetta/out/Java/cartesian-product-of-two-or-more-lists-3.error|tests/rosetta/out/Java/cartesian-product-of-two-or-more-lists-3.java|tests/rosetta/out/Java/cartesian-product-of-two-or-more-lists-4.error|tests/rosetta/out/Java/cartesian-product-of-two-or-more-lists-4.java|tests/rosetta/out/Java/case-sensitivity-of-identifiers.error|tests/rosetta/out/Java/case-sensitivity-of-identifiers.java|tests/rosetta/out/Java/casting-out-nines.error|tests/rosetta/out/Java/casting-out-nines.java|tests/rosetta/out/Java/catalan-numbers-1.error|tests/rosetta/out/Java/catalan-numbers-1.java|tests/rosetta/out/Java/catalan-numbers-2.error|tests/rosetta/out/Java/catalan-numbers-2.java|tests/rosetta/out/Java/catalan-numbers-pascals-triangle.error|tests/rosetta/out/Java/catamorphism.error|tests/rosetta/out/Java/catamorphism.java|tests/rosetta/out/Java/catmull-clark-subdivision-surface.error|tests/rosetta/out/Java/catmull-clark-subdivision-surface.java|tests/rosetta/out/Java/chaocipher.java|tests/rosetta/out/Java/chaos-game.error|tests/rosetta/out/Java/chaos-game.java|tests/rosetta/out/Java/character-codes-1.java|tests/rosetta/out/Java/character-codes-2.java|tests/rosetta/out/Java/character-codes-3.java|tests/rosetta/out/Java/character-codes-4.java|tests/rosetta/out/Java/character-codes-5.java|tests/rosetta/out/Java/chat-server.error|tests/rosetta/out/Java/chat-server.java|tests/rosetta/out/Java/check-that-file-exists.java|tests/rosetta/out/Java/checkpoint-synchronization-1.java|tests/rosetta/out/Java/checkpoint-synchronization-2.java|tests/rosetta/out/Java/checkpoint-synchronization-3.java|tests/rosetta/out/Java/checkpoint-synchronization-4.java|tests/rosetta/out/Java/chernicks-carmichael-numbers.error|tests/rosetta/out/Java/chernicks-carmichael-numbers.java|tests/rosetta/out/Java/cheryls-birthday.error|tests/rosetta/out/Java/cheryls-birthday.java|tests/rosetta/out/Java/chinese-remainder-theorem.error|tests/rosetta/out/Java/chinese-remainder-theorem.java|tests/rosetta/out/Java/chinese-zodiac.error|tests/rosetta/out/Java/chinese-zodiac.java|tests/rosetta/out/Java/cholesky-decomposition-1.error|tests/rosetta/out/Java/cholesky-decomposition-1.java|tests/rosetta/out/Java/cholesky-decomposition.error|tests/rosetta/out/Java/cholesky-decomposition.java|tests/rosetta/out/Java/chowla-numbers.java|tests/rosetta/out/Java/circles-of-given-radius-through-two-points.error|tests/rosetta/out/Java/circles-of-given-radius-through-two-points.java|tests/rosetta/out/Java/circular-primes.error|tests/rosetta/out/Java/circular-primes.java|tests/rosetta/out/Java/csv-data-manipulation.error|tests/rosetta/out/Java/csv-data-manipulation.java|tests/rosetta/out/Java/csv-to-html-translation-1.error|tests/rosetta/out/Java/csv-to-html-translation-1.java|tests/rosetta/out/Java/csv-to-html-translation-2.error|tests/rosetta/out/Java/csv-to-html-translation-2.java|tests/rosetta/out/Java/csv-to-html-translation-3.java|tests/rosetta/out/Java/csv-to-html-translation-4.java|tests/rosetta/out/Java/csv-to-html-translation-5.error|tests/rosetta/out/Java/csv-to-html-translation-5.java|tests/rosetta/out/Java/md5.error|tests/rosetta/out/Java/md5.java

---

## 🔧 Code Patches (Full Diffs)

@@ -22,3 +22,4 @@
 
 - 2025-07-15 07:52 - reduced grouped join rows to avoid unused fields and regenerated TPC-DS Java outputs.
 - 2025-07-15 08:22 - added group cleanup, improved row vars and sum type handling; generated Java code for TPCH queries with update, new q9.java and error logs.
+- 2025-07-16 11:30 - added generic cast fallback to reduce Rosetta .error files.
---FILE---
@@ -2438,7 +2438,11 @@ func (c *Compiler) compilePostfix(p *parser.PostfixExpr) (string, error) {
 				case "boolean":
 					val = fmt.Sprintf("Boolean.parseBoolean(%s)", val)
 				default:
-					return "", fmt.Errorf("unsupported cast to %s", t)
+					if strings.Contains(t, "<") && strings.HasSuffix(t, ">") {
+						val = fmt.Sprintf("(%s)%s", t, val)
+					} else {
+						return "", fmt.Errorf("unsupported cast to %s", t)
+					}
 				}
 			}
 		case op.Index != nil:
---FILE---
@@ -0,0 +1,11 @@
+javac error: exit status 1
+/tmp/TestMochiToJava100-doors-2299396771/001/M100Doors2.java:10: error: incompatible types: String cannot be converted to int
+        int line = "Door " + String.valueOf(current) + " ";
+                                                     ^
+/tmp/TestMochiToJava100-doors-2299396771/001/M100Doors2.java:12: error: incompatible types: String cannot be converted to int
+            line = (int)(line + "Open");
+                        ^
+/tmp/TestMochiToJava100-doors-2299396771/001/M100Doors2.java:17: error: incompatible types: String cannot be converted to int
+            line = (int)(line + "Closed");
+                        ^
+3 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:31:33Z
 // 100-doors-2.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,5 @@
+output mismatch
+-- got --
+O--O----O-------------------------------------------------------------------------------------------
+-- want --
+O--O----O------O--------O----------O------------O--------------O----------------O------------------O
\ No newline at end of file
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:31:33Z
 // 100-doors-3.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,8 @@
+javac error: exit status 1
+/tmp/TestMochiToJava100-doors2503038691/001/M100Doors.java:19: error: bad operand type Object for unary operator '!'
+            doors.set(idx, !doors.get(idx));
+                           ^
+/tmp/TestMochiToJava100-doors2503038691/001/M100Doors.java:27: error: incompatible types: Object cannot be converted to boolean
+            if (doors.get(idx)) {
+                         ^
+2 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:31:34Z
 // 100-doors.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,7 @@
+javac error: exit status 1
+/tmp/TestMochiToJava15-puzzle-solver193679828/001/M15PuzzleSolver.java:10: error: cannot find symbol
+    System.out.println(testpkg.FifteenPuzzleExample());
+                              ^
+  symbol:   method FifteenPuzzleExample()
+  location: class testpkg
+1 error
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:31:35Z
 // 15-puzzle-solver.mochi
 class testpkg {
     static int Add(int a, int b) { return a + b; }
---FILE---
@@ -0,0 +1,27 @@
+javac error: exit status 1
+/tmp/TestMochiToJava4-rings-or-4-squares-puzzle968971638/001/M4RingsOr4SquaresPuzzle.java:28: error: cannot find symbol
+    static Map<String,any> getCombs(int low, int high, boolean unique) {
+                      ^
+  symbol:   class any
+  location: class M4RingsOr4SquaresPuzzle
+/tmp/TestMochiToJava4-rings-or-4-squares-puzzle968971638/001/M4RingsOr4SquaresPuzzle.java:60: error: cannot find symbol
+        return new CountList(count, valid);
+                   ^
+  symbol:   class CountList
+  location: class M4RingsOr4SquaresPuzzle
+/tmp/TestMochiToJava4-rings-or-4-squares-puzzle968971638/001/M4RingsOr4SquaresPuzzle.java:68: error: cannot find symbol
+    Map<String,any> r1 = getCombs(1, 7, true);
+               ^
+  symbol:   class any
+  location: class M4RingsOr4SquaresPuzzle
+/tmp/TestMochiToJava4-rings-or-4-squares-puzzle968971638/001/M4RingsOr4SquaresPuzzle.java:71: error: cannot find symbol
+    Map<String,any> r2 = getCombs(3, 9, true);
+               ^
+  symbol:   class any
+  location: class M4RingsOr4SquaresPuzzle
+/tmp/TestMochiToJava4-rings-or-4-squares-puzzle968971638/001/M4RingsOr4SquaresPuzzle.java:74: error: cannot find symbol
+    Map<String,any> r3 = getCombs(0, 9, false);
+               ^
+  symbol:   class any
+  location: class M4RingsOr4SquaresPuzzle
+5 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:31:35Z
 // 4-rings-or-4-squares-puzzle.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,31 @@
+javac error: exit status 1
+/tmp/TestMochiToJava9-billion-names-of-god-the-integer3642677603/001/M9BillionNamesOfGodTheInteger.java:52: error: incompatible types: Integer cannot be converted to List<Integer>
+            List<Integer> av = a.get(i);
+                                    ^
+/tmp/TestMochiToJava9-billion-names-of-god-the-integer3642677603/001/M9BillionNamesOfGodTheInteger.java:57: error: bad operand types for binary operator '-'
+            int diff = av - bv - borrow;
+                          ^
+  first type:  List<Integer>
+  second type: int
+/tmp/TestMochiToJava9-billion-names-of-god-the-integer3642677603/001/M9BillionNamesOfGodTheInteger.java:74: error: incompatible types: String cannot be converted to Number
+            s = s + ((Number)String.valueOf(a.get(i))).doubleValue();
+                                           ^
+/tmp/TestMochiToJava9-billion-names-of-god-the-integer3642677603/001/M9BillionNamesOfGodTheInteger.java:94: error: incompatible types: Object cannot be converted to List<List<List<Integer>>>
+                List<List<List<Integer>>> val = ((List)cache.get(y - x)).get(minInt(x, y - x));
+                                                                            ^
+/tmp/TestMochiToJava9-billion-names-of-god-the-integer3642677603/001/M9BillionNamesOfGodTheInteger.java:95: error: incompatible types: List<List<List<Integer>>> cannot be converted to List<Integer>
+                row.add(bigAdd(row.get(row.size() - 1), val));
+                                                        ^
+/tmp/TestMochiToJava9-billion-names-of-god-the-integer3642677603/001/M9BillionNamesOfGodTheInteger.java:126: error: incompatible types: String cannot be converted to Number
+            line = ((Number)line + " " + ((Number)r.get(i)).doubleValue()).doubleValue() + " ";
+                            ^
+/tmp/TestMochiToJava9-billion-names-of-god-the-integer3642677603/001/M9BillionNamesOfGodTheInteger.java:126: error: incompatible types: String cannot be converted to Number
+            line = ((Number)line + " " + ((Number)r.get(i)).doubleValue()).doubleValue() + " ";
+                                                       ^
+/tmp/TestMochiToJava9-billion-names-of-god-the-integer3642677603/001/M9BillionNamesOfGodTheInteger.java:136: error: incompatible types: String cannot be converted to Number
+        System.out.println(String.valueOf(num) + " " + ((Number)bigToString(r.get(r.size() - 1))).doubleValue());
+                                                                           ^
+Note: /tmp/TestMochiToJava9-billion-names-of-god-the-integer3642677603/001/M9BillionNamesOfGodTheInteger.java uses unchecked or unsafe operations.
+Note: Recompile with -Xlint:unchecked for details.
+Note: Some messages have been simplified; recompile with -Xdiags:verbose to get full output
+8 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:31:36Z
 // 9-billion-names-of-god-the-integer.mochi
 import java.util.*;
 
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
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:31:37Z
 // 99-bottles-of-beer.mochi
 public class M99BottlesOfBeer {
     static String bottles(int n) {
---FILE---
@@ -0,0 +1,396 @@
+99 bottles of beer on the wall
+99 bottles of beer
+Take one down, pass it around
+98 bottles of beer on the wall
+98 bottles of beer on the wall
+98 bottles of beer
+Take one down, pass it around
+97 bottles of beer on the wall
+97 bottles of beer on the wall
+97 bottles of beer
+Take one down, pass it around
+96 bottles of beer on the wall
+96 bottles of beer on the wall
+96 bottles of beer
+Take one down, pass it around
+95 bottles of beer on the wall
+95 bottles of beer on the wall
+95 bottles of beer
+Take one down, pass it around
+94 bottles of beer on the wall
+94 bottles of beer on the wall
+94 bottles of beer
+Take one down, pass it around
+93 bottles of beer on the wall
+93 bottles of beer on the wall
+93 bottles of beer
+Take one down, pass it around
+92 bottles of beer on the wall
+92 bottles of beer on the wall
+92 bottles of beer
+Take one down, pass it around
+91 bottles of beer on the wall
+91 bottles of beer on the wall
+91 bottles of beer
+Take one down, pass it around
+90 bottles of beer on the wall
+90 bottles of beer on the wall
+90 bottles of beer
+Take one down, pass it around
+89 bottles of beer on the wall
+89 bottles of beer on the wall
+89 bottles of beer
+Take one down, pass it around
+88 bottles of beer on the wall
+88 bottles of beer on the wall
+88 bottles of beer
+Take one down, pass it around
+87 bottles of beer on the wall
+87 bottles of beer on the wall
+87 bottles of beer
+Take one down, pass it around
+86 bottles of beer on the wall
+86 bottles of beer on the wall
+86 bottles of beer
+Take one down, pass it around
+85 bottles of beer on the wall
+85 bottles of beer on the wall
+85 bottles of beer
+Take one down, pass it around
+84 bottles of beer on the wall
+84 bottles of beer on the wall
+84 bottles of beer
+Take one down, pass it around
+83 bottles of beer on the wall
+83 bottles of beer on the wall
+83 bottles of beer
+Take one down, pass it around
+82 bottles of beer on the wall
+82 bottles of beer on the wall
+82 bottles of beer
+Take one down, pass it around
+81 bottles of beer on the wall
+81 bottles of beer on the wall
+81 bottles of beer
+Take one down, pass it around
+80 bottles of beer on the wall
+80 bottles of beer on the wall
+80 bottles of beer
+Take one down, pass it around
+79 bottles of beer on the wall
+79 bottles of beer on the wall
+79 bottles of beer
+Take one down, pass it around
+78 bottles of beer on the wall
+78 bottles of beer on the wall
+78 bottles of beer
+Take one down, pass it around
+77 bottles of beer on the wall
+77 bottles of beer on the wall
+77 bottles of beer
+Take one down, pass it around
+76 bottles of beer on the wall
+76 bottles of beer on the wall
+76 bottles of beer
+Take one down, pass it around
+75 bottles of beer on the wall
+75 bottles of beer on the wall
+75 bottles of beer
+Take one down, pass it around
+74 bottles of beer on the wall
+74 bottles of beer on the wall
+74 bottles of beer
+Take one down, pass it around
+73 bottles of beer on the wall
+73 bottles of beer on the wall
+73 bottles of beer
+Take one down, pass it around
+72 bottles of beer on the wall
+72 bottles of beer on the wall
+72 bottles of beer
+Take one down, pass it around
+71 bottles of beer on the wall
+71 bottles of beer on the wall
+71 bottles of beer
+Take one down, pass it around
+70 bottles of beer on the wall
+70 bottles of beer on the wall
+70 bottles of beer
+Take one down, pass it around
+69 bottles of beer on the wall
+69 bottles of beer on the wall
+69 bottles of beer
+Take one down, pass it around
+68 bottles of beer on the wall
+68 bottles of beer on the wall
+68 bottles of beer
+Take one down, pass it around
+67 bottles of beer on the wall
+67 bottles of beer on the wall
+67 bottles of beer
+Take one down, pass it around
+66 bottles of beer on the wall
+66 bottles of beer on the wall
+66 bottles of beer
+Take one down, pass it around
+65 bottles of beer on the wall
+65 bottles of beer on the wall
+65 bottles of beer
+Take one down, pass it around
+64 bottles of beer on the wall
+64 bottles of beer on the wall
+64 bottles of beer
+Take one down, pass it around
+63 bottles of beer on the wall
+63 bottles of beer on the wall
+63 bottles of beer
+Take one down, pass it around
+62 bottles of beer on the wall
+62 bottles of beer on the wall
+62 bottles of beer
+Take one down, pass it around
+61 bottles of beer on the wall
+61 bottles of beer on the wall
+61 bottles of beer
+Take one down, pass it around
+60 bottles of beer on the wall
+60 bottles of beer on the wall
+60 bottles of beer
+Take one down, pass it around
+59 bottles of beer on the wall
+59 bottles of beer on the wall
+59 bottles of beer
+Take one down, pass it around
+58 bottles of beer on the wall
+58 bottles of beer on the wall
+58 bottles of beer
+Take one down, pass it around
+57 bottles of beer on the wall
+57 bottles of beer on the wall
+57 bottles of beer
+Take one down, pass it around
+56 bottles of beer on the wall
+56 bottles of beer on the wall
+56 bottles of beer
+Take one down, pass it around
+55 bottles of beer on the wall
+55 bottles of beer on the wall
+55 bottles of beer
+Take one down, pass it around
+54 bottles of beer on the wall
+54 bottles of beer on the wall
+54 bottles of beer
+Take one down, pass it around
+53 bottles of beer on the wall
+53 bottles of beer on the wall
+53 bottles of beer
+Take one down, pass it around
+52 bottles of beer on the wall
+52 bottles of beer on the wall
+52 bottles of beer
+Take one down, pass it around
+51 bottles of beer on the wall
+51 bottles of beer on the wall
+51 bottles of beer
+Take one down, pass it around
+50 bottles of beer on the wall
+50 bottles of beer on the wall
+50 bottles of beer
+Take one down, pass it around
+49 bottles of beer on the wall
+49 bottles of beer on the wall
+49 bottles of beer
+Take one down, pass it around
+48 bottles of beer on the wall
+48 bottles of beer on the wall
+48 bottles of beer
+Take one down, pass it around
+47 bottles of beer on the wall
+47 bottles of beer on the wall
+47 bottles of beer
+Take one down, pass it around
+46 bottles of beer on the wall
+46 bottles of beer on the wall
+46 bottles of beer
+Take one down, pass it around
+45 bottles of beer on the wall
+45 bottles of beer on the wall
+45 bottles of beer
+Take one down, pass it around
+44 bottles of beer on the wall
+44 bottles of beer on the wall
+44 bottles of beer
+Take one down, pass it around
+43 bottles of beer on the wall
+43 bottles of beer on the wall
+43 bottles of beer
+Take one down, pass it around
+42 bottles of beer on the wall
+42 bottles of beer on the wall
+42 bottles of beer
+Take one down, pass it around
+41 bottles of beer on the wall
+41 bottles of beer on the wall
+41 bottles of beer
+Take one down, pass it around
+40 bottles of beer on the wall
+40 bottles of beer on the wall
+40 bottles of beer
+Take one down, pass it around
+39 bottles of beer on the wall
+39 bottles of beer on the wall
+39 bottles of beer
+Take one down, pass it around
+38 bottles of beer on the wall
+38 bottles of beer on the wall
+38 bottles of beer
+Take one down, pass it around
+37 bottles of beer on the wall
+37 bottles of beer on the wall
+37 bottles of beer
+Take one down, pass it around
+36 bottles of beer on the wall
+36 bottles of beer on the wall
+36 bottles of beer
+Take one down, pass it around
+35 bottles of beer on the wall
+35 bottles of beer on the wall
+35 bottles of beer
+Take one down, pass it around
+34 bottles of beer on the wall
+34 bottles of beer on the wall
+34 bottles of beer
+Take one down, pass it around
+33 bottles of beer on the wall
+33 bottles of beer on the wall
+33 bottles of beer
+Take one down, pass it around
+32 bottles of beer on the wall
+32 bottles of beer on the wall
+32 bottles of beer
+Take one down, pass it around
+31 bottles of beer on the wall
+31 bottles of beer on the wall
+31 bottles of beer
+Take one down, pass it around
+30 bottles of beer on the wall
+30 bottles of beer on the wall
+30 bottles of beer
+Take one down, pass it around
+29 bottles of beer on the wall
+29 bottles of beer on the wall
+29 bottles of beer
+Take one down, pass it around
+28 bottles of beer on the wall
+28 bottles of beer on the wall
+28 bottles of beer
+Take one down, pass it around
+27 bottles of beer on the wall
+27 bottles of beer on the wall
+27 bottles of beer
+Take one down, pass it around
+26 bottles of beer on the wall
+26 bottles of beer on the wall
+26 bottles of beer
+Take one down, pass it around
+25 bottles of beer on the wall
+25 bottles of beer on the wall
+25 bottles of beer
+Take one down, pass it around
+24 bottles of beer on the wall
+24 bottles of beer on the wall
+24 bottles of beer
+Take one down, pass it around
+23 bottles of beer on the wall
+23 bottles of beer on the wall
+23 bottles of beer
+Take one down, pass it around
+22 bottles of beer on the wall
+22 bottles of beer on the wall
+22 bottles of beer
+Take one down, pass it around
+21 bottles of beer on the wall
+21 bottles of beer on the wall
+21 bottles of beer
+Take one down, pass it around
+20 bottles of beer on the wall
+20 bottles of beer on the wall
+20 bottles of beer
+Take one down, pass it around
+19 bottles of beer on the wall
+19 bottles of beer on the wall
+19 bottles of beer
+Take one down, pass it around
+18 bottles of beer on the wall
+18 bottles of beer on the wall
+18 bottles of beer
+Take one down, pass it around
+17 bottles of beer on the wall
+17 bottles of beer on the wall
+17 bottles of beer
+Take one down, pass it around
+16 bottles of beer on the wall
+16 bottles of beer on the wall
+16 bottles of beer
+Take one down, pass it around
+15 bottles of beer on the wall
+15 bottles of beer on the wall
+15 bottles of beer
+Take one down, pass it around
+14 bottles of beer on the wall
+14 bottles of beer on the wall
+14 bottles of beer
+Take one down, pass it around
+13 bottles of beer on the wall
+13 bottles of beer on the wall
+13 bottles of beer
+Take one down, pass it around
+12 bottles of beer on the wall
+12 bottles of beer on the wall
+12 bottles of beer
+Take one down, pass it around
+11 bottles of beer on the wall
+11 bottles of beer on the wall
+11 bottles of beer
+Take one down, pass it around
+10 bottles of beer on the wall
+10 bottles of beer on the wall
+10 bottles of beer
+Take one down, pass it around
+9 bottles of beer on the wall
+9 bottles of beer on the wall
+9 bottles of beer
+Take one down, pass it around
+8 bottles of beer on the wall
+8 bottles of beer on the wall
+8 bottles of beer
+Take one down, pass it around
+7 bottles of beer on the wall
+7 bottles of beer on the wall
+7 bottles of beer
+Take one down, pass it around
+6 bottles of beer on the wall
+6 bottles of beer on the wall
+6 bottles of beer
+Take one down, pass it around
+5 bottles of beer on the wall
+5 bottles of beer on the wall
+5 bottles of beer
+Take one down, pass it around
+4 bottles of beer on the wall
+4 bottles of beer on the wall
+4 bottles of beer
+Take one down, pass it around
+3 bottles of beer on the wall
+3 bottles of beer on the wall
+3 bottles of beer
+Take one down, pass it around
+2 bottles of beer on the wall
+2 bottles of beer on the wall
+2 bottles of beer
+Take one down, pass it around
+1 bottle of beer on the wall
+1 bottle of beer on the wall
+1 bottle of beer
+Take one down, pass it around
+No more bottles of beer on the wall
\ No newline at end of file
---FILE---
@@ -0,0 +1,17 @@
+javac error: exit status 1
+/tmp/TestMochiToJavaabbreviations-automatic4169279848/001/AbbreviationsAutomatic.java:45: error: incompatible types: String cannot be converted to List<String>
+            List<String> x = xs.get(i);
+                                   ^
+/tmp/TestMochiToJavaabbreviations-automatic4169279848/001/AbbreviationsAutomatic.java:47: error: incompatible types: List<String> cannot be converted to String
+                m.put(x, true);
+                      ^
+/tmp/TestMochiToJavaabbreviations-automatic4169279848/001/AbbreviationsAutomatic.java:48: error: incompatible types: List<String> cannot be converted to String
+                out.add(x);
+                        ^
+/tmp/TestMochiToJavaabbreviations-automatic4169279848/001/AbbreviationsAutomatic.java:84: error: incompatible types: String cannot be converted to Number
+            System.out.println(pad2(l) + "  " + ((Number)lines.get(i)).doubleValue());
+                                                                  ^
+Note: /tmp/TestMochiToJavaabbreviations-automatic4169279848/001/AbbreviationsAutomatic.java uses unchecked or unsafe operations.
+Note: Recompile with -Xlint:unchecked for details.
+Note: Some messages have been simplified; recompile with -Xdiags:verbose to get full output
+4 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:31:38Z
 // abbreviations-automatic.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,52 @@
+javac error: exit status 1
+/tmp/TestMochiToJavaabbreviations-easy1680860767/001/AbbreviationsEasy.java:44: error: incompatible types: String cannot be converted to Number
+            res = res + ((Number)xs.get(i)).doubleValue();
+                                       ^
+/tmp/TestMochiToJavaabbreviations-easy1680860767/001/AbbreviationsEasy.java:56: error: incompatible types: String cannot be converted to List<String>
+            List<String> w = words.get(wi);
+                                      ^
+/tmp/TestMochiToJavaabbreviations-easy1680860767/001/AbbreviationsEasy.java:61: error: incompatible types: String cannot be converted to List<String>
+                List<String> cmd = commands.get(ci);
+                                               ^
+/tmp/TestMochiToJavaabbreviations-easy1680860767/001/AbbreviationsEasy.java:63: error: cannot find symbol
+                    Object c = upper(cmd);
+                               ^
+  symbol:   method upper(List<String>)
+  location: class AbbreviationsEasy
+/tmp/TestMochiToJavaabbreviations-easy1680860767/001/AbbreviationsEasy.java:64: error: cannot find symbol
+                    Object ww = upper(w);
+                                ^
+  symbol:   method upper(List<String>)
+  location: class AbbreviationsEasy
+/tmp/TestMochiToJavaabbreviations-easy1680860767/001/AbbreviationsEasy.java:65: error: cannot find symbol
+                    if (Objects.equals(c.substring(0, wlen), ww)) {
+                                        ^
+  symbol:   method substring(int,int)
+  location: variable c of type Object
+/tmp/TestMochiToJavaabbreviations-easy1680860767/001/AbbreviationsEasy.java:66: error: incompatible types: Object cannot be converted to String
+                        results.add(c);
+                                    ^
+/tmp/TestMochiToJavaabbreviations-easy1680860767/001/AbbreviationsEasy.java:81: error: incompatible types: String cannot be converted to int
+        int table = "Add ALTer  BAckup Bottom  CAppend Change SCHANGE  CInsert CLAst COMPress Copy " + "COUnt COVerlay CURsor DELete CDelete Down DUPlicate Xedit EXPand EXTract Find " + "NFind NFINDUp NFUp CFind FINdup FUp FOrward GET Help HEXType Input POWerinput " + " Join SPlit SPLTJOIN  LOAD  Locate CLocate  LOWercase UPPercase  LPrefix MACRO " + "MErge MODify MOve MSG Next Overlay PARSE PREServe PURge PUT PUTD  Query  QUIT " + "READ  RECover REFRESH RENum REPeat  Replace CReplace  RESet  RESTore  RGTLEFT " + "RIght LEft  SAVE  SET SHift SI  SORT  SOS  STAck STATus  TOP TRAnsfer TypeUp ";
+                    ^
+/tmp/TestMochiToJavaabbreviations-easy1680860767/001/AbbreviationsEasy.java:82: error: incompatible types: int cannot be converted to String
+        List<String> commands = fields(table);
+                                       ^
+/tmp/TestMochiToJavaabbreviations-easy1680860767/001/AbbreviationsEasy.java:88: error: incompatible types: String cannot be converted to List<String>
+            List<String> cmd = commands.get(i);
+                                           ^
+/tmp/TestMochiToJavaabbreviations-easy1680860767/001/AbbreviationsEasy.java:90: error: cannot find symbol
+                String ch = cmd.substring(j, j + 1);
+                               ^
+  symbol:   method substring(int,int)
+  location: variable cmd of type List<String>
+/tmp/TestMochiToJavaabbreviations-easy1680860767/001/AbbreviationsEasy.java:105: error: incompatible types: String cannot be converted to Number
+            out1 = ((Number)out1 + ((Number)padRight(words.get(k), results.get(k).size())).doubleValue()).doubleValue() + " ";
+                            ^
+/tmp/TestMochiToJavaabbreviations-easy1680860767/001/AbbreviationsEasy.java:105: error: cannot find symbol
+            out1 = ((Number)out1 + ((Number)padRight(words.get(k), results.get(k).size())).doubleValue()).doubleValue() + " ";
+                                                                                 ^
+  symbol:   method size()
+  location: class String
+Note: Some messages have been simplified; recompile with -Xdiags:verbose to get full output
+13 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:31:38Z
 // abbreviations-easy.mochi
 import java.util.*;
 
---FILE---
@@ -1 +1,85 @@
-compile error: unsupported cast to List<String>
\ No newline at end of file
+javac error: exit status 1
+/tmp/TestMochiToJavaabbreviations-simple2249550606/001/AbbreviationsSimple.java:81: error: cannot find symbol
+    static Map<String,any> readTable(String table) {
+                      ^
+  symbol:   class any
+  location: class AbbreviationsSimple
+/tmp/TestMochiToJavaabbreviations-simple2249550606/001/AbbreviationsSimple.java:44: error: incompatible types: String cannot be converted to Number
+            res = res + ((Number)xs.get(i)).doubleValue();
+                                       ^
+/tmp/TestMochiToJavaabbreviations-simple2249550606/001/AbbreviationsSimple.java:57: error: cannot find symbol
+        M0123456789 digits = new M0123456789(0, 1, 2, 3, 4, 5, 6, 7, 8, 9);
+        ^
+  symbol:   class M0123456789
+  location: class AbbreviationsSimple
+/tmp/TestMochiToJavaabbreviations-simple2249550606/001/AbbreviationsSimple.java:57: error: cannot find symbol
+        M0123456789 digits = new M0123456789(0, 1, 2, 3, 4, 5, 6, 7, 8, 9);
+                                 ^
+  symbol:   class M0123456789
+  location: class AbbreviationsSimple
+/tmp/TestMochiToJavaabbreviations-simple2249550606/001/AbbreviationsSimple.java:87: error: incompatible types: String cannot be converted to List<String>
+            List<String> cmd = toks.get(i);
+                                       ^
+/tmp/TestMochiToJavaabbreviations-simple2249550606/001/AbbreviationsSimple.java:97: error: incompatible types: List<String> cannot be converted to String
+            cmds.add(cmd);
+                     ^
+/tmp/TestMochiToJavaabbreviations-simple2249550606/001/AbbreviationsSimple.java:100: error: cannot find symbol
+        return new CommandsMins(cmds, mins);
+                   ^
+  symbol:   class CommandsMins
+  location: class AbbreviationsSimple
+/tmp/TestMochiToJavaabbreviations-simple2249550606/001/AbbreviationsSimple.java:106: error: incompatible types: String cannot be converted to List<String>
+            List<String> w = words.get(wi);
+                                      ^
+/tmp/TestMochiToJavaabbreviations-simple2249550606/001/AbbreviationsSimple.java:111: error: incompatible types: String cannot be converted to List<String>
+                List<String> cmd = commands.get(ci);
+                                               ^
+/tmp/TestMochiToJavaabbreviations-simple2249550606/001/AbbreviationsSimple.java:113: error: cannot find symbol
+                    Object c = upper(cmd);
+                               ^
+  symbol:   method upper(List<String>)
+  location: class AbbreviationsSimple
+/tmp/TestMochiToJavaabbreviations-simple2249550606/001/AbbreviationsSimple.java:114: error: cannot find symbol
+                    Object ww = upper(w);
+                                ^
+  symbol:   method upper(List<String>)
+  location: class AbbreviationsSimple
+/tmp/TestMochiToJavaabbreviations-simple2249550606/001/AbbreviationsSimple.java:115: error: cannot find symbol
+                    if (Objects.equals(c.substring(0, wlen), ww)) {
+                                        ^
+  symbol:   method substring(int,int)
+  location: variable c of type Object
+/tmp/TestMochiToJavaabbreviations-simple2249550606/001/AbbreviationsSimple.java:116: error: incompatible types: Object cannot be converted to String
+                        results.add(c);
+                                    ^
+/tmp/TestMochiToJavaabbreviations-simple2249550606/001/AbbreviationsSimple.java:131: error: incompatible types: String cannot be converted to int
+        int table = "" + "add 1  alter 3  backup 2  bottom 1  Cappend 2  change 1  Schange  Cinsert 2  Clast 3 " + "compress 4 copy 2 count 3 Coverlay 3 cursor 3  delete 3 Cdelete 2  down 1  duplicate " + "3 xEdit 1 expand 3 extract 3  find 1 Nfind 2 Nfindup 6 NfUP 3 Cfind 2 findUP 3 fUP 2 " + "forward 2  get  help 1 hexType 4  input 1 powerInput 3  join 1 split 2 spltJOIN load " + "locate 1 Clocate 2 lowerCase 3 upperCase 3 Lprefix 2  macro  merge 2 modify 3 move 2 " + "msg  next 1 overlay 1 parse preserve 4 purge 3 put putD query 1 quit  read recover 3 " + "refresh renum 3 repeat 3 replace 1 Creplace 2 reset 3 restore 4 rgtLEFT right 2 left " + "2  save  set  shift 2  si  sort  sos  stack 3 status 4 top  transfer 3  type 1  up 1 ";
+                    ^
+/tmp/TestMochiToJavaabbreviations-simple2249550606/001/AbbreviationsSimple.java:133: error: cannot find symbol
+        Map<String,any> tbl = readTable(table);
+                   ^
+  symbol:   class any
+  location: class AbbreviationsSimple
+/tmp/TestMochiToJavaabbreviations-simple2249550606/001/AbbreviationsSimple.java:133: error: incompatible types: int cannot be converted to String
+        Map<String,any> tbl = readTable(table);
+                                        ^
+/tmp/TestMochiToJavaabbreviations-simple2249550606/001/AbbreviationsSimple.java:134: error: cannot find symbol
+        List<String> commands = (List<String>)((any)tbl.get("commands"));
+                                                ^
+  symbol:   class any
+  location: class AbbreviationsSimple
+/tmp/TestMochiToJavaabbreviations-simple2249550606/001/AbbreviationsSimple.java:135: error: cannot find symbol
+        List<Integer> mins = (List<Integer>)((any)tbl.get("mins"));
+                                              ^
+  symbol:   class any
+  location: class AbbreviationsSimple
+/tmp/TestMochiToJavaabbreviations-simple2249550606/001/AbbreviationsSimple.java:143: error: cannot find symbol
+                out1 = out1 + ((Number)padRight(words.get(k), results.get(k).size())).doubleValue();
+                                                                            ^
+  symbol:   method size()
+  location: class String
+/tmp/TestMochiToJavaabbreviations-simple2249550606/001/AbbreviationsSimple.java:146: error: incompatible types: String cannot be converted to Number
+                out1 = out1 + ((Number)words.get(k)).doubleValue();
+                                                ^
+Note: Some messages have been simplified; recompile with -Xdiags:verbose to get full output
+20 errors
---FILE---
@@ -0,0 +1,161 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:31:39Z
+// abbreviations-simple.mochi
+import java.util.*;
+
+public class AbbreviationsSimple {
+    static List<String> fields(String s) {
+        List<String> words = Arrays.asList();
+        String cur = "";
+        int i = 0;
+        while (i < s.length()) {
+            String ch = s.substring(i, i + 1);
+            if (Objects.equals(ch, " ") || Objects.equals(ch, "\n") || Objects.equals(ch, "\t")) {
+                if (cur.length() > 0) {
+                    words.add(cur);
+                    cur = "";
+                }
+            }
+            else {
+                cur = cur + ch;
+            }
+            i = (int)(i + 1);
+        }
+        if (cur.length() > 0) {
+            words.add(cur);
+        }
+        return words;
+    }
+    static String padRight(String s, int width) {
+        String out = s;
+        int i = s.length();
+        while (i < width) {
+            out = out + " ";
+            i = (int)(i + 1);
+        }
+        return out;
+    }
+    static String join(List<String> xs, String sep) {
+        String res = "";
+        int i = 0;
+        while (i < xs.size()) {
+            if (i > 0) {
+                res = res + sep;
+            }
+            res = res + ((Number)xs.get(i)).doubleValue();
+            i = (int)(i + 1);
+        }
+        return res;
+    }
+    static int parseIntStr(String str) {
+        int i = 0;
+        boolean neg = false;
+        if (str.length() > 0 && Objects.equals(str.substring(0, 1), "-")) {
+            neg = true;
+            i = (int)(1);
+        }
+        int n = 0;
+        M0123456789 digits = new M0123456789(0, 1, 2, 3, 4, 5, 6, 7, 8, 9);
+        while (i < str.length()) {
+            n = (int)(n * 10 + ((Number)((Map<?,?>)digits).get(str.substring(i, i + 1))).doubleValue());
+            i = (int)(i + 1);
+        }
+        if (neg) {
+            n = (int)(-n);
+        }
+        return n;
+    }
+    static boolean isDigits(String s) {
+        if (Objects.equals(s.length(), 0)) {
+            return false;
+        }
+        int i = 0;
+        while (i < s.length()) {
+            String ch = s.substring(i, i + 1);
+            if (String.valueOf(ch).compareTo(String.valueOf("0")) < 0 || String.valueOf(ch).compareTo(String.valueOf("9")) > 0) {
+                return false;
+            }
+            i = (int)(i + 1);
+        }
+        return true;
+    }
+    static Map<String,any> readTable(String table) {
+        List<String> toks = fields(table);
+        List<String> cmds = Arrays.asList();
+        List<Integer> mins = Arrays.asList();
+        int i = 0;
+        while (i < toks.size()) {
+            List<String> cmd = toks.get(i);
+            int minlen = cmd.size();
+            i = (int)(i + 1);
+            if (i < toks.size() && isDigits(toks.get(i))) {
+                int num = parseIntStr(toks.get(i));
+                if (num >= 1 && num < cmd.size()) {
+                    minlen = (int)(num);
+                    i = (int)(i + 1);
+                }
+            }
+            cmds.add(cmd);
+            mins.add(minlen);
+        }
+        return new CommandsMins(cmds, mins);
+    }
+    static List<String> validate(List<String> commands, List<Integer> mins, List<String> words) {
+        List<String> results = Arrays.asList();
+        int wi = 0;
+        while (wi < words.size()) {
+            List<String> w = words.get(wi);
+            boolean found = false;
+            int wlen = w.size();
+            int ci = 0;
+            while (ci < commands.size()) {
+                List<String> cmd = commands.get(ci);
+                if (!Objects.equals(mins.get(ci), 0) && wlen >= ((Number)mins.get(ci)).doubleValue() && wlen <= cmd.size()) {
+                    Object c = upper(cmd);
+                    Object ww = upper(w);
+                    if (Objects.equals(c.substring(0, wlen), ww)) {
+                        results.add(c);
+                        found = true;
+                        break;
+                    }
+                }
+                ci = (int)(ci + 1);
+            }
+            if (!found) {
+                results.add("*error*");
+            }
+            wi = (int)(wi + 1);
+        }
+        return results;
+    }
+    static void main() {
+        int table = "" + "add 1  alter 3  backup 2  bottom 1  Cappend 2  change 1  Schange  Cinsert 2  Clast 3 " + "compress 4 copy 2 count 3 Coverlay 3 cursor 3  delete 3 Cdelete 2  down 1  duplicate " + "3 xEdit 1 expand 3 extract 3  find 1 Nfind 2 Nfindup 6 NfUP 3 Cfind 2 findUP 3 fUP 2 " + "forward 2  get  help 1 hexType 4  input 1 powerInput 3  join 1 split 2 spltJOIN load " + "locate 1 Clocate 2 lowerCase 3 upperCase 3 Lprefix 2  macro  merge 2 modify 3 move 2 " + "msg  next 1 overlay 1 parse preserve 4 purge 3 put putD query 1 quit  read recover 3 " + "refresh renum 3 repeat 3 replace 1 Creplace 2 reset 3 restore 4 rgtLEFT right 2 left " + "2  save  set  shift 2  si  sort  sos  stack 3 status 4 top  transfer 3  type 1  up 1 ";
+        String sentence = "riG   rePEAT copies  put mo   rest    types   fup.    6\npoweRin";
+        Map<String,any> tbl = readTable(table);
+        List<String> commands = (List<String>)((any)tbl.get("commands"));
+        List<Integer> mins = (List<Integer>)((any)tbl.get("mins"));
+        List<String> words = fields(sentence);
+        List<String> results = validate(commands, mins, words);
+        String out1 = "user words:";
+        int k = 0;
+        while (k < words.size()) {
+            out1 = out1 + " ";
+            if (k < words.size() - 1) {
+                out1 = out1 + ((Number)padRight(words.get(k), results.get(k).size())).doubleValue();
+            }
+            else {
+                out1 = out1 + ((Number)words.get(k)).doubleValue();
+            }
+            k = (int)(k + 1);
+        }
+        System.out.println(out1);
+        System.out.println("full words: " + join(results, " "));
+    }
+    static <T> List<T> append(List<T> list, T item) {
+        List<T> res = new ArrayList<>(list);
+        res.add(item);
+        return res;
+    }
+    public static void main(String[] args) {
+    main();
+    }
+}
---FILE---
@@ -0,0 +1,28 @@
+javac error: exit status 1
+/tmp/TestMochiToJavaabc-problem2576131713/001/AbcProblem.java:32: error: cannot find symbol
+        Object c = lower(word.substring(0, 1));
+                   ^
+  symbol:   method lower(String)
+  location: class AbcProblem
+/tmp/TestMochiToJavaabc-problem2576131713/001/AbcProblem.java:35: error: incompatible types: String cannot be converted to List<String>
+            List<String> b = blks.get(i);
+                                     ^
+/tmp/TestMochiToJavaabc-problem2576131713/001/AbcProblem.java:36: error: cannot find symbol
+            if (Objects.equals(c, lower(((List)b).subList(0, 1))) || Objects.equals(c, lower(((List)b).subList(1, 2)))) {
+                                  ^
+  symbol:   method lower(List)
+  location: class AbcProblem
+/tmp/TestMochiToJavaabc-problem2576131713/001/AbcProblem.java:36: error: cannot find symbol
+            if (Objects.equals(c, lower(((List)b).subList(0, 1))) || Objects.equals(c, lower(((List)b).subList(1, 2)))) {
+                                                                                       ^
+  symbol:   method lower(List)
+  location: class AbcProblem
+/tmp/TestMochiToJavaabc-problem2576131713/001/AbcProblem.java:55: error: incompatible types: Object is not a functional interface
+        return w -> canSpell(w, bl);
+               ^
+/tmp/TestMochiToJavaabc-problem2576131713/001/AbcProblem.java:60: error: cannot find symbol
+            System.out.println(word + " " + String.valueOf(sp(word)));
+                                                           ^
+  symbol:   method sp(String)
+  location: class AbcProblem
+6 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:31:39Z
 // abc-problem.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,24 @@
+javac error: exit status 1
+/tmp/TestMochiToJavaabelian-sandpile-model-identity316807211/001/AbelianSandpileModelIdentity.java:13: error: incompatible types: double cannot be converted to Integer
+            res.add(((Number)a.get(i)).doubleValue() + ((Number)b.get(i)).doubleValue());
+                                                     ^
+/tmp/TestMochiToJavaabelian-sandpile-model-identity316807211/001/AbelianSandpileModelIdentity.java:31: error: incompatible types: double cannot be converted to Integer
+                p.set(i, ((Number)p.get(i)).doubleValue() - 4);
+                                                          ^
+/tmp/TestMochiToJavaabelian-sandpile-model-identity316807211/001/AbelianSandpileModelIdentity.java:32: error: incompatible types: List<Integer> cannot be converted to List<List<Integer>>
+                List<List<Integer>> nbs = neighbors.get(i);
+                                                       ^
+/tmp/TestMochiToJavaabelian-sandpile-model-identity316807211/001/AbelianSandpileModelIdentity.java:34: error: incompatible types: List<Integer> cannot be converted to int
+                    p.set(j, ((Number)p.get(j)).doubleValue() + 1);
+                                            ^
+/tmp/TestMochiToJavaabelian-sandpile-model-identity316807211/001/AbelianSandpileModelIdentity.java:34: error: incompatible types: List<Integer> cannot be converted to int
+                    p.set(j, ((Number)p.get(j)).doubleValue() + 1);
+                          ^
+/tmp/TestMochiToJavaabelian-sandpile-model-identity316807211/001/AbelianSandpileModelIdentity.java:48: error: incompatible types: String cannot be converted to Number
+                s = ((Number)s + ((Number)String.valueOf(p.get(3 * r + c))).doubleValue()).doubleValue() + " ";
+                             ^
+/tmp/TestMochiToJavaabelian-sandpile-model-identity316807211/001/AbelianSandpileModelIdentity.java:48: error: incompatible types: String cannot be converted to Number
+                s = ((Number)s + ((Number)String.valueOf(p.get(3 * r + c))).doubleValue()).doubleValue() + " ";
+                                                        ^
+Note: Some messages have been simplified; recompile with -Xdiags:verbose to get full output
+7 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:31:40Z
 // abelian-sandpile-model-identity.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,19 @@
+javac error: exit status 1
+/tmp/TestMochiToJavaabelian-sandpile-model2389364595/001/AbelianSandpileModel.java:60: error: incompatible types: Object cannot be converted to List<List<Integer>>
+                List<List<Integer>> v = ((List)pile.get(row)).get(col);
+                                                                 ^
+/tmp/TestMochiToJavaabelian-sandpile-model2389364595/001/AbelianSandpileModel.java:61: error: bad operand types for binary operator '>'
+                if (v > 3) {
+                      ^
+  first type:  List<List<Integer>>
+  second type: int
+/tmp/TestMochiToJavaabelian-sandpile-model2389364595/001/AbelianSandpileModel.java:62: error: incompatible types: int cannot be converted to List<List<Integer>>
+                    v = 3;
+                        ^
+/tmp/TestMochiToJavaabelian-sandpile-model2389364595/001/AbelianSandpileModel.java:64: error: incompatible types: List<List<Integer>> cannot be converted to int
+                line = line + ((Number)chars.get(v)).doubleValue();
+                                                 ^
+Note: /tmp/TestMochiToJavaabelian-sandpile-model2389364595/001/AbelianSandpileModel.java uses unchecked or unsafe operations.
+Note: Recompile with -Xlint:unchecked for details.
+Note: Some messages have been simplified; recompile with -Xdiags:verbose to get full output
+4 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:31:40Z
 // abelian-sandpile-model.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,8 @@
+javac error: exit status 1
+/tmp/TestMochiToJavaabstract-type655402896/001/AbstractType.java:36: error: incompatible types: Object cannot be converted to String
+}}).get();
+       ^
+/tmp/TestMochiToJavaabstract-type655402896/001/AbstractType.java:50: error: incompatible types: Object cannot be converted to String
+}}).get();
+       ^
+2 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:31:41Z
 // abstract-type.mochi
 import java.util.function.*;
 
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:31:42Z
 // abundant-deficient-and-perfect-number-classifications.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,8 @@
+type error: error[T007]: argument 3: expected int, got bigint
+  --> /workspace/mochi/tests/rosetta/x/Mochi/abundant-odd-numbers.mochi:41:10
+
+ 41 |   return substring(s, 0, len(s) - 3)
+    |          ^
+
+help:
+  Ensure the argument type matches the function’s signature.
\ No newline at end of file
---FILE---
@@ -0,0 +1,25 @@
+javac error: exit status 1
+/tmp/TestMochiToJavaaccumulator-factory3861949317/001/AccumulatorFactory.java:6: error: cannot find symbol
+    static Object accumulator(any sum) {
+                              ^
+  symbol:   class any
+  location: class AccumulatorFactory
+/tmp/TestMochiToJavaaccumulator-factory3861949317/001/AccumulatorFactory.java:7: error: cannot find symbol
+        List<any> store = Arrays.asList(sum);
+             ^
+  symbol:   class any
+  location: class AccumulatorFactory
+/tmp/TestMochiToJavaaccumulator-factory3861949317/001/AccumulatorFactory.java:8: error: incompatible types: Object is not a functional interface
+        Object add = nv -> {
+                     ^
+/tmp/TestMochiToJavaaccumulator-factory3861949317/001/AccumulatorFactory.java:16: error: cannot find symbol
+        x(5);
+        ^
+  symbol:   method x(int)
+  location: class AccumulatorFactory
+/tmp/TestMochiToJavaaccumulator-factory3861949317/001/AccumulatorFactory.java:18: error: cannot find symbol
+        System.out.println(String.valueOf(x(2.300000)));
+                                          ^
+  symbol:   method x(double)
+  location: class AccumulatorFactory
+5 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:31:43Z
 // accumulator-factory.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,8 @@
+javac error: exit status 1
+/tmp/TestMochiToJavaachilles-numbers3723093916/001/AchillesNumbers.java:115: error: ')' expected
+        for (Number k : (List<Number>)((Map<Integer,Boolean>)achSet).get("keys")()) {
+                                                                                ^
+/tmp/TestMochiToJavaachilles-numbers3723093916/001/AchillesNumbers.java:115: error: -> expected
+        for (Number k : (List<Number>)((Map<Integer,Boolean>)achSet).get("keys")()) {
+                                                                                  ^
+2 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:31:43Z
 // achilles-numbers.mochi
 import java.util.*;
 
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:31:44Z
 // ackermann-function-2.mochi
 public class AckermannFunction2 {
     static int pow(int base, int exp) {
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
+compile error: unsupported cast to bigint
\ No newline at end of file
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:31:44Z
 // ackermann-function.mochi
 public class AckermannFunction {
     static int ackermann(int m, int n) {
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:31:45Z
 // active-directory-connect.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,28 @@
+javac error: exit status 1
+/tmp/TestMochiToJavaactive-directory-search-for-a-user1439642049/001/ActiveDirectorySearchForAUser.java:10: error: cannot find symbol
+        BaseHostPortGroupFilter client = new BaseHostPortGroupFilter("dc=example,dc=com", "ldap.example.com", 389, "(memberUid=%s)");
+        ^
+  symbol:   class BaseHostPortGroupFilter
+  location: class ActiveDirectorySearchForAUser
+/tmp/TestMochiToJavaactive-directory-search-for-a-user1439642049/001/ActiveDirectorySearchForAUser.java:10: error: cannot find symbol
+        BaseHostPortGroupFilter client = new BaseHostPortGroupFilter("dc=example,dc=com", "ldap.example.com", 389, "(memberUid=%s)");
+                                             ^
+  symbol:   class BaseHostPortGroupFilter
+  location: class ActiveDirectorySearchForAUser
+/tmp/TestMochiToJavaactive-directory-search-for-a-user1439642049/001/ActiveDirectorySearchForAUser.java:11: error: cannot find symbol
+        UsernameJohn directory = new UsernameJohn(Arrays.asList("admins", "users"), Arrays.asList("users"));
+        ^
+  symbol:   class UsernameJohn
+  location: class ActiveDirectorySearchForAUser
+/tmp/TestMochiToJavaactive-directory-search-for-a-user1439642049/001/ActiveDirectorySearchForAUser.java:11: error: cannot find symbol
+        UsernameJohn directory = new UsernameJohn(Arrays.asList("admins", "users"), Arrays.asList("users"));
+                                     ^
+  symbol:   class UsernameJohn
+  location: class ActiveDirectorySearchForAUser
+/tmp/TestMochiToJavaactive-directory-search-for-a-user1439642049/001/ActiveDirectorySearchForAUser.java:17: error: incompatible types: String cannot be converted to Number
+                out = ((Number)out + "\"" + ((Number)groups.get(i)).doubleValue()).doubleValue() + "\"";
+                               ^
+/tmp/TestMochiToJavaactive-directory-search-for-a-user1439642049/001/ActiveDirectorySearchForAUser.java:17: error: incompatible types: String cannot be converted to Number
+                out = ((Number)out + "\"" + ((Number)groups.get(i)).doubleValue()).doubleValue() + "\"";
+                                                               ^
+6 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:31:46Z
 // active-directory-search-for-a-user.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,5 @@
+output mismatch
+-- got --
+2.7358829315200374E-8
+-- want --
+2.3894579347670604e-08
\ No newline at end of file
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:31:46Z
 // active-object.mochi
 public class ActiveObject {
     static double sinApprox(double x) {
---FILE---
@@ -0,0 +1,6 @@
+javac error: exit status 1
+/tmp/TestMochiToJavaadditive-primes3210608318/001/AdditivePrimes.java:34: error: incompatible types: int cannot be converted to String
+            x = (int)(Integer.parseInt((x / 10)));
+                                          ^
+Note: Some messages have been simplified; recompile with -Xdiags:verbose to get full output
+1 error
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:31:47Z
 // additive-primes.mochi
 import java.util.*;
 
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:31:48Z
 // address-of-a-variable.mochi
 public class AddressOfAVariable {
     public static void main(String[] args) {
---FILE---
@@ -0,0 +1,9 @@
+javac error: exit status 1
+/tmp/TestMochiToJavaaks-test-for-primes2037673291/001/AksTestForPrimes.java:18: error: incompatible types: int cannot be converted to String
+            coef = (int)(Integer.parseInt((coef * i / (p - i + 1))));
+                                                    ^
+/tmp/TestMochiToJavaaks-test-for-primes2037673291/001/AksTestForPrimes.java:46: error: incompatible types: int cannot be converted to String
+            c = (int)(Integer.parseInt((c * (n - i) / (i + 1))));
+                                                    ^
+Note: Some messages have been simplified; recompile with -Xdiags:verbose to get full output
+2 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:31:49Z
 // aks-test-for-primes.mochi
 import java.util.*;
 
---FILE---
@@ -1 +1,220 @@
-compile error: unsupported cast to Map<String,any>
\ No newline at end of file
+javac error: exit status 1
+/tmp/TestMochiToJavaalgebraic-data-types3427458827/001/AlgebraicDataTypes.java:6: error: cannot find symbol
+    static any tr = null;
+           ^
+  symbol:   class any
+  location: class AlgebraicDataTypes
+/tmp/TestMochiToJavaalgebraic-data-types3427458827/001/AlgebraicDataTypes.java:7: error: cannot find symbol
+    static Map<String,any> node(String cl, any le, int aa, any ri) {
+                                           ^
+  symbol:   class any
+  location: class AlgebraicDataTypes
+/tmp/TestMochiToJavaalgebraic-data-types3427458827/001/AlgebraicDataTypes.java:7: error: cannot find symbol
+    static Map<String,any> node(String cl, any le, int aa, any ri) {
+                                                           ^
+  symbol:   class any
+  location: class AlgebraicDataTypes
+/tmp/TestMochiToJavaalgebraic-data-types3427458827/001/AlgebraicDataTypes.java:7: error: cannot find symbol
+    static Map<String,any> node(String cl, any le, int aa, any ri) {
+                      ^
+  symbol:   class any
+  location: class AlgebraicDataTypes
+/tmp/TestMochiToJavaalgebraic-data-types3427458827/001/AlgebraicDataTypes.java:10: error: cannot find symbol
+    static String treeString(any t) {
+                             ^
+  symbol:   class any
+  location: class AlgebraicDataTypes
+/tmp/TestMochiToJavaalgebraic-data-types3427458827/001/AlgebraicDataTypes.java:17: error: cannot find symbol
+    static any balance(any t) {
+                       ^
+  symbol:   class any
+  location: class AlgebraicDataTypes
+/tmp/TestMochiToJavaalgebraic-data-types3427458827/001/AlgebraicDataTypes.java:17: error: cannot find symbol
+    static any balance(any t) {
+           ^
+  symbol:   class any
+  location: class AlgebraicDataTypes
+/tmp/TestMochiToJavaalgebraic-data-types3427458827/001/AlgebraicDataTypes.java:67: error: cannot find symbol
+    static any ins(any tr, int x) {
+                   ^
+  symbol:   class any
+  location: class AlgebraicDataTypes
+/tmp/TestMochiToJavaalgebraic-data-types3427458827/001/AlgebraicDataTypes.java:67: error: cannot find symbol
+    static any ins(any tr, int x) {
+           ^
+  symbol:   class any
+  location: class AlgebraicDataTypes
+/tmp/TestMochiToJavaalgebraic-data-types3427458827/001/AlgebraicDataTypes.java:79: error: cannot find symbol
+    static any insert(any tr, int x) {
+                      ^
+  symbol:   class any
+  location: class AlgebraicDataTypes
+/tmp/TestMochiToJavaalgebraic-data-types3427458827/001/AlgebraicDataTypes.java:79: error: cannot find symbol
+    static any insert(any tr, int x) {
+           ^
+  symbol:   class any
+  location: class AlgebraicDataTypes
+/tmp/TestMochiToJavaalgebraic-data-types3427458827/001/AlgebraicDataTypes.java:8: error: cannot find symbol
+        return new ClLeAaRi(cl, le, aa, ri);
+                   ^
+  symbol:   class ClLeAaRi
+  location: class AlgebraicDataTypes
+/tmp/TestMochiToJavaalgebraic-data-types3427458827/001/AlgebraicDataTypes.java:14: error: cannot find symbol
+        Map<String,any> m = (Map<String,any>)t;
+                   ^
+  symbol:   class any
+  location: class AlgebraicDataTypes
+/tmp/TestMochiToJavaalgebraic-data-types3427458827/001/AlgebraicDataTypes.java:14: error: cannot find symbol
+        Map<String,any> m = (Map<String,any>)t;
+                                        ^
+  symbol:   class any
+  location: class AlgebraicDataTypes
+/tmp/TestMochiToJavaalgebraic-data-types3427458827/001/AlgebraicDataTypes.java:15: error: incompatible types: String cannot be converted to Number
+        return ((Number)((Number)((Number)((Number)((Number)((Number)((Number)"T(" + ((Number)m.get("cl")).doubleValue()).doubleValue() + ", ").doubleValue() + ((Number)treeString(m.get("le"))).doubleValue()).doubleValue() + ", ").doubleValue() + ((Number)String.valueOf(m.get("aa"))).doubleValue()).doubleValue() + ", ").doubleValue() + ((Number)treeString(m.get("ri"))).doubleValue()).doubleValue() + ")";
+                                                                              ^
+/tmp/TestMochiToJavaalgebraic-data-types3427458827/001/AlgebraicDataTypes.java:15: error: cannot find symbol
+        return ((Number)((Number)((Number)((Number)((Number)((Number)((Number)"T(" + ((Number)m.get("cl")).doubleValue()).doubleValue() + ", ").doubleValue() + ((Number)treeString(m.get("le"))).doubleValue()).doubleValue() + ", ").doubleValue() + ((Number)String.valueOf(m.get("aa"))).doubleValue()).doubleValue() + ", ").doubleValue() + ((Number)treeString(m.get("ri"))).doubleValue()).doubleValue() + ")";
+                                                                                                                                               ^
+  symbol:   method doubleValue()
+  location: class String
+/tmp/TestMochiToJavaalgebraic-data-types3427458827/001/AlgebraicDataTypes.java:15: error: bad operand types for binary operator '+'
+        return ((Number)((Number)((Number)((Number)((Number)((Number)((Number)"T(" + ((Number)m.get("cl")).doubleValue()).doubleValue() + ", ").doubleValue() + ((Number)treeString(m.get("le"))).doubleValue()).doubleValue() + ", ").doubleValue() + ((Number)String.valueOf(m.get("aa"))).doubleValue()).doubleValue() + ", ").doubleValue() + ((Number)treeString(m.get("ri"))).doubleValue()).doubleValue() + ")";
+                                                                                                                                                              ^
+  first type:  Number
+  second type: double
+/tmp/TestMochiToJavaalgebraic-data-types3427458827/001/AlgebraicDataTypes.java:15: error: cannot find symbol
+        return ((Number)((Number)((Number)((Number)((Number)((Number)((Number)"T(" + ((Number)m.get("cl")).doubleValue()).doubleValue() + ", ").doubleValue() + ((Number)treeString(m.get("le"))).doubleValue()).doubleValue() + ", ").doubleValue() + ((Number)String.valueOf(m.get("aa"))).doubleValue()).doubleValue() + ", ").doubleValue() + ((Number)treeString(m.get("ri"))).doubleValue()).doubleValue() + ")";
+                                                                                                                                                                                                                                      ^
+  symbol:   method doubleValue()
+  location: class String
+/tmp/TestMochiToJavaalgebraic-data-types3427458827/001/AlgebraicDataTypes.java:15: error: bad operand types for binary operator '+'
+        return ((Number)((Number)((Number)((Number)((Number)((Number)((Number)"T(" + ((Number)m.get("cl")).doubleValue()).doubleValue() + ", ").doubleValue() + ((Number)treeString(m.get("le"))).doubleValue()).doubleValue() + ", ").doubleValue() + ((Number)String.valueOf(m.get("aa"))).doubleValue()).doubleValue() + ", ").doubleValue() + ((Number)treeString(m.get("ri"))).doubleValue()).doubleValue() + ")";
+                                                                                                                                                                                                                                                     ^
+  first type:  Number
+  second type: double
+/tmp/TestMochiToJavaalgebraic-data-types3427458827/001/AlgebraicDataTypes.java:15: error: cannot find symbol
+        return ((Number)((Number)((Number)((Number)((Number)((Number)((Number)"T(" + ((Number)m.get("cl")).doubleValue()).doubleValue() + ", ").doubleValue() + ((Number)treeString(m.get("le"))).doubleValue()).doubleValue() + ", ").doubleValue() + ((Number)String.valueOf(m.get("aa"))).doubleValue()).doubleValue() + ", ").doubleValue() + ((Number)treeString(m.get("ri"))).doubleValue()).doubleValue() + ")";
+                                                                                                                                                                                                                                                                                                                                 ^
+  symbol:   method doubleValue()
+  location: class String
+/tmp/TestMochiToJavaalgebraic-data-types3427458827/001/AlgebraicDataTypes.java:15: error: bad operand types for binary operator '+'
+        return ((Number)((Number)((Number)((Number)((Number)((Number)((Number)"T(" + ((Number)m.get("cl")).doubleValue()).doubleValue() + ", ").doubleValue() + ((Number)treeString(m.get("le"))).doubleValue()).doubleValue() + ", ").doubleValue() + ((Number)String.valueOf(m.get("aa"))).doubleValue()).doubleValue() + ", ").doubleValue() + ((Number)treeString(m.get("ri"))).doubleValue()).doubleValue() + ")";
+                                                                                                                                                                                                                                                                                                                                                ^
+  first type:  Number
+  second type: double
+/tmp/TestMochiToJavaalgebraic-data-types3427458827/001/AlgebraicDataTypes.java:21: error: cannot find symbol
+        Map<String,any> m = (Map<String,any>)t;
+                   ^
+  symbol:   class any
+  location: class AlgebraicDataTypes
+/tmp/TestMochiToJavaalgebraic-data-types3427458827/001/AlgebraicDataTypes.java:21: error: cannot find symbol
+        Map<String,any> m = (Map<String,any>)t;
+                                        ^
+  symbol:   class any
+  location: class AlgebraicDataTypes
+/tmp/TestMochiToJavaalgebraic-data-types3427458827/001/AlgebraicDataTypes.java:25: error: cannot find symbol
+        Map<String,any> le = m.get("le");
+                   ^
+  symbol:   class any
+  location: class AlgebraicDataTypes
+/tmp/TestMochiToJavaalgebraic-data-types3427458827/001/AlgebraicDataTypes.java:26: error: cannot find symbol
+        Map<String,any> ri = m.get("ri");
+                   ^
+  symbol:   class any
+  location: class AlgebraicDataTypes
+/tmp/TestMochiToJavaalgebraic-data-types3427458827/001/AlgebraicDataTypes.java:28: error: cannot find symbol
+            Map<String,any> leMap = (Map<String,any>)le;
+                       ^
+  symbol:   class any
+  location: class AlgebraicDataTypes
+/tmp/TestMochiToJavaalgebraic-data-types3427458827/001/AlgebraicDataTypes.java:28: error: cannot find symbol
+            Map<String,any> leMap = (Map<String,any>)le;
+                                                ^
+  symbol:   class any
+  location: class AlgebraicDataTypes
+/tmp/TestMochiToJavaalgebraic-data-types3427458827/001/AlgebraicDataTypes.java:30: error: cannot find symbol
+                Map<String,any> lele = leMap.get("le");
+                           ^
+  symbol:   class any
+  location: class AlgebraicDataTypes
+/tmp/TestMochiToJavaalgebraic-data-types3427458827/001/AlgebraicDataTypes.java:32: error: cannot find symbol
+                    Map<String,any> leleMap = (Map<String,any>)lele;
+                               ^
+  symbol:   class any
+  location: class AlgebraicDataTypes
+/tmp/TestMochiToJavaalgebraic-data-types3427458827/001/AlgebraicDataTypes.java:32: error: cannot find symbol
+                    Map<String,any> leleMap = (Map<String,any>)lele;
+                                                          ^
+  symbol:   class any
+  location: class AlgebraicDataTypes
+/tmp/TestMochiToJavaalgebraic-data-types3427458827/001/AlgebraicDataTypes.java:37: error: cannot find symbol
+                Map<String,any> leri = leMap.get("ri");
+                           ^
+  symbol:   class any
+  location: class AlgebraicDataTypes
+/tmp/TestMochiToJavaalgebraic-data-types3427458827/001/AlgebraicDataTypes.java:39: error: cannot find symbol
+                    Map<String,any> leriMap = (Map<String,any>)leri;
+                               ^
+  symbol:   class any
+  location: class AlgebraicDataTypes
+/tmp/TestMochiToJavaalgebraic-data-types3427458827/001/AlgebraicDataTypes.java:39: error: cannot find symbol
+                    Map<String,any> leriMap = (Map<String,any>)leri;
+                                                          ^
+  symbol:   class any
+  location: class AlgebraicDataTypes
+/tmp/TestMochiToJavaalgebraic-data-types3427458827/001/AlgebraicDataTypes.java:47: error: cannot find symbol
+            Map<String,any> riMap = (Map<String,any>)ri;
+                       ^
+  symbol:   class any
+  location: class AlgebraicDataTypes
+/tmp/TestMochiToJavaalgebraic-data-types3427458827/001/AlgebraicDataTypes.java:47: error: cannot find symbol
+            Map<String,any> riMap = (Map<String,any>)ri;
+                                                ^
+  symbol:   class any
+  location: class AlgebraicDataTypes
+/tmp/TestMochiToJavaalgebraic-data-types3427458827/001/AlgebraicDataTypes.java:49: error: cannot find symbol
+                Map<String,any> rile = riMap.get("le");
+                           ^
+  symbol:   class any
+  location: class AlgebraicDataTypes
+/tmp/TestMochiToJavaalgebraic-data-types3427458827/001/AlgebraicDataTypes.java:51: error: cannot find symbol
+                    Map<String,any> rileMap = (Map<String,any>)rile;
+                               ^
+  symbol:   class any
+  location: class AlgebraicDataTypes
+/tmp/TestMochiToJavaalgebraic-data-types3427458827/001/AlgebraicDataTypes.java:51: error: cannot find symbol
+                    Map<String,any> rileMap = (Map<String,any>)rile;
+                                                          ^
+  symbol:   class any
+  location: class AlgebraicDataTypes
+/tmp/TestMochiToJavaalgebraic-data-types3427458827/001/AlgebraicDataTypes.java:56: error: cannot find symbol
+                Map<String,any> riri = riMap.get("ri");
+                           ^
+  symbol:   class any
+  location: class AlgebraicDataTypes
+/tmp/TestMochiToJavaalgebraic-data-types3427458827/001/AlgebraicDataTypes.java:58: error: cannot find symbol
+                    Map<String,any> ririMap = (Map<String,any>)riri;
+                               ^
+  symbol:   class any
+  location: class AlgebraicDataTypes
+/tmp/TestMochiToJavaalgebraic-data-types3427458827/001/AlgebraicDataTypes.java:58: error: cannot find symbol
+                    Map<String,any> ririMap = (Map<String,any>)riri;
+                                                          ^
+  symbol:   class any
+  location: class AlgebraicDataTypes
+/tmp/TestMochiToJavaalgebraic-data-types3427458827/001/AlgebraicDataTypes.java:80: error: cannot find symbol
+        any t = ins(tr, x);
+        ^
+  symbol:   class any
+  location: class AlgebraicDataTypes
+/tmp/TestMochiToJavaalgebraic-data-types3427458827/001/AlgebraicDataTypes.java:84: error: cannot find symbol
+        Map<String,any> m = (Map<String,any>)t;
+                   ^
+  symbol:   class any
+  location: class AlgebraicDataTypes
+/tmp/TestMochiToJavaalgebraic-data-types3427458827/001/AlgebraicDataTypes.java:84: error: cannot find symbol
+        Map<String,any> m = (Map<String,any>)t;
+                                        ^
+  symbol:   class any
+  location: class AlgebraicDataTypes
+44 errors
---FILE---
@@ -0,0 +1,95 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:31:49Z
+// algebraic-data-types.mochi
+import java.util.*;
+
+public class AlgebraicDataTypes {
+    static any tr = null;
+    static Map<String,any> node(String cl, any le, int aa, any ri) {
+        return new ClLeAaRi(cl, le, aa, ri);
+    }
+    static String treeString(any t) {
+        if (Objects.equals(t, null)) {
+            return "E";
+        }
+        Map<String,any> m = (Map<String,any>)t;
+        return ((Number)((Number)((Number)((Number)((Number)((Number)((Number)"T(" + ((Number)m.get("cl")).doubleValue()).doubleValue() + ", ").doubleValue() + ((Number)treeString(m.get("le"))).doubleValue()).doubleValue() + ", ").doubleValue() + ((Number)String.valueOf(m.get("aa"))).doubleValue()).doubleValue() + ", ").doubleValue() + ((Number)treeString(m.get("ri"))).doubleValue()).doubleValue() + ")";
+    }
+    static any balance(any t) {
+        if (Objects.equals(t, null)) {
+            return t;
+        }
+        Map<String,any> m = (Map<String,any>)t;
+        if (!Objects.equals(m.get("cl"), "B")) {
+            return t;
+        }
+        Map<String,any> le = m.get("le");
+        Map<String,any> ri = m.get("ri");
+        if (!Objects.equals(le, null)) {
+            Map<String,any> leMap = (Map<String,any>)le;
+            if (Objects.equals(leMap.get("cl"), "R")) {
+                Map<String,any> lele = leMap.get("le");
+                if (!Objects.equals(lele, null)) {
+                    Map<String,any> leleMap = (Map<String,any>)lele;
+                    if (Objects.equals(leleMap.get("cl"), "R")) {
+                        return node("R", node("B", leleMap.get("le"), leleMap.get("aa"), leleMap.get("ri")), leMap.get("aa"), node("B", leMap.get("ri"), m.get("aa"), ri));
+                    }
+                }
+                Map<String,any> leri = leMap.get("ri");
+                if (!Objects.equals(leri, null)) {
+                    Map<String,any> leriMap = (Map<String,any>)leri;
+                    if (Objects.equals(leriMap.get("cl"), "R")) {
+                        return node("R", node("B", leMap.get("le"), leMap.get("aa"), leriMap.get("le")), leriMap.get("aa"), node("B", leriMap.get("ri"), m.get("aa"), ri));
+                    }
+                }
+            }
+        }
+        if (!Objects.equals(ri, null)) {
+            Map<String,any> riMap = (Map<String,any>)ri;
+            if (Objects.equals(riMap.get("cl"), "R")) {
+                Map<String,any> rile = riMap.get("le");
+                if (!Objects.equals(rile, null)) {
+                    Map<String,any> rileMap = (Map<String,any>)rile;
+                    if (Objects.equals(rileMap.get("cl"), "R")) {
+                        return node("R", node("B", m.get("le"), m.get("aa"), rileMap.get("le")), rileMap.get("aa"), node("B", rileMap.get("ri"), riMap.get("aa"), riMap.get("ri")));
+                    }
+                }
+                Map<String,any> riri = riMap.get("ri");
+                if (!Objects.equals(riri, null)) {
+                    Map<String,any> ririMap = (Map<String,any>)riri;
+                    if (Objects.equals(ririMap.get("cl"), "R")) {
+                        return node("R", node("B", m.get("le"), m.get("aa"), riMap.get("le")), riMap.get("aa"), node("B", ririMap.get("le"), ririMap.get("aa"), ririMap.get("ri")));
+                    }
+                }
+            }
+        }
+        return t;
+    }
+    static any ins(any tr, int x) {
+        if (Objects.equals(tr, null)) {
+            return node("R", null, x, null);
+        }
+        if (x < ((Number)((Map<?,?>)tr).get("aa")).doubleValue()) {
+            return balance(node(((Map<?,?>)tr).get("cl"), ins(((Map<?,?>)tr).get("le"), x), ((Map<?,?>)tr).get("aa"), ((Map<?,?>)tr).get("ri")));
+        }
+        if (x > ((Number)((Map<?,?>)tr).get("aa")).doubleValue()) {
+            return balance(node(((Map<?,?>)tr).get("cl"), ((Map<?,?>)tr).get("le"), ((Map<?,?>)tr).get("aa"), ins(((Map<?,?>)tr).get("ri"), x)));
+        }
+        return tr;
+    }
+    static any insert(any tr, int x) {
+        any t = ins(tr, x);
+        if (Objects.equals(t, null)) {
+            return null;
+        }
+        Map<String,any> m = (Map<String,any>)t;
+        return node("B", m.get("le"), m.get("aa"), m.get("ri"));
+    }
+    public static void main(String[] args) {
+    int i = 1;
+    while (i <= 16) {
+        tr = insert(tr, i);
+        i = (int)(i + 1);
+    }
+    System.out.println(treeString(tr));
+    }
+}
---FILE---
@@ -1 +1,63 @@
-compile error: unsupported cast to List<List<String>>
\ No newline at end of file
+javac error: exit status 1
+/tmp/TestMochiToJavaalign-columns1956472921/001/AlignColumns.java:7: error: cannot find symbol
+    static Map<String,any> f = newFormatter(text);
+                      ^
+  symbol:   class any
+  location: class AlignColumns
+/tmp/TestMochiToJavaalign-columns1956472921/001/AlignColumns.java:54: error: cannot find symbol
+    static Map<String,any> newFormatter(String text) {
+                      ^
+  symbol:   class any
+  location: class AlignColumns
+/tmp/TestMochiToJavaalign-columns1956472921/001/AlignColumns.java:78: error: cannot find symbol
+    static void printFmt(Map<String,any> f, int align) {
+                                    ^
+  symbol:   class any
+  location: class AlignColumns
+/tmp/TestMochiToJavaalign-columns1956472921/001/AlignColumns.java:6: error: incompatible types: String cannot be converted to double
+    static double text = "Given$a$text$file$of$many$lines,$where$fields$within$a$line\n" + "are$delineated$by$a$single$'dollar'$character,$write$a$program\n" + "that$aligns$each$column$of$fields$by$ensuring$that$words$in$each\n" + "column$are$separated$by$at$least$one$space.\n" + "Further,$allow$for$each$word$in$a$column$to$be$either$left\n" + "justified,$right$justified,$or$center$justified$within$its$column.";
+                         ^
+/tmp/TestMochiToJavaalign-columns1956472921/001/AlignColumns.java:7: error: incompatible types: double cannot be converted to String
+    static Map<String,any> f = newFormatter(text);
+                                            ^
+/tmp/TestMochiToJavaalign-columns1956472921/001/AlignColumns.java:50: error: incompatible types: int cannot be converted to String
+        int left = Integer.parseInt((diff / 2));
+                                          ^
+/tmp/TestMochiToJavaalign-columns1956472921/001/AlignColumns.java:60: error: cannot find symbol
+            if (Objects.equals(lines.get(i).size(), 0)) {
+                                           ^
+  symbol:   method size()
+  location: class String
+/tmp/TestMochiToJavaalign-columns1956472921/001/AlignColumns.java:68: error: cannot find symbol
+                int wlen = words.get(j).size();
+                                       ^
+  symbol:   method size()
+  location: class String
+/tmp/TestMochiToJavaalign-columns1956472921/001/AlignColumns.java:76: error: cannot find symbol
+        return new TextWidth(fmtLines, width);
+                   ^
+  symbol:   class TextWidth
+  location: class AlignColumns
+/tmp/TestMochiToJavaalign-columns1956472921/001/AlignColumns.java:79: error: cannot find symbol
+        List<List<String>> lines = (List<List<String>>)((any)f.get("text"));
+                                                         ^
+  symbol:   class any
+  location: class AlignColumns
+/tmp/TestMochiToJavaalign-columns1956472921/001/AlignColumns.java:80: error: cannot find symbol
+        List<Integer> width = (List<Integer>)((any)f.get("width"));
+                                               ^
+  symbol:   class any
+  location: class AlignColumns
+/tmp/TestMochiToJavaalign-columns1956472921/001/AlignColumns.java:83: error: incompatible types: List<String> cannot be converted to List<List<String>>
+            List<List<String>> words = lines.get(i);
+                                                ^
+/tmp/TestMochiToJavaalign-columns1956472921/001/AlignColumns.java:87: error: incompatible types: String cannot be converted to Number
+                line = ((Number)line + ((Number)pad(words.get(j), width.get(j), align)).doubleValue()).doubleValue() + " ";
+                                ^
+/tmp/TestMochiToJavaalign-columns1956472921/001/AlignColumns.java:87: error: incompatible types: List<String> cannot be converted to String
+                line = ((Number)line + ((Number)pad(words.get(j), width.get(j), align)).doubleValue()).doubleValue() + " ";
+                                                             ^
+Note: /tmp/TestMochiToJavaalign-columns1956472921/001/AlignColumns.java uses unchecked or unsafe operations.
+Note: Recompile with -Xlint:unchecked for details.
+Note: Some messages have been simplified; recompile with -Xdiags:verbose to get full output
+14 errors
---FILE---
@@ -0,0 +1,105 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:31:50Z
+// align-columns.mochi
+import java.util.*;
+
+public class AlignColumns {
+    static double text = "Given$a$text$file$of$many$lines,$where$fields$within$a$line\n" + "are$delineated$by$a$single$'dollar'$character,$write$a$program\n" + "that$aligns$each$column$of$fields$by$ensuring$that$words$in$each\n" + "column$are$separated$by$at$least$one$space.\n" + "Further,$allow$for$each$word$in$a$column$to$be$either$left\n" + "justified,$right$justified,$or$center$justified$within$its$column.";
+    static Map<String,any> f = newFormatter(text);
+    static List<String> split(String s, String sep) {
+        List<String> parts = Arrays.asList();
+        String cur = "";
+        int i = 0;
+        while (i < s.length()) {
+            if (sep.length() > 0 && String.valueOf(i + sep.length()).compareTo(String.valueOf(s.length())) <= 0 && Objects.equals(s.substring(i, i + sep.length()), sep)) {
+                parts.add(cur);
+                cur = "";
+                i = (int)(i + sep.length());
+            }
+            else {
+                cur = cur + s.substring(i, i + 1);
+                i = (int)(i + 1);
+            }
+        }
+        parts.add(cur);
+        return parts;
+    }
+    static List<String> rstripEmpty(List<String> words) {
+        int n = words.size();
+        while (n > 0 && Objects.equals(words.get(n - 1), "")) {
+            n = (int)(n - 1);
+        }
+        return ((List)words).subList(0, n);
+    }
+    static String spaces(int n) {
+        String out = "";
+        int i = 0;
+        while (i < n) {
+            out = out + " ";
+            i = (int)(i + 1);
+        }
+        return out;
+    }
+    static String pad(String word, int width, int align) {
+        int diff = width - word.length();
+        if (align == 0) {
+            return word + spaces(diff);
+        }
+        if (align == 2) {
+            return spaces(diff) + word;
+        }
+        int left = Integer.parseInt((diff / 2));
+        int right = diff - left;
+        return spaces(left) + word + spaces(right);
+    }
+    static Map<String,any> newFormatter(String text) {
+        List<String> lines = split(text, "\n");
+        List<List<String>> fmtLines = Arrays.asList();
+        List<Integer> width = Arrays.asList();
+        int i = 0;
+        while (i < lines.size()) {
+            if (Objects.equals(lines.get(i).size(), 0)) {
+                i = (int)(i + 1);
+                continue;
+            }
+            List<String> words = rstripEmpty(split(lines.get(i), "$"));
+            fmtLines.add(words);
+            int j = 0;
+            while (j < words.size()) {
+                int wlen = words.get(j).size();
+                if (Objects.equals(j, width.size())) {
+                    width.add(wlen);
+                }
+                j = (int)(j + 1);
+            }
+            i = (int)(i + 1);
+        }
+        return new TextWidth(fmtLines, width);
+    }
+    static void printFmt(Map<String,any> f, int align) {
+        List<List<String>> lines = (List<List<String>>)((any)f.get("text"));
+        List<Integer> width = (List<Integer>)((any)f.get("width"));
+        int i = 0;
+        while (i < lines.size()) {
+            List<List<String>> words = lines.get(i);
+            String line = "";
+            int j = 0;
+            while (j < words.size()) {
+                line = ((Number)line + ((Number)pad(words.get(j), width.get(j), align)).doubleValue()).doubleValue() + " ";
+                j = (int)(j + 1);
+            }
+            System.out.println(line);
+            i = (int)(i + 1);
+        }
+        System.out.println("");
+    }
+    static <T> List<T> append(List<T> list, T item) {
+        List<T> res = new ArrayList<>(list);
+        res.add(item);
+        return res;
+    }
+    public static void main(String[] args) {
+    printFmt(f, 0);
+    printFmt(f, 1);
+    printFmt(f, 2);
+    }
+}
---FILE---
@@ -1 +1,8 @@
-compile error: unsupported cast to List<Integer>
\ No newline at end of file
+javac error: exit status 1
+/tmp/TestMochiToJavaaliquot-sequence-classifications258502941/001/AliquotSequenceClassifications.java:6: error: integer number too large
+    static int THRESHOLD = 140737488355328;
+                           ^
+/tmp/TestMochiToJavaaliquot-sequence-classifications258502941/001/AliquotSequenceClassifications.java:120: error: integer number too large
+        int big = 15355717786080;
+                  ^
+2 errors
---FILE---
@@ -0,0 +1,132 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:31:50Z
+// aliquot-sequence-classifications.mochi
+import java.util.*;
+
+public class AliquotSequenceClassifications {
+    static int THRESHOLD = 140737488355328;
+    static int indexOf(List<Integer> xs, int value) {
+        int i = 0;
+        while (i < xs.size()) {
+            if (Objects.equals(xs.get(i), value)) {
+                return i;
+            }
+            i = (int)(i + 1);
+        }
+        return 0 - 1;
+    }
+    static boolean contains(List<Integer> xs, int value) {
+        return !Objects.equals(indexOf(xs, value), 0 - 1);
+    }
+    static int maxOf(int a, int b) {
+        if (a > b) {
+            return a;
+        }
+        else {
+            return b;
+        }
+    }
+    static int intSqrt(int n) {
+        if (n == 0) {
+            return 0;
+        }
+        int x = n;
+        double y = (x + 1) / 2;
+        while (y < x) {
+            x = (int)(y);
+            y = (x + n / x) / 2;
+        }
+        return x;
+    }
+    static int sumProperDivisors(int n) {
+        if (n < 2) {
+            return 0;
+        }
+        int sqrt = intSqrt(n);
+        int sum = 1;
+        int i = 2;
+        while (i <= sqrt) {
+            if (Objects.equals(n % i, 0)) {
+                sum = (int)(sum + i + n / i);
+            }
+            i = (int)(i + 1);
+        }
+        if (Objects.equals(sqrt * sqrt, n)) {
+            sum = (int)(sum - sqrt);
+        }
+        return sum;
+    }
+    static Map<String,any> classifySequence(int k) {
+        int last = k;
+        List<Integer> seq = Arrays.asList(k);
+        while (true) {
+            last = (int)(sumProperDivisors(last));
+            seq.add(last);
+            int n = seq.size();
+            String aliquot = "";
+            if (last == 0) {
+                aliquot = "Terminating";
+            }
+            if (!Objects.equals(aliquot, "")) {
+                return new SeqAliquot(seq, aliquot);
+            }
+        }
+        return new SeqAliquot(seq, "");
+    }
+    static String padLeft(int n, int w) {
+        String s = String.valueOf(n);
+        while (s.length() < w) {
+            s = " " + s;
+        }
+        return s;
+    }
+    static String padRight(String s, int w) {
+        String r = s;
+        while (r.length() < w) {
+            r = r + " ";
+        }
+        return r;
+    }
+    static String joinWithCommas(List<Integer> seq) {
+        String s = "[";
+        int i = 0;
+        while (i < seq.size()) {
+            s = s + ((Number)String.valueOf(seq.get(i))).doubleValue();
+            if (i < seq.size() - 1) {
+                s = s + ", ";
+            }
+            i = (int)(i + 1);
+        }
+        s = s + "]";
+        return s;
+    }
+    static void main() {
+        System.out.println("Aliquot classifications - periods for Sociable/Cyclic in square brackets:\n");
+        int k = 1;
+        while (k <= 10) {
+            Map<String,any> res = classifySequence(k);
+            System.out.println(((Number)((Number)padLeft(k, 2) + ": " + ((Number)padRight(String.valueOf(((any)res.get("aliquot"))), 15)).doubleValue()).doubleValue() + " ").doubleValue() + ((Number)joinWithCommas((List<Integer>)((any)res.get("seq")))).doubleValue());
+            k = (int)(k + 1);
+        }
+        System.out.println("");
+        List<Integer> s = new ArrayList<>(Arrays.asList(11, 12, 28, 496, 220, 1184, 12496, 1264460, 790, 909, 562, 1064, 1488));
+        int i = 0;
+        while (i < s.size()) {
+            List<Integer> val = s.get(i);
+            Map<String,any> res = classifySequence(val);
+            System.out.println(((Number)((Number)padLeft(val, 7) + ": " + ((Number)padRight(String.valueOf(((any)res.get("aliquot"))), 15)).doubleValue()).doubleValue() + " ").doubleValue() + ((Number)joinWithCommas((List<Integer>)((any)res.get("seq")))).doubleValue());
+            i = (int)(i + 1);
+        }
+        System.out.println("");
+        int big = 15355717786080;
+        Map<String,any> r = classifySequence(big);
+        System.out.println(((Number)((Number)String.valueOf(big) + ": " + ((Number)padRight(String.valueOf(((any)r.get("aliquot"))), 15)).doubleValue()).doubleValue() + " ").doubleValue() + ((Number)joinWithCommas((List<Integer>)((any)r.get("seq")))).doubleValue());
+    }
+    static <T> List<T> append(List<T> list, T item) {
+        List<T> res = new ArrayList<>(list);
+        res.add(item);
+        return res;
+    }
+    public static void main(String[] args) {
+    main();
+    }
+}
---FILE---
@@ -0,0 +1,7 @@
+run error: exit status 1
+Exception in thread "main" java.lang.UnsupportedOperationException
+	at java.base/java.util.AbstractList.add(AbstractList.java:155)
+	at java.base/java.util.AbstractList.add(AbstractList.java:113)
+	at AlmostPrime.gen(AlmostPrime.java:26)
+	at AlmostPrime.main(AlmostPrime.java:35)
+	at AlmostPrime.main(AlmostPrime.java:45)
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:31:51Z
 // almost-prime.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,23 @@
+javac error: exit status 1
+/tmp/TestMochiToJavaamb2330601706/001/Amb.java:16: error: incompatible types: Object cannot be converted to List<List<String>>
+            List<List<String>> w = ((List)wordsets.get(idx)).get(i);
+                                                                ^
+/tmp/TestMochiToJavaamb2330601706/001/Amb.java:17: error: cannot find symbol
+            if (idx == 0 || Objects.equals(prev.substring(prev.length() - 1, prev.length()), w.substring(0, 1))) {
+                                                                                              ^
+  symbol:   method substring(int,int)
+  location: variable w of type List<List<String>>
+/tmp/TestMochiToJavaamb2330601706/001/Amb.java:18: error: incompatible types: List<List<String>> cannot be converted to String
+                res.set(idx, w);
+                             ^
+/tmp/TestMochiToJavaamb2330601706/001/Amb.java:36: error: incompatible types: String cannot be converted to Number
+            int out = "[" + ((Number)res.get(0)).doubleValue();
+                                            ^
+/tmp/TestMochiToJavaamb2330601706/001/Amb.java:39: error: incompatible types: String cannot be converted to Number
+                out = (int)(out + " " + ((Number)res.get(j)).doubleValue());
+                                                        ^
+/tmp/TestMochiToJavaamb2330601706/001/Amb.java:42: error: incompatible types: String cannot be converted to int
+            out = (int)(out + "]");
+                       ^
+Note: Some messages have been simplified; recompile with -Xdiags:verbose to get full output
+6 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:31:51Z
 // amb.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,22 @@
+javac error: exit status 1
+/tmp/TestMochiToJavaamicable-pairs3338780994/001/AmicablePairs.java:39: error: incompatible types: Integer cannot be converted to List<Integer>
+            List<Integer> m = sums.get(n);
+                                      ^
+/tmp/TestMochiToJavaamicable-pairs3338780994/001/AmicablePairs.java:40: error: bad operand types for binary operator '>'
+            if (m > n && m < 20000 && Objects.equals(n, sums.get(m))) {
+                  ^
+  first type:  List<Integer>
+  second type: int
+/tmp/TestMochiToJavaamicable-pairs3338780994/001/AmicablePairs.java:40: error: bad operand types for binary operator '<'
+            if (m > n && m < 20000 && Objects.equals(n, sums.get(m))) {
+                           ^
+  first type:  List<Integer>
+  second type: int
+/tmp/TestMochiToJavaamicable-pairs3338780994/001/AmicablePairs.java:40: error: incompatible types: List<Integer> cannot be converted to int
+            if (m > n && m < 20000 && Objects.equals(n, sums.get(m))) {
+                                                                 ^
+/tmp/TestMochiToJavaamicable-pairs3338780994/001/AmicablePairs.java:41: error: incompatible types: List<Integer> cannot be converted to int
+                System.out.println("  " + pad(n, 5) + " and " + pad(m, 5));
+                                                                    ^
+Note: Some messages have been simplified; recompile with -Xdiags:verbose to get full output
+5 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:31:52Z
 // amicable-pairs.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,19 @@
+javac error: exit status 1
+/tmp/TestMochiToJavaanagrams-deranged-anagrams2151307515/001/AnagramsDerangedAnagrams.java:19: error: incompatible types: String cannot be converted to List<String>
+                    List<String> tmp = arr.get(j);
+                                              ^
+/tmp/TestMochiToJavaanagrams-deranged-anagrams2151307515/001/AnagramsDerangedAnagrams.java:21: error: incompatible types: List<String> cannot be converted to String
+                    arr.set(j + 1, tmp);
+                                   ^
+/tmp/TestMochiToJavaanagrams-deranged-anagrams2151307515/001/AnagramsDerangedAnagrams.java:30: error: incompatible types: String cannot be converted to Number
+            out = out + ((Number)arr.get(i)).doubleValue();
+                                        ^
+/tmp/TestMochiToJavaanagrams-deranged-anagrams2151307515/001/AnagramsDerangedAnagrams.java:63: error: cannot find symbol
+            for (String c : m.get(k).keySet()) {
+                                    ^
+  symbol:   method keySet()
+  location: interface List<String>
+Note: /tmp/TestMochiToJavaanagrams-deranged-anagrams2151307515/001/AnagramsDerangedAnagrams.java uses unchecked or unsafe operations.
+Note: Recompile with -Xlint:unchecked for details.
+Note: Some messages have been simplified; recompile with -Xdiags:verbose to get full output
+4 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:31:52Z
 // anagrams-deranged-anagrams.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,32 @@
+javac error: exit status 1
+/tmp/TestMochiToJavaanagrams3617712760/001/Anagrams.java:19: error: incompatible types: String cannot be converted to List<String>
+                    List<String> tmp = arr.get(j);
+                                              ^
+/tmp/TestMochiToJavaanagrams3617712760/001/Anagrams.java:21: error: incompatible types: List<String> cannot be converted to String
+                    arr.set(j + 1, tmp);
+                                   ^
+/tmp/TestMochiToJavaanagrams3617712760/001/Anagrams.java:30: error: incompatible types: String cannot be converted to Number
+            out = out + ((Number)arr.get(i)).doubleValue();
+                                        ^
+/tmp/TestMochiToJavaanagrams3617712760/001/Anagrams.java:39: error: incompatible types: String cannot be converted to List<String>
+            List<String> min = tmp.get(0);
+                                      ^
+/tmp/TestMochiToJavaanagrams3617712760/001/Anagrams.java:44: error: incompatible types: String cannot be converted to List<String>
+                    min = tmp.get(i);
+                                 ^
+/tmp/TestMochiToJavaanagrams3617712760/001/Anagrams.java:49: error: incompatible types: List<String> cannot be converted to String
+            res.add(min);
+                    ^
+/tmp/TestMochiToJavaanagrams3617712760/001/Anagrams.java:84: error: incompatible types: String cannot be converted to Number
+                    int line = "[" + ((Number)g.get(0)).doubleValue();
+                                                   ^
+/tmp/TestMochiToJavaanagrams3617712760/001/Anagrams.java:87: error: incompatible types: String cannot be converted to Number
+                        line = (int)(line + " " + ((Number)g.get(i)).doubleValue());
+                                                                ^
+/tmp/TestMochiToJavaanagrams3617712760/001/Anagrams.java:90: error: incompatible types: String cannot be converted to int
+                    line = (int)(line + "]");
+                                ^
+Note: /tmp/TestMochiToJavaanagrams3617712760/001/Anagrams.java uses unchecked or unsafe operations.
+Note: Recompile with -Xlint:unchecked for details.
+Note: Some messages have been simplified; recompile with -Xdiags:verbose to get full output
+9 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:31:54Z
 // anagrams.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,19 @@
+output mismatch
+-- got --
+25.0
+90.0
+175.0
+-175.0
+170.0
+-170.0
+-118.1184
+-80.7109
+-- want --
+25
+90
+175
+-175
+170
+-170
+-118.1184
+-80.7109
\ No newline at end of file
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:31:54Z
 // angle-difference-between-two-bearings-1.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,27 @@
+output mismatch
+-- got --
+25.0
+90.0
+175.0
+-175.0
+170.0
+-170.0
+-118.11840000000001
+-80.71089999999998
+-139.58328299999994
+-72.34391799999867
+-161.50295200000983
+37.29885600000125
+-- want --
+25
+90
+175
+-175
+170
+-170
+-118.11840000000001
+-80.71089999999998
+-139.58328312338563
+-72.34391851868713
+-161.50295230740448
+37.29885558826936
\ No newline at end of file
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:31:55Z
 // angle-difference-between-two-bearings-2.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,113 @@
+output mismatch
+-- got --
+degrees normalized_degs gradians mils radians
+-2.0 -2.0 -2.2222222222222223 -35.55555555555556 -0.03490658888888889
+-1.0 -1.0 -1.1111111111111112 -17.77777777777778 -0.017453294444444444
+0.0 0.0 0.0 0.0 0.0
+1.0 1.0 1.1111111111111112 17.77777777777778 0.017453294444444444
+2.0 2.0 2.2222222222222223 35.55555555555556 0.03490658888888889
+6.283185 6.283185 6.981316666666666 111.70106666666666 0.10966227785391666
+16.0 16.0 17.77777777777778 284.44444444444446 0.2792527111111111
+57.29578 57.29578 63.661977777777786 1018.5916444444446 1.000000118764111
+359.0 359.0 398.8888888888889 6382.222222222223 6.265732705555556
+399.0 39.0 43.333333333333336 693.3333333333334 0.6806784833333334
+6399.0 279.0 310.0 4960.0 4.86946915
+1000000.0 280.0 311.1111111111111 4977.777777777777 4.886922444444444
+
+gradians normalized_grds degrees mils radians
+-2.0 -2.0 -1.8 -32.0 -0.03141593
+-1.0 -1.0 -0.9 -16.0 -0.015707965
+0.0 0.0 0.0 0.0 0.0
+1.0 1.0 0.9 16.0 0.015707965
+2.0 2.0 1.8 32.0 0.03141593
+6.283185 6.283185 5.6548665 100.53096 0.09869605006852498
+16.0 16.0 14.4 256.0 0.25132744
+57.29578 57.29578 51.566202000000004 916.7324800000001 0.9000001068876999
+359.0 359.0 323.1 5744.0 5.639159435
+399.0 399.0 359.1 6384.0 6.267478034999999
+6399.0 399.0 359.1 6384.0 6.267478034999999
+1000000.0 0.0 0.0 0.0 0.0
+
+mils normalized_mils degrees gradians radians
+-2.0 -2.0 -0.1125 -0.125 -0.001963495625
+-1.0 -1.0 -0.05625 -0.0625 -9.817478125E-4
+0.0 0.0 0.0 0.0 0.0
+1.0 1.0 0.05625 0.0625 9.817478125E-4
+2.0 2.0 0.1125 0.125 0.001963495625
+6.283185 6.283185 0.35342915625 0.3926990625 0.0061685031292828115
+16.0 16.0 0.9 1.0 0.015707965
+57.29578 57.29578 3.2228876250000003 3.5809862500000005 0.056250006680481246
+359.0 359.0 20.19375 22.4375 0.3524474646875
+399.0 399.0 22.44375 24.9375 0.39171737718749994
+6399.0 6399.0 359.94375 399.9375 6.2822042521874994
+1000000.0 1600.0 90.0 100.0 1.5707965
+
+radians normalized_rads degrees gradians mils
+-2.0 -2.0 -114.59154639063686 -127.32394043404095 -2037.1830469446552
+-1.0 -1.0 -57.29577319531843 -63.661970217020475 -1018.5915234723276
+0.0 0.0 0.0 0.0 0.0
+1.0 1.0 57.29577319531843 63.661970217020475 1018.5915234723276
+2.0 2.0 114.59154639063686 127.32394043404095 2037.1830469446552
+6.283185 6.283185 359.9999427042268 399.9999363380298 6399.9989814084765
+16.0 3.4336280000000006 196.73237112509486 218.59152347232762 3497.464375557242
+57.29578 0.7471060000000032 42.806015928861754 47.562239920957495 760.9958387353199
+359.0 0.8583980000000162 49.18257711931588 54.647307910350975 874.3569265656156
+399.0 3.159282000000018 181.01350493205302 201.12611659117002 3218.0178654587203
+6399.0 2.7166520000002894 155.65267684262477 172.94741871402755 2767.158699424441
+1000000.0 5.815356000045243 333.1953184286264 370.2170204762516 5923.472327620026
+-- want --
+degrees normalized_degs gradians mils radians
+-2 -2 -2.2222222222222223 -35.55555555555556 -0.03490658503988659
+-1 -1 -1.1111111111111112 -17.77777777777778 -0.017453292519943295
+0 0 0 0 0
+1 1 1.1111111111111112 17.77777777777778 0.017453292519943295
+2 2 2.2222222222222223 35.55555555555556 0.03490658503988659
+6.2831853 6.2831853 6.981317 111.701072 0.10966227099790768
+16 16 17.77777777777778 284.44444444444446 0.2792526803190927
+57.2957795 57.2957795 63.66197722222222 1018.5916355555555 0.9999999997716704
+359 359 398.8888888888889 6382.222222222223 6.265732014659642
+399 39 43.333333333333336 693.3333333333334 0.6806784082777885
+6399 279 310 4960 4.869468613064179
+1e+06 280 311.1111111111111 4977.777777777777 4.886921905584122
+
+gradians normalized_grds degrees mils radians
+-2 -2 -1.8 -32 -0.031415926535897934
+-1 -1 -0.9 -16 -0.015707963267948967
+0 0 0 0 0
+1 1 0.9 16 0.015707963267948967
+2 2 1.8 32 0.031415926535897934
+6.2831853 6.2831853 5.65486677 100.5309648 0.09869604389811691
+16 16 14.4 256 0.25132741228718347
+57.2957795 57.2957795 51.56620155 916.732472 0.8999999997945034
+359 359 323.1 5744 5.639158813193678
+399 399 359.1 6384 6.267477343911637
+6399 399 359.1 6384 6.267477343911637
+1e+06 0 0 0 0
+
+mils normalized_mils degrees gradians radians
+-2 -2 -0.1125 -0.125 -0.001963495408493621
+-1 -1 -0.05625 -0.0625 -0.0009817477042468104
+0 0 0 0 0
+1 1 0.05625 0.0625 0.0009817477042468104
+2 2 0.1125 0.125 0.001963495408493621
+6.2831853 6.2831853 0.353429173125 0.39269908125 0.006168502743632307
+16 16 0.9 1 0.015707963267948967
+57.2957795 57.2957795 3.222887596875 3.58098621875 0.05624999998715646
+359 359 20.19375 22.4375 0.35244742582460487
+399 399 22.44375 24.9375 0.39171733399447733
+6399 6399 359.94375 399.9375 6.282203559475339
+1e+06 1600 90 100 1.5707963267948966
+
+radians normalized_rads degrees gradians mils
+-2 -2 -114.59155902616465 -127.32395447351627 -2037.1832715762603
+-1 -1 -57.29577951308232 -63.66197723675813 -1018.5916357881301
+0 0 0 0 0
+1 1 57.29577951308232 63.66197723675813 1018.5916357881301
+2 2 114.59155902616465 127.32395447351627 2037.1832715762603
+6.2831853 6.2831853 359.99999958864 399.9999995429333 6399.999992686933
+16 3.4336293856408275 196.73247220931717 218.5916357881302 3497.466172610083
+57.2957795 0.7471117353837258 42.80634926218226 47.56261029131362 761.0017646610179
+359 0.8584374907635848 49.184845196553994 54.649827996171105 874.3972479387377
+399 3.1593256476860674 181.01602571984694 201.1289174664966 3218.0626794639456
+6399 2.717357291181216 155.69310421378557 172.9923380153173 2767.877408245077
+1e+06 5.925621140132833 339.51308232311027 377.23675813678915 6035.788130188626
\ No newline at end of file
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:31:55Z
 // angles-geometric-normalization-and-conversion.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,6 @@
+javac error: exit status 1
+/tmp/TestMochiToJavaanimate-a-pendulum1215656394/001/AnimateAPendulum.java:47: error: incompatible types: double cannot be converted to String
+        int pos = Integer.parseInt((10.000000 * sinApprox(phi) + 0.500000));
+                                                               ^
+Note: Some messages have been simplified; recompile with -Xdiags:verbose to get full output
+1 error
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:31:56Z
 // animate-a-pendulum.mochi
 public class AnimateAPendulum {
     static double sinApprox(double x) {
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:31:57Z
 // animation.mochi
 import java.util.*;
 
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:31:57Z
 // anonymous-recursion-1.mochi
 import java.util.*;
 
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:31:58Z
 // anonymous-recursion-2.mochi
 import java.util.*;
 
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:31:58Z
 // anonymous-recursion.mochi
 public class AnonymousRecursion {
     static int fib(int n) {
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
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:00Z
 // append-a-record-to-the-end-of-a-text-file.mochi
 import java.util.*;
 
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:00Z
 // apply-a-callback-to-an-array-1.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,11 @@
+javac error: exit status 1
+/tmp/TestMochiToJavaapply-a-callback-to-an-array-24196928696/001/ApplyACallbackToAnArray2.java:9: error: cannot find symbol
+            f(x);
+            ^
+  symbol:   method f(Integer)
+  location: class ApplyACallbackToAnArray2
+/tmp/TestMochiToJavaapply-a-callback-to-an-array-24196928696/001/ApplyACallbackToAnArray2.java:21: error: incompatible types: Object is not a functional interface
+        each(s, i -> System.out.println(String.valueOf(i * i)));
+        ^
+Note: Some messages have been simplified; recompile with -Xdiags:verbose to get full output
+2 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:01Z
 // apply-a-callback-to-an-array-2.mochi
 import java.util.*;
 import java.util.function.*;
---FILE---
@@ -0,0 +1,12 @@
+javac error: exit status 1
+/tmp/TestMochiToJavaapply-a-digital-filter-direct-form-ii-transposed-799708198/001/ApplyADigitalFilterDirectFormIiTransposed.java:16: error: bad operand types for binary operator '*'
+                tmp = tmp + ((Number)((Number)b.get(j)).doubleValue() * ((Number)input.get(i - j)).doubleValue()).doubleValue();
+                                                                      ^
+  first type:  Number
+  second type: double
+/tmp/TestMochiToJavaapply-a-digital-filter-direct-form-ii-transposed-799708198/001/ApplyADigitalFilterDirectFormIiTransposed.java:21: error: bad operand types for binary operator '*'
+                tmp = tmp - ((Number)((Number)a.get(j + 1)).doubleValue() * ((Number)out.get(i - j - 1)).doubleValue()).doubleValue();
+                                                                          ^
+  first type:  Number
+  second type: double
+2 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:01Z
 // apply-a-digital-filter-direct-form-ii-transposed-.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,12 @@
+javac error: exit status 1
+/tmp/TestMochiToJavaapproximate-equality581902837/001/ApproximateEquality.java:37: error: incompatible types: Double cannot be converted to List<Double>
+            List<Double> a = pair.get(0);
+                                     ^
+/tmp/TestMochiToJavaapproximate-equality581902837/001/ApproximateEquality.java:38: error: incompatible types: Double cannot be converted to List<Double>
+            List<Double> b = pair.get(1);
+                                     ^
+/tmp/TestMochiToJavaapproximate-equality581902837/001/ApproximateEquality.java:39: error: incompatible types: List<Double> cannot be converted to double
+            Object s = (isClose(a, b) ? "≈" : "≉");
+                                ^
+Note: Some messages have been simplified; recompile with -Xdiags:verbose to get full output
+3 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:02Z
 // approximate-equality.mochi
 import java.util.*;
 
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
@@ -0,0 +1,148 @@
+output mismatch
+-- got --
+301.0,300.0
+304.4224356749038,299.2202051823108
+307.4999853148562,297.2702282610421
+309.9350228937882,294.2640110930678
+311.46204308136936,290.3822023742849
+311.86154766654465,285.86395519221657
+310.9719744722708,280.99597768693786
+308.6991464978897,276.09928141031963
+305.0228162312844,271.51416797848344
+299.9999943853944,267.5840699999998
+293.76487946796215,264.6389140779487
+286.52533983117655,262.978699836467
+278.5560380890835,262.8579882638013
+270.1884238172681,264.47196503475
+261.79794909502664,267.9446907152161
+253.78897778859871,273.3200716732982
+246.5779589992177,280.55598585069663
+240.5755138929315,289.52187983027426
+236.16814000483402,300.00002211134324
+233.70026573728296,311.6904569614307
+233.4573887641047,324.21955881692634
+235.65100502870854,337.1519443131774
+240.40598062846814,350.0053629957657
+247.75093877030992,362.2680637636874
+257.61213079018563,373.41802690376693
+269.8111374667561,382.94336541487286
+284.0666088221419,390.3631376897074
+300.00010223527653,395.24777915965615
+317.14592544928337,397.23835487905905
+334.96473874815956,396.0638588328233
+352.86052525295315,391.55583847847436
+370.2004061103833,383.65970300549174
+386.3366645560901,372.4421781567186
+400.63025576995506,358.0944951576594
+412.47502469020407,340.9310410600473
+421.3218386654647,321.38334604686855
+426.70187424965053,299.98943194152537
+428.2483877783944,277.37868557260003
+425.7164609976511,254.25253885261043
+419.0004643137804,231.36131961582905
+408.14934703273445,209.47766458874938
+393.3803829442927,189.36683383429622
+375.09272290510063,171.75410208230937
+353.883107312961,157.28908263600198
+330.56747370289145,146.50630415760426
+306.2141012898226,139.7805274603943
+282.1965618655271,137.27404562339416
+260.2783628132962,138.8714014508741
+242.74613433297358,144.09436977287794
+232.61501231307574,151.9864001683499
+233.93914148114905,160.95060847371266
+252.27281432336957,168.51831851489985
+295.3447731293014,171.0153880252729
+374.03106859431966,163.0801739058994
+503.74243892480615,136.96877332487875
+706.3828229913606,81.55850690025312
+1013.089380661534,-19.072613838005736
+1468.035111230436,-187.65719686733354
+2133.6676983385205,-456.56662195649415
+3097.8786791338034,-871.7607116267432
+4483.7530862454705,-1498.2672847733345
+6462.750874874177,-2427.7360424108897
+9272.429550239876,-3788.7889831353145
+13240.147066647074,-5761.120623571589
+18814.60326628902,-8594.600336104979
+26607.608920484476,-12635.014382312622
+37449.14077587247,-18358.579440503025
+52459.58169956498,-26417.990757444124
+73144.09686295032,-37703.57125836991
+101515.40803447482,-53424.10578373769
+140252.85648266086,-75213.22949912745
+192907.6604340927,-105268.85547882113
+-- want --
+301,300
+304.42243531085825,299.22020533425786
+307.49998469654935,297.270228813004
+309.93502222495556,294.264012244017
+311.46204264234507,290.38220424627
+311.8615477897408,285.8639578078484
+310.971975511966,280.9959809538734
+308.69914879617204,276.0992851140424
+305.02282008226916,271.51417178422014
+300.00000000000114,267.58407346410274
+293.7648869415828,264.6389166685281
+286.52534911649,262.97870096251546
+278.5560489760716,262.8579873115309
+270.18843592217877,264.4719614093949
+261.7979618596091,267.9446838861576
+253.788990490438,273.32006122007306
+246.5779707734342,280.5559715072672
+240.57552376490958,289.52186152487985
+236.1681469330357,299.99999999933107
+233.70026866461313,311.6904314486744
+233.45738667575347,324.2195305717814
+235.65099701393177,337.15191426537797
+240.40596594340232,350.00533232123075
+247.75091689867787,362.2680338548357
+257.61210149863996,373.4179993256322
+269.8111008516673,382.9433418480347
+284.0665653448096,390.3631198617242
+300.0000527429144,395.2477687673872
+317.1458711796032,397.2383535048297
+334.9646813159905,396.0638678578774
+352.86046661804886,391.55585899752595
+370.2003485263394,383.6597357463933
+386.3366105011024,372.4422234093147
+400.6302078609423,358.09455271578076
+412.47498558254284,340.9311101803252
+421.32181094115316,321.3834254276097
+426.70186029710226,299.9895197243855
+428.24838966712423,277.37877936910735
+425.7164803507025,254.25263579709002
+419.0005021797832,231.3614164456794
+408.1494037576201,209.4777577528041
+393.38045803965326,189.36691963017992
+375.0928149055099,171.7541768244786
+353.8832136077109,157.28914285826568
+330.56759031733463,146.506346857256
+306.21422257708537,139.78055039701266
+282.1966800482169,137.27404769463323
+260.2784672857979,138.87138318140092
+242.7462105927966,144.09433397308757
+232.61504033224878,151.98635284984948
+233.93909324706416,160.9505601515988
+252.27265016752114,168.5182860876978
+295.3444363074524,171.01539751113194
+374.0304773724507,163.0802644327232
+503.74147513835294,136.96900294192903
+706.3813156592797,81.5589610081341
+1013.0870827164148,-19.07181032340884
+1468.0316667321783,-187.65586207022585
+2133.6625966151328,-456.56449218394084
+3097.8711910724705,-871.7574061788396
+4483.742176348976,-1498.2622564457847
+6462.735080597329,-2427.7285083059624
+9272.406817379126,-3788.777828535521
+13240.11452600796,-5761.104269165644
+18814.556932267595,-8594.576555623802
+26607.543286318312,-12634.980053413829
+37449.04827277465,-18358.53020623514
+52459.45197736597,-26417.920568513175
+73143.9158376817,-37703.47175723291
+101515.15663295065,-53423.965479756596
+140252.50899472254,-75213.03266891047
+192907.18235886155,-105268.58070662832
+264166.1042448882,-146534.76971642475
\ No newline at end of file
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:02Z
 // archimedean-spiral.mochi
 import java.util.*;
 
---FILE---
@@ -1 +1,82 @@
-compile error: unsupported cast to List<Integer>
\ No newline at end of file
+javac error: exit status 1
+/tmp/TestMochiToJavaarena-storage-pool2414792243/001/ArenaStoragePool.java:9: error: cannot find symbol
+    static Map<String,any> poolGet(List<Integer> p) {
+                      ^
+  symbol:   class any
+  location: class ArenaStoragePool
+/tmp/TestMochiToJavaarena-storage-pool2414792243/001/ArenaStoragePool.java:12: error: cannot find symbol
+            return new PoolVal(p, 0);
+                       ^
+  symbol:   class PoolVal
+  location: class ArenaStoragePool
+/tmp/TestMochiToJavaarena-storage-pool2414792243/001/ArenaStoragePool.java:15: error: incompatible types: Integer cannot be converted to List<Integer>
+        List<Integer> v = p.get(idx);
+                               ^
+/tmp/TestMochiToJavaarena-storage-pool2414792243/001/ArenaStoragePool.java:17: error: cannot find symbol
+        return new PoolVal(p, v);
+                   ^
+  symbol:   class PoolVal
+  location: class ArenaStoragePool
+/tmp/TestMochiToJavaarena-storage-pool2414792243/001/ArenaStoragePool.java:31: error: cannot find symbol
+        Map<String,any> res1 = poolGet(pool);
+                   ^
+  symbol:   class any
+  location: class ArenaStoragePool
+/tmp/TestMochiToJavaarena-storage-pool2414792243/001/ArenaStoragePool.java:32: error: cannot find symbol
+        pool = (List<Integer>)((any)res1.get("pool"));
+                                ^
+  symbol:   class any
+  location: class ArenaStoragePool
+/tmp/TestMochiToJavaarena-storage-pool2414792243/001/ArenaStoragePool.java:33: error: cannot find symbol
+        i = (int)(Integer.parseInt(((any)res1.get("val"))));
+                                     ^
+  symbol:   class any
+  location: class ArenaStoragePool
+/tmp/TestMochiToJavaarena-storage-pool2414792243/001/ArenaStoragePool.java:34: error: cannot find symbol
+        Map<String,any> res2 = poolGet(pool);
+                   ^
+  symbol:   class any
+  location: class ArenaStoragePool
+/tmp/TestMochiToJavaarena-storage-pool2414792243/001/ArenaStoragePool.java:35: error: cannot find symbol
+        pool = (List<Integer>)((any)res2.get("pool"));
+                                ^
+  symbol:   class any
+  location: class ArenaStoragePool
+/tmp/TestMochiToJavaarena-storage-pool2414792243/001/ArenaStoragePool.java:36: error: cannot find symbol
+        j = (int)(Integer.parseInt(((any)res2.get("val"))));
+                                     ^
+  symbol:   class any
+  location: class ArenaStoragePool
+/tmp/TestMochiToJavaarena-storage-pool2414792243/001/ArenaStoragePool.java:45: error: cannot find symbol
+        Map<String,any> res3 = poolGet(pool);
+                   ^
+  symbol:   class any
+  location: class ArenaStoragePool
+/tmp/TestMochiToJavaarena-storage-pool2414792243/001/ArenaStoragePool.java:46: error: cannot find symbol
+        pool = (List<Integer>)((any)res3.get("pool"));
+                                ^
+  symbol:   class any
+  location: class ArenaStoragePool
+/tmp/TestMochiToJavaarena-storage-pool2414792243/001/ArenaStoragePool.java:47: error: cannot find symbol
+        i = (int)(Integer.parseInt(((any)res3.get("val"))));
+                                     ^
+  symbol:   class any
+  location: class ArenaStoragePool
+/tmp/TestMochiToJavaarena-storage-pool2414792243/001/ArenaStoragePool.java:48: error: cannot find symbol
+        Map<String,any> res4 = poolGet(pool);
+                   ^
+  symbol:   class any
+  location: class ArenaStoragePool
+/tmp/TestMochiToJavaarena-storage-pool2414792243/001/ArenaStoragePool.java:49: error: cannot find symbol
+        pool = (List<Integer>)((any)res4.get("pool"));
+                                ^
+  symbol:   class any
+  location: class ArenaStoragePool
+/tmp/TestMochiToJavaarena-storage-pool2414792243/001/ArenaStoragePool.java:50: error: cannot find symbol
+        j = (int)(Integer.parseInt(((any)res4.get("val"))));
+                                     ^
+  symbol:   class any
+  location: class ArenaStoragePool
+Note: /tmp/TestMochiToJavaarena-storage-pool2414792243/001/ArenaStoragePool.java uses unchecked or unsafe operations.
+Note: Recompile with -Xlint:unchecked for details.
+16 errors
---FILE---
@@ -0,0 +1,63 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:03Z
+// arena-storage-pool.mochi
+import java.util.*;
+
+public class ArenaStoragePool {
+    static List<Integer> poolPut(List<Integer> p, int x) {
+        return append(p, x);
+    }
+    static Map<String,any> poolGet(List<Integer> p) {
+        if (Objects.equals(p.size(), 0)) {
+            System.out.println("pool empty");
+            return new PoolVal(p, 0);
+        }
+        int idx = p.size() - 1;
+        List<Integer> v = p.get(idx);
+        p = ((List)p).subList(0, idx);
+        return new PoolVal(p, v);
+    }
+    static List<Integer> clearPool(List<Integer> p) {
+        return Arrays.asList();
+    }
+    static void main() {
+        List<Integer> pool = Arrays.asList();
+        int i = 1;
+        int j = 2;
+        System.out.println(String.valueOf(i + j));
+        pool = poolPut(pool, i);
+        pool = poolPut(pool, j);
+        i = (int)(0);
+        j = (int)(0);
+        Map<String,any> res1 = poolGet(pool);
+        pool = (List<Integer>)((any)res1.get("pool"));
+        i = (int)(Integer.parseInt(((any)res1.get("val"))));
+        Map<String,any> res2 = poolGet(pool);
+        pool = (List<Integer>)((any)res2.get("pool"));
+        j = (int)(Integer.parseInt(((any)res2.get("val"))));
+        i = (int)(4);
+        j = (int)(5);
+        System.out.println(String.valueOf(i + j));
+        pool = poolPut(pool, i);
+        pool = poolPut(pool, j);
+        i = (int)(0);
+        j = (int)(0);
+        pool = clearPool(pool);
+        Map<String,any> res3 = poolGet(pool);
+        pool = (List<Integer>)((any)res3.get("pool"));
+        i = (int)(Integer.parseInt(((any)res3.get("val"))));
+        Map<String,any> res4 = poolGet(pool);
+        pool = (List<Integer>)((any)res4.get("pool"));
+        j = (int)(Integer.parseInt(((any)res4.get("val"))));
+        i = (int)(7);
+        j = (int)(8);
+        System.out.println(String.valueOf(i + j));
+    }
+    static <T> List<T> append(List<T> list, T item) {
+        List<T> res = new ArrayList<>(list);
+        res.add(item);
+        return res;
+    }
+    public static void main(String[] args) {
+    main();
+    }
+}
---FILE---
@@ -1,8 +1,14 @@
-parse error: error[P040]: /workspace/mochi/tests/rosetta/x/Mochi/arithmetic-complex.mochi:1:1: lexer: invalid input text "# Mochi implemen..."
-  --> /workspace/mochi/tests/rosetta/x/Mochi/arithmetic-complex.mochi:1:1
-
-  1 | # Mochi implementation of Rosetta "Arithmetic/Complex" task
-    | ^
-
-help:
-  String literals must be properly closed with a `"`.
\ No newline at end of file
+javac error: exit status 1
+/tmp/TestMochiToJavaarithmetic-complex962223138/001/ArithmeticComplex.java:41: error: incompatible types: String cannot be converted to int
+        int s = "(" + String.valueOf(a.re);
+                    ^
+/tmp/TestMochiToJavaarithmetic-complex962223138/001/ArithmeticComplex.java:43: error: incompatible types: String cannot be converted to int
+            s = (int)(s + "+" + String.valueOf(a.im) + "i)");
+                     ^
+/tmp/TestMochiToJavaarithmetic-complex962223138/001/ArithmeticComplex.java:46: error: incompatible types: String cannot be converted to int
+            s = (int)(s + String.valueOf(a.im) + "i)");
+                     ^
+/tmp/TestMochiToJavaarithmetic-complex962223138/001/ArithmeticComplex.java:48: error: incompatible types: int cannot be converted to String
+        return s;
+               ^
+4 errors
---FILE---
@@ -0,0 +1,59 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:03Z
+// arithmetic-complex.mochi
+import java.util.*;
+
+class Complex {
+    double re;
+    double im;
+    Complex(double re, double im) {
+        this.re = re;
+        this.im = im;
+    }
+    @Override public boolean equals(Object o) {
+        if (this == o) return true;
+        if (!(o instanceof Complex other)) return false;
+        return Objects.equals(this.re, other.re) && Objects.equals(this.im, other.im);
+    }
+    @Override public int hashCode() {
+        return Objects.hash(re, im);
+    }
+}
+public class ArithmeticComplex {
+    static Complex a = new Complex(1.000000, 1.000000);
+    static Complex b = new Complex(3.141590, 1.250000);
+    static Complex add(Complex a, Complex b) {
+        return new Complex(a.re + b.re, a.im + b.im);
+    }
+    static Complex mul(Complex a, Complex b) {
+        return new Complex(a.re * b.re - a.im * b.im, a.re * b.im + a.im * b.re);
+    }
+    static Complex neg(Complex a) {
+        return new Complex(-a.re, -a.im);
+    }
+    static Complex inv(Complex a) {
+        double denom = a.re * a.re + a.im * a.im;
+        return new Complex(a.re / denom, -a.im / denom);
+    }
+    static Complex conj(Complex a) {
+        return new Complex(a.re, -a.im);
+    }
+    static String cstr(Complex a) {
+        int s = "(" + String.valueOf(a.re);
+        if (a.im >= 0) {
+            s = (int)(s + "+" + String.valueOf(a.im) + "i)");
+        }
+        else {
+            s = (int)(s + String.valueOf(a.im) + "i)");
+        }
+        return s;
+    }
+    public static void main(String[] args) {
+    System.out.println("a:       " + cstr(a));
+    System.out.println("b:       " + cstr(b));
+    System.out.println("a + b:   " + cstr(add(a, b)));
+    System.out.println("a * b:   " + cstr(mul(a, b)));
+    System.out.println("-a:      " + cstr(neg(a)));
+    System.out.println("1 / a:   " + cstr(inv(a)));
+    System.out.println("a̅:       " + cstr(conj(a)));
+    }
+}
---FILE---
@@ -0,0 +1,35 @@
+javac error: exit status 1
+/tmp/TestMochiToJavaarithmetic-derivative4030125349/001/ArithmeticDerivative.java:11: error: incompatible types: int cannot be converted to String
+            x = (int)(Integer.parseInt((x / 2)));
+                                          ^
+/tmp/TestMochiToJavaarithmetic-derivative4030125349/001/ArithmeticDerivative.java:17: error: incompatible types: int cannot be converted to String
+                x = (int)(Integer.parseInt((x / p)));
+                                              ^
+/tmp/TestMochiToJavaarithmetic-derivative4030125349/001/ArithmeticDerivative.java:44: error: incompatible types: double cannot be converted to String
+            factors = primeFactors(Integer.parseInt((n)));
+                                                     ^
+/tmp/TestMochiToJavaarithmetic-derivative4030125349/001/ArithmeticDerivative.java:47: error: incompatible types: double cannot be converted to String
+            int g = Integer.parseInt((n / 100.000000));
+                                        ^
+/tmp/TestMochiToJavaarithmetic-derivative4030125349/001/ArithmeticDerivative.java:61: error: incompatible types: Integer cannot be converted to List
+        double d = n / ((Number)(Double.parseDouble(String.valueOf(((List)factors.get(0)))))).doubleValue();
+                                                                                     ^
+/tmp/TestMochiToJavaarithmetic-derivative4030125349/001/ArithmeticDerivative.java:62: error: incompatible types: Integer cannot be converted to List
+        return ((Number)D(d) * ((Number)(Double.parseDouble(String.valueOf(((List)factors.get(0)))))).doubleValue()).doubleValue() + d;
+                                                                                             ^
+/tmp/TestMochiToJavaarithmetic-derivative4030125349/001/ArithmeticDerivative.java:62: error: bad operand types for binary operator '*'
+        return ((Number)D(d) * ((Number)(Double.parseDouble(String.valueOf(((List)factors.get(0)))))).doubleValue()).doubleValue() + d;
+                             ^
+  first type:  Number
+  second type: double
+/tmp/TestMochiToJavaarithmetic-derivative4030125349/001/ArithmeticDerivative.java:75: error: incompatible types: double cannot be converted to String
+            vals.add(Integer.parseInt((D(Double.parseDouble(String.valueOf(n))))));
+                                        ^
+/tmp/TestMochiToJavaarithmetic-derivative4030125349/001/ArithmeticDerivative.java:83: error: incompatible types: String cannot be converted to Number
+                line = line + ((Number)pad(vals.get(i + j))).doubleValue();
+                                          ^
+/tmp/TestMochiToJavaarithmetic-derivative4030125349/001/ArithmeticDerivative.java:100: error: incompatible types: String cannot be converted to int
+            int res = String.valueOf(m) + repeat("0", m - 1);
+                                        ^
+Note: Some messages have been simplified; recompile with -Xdiags:verbose to get full output
+10 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:04Z
 // arithmetic-derivative.mochi
 import java.util.*;
 
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:05Z
 // arithmetic-geometric-mean-calculate-pi.mochi
 public class ArithmeticGeometricMeanCalculatePi {
     static double abs(double x) {
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:06Z
 // arithmetic-geometric-mean.mochi
 public class ArithmeticGeometricMean {
     static double abs(double x) {
---FILE---
@@ -0,0 +1,6 @@
+javac error: exit status 1
+/tmp/TestMochiToJavaarithmetic-integer-1911273199/001/ArithmeticInteger1.java:10: error: incompatible types: int cannot be converted to String
+        System.out.println(String.valueOf(a) + " / " + String.valueOf(b) + " = " + String.valueOf(Integer.parseInt((a / b))));
+                                                                                                                      ^
+Note: Some messages have been simplified; recompile with -Xdiags:verbose to get full output
+1 error
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:07Z
 // arithmetic-integer-1.mochi
 public class ArithmeticInteger1 {
     static void main() {
---FILE---
@@ -0,0 +1,6 @@
+javac error: exit status 1
+/tmp/TestMochiToJavaarithmetic-integer-22306195380/001/ArithmeticInteger2.java:10: error: incompatible types: int cannot be converted to String
+        System.out.println(String.valueOf(a) + " quo " + String.valueOf(b) + " = " + String.valueOf(Integer.parseInt((a / b))));
+                                                                                                                        ^
+Note: Some messages have been simplified; recompile with -Xdiags:verbose to get full output
+1 error
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:07Z
 // arithmetic-integer-2.mochi
 public class ArithmeticInteger2 {
     static void main() {
---FILE---
@@ -0,0 +1,44 @@
+javac error: exit status 1
+/tmp/TestMochiToJavaarithmetic-numbers2867678723/001/ArithmeticNumbers.java:68: error: incompatible types: int cannot be converted to String
+            int mid = Integer.parseInt(((lo + hi) / 2));
+                                                  ^
+/tmp/TestMochiToJavaarithmetic-numbers2867678723/001/ArithmeticNumbers.java:94: error: incompatible types: Integer cannot be converted to List<Integer>
+                    List<Integer> p = spf.get(x);
+                                             ^
+/tmp/TestMochiToJavaarithmetic-numbers2867678723/001/ArithmeticNumbers.java:96: error: incompatible types: int cannot be converted to List<Integer>
+                        p = x;
+                            ^
+/tmp/TestMochiToJavaarithmetic-numbers2867678723/001/ArithmeticNumbers.java:101: error: bad operand types for binary operator '%'
+                    while (Objects.equals(x % p, 0)) {
+                                            ^
+  first type:  int
+  second type: List<Integer>
+/tmp/TestMochiToJavaarithmetic-numbers2867678723/001/ArithmeticNumbers.java:102: error: bad operand types for binary operator '/'
+                        x = (int)(x / p);
+                                    ^
+  first type:  int
+  second type: List<Integer>
+/tmp/TestMochiToJavaarithmetic-numbers2867678723/001/ArithmeticNumbers.java:104: error: bad operand types for binary operator '+'
+                        sum = (int)(sum + power);
+                                        ^
+  first type:  int
+  second type: List<Integer>
+/tmp/TestMochiToJavaarithmetic-numbers2867678723/001/ArithmeticNumbers.java:105: error: bad operand types for binary operator '*'
+                        power = power * p;
+                                      ^
+  first type:  List<Integer>
+  second type: List<Integer>
+/tmp/TestMochiToJavaarithmetic-numbers2867678723/001/ArithmeticNumbers.java:129: error: incompatible types: String cannot be converted to Number
+                line = line + ((Number)pad3(arr.get(i + j))).doubleValue();
+                                           ^
+/tmp/TestMochiToJavaarithmetic-numbers2867678723/001/ArithmeticNumbers.java:139: error: incompatible types: Integer cannot be converted to List<Integer>
+            List<Integer> last = arr.get(x - 1);
+                                        ^
+/tmp/TestMochiToJavaarithmetic-numbers2867678723/001/ArithmeticNumbers.java:140: error: incompatible types: List<Integer> cannot be converted to int
+            String lastc = commatize(last);
+                                     ^
+/tmp/TestMochiToJavaarithmetic-numbers2867678723/001/ArithmeticNumbers.java:142: error: incompatible types: List<Integer> cannot be converted to int
+            int pc = primeCount(primes, last, spf);
+                                        ^
+Note: Some messages have been simplified; recompile with -Xdiags:verbose to get full output
+11 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:08Z
 // arithmetic-numbers.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,5 @@
+javac error: exit status 1
+/tmp/TestMochiToJavaarithmetic-rational2682392586/001/ArithmeticRational.java:17: error: incompatible types: possible lossy conversion from double to int
+                return mid;
+                       ^
+1 error
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:08Z
 // arithmetic-rational.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,42 @@
+javac error: exit status 1
+/tmp/TestMochiToJavaarray-concatenation860771291/001/ArrayConcatenation.java:18: error: cannot find symbol
+    static List<any> concatAny(List<any> a, List<any> b) {
+                                    ^
+  symbol:   class any
+  location: class ArrayConcatenation
+/tmp/TestMochiToJavaarray-concatenation860771291/001/ArrayConcatenation.java:18: error: cannot find symbol
+    static List<any> concatAny(List<any> a, List<any> b) {
+                                                 ^
+  symbol:   class any
+  location: class ArrayConcatenation
+/tmp/TestMochiToJavaarray-concatenation860771291/001/ArrayConcatenation.java:18: error: cannot find symbol
+    static List<any> concatAny(List<any> a, List<any> b) {
+                ^
+  symbol:   class any
+  location: class ArrayConcatenation
+/tmp/TestMochiToJavaarray-concatenation860771291/001/ArrayConcatenation.java:19: error: cannot find symbol
+        List<any> out = Arrays.asList();
+             ^
+  symbol:   class any
+  location: class ArrayConcatenation
+/tmp/TestMochiToJavaarray-concatenation860771291/001/ArrayConcatenation.java:20: error: cannot find symbol
+        for (any v : a) {
+             ^
+  symbol:   class any
+  location: class ArrayConcatenation
+/tmp/TestMochiToJavaarray-concatenation860771291/001/ArrayConcatenation.java:23: error: cannot find symbol
+        for (any v : b) {
+             ^
+  symbol:   class any
+  location: class ArrayConcatenation
+/tmp/TestMochiToJavaarray-concatenation860771291/001/ArrayConcatenation.java:35: error: cannot find symbol
+    List<any> i = Arrays.asList(1, 2, 3);
+         ^
+  symbol:   class any
+  location: class ArrayConcatenation
+/tmp/TestMochiToJavaarray-concatenation860771291/001/ArrayConcatenation.java:36: error: cannot find symbol
+    List<any> j = Arrays.asList("Crosby", "Stills", "Nash", "Young");
+         ^
+  symbol:   class any
+  location: class ArrayConcatenation
+8 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:09Z
 // array-concatenation.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,5 @@
+output mismatch
+-- got --
+Length of [apple, orange, pear] is 3.
+-- want --
+Length of [apple orange pear] is 3.
\ No newline at end of file
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:09Z
 // array-length.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,25 @@
+javac error: exit status 1
+/tmp/TestMochiToJavaarrays3781128216/001/Arrays.java:6: error: cannot find symbol
+    static List<Integer> s = ((List)a).subList(0, 4);
+                                    ^
+  symbol:   variable a
+  location: class Arrays
+/tmp/TestMochiToJavaarrays3781128216/001/Arrays.java:11: error: incompatible types: String cannot be converted to Number
+            s = s + ((Number)String.valueOf(xs.get(i))).doubleValue();
+                                           ^
+/tmp/TestMochiToJavaarrays3781128216/001/Arrays.java:26: error: cannot find symbol
+    List<Integer> a = new ArrayList<>(Arrays.asList(0, 0, 0, 0, 0));
+                                            ^
+  symbol:   method asList(int,int,int,int,int)
+  location: class Arrays
+/tmp/TestMochiToJavaarrays3781128216/001/Arrays.java:31: error: incompatible types: String cannot be converted to Number
+    System.out.println("a[0] = " + ((Number)String.valueOf(a.get(0))).doubleValue());
+                                                          ^
+/tmp/TestMochiToJavaarrays3781128216/001/Arrays.java:50: error: cannot find symbol
+    s = Arrays.asList();
+              ^
+  symbol:   method asList()
+  location: class Arrays
+Note: /tmp/TestMochiToJavaarrays3781128216/001/Arrays.java uses unchecked or unsafe operations.
+Note: Recompile with -Xlint:unchecked for details.
+5 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:10Z
 // arrays.mochi
 import java.util.*;
 
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:11Z
 // ascii-art-diagram-converter.mochi
 public class AsciiArtDiagramConverter {
     static void main() {
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:12Z
 // assertions.mochi
 public class Assertions {
     static void main() {
---FILE---
@@ -0,0 +1,12 @@
+javac error: exit status 1
+/tmp/TestMochiToJavaassociative-array-creation2772399249/001/AssociativeArrayCreation.java:19: error: incompatible types: Integer cannot be converted to Map<String,Integer>
+        Map<String,Integer> y1 = x.get("bar");
+                                      ^
+/tmp/TestMochiToJavaassociative-array-creation2772399249/001/AssociativeArrayCreation.java:24: error: cannot find symbol
+        x = new FooBarBaz(2, 42, -1);
+                ^
+  symbol:   class FooBarBaz
+  location: class AssociativeArrayCreation
+Note: /tmp/TestMochiToJavaassociative-array-creation2772399249/001/AssociativeArrayCreation.java uses unchecked or unsafe operations.
+Note: Recompile with -Xlint:unchecked for details.
+2 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:12Z
 // associative-array-creation.mochi
 import java.util.*;
 
---FILE---
@@ -1,8 +1,8 @@
-parse error: error[P040]: /workspace/mochi/tests/rosetta/x/Mochi/associative-array-iteration.mochi:3:3: lexer: invalid input text "# iterating over..."
-  --> /workspace/mochi/tests/rosetta/x/Mochi/associative-array-iteration.mochi:3:3
+parse error: error[P999]: /workspace/mochi/tests/rosetta/x/Mochi/associative-array-iteration.mochi:2:59: unexpected token ":" (expected PostfixExpr)
+  --> /workspace/mochi/tests/rosetta/x/Mochi/associative-array-iteration.mochi:2:59
 
-  3 |   # iterating over key-value pairs
-    |   ^
+  2 |   let m: map<string, int> = {"hello": 13, "world": 31, "!": 71}
+    |                                                           ^
 
 help:
-  String literals must be properly closed with a `"`.
\ No newline at end of file
+  Parse error occurred. Check syntax near this location.
\ No newline at end of file
---FILE---
@@ -0,0 +1,54 @@
+javac error: exit status 1
+/tmp/TestMochiToJavaassociative-array-merging3465973125/001/AssociativeArrayMerging.java:6: error: cannot find symbol
+    static Map<String,any> merge(Map<String,any> base, Map<String,any> update) {
+                                            ^
+  symbol:   class any
+  location: class AssociativeArrayMerging
+/tmp/TestMochiToJavaassociative-array-merging3465973125/001/AssociativeArrayMerging.java:6: error: cannot find symbol
+    static Map<String,any> merge(Map<String,any> base, Map<String,any> update) {
+                                                                  ^
+  symbol:   class any
+  location: class AssociativeArrayMerging
+/tmp/TestMochiToJavaassociative-array-merging3465973125/001/AssociativeArrayMerging.java:6: error: cannot find symbol
+    static Map<String,any> merge(Map<String,any> base, Map<String,any> update) {
+                      ^
+  symbol:   class any
+  location: class AssociativeArrayMerging
+/tmp/TestMochiToJavaassociative-array-merging3465973125/001/AssociativeArrayMerging.java:7: error: cannot find symbol
+        Map<String,any> result = new LinkedHashMap<String,any>();
+                   ^
+  symbol:   class any
+  location: class AssociativeArrayMerging
+/tmp/TestMochiToJavaassociative-array-merging3465973125/001/AssociativeArrayMerging.java:7: error: cannot find symbol
+        Map<String,any> result = new LinkedHashMap<String,any>();
+                                                          ^
+  symbol:   class any
+  location: class AssociativeArrayMerging
+/tmp/TestMochiToJavaassociative-array-merging3465973125/001/AssociativeArrayMerging.java:17: error: cannot find symbol
+        Map<String,any> base = new NamePriceColor("Rocket Skates", 12.750000, "yellow");
+                   ^
+  symbol:   class any
+  location: class AssociativeArrayMerging
+/tmp/TestMochiToJavaassociative-array-merging3465973125/001/AssociativeArrayMerging.java:17: error: cannot find symbol
+        Map<String,any> base = new NamePriceColor("Rocket Skates", 12.750000, "yellow");
+                                   ^
+  symbol:   class NamePriceColor
+  location: class AssociativeArrayMerging
+/tmp/TestMochiToJavaassociative-array-merging3465973125/001/AssociativeArrayMerging.java:18: error: cannot find symbol
+        Map<String,any> update = new PriceColorYear(15.250000, "red", 1974);
+                   ^
+  symbol:   class any
+  location: class AssociativeArrayMerging
+/tmp/TestMochiToJavaassociative-array-merging3465973125/001/AssociativeArrayMerging.java:18: error: cannot find symbol
+        Map<String,any> update = new PriceColorYear(15.250000, "red", 1974);
+                                     ^
+  symbol:   class PriceColorYear
+  location: class AssociativeArrayMerging
+/tmp/TestMochiToJavaassociative-array-merging3465973125/001/AssociativeArrayMerging.java:19: error: cannot find symbol
+        Map<String,any> result = merge(base, update);
+                   ^
+  symbol:   class any
+  location: class AssociativeArrayMerging
+Note: /tmp/TestMochiToJavaassociative-array-merging3465973125/001/AssociativeArrayMerging.java uses unchecked or unsafe operations.
+Note: Recompile with -Xlint:unchecked for details.
+10 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:13Z
 // associative-array-merging.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,90 @@
+javac error: exit status 1
+/tmp/TestMochiToJavaatomic-updates3427984527/001/AtomicUpdates.java:26: error: incompatible types: double cannot be converted to Integer
+            buckets.set(i, v);
+                           ^
+/tmp/TestMochiToJavaatomic-updates3427984527/001/AtomicUpdates.java:40: error: incompatible types: Integer cannot be converted to List<Integer>
+            List<Integer> b1 = r.get(1);
+                                    ^
+/tmp/TestMochiToJavaatomic-updates3427984527/001/AtomicUpdates.java:41: error: bad operand types for binary operator '+'
+            int b2 = (b1 + 1) % nBuckets;
+                         ^
+  first type:  List<Integer>
+  second type: int
+/tmp/TestMochiToJavaatomic-updates3427984527/001/AtomicUpdates.java:42: error: incompatible types: List<Integer> cannot be converted to int
+            List<Integer> v1 = buckets.get(b1);
+                                           ^
+/tmp/TestMochiToJavaatomic-updates3427984527/001/AtomicUpdates.java:43: error: incompatible types: Integer cannot be converted to List<Integer>
+            List<Integer> v2 = buckets.get(b2);
+                                          ^
+/tmp/TestMochiToJavaatomic-updates3427984527/001/AtomicUpdates.java:45: error: bad operand types for binary operator '-'
+                int a = Integer.parseInt(((v1 - v2) / 2));
+                                              ^
+  first type:  List<Integer>
+  second type: List<Integer>
+/tmp/TestMochiToJavaatomic-updates3427984527/001/AtomicUpdates.java:46: error: incompatible types: List<Integer> cannot be converted to int
+                if (a > ((Number)buckets.get(b1)).doubleValue()) {
+                                             ^
+/tmp/TestMochiToJavaatomic-updates3427984527/001/AtomicUpdates.java:47: error: incompatible types: List<Integer> cannot be converted to int
+                    a = (int)(buckets.get(b1));
+                                          ^
+/tmp/TestMochiToJavaatomic-updates3427984527/001/AtomicUpdates.java:49: error: incompatible types: List<Integer> cannot be converted to int
+                buckets.set(b1, ((Number)buckets.get(b1)).doubleValue() - a);
+                                                     ^
+/tmp/TestMochiToJavaatomic-updates3427984527/001/AtomicUpdates.java:49: error: incompatible types: List<Integer> cannot be converted to int
+                buckets.set(b1, ((Number)buckets.get(b1)).doubleValue() - a);
+                            ^
+/tmp/TestMochiToJavaatomic-updates3427984527/001/AtomicUpdates.java:50: error: incompatible types: double cannot be converted to Integer
+                buckets.set(b2, ((Number)buckets.get(b2)).doubleValue() + a);
+                                                                        ^
+/tmp/TestMochiToJavaatomic-updates3427984527/001/AtomicUpdates.java:53: error: bad operand types for binary operator '-'
+                int a = Integer.parseInt(((v2 - v1) / 2));
+                                              ^
+  first type:  List<Integer>
+  second type: List<Integer>
+/tmp/TestMochiToJavaatomic-updates3427984527/001/AtomicUpdates.java:57: error: incompatible types: double cannot be converted to Integer
+                buckets.set(b2, ((Number)buckets.get(b2)).doubleValue() - a);
+                                                                        ^
+/tmp/TestMochiToJavaatomic-updates3427984527/001/AtomicUpdates.java:58: error: incompatible types: List<Integer> cannot be converted to int
+                buckets.set(b1, ((Number)buckets.get(b1)).doubleValue() + a);
+                                                     ^
+/tmp/TestMochiToJavaatomic-updates3427984527/001/AtomicUpdates.java:58: error: incompatible types: List<Integer> cannot be converted to int
+                buckets.set(b1, ((Number)buckets.get(b1)).doubleValue() + a);
+                            ^
+/tmp/TestMochiToJavaatomic-updates3427984527/001/AtomicUpdates.java:63: error: incompatible types: Integer cannot be converted to List<Integer>
+            b1 = r.get(1);
+                      ^
+/tmp/TestMochiToJavaatomic-updates3427984527/001/AtomicUpdates.java:64: error: bad operand types for binary operator '+'
+            b2 = (int)((b1 + 1) % nBuckets);
+                           ^
+  first type:  List<Integer>
+  second type: int
+/tmp/TestMochiToJavaatomic-updates3427984527/001/AtomicUpdates.java:65: error: incompatible types: List<Integer> cannot be converted to int
+            r = randChaos(seedChaos, ((Number)buckets.get(b1)).doubleValue() + 1);
+                                                          ^
+/tmp/TestMochiToJavaatomic-updates3427984527/001/AtomicUpdates.java:65: error: incompatible types: possible lossy conversion from double to int
+            r = randChaos(seedChaos, ((Number)buckets.get(b1)).doubleValue() + 1);
+                                                                             ^
+/tmp/TestMochiToJavaatomic-updates3427984527/001/AtomicUpdates.java:67: error: incompatible types: Integer cannot be converted to List<Integer>
+            List<Integer> amt = r.get(1);
+                                     ^
+/tmp/TestMochiToJavaatomic-updates3427984527/001/AtomicUpdates.java:68: error: incompatible types: List<Integer> cannot be converted to int
+            if (String.valueOf(amt).compareTo(String.valueOf(buckets.get(b1))) > 0) {
+                                                                         ^
+/tmp/TestMochiToJavaatomic-updates3427984527/001/AtomicUpdates.java:69: error: incompatible types: List<Integer> cannot be converted to int
+                amt = buckets.get(b1);
+                                  ^
+/tmp/TestMochiToJavaatomic-updates3427984527/001/AtomicUpdates.java:71: error: incompatible types: List<Integer> cannot be converted to int
+            buckets.set(b1, ((Number)buckets.get(b1)).doubleValue() - amt);
+                                                 ^
+/tmp/TestMochiToJavaatomic-updates3427984527/001/AtomicUpdates.java:71: error: bad operand types for binary operator '-'
+            buckets.set(b1, ((Number)buckets.get(b1)).doubleValue() - amt);
+                                                                    ^
+  first type:  double
+  second type: List<Integer>
+/tmp/TestMochiToJavaatomic-updates3427984527/001/AtomicUpdates.java:72: error: bad operand types for binary operator '+'
+            buckets.set(b2, ((Number)buckets.get(b2)).doubleValue() + amt);
+                                                                    ^
+  first type:  double
+  second type: List<Integer>
+Note: Some messages have been simplified; recompile with -Xdiags:verbose to get full output
+25 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:13Z
 // atomic-updates.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,5 @@
+javac error: exit status 1
+/tmp/TestMochiToJavaattractive-numbers3807462273/001/AttractiveNumbers.java:50: error: unreachable statement
+        return count;
+        ^
+1 error
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:14Z
 // attractive-numbers.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,9 @@
+javac error: exit status 1
+/tmp/TestMochiToJavaaverage-loop-length3625073892/001/AverageLoopLength.java:13: error: incompatible types: double cannot be converted to String
+        return Double.parseDouble(String.valueOf((Integer.parseInt(x))));
+                                                                   ^
+/tmp/TestMochiToJavaaverage-loop-length3625073892/001/AverageLoopLength.java:104: error: incompatible types: String cannot be converted to int
+            int line = padInt(n, 3) + "  " + padFloat(a, 9) + "  " + padFloat(b, 12) + "  (" + padFloat(err, 6) + "%)";
+                                                                                                                ^
+Note: Some messages have been simplified; recompile with -Xdiags:verbose to get full output
+2 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:14Z
 // average-loop-length.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,26 @@
+javac error: exit status 1
+/tmp/TestMochiToJavaaverages-arithmetic-mean1175858297/001/AveragesArithmeticMean.java:6: error: cannot find symbol
+    static Map<String,any> mean(List<? extends Number> v) {
+                      ^
+  symbol:   class any
+  location: class AveragesArithmeticMean
+/tmp/TestMochiToJavaaverages-arithmetic-mean1175858297/001/AveragesArithmeticMean.java:8: error: cannot find symbol
+            return new Ok(false);
+                       ^
+  symbol:   class Ok
+  location: class AveragesArithmeticMean
+/tmp/TestMochiToJavaaverages-arithmetic-mean1175858297/001/AveragesArithmeticMean.java:16: error: cannot find symbol
+        return new OkMean(true, sum / (Double.parseDouble(String.valueOf(v.size()))));
+                   ^
+  symbol:   class OkMean
+  location: class AveragesArithmeticMean
+/tmp/TestMochiToJavaaverages-arithmetic-mean1175858297/001/AveragesArithmeticMean.java:22: error: cannot find symbol
+            Map<String,any> r = mean(v);
+                       ^
+  symbol:   class any
+  location: class AveragesArithmeticMean
+/tmp/TestMochiToJavaaverages-arithmetic-mean1175858297/001/AveragesArithmeticMean.java:22: error: incompatible types: List<Object> cannot be converted to List<? extends Number>
+            Map<String,any> r = mean(v);
+                                     ^
+Note: Some messages have been simplified; recompile with -Xdiags:verbose to get full output
+5 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:15Z
 // averages-arithmetic-mean.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,8 @@
+type error: error[T007]: argument 3: expected int, got bigint
+  --> /workspace/mochi/tests/rosetta/x/Mochi/averages-mean-time-of-day.mochi:58:16
+
+ 58 |   return digit(substring(s, idx, idx+1))*10 + digit(substring(s, idx+1, idx+2))
+    |                ^
+
+help:
+  Ensure the argument type matches the function’s signature.
\ No newline at end of file
---FILE---
@@ -0,0 +1,41 @@
+javac error: exit status 1
+/tmp/TestMochiToJavaaverages-median-11667738785/001/AveragesMedian1.java:14: error: incompatible types: CAP#1 cannot be converted to List<? extends Number>
+                    List<? extends Number> tmp = arr.get(j);
+                                                        ^
+  where CAP#1 is a fresh type-variable:
+    CAP#1 extends Number from capture of ? extends Number
+/tmp/TestMochiToJavaaverages-median-11667738785/001/AveragesMedian1.java:15: error: incompatible types: Number cannot be converted to CAP#1
+                    arr.set(j, arr.get(j + 1));
+                                      ^
+  where CAP#1 is a fresh type-variable:
+    CAP#1 extends Number from capture of ? extends Number
+/tmp/TestMochiToJavaaverages-median-11667738785/001/AveragesMedian1.java:16: error: incompatible types: List<CAP#1> cannot be converted to CAP#2
+                    arr.set(j + 1, tmp);
+                                   ^
+  where CAP#1,CAP#2 are fresh type-variables:
+    CAP#1 extends Number from capture of ? extends Number
+    CAP#2 extends Number from capture of ? extends Number
+/tmp/TestMochiToJavaaverages-median-11667738785/001/AveragesMedian1.java:22: error: incompatible types: List<CAP#1> cannot be converted to List<Double>
+        return arr;
+               ^
+  where CAP#1 is a fresh type-variable:
+    CAP#1 extends Number from capture of ? extends Number
+/tmp/TestMochiToJavaaverages-median-11667738785/001/AveragesMedian1.java:26: error: incompatible types: int cannot be converted to String
+        int half = Integer.parseInt((arr.size() / 2));
+                                                ^
+/tmp/TestMochiToJavaaverages-median-11667738785/001/AveragesMedian1.java:27: error: incompatible types: Double cannot be converted to List<Double>
+        List<Double> m = arr.get(half);
+                                ^
+/tmp/TestMochiToJavaaverages-median-11667738785/001/AveragesMedian1.java:29: error: bad operand types for binary operator '+'
+            m = ((Number)(m + ((Number)arr.get(half - 1)).doubleValue())).doubleValue() / 2.000000;
+                            ^
+  first type:  List<Double>
+  second type: double
+/tmp/TestMochiToJavaaverages-median-11667738785/001/AveragesMedian1.java:29: error: incompatible types: double cannot be converted to List<Double>
+            m = ((Number)(m + ((Number)arr.get(half - 1)).doubleValue())).doubleValue() / 2.000000;
+                                                                                        ^
+/tmp/TestMochiToJavaaverages-median-11667738785/001/AveragesMedian1.java:31: error: incompatible types: List<Double> cannot be converted to double
+        return m;
+               ^
+Note: Some messages have been simplified; recompile with -Xdiags:verbose to get full output
+9 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:15Z
 // averages-median-1.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,27 @@
+javac error: exit status 1
+/tmp/TestMochiToJavaaverages-median-22336653039/001/AveragesMedian2.java:17: error: incompatible types: CAP#1 cannot be converted to List<? extends Number>
+            List<? extends Number> tmp = list.get(i);
+                                                 ^
+  where CAP#1 is a fresh type-variable:
+    CAP#1 extends Number from capture of ? extends Number
+/tmp/TestMochiToJavaaverages-median-22336653039/001/AveragesMedian2.java:18: error: incompatible types: Number cannot be converted to CAP#1
+            list.set(i, list.get(minIndex));
+                                ^
+  where CAP#1 is a fresh type-variable:
+    CAP#1 extends Number from capture of ? extends Number
+/tmp/TestMochiToJavaaverages-median-22336653039/001/AveragesMedian2.java:19: error: incompatible types: List<CAP#1> cannot be converted to CAP#2
+            list.set(minIndex, tmp);
+                               ^
+  where CAP#1,CAP#2 are fresh type-variables:
+    CAP#1 extends Number from capture of ? extends Number
+    CAP#2 extends Number from capture of ? extends Number
+/tmp/TestMochiToJavaaverages-median-22336653039/001/AveragesMedian2.java:22: error: incompatible types: CAP#1 cannot be converted to double
+        return list.get(k);
+                       ^
+  where CAP#1 is a fresh type-variable:
+    CAP#1 extends Number from capture of ? extends Number
+/tmp/TestMochiToJavaaverages-median-22336653039/001/AveragesMedian2.java:26: error: incompatible types: int cannot be converted to String
+        int half = Integer.parseInt((arr.size() / 2));
+                                                ^
+Note: Some messages have been simplified; recompile with -Xdiags:verbose to get full output
+5 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:16Z
 // averages-median-2.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,82 @@
+javac error: exit status 1
+/tmp/TestMochiToJavaaverages-median-33695747080/001/AveragesMedian3.java:9: error: cannot find symbol
+            int px = now() % arr.size();
+                     ^
+  symbol:   method now()
+  location: class AveragesMedian3
+/tmp/TestMochiToJavaaverages-median-33695747080/001/AveragesMedian3.java:10: error: incompatible types: CAP#1 cannot be converted to List<? extends Number>
+            List<? extends Number> pv = arr.get(px);
+                                               ^
+  where CAP#1 is a fresh type-variable:
+    CAP#1 extends Number from capture of ? extends Number
+/tmp/TestMochiToJavaaverages-median-33695747080/001/AveragesMedian3.java:12: error: incompatible types: CAP#1 cannot be converted to List<? extends Number>
+            List<? extends Number> tmp = arr.get(px);
+                                                ^
+  where CAP#1 is a fresh type-variable:
+    CAP#1 extends Number from capture of ? extends Number
+/tmp/TestMochiToJavaaverages-median-33695747080/001/AveragesMedian3.java:13: error: incompatible types: Number cannot be converted to CAP#1
+            arr.set(px, arr.get(last));
+                               ^
+  where CAP#1 is a fresh type-variable:
+    CAP#1 extends Number from capture of ? extends Number
+/tmp/TestMochiToJavaaverages-median-33695747080/001/AveragesMedian3.java:14: error: incompatible types: List<CAP#1> cannot be converted to CAP#2
+            arr.set(last, tmp);
+                          ^
+  where CAP#1,CAP#2 are fresh type-variables:
+    CAP#1 extends Number from capture of ? extends Number
+    CAP#2 extends Number from capture of ? extends Number
+/tmp/TestMochiToJavaaverages-median-33695747080/001/AveragesMedian3.java:18: error: incompatible types: CAP#1 cannot be converted to List<? extends Number>
+                List<? extends Number> v = arr.get(i);
+                                                  ^
+  where CAP#1 is a fresh type-variable:
+    CAP#1 extends Number from capture of ? extends Number
+/tmp/TestMochiToJavaaverages-median-33695747080/001/AveragesMedian3.java:20: error: incompatible types: CAP#1 cannot be converted to List<? extends Number>
+                    List<? extends Number> tmp2 = arr.get(px);
+                                                         ^
+  where CAP#1 is a fresh type-variable:
+    CAP#1 extends Number from capture of ? extends Number
+/tmp/TestMochiToJavaaverages-median-33695747080/001/AveragesMedian3.java:21: error: incompatible types: Number cannot be converted to CAP#1
+                    arr.set(px, arr.get(i));
+                                       ^
+  where CAP#1 is a fresh type-variable:
+    CAP#1 extends Number from capture of ? extends Number
+/tmp/TestMochiToJavaaverages-median-33695747080/001/AveragesMedian3.java:22: error: incompatible types: List<CAP#1> cannot be converted to CAP#2
+                    arr.set(i, tmp2);
+                               ^
+  where CAP#1,CAP#2 are fresh type-variables:
+    CAP#1 extends Number from capture of ? extends Number
+    CAP#2 extends Number from capture of ? extends Number
+/tmp/TestMochiToJavaaverages-median-33695747080/001/AveragesMedian3.java:28: error: incompatible types: List<CAP#1> cannot be converted to double
+                return pv;
+                       ^
+  where CAP#1 is a fresh type-variable:
+    CAP#1 extends Number from capture of ? extends Number
+/tmp/TestMochiToJavaaverages-median-33695747080/001/AveragesMedian3.java:34: error: incompatible types: CAP#1 cannot be converted to List<? extends Number>
+                List<? extends Number> tmp2 = arr.get(px);
+                                                     ^
+  where CAP#1 is a fresh type-variable:
+    CAP#1 extends Number from capture of ? extends Number
+/tmp/TestMochiToJavaaverages-median-33695747080/001/AveragesMedian3.java:35: error: incompatible types: List<CAP#1> cannot be converted to CAP#2
+                arr.set(px, pv);
+                            ^
+  where CAP#1,CAP#2 are fresh type-variables:
+    CAP#1 extends Number from capture of ? extends Number
+    CAP#2 extends Number from capture of ? extends Number
+/tmp/TestMochiToJavaaverages-median-33695747080/001/AveragesMedian3.java:36: error: incompatible types: List<CAP#1> cannot be converted to CAP#2
+                arr.set(last, tmp2);
+                              ^
+  where CAP#1,CAP#2 are fresh type-variables:
+    CAP#1 extends Number from capture of ? extends Number
+    CAP#2 extends Number from capture of ? extends Number
+/tmp/TestMochiToJavaaverages-median-33695747080/001/AveragesMedian3.java:41: error: incompatible types: CAP#1 cannot be converted to double
+        return arr.get(0);
+                      ^
+  where CAP#1 is a fresh type-variable:
+    CAP#1 extends Number from capture of ? extends Number
+/tmp/TestMochiToJavaaverages-median-33695747080/001/AveragesMedian3.java:45: error: incompatible types: int cannot be converted to String
+        int half = Integer.parseInt((arr.size() / 2));
+                                                ^
+Note: /tmp/TestMochiToJavaaverages-median-33695747080/001/AveragesMedian3.java uses unchecked or unsafe operations.
+Note: Recompile with -Xlint:unchecked for details.
+Note: Some messages have been simplified; recompile with -Xdiags:verbose to get full output
+15 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:17Z
 // averages-median-3.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,69 @@
+javac error: exit status 1
+/tmp/TestMochiToJavaaverages-mode1721624258/001/AveragesMode.java:23: error: incompatible types: Integer cannot be converted to List<Integer>
+        List<Integer> v = arr1.get(i);
+                                  ^
+/tmp/TestMochiToJavaaverages-mode1721624258/001/AveragesMode.java:25: error: incompatible types: List<Integer> cannot be converted to Integer
+            counts1.put(v, ((Number)counts1.get(v)).doubleValue() + 1);
+                        ^
+/tmp/TestMochiToJavaaverages-mode1721624258/001/AveragesMode.java:28: error: incompatible types: List<Integer> cannot be converted to Integer
+            counts1.put(v, 1);
+                        ^
+/tmp/TestMochiToJavaaverages-mode1721624258/001/AveragesMode.java:29: error: incompatible types: List<Integer> cannot be converted to Integer
+            keys1.add(v);
+                      ^
+/tmp/TestMochiToJavaaverages-mode1721624258/001/AveragesMode.java:36: error: incompatible types: Integer cannot be converted to List<Integer>
+        List<Integer> k = keys1.get(i);
+                                   ^
+/tmp/TestMochiToJavaaverages-mode1721624258/001/AveragesMode.java:37: error: incompatible types: Integer cannot be converted to Map<Integer,Integer>
+        Map<Integer,Integer> c = counts1.get(k);
+                                            ^
+/tmp/TestMochiToJavaaverages-mode1721624258/001/AveragesMode.java:38: error: bad operand types for binary operator '>'
+        if (c > max1) {
+              ^
+  first type:  Map<Integer,Integer>
+  second type: int
+/tmp/TestMochiToJavaaverages-mode1721624258/001/AveragesMode.java:39: error: incompatible types: Map<Integer,Integer> cannot be converted to int
+            max1 = (int)(c);
+                        ^
+/tmp/TestMochiToJavaaverages-mode1721624258/001/AveragesMode.java:46: error: incompatible types: Integer cannot be converted to List<Integer>
+        List<Integer> k = keys1.get(i);
+                                   ^
+/tmp/TestMochiToJavaaverages-mode1721624258/001/AveragesMode.java:48: error: incompatible types: List<Integer> cannot be converted to Integer
+            modes1.add(k);
+                       ^
+/tmp/TestMochiToJavaaverages-mode1721624258/001/AveragesMode.java:58: error: incompatible types: Integer cannot be converted to List<Integer>
+        List<Integer> v = arr2.get(i);
+                                  ^
+/tmp/TestMochiToJavaaverages-mode1721624258/001/AveragesMode.java:60: error: incompatible types: List<Integer> cannot be converted to Integer
+            counts2.put(v, ((Number)counts2.get(v)).doubleValue() + 1);
+                        ^
+/tmp/TestMochiToJavaaverages-mode1721624258/001/AveragesMode.java:63: error: incompatible types: List<Integer> cannot be converted to Integer
+            counts2.put(v, 1);
+                        ^
+/tmp/TestMochiToJavaaverages-mode1721624258/001/AveragesMode.java:64: error: incompatible types: List<Integer> cannot be converted to Integer
+            keys2.add(v);
+                      ^
+/tmp/TestMochiToJavaaverages-mode1721624258/001/AveragesMode.java:71: error: incompatible types: Integer cannot be converted to List<Integer>
+        List<Integer> k = keys2.get(i);
+                                   ^
+/tmp/TestMochiToJavaaverages-mode1721624258/001/AveragesMode.java:72: error: incompatible types: Integer cannot be converted to Map<Integer,Integer>
+        Map<Integer,Integer> c = counts2.get(k);
+                                            ^
+/tmp/TestMochiToJavaaverages-mode1721624258/001/AveragesMode.java:73: error: bad operand types for binary operator '>'
+        if (c > max2) {
+              ^
+  first type:  Map<Integer,Integer>
+  second type: int
+/tmp/TestMochiToJavaaverages-mode1721624258/001/AveragesMode.java:74: error: incompatible types: Map<Integer,Integer> cannot be converted to int
+            max2 = (int)(c);
+                        ^
+/tmp/TestMochiToJavaaverages-mode1721624258/001/AveragesMode.java:81: error: incompatible types: Integer cannot be converted to List<Integer>
+        List<Integer> k = keys2.get(i);
+                                   ^
+/tmp/TestMochiToJavaaverages-mode1721624258/001/AveragesMode.java:83: error: incompatible types: List<Integer> cannot be converted to Integer
+            modes2.add(k);
+                       ^
+Note: /tmp/TestMochiToJavaaverages-mode1721624258/001/AveragesMode.java uses unchecked or unsafe operations.
+Note: Recompile with -Xlint:unchecked for details.
+Note: Some messages have been simplified; recompile with -Xdiags:verbose to get full output
+20 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:18Z
 // averages-mode.mochi
 import java.util.*;
 
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:19Z
 // averages-pythagorean-means.mochi
 public class AveragesPythagoreanMeans {
     static double powf(double base, int exp) {
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:19Z
 // averages-root-mean-square.mochi
 public class AveragesRootMeanSquare {
     static int x = 1;
---FILE---
@@ -0,0 +1,25 @@
+javac error: exit status 1
+/tmp/TestMochiToJavaaverages-simple-moving-average2663857713/001/AveragesSimpleMovingAverage.java:17: error: incompatible types: double cannot be converted to String
+        double y = Double.parseDouble(String.valueOf(Integer.parseInt(((x * 1000.000000) + 0.500000)))) / 1000.000000;
+                                                                                         ^
+/tmp/TestMochiToJavaaverages-simple-moving-average2663857713/001/AveragesSimpleMovingAverage.java:69: error: incompatible types: String cannot be converted to Number
+            int line = ((Number)((Number)((Number)((Number)pad(fmt3(xs.get(i)), 5)).doubleValue() + "  ").doubleValue() + ((Number)pad(fmt3(sma3.get(i)), 5)).doubleValue()).doubleValue() + "  ").doubleValue() + ((Number)pad(fmt3(sma5.get(i)), 5)).doubleValue();
+                                                              ^
+/tmp/TestMochiToJavaaverages-simple-moving-average2663857713/001/AveragesSimpleMovingAverage.java:69: error: cannot find symbol
+            int line = ((Number)((Number)((Number)((Number)pad(fmt3(xs.get(i)), 5)).doubleValue() + "  ").doubleValue() + ((Number)pad(fmt3(sma3.get(i)), 5)).doubleValue()).doubleValue() + "  ").doubleValue() + ((Number)pad(fmt3(sma5.get(i)), 5)).doubleValue();
+                                                                                                         ^
+  symbol:   method doubleValue()
+  location: class String
+/tmp/TestMochiToJavaaverages-simple-moving-average2663857713/001/AveragesSimpleMovingAverage.java:69: error: incompatible types: String cannot be converted to Number
+            int line = ((Number)((Number)((Number)((Number)pad(fmt3(xs.get(i)), 5)).doubleValue() + "  ").doubleValue() + ((Number)pad(fmt3(sma3.get(i)), 5)).doubleValue()).doubleValue() + "  ").doubleValue() + ((Number)pad(fmt3(sma5.get(i)), 5)).doubleValue();
+                                                                                                                                      ^
+/tmp/TestMochiToJavaaverages-simple-moving-average2663857713/001/AveragesSimpleMovingAverage.java:69: error: cannot find symbol
+            int line = ((Number)((Number)((Number)((Number)pad(fmt3(xs.get(i)), 5)).doubleValue() + "  ").doubleValue() + ((Number)pad(fmt3(sma3.get(i)), 5)).doubleValue()).doubleValue() + "  ").doubleValue() + ((Number)pad(fmt3(sma5.get(i)), 5)).doubleValue();
+                                                                                                                                                                                                  ^
+  symbol:   method doubleValue()
+  location: class String
+/tmp/TestMochiToJavaaverages-simple-moving-average2663857713/001/AveragesSimpleMovingAverage.java:69: error: incompatible types: String cannot be converted to Number
+            int line = ((Number)((Number)((Number)((Number)pad(fmt3(xs.get(i)), 5)).doubleValue() + "  ").doubleValue() + ((Number)pad(fmt3(sma3.get(i)), 5)).doubleValue()).doubleValue() + "  ").doubleValue() + ((Number)pad(fmt3(sma5.get(i)), 5)).doubleValue();
+                                                                                                                                                                                                                               ^
+Note: Some messages have been simplified; recompile with -Xdiags:verbose to get full output
+6 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:20Z
 // averages-simple-moving-average.mochi
 import java.util.*;
 
---FILE---
@@ -1 +1,50 @@
-compile error: unsupported cast to List<any>
\ No newline at end of file
+javac error: exit status 1
+/tmp/TestMochiToJavaavl-tree3596232353/001/AvlTree.java:26: error: <identifier> expected
+    static Map<String,any> double(Map<String,any> root, int dir) {
+                          ^
+/tmp/TestMochiToJavaavl-tree3596232353/001/AvlTree.java:26: error: <identifier> expected
+    static Map<String,any> double(Map<String,any> root, int dir) {
+                                 ^
+/tmp/TestMochiToJavaavl-tree3596232353/001/AvlTree.java:54: error: '.class' expected
+        return double(root, opp(dir));
+                     ^
+/tmp/TestMochiToJavaavl-tree3596232353/001/AvlTree.java:54: error: not a statement
+        return double(root, opp(dir));
+                      ^
+/tmp/TestMochiToJavaavl-tree3596232353/001/AvlTree.java:54: error: ';' expected
+        return double(root, opp(dir));
+                          ^
+/tmp/TestMochiToJavaavl-tree3596232353/001/AvlTree.java:54: error: ';' expected
+        return double(root, opp(dir));
+                                    ^
+/tmp/TestMochiToJavaavl-tree3596232353/001/AvlTree.java:93: error: '.class' expected
+            return new NodeDone(double(root, dir), false);
+                                      ^
+/tmp/TestMochiToJavaavl-tree3596232353/001/AvlTree.java:93: error: not a statement
+            return new NodeDone(double(root, dir), false);
+                                       ^
+/tmp/TestMochiToJavaavl-tree3596232353/001/AvlTree.java:93: error: ';' expected
+            return new NodeDone(double(root, dir), false);
+                                           ^
+/tmp/TestMochiToJavaavl-tree3596232353/001/AvlTree.java:93: error: not a statement
+            return new NodeDone(double(root, dir), false);
+                                             ^
+/tmp/TestMochiToJavaavl-tree3596232353/001/AvlTree.java:93: error: ';' expected
+            return new NodeDone(double(root, dir), false);
+                                                ^
+/tmp/TestMochiToJavaavl-tree3596232353/001/AvlTree.java:116: error: illegal start of type
+            data = (int)(Integer.parseInt(((?)heir).get("Data")));
+                                            ^
+/tmp/TestMochiToJavaavl-tree3596232353/001/AvlTree.java:116: error: illegal start of expression
+            data = (int)(Integer.parseInt(((?)heir).get("Data")));
+                                             ^
+/tmp/TestMochiToJavaavl-tree3596232353/001/AvlTree.java:116: error: ')' or ',' expected
+            data = (int)(Integer.parseInt(((?)heir).get("Data")));
+                                              ^
+/tmp/TestMochiToJavaavl-tree3596232353/001/AvlTree.java:116: error: ';' expected
+            data = (int)(Integer.parseInt(((?)heir).get("Data")));
+                                                  ^
+/tmp/TestMochiToJavaavl-tree3596232353/001/AvlTree.java:116: error: ';' expected
+            data = (int)(Integer.parseInt(((?)heir).get("Data")));
+                                                               ^
+16 errors
---FILE---
@@ -0,0 +1,200 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:20Z
+// avl-tree.mochi
+import java.util.*;
+
+public class AvlTree {
+    static Map<String,any> Node(int data) {
+        return new DataBalanceLink(data, 0, Arrays.asList(null, null));
+    }
+    static any getLink(Map<String,any> n, int dir) {
+        return ((Map<?,?>)((List<any>)((any)n.get("Link")))).get(dir);
+    }
+    static void setLink(Map<String,any> n, int dir, any v) {
+        List<any> links = (List<any>)((any)n.get("Link"));
+        links.set(dir, v);
+        n.put("Link", links);
+    }
+    static int opp(int dir) {
+        return 1 - dir;
+    }
+    static Map<String,any> single(Map<String,any> root, int dir) {
+        any tmp = getLink(root, opp(dir));
+        setLink(root, opp(dir), getLink(tmp, dir));
+        setLink(tmp, dir, root);
+        return tmp;
+    }
+    static Map<String,any> double(Map<String,any> root, int dir) {
+        any tmp = getLink(getLink(root, opp(dir)), dir);
+        setLink(getLink(root, opp(dir)), dir, getLink(tmp, opp(dir)));
+        setLink(tmp, opp(dir), getLink(root, opp(dir)));
+        setLink(root, opp(dir), tmp);
+        tmp = getLink(root, opp(dir));
+        setLink(root, opp(dir), getLink(tmp, dir));
+        setLink(tmp, dir, root);
+        return tmp;
+    }
+    static void adjustBalance(Map<String,any> root, int dir, int bal) {
+        Map<String,any> n = (Map<String,any>)getLink(root, dir);
+        Map<String,any> nn = (Map<String,any>)getLink(n, opp(dir));
+        if (Objects.equals(nn.get("Balance"), 0)) {
+            root.put("Balance", 0);
+            n.put("Balance", 0);
+        }
+        nn.put("Balance", 0);
+    }
+    static Map<String,any> insertBalance(Map<String,any> root, int dir) {
+        Map<String,any> n = (Map<String,any>)getLink(root, dir);
+        int bal = 2 * dir - 1;
+        if (Objects.equals(n.get("Balance"), bal)) {
+            root.put("Balance", 0);
+            n.put("Balance", 0);
+            return single(root, opp(dir));
+        }
+        adjustBalance(root, dir, bal);
+        return double(root, opp(dir));
+    }
+    static Map<String,any> insertR(any root, int data) {
+        if (Objects.equals(root, null)) {
+            return new NodeDone(Node(data), false);
+        }
+        Map<String,any> node = (Map<String,any>)root;
+        int dir = 0;
+        if (((Number)(Integer.parseInt(((any)node.get("Data"))))).doubleValue() < data) {
+            dir = (int)(1);
+        }
+        Map<String,any> r = insertR(getLink(node, dir), data);
+        setLink(node, dir, r.get("node"));
+        if (r.get("done")) {
+            return new NodeDone(node, true);
+        }
+        node.put("Balance", ((Number)(Integer.parseInt(((any)node.get("Balance"))))).doubleValue() + (2 * dir - 1));
+        if (Objects.equals(node.get("Balance"), 0)) {
+            return new NodeDone(node, true);
+        }
+        if (Objects.equals(node.get("Balance"), 1) || Objects.equals(node.get("Balance"), (-1))) {
+            return new NodeDone(node, false);
+        }
+        return new NodeDone(insertBalance(node, dir), true);
+    }
+    static any Insert(any tree, int data) {
+        Map<String,any> r = insertR(tree, data);
+        return r.get("node");
+    }
+    static Map<String,any> removeBalance(Map<String,any> root, int dir) {
+        Map<String,any> n = (Map<String,any>)getLink(root, opp(dir));
+        int bal = 2 * dir - 1;
+        if (Objects.equals(n.get("Balance"), (-bal))) {
+            root.put("Balance", 0);
+            n.put("Balance", 0);
+            return new NodeDone(single(root, dir), false);
+        }
+        if (Objects.equals(n.get("Balance"), bal)) {
+            adjustBalance(root, opp(dir), (-bal));
+            return new NodeDone(double(root, dir), false);
+        }
+        root.put("Balance", -bal);
+        n.put("Balance", bal);
+        return new NodeDone(single(root, dir), true);
+    }
+    static Map<String,any> removeR(any root, int data) {
+        if (Objects.equals(root, null)) {
+            return new NodeDone(null, false);
+        }
+        Map<String,any> node = (Map<String,any>)root;
+        if (Objects.equals((Integer.parseInt(((any)node.get("Data")))), data)) {
+            if (Objects.equals(getLink(node, 0), null)) {
+                return new NodeDone(getLink(node, 1), false);
+            }
+            if (Objects.equals(getLink(node, 1), null)) {
+                return new NodeDone(getLink(node, 0), false);
+            }
+            any heir = getLink(node, 0);
+            while (!Objects.equals(getLink(heir, 1), null)) {
+                heir = getLink(heir, 1);
+            }
+            node.put("Data", ((Map<?,?>)heir).get("Data"));
+            data = (int)(Integer.parseInt(((?)heir).get("Data")));
+        }
+        int dir = 0;
+        if (((Number)(Integer.parseInt(((any)node.get("Data"))))).doubleValue() < data) {
+            dir = (int)(1);
+        }
+        Map<String,any> r = removeR(getLink(node, dir), data);
+        setLink(node, dir, r.get("node"));
+        if (r.get("done")) {
+            return new NodeDone(node, true);
+        }
+        node.put("Balance", ((Number)((Number)(Integer.parseInt(((any)node.get("Balance"))))).doubleValue() + 1).doubleValue() - 2 * dir);
+        if (Objects.equals(node.get("Balance"), 1) || Objects.equals(node.get("Balance"), (-1))) {
+            return new NodeDone(node, true);
+        }
+        if (Objects.equals(node.get("Balance"), 0)) {
+            return new NodeDone(node, false);
+        }
+        return removeBalance(node, dir);
+    }
+    static any Remove(any tree, int data) {
+        Map<String,any> r = removeR(tree, data);
+        return r.get("node");
+    }
+    static String indentStr(int n) {
+        String s = "";
+        int i = 0;
+        while (i < n) {
+            s = s + " ";
+            i = (int)(i + 1);
+        }
+        return s;
+    }
+    static void dumpNode(any node, int indent, boolean comma) {
+        String sp = indentStr(indent);
+        if (Objects.equals(node, null)) {
+            int line = sp + "null";
+            if (comma) {
+                line = (int)(line + ",");
+            }
+            System.out.println(line);
+        }
+        else {
+            System.out.println(sp + "{");
+            System.out.println(((Number)indentStr(indent + 3) + "\"Data\": " + ((Number)String.valueOf(((Map<?,?>)node).get("Data"))).doubleValue()).doubleValue() + ",");
+            System.out.println(((Number)indentStr(indent + 3) + "\"Balance\": " + ((Number)String.valueOf(((Map<?,?>)node).get("Balance"))).doubleValue()).doubleValue() + ",");
+            System.out.println(indentStr(indent + 3) + "\"Link\": [");
+            dumpNode(getLink(node, 0), indent + 6, true);
+            dumpNode(getLink(node, 1), indent + 6, false);
+            System.out.println(indentStr(indent + 3) + "]");
+            int end = sp + "}";
+            if (comma) {
+                end = (int)(end + ",");
+            }
+            System.out.println(end);
+        }
+    }
+    static void dump(any node, int indent) {
+        dumpNode(node, indent, false);
+    }
+    static void main() {
+        Object tree = null;
+        System.out.println("Empty tree:");
+        dump(tree, 0);
+        System.out.println("");
+        System.out.println("Insert test:");
+        tree = Insert(tree, 3);
+        tree = Insert(tree, 1);
+        tree = Insert(tree, 4);
+        tree = Insert(tree, 1);
+        tree = Insert(tree, 5);
+        dump(tree, 0);
+        System.out.println("");
+        System.out.println("Remove test:");
+        tree = Remove(tree, 3);
+        tree = Remove(tree, 1);
+        Map<String,any> t = (Map<String,any>)tree;
+        t.put("Balance", 0);
+        tree = t;
+        dump(tree, 0);
+    }
+    public static void main(String[] args) {
+    main();
+    }
+}
---FILE---
@@ -1,8 +1 @@
-parse error: error[P040]: /workspace/mochi/tests/rosetta/x/Mochi/b-zier-curves-intersections.mochi:1:1: lexer: invalid input text "# Mochi implemen..."
-  --> /workspace/mochi/tests/rosetta/x/Mochi/b-zier-curves-intersections.mochi:1:1
-
-  1 | # Mochi implementation of Rosetta "B'zier curves/Intersections" task
-    | ^
-
-help:
-  String literals must be properly closed with a `"`.
\ No newline at end of file
+compile error: unsupported cast to Point
\ No newline at end of file
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:21Z
 // babbage-problem.mochi
 public class BabbageProblem {
     public static void main(String[] args) {
---FILE---
@@ -1 +1,146 @@
-compile error: unsupported cast to List<Integer>
\ No newline at end of file
+javac error: exit status 1
+/tmp/TestMochiToJavababylonian-spiral3688404268/001/BabylonianSpiral.java:17: error: cannot find symbol
+    static Map<String,any> step(List<Map<String,Integer>> h, int nv, List<Integer> dir) {
+                      ^
+  symbol:   class any
+  location: class BabylonianSpiral
+/tmp/TestMochiToJavababylonian-spiral3688404268/001/BabylonianSpiral.java:9: error: incompatible types: String cannot be converted to int
+        while (i > 0 && String.valueOf(((List)h.get(i - 1)).get("s")).compareTo(String.valueOf(((List)h.get(i)).get("s"))) > 0) {
+                                                                ^
+/tmp/TestMochiToJavababylonian-spiral3688404268/001/BabylonianSpiral.java:9: error: incompatible types: String cannot be converted to int
+        while (i > 0 && String.valueOf(((List)h.get(i - 1)).get("s")).compareTo(String.valueOf(((List)h.get(i)).get("s"))) > 0) {
+                                                                                                                    ^
+/tmp/TestMochiToJavababylonian-spiral3688404268/001/BabylonianSpiral.java:10: error: incompatible types: Map<String,Integer> cannot be converted to List<Map<String,Integer>>
+            List<Map<String,Integer>> tmp = h.get(i - 1);
+                                                 ^
+/tmp/TestMochiToJavababylonian-spiral3688404268/001/BabylonianSpiral.java:12: error: incompatible types: List<Map<String,Integer>> cannot be converted to Map<String,Integer>
+            h.set(i, tmp);
+                     ^
+/tmp/TestMochiToJavababylonian-spiral3688404268/001/BabylonianSpiral.java:18: error: incompatible types: String cannot be converted to int
+        while (Objects.equals(h.size(), 0) || String.valueOf(nv * nv).compareTo(String.valueOf(((List)h.get(0)).get("s"))) <= 0) {
+                                                                                                                    ^
+/tmp/TestMochiToJavababylonian-spiral3688404268/001/BabylonianSpiral.java:19: error: cannot find symbol
+            h = push(h, new SAB(nv * nv, nv, 0));
+                            ^
+  symbol:   class SAB
+  location: class BabylonianSpiral
+/tmp/TestMochiToJavababylonian-spiral3688404268/001/BabylonianSpiral.java:22: error: incompatible types: String cannot be converted to int
+        List<Map<String,Integer>> s = ((List)h.get(0)).get("s");
+                                                           ^
+/tmp/TestMochiToJavababylonian-spiral3688404268/001/BabylonianSpiral.java:24: error: incompatible types: String cannot be converted to int
+        while (h.size() > 0 && Objects.equals(((List)h.get(0)).get("s"), s)) {
+                                                                   ^
+/tmp/TestMochiToJavababylonian-spiral3688404268/001/BabylonianSpiral.java:25: error: incompatible types: Map<String,Integer> cannot be converted to List<Map<String,Integer>>
+            List<Map<String,Integer>> it = h.get(0);
+                                                ^
+/tmp/TestMochiToJavababylonian-spiral3688404268/001/BabylonianSpiral.java:27: error: incompatible types: String cannot be converted to int
+            v.add(Arrays.asList(it.get("a"), it.get("b")));
+                                       ^
+/tmp/TestMochiToJavababylonian-spiral3688404268/001/BabylonianSpiral.java:27: error: incompatible types: String cannot be converted to int
+            v.add(Arrays.asList(it.get("a"), it.get("b")));
+                                                    ^
+/tmp/TestMochiToJavababylonian-spiral3688404268/001/BabylonianSpiral.java:28: error: incompatible types: String cannot be converted to int
+            if (String.valueOf(it.get("a")).compareTo(String.valueOf(it.get("b"))) > 0) {
+                                      ^
+/tmp/TestMochiToJavababylonian-spiral3688404268/001/BabylonianSpiral.java:28: error: incompatible types: String cannot be converted to int
+            if (String.valueOf(it.get("a")).compareTo(String.valueOf(it.get("b"))) > 0) {
+                                                                            ^
+/tmp/TestMochiToJavababylonian-spiral3688404268/001/BabylonianSpiral.java:29: error: cannot find symbol
+                h = push(h, new SAB(((Number)((Number)it.get("a")).doubleValue() * ((Number)it.get("a")).doubleValue()).doubleValue() + ((Number)((Number)(((Number)it.get("b")).doubleValue() + 1)).doubleValue() * ((Number)(((Number)it.get("b")).doubleValue() + 1)).doubleValue()).doubleValue(), it.get("a"), ((Number)it.get("b")).doubleValue() + 1));
+                                ^
+  symbol:   class SAB
+  location: class BabylonianSpiral
+/tmp/TestMochiToJavababylonian-spiral3688404268/001/BabylonianSpiral.java:29: error: incompatible types: String cannot be converted to int
+                h = push(h, new SAB(((Number)((Number)it.get("a")).doubleValue() * ((Number)it.get("a")).doubleValue()).doubleValue() + ((Number)((Number)(((Number)it.get("b")).doubleValue() + 1)).doubleValue() * ((Number)(((Number)it.get("b")).doubleValue() + 1)).doubleValue()).doubleValue(), it.get("a"), ((Number)it.get("b")).doubleValue() + 1));
+                                                             ^
+/tmp/TestMochiToJavababylonian-spiral3688404268/001/BabylonianSpiral.java:29: error: incompatible types: String cannot be converted to int
+                h = push(h, new SAB(((Number)((Number)it.get("a")).doubleValue() * ((Number)it.get("a")).doubleValue()).doubleValue() + ((Number)((Number)(((Number)it.get("b")).doubleValue() + 1)).doubleValue() * ((Number)(((Number)it.get("b")).doubleValue() + 1)).doubleValue()).doubleValue(), it.get("a"), ((Number)it.get("b")).doubleValue() + 1));
+                                                                                                   ^
+/tmp/TestMochiToJavababylonian-spiral3688404268/001/BabylonianSpiral.java:29: error: bad operand types for binary operator '*'
+                h = push(h, new SAB(((Number)((Number)it.get("a")).doubleValue() * ((Number)it.get("a")).doubleValue()).doubleValue() + ((Number)((Number)(((Number)it.get("b")).doubleValue() + 1)).doubleValue() * ((Number)(((Number)it.get("b")).doubleValue() + 1)).doubleValue()).doubleValue(), it.get("a"), ((Number)it.get("b")).doubleValue() + 1));
+                                                                                 ^
+  first type:  Number
+  second type: double
+/tmp/TestMochiToJavababylonian-spiral3688404268/001/BabylonianSpiral.java:29: error: incompatible types: String cannot be converted to int
+                h = push(h, new SAB(((Number)((Number)it.get("a")).doubleValue() * ((Number)it.get("a")).doubleValue()).doubleValue() + ((Number)((Number)(((Number)it.get("b")).doubleValue() + 1)).doubleValue() * ((Number)(((Number)it.get("b")).doubleValue() + 1)).doubleValue()).doubleValue(), it.get("a"), ((Number)it.get("b")).doubleValue() + 1));
+                                                                                                                                                                           ^
+/tmp/TestMochiToJavababylonian-spiral3688404268/001/BabylonianSpiral.java:29: error: incompatible types: String cannot be converted to int
+                h = push(h, new SAB(((Number)((Number)it.get("a")).doubleValue() * ((Number)it.get("a")).doubleValue()).doubleValue() + ((Number)((Number)(((Number)it.get("b")).doubleValue() + 1)).doubleValue() * ((Number)(((Number)it.get("b")).doubleValue() + 1)).doubleValue()).doubleValue(), it.get("a"), ((Number)it.get("b")).doubleValue() + 1));
+                                                                                                                                                                                                                                               ^
+/tmp/TestMochiToJavababylonian-spiral3688404268/001/BabylonianSpiral.java:29: error: bad operand types for binary operator '*'
+                h = push(h, new SAB(((Number)((Number)it.get("a")).doubleValue() * ((Number)it.get("a")).doubleValue()).doubleValue() + ((Number)((Number)(((Number)it.get("b")).doubleValue() + 1)).doubleValue() * ((Number)(((Number)it.get("b")).doubleValue() + 1)).doubleValue()).doubleValue(), it.get("a"), ((Number)it.get("b")).doubleValue() + 1));
+                                                                                                                                                                                                                   ^
+  first type:  Number
+  second type: double
+/tmp/TestMochiToJavababylonian-spiral3688404268/001/BabylonianSpiral.java:29: error: incompatible types: String cannot be converted to int
+                h = push(h, new SAB(((Number)((Number)it.get("a")).doubleValue() * ((Number)it.get("a")).doubleValue()).doubleValue() + ((Number)((Number)(((Number)it.get("b")).doubleValue() + 1)).doubleValue() * ((Number)(((Number)it.get("b")).doubleValue() + 1)).doubleValue()).doubleValue(), it.get("a"), ((Number)it.get("b")).doubleValue() + 1));
+                                                                                                                                                                                                                                                                                                                                    ^
+/tmp/TestMochiToJavababylonian-spiral3688404268/001/BabylonianSpiral.java:29: error: incompatible types: String cannot be converted to int
+                h = push(h, new SAB(((Number)((Number)it.get("a")).doubleValue() * ((Number)it.get("a")).doubleValue()).doubleValue() + ((Number)((Number)(((Number)it.get("b")).doubleValue() + 1)).doubleValue() * ((Number)(((Number)it.get("b")).doubleValue() + 1)).doubleValue()).doubleValue(), it.get("a"), ((Number)it.get("b")).doubleValue() + 1));
+                                                                                                                                                                                                                                                                                                              ^
+/tmp/TestMochiToJavababylonian-spiral3688404268/001/BabylonianSpiral.java:57: error: bad operand types for binary operator '*'
+            int cross = ((Number)((Number)p.get(0)).doubleValue() * ((Number)dir.get(1)).doubleValue()).doubleValue() - ((Number)((Number)p.get(1)).doubleValue() * ((Number)dir.get(0)).doubleValue()).doubleValue();
+                                                                  ^
+  first type:  Number
+  second type: double
+/tmp/TestMochiToJavababylonian-spiral3688404268/001/BabylonianSpiral.java:57: error: bad operand types for binary operator '*'
+            int cross = ((Number)((Number)p.get(0)).doubleValue() * ((Number)dir.get(1)).doubleValue()).doubleValue() - ((Number)((Number)p.get(1)).doubleValue() * ((Number)dir.get(0)).doubleValue()).doubleValue();
+                                                                                                                                                                  ^
+  first type:  Number
+  second type: double
+/tmp/TestMochiToJavababylonian-spiral3688404268/001/BabylonianSpiral.java:59: error: bad operand types for binary operator '*'
+                int dot = ((Number)((Number)p.get(0)).doubleValue() * ((Number)dir.get(0)).doubleValue()).doubleValue() + ((Number)((Number)p.get(1)).doubleValue() * ((Number)dir.get(1)).doubleValue()).doubleValue();
+                                                                    ^
+  first type:  Number
+  second type: double
+/tmp/TestMochiToJavababylonian-spiral3688404268/001/BabylonianSpiral.java:59: error: bad operand types for binary operator '*'
+                int dot = ((Number)((Number)p.get(0)).doubleValue() * ((Number)dir.get(0)).doubleValue()).doubleValue() + ((Number)((Number)p.get(1)).doubleValue() * ((Number)dir.get(1)).doubleValue()).doubleValue();
+                                                                                                                                                                    ^
+  first type:  Number
+  second type: double
+/tmp/TestMochiToJavababylonian-spiral3688404268/001/BabylonianSpiral.java:66: error: cannot find symbol
+        return new DHeapN(best, h, nv);
+                   ^
+  symbol:   class DHeapN
+  location: class BabylonianSpiral
+/tmp/TestMochiToJavababylonian-spiral3688404268/001/BabylonianSpiral.java:78: error: cannot find symbol
+            Map<String,any> st = step(heap, nv, dir);
+                       ^
+  symbol:   class any
+  location: class BabylonianSpiral
+/tmp/TestMochiToJavababylonian-spiral3688404268/001/BabylonianSpiral.java:79: error: cannot find symbol
+            dir = (List<Integer>)((any)st.get("d"));
+                                   ^
+  symbol:   class any
+  location: class BabylonianSpiral
+/tmp/TestMochiToJavababylonian-spiral3688404268/001/BabylonianSpiral.java:80: error: cannot find symbol
+            heap = (List<Map<String,Integer>>)((any)st.get("heap"));
+                                                ^
+  symbol:   class any
+  location: class BabylonianSpiral
+/tmp/TestMochiToJavababylonian-spiral3688404268/001/BabylonianSpiral.java:81: error: cannot find symbol
+            nv = (int)(Integer.parseInt(((any)st.get("n"))));
+                                          ^
+  symbol:   class any
+  location: class BabylonianSpiral
+/tmp/TestMochiToJavababylonian-spiral3688404268/001/BabylonianSpiral.java:101: error: incompatible types: List<Integer> cannot be converted to List<List<Integer>>
+            List<List<Integer>> p = pts.get(i);
+                                           ^
+/tmp/TestMochiToJavababylonian-spiral3688404268/001/BabylonianSpiral.java:102: error: incompatible types: String cannot be converted to Number
+            String s = pad(((Number)((Number)((Number)"(" + ((Number)String.valueOf(p.get(0))).doubleValue()).doubleValue() + ", ").doubleValue() + ((Number)String.valueOf(p.get(1))).doubleValue()).doubleValue() + ")", 10);
+                                                      ^
+/tmp/TestMochiToJavababylonian-spiral3688404268/001/BabylonianSpiral.java:102: error: incompatible types: String cannot be converted to Number
+            String s = pad(((Number)((Number)((Number)"(" + ((Number)String.valueOf(p.get(0))).doubleValue()).doubleValue() + ", ").doubleValue() + ((Number)String.valueOf(p.get(1))).doubleValue()).doubleValue() + ")", 10);
+                                                                                   ^
+/tmp/TestMochiToJavababylonian-spiral3688404268/001/BabylonianSpiral.java:102: error: cannot find symbol
+            String s = pad(((Number)((Number)((Number)"(" + ((Number)String.valueOf(p.get(0))).doubleValue()).doubleValue() + ", ").doubleValue() + ((Number)String.valueOf(p.get(1))).doubleValue()).doubleValue() + ")", 10);
+                                                                                                                                   ^
+  symbol:   method doubleValue()
+  location: class String
+/tmp/TestMochiToJavababylonian-spiral3688404268/001/BabylonianSpiral.java:102: error: incompatible types: String cannot be converted to Number
+            String s = pad(((Number)((Number)((Number)"(" + ((Number)String.valueOf(p.get(0))).doubleValue()).doubleValue() + ", ").doubleValue() + ((Number)String.valueOf(p.get(1))).doubleValue()).doubleValue() + ")", 10);
+                                                                                                                                                                           ^
+Note: /tmp/TestMochiToJavababylonian-spiral3688404268/001/BabylonianSpiral.java uses unchecked or unsafe operations.
+Note: Recompile with -Xlint:unchecked for details.
+Note: Some messages have been simplified; recompile with -Xdiags:verbose to get full output
+37 errors
---FILE---
@@ -0,0 +1,119 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:21Z
+// babylonian-spiral.mochi
+import java.util.*;
+
+public class BabylonianSpiral {
+    static List<Map<String,Integer>> push(List<Map<String,Integer>> h, Map<String,Integer> it) {
+        h.add(it);
+        int i = h.size() - 1;
+        while (i > 0 && String.valueOf(((List)h.get(i - 1)).get("s")).compareTo(String.valueOf(((List)h.get(i)).get("s"))) > 0) {
+            List<Map<String,Integer>> tmp = h.get(i - 1);
+            h.set(i - 1, h.get(i));
+            h.set(i, tmp);
+            i = (int)(i - 1);
+        }
+        return h;
+    }
+    static Map<String,any> step(List<Map<String,Integer>> h, int nv, List<Integer> dir) {
+        while (Objects.equals(h.size(), 0) || String.valueOf(nv * nv).compareTo(String.valueOf(((List)h.get(0)).get("s"))) <= 0) {
+            h = push(h, new SAB(nv * nv, nv, 0));
+            nv = (int)(nv + 1);
+        }
+        List<Map<String,Integer>> s = ((List)h.get(0)).get("s");
+        List<List<Integer>> v = Arrays.asList();
+        while (h.size() > 0 && Objects.equals(((List)h.get(0)).get("s"), s)) {
+            List<Map<String,Integer>> it = h.get(0);
+            h = ((List)h).subList(1, h.size());
+            v.add(Arrays.asList(it.get("a"), it.get("b")));
+            if (String.valueOf(it.get("a")).compareTo(String.valueOf(it.get("b"))) > 0) {
+                h = push(h, new SAB(((Number)((Number)it.get("a")).doubleValue() * ((Number)it.get("a")).doubleValue()).doubleValue() + ((Number)((Number)(((Number)it.get("b")).doubleValue() + 1)).doubleValue() * ((Number)(((Number)it.get("b")).doubleValue() + 1)).doubleValue()).doubleValue(), it.get("a"), ((Number)it.get("b")).doubleValue() + 1));
+            }
+        }
+        List<List<Integer>> list = Arrays.asList();
+        for (List<Integer> p : v) {
+            list.add(p);
+        }
+        List<List<Integer>> temp = list;
+        for (List<Integer> p : temp) {
+            if (!Objects.equals(p.get(0), p.get(1))) {
+                list.add(Arrays.asList(p.get(1), p.get(0)));
+            }
+        }
+        temp = list;
+        for (List<Integer> p : temp) {
+            if (!Objects.equals(p.get(1), 0)) {
+                list.add(Arrays.asList(p.get(0), -p.get(1)));
+            }
+        }
+        temp = list;
+        for (List<Integer> p : temp) {
+            if (!Objects.equals(p.get(0), 0)) {
+                list.add(Arrays.asList(-p.get(0), p.get(1)));
+            }
+        }
+        int bestDot = -999999999;
+        List<Integer> best = dir;
+        for (List<Integer> p : list) {
+            int cross = ((Number)((Number)p.get(0)).doubleValue() * ((Number)dir.get(1)).doubleValue()).doubleValue() - ((Number)((Number)p.get(1)).doubleValue() * ((Number)dir.get(0)).doubleValue()).doubleValue();
+            if (cross >= 0) {
+                int dot = ((Number)((Number)p.get(0)).doubleValue() * ((Number)dir.get(0)).doubleValue()).doubleValue() + ((Number)((Number)p.get(1)).doubleValue() * ((Number)dir.get(1)).doubleValue()).doubleValue();
+                if (dot > bestDot) {
+                    bestDot = (int)(dot);
+                    best = p;
+                }
+            }
+        }
+        return new DHeapN(best, h, nv);
+    }
+    static List<List<Integer>> positions(int n) {
+        List<List<Integer>> pos = Arrays.asList();
+        int x = 0;
+        int y = 0;
+        List<Integer> dir = Arrays.asList(0, 1);
+        List<Map<String,Integer>> heap = Arrays.asList();
+        int nv = 1;
+        int i = 0;
+        while (i < n) {
+            pos.add(Arrays.asList(x, y));
+            Map<String,any> st = step(heap, nv, dir);
+            dir = (List<Integer>)((any)st.get("d"));
+            heap = (List<Map<String,Integer>>)((any)st.get("heap"));
+            nv = (int)(Integer.parseInt(((any)st.get("n"))));
+            x = (int)(x + ((Number)dir.get(0)).doubleValue());
+            y = (int)(y + ((Number)dir.get(1)).doubleValue());
+            i = (int)(i + 1);
+        }
+        return pos;
+    }
+    static String pad(String s, int w) {
+        String r = s;
+        while (r.length() < w) {
+            r = r + " ";
+        }
+        return r;
+    }
+    static void main() {
+        List<List<Integer>> pts = positions(40);
+        System.out.println("The first 40 Babylonian spiral points are:");
+        String line = "";
+        int i = 0;
+        while (i < pts.size()) {
+            List<List<Integer>> p = pts.get(i);
+            String s = pad(((Number)((Number)((Number)"(" + ((Number)String.valueOf(p.get(0))).doubleValue()).doubleValue() + ", ").doubleValue() + ((Number)String.valueOf(p.get(1))).doubleValue()).doubleValue() + ")", 10);
+            line = line + s;
+            if (Objects.equals((i + 1) % 10, 0)) {
+                System.out.println(line);
+                line = "";
+            }
+            i = (int)(i + 1);
+        }
+    }
+    static <T> List<T> append(List<T> list, T item) {
+        List<T> res = new ArrayList<>(list);
+        res.add(item);
+        return res;
+    }
+    public static void main(String[] args) {
+    main();
+    }
+}
---FILE---
@@ -0,0 +1,49 @@
+javac error: exit status 1
+/tmp/TestMochiToJavabalanced-ternary4217536837/001/BalancedTernary.java:13: error: cannot find symbol
+    static Map<String,any> btString(String s) {
+                      ^
+  symbol:   class any
+  location: class BalancedTernary
+/tmp/TestMochiToJavabalanced-ternary4217536837/001/BalancedTernary.java:31: error: cannot find symbol
+                        return new BtOk(Arrays.asList(), false);
+                                   ^
+  symbol:   class BtOk
+  location: class BalancedTernary
+/tmp/TestMochiToJavabalanced-ternary4217536837/001/BalancedTernary.java:37: error: cannot find symbol
+        return new BtOk(b, true);
+                   ^
+  symbol:   class BtOk
+  location: class BalancedTernary
+/tmp/TestMochiToJavabalanced-ternary4217536837/001/BalancedTernary.java:46: error: incompatible types: Integer cannot be converted to List<Integer>
+            List<Integer> d = b.get(i);
+                                   ^
+/tmp/TestMochiToJavabalanced-ternary4217536837/001/BalancedTernary.java:70: error: incompatible types: int cannot be converted to String
+            n = (int)(Integer.parseInt((n / 3)));
+                                          ^
+/tmp/TestMochiToJavabalanced-ternary4217536837/001/BalancedTernary.java:90: error: bad operand types for binary operator '*'
+            r = (int)(r + ((Number)((Number)b.get(i)).doubleValue() * pt).doubleValue());
+                                                                    ^
+  first type:  Number
+  second type: int
+/tmp/TestMochiToJavabalanced-ternary4217536837/001/BalancedTernary.java:125: error: cannot find symbol
+        Map<String,any> ares = btString("+-0++0+");
+                   ^
+  symbol:   class any
+  location: class BalancedTernary
+/tmp/TestMochiToJavabalanced-ternary4217536837/001/BalancedTernary.java:126: error: cannot find symbol
+        Map<String,any> a = ares.get("bt");
+                   ^
+  symbol:   class any
+  location: class BalancedTernary
+/tmp/TestMochiToJavabalanced-ternary4217536837/001/BalancedTernary.java:128: error: cannot find symbol
+        Map<String,any> cres = btString("+-++-");
+                   ^
+  symbol:   class any
+  location: class BalancedTernary
+/tmp/TestMochiToJavabalanced-ternary4217536837/001/BalancedTernary.java:129: error: cannot find symbol
+        Map<String,any> c = cres.get("bt");
+                   ^
+  symbol:   class any
+  location: class BalancedTernary
+Note: Some messages have been simplified; recompile with -Xdiags:verbose to get full output
+10 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:22Z
 // balanced-ternary.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,28 @@
+javac error: exit status 1
+/tmp/TestMochiToJavabarnsley-fern775541552/001/BarnsleyFern.java:24: error: incompatible types: double cannot be converted to String
+    int height = Integer.parseInt((width * dy / dx));
+                                              ^
+/tmp/TestMochiToJavabarnsley-fern775541552/001/BarnsleyFern.java:40: error: incompatible types: double cannot be converted to String
+    int ix = Integer.parseInt(((Double.parseDouble(String.valueOf(width))) * (x - xMin) / dx));
+                                                                                        ^
+/tmp/TestMochiToJavabarnsley-fern775541552/001/BarnsleyFern.java:41: error: incompatible types: double cannot be converted to String
+    int iy = Integer.parseInt(((Double.parseDouble(String.valueOf(height))) * (yMax - y) / dy));
+                                                                                         ^
+/tmp/TestMochiToJavabarnsley-fern775541552/001/BarnsleyFern.java:49: error: incompatible types: Integer cannot be converted to List<Integer>
+        List<Integer> r = res.get(1);
+                                 ^
+/tmp/TestMochiToJavabarnsley-fern775541552/001/BarnsleyFern.java:50: error: bad operand types for binary operator '<'
+        if (r < 85) {
+              ^
+  first type:  List<Integer>
+  second type: int
+/tmp/TestMochiToJavabarnsley-fern775541552/001/BarnsleyFern.java:56: error: incompatible types: double cannot be converted to String
+        ix = (int)(Integer.parseInt(((Double.parseDouble(String.valueOf(width))) * (x - xMin) / dx)));
+                                                                                              ^
+/tmp/TestMochiToJavabarnsley-fern775541552/001/BarnsleyFern.java:57: error: incompatible types: double cannot be converted to String
+        iy = (int)(Integer.parseInt(((Double.parseDouble(String.valueOf(height))) * (yMax - y) / dy)));
+                                                                                               ^
+Note: /tmp/TestMochiToJavabarnsley-fern775541552/001/BarnsleyFern.java uses unchecked or unsafe operations.
+Note: Recompile with -Xlint:unchecked for details.
+Note: Some messages have been simplified; recompile with -Xdiags:verbose to get full output
+7 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:23Z
 // barnsley-fern.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,32 @@
+javac error: exit status 1
+/tmp/TestMochiToJavabase64-decode-data1416187134/001/Base64DecodeData.java:6: error: cannot find symbol
+    static String enc = base64Encode(msg);
+                                     ^
+  symbol:   variable msg
+  location: class Base64DecodeData
+/tmp/TestMochiToJavabase64-decode-data1416187134/001/Base64DecodeData.java:25: error: cannot find symbol
+        M0123456789 digits = new M0123456789(0, 1, 2, 3, 4, 5, 6, 7, 8, 9);
+        ^
+  symbol:   class M0123456789
+  location: class Base64DecodeData
+/tmp/TestMochiToJavabase64-decode-data1416187134/001/Base64DecodeData.java:25: error: cannot find symbol
+        M0123456789 digits = new M0123456789(0, 1, 2, 3, 4, 5, 6, 7, 8, 9);
+                                 ^
+  symbol:   class M0123456789
+  location: class Base64DecodeData
+/tmp/TestMochiToJavabase64-decode-data1416187134/001/Base64DecodeData.java:96: error: incompatible types: int cannot be converted to String
+            val = (int)(Integer.parseInt((val / 2)));
+                                              ^
+/tmp/TestMochiToJavabase64-decode-data1416187134/001/Base64DecodeData.java:113: error: for-each not applicable to expression type
+        for (Number ch : text) {
+                         ^
+  required: array or java.lang.Iterable
+  found:    String
+/tmp/TestMochiToJavabase64-decode-data1416187134/001/Base64DecodeData.java:114: error: incompatible types: Number cannot be converted to String
+            bin = bin + toBinary(ord(ch), 8);
+                                     ^
+/tmp/TestMochiToJavabase64-decode-data1416187134/001/Base64DecodeData.java:141: error: incompatible types: char cannot be converted to String
+            String ch = enc.charAt(i);
+                                  ^
+Note: Some messages have been simplified; recompile with -Xdiags:verbose to get full output
+7 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:24Z
 // base64-decode-data.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,21 @@
+javac error: exit status 1
+/tmp/TestMochiToJavabenfords-law755990718/001/BenfordsLaw.java:7: error: incompatible types: double cannot be converted to String
+        return Double.parseDouble(String.valueOf((Integer.parseInt(x))));
+                                                                   ^
+/tmp/TestMochiToJavabenfords-law755990718/001/BenfordsLaw.java:71: error: incompatible types: double cannot be converted to String
+        return Integer.parseInt(x);
+                                ^
+/tmp/TestMochiToJavabenfords-law755990718/001/BenfordsLaw.java:76: error: incompatible types: Number cannot be converted to double
+            int d = leadingDigit(n);
+                                 ^
+/tmp/TestMochiToJavabenfords-law755990718/001/BenfordsLaw.java:78: error: incompatible types: double cannot be converted to Integer
+                counts.set(d - 1, ((Number)counts.get(d - 1)).doubleValue() + 1);
+                                                                            ^
+/tmp/TestMochiToJavabenfords-law755990718/001/BenfordsLaw.java:87: error: incompatible types: Integer cannot be converted to List
+            double obs = ((Number)(Double.parseDouble(String.valueOf(((List)counts.get(i)))))).doubleValue() / (Double.parseDouble(String.valueOf(total)));
+                                                                                      ^
+/tmp/TestMochiToJavabenfords-law755990718/001/BenfordsLaw.java:88: error: incompatible types: String cannot be converted to Number
+            int line = "  " + String.valueOf(i + 1) + "  " + padFloat3(obs, 9) + "  " + ((Number)padFloat3(preds.get(i), 8)).doubleValue();
+                                                                                                          ^
+Note: Some messages have been simplified; recompile with -Xdiags:verbose to get full output
+6 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:24Z
 // benfords-law.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,74 @@
+javac error: exit status 1
+/tmp/TestMochiToJavabest-shuffle11505395/001/BestShuffle.java:9: error: cannot find symbol
+    static List<any> shuffleChars(String s, int seed) {
+                ^
+  symbol:   class any
+  location: class BestShuffle
+/tmp/TestMochiToJavabest-shuffle11505395/001/BestShuffle.java:34: error: cannot find symbol
+    static List<any> bestShuffle(String s, int seed) {
+                ^
+  symbol:   class any
+  location: class BestShuffle
+/tmp/TestMochiToJavabest-shuffle11505395/001/BestShuffle.java:21: error: incompatible types: String cannot be converted to List<String>
+            List<String> tmp = chars.get(idx);
+                                        ^
+/tmp/TestMochiToJavabest-shuffle11505395/001/BestShuffle.java:23: error: incompatible types: List<String> cannot be converted to String
+            chars.set(j, tmp);
+                         ^
+/tmp/TestMochiToJavabest-shuffle11505395/001/BestShuffle.java:29: error: incompatible types: String cannot be converted to Number
+            res = res + ((Number)chars.get(i)).doubleValue();
+                                          ^
+/tmp/TestMochiToJavabest-shuffle11505395/001/BestShuffle.java:35: error: cannot find symbol
+        List<any> r = shuffleChars(s, seed);
+             ^
+  symbol:   class any
+  location: class BestShuffle
+/tmp/TestMochiToJavabest-shuffle11505395/001/BestShuffle.java:36: error: cannot find symbol
+        List<any> t = r.get(0);
+             ^
+  symbol:   class any
+  location: class BestShuffle
+/tmp/TestMochiToJavabest-shuffle11505395/001/BestShuffle.java:37: error: cannot find symbol
+        List<any> sd = r.get(1);
+             ^
+  symbol:   class any
+  location: class BestShuffle
+/tmp/TestMochiToJavabest-shuffle11505395/001/BestShuffle.java:49: error: incompatible types: String cannot be converted to List<String>
+                    List<String> tmp = arr.get(i);
+                                              ^
+/tmp/TestMochiToJavabest-shuffle11505395/001/BestShuffle.java:51: error: incompatible types: List<String> cannot be converted to String
+                    arr.set(j, tmp);
+                               ^
+/tmp/TestMochiToJavabest-shuffle11505395/001/BestShuffle.java:69: error: incompatible types: String cannot be converted to Number
+            out = out + ((Number)arr.get(i)).doubleValue();
+                                        ^
+/tmp/TestMochiToJavabest-shuffle11505395/001/BestShuffle.java:79: error: cannot find symbol
+            List<any> r = bestShuffle(ts.get(i), seed);
+                 ^
+  symbol:   class any
+  location: class BestShuffle
+/tmp/TestMochiToJavabest-shuffle11505395/001/BestShuffle.java:80: error: cannot find symbol
+            List<any> shuf = r.get(0);
+                 ^
+  symbol:   class any
+  location: class BestShuffle
+/tmp/TestMochiToJavabest-shuffle11505395/001/BestShuffle.java:82: error: cannot find symbol
+            List<any> cnt = r.get(2);
+                 ^
+  symbol:   class any
+  location: class BestShuffle
+/tmp/TestMochiToJavabest-shuffle11505395/001/BestShuffle.java:83: error: incompatible types: String cannot be converted to Number
+            System.out.println(((Number)((Number)((Number)((Number)((Number)ts.get(i)).doubleValue() + " -> ").doubleValue() + shuf).doubleValue() + " (").doubleValue() + String.valueOf(cnt)).doubleValue() + ")");
+                                                                                  ^
+/tmp/TestMochiToJavabest-shuffle11505395/001/BestShuffle.java:83: error: cannot find symbol
+            System.out.println(((Number)((Number)((Number)((Number)((Number)ts.get(i)).doubleValue() + " -> ").doubleValue() + shuf).doubleValue() + " (").doubleValue() + String.valueOf(cnt)).doubleValue() + ")");
+                                                                                                              ^
+  symbol:   method doubleValue()
+  location: class String
+/tmp/TestMochiToJavabest-shuffle11505395/001/BestShuffle.java:83: error: cannot find symbol
+            System.out.println(((Number)((Number)((Number)((Number)((Number)ts.get(i)).doubleValue() + " -> ").doubleValue() + shuf).doubleValue() + " (").doubleValue() + String.valueOf(cnt)).doubleValue() + ")");
+                                                                                                                                                          ^
+  symbol:   method doubleValue()
+  location: class String
+Note: Some messages have been simplified; recompile with -Xdiags:verbose to get full output
+17 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:25Z
 // best-shuffle.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,98 @@
+javac error: exit status 1
+/tmp/TestMochiToJavabifid-cipher157086448/001/BifidCipher.java:6: error: cannot find symbol
+    static Map<String,any> square_to_maps(List<List<String>> square) {
+                      ^
+  symbol:   class any
+  location: class BifidCipher
+/tmp/TestMochiToJavabifid-cipher157086448/001/BifidCipher.java:11: error: incompatible types: List<String> cannot be converted to List<List<String>>
+            List<List<String>> row = square.get(x);
+                                               ^
+/tmp/TestMochiToJavabifid-cipher157086448/001/BifidCipher.java:14: error: incompatible types: List<String> cannot be converted to List<List<String>>
+                List<List<String>> ch = row.get(y);
+                                               ^
+/tmp/TestMochiToJavabifid-cipher157086448/001/BifidCipher.java:15: error: incompatible types: List<List<String>> cannot be converted to String
+                emap.put(ch, Arrays.asList(x, y));
+                         ^
+/tmp/TestMochiToJavabifid-cipher157086448/001/BifidCipher.java:16: error: incompatible types: List<List<String>> cannot be converted to String
+                dmap.put(String.valueOf(x) + "," + String.valueOf(y), ch);
+                                                                      ^
+/tmp/TestMochiToJavabifid-cipher157086448/001/BifidCipher.java:21: error: cannot find symbol
+        return new ED(emap, dmap);
+                   ^
+  symbol:   class ED
+  location: class BifidCipher
+/tmp/TestMochiToJavabifid-cipher157086448/001/BifidCipher.java:24: error: cannot find symbol
+        Object s = upper(text);
+                   ^
+  symbol:   method upper(String)
+  location: class BifidCipher
+/tmp/TestMochiToJavabifid-cipher157086448/001/BifidCipher.java:27: error: cannot find symbol
+        while (i < s.size()) {
+                    ^
+  symbol:   method size()
+  location: variable s of type Object
+/tmp/TestMochiToJavabifid-cipher157086448/001/BifidCipher.java:43: error: incompatible types: List<Integer> cannot be converted to Map<String,List<Integer>>
+            Map<String,List<Integer>> xy = emap.get(ch);
+                                                   ^
+/tmp/TestMochiToJavabifid-cipher157086448/001/BifidCipher.java:44: error: incompatible types: List<Integer> cannot be converted to Integer
+            row0.add(xy.get(0));
+                           ^
+/tmp/TestMochiToJavabifid-cipher157086448/001/BifidCipher.java:45: error: incompatible types: List<Integer> cannot be converted to Integer
+            row1.add(xy.get(1));
+                           ^
+/tmp/TestMochiToJavabifid-cipher157086448/001/BifidCipher.java:54: error: incompatible types: String cannot be converted to Number
+            int key = ((Number)((Number)String.valueOf(row0.get(j))).doubleValue() + ",").doubleValue() + ((Number)String.valueOf(row0.get(j + 1))).doubleValue();
+                                                      ^
+/tmp/TestMochiToJavabifid-cipher157086448/001/BifidCipher.java:54: error: cannot find symbol
+            int key = ((Number)((Number)String.valueOf(row0.get(j))).doubleValue() + ",").doubleValue() + ((Number)String.valueOf(row0.get(j + 1))).doubleValue();
+                                                                                         ^
+  symbol:   method doubleValue()
+  location: class String
+/tmp/TestMochiToJavabifid-cipher157086448/001/BifidCipher.java:54: error: incompatible types: String cannot be converted to Number
+            int key = ((Number)((Number)String.valueOf(row0.get(j))).doubleValue() + ",").doubleValue() + ((Number)String.valueOf(row0.get(j + 1))).doubleValue();
+                                                                                                                                 ^
+/tmp/TestMochiToJavabifid-cipher157086448/001/BifidCipher.java:55: error: incompatible types: String cannot be converted to Number
+            res = res + ((Number)dmap.get(key)).doubleValue();
+                                         ^
+/tmp/TestMochiToJavabifid-cipher157086448/001/BifidCipher.java:66: error: incompatible types: List<Integer> cannot be converted to Map<String,List<Integer>>
+            Map<String,List<Integer>> xy = emap.get(ch);
+                                                   ^
+/tmp/TestMochiToJavabifid-cipher157086448/001/BifidCipher.java:67: error: incompatible types: List<Integer> cannot be converted to Integer
+            coords.add(xy.get(0));
+                             ^
+/tmp/TestMochiToJavabifid-cipher157086448/001/BifidCipher.java:68: error: incompatible types: List<Integer> cannot be converted to Integer
+            coords.add(xy.get(1));
+                             ^
+/tmp/TestMochiToJavabifid-cipher157086448/001/BifidCipher.java:86: error: incompatible types: String cannot be converted to Number
+            int key = ((Number)((Number)String.valueOf(k1.get(j))).doubleValue() + ",").doubleValue() + ((Number)String.valueOf(k2.get(j))).doubleValue();
+                                                      ^
+/tmp/TestMochiToJavabifid-cipher157086448/001/BifidCipher.java:86: error: cannot find symbol
+            int key = ((Number)((Number)String.valueOf(k1.get(j))).doubleValue() + ",").doubleValue() + ((Number)String.valueOf(k2.get(j))).doubleValue();
+                                                                                       ^
+  symbol:   method doubleValue()
+  location: class String
+/tmp/TestMochiToJavabifid-cipher157086448/001/BifidCipher.java:86: error: incompatible types: String cannot be converted to Number
+            int key = ((Number)((Number)String.valueOf(k1.get(j))).doubleValue() + ",").doubleValue() + ((Number)String.valueOf(k2.get(j))).doubleValue();
+                                                                                                                               ^
+/tmp/TestMochiToJavabifid-cipher157086448/001/BifidCipher.java:87: error: incompatible types: String cannot be converted to Number
+            res = res + ((Number)dmap.get(key)).doubleValue();
+                                         ^
+/tmp/TestMochiToJavabifid-cipher157086448/001/BifidCipher.java:98: error: cannot find symbol
+        Map<String,any> maps = square_to_maps(squareRosetta);
+                   ^
+  symbol:   class any
+  location: class BifidCipher
+/tmp/TestMochiToJavabifid-cipher157086448/001/BifidCipher.java:99: error: cannot find symbol
+        Map<String,any> emap = maps.get("e");
+                   ^
+  symbol:   class any
+  location: class BifidCipher
+/tmp/TestMochiToJavabifid-cipher157086448/001/BifidCipher.java:100: error: cannot find symbol
+        Map<String,any> dmap = maps.get("d");
+                   ^
+  symbol:   class any
+  location: class BifidCipher
+Note: /tmp/TestMochiToJavabifid-cipher157086448/001/BifidCipher.java uses unchecked or unsafe operations.
+Note: Recompile with -Xlint:unchecked for details.
+Note: Some messages have been simplified; recompile with -Xdiags:verbose to get full output
+25 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:26Z
 // bifid-cipher.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,59 @@
+javac error: exit status 1
+/tmp/TestMochiToJavabin-given-limits3817489075/001/BinGivenLimits.java:16: error: incompatible types: Integer cannot be converted to List<Integer>
+            List<Integer> d = data.get(j);
+                                      ^
+/tmp/TestMochiToJavabin-given-limits3817489075/001/BinGivenLimits.java:28: error: incompatible types: double cannot be converted to Integer
+            bins.set(index, ((Number)bins.get(index)).doubleValue() + 1);
+                                                                    ^
+/tmp/TestMochiToJavabin-given-limits3817489075/001/BinGivenLimits.java:46: error: incompatible types: String cannot be converted to Number
+        System.out.println(((Number)((Number)"           < " + ((Number)padLeft(limits.get(0), 3)).doubleValue()).doubleValue() + " = ").doubleValue() + ((Number)padLeft(bins.get(0), 2)).doubleValue());
+                                             ^
+/tmp/TestMochiToJavabin-given-limits3817489075/001/BinGivenLimits.java:46: error: incompatible types: String cannot be converted to Number
+        System.out.println(((Number)((Number)"           < " + ((Number)padLeft(limits.get(0), 3)).doubleValue()).doubleValue() + " = ").doubleValue() + ((Number)padLeft(bins.get(0), 2)).doubleValue());
+                                                                               ^
+/tmp/TestMochiToJavabin-given-limits3817489075/001/BinGivenLimits.java:46: error: cannot find symbol
+        System.out.println(((Number)((Number)"           < " + ((Number)padLeft(limits.get(0), 3)).doubleValue()).doubleValue() + " = ").doubleValue() + ((Number)padLeft(bins.get(0), 2)).doubleValue());
+                                                                                                                                        ^
+  symbol:   method doubleValue()
+  location: class String
+/tmp/TestMochiToJavabin-given-limits3817489075/001/BinGivenLimits.java:46: error: incompatible types: String cannot be converted to Number
+        System.out.println(((Number)((Number)"           < " + ((Number)padLeft(limits.get(0), 3)).doubleValue()).doubleValue() + " = ").doubleValue() + ((Number)padLeft(bins.get(0), 2)).doubleValue());
+                                                                                                                                                                         ^
+/tmp/TestMochiToJavabin-given-limits3817489075/001/BinGivenLimits.java:49: error: incompatible types: String cannot be converted to Number
+            System.out.println(((Number)((Number)((Number)((Number)">= " + ((Number)padLeft(limits.get(i - 1), 3)).doubleValue()).doubleValue() + " and < ").doubleValue() + ((Number)padLeft(limits.get(i), 3)).doubleValue()).doubleValue() + " = ").doubleValue() + ((Number)padLeft(bins.get(i), 2)).doubleValue());
+                                                                   ^
+/tmp/TestMochiToJavabin-given-limits3817489075/001/BinGivenLimits.java:49: error: incompatible types: String cannot be converted to Number
+            System.out.println(((Number)((Number)((Number)((Number)">= " + ((Number)padLeft(limits.get(i - 1), 3)).doubleValue()).doubleValue() + " and < ").doubleValue() + ((Number)padLeft(limits.get(i), 3)).doubleValue()).doubleValue() + " = ").doubleValue() + ((Number)padLeft(bins.get(i), 2)).doubleValue());
+                                                                                           ^
+/tmp/TestMochiToJavabin-given-limits3817489075/001/BinGivenLimits.java:49: error: cannot find symbol
+            System.out.println(((Number)((Number)((Number)((Number)">= " + ((Number)padLeft(limits.get(i - 1), 3)).doubleValue()).doubleValue() + " and < ").doubleValue() + ((Number)padLeft(limits.get(i), 3)).doubleValue()).doubleValue() + " = ").doubleValue() + ((Number)padLeft(bins.get(i), 2)).doubleValue());
+                                                                                                                                                            ^
+  symbol:   method doubleValue()
+  location: class String
+/tmp/TestMochiToJavabin-given-limits3817489075/001/BinGivenLimits.java:49: error: incompatible types: String cannot be converted to Number
+            System.out.println(((Number)((Number)((Number)((Number)">= " + ((Number)padLeft(limits.get(i - 1), 3)).doubleValue()).doubleValue() + " and < ").doubleValue() + ((Number)padLeft(limits.get(i), 3)).doubleValue()).doubleValue() + " = ").doubleValue() + ((Number)padLeft(bins.get(i), 2)).doubleValue());
+                                                                                                                                                                                             ^
+/tmp/TestMochiToJavabin-given-limits3817489075/001/BinGivenLimits.java:49: error: cannot find symbol
+            System.out.println(((Number)((Number)((Number)((Number)">= " + ((Number)padLeft(limits.get(i - 1), 3)).doubleValue()).doubleValue() + " and < ").doubleValue() + ((Number)padLeft(limits.get(i), 3)).doubleValue()).doubleValue() + " = ").doubleValue() + ((Number)padLeft(bins.get(i), 2)).doubleValue());
+                                                                                                                                                                                                                                                      ^
+  symbol:   method doubleValue()
+  location: class String
+/tmp/TestMochiToJavabin-given-limits3817489075/001/BinGivenLimits.java:49: error: incompatible types: String cannot be converted to Number
+            System.out.println(((Number)((Number)((Number)((Number)">= " + ((Number)padLeft(limits.get(i - 1), 3)).doubleValue()).doubleValue() + " and < ").doubleValue() + ((Number)padLeft(limits.get(i), 3)).doubleValue()).doubleValue() + " = ").doubleValue() + ((Number)padLeft(bins.get(i), 2)).doubleValue());
+                                                                                                                                                                                                                                                                                       ^
+/tmp/TestMochiToJavabin-given-limits3817489075/001/BinGivenLimits.java:52: error: incompatible types: String cannot be converted to Number
+        System.out.println(((Number)((Number)">= " + ((Number)padLeft(limits.get(n - 1), 3)).doubleValue()).doubleValue() + "           = ").doubleValue() + ((Number)padLeft(bins.get(n), 2)).doubleValue());
+                                             ^
+/tmp/TestMochiToJavabin-given-limits3817489075/001/BinGivenLimits.java:52: error: incompatible types: String cannot be converted to Number
+        System.out.println(((Number)((Number)">= " + ((Number)padLeft(limits.get(n - 1), 3)).doubleValue()).doubleValue() + "           = ").doubleValue() + ((Number)padLeft(bins.get(n), 2)).doubleValue());
+                                                                     ^
+/tmp/TestMochiToJavabin-given-limits3817489075/001/BinGivenLimits.java:52: error: cannot find symbol
+        System.out.println(((Number)((Number)">= " + ((Number)padLeft(limits.get(n - 1), 3)).doubleValue()).doubleValue() + "           = ").doubleValue() + ((Number)padLeft(bins.get(n), 2)).doubleValue());
+                                                                                                                                            ^
+  symbol:   method doubleValue()
+  location: class String
+/tmp/TestMochiToJavabin-given-limits3817489075/001/BinGivenLimits.java:52: error: incompatible types: String cannot be converted to Number
+        System.out.println(((Number)((Number)">= " + ((Number)padLeft(limits.get(n - 1), 3)).doubleValue()).doubleValue() + "           = ").doubleValue() + ((Number)padLeft(bins.get(n), 2)).doubleValue());
+                                                                                                                                                                             ^
+Note: Some messages have been simplified; recompile with -Xdiags:verbose to get full output
+16 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:26Z
 // bin-given-limits.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,6 @@
+javac error: exit status 1
+/tmp/TestMochiToJavabinary-digits2569283840/001/BinaryDigits.java:12: error: incompatible types: int cannot be converted to String
+            x = (int)(Integer.parseInt((x / 2)));
+                                          ^
+Note: Some messages have been simplified; recompile with -Xdiags:verbose to get full output
+1 error
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:27Z
 // binary-digits.mochi
 public class BinaryDigits {
     static String toBin(int n) {
---FILE---
@@ -0,0 +1,8 @@
+type error: error[T007]: argument 2: expected int, got bigint
+  --> /workspace/mochi/tests/rosetta/x/Mochi/binary-strings.mochi:7:10
+
+  7 |   return substring(letters, idx, idx + 1)
+    |          ^
+
+help:
+  Ensure the argument type matches the function’s signature.
\ No newline at end of file
---FILE---
@@ -0,0 +1,14 @@
+javac error: exit status 1
+/tmp/TestMochiToJavabioinformatics-base-count456149524/001/BioinformaticsBaseCount.java:16: error: incompatible types: String cannot be converted to int
+    int dna = "" + "CGTAAAAAATTACAACGTCCTTTGGCTATCTCTTAAACTCCTGCTAAATG" + "CTCGTGCTTTCCAATTATGTAAGCGTTCCGAGACGGGGTGGTCGATTCTG" + "AGGACAAAGGTCAAGATGGAGCGCATCGAACGCAATAAGGATCATTTGAT" + "GGGACGTTTCGTCGACAAAGTCTTGTTTCGAGAGTAACGGCTACCGTCTT" + "CGATTCTGCTTATAACACTATGTTCTTATGAAATGGATGTTCTGAGTTGG" + "TCAGTCCCAATGTGCGGGGTTTCTTTTAGTACGTCGGGAGTGGTATTATA" + "TTTAATTTTTCTATATAGCGATCTGTATTTAAGCAATTCATTTAGGTTAT" + "CGCCGCGATGCTCGGTTCGGACCGCCAAGCATCTGGCTCCACTGCTAGTG" + "TCCTAAATTTGAATGGCAAACACAAATAAGATTTAGCAATTCGTGTAGAC" + "GACCGGGGACTTGCATGATGGGAGCAGCTTTGTTAAACTACGAACGTAAT";
+              ^
+/tmp/TestMochiToJavabioinformatics-base-count456149524/001/BioinformaticsBaseCount.java:18: error: int cannot be dereferenced
+    int le = dna.size();
+                ^
+/tmp/TestMochiToJavabioinformatics-base-count456149524/001/BioinformaticsBaseCount.java:25: error: incompatible types: int cannot be converted to List
+        System.out.println(padLeft(String.valueOf(i), 5) + ": " + ((List)dna).subList(i, k));
+                                                                         ^
+/tmp/TestMochiToJavabioinformatics-base-count456149524/001/BioinformaticsBaseCount.java:34: error: int cannot be dereferenced
+        String ch = dna.substring(idx, idx + 1);
+                       ^
+4 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:27Z
 // bioinformatics-base-count.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,34 @@
+javac error: exit status 1
+/tmp/TestMochiToJavabioinformatics-global-alignment2931457577/001/BioinformaticsGlobalAlignment.java:101: error: incompatible types: String cannot be converted to List<String>
+            List<String> s1 = arr.get(i);
+                                     ^
+/tmp/TestMochiToJavabioinformatics-global-alignment2931457577/001/BioinformaticsGlobalAlignment.java:105: error: incompatible types: List<String> cannot be converted to String
+                if (j != i && containsStr(arr.get(j), s1)) {
+                                                      ^
+/tmp/TestMochiToJavabioinformatics-global-alignment2931457577/001/BioinformaticsGlobalAlignment.java:112: error: incompatible types: List<String> cannot be converted to String
+                filtered.add(s1);
+                             ^
+/tmp/TestMochiToJavabioinformatics-global-alignment2931457577/001/BioinformaticsGlobalAlignment.java:131: error: incompatible types: List<String> cannot be converted to List<List<String>>
+            List<List<String>> perm = perms.get(idx);
+                                               ^
+/tmp/TestMochiToJavabioinformatics-global-alignment2931457577/001/BioinformaticsGlobalAlignment.java:132: error: incompatible types: List<String> cannot be converted to List<List<String>>
+            List<List<String>> sup = perm.get(0);
+                                             ^
+/tmp/TestMochiToJavabioinformatics-global-alignment2931457577/001/BioinformaticsGlobalAlignment.java:135: error: incompatible types: List<String> cannot be converted to String
+                int ov = headTailOverlap(perm.get(i), perm.get(i + 1));
+                                                 ^
+/tmp/TestMochiToJavabioinformatics-global-alignment2931457577/001/BioinformaticsGlobalAlignment.java:136: error: cannot find symbol
+                sup = sup + ((Number)perm.get(i + 1).substring(ov, perm.get(i + 1).size())).doubleValue();
+                                                    ^
+  symbol:   method substring(int,int)
+  location: interface List<String>
+/tmp/TestMochiToJavabioinformatics-global-alignment2931457577/001/BioinformaticsGlobalAlignment.java:136: error: bad operand types for binary operator '+'
+                sup = sup + ((Number)perm.get(i + 1).substring(ov, perm.get(i + 1).size())).doubleValue();
+                          ^
+  first type:  List<List<String>>
+  second type: double
+/tmp/TestMochiToJavabioinformatics-global-alignment2931457577/001/BioinformaticsGlobalAlignment.java:140: error: incompatible types: List<List<String>> cannot be converted to String
+                shortest = sup;
+                           ^
+Note: Some messages have been simplified; recompile with -Xdiags:verbose to get full output
+9 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:28Z
 // bioinformatics-global-alignment.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,70 @@
+javac error: exit status 1
+/tmp/TestMochiToJavabioinformatics-sequence-mutation1051029363/001/BioinformaticsSequenceMutation.java:19: error: cannot find symbol
+    static List<any> makeSeq(int s, int le) {
+                ^
+  symbol:   class any
+  location: class BioinformaticsSequenceMutation
+/tmp/TestMochiToJavabioinformatics-sequence-mutation1051029363/001/BioinformaticsSequenceMutation.java:32: error: cannot find symbol
+    static List<any> mutate(int s, String dna, List<Integer> w) {
+                ^
+  symbol:   class any
+  location: class BioinformaticsSequenceMutation
+/tmp/TestMochiToJavabioinformatics-sequence-mutation1051029363/001/BioinformaticsSequenceMutation.java:26: error: incompatible types: Integer cannot be converted to List
+            int idx = Integer.parseInt(((List)r.get(1)));
+                                                   ^
+/tmp/TestMochiToJavabioinformatics-sequence-mutation1051029363/001/BioinformaticsSequenceMutation.java:37: error: incompatible types: Integer cannot be converted to List
+        int p = Integer.parseInt(((List)r.get(1)));
+                                             ^
+/tmp/TestMochiToJavabioinformatics-sequence-mutation1051029363/001/BioinformaticsSequenceMutation.java:40: error: incompatible types: Integer cannot be converted to List
+        int x = Integer.parseInt(((List)r.get(1)));
+                                             ^
+/tmp/TestMochiToJavabioinformatics-sequence-mutation1051029363/001/BioinformaticsSequenceMutation.java:50: error: incompatible types: Integer cannot be converted to List
+            int idx = Integer.parseInt(((List)r.get(1)));
+                                                   ^
+/tmp/TestMochiToJavabioinformatics-sequence-mutation1051029363/001/BioinformaticsSequenceMutation.java:52: error: incompatible types: String cannot be converted to Number
+            System.out.println(((Number)((Number)((Number)"  Change @" + padLeft(String.valueOf(p), 3) + " '" + ((Number)arr.get(p)).doubleValue()).doubleValue() + "' to '").doubleValue() + b).doubleValue() + "'");
+                                                          ^
+/tmp/TestMochiToJavabioinformatics-sequence-mutation1051029363/001/BioinformaticsSequenceMutation.java:52: error: incompatible types: String cannot be converted to Number
+            System.out.println(((Number)((Number)((Number)"  Change @" + padLeft(String.valueOf(p), 3) + " '" + ((Number)arr.get(p)).doubleValue()).doubleValue() + "' to '").doubleValue() + b).doubleValue() + "'");
+                                                                                                                                ^
+/tmp/TestMochiToJavabioinformatics-sequence-mutation1051029363/001/BioinformaticsSequenceMutation.java:52: error: cannot find symbol
+            System.out.println(((Number)((Number)((Number)"  Change @" + padLeft(String.valueOf(p), 3) + " '" + ((Number)arr.get(p)).doubleValue()).doubleValue() + "' to '").doubleValue() + b).doubleValue() + "'");
+                                                                                                                                                                             ^
+  symbol:   method doubleValue()
+  location: class String
+/tmp/TestMochiToJavabioinformatics-sequence-mutation1051029363/001/BioinformaticsSequenceMutation.java:52: error: cannot find symbol
+            System.out.println(((Number)((Number)((Number)"  Change @" + padLeft(String.valueOf(p), 3) + " '" + ((Number)arr.get(p)).doubleValue()).doubleValue() + "' to '").doubleValue() + b).doubleValue() + "'");
+                                                                                                                                                                                                ^
+  symbol:   method doubleValue()
+  location: class String
+/tmp/TestMochiToJavabioinformatics-sequence-mutation1051029363/001/BioinformaticsSequenceMutation.java:58: error: incompatible types: String cannot be converted to Number
+            out = out + ((Number)arr.get(i)).doubleValue();
+                                        ^
+/tmp/TestMochiToJavabioinformatics-sequence-mutation1051029363/001/BioinformaticsSequenceMutation.java:113: error: incompatible types: String cannot be converted to Number
+        return ((Number)((Number)((Number)((Number)((Number)"  Change: " + ((Number)String.valueOf(w.get(0))).doubleValue()).doubleValue() + "\n  Delete: ").doubleValue() + ((Number)String.valueOf(w.get(1))).doubleValue()).doubleValue() + "\n  Insert: ").doubleValue() + ((Number)String.valueOf(w.get(2))).doubleValue()).doubleValue() + "\n";
+                                                            ^
+/tmp/TestMochiToJavabioinformatics-sequence-mutation1051029363/001/BioinformaticsSequenceMutation.java:113: error: incompatible types: String cannot be converted to Number
+        return ((Number)((Number)((Number)((Number)((Number)"  Change: " + ((Number)String.valueOf(w.get(0))).doubleValue()).doubleValue() + "\n  Delete: ").doubleValue() + ((Number)String.valueOf(w.get(1))).doubleValue()).doubleValue() + "\n  Insert: ").doubleValue() + ((Number)String.valueOf(w.get(2))).doubleValue()).doubleValue() + "\n";
+                                                                                                  ^
+/tmp/TestMochiToJavabioinformatics-sequence-mutation1051029363/001/BioinformaticsSequenceMutation.java:113: error: cannot find symbol
+        return ((Number)((Number)((Number)((Number)((Number)"  Change: " + ((Number)String.valueOf(w.get(0))).doubleValue()).doubleValue() + "\n  Delete: ").doubleValue() + ((Number)String.valueOf(w.get(1))).doubleValue()).doubleValue() + "\n  Insert: ").doubleValue() + ((Number)String.valueOf(w.get(2))).doubleValue()).doubleValue() + "\n";
+                                                                                                                                                            ^
+  symbol:   method doubleValue()
+  location: class String
+/tmp/TestMochiToJavabioinformatics-sequence-mutation1051029363/001/BioinformaticsSequenceMutation.java:113: error: incompatible types: String cannot be converted to Number
+        return ((Number)((Number)((Number)((Number)((Number)"  Change: " + ((Number)String.valueOf(w.get(0))).doubleValue()).doubleValue() + "\n  Delete: ").doubleValue() + ((Number)String.valueOf(w.get(1))).doubleValue()).doubleValue() + "\n  Insert: ").doubleValue() + ((Number)String.valueOf(w.get(2))).doubleValue()).doubleValue() + "\n";
+                                                                                                                                                                                                    ^
+/tmp/TestMochiToJavabioinformatics-sequence-mutation1051029363/001/BioinformaticsSequenceMutation.java:113: error: cannot find symbol
+        return ((Number)((Number)((Number)((Number)((Number)"  Change: " + ((Number)String.valueOf(w.get(0))).doubleValue()).doubleValue() + "\n  Delete: ").doubleValue() + ((Number)String.valueOf(w.get(1))).doubleValue()).doubleValue() + "\n  Insert: ").doubleValue() + ((Number)String.valueOf(w.get(2))).doubleValue()).doubleValue() + "\n";
+                                                                                                                                                                                                                                                              ^
+  symbol:   method doubleValue()
+  location: class String
+/tmp/TestMochiToJavabioinformatics-sequence-mutation1051029363/001/BioinformaticsSequenceMutation.java:113: error: incompatible types: String cannot be converted to Number
+        return ((Number)((Number)((Number)((Number)((Number)"  Change: " + ((Number)String.valueOf(w.get(0))).doubleValue()).doubleValue() + "\n  Delete: ").doubleValue() + ((Number)String.valueOf(w.get(1))).doubleValue()).doubleValue() + "\n  Insert: ").doubleValue() + ((Number)String.valueOf(w.get(2))).doubleValue()).doubleValue() + "\n";
+                                                                                                                                                                                                                                                                                                      ^
+/tmp/TestMochiToJavabioinformatics-sequence-mutation1051029363/001/BioinformaticsSequenceMutation.java:117: error: cannot find symbol
+        List<any> res = makeSeq(seed, 250);
+             ^
+  symbol:   class any
+  location: class BioinformaticsSequenceMutation
+18 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:29Z
 // bioinformatics-sequence-mutation.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,77 @@
+javac error: exit status 1
+/tmp/TestMochiToJavabiorhythms1800388575/001/Biorhythms.java:20: error: incompatible types: double cannot be converted to String
+        int i = Integer.parseInt(x);
+                                 ^
+/tmp/TestMochiToJavabiorhythms1800388575/001/Biorhythms.java:46: error: cannot find symbol
+        M0123456789 digits = new M0123456789(0, 1, 2, 3, 4, 5, 6, 7, 8, 9);
+        ^
+  symbol:   class M0123456789
+  location: class Biorhythms
+/tmp/TestMochiToJavabiorhythms1800388575/001/Biorhythms.java:46: error: cannot find symbol
+        M0123456789 digits = new M0123456789(0, 1, 2, 3, 4, 5, 6, 7, 8, 9);
+                                 ^
+  symbol:   class M0123456789
+  location: class Biorhythms
+/tmp/TestMochiToJavabiorhythms1800388575/001/Biorhythms.java:73: error: incompatible types: cannot infer type arguments for ArrayList<>
+        List<Integer> lengths = new ArrayList<>(Arrays.asList(31, feb, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31));
+                                             ^
+    reason: inference variable E has incompatible bounds
+      equality constraints: Integer
+      lower bounds: T,Integer,Object
+  where E,T are type-variables:
+    E extends Object declared in class ArrayList
+    T extends Object declared in method <T>asList(T...)
+/tmp/TestMochiToJavabiorhythms1800388575/001/Biorhythms.java:123: error: incompatible types: int cannot be converted to String
+        int part2 = Integer.parseInt(((7 * (Integer.parseInt((y + ((m + 9) / 12))))) / 4));
+                                                                ^
+/tmp/TestMochiToJavabiorhythms1800388575/001/Biorhythms.java:124: error: incompatible types: int cannot be converted to String
+        int part3 = Integer.parseInt(((275 * m) / 9));
+                                                ^
+/tmp/TestMochiToJavabiorhythms1800388575/001/Biorhythms.java:129: error: incompatible types: Integer cannot be converted to List<Integer>
+        List<Integer> by = bparts.get(0);
+                                     ^
+/tmp/TestMochiToJavabiorhythms1800388575/001/Biorhythms.java:130: error: incompatible types: Integer cannot be converted to List<Integer>
+        List<Integer> bm = bparts.get(1);
+                                     ^
+/tmp/TestMochiToJavabiorhythms1800388575/001/Biorhythms.java:131: error: incompatible types: Integer cannot be converted to List<Integer>
+        List<Integer> bd = bparts.get(2);
+                                     ^
+/tmp/TestMochiToJavabiorhythms1800388575/001/Biorhythms.java:133: error: incompatible types: Integer cannot be converted to List<Integer>
+        List<Integer> ty = tparts.get(0);
+                                     ^
+/tmp/TestMochiToJavabiorhythms1800388575/001/Biorhythms.java:134: error: incompatible types: Integer cannot be converted to List<Integer>
+        List<Integer> tm = tparts.get(1);
+                                     ^
+/tmp/TestMochiToJavabiorhythms1800388575/001/Biorhythms.java:135: error: incompatible types: Integer cannot be converted to List<Integer>
+        List<Integer> td = tparts.get(2);
+                                     ^
+/tmp/TestMochiToJavabiorhythms1800388575/001/Biorhythms.java:136: error: incompatible types: List<Integer> cannot be converted to int
+        int diff = absInt(day(ty, tm, td) - day(by, bm, bd));
+                              ^
+/tmp/TestMochiToJavabiorhythms1800388575/001/Biorhythms.java:136: error: incompatible types: List<Integer> cannot be converted to int
+        int diff = absInt(day(ty, tm, td) - day(by, bm, bd));
+                                                ^
+/tmp/TestMochiToJavabiorhythms1800388575/001/Biorhythms.java:144: error: incompatible types: Integer cannot be converted to List<Integer>
+            List<Integer> length = lengths.get(i);
+                                              ^
+/tmp/TestMochiToJavabiorhythms1800388575/001/Biorhythms.java:145: error: incompatible types: String cannot be converted to List<String>
+            List<String> cycle = cycles.get(i);
+                                           ^
+/tmp/TestMochiToJavabiorhythms1800388575/001/Biorhythms.java:146: error: bad operand types for binary operator '%'
+            int position = diff % length;
+                                ^
+  first type:  int
+  second type: List<Integer>
+/tmp/TestMochiToJavabiorhythms1800388575/001/Biorhythms.java:147: error: bad operand types for binary operator '/'
+            double quadrant = (position * 4) / length;
+                                             ^
+  first type:  int
+  second type: List<Integer>
+/tmp/TestMochiToJavabiorhythms1800388575/001/Biorhythms.java:167: error: incompatible types: List<String> cannot be converted to List<List<String>>
+            List<List<String>> p = pairs.get(idx);
+                                            ^
+/tmp/TestMochiToJavabiorhythms1800388575/001/Biorhythms.java:168: error: incompatible types: List<String> cannot be converted to String
+            biorhythms(p.get(0), p.get(1));
+                            ^
+Note: Some messages have been simplified; recompile with -Xdiags:verbose to get full output
+20 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:30Z
 // biorhythms.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,110 @@
+javac error: exit status 1
+/tmp/TestMochiToJavabitmap-b-zier-curves-cubic2542583684/001/BitmapBZierCurvesCubic.java:25: error: cannot find symbol
+    static Map<String,any> b = newBitmap(400, 300);
+                      ^
+  symbol:   class any
+  location: class BitmapBZierCurvesCubic
+/tmp/TestMochiToJavabitmap-b-zier-curves-cubic2542583684/001/BitmapBZierCurvesCubic.java:32: error: cannot find symbol
+    static Map<String,any> newBitmap(int cols, int rows) {
+                      ^
+  symbol:   class any
+  location: class BitmapBZierCurvesCubic
+/tmp/TestMochiToJavabitmap-b-zier-curves-cubic2542583684/001/BitmapBZierCurvesCubic.java:47: error: cannot find symbol
+    static void setPx(Map<String,any> b, int x, int y, Pixel p) {
+                                 ^
+  symbol:   class any
+  location: class BitmapBZierCurvesCubic
+/tmp/TestMochiToJavabitmap-b-zier-curves-cubic2542583684/001/BitmapBZierCurvesCubic.java:54: error: cannot find symbol
+    static void fill(Map<String,any> b, Pixel p) {
+                                ^
+  symbol:   class any
+  location: class BitmapBZierCurvesCubic
+/tmp/TestMochiToJavabitmap-b-zier-curves-cubic2542583684/001/BitmapBZierCurvesCubic.java:67: error: cannot find symbol
+    static void fillRgb(Map<String,any> b, int rgb) {
+                                   ^
+  symbol:   class any
+  location: class BitmapBZierCurvesCubic
+/tmp/TestMochiToJavabitmap-b-zier-curves-cubic2542583684/001/BitmapBZierCurvesCubic.java:70: error: cannot find symbol
+    static void line(Map<String,any> b, int x0, int y0, int x1, int y1, Pixel p) {
+                                ^
+  symbol:   class any
+  location: class BitmapBZierCurvesCubic
+/tmp/TestMochiToJavabitmap-b-zier-curves-cubic2542583684/001/BitmapBZierCurvesCubic.java:104: error: cannot find symbol
+    static void bezier3(Map<String,any> b, int x1, int y1, int x2, int y2, int x3, int y3, int x4, int y4, Pixel p) {
+                                   ^
+  symbol:   class any
+  location: class BitmapBZierCurvesCubic
+/tmp/TestMochiToJavabitmap-b-zier-curves-cubic2542583684/001/BitmapBZierCurvesCubic.java:27: error: incompatible types: int cannot be converted to String
+        int r = Integer.parseInt(((rgb / 65536) % 256));
+                                                ^
+/tmp/TestMochiToJavabitmap-b-zier-curves-cubic2542583684/001/BitmapBZierCurvesCubic.java:28: error: incompatible types: int cannot be converted to String
+        int g = Integer.parseInt(((rgb / 256) % 256));
+                                              ^
+/tmp/TestMochiToJavabitmap-b-zier-curves-cubic2542583684/001/BitmapBZierCurvesCubic.java:29: error: incompatible types: int cannot be converted to String
+        int b = Integer.parseInt((rgb % 256));
+                                      ^
+/tmp/TestMochiToJavabitmap-b-zier-curves-cubic2542583684/001/BitmapBZierCurvesCubic.java:45: error: cannot find symbol
+        return new ColsRowsData(cols, rows, d);
+                   ^
+  symbol:   class ColsRowsData
+  location: class BitmapBZierCurvesCubic
+/tmp/TestMochiToJavabitmap-b-zier-curves-cubic2542583684/001/BitmapBZierCurvesCubic.java:48: error: cannot find symbol
+        int cols = Integer.parseInt(((any)b.get("cols")));
+                                      ^
+  symbol:   class any
+  location: class BitmapBZierCurvesCubic
+/tmp/TestMochiToJavabitmap-b-zier-curves-cubic2542583684/001/BitmapBZierCurvesCubic.java:49: error: cannot find symbol
+        int rows = Integer.parseInt(((any)b.get("rows")));
+                                      ^
+  symbol:   class any
+  location: class BitmapBZierCurvesCubic
+/tmp/TestMochiToJavabitmap-b-zier-curves-cubic2542583684/001/BitmapBZierCurvesCubic.java:51: error: cannot find symbol
+            ((Map<?,?>)((any)b.get("data")).y).put(x, p);
+                         ^
+  symbol:   class any
+  location: class BitmapBZierCurvesCubic
+/tmp/TestMochiToJavabitmap-b-zier-curves-cubic2542583684/001/BitmapBZierCurvesCubic.java:51: error: incompatible types: int cannot be converted to CAP#1
+            ((Map<?,?>)((any)b.get("data")).y).put(x, p);
+                                                   ^
+  where CAP#1 is a fresh type-variable:
+    CAP#1 extends Object from capture of ?
+/tmp/TestMochiToJavabitmap-b-zier-curves-cubic2542583684/001/BitmapBZierCurvesCubic.java:55: error: cannot find symbol
+        int cols = Integer.parseInt(((any)b.get("cols")));
+                                      ^
+  symbol:   class any
+  location: class BitmapBZierCurvesCubic
+/tmp/TestMochiToJavabitmap-b-zier-curves-cubic2542583684/001/BitmapBZierCurvesCubic.java:56: error: cannot find symbol
+        int rows = Integer.parseInt(((any)b.get("rows")));
+                                      ^
+  symbol:   class any
+  location: class BitmapBZierCurvesCubic
+/tmp/TestMochiToJavabitmap-b-zier-curves-cubic2542583684/001/BitmapBZierCurvesCubic.java:61: error: cannot find symbol
+                ((Map<?,?>)((any)b.get("data")).y).put(x, p);
+                             ^
+  symbol:   class any
+  location: class BitmapBZierCurvesCubic
+/tmp/TestMochiToJavabitmap-b-zier-curves-cubic2542583684/001/BitmapBZierCurvesCubic.java:61: error: incompatible types: int cannot be converted to CAP#1
+                ((Map<?,?>)((any)b.get("data")).y).put(x, p);
+                                                       ^
+  where CAP#1 is a fresh type-variable:
+    CAP#1 extends Object from capture of ?
+/tmp/TestMochiToJavabitmap-b-zier-curves-cubic2542583684/001/BitmapBZierCurvesCubic.java:131: error: incompatible types: double cannot be converted to String
+            px.set(i, Integer.parseInt((a2 * fx1 + b2 * fx2 + c2 * fx3 + d2 * fx4)));
+                                                                       ^
+/tmp/TestMochiToJavabitmap-b-zier-curves-cubic2542583684/001/BitmapBZierCurvesCubic.java:132: error: incompatible types: double cannot be converted to String
+            py.set(i, Integer.parseInt((a2 * fy1 + b2 * fy2 + c2 * fy3 + d2 * fy4)));
+                                                                       ^
+/tmp/TestMochiToJavabitmap-b-zier-curves-cubic2542583684/001/BitmapBZierCurvesCubic.java:135: error: incompatible types: Integer cannot be converted to List<Integer>
+        List<Integer> x0 = px.get(0);
+                                 ^
+/tmp/TestMochiToJavabitmap-b-zier-curves-cubic2542583684/001/BitmapBZierCurvesCubic.java:136: error: incompatible types: Integer cannot be converted to List<Integer>
+        List<Integer> y0 = py.get(0);
+                                 ^
+/tmp/TestMochiToJavabitmap-b-zier-curves-cubic2542583684/001/BitmapBZierCurvesCubic.java:139: error: incompatible types: Integer cannot be converted to List<Integer>
+            List<Integer> x = px.get(i);
+                                    ^
+/tmp/TestMochiToJavabitmap-b-zier-curves-cubic2542583684/001/BitmapBZierCurvesCubic.java:140: error: incompatible types: Integer cannot be converted to List<Integer>
+            List<Integer> y = py.get(i);
+                                    ^
+Note: Some messages have been simplified; recompile with -Xdiags:verbose to get full output
+25 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:30Z
 // bitmap-b-zier-curves-cubic.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,110 @@
+javac error: exit status 1
+/tmp/TestMochiToJavabitmap-b-zier-curves-quadratic73753492/001/BitmapBZierCurvesQuadratic.java:25: error: cannot find symbol
+    static Map<String,any> b = newBitmap(400, 300);
+                      ^
+  symbol:   class any
+  location: class BitmapBZierCurvesQuadratic
+/tmp/TestMochiToJavabitmap-b-zier-curves-quadratic73753492/001/BitmapBZierCurvesQuadratic.java:32: error: cannot find symbol
+    static Map<String,any> newBitmap(int cols, int rows) {
+                      ^
+  symbol:   class any
+  location: class BitmapBZierCurvesQuadratic
+/tmp/TestMochiToJavabitmap-b-zier-curves-quadratic73753492/001/BitmapBZierCurvesQuadratic.java:47: error: cannot find symbol
+    static void setPx(Map<String,any> b, int x, int y, Pixel p) {
+                                 ^
+  symbol:   class any
+  location: class BitmapBZierCurvesQuadratic
+/tmp/TestMochiToJavabitmap-b-zier-curves-quadratic73753492/001/BitmapBZierCurvesQuadratic.java:54: error: cannot find symbol
+    static void fill(Map<String,any> b, Pixel p) {
+                                ^
+  symbol:   class any
+  location: class BitmapBZierCurvesQuadratic
+/tmp/TestMochiToJavabitmap-b-zier-curves-quadratic73753492/001/BitmapBZierCurvesQuadratic.java:67: error: cannot find symbol
+    static void fillRgb(Map<String,any> b, int rgb) {
+                                   ^
+  symbol:   class any
+  location: class BitmapBZierCurvesQuadratic
+/tmp/TestMochiToJavabitmap-b-zier-curves-quadratic73753492/001/BitmapBZierCurvesQuadratic.java:70: error: cannot find symbol
+    static void line(Map<String,any> b, int x0, int y0, int x1, int y1, Pixel p) {
+                                ^
+  symbol:   class any
+  location: class BitmapBZierCurvesQuadratic
+/tmp/TestMochiToJavabitmap-b-zier-curves-quadratic73753492/001/BitmapBZierCurvesQuadratic.java:104: error: cannot find symbol
+    static void bezier2(Map<String,any> b, int x1, int y1, int x2, int y2, int x3, int y3, Pixel p) {
+                                   ^
+  symbol:   class any
+  location: class BitmapBZierCurvesQuadratic
+/tmp/TestMochiToJavabitmap-b-zier-curves-quadratic73753492/001/BitmapBZierCurvesQuadratic.java:27: error: incompatible types: int cannot be converted to String
+        int r = Integer.parseInt(((rgb / 65536) % 256));
+                                                ^
+/tmp/TestMochiToJavabitmap-b-zier-curves-quadratic73753492/001/BitmapBZierCurvesQuadratic.java:28: error: incompatible types: int cannot be converted to String
+        int g = Integer.parseInt(((rgb / 256) % 256));
+                                              ^
+/tmp/TestMochiToJavabitmap-b-zier-curves-quadratic73753492/001/BitmapBZierCurvesQuadratic.java:29: error: incompatible types: int cannot be converted to String
+        int b = Integer.parseInt((rgb % 256));
+                                      ^
+/tmp/TestMochiToJavabitmap-b-zier-curves-quadratic73753492/001/BitmapBZierCurvesQuadratic.java:45: error: cannot find symbol
+        return new ColsRowsData(cols, rows, d);
+                   ^
+  symbol:   class ColsRowsData
+  location: class BitmapBZierCurvesQuadratic
+/tmp/TestMochiToJavabitmap-b-zier-curves-quadratic73753492/001/BitmapBZierCurvesQuadratic.java:48: error: cannot find symbol
+        int cols = Integer.parseInt(((any)b.get("cols")));
+                                      ^
+  symbol:   class any
+  location: class BitmapBZierCurvesQuadratic
+/tmp/TestMochiToJavabitmap-b-zier-curves-quadratic73753492/001/BitmapBZierCurvesQuadratic.java:49: error: cannot find symbol
+        int rows = Integer.parseInt(((any)b.get("rows")));
+                                      ^
+  symbol:   class any
+  location: class BitmapBZierCurvesQuadratic
+/tmp/TestMochiToJavabitmap-b-zier-curves-quadratic73753492/001/BitmapBZierCurvesQuadratic.java:51: error: cannot find symbol
+            ((Map<?,?>)((any)b.get("data")).y).put(x, p);
+                         ^
+  symbol:   class any
+  location: class BitmapBZierCurvesQuadratic
+/tmp/TestMochiToJavabitmap-b-zier-curves-quadratic73753492/001/BitmapBZierCurvesQuadratic.java:51: error: incompatible types: int cannot be converted to CAP#1
+            ((Map<?,?>)((any)b.get("data")).y).put(x, p);
+                                                   ^
+  where CAP#1 is a fresh type-variable:
+    CAP#1 extends Object from capture of ?
+/tmp/TestMochiToJavabitmap-b-zier-curves-quadratic73753492/001/BitmapBZierCurvesQuadratic.java:55: error: cannot find symbol
+        int cols = Integer.parseInt(((any)b.get("cols")));
+                                      ^
+  symbol:   class any
+  location: class BitmapBZierCurvesQuadratic
+/tmp/TestMochiToJavabitmap-b-zier-curves-quadratic73753492/001/BitmapBZierCurvesQuadratic.java:56: error: cannot find symbol
+        int rows = Integer.parseInt(((any)b.get("rows")));
+                                      ^
+  symbol:   class any
+  location: class BitmapBZierCurvesQuadratic
+/tmp/TestMochiToJavabitmap-b-zier-curves-quadratic73753492/001/BitmapBZierCurvesQuadratic.java:61: error: cannot find symbol
+                ((Map<?,?>)((any)b.get("data")).y).put(x, p);
+                             ^
+  symbol:   class any
+  location: class BitmapBZierCurvesQuadratic
+/tmp/TestMochiToJavabitmap-b-zier-curves-quadratic73753492/001/BitmapBZierCurvesQuadratic.java:61: error: incompatible types: int cannot be converted to CAP#1
+                ((Map<?,?>)((any)b.get("data")).y).put(x, p);
+                                                       ^
+  where CAP#1 is a fresh type-variable:
+    CAP#1 extends Object from capture of ?
+/tmp/TestMochiToJavabitmap-b-zier-curves-quadratic73753492/001/BitmapBZierCurvesQuadratic.java:126: error: incompatible types: double cannot be converted to String
+            px.set(i, Integer.parseInt((a2 * fx1 + b2 * fx2 + c2 * fx3)));
+                                                            ^
+/tmp/TestMochiToJavabitmap-b-zier-curves-quadratic73753492/001/BitmapBZierCurvesQuadratic.java:127: error: incompatible types: double cannot be converted to String
+            py.set(i, Integer.parseInt((a2 * fy1 + b2 * fy2 + c2 * fy3)));
+                                                            ^
+/tmp/TestMochiToJavabitmap-b-zier-curves-quadratic73753492/001/BitmapBZierCurvesQuadratic.java:130: error: incompatible types: Integer cannot be converted to List<Integer>
+        List<Integer> x0 = px.get(0);
+                                 ^
+/tmp/TestMochiToJavabitmap-b-zier-curves-quadratic73753492/001/BitmapBZierCurvesQuadratic.java:131: error: incompatible types: Integer cannot be converted to List<Integer>
+        List<Integer> y0 = py.get(0);
+                                 ^
+/tmp/TestMochiToJavabitmap-b-zier-curves-quadratic73753492/001/BitmapBZierCurvesQuadratic.java:134: error: incompatible types: Integer cannot be converted to List<Integer>
+            List<Integer> x = px.get(i);
+                                    ^
+/tmp/TestMochiToJavabitmap-b-zier-curves-quadratic73753492/001/BitmapBZierCurvesQuadratic.java:135: error: incompatible types: Integer cannot be converted to List<Integer>
+            List<Integer> y = py.get(i);
+                                    ^
+Note: Some messages have been simplified; recompile with -Xdiags:verbose to get full output
+25 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:31Z
 // bitmap-b-zier-curves-quadratic.mochi
 import java.util.*;
 
---FILE---
@@ -1,8 +1,8 @@
-parse error: error[P040]: /workspace/mochi/tests/rosetta/x/Mochi/bitmap-bresenhams-line-algorithm.mochi:1:1: lexer: invalid input text "# Mochi implemen..."
-  --> /workspace/mochi/tests/rosetta/x/Mochi/bitmap-bresenhams-line-algorithm.mochi:1:1
+parse error: error[P999]: /workspace/mochi/tests/rosetta/x/Mochi/bitmap-bresenhams-line-algorithm.mochi:28:13: unexpected token "-" (expected PostfixExpr)
+  --> /workspace/mochi/tests/rosetta/x/Mochi/bitmap-bresenhams-line-algorithm.mochi:28:13
 
-  1 | # Mochi implementation of Bresenham's line algorithm
-    | ^
+ 28 |     if e2 > -dy {
+    |             ^
 
 help:
-  String literals must be properly closed with a `"`.
\ No newline at end of file
+  Parse error occurred. Check syntax near this location.
\ No newline at end of file
---FILE---
@@ -1,8 +1,13 @@
-parse error: error[P999]: /workspace/mochi/tests/rosetta/x/Mochi/bitmap-flood-fill.mochi:14:30: unexpected token "}" (expected PostfixExpr)
-  --> /workspace/mochi/tests/rosetta/x/Mochi/bitmap-flood-fill.mochi:14:30
-
- 14 |   if target == repl { return }
-    |                              ^
-
-help:
-  Parse error occurred. Check syntax near this location.
\ No newline at end of file
+javac error: exit status 1
+/tmp/TestMochiToJavabitmap-flood-fill821508602/001/BitmapFloodFill.java:8: error: incompatible types: Object cannot be converted to List<List<String>>
+        List<List<String>> target = ((List)grid.get(y)).get(x);
+                                                           ^
+/tmp/TestMochiToJavabitmap-flood-fill821508602/001/BitmapFloodFill.java:12: error: incompatible types: Object is not a functional interface
+        Object ff = (px, py) -> {
+                    ^
+/tmp/TestMochiToJavabitmap-flood-fill821508602/001/BitmapFloodFill.java:25: error: cannot find symbol
+        ff(x, y);
+        ^
+  symbol:   method ff(int,int)
+  location: class BitmapFloodFill
+3 errors
---FILE---
@@ -0,0 +1,37 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:32Z
+// bitmap-flood-fill.mochi
+import java.util.*;
+
+public class BitmapFloodFill {
+    static List<List<String>> grid = Arrays.asList(Arrays.asList(".", ".", ".", ".", "."), Arrays.asList(".", "#", "#", "#", "."), Arrays.asList(".", "#", ".", "#", "."), Arrays.asList(".", "#", "#", "#", "."), Arrays.asList(".", ".", ".", ".", "."));
+    static void flood(int x, int y, String repl) {
+        List<List<String>> target = ((List)grid.get(y)).get(x);
+        if (Objects.equals(target, repl)) {
+            return ;
+        }
+        Object ff = (px, py) -> {
+            if (px < 0 || py < 0 || py >= grid.size() || px >= ((Number)grid.get(0).size()).doubleValue()) {
+                return ;
+            }
+            if (!Objects.equals(((List)grid.get(py)).get(px), target)) {
+                return ;
+            }
+            ((List)grid.get(py)).set(px, repl);
+            ff(px - 1, py);
+            ff(px + 1, py);
+            ff(px, py - 1);
+            ff(px, py + 1);
+        };
+        ff(x, y);
+    }
+    public static void main(String[] args) {
+    flood(2, 2, "o");
+    for (List<String> row : grid) {
+        String line = "";
+        for (String ch : row) {
+            line = line + ch;
+        }
+        System.out.println(line);
+    }
+    }
+}
---FILE---
@@ -0,0 +1,26 @@
+javac error: exit status 1
+/tmp/TestMochiToJavabitmap-histogram669074431/001/BitmapHistogram.java:21: error: incompatible types: List<Integer> cannot be converted to List<List<Integer>>
+            List<List<Integer>> row = g.get(y);
+                                           ^
+/tmp/TestMochiToJavabitmap-histogram669074431/001/BitmapHistogram.java:24: error: incompatible types: List<Integer> cannot be converted to List<List<Integer>>
+                List<List<Integer>> p = row.get(x);
+                                               ^
+/tmp/TestMochiToJavabitmap-histogram669074431/001/BitmapHistogram.java:25: error: bad operand types for binary operator '*'
+                int idx = Integer.parseInt(((p * (bins - 1)) / 65535));
+                                               ^
+  first type:  List<List<Integer>>
+  second type: int
+/tmp/TestMochiToJavabitmap-histogram669074431/001/BitmapHistogram.java:26: error: incompatible types: double cannot be converted to Integer
+                h.set(idx, ((Number)h.get(idx)).doubleValue() + 1);
+                                                              ^
+/tmp/TestMochiToJavabitmap-histogram669074431/001/BitmapHistogram.java:48: error: incompatible types: int cannot be converted to String
+        return Integer.parseInt(((ub * 65535) / h.size()));
+                                              ^
+/tmp/TestMochiToJavabitmap-histogram669074431/001/BitmapHistogram.java:54: error: incompatible types: List<Integer> cannot be converted to List<List<Integer>>
+            List<List<Integer>> row = g.get(y);
+                                           ^
+/tmp/TestMochiToJavabitmap-histogram669074431/001/BitmapHistogram.java:74: error: incompatible types: List<Integer> cannot be converted to List<List<Integer>>
+            List<List<Integer>> row = g.get(y);
+                                           ^
+Note: Some messages have been simplified; recompile with -Xdiags:verbose to get full output
+7 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:33Z
 // bitmap-histogram.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,7 @@
+javac error: exit status 1
+/tmp/TestMochiToJavabitmap-midpoint-circle-algorithm2861525333/001/BitmapMidpointCircleAlgorithm.java:61: error: incompatible types: String cannot be converted to Number
+            s = s + ((Number)row.get(i)).doubleValue();
+                                    ^
+Note: /tmp/TestMochiToJavabitmap-midpoint-circle-algorithm2861525333/001/BitmapMidpointCircleAlgorithm.java uses unchecked or unsafe operations.
+Note: Recompile with -Xlint:unchecked for details.
+1 error
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:33Z
 // bitmap-midpoint-circle-algorithm.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,5 @@
+javac error: exit status 1
+/tmp/TestMochiToJavabitmap-ppm-conversion-through-a-pipe1637408361/001/BitmapPpmConversionThroughAPipe.java:94: error: integer number too large
+        return (seed * 1664525 + 1013904223) % 2147483648;
+                                               ^
+1 error
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:34Z
 // bitmap-ppm-conversion-through-a-pipe.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,71 @@
+javac error: exit status 1
+/tmp/TestMochiToJavabitmap-read-a-ppm-file3716752206/001/BitmapReadAPpmFile.java:44: error: cannot find symbol
+    static Bitmap bm = readP3(ppmtxt);
+                              ^
+  symbol:   variable ppmtxt
+  location: class BitmapReadAPpmFile
+/tmp/TestMochiToJavabitmap-read-a-ppm-file3716752206/001/BitmapReadAPpmFile.java:63: error: incompatible types: List<Pixel> cannot be converted to List<List<Pixel>>
+        List<List<Pixel>> row = rows.get(y);
+                                        ^
+/tmp/TestMochiToJavabitmap-read-a-ppm-file3716752206/001/BitmapReadAPpmFile.java:64: error: incompatible types: Pixel cannot be converted to List<Pixel>
+        row.set(x, p);
+                   ^
+/tmp/TestMochiToJavabitmap-read-a-ppm-file3716752206/001/BitmapReadAPpmFile.java:65: error: incompatible types: List<List<Pixel>> cannot be converted to List<Pixel>
+        rows.set(y, row);
+                    ^
+/tmp/TestMochiToJavabitmap-read-a-ppm-file3716752206/001/BitmapReadAPpmFile.java:69: error: incompatible types: Object cannot be converted to Pixel
+        return ((List)b.data.get(y)).get(x);
+                                        ^
+/tmp/TestMochiToJavabitmap-read-a-ppm-file3716752206/001/BitmapReadAPpmFile.java:76: error: cannot find symbol
+            Object ch = substr(s, i, i + 1);
+                        ^
+  symbol:   method substr(String,int,int)
+  location: class BitmapReadAPpmFile
+/tmp/TestMochiToJavabitmap-read-a-ppm-file3716752206/001/BitmapReadAPpmFile.java:94: error: cannot find symbol
+            Object ch = substr(s, i, i + 1);
+                        ^
+  symbol:   method substr(String,int,int)
+  location: class BitmapReadAPpmFile
+/tmp/TestMochiToJavabitmap-read-a-ppm-file3716752206/001/BitmapReadAPpmFile.java:119: error: cannot find symbol
+        M0123456789 digits = new M0123456789(0, 1, 2, 3, 4, 5, 6, 7, 8, 9);
+        ^
+  symbol:   class M0123456789
+  location: class BitmapReadAPpmFile
+/tmp/TestMochiToJavabitmap-read-a-ppm-file3716752206/001/BitmapReadAPpmFile.java:119: error: cannot find symbol
+        M0123456789 digits = new M0123456789(0, 1, 2, 3, 4, 5, 6, 7, 8, 9);
+                                 ^
+  symbol:   class M0123456789
+  location: class BitmapReadAPpmFile
+/tmp/TestMochiToJavabitmap-read-a-ppm-file3716752206/001/BitmapReadAPpmFile.java:134: error: incompatible types: String cannot be converted to List<String>
+            List<String> line = lines.get(i);
+                                         ^
+/tmp/TestMochiToJavabitmap-read-a-ppm-file3716752206/001/BitmapReadAPpmFile.java:135: error: cannot find symbol
+            if (line.size() > 0 && Objects.equals(substr(line, 0, 1), "#")) {
+                                                  ^
+  symbol:   method substr(List<String>,int,int)
+  location: class BitmapReadAPpmFile
+/tmp/TestMochiToJavabitmap-read-a-ppm-file3716752206/001/BitmapReadAPpmFile.java:139: error: incompatible types: List<String> cannot be converted to String
+            List<String> parts = splitWS(line);
+                                         ^
+/tmp/TestMochiToJavabitmap-read-a-ppm-file3716752206/001/BitmapReadAPpmFile.java:190: error: incompatible types: possible lossy conversion from double to int
+                setPx(b, x, y, new Pixel(l, l, l));
+                                         ^
+/tmp/TestMochiToJavabitmap-read-a-ppm-file3716752206/001/BitmapReadAPpmFile.java:211: error: cannot find symbol
+        int digits = String.valueOf(max).size();
+                                        ^
+  symbol:   method size()
+  location: class String
+/tmp/TestMochiToJavabitmap-read-a-ppm-file3716752206/001/BitmapReadAPpmFile.java:212: error: incompatible types: String cannot be converted to int
+        int out = "P3\n# generated from Bitmap.writeppmp3\n" + String.valueOf(w) + " " + String.valueOf(h) + "\n" + String.valueOf(max) + "\n";
+                                                                                                                                        ^
+/tmp/TestMochiToJavabitmap-read-a-ppm-file3716752206/001/BitmapReadAPpmFile.java:222: error: incompatible types: String cannot be converted to int
+            out = (int)(out + line + "\n");
+                       ^
+/tmp/TestMochiToJavabitmap-read-a-ppm-file3716752206/001/BitmapReadAPpmFile.java:225: error: incompatible types: int cannot be converted to String
+        return out;
+               ^
+/tmp/TestMochiToJavabitmap-read-a-ppm-file3716752206/001/BitmapReadAPpmFile.java:233: error: incompatible types: String cannot be converted to int
+    int ppmtxt = "P3\n" + "# feep.ppm\n" + "4 4\n" + "15\n" + " 0  0  0    0  0  0    0  0  0   15  0 15\n" + " 0  0  0    0 15  7    0  0  0    0  0  0\n" + " 0  0  0    0  0  0    0 15  7    0  0  0\n" + "15  0 15    0  0  0    0  0  0    0  0  0\n";
+                 ^
+Note: Some messages have been simplified; recompile with -Xdiags:verbose to get full output
+18 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:34Z
 // bitmap-read-a-ppm-file.mochi
 import java.util.*;
 
---FILE---
@@ -1,8 +1,53 @@
-parse error: error[P040]: /workspace/mochi/tests/rosetta/x/Mochi/bitmap-read-an-image-through-a-pipe.mochi:1:1: lexer: invalid input text "# Parse a simple..."
-  --> /workspace/mochi/tests/rosetta/x/Mochi/bitmap-read-an-image-through-a-pipe.mochi:1:1
-
-  1 | # Parse a simple P3 PPM image from a string to simulate reading from a pipe
-    | ^
-
-help:
-  String literals must be properly closed with a `"`.
\ No newline at end of file
+javac error: exit status 1
+/tmp/TestMochiToJavabitmap-read-an-image-through-a-pipe2870745927/001/BitmapReadAnImageThroughAPipe.java:46: error: cannot find symbol
+    static Map<String,any> parsePpm(String data) {
+                      ^
+  symbol:   class any
+  location: class BitmapReadAnImageThroughAPipe
+/tmp/TestMochiToJavabitmap-read-an-image-through-a-pipe2870745927/001/BitmapReadAnImageThroughAPipe.java:14: error: cannot find symbol
+        M0123456789 digits = new M0123456789(0, 1, 2, 3, 4, 5, 6, 7, 8, 9);
+        ^
+  symbol:   class M0123456789
+  location: class BitmapReadAnImageThroughAPipe
+/tmp/TestMochiToJavabitmap-read-an-image-through-a-pipe2870745927/001/BitmapReadAnImageThroughAPipe.java:14: error: cannot find symbol
+        M0123456789 digits = new M0123456789(0, 1, 2, 3, 4, 5, 6, 7, 8, 9);
+                                 ^
+  symbol:   class M0123456789
+  location: class BitmapReadAnImageThroughAPipe
+/tmp/TestMochiToJavabitmap-read-an-image-through-a-pipe2870745927/001/BitmapReadAnImageThroughAPipe.java:49: error: cannot find symbol
+            return new Err(true);
+                       ^
+  symbol:   class Err
+  location: class BitmapReadAnImageThroughAPipe
+/tmp/TestMochiToJavabitmap-read-an-image-through-a-pipe2870745927/001/BitmapReadAnImageThroughAPipe.java:51: error: incompatible types: String cannot be converted to List<String>
+        List<String> magic = toks.get(0);
+                                     ^
+/tmp/TestMochiToJavabitmap-read-an-image-through-a-pipe2870745927/001/BitmapReadAnImageThroughAPipe.java:61: error: cannot find symbol
+        return new MagicWHMaxPx(magic, w, h, maxv, px);
+                   ^
+  symbol:   class MagicWHMaxPx
+  location: class BitmapReadAnImageThroughAPipe
+/tmp/TestMochiToJavabitmap-read-an-image-through-a-pipe2870745927/001/BitmapReadAnImageThroughAPipe.java:70: error: cannot find symbol
+    Map<String,any> img = parsePpm(ppmData);
+               ^
+  symbol:   class any
+  location: class BitmapReadAnImageThroughAPipe
+/tmp/TestMochiToJavabitmap-read-an-image-through-a-pipe2870745927/001/BitmapReadAnImageThroughAPipe.java:71: error: incompatible types: String cannot be converted to Number
+    System.out.println(((Number)((Number)"width=" + ((Number)String.valueOf(((Map<String,any>)img).get("w"))).doubleValue()).doubleValue() + " height=").doubleValue() + ((Number)String.valueOf(((Map<String,any>)img).get("h"))).doubleValue());
+                                         ^
+/tmp/TestMochiToJavabitmap-read-an-image-through-a-pipe2870745927/001/BitmapReadAnImageThroughAPipe.java:71: error: cannot find symbol
+    System.out.println(((Number)((Number)"width=" + ((Number)String.valueOf(((Map<String,any>)img).get("w"))).doubleValue()).doubleValue() + " height=").doubleValue() + ((Number)String.valueOf(((Map<String,any>)img).get("h"))).doubleValue());
+                                                                                         ^
+  symbol:   class any
+  location: class BitmapReadAnImageThroughAPipe
+/tmp/TestMochiToJavabitmap-read-an-image-through-a-pipe2870745927/001/BitmapReadAnImageThroughAPipe.java:71: error: cannot find symbol
+    System.out.println(((Number)((Number)"width=" + ((Number)String.valueOf(((Map<String,any>)img).get("w"))).doubleValue()).doubleValue() + " height=").doubleValue() + ((Number)String.valueOf(((Map<String,any>)img).get("h"))).doubleValue());
+                                                                                                                                                        ^
+  symbol:   method doubleValue()
+  location: class String
+/tmp/TestMochiToJavabitmap-read-an-image-through-a-pipe2870745927/001/BitmapReadAnImageThroughAPipe.java:71: error: cannot find symbol
+    System.out.println(((Number)((Number)"width=" + ((Number)String.valueOf(((Map<String,any>)img).get("w"))).doubleValue()).doubleValue() + " height=").doubleValue() + ((Number)String.valueOf(((Map<String,any>)img).get("h"))).doubleValue());
+                                                                                                                                                                                                              ^
+  symbol:   class any
+  location: class BitmapReadAnImageThroughAPipe
+11 errors
---FILE---
@@ -0,0 +1,73 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:35Z
+// bitmap-read-an-image-through-a-pipe.mochi
+import java.util.*;
+
+public class BitmapReadAnImageThroughAPipe {
+    static int parseIntStr(String str) {
+        int i = 0;
+        boolean neg = false;
+        if (str.length() > 0 && Objects.equals(str.substring(0, 1), "-")) {
+            neg = true;
+            i = (int)(1);
+        }
+        int n = 0;
+        M0123456789 digits = new M0123456789(0, 1, 2, 3, 4, 5, 6, 7, 8, 9);
+        while (i < str.length()) {
+            n = (int)(n * 10 + ((Number)((Map<?,?>)digits).get(str.substring(i, i + 1))).doubleValue());
+            i = (int)(i + 1);
+        }
+        if (neg) {
+            n = (int)(-n);
+        }
+        return n;
+    }
+    static List<String> splitWs(String s) {
+        List<String> parts = Arrays.asList();
+        String cur = "";
+        int i = 0;
+        while (i < s.length()) {
+            String ch = s.substring(i, i + 1);
+            if (Objects.equals(ch, " ") || Objects.equals(ch, "\n") || Objects.equals(ch, "\t") || Objects.equals(ch, "\r")) {
+                if (cur.length() > 0) {
+                    parts.add(cur);
+                    cur = "";
+                }
+            }
+            else {
+                cur = cur + ch;
+            }
+            i = (int)(i + 1);
+        }
+        if (cur.length() > 0) {
+            parts.add(cur);
+        }
+        return parts;
+    }
+    static Map<String,any> parsePpm(String data) {
+        List<String> toks = splitWs(data);
+        if (toks.size() < 4) {
+            return new Err(true);
+        }
+        List<String> magic = toks.get(0);
+        int w = parseIntStr(toks.get(1));
+        int h = parseIntStr(toks.get(2));
+        int maxv = parseIntStr(toks.get(3));
+        List<Integer> px = Arrays.asList();
+        int i = 4;
+        while (i < toks.size()) {
+            px.add(parseIntStr(toks.get(i)));
+            i = (int)(i + 1);
+        }
+        return new MagicWHMaxPx(magic, w, h, maxv, px);
+    }
+    static <T> List<T> append(List<T> list, T item) {
+        List<T> res = new ArrayList<>(list);
+        res.add(item);
+        return res;
+    }
+    public static void main(String[] args) {
+    String ppmData = "P3\n2 2\n1\n0 1 1 0 1 0 0 1 1 1 0 0\n";
+    Map<String,any> img = parsePpm(ppmData);
+    System.out.println(((Number)((Number)"width=" + ((Number)String.valueOf(((Map<String,any>)img).get("w"))).doubleValue()).doubleValue() + " height=").doubleValue() + ((Number)String.valueOf(((Map<String,any>)img).get("h"))).doubleValue());
+    }
+}
---FILE---
@@ -0,0 +1,83 @@
+javac error: exit status 1
+/tmp/TestMochiToJavabitmap-write-a-ppm-file1270423304/001/BitmapWriteAPpmFile.java:59: error: incompatible types: List<Colour> cannot be converted to List<List<Colour>>
+        List<List<Colour>> row = rows.get(y);
+                                         ^
+/tmp/TestMochiToJavabitmap-write-a-ppm-file1270423304/001/BitmapWriteAPpmFile.java:60: error: incompatible types: Colour cannot be converted to List<Colour>
+        row.set(x, c);
+                   ^
+/tmp/TestMochiToJavabitmap-write-a-ppm-file1270423304/001/BitmapWriteAPpmFile.java:61: error: incompatible types: List<List<Colour>> cannot be converted to List<Colour>
+        rows.set(y, row);
+                    ^
+/tmp/TestMochiToJavabitmap-write-a-ppm-file1270423304/001/BitmapWriteAPpmFile.java:88: error: incompatible types: Object cannot be converted to List<List<Colour>>
+                List<List<Colour>> p = ((List)b.pixels.get(y)).get(x);
+                                                                  ^
+/tmp/TestMochiToJavabitmap-write-a-ppm-file1270423304/001/BitmapWriteAPpmFile.java:89: error: cannot find symbol
+                if (p.R > maxv) {
+                     ^
+  symbol:   variable R
+  location: variable p of type List<List<Colour>>
+/tmp/TestMochiToJavabitmap-write-a-ppm-file1270423304/001/BitmapWriteAPpmFile.java:90: error: cannot find symbol
+                    maxv = (int)(p.R);
+                                  ^
+  symbol:   variable R
+  location: variable p of type List<List<Colour>>
+/tmp/TestMochiToJavabitmap-write-a-ppm-file1270423304/001/BitmapWriteAPpmFile.java:92: error: cannot find symbol
+                if (p.G > maxv) {
+                     ^
+  symbol:   variable G
+  location: variable p of type List<List<Colour>>
+/tmp/TestMochiToJavabitmap-write-a-ppm-file1270423304/001/BitmapWriteAPpmFile.java:93: error: cannot find symbol
+                    maxv = (int)(p.G);
+                                  ^
+  symbol:   variable G
+  location: variable p of type List<List<Colour>>
+/tmp/TestMochiToJavabitmap-write-a-ppm-file1270423304/001/BitmapWriteAPpmFile.java:95: error: cannot find symbol
+                if (p.B > maxv) {
+                     ^
+  symbol:   variable B
+  location: variable p of type List<List<Colour>>
+/tmp/TestMochiToJavabitmap-write-a-ppm-file1270423304/001/BitmapWriteAPpmFile.java:96: error: cannot find symbol
+                    maxv = (int)(p.B);
+                                  ^
+  symbol:   variable B
+  location: variable p of type List<List<Colour>>
+/tmp/TestMochiToJavabitmap-write-a-ppm-file1270423304/001/BitmapWriteAPpmFile.java:102: error: incompatible types: String cannot be converted to int
+        int out = "P3\n# generated from Bitmap.writeppmp3\n" + String.valueOf(b.width) + " " + String.valueOf(b.height) + "\n" + String.valueOf(maxv) + "\n";
+                                                                                                                                                      ^
+/tmp/TestMochiToJavabitmap-write-a-ppm-file1270423304/001/BitmapWriteAPpmFile.java:103: error: cannot find symbol
+        int numsize = String.valueOf(maxv).size();
+                                          ^
+  symbol:   method size()
+  location: class String
+/tmp/TestMochiToJavabitmap-write-a-ppm-file1270423304/001/BitmapWriteAPpmFile.java:109: error: incompatible types: Object cannot be converted to List<List<Colour>>
+                List<List<Colour>> p = ((List)b.pixels.get(y)).get(x);
+                                                                  ^
+/tmp/TestMochiToJavabitmap-write-a-ppm-file1270423304/001/BitmapWriteAPpmFile.java:110: error: cannot find symbol
+                line = line + "   " + pad(p.R, numsize) + " " + pad(p.G, numsize) + " " + pad(p.B, numsize);
+                                           ^
+  symbol:   variable R
+  location: variable p of type List<List<Colour>>
+/tmp/TestMochiToJavabitmap-write-a-ppm-file1270423304/001/BitmapWriteAPpmFile.java:110: error: cannot find symbol
+                line = line + "   " + pad(p.R, numsize) + " " + pad(p.G, numsize) + " " + pad(p.B, numsize);
+                                                                     ^
+  symbol:   variable G
+  location: variable p of type List<List<Colour>>
+/tmp/TestMochiToJavabitmap-write-a-ppm-file1270423304/001/BitmapWriteAPpmFile.java:110: error: cannot find symbol
+                line = line + "   " + pad(p.R, numsize) + " " + pad(p.G, numsize) + " " + pad(p.B, numsize);
+                                                                                               ^
+  symbol:   variable B
+  location: variable p of type List<List<Colour>>
+/tmp/TestMochiToJavabitmap-write-a-ppm-file1270423304/001/BitmapWriteAPpmFile.java:113: error: incompatible types: String cannot be converted to int
+            out = (int)(out + line);
+                       ^
+/tmp/TestMochiToJavabitmap-write-a-ppm-file1270423304/001/BitmapWriteAPpmFile.java:115: error: incompatible types: String cannot be converted to int
+                out = (int)(out + "\n");
+                           ^
+/tmp/TestMochiToJavabitmap-write-a-ppm-file1270423304/001/BitmapWriteAPpmFile.java:118: error: incompatible types: String cannot be converted to int
+                out = (int)(out + "\n");
+                           ^
+/tmp/TestMochiToJavabitmap-write-a-ppm-file1270423304/001/BitmapWriteAPpmFile.java:122: error: incompatible types: int cannot be converted to String
+        return out;
+               ^
+Note: Some messages have been simplified; recompile with -Xdiags:verbose to get full output
+20 errors
---FILE---
@@ -1,24 +1,7 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:36Z
 // bitmap-write-a-ppm-file.mochi
 import java.util.*;
 
-class Colour {
-    int R;
-    int G;
-    int B;
-    Colour(int R, int G, int B) {
-        this.R = R;
-        this.G = G;
-        this.B = B;
-    }
-    @Override public boolean equals(Object o) {
-        if (this == o) return true;
-        if (!(o instanceof Colour other)) return false;
-        return Objects.equals(this.R, other.R) && Objects.equals(this.G, other.G) && Objects.equals(this.B, other.B);
-    }
-    @Override public int hashCode() {
-        return Objects.hash(R, G, B);
-    }
-}
 class Bitmap {
     int width;
     int height;
@@ -37,6 +20,24 @@ class Bitmap {
         return Objects.hash(width, height, pixels);
     }
 }
+class Colour {
+    int R;
+    int G;
+    int B;
+    Colour(int R, int G, int B) {
+        this.R = R;
+        this.G = G;
+        this.B = B;
+    }
+    @Override public boolean equals(Object o) {
+        if (this == o) return true;
+        if (!(o instanceof Colour other)) return false;
+        return Objects.equals(this.R, other.R) && Objects.equals(this.G, other.G) && Objects.equals(this.B, other.B);
+    }
+    @Override public int hashCode() {
+        return Objects.hash(R, G, B);
+    }
+}
 public class BitmapWriteAPpmFile {
     static Bitmap newBitmap(int w, int h, Colour c) {
         List<List<Colour>> rows = Arrays.asList();
---FILE---
@@ -0,0 +1,5 @@
+javac error: exit status 1
+/tmp/TestMochiToJavabitmap2524166787/001/Bitmap.java:41: error: duplicate class: Bitmap
+public class Bitmap {
+       ^
+1 error
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:36Z
 // bitmap.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,36 @@
+javac error: exit status 1
+/tmp/TestMochiToJavabitwise-operations2314365783/001/BitwiseOperations.java:25: error: incompatible types: int cannot be converted to String
+            mask = (int)(Integer.parseInt((mask / 2)));
+                                                ^
+/tmp/TestMochiToJavabitwise-operations2314365783/001/BitwiseOperations.java:38: error: incompatible types: int cannot be converted to String
+            ua = (int)(Integer.parseInt((ua / 2)));
+                                            ^
+/tmp/TestMochiToJavabitwise-operations2314365783/001/BitwiseOperations.java:39: error: incompatible types: int cannot be converted to String
+            ub = (int)(Integer.parseInt((ub / 2)));
+                                            ^
+/tmp/TestMochiToJavabitwise-operations2314365783/001/BitwiseOperations.java:53: error: incompatible types: int cannot be converted to String
+            ua = (int)(Integer.parseInt((ua / 2)));
+                                            ^
+/tmp/TestMochiToJavabitwise-operations2314365783/001/BitwiseOperations.java:54: error: incompatible types: int cannot be converted to String
+            ub = (int)(Integer.parseInt((ub / 2)));
+                                            ^
+/tmp/TestMochiToJavabitwise-operations2314365783/001/BitwiseOperations.java:70: error: incompatible types: int cannot be converted to String
+            ua = (int)(Integer.parseInt((ua / 2)));
+                                            ^
+/tmp/TestMochiToJavabitwise-operations2314365783/001/BitwiseOperations.java:71: error: incompatible types: int cannot be converted to String
+            ub = (int)(Integer.parseInt((ub / 2)));
+                                            ^
+/tmp/TestMochiToJavabitwise-operations2314365783/001/BitwiseOperations.java:93: error: incompatible types: int cannot be converted to String
+            ua = (int)(Integer.parseInt((ua / 2)));
+                                            ^
+/tmp/TestMochiToJavabitwise-operations2314365783/001/BitwiseOperations.java:106: error: incompatible types: int cannot be converted to String
+                val = (int)(Integer.parseInt((val / 2)));
+                                                  ^
+/tmp/TestMochiToJavabitwise-operations2314365783/001/BitwiseOperations.java:109: error: incompatible types: int cannot be converted to String
+                val = (int)(Integer.parseInt(((val - 1) / 2)));
+                                                        ^
+/tmp/TestMochiToJavabitwise-operations2314365783/001/BitwiseOperations.java:136: error: incompatible types: unexpected return value
+            return null;
+                   ^
+Note: Some messages have been simplified; recompile with -Xdiags:verbose to get full output
+11 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:37Z
 // bitwise-operations.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,15 @@
+javac error: exit status 1
+/tmp/TestMochiToJavablum-integer2378816515/001/BlumInteger.java:89: error: incompatible types: int cannot be converted to String
+                int q = Integer.parseInt((i / p));
+                                            ^
+/tmp/TestMochiToJavablum-integer2378816515/001/BlumInteger.java:96: error: incompatible types: double cannot be converted to Integer
+                        counts.set(0, ((Number)counts.get(0)).doubleValue() + 1);
+                                                                            ^
+/tmp/TestMochiToJavablum-integer2378816515/001/BlumInteger.java:106: error: incompatible types: String cannot be converted to Number
+                                line = ((Number)line + ((Number)padLeft(blum.get(idx), 3)).doubleValue()).doubleValue() + " ";
+                                                ^
+/tmp/TestMochiToJavablum-integer2378816515/001/BlumInteger.java:106: error: incompatible types: String cannot be converted to Number
+                                line = ((Number)line + ((Number)padLeft(blum.get(idx), 3)).doubleValue()).doubleValue() + " ";
+                                                                       ^
+Note: Some messages have been simplified; recompile with -Xdiags:verbose to get full output
+4 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:38Z
 // blum-integer.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,17 @@
+javac error: exit status 1
+/tmp/TestMochiToJavaboolean-values1164558944/001/BooleanValues.java:7: error: cannot find symbol
+        Object l = lower(s);
+                   ^
+  symbol:   method lower(String)
+  location: class BooleanValues
+/tmp/TestMochiToJavaboolean-values1164558944/001/BooleanValues.java:21: error: bad operand types for binary operator '=='
+        System.out.println("x == y:" + " " + x == y);
+                                               ^
+  first type:  String
+  second type: int
+/tmp/TestMochiToJavaboolean-values1164558944/001/BooleanValues.java:22: error: bad operand types for binary operator '<'
+        System.out.println("x < y:" + " " + x < y);
+                                              ^
+  first type:  String
+  second type: int
+3 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:38Z
 // boolean-values.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,15 @@
+javac error: exit status 1
+/tmp/TestMochiToJavabox-the-compass1146521428/001/BoxTheCompass.java:56: error: incompatible types: double cannot be converted to String
+        int x = Integer.parseInt(((h / 11.250000) + 0.500000));
+                                                  ^
+/tmp/TestMochiToJavabox-the-compass1146521428/001/BoxTheCompass.java:70: error: incompatible types: Double cannot be converted to List<Double>
+        List<Double> h = headings.get(i);
+                                     ^
+/tmp/TestMochiToJavabox-the-compass1146521428/001/BoxTheCompass.java:72: error: incompatible types: List<Double> cannot be converted to double
+        String cp = degrees2compasspoint(h);
+                                         ^
+/tmp/TestMochiToJavabox-the-compass1146521428/001/BoxTheCompass.java:73: error: incompatible types: List<Double> cannot be converted to double
+        System.out.println(padLeft(String.valueOf(idx), 4) + "   " + padRight(cp, 19) + " " + format2(h) + "°");
+                                                                                                      ^
+Note: Some messages have been simplified; recompile with -Xdiags:verbose to get full output
+4 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:39Z
 // box-the-compass.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,29 @@
+javac error: exit status 1
+/tmp/TestMochiToJavaboyer-moore-string-search1839843898/001/BoyerMooreStringSearch.java:48: error: incompatible types: String cannot be converted to Number
+            s = s + ((Number)String.valueOf(nums.get(i))).doubleValue();
+                                           ^
+/tmp/TestMochiToJavaboyer-moore-string-search1839843898/001/BoyerMooreStringSearch.java:59: error: incompatible types: String cannot be converted to Number
+            System.out.println("text" + String.valueOf(i + 1) + " = " + ((Number)texts.get(i)).doubleValue());
+                                                                                          ^
+/tmp/TestMochiToJavaboyer-moore-string-search1839843898/001/BoyerMooreStringSearch.java:66: error: incompatible types: String cannot be converted to Number
+            System.out.println(((Number)((Number)((Number)((Number)"Found \"" + ((Number)patterns.get(j)).doubleValue()).doubleValue() + "\" in 'text").doubleValue() + String.valueOf(j + 1)).doubleValue() + "' at indexes ").doubleValue() + display(idxs));
+                                                                   ^
+/tmp/TestMochiToJavaboyer-moore-string-search1839843898/001/BoyerMooreStringSearch.java:66: error: incompatible types: String cannot be converted to Number
+            System.out.println(((Number)((Number)((Number)((Number)"Found \"" + ((Number)patterns.get(j)).doubleValue()).doubleValue() + "\" in 'text").doubleValue() + String.valueOf(j + 1)).doubleValue() + "' at indexes ").doubleValue() + display(idxs));
+                                                                                                     ^
+/tmp/TestMochiToJavaboyer-moore-string-search1839843898/001/BoyerMooreStringSearch.java:66: error: cannot find symbol
+            System.out.println(((Number)((Number)((Number)((Number)"Found \"" + ((Number)patterns.get(j)).doubleValue()).doubleValue() + "\" in 'text").doubleValue() + String.valueOf(j + 1)).doubleValue() + "' at indexes ").doubleValue() + display(idxs));
+                                                                                                                                                       ^
+  symbol:   method doubleValue()
+  location: class String
+/tmp/TestMochiToJavaboyer-moore-string-search1839843898/001/BoyerMooreStringSearch.java:66: error: cannot find symbol
+            System.out.println(((Number)((Number)((Number)((Number)"Found \"" + ((Number)patterns.get(j)).doubleValue()).doubleValue() + "\" in 'text").doubleValue() + String.valueOf(j + 1)).doubleValue() + "' at indexes ").doubleValue() + display(idxs));
+                                                                                                                                                                                              ^
+  symbol:   method doubleValue()
+  location: class String
+/tmp/TestMochiToJavaboyer-moore-string-search1839843898/001/BoyerMooreStringSearch.java:66: error: cannot find symbol
+            System.out.println(((Number)((Number)((Number)((Number)"Found \"" + ((Number)patterns.get(j)).doubleValue()).doubleValue() + "\" in 'text").doubleValue() + String.valueOf(j + 1)).doubleValue() + "' at indexes ").doubleValue() + display(idxs));
+                                                                                                                                                                                                                               ^
+  symbol:   method doubleValue()
+  location: class String
+7 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:39Z
 // boyer-moore-string-search.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,9 @@
+javac error: exit status 1
+/tmp/TestMochiToJavabrazilian-numbers472523807/001/BrazilianNumbers.java:8: error: incompatible types: int cannot be converted to String
+        n = (int)(Integer.parseInt((n / b)));
+                                      ^
+/tmp/TestMochiToJavabrazilian-numbers472523807/001/BrazilianNumbers.java:13: error: incompatible types: int cannot be converted to String
+            n = (int)(Integer.parseInt((n / b)));
+                                          ^
+Note: Some messages have been simplified; recompile with -Xdiags:verbose to get full output
+2 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:40Z
 // brazilian-numbers.mochi
 import java.util.*;
 
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:41Z
 // break-oo-privacy.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,14 @@
+javac error: exit status 1
+/tmp/TestMochiToJavaburrows-wheeler-transform1304988603/001/BurrowsWheelerTransform.java:6: error: illegal escape character
+    static String stx = "\x02";
+                          ^
+/tmp/TestMochiToJavaburrows-wheeler-transform1304988603/001/BurrowsWheelerTransform.java:7: error: illegal escape character
+    static String etx = "\x03";
+                          ^
+/tmp/TestMochiToJavaburrows-wheeler-transform1304988603/001/BurrowsWheelerTransform.java:98: error: illegal escape character
+        List<String> examples = new ArrayList<>(Arrays.asList("banana", "appellee", "dogwood", "TO BE OR NOT TO BE OR WANT TO BE OR NOT?", "SIX.MIXED.PIXIES.SIFT.SIXTY.PIXIE.DUST.BOXES", "\x02ABC\x03"));
+                                                                                                                                                                                             ^
+/tmp/TestMochiToJavaburrows-wheeler-transform1304988603/001/BurrowsWheelerTransform.java:98: error: illegal escape character
+        List<String> examples = new ArrayList<>(Arrays.asList("banana", "appellee", "dogwood", "TO BE OR NOT TO BE OR WANT TO BE OR NOT?", "SIX.MIXED.PIXIES.SIFT.SIXTY.PIXIE.DUST.BOXES", "\x02ABC\x03"));
+                                                                                                                                                                                                    ^
+4 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:42Z
 // burrows-wheeler-transform.mochi
 import java.util.*;
 
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:42Z
 // caesar-cipher-1.mochi
 import java.util.*;
 
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:43Z
 // caesar-cipher-2.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,8 @@
+type error: error[T007]: argument 3: expected int, got bigint
+  --> /workspace/mochi/tests/rosetta/x/Mochi/calculating-the-value-of-e.mochi:26:17
+
+ 26 |   let intPart = substring(digits, 0, len(digits)-prec)
+    |                 ^
+
+help:
+  Ensure the argument type matches the function’s signature.
\ No newline at end of file
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:43Z
 // call-a-foreign-language-function.mochi
 public class CallAForeignLanguageFunction {
     static String strdup(String s) {
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:44Z
 // call-a-function-11.mochi
 import java.util.*;
 
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:44Z
 // call-a-function-12.mochi
 import java.util.function.*;
 
---FILE---
@@ -0,0 +1,9 @@
+javac error: exit status 1
+/tmp/TestMochiToJavacall-a-function-51110366730/001/CallAFunction5.java:11: error: bad operand types for binary operator '+'
+        return ((Number)((Number)p.get("a")).doubleValue() + b).doubleValue() + ((Number)p.get("c")).doubleValue();
+                                                           ^
+  first type:  Number
+  second type: int
+Note: /tmp/TestMochiToJavacall-a-function-51110366730/001/CallAFunction5.java uses unchecked or unsafe operations.
+Note: Recompile with -Xlint:unchecked for details.
+1 error
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:45Z
 // call-a-function-5.mochi
 import java.util.*;
 
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:46Z
 // call-a-function-6.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,32 @@
+javac error: exit status 1
+/tmp/TestMochiToJavacall-an-object-method-11046592874/001/CallAnObjectMethod1.java:9: error: cannot find symbol
+    myValue.ValueMethod(0);
+           ^
+  symbol:   method ValueMethod(int)
+  location: variable myValue of type Foo
+/tmp/TestMochiToJavacall-an-object-method-11046592874/001/CallAnObjectMethod1.java:10: error: cannot find symbol
+    myPointer.PointerMethod(0);
+             ^
+  symbol:   method PointerMethod(int)
+  location: variable myPointer of type Foo
+/tmp/TestMochiToJavacall-an-object-method-11046592874/001/CallAnObjectMethod1.java:11: error: cannot find symbol
+    myPointer.ValueMethod(0);
+             ^
+  symbol:   method ValueMethod(int)
+  location: variable myPointer of type Foo
+/tmp/TestMochiToJavacall-an-object-method-11046592874/001/CallAnObjectMethod1.java:12: error: cannot find symbol
+    myValue.PointerMethod(0);
+           ^
+  symbol:   method PointerMethod(int)
+  location: variable myValue of type Foo
+/tmp/TestMochiToJavacall-an-object-method-11046592874/001/CallAnObjectMethod1.java:13: error: cannot find symbol
+    myValue.ValueMethod(0);
+           ^
+  symbol:   method ValueMethod(int)
+  location: variable myValue of type Foo
+/tmp/TestMochiToJavacall-an-object-method-11046592874/001/CallAnObjectMethod1.java:14: error: cannot find symbol
+    myPointer.PointerMethod(0);
+             ^
+  symbol:   method PointerMethod(int)
+  location: variable myPointer of type Foo
+6 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:47Z
 // call-an-object-method-1.mochi
 class Foo {
 }
---FILE---
@@ -0,0 +1,24 @@
+javac error: exit status 1
+/tmp/TestMochiToJavacall-an-object-method-23429354490/001/CallAnObjectMethod2.java:22: error: cannot find symbol
+    static List<Object> New = funcs.get(0);
+                              ^
+  symbol:   variable funcs
+  location: class CallAnObjectMethod2
+/tmp/TestMochiToJavacall-an-object-method-23429354490/001/CallAnObjectMethod2.java:23: error: cannot find symbol
+    static List<Object> Count = funcs.get(1);
+                                ^
+  symbol:   variable funcs
+  location: class CallAnObjectMethod2
+/tmp/TestMochiToJavacall-an-object-method-23429354490/001/CallAnObjectMethod2.java:26: error: incompatible types: Object is not a functional interface
+        Object New = () -> {
+                     ^
+/tmp/TestMochiToJavacall-an-object-method-23429354490/001/CallAnObjectMethod2.java:28: error: constructor Box in class Box cannot be applied to given types;
+            Box b = new Box(sn);
+                    ^
+  required: String,int
+  found:    int
+  reason: actual and formal argument lists differ in length
+/tmp/TestMochiToJavacall-an-object-method-23429354490/001/CallAnObjectMethod2.java:34: error: incompatible types: Object is not a functional interface
+        Object Count = () -> {
+                       ^
+5 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:47Z
 // call-an-object-method-2.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,7 @@
+javac error: exit status 1
+/tmp/TestMochiToJavacall-an-object-method-31588231425/001/CallAnObjectMethod3.java:28: error: cannot find symbol
+    box.TellSecret();
+       ^
+  symbol:   method TellSecret()
+  location: variable box of type Box
+1 error
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:48Z
 // call-an-object-method-3.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,7 @@
+javac error: exit status 1
+/tmp/TestMochiToJavacall-an-object-method2927131262/001/CallAnObjectMethod.java:28: error: cannot find symbol
+    box.TellSecret();
+       ^
+  symbol:   method TellSecret()
+  location: variable box of type Box
+1 error
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:48Z
 // call-an-object-method.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,22 @@
+javac error: exit status 1
+/tmp/TestMochiToJavacamel-case-and-snake-case394287142/001/CamelCaseAndSnakeCase.java:42: error: cannot find symbol
+                out = out + lower(ch);
+                            ^
+  symbol:   method lower(String)
+  location: class CamelCaseAndSnakeCase
+/tmp/TestMochiToJavacamel-case-and-snake-case394287142/001/CamelCaseAndSnakeCase.java:48: error: cannot find symbol
+                out = out + upper(ch);
+                            ^
+  symbol:   method upper(String)
+  location: class CamelCaseAndSnakeCase
+/tmp/TestMochiToJavacamel-case-and-snake-case394287142/001/CamelCaseAndSnakeCase.java:85: error: cannot find symbol
+                out = out + lower(ch);
+                            ^
+  symbol:   method lower(String)
+  location: class CamelCaseAndSnakeCase
+/tmp/TestMochiToJavacamel-case-and-snake-case394287142/001/CamelCaseAndSnakeCase.java:89: error: cannot find symbol
+                out = out + lower(ch);
+                            ^
+  symbol:   method lower(String)
+  location: class CamelCaseAndSnakeCase
+4 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:49Z
 // camel-case-and-snake-case.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,35 @@
+javac error: exit status 1
+/tmp/TestMochiToJavacanny-edge-detector2866103384/001/CannyEdgeDetector.java:36: error: incompatible types: possible lossy conversion from double to int
+                        sum = sum + ((Number)((Number)((List)img.get(yy)).get(xx)).doubleValue() * ((Number)((List)k.get(j)).get(i)).doubleValue()).doubleValue();
+                                                                     ^
+/tmp/TestMochiToJavacanny-edge-detector2866103384/001/CannyEdgeDetector.java:36: error: incompatible types: possible lossy conversion from double to int
+                        sum = sum + ((Number)((Number)((List)img.get(yy)).get(xx)).doubleValue() * ((Number)((List)k.get(j)).get(i)).doubleValue()).doubleValue();
+                                                                              ^
+/tmp/TestMochiToJavacanny-edge-detector2866103384/001/CannyEdgeDetector.java:36: error: bad operand types for binary operator '*'
+                        sum = sum + ((Number)((Number)((List)img.get(yy)).get(xx)).doubleValue() * ((Number)((List)k.get(j)).get(i)).doubleValue()).doubleValue();
+                                                                                                 ^
+  first type:  Number
+  second type: double
+/tmp/TestMochiToJavacanny-edge-detector2866103384/001/CannyEdgeDetector.java:62: error: bad operand types for binary operator '*'
+                int g = ((Number)((Number)((List)gx.get(y)).get(x)).doubleValue() * ((Number)((List)gx.get(y)).get(x)).doubleValue()).doubleValue() + ((Number)((Number)((List)gy.get(y)).get(x)).doubleValue() * ((Number)((List)gy.get(y)).get(x)).doubleValue()).doubleValue();
+                                                                                  ^
+  first type:  Number
+  second type: double
+/tmp/TestMochiToJavacanny-edge-detector2866103384/001/CannyEdgeDetector.java:62: error: bad operand types for binary operator '*'
+                int g = ((Number)((Number)((List)gx.get(y)).get(x)).doubleValue() * ((Number)((List)gx.get(y)).get(x)).doubleValue()).doubleValue() + ((Number)((Number)((List)gy.get(y)).get(x)).doubleValue() * ((Number)((List)gy.get(y)).get(x)).doubleValue()).doubleValue();
+                                                                                                                                                                                                                ^
+  first type:  Number
+  second type: double
+/tmp/TestMochiToJavacanny-edge-detector2866103384/001/CannyEdgeDetector.java:63: error: incompatible types: int cannot be converted to Double
+                row.add(g);
+                        ^
+/tmp/TestMochiToJavacanny-edge-detector2866103384/001/CannyEdgeDetector.java:99: error: incompatible types: String cannot be converted to Number
+                line = line + ((Number)String.valueOf(((List)m.get(y)).get(x))).doubleValue();
+                                                     ^
+/tmp/TestMochiToJavacanny-edge-detector2866103384/001/CannyEdgeDetector.java:100: error: bad operand types for binary operator '-'
+                if (x < ((Number)((Number)m.get(0).size()).doubleValue() - 1).doubleValue()) {
+                                                                         ^
+  first type:  Number
+  second type: int
+Note: Some messages have been simplified; recompile with -Xdiags:verbose to get full output
+8 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:49Z
 // canny-edge-detector.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,28 @@
+javac error: exit status 1
+/tmp/TestMochiToJavacanonicalize-cidr3968598217/001/CanonicalizeCidr.java:31: error: incompatible types: String cannot be converted to Number
+            res = res + ((Number)xs.get(i)).doubleValue();
+                                       ^
+/tmp/TestMochiToJavacanonicalize-cidr3968598217/001/CanonicalizeCidr.java:53: error: cannot find symbol
+        M0123456789 digits = new M0123456789(0, 1, 2, 3, 4, 5, 6, 7, 8, 9);
+        ^
+  symbol:   class M0123456789
+  location: class CanonicalizeCidr
+/tmp/TestMochiToJavacanonicalize-cidr3968598217/001/CanonicalizeCidr.java:53: error: cannot find symbol
+        M0123456789 digits = new M0123456789(0, 1, 2, 3, 4, 5, 6, 7, 8, 9);
+                                 ^
+  symbol:   class M0123456789
+  location: class CanonicalizeCidr
+/tmp/TestMochiToJavacanonicalize-cidr3968598217/001/CanonicalizeCidr.java:69: error: incompatible types: int cannot be converted to String
+            val = (int)(Integer.parseInt((val / 2)));
+                                              ^
+/tmp/TestMochiToJavacanonicalize-cidr3968598217/001/CanonicalizeCidr.java:92: error: incompatible types: String cannot be converted to List<String>
+        List<String> dotted = parts.get(0);
+                                       ^
+/tmp/TestMochiToJavacanonicalize-cidr3968598217/001/CanonicalizeCidr.java:95: error: incompatible types: List<String> cannot be converted to String
+        for (String p : split(dotted, ".")) {
+                              ^
+/tmp/TestMochiToJavacanonicalize-cidr3968598217/001/CanonicalizeCidr.java:106: error: incompatible types: String cannot be converted to Number
+        return join(canonParts, ".") + "/" + ((Number)parts.get(1)).doubleValue();
+                                                               ^
+Note: Some messages have been simplified; recompile with -Xdiags:verbose to get full output
+7 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:50Z
 // canonicalize-cidr.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,8 @@
+type error: error[T007]: argument 2: expected int, got bigint
+  --> /workspace/mochi/tests/rosetta/x/Mochi/cantor-set.mochi:19:38
+
+ 19 |   return substring(s, 0, idx) + ch + substring(s, idx+1, len(s))
+    |                                      ^
+
+help:
+  Ensure the argument type matches the function’s signature.
\ No newline at end of file
---FILE---
@@ -0,0 +1,149 @@
+output mismatch
+-- got --
+The following are Carmichael munbers for p1 <= 61:
+
+p1     p2      p3     product
+==     ==      ==     =======
+ 3     11      17     561
+ 5     29      73     10585
+ 5     17      29     2465
+ 5     13      17     1105
+ 7     19      67     8911
+ 7     31      73     15841
+ 7     13      31     2821
+ 7     23      41     6601
+ 7     73     103     52633
+ 7     13      19     1729
+13     61     397     314821
+13     37     241     115921
+13     97     421     530881
+13     37      97     46657
+13     37      61     29341
+17     41     233     162401
+17    353    1201     7207201
+19     43     409     334153
+19    199     271     1024651
+23    199     353     1615681
+29    113    1093     3581761
+29    197     953     5444489
+31    991   15361     471905281
+31     61     631     1193221
+31    151    1171     5481451
+31     61     271     512461
+31     61     211     399001
+31    271     601     5049001
+31    181     331     1857241
+37    109    2017     8134561
+37     73     541     1461241
+37    613    1621     36765901
+37     73     181     488881
+37     73     109     294409
+41   1721   35281     -1805504655
+41    881   12041     434932961
+41    101     461     1909001
+41    241     761     7519441
+41    241     521     5148001
+41     73     137     410041
+41     61     101     252601
+43    631   13567     368113411
+43    271    5827     67902031
+43    127    2731     14913991
+43    127    1093     5968873
+43    211     757     6868261
+43    631    1597     43331401
+43    127     211     1152271
+43    211     337     3057601
+43    433     643     11972017
+43    547     673     15829633
+43   3361    3907     564651361
+47   3359    6073     958762729
+47   1151    1933     104569501
+47   3727    5153     902645857
+53    157    2081     17316001
+53     79     599     2508013
+53    157     521     4335241
+59   1451    2089     178837201
+61    421   12841     329769721
+61    181    5521     60957361
+61   1301   19841     1574601601
+61    277    2113     35703361
+61    181    1381     15247621
+61    541    3001     99036001
+61    661    2521     101649241
+61    271     571     9439201
+61    241     421     6189121
+61   3361    4021     824389441
+-- want --
+The following are Carmichael munbers for p1 <= 61:
+
+p1     p2      p3     product
+==     ==      ==     =======
+ 3     11      17     561
+ 5     29      73     10585
+ 5     17      29     2465
+ 5     13      17     1105
+ 7     19      67     8911
+ 7     31      73     15841
+ 7     13      31     2821
+ 7     23      41     6601
+ 7     73     103     52633
+ 7     13      19     1729
+13     61     397     314821
+13     37     241     115921
+13     97     421     530881
+13     37      97     46657
+13     37      61     29341
+17     41     233     162401
+17    353    1201     7207201
+19     43     409     334153
+19    199     271     1024651
+23    199     353     1615681
+29    113    1093     3581761
+29    197     953     5444489
+31    991   15361     471905281
+31     61     631     1193221
+31    151    1171     5481451
+31     61     271     512461
+31     61     211     399001
+31    271     601     5049001
+31    181     331     1857241
+37    109    2017     8134561
+37     73     541     1461241
+37    613    1621     36765901
+37     73     181     488881
+37     73     109     294409
+41   1721   35281     2489462641
+41    881   12041     434932961
+41    101     461     1909001
+41    241     761     7519441
+41    241     521     5148001
+41     73     137     410041
+41     61     101     252601
+43    631   13567     368113411
+43    271    5827     67902031
+43    127    2731     14913991
+43    127    1093     5968873
+43    211     757     6868261
+43    631    1597     43331401
+43    127     211     1152271
+43    211     337     3057601
+43    433     643     11972017
+43    547     673     15829633
+43   3361    3907     564651361
+47   3359    6073     958762729
+47   1151    1933     104569501
+47   3727    5153     902645857
+53    157    2081     17316001
+53     79     599     2508013
+53    157     521     4335241
+59   1451    2089     178837201
+61    421   12841     329769721
+61    181    5521     60957361
+61   1301   19841     1574601601
+61    277    2113     35703361
+61    181    1381     15247621
+61    541    3001     99036001
+61    661    2521     101649241
+61    271     571     9439201
+61    241     421     6189121
+61   3361    4021     824389441
\ No newline at end of file
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:50Z
 // carmichael-3-strong-pseudoprimes.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,8 @@
+javac error: exit status 1
+/tmp/TestMochiToJavacartesian-product-of-two-or-more-lists-12260681591/001/CartesianProductOfTwoOrMoreLists1.java:19: error: incompatible types: List<Integer> cannot be converted to List<List<Integer>>
+            List<List<Integer>> row = lst.get(i);
+                                             ^
+/tmp/TestMochiToJavacartesian-product-of-two-or-more-lists-12260681591/001/CartesianProductOfTwoOrMoreLists1.java:23: error: incompatible types: String cannot be converted to Number
+                s = s + ((Number)String.valueOf(row.get(j))).doubleValue();
+                                               ^
+2 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:52Z
 // cartesian-product-of-two-or-more-lists-1.mochi
 import java.util.*;
 
---FILE---
@@ -1 +1,20 @@
-compile error: unsupported cast to List<List<Integer>>
\ No newline at end of file
+javac error: exit status 1
+/tmp/TestMochiToJavacartesian-product-of-two-or-more-lists-23554706625/001/CartesianProductOfTwoOrMoreLists2.java:32: error: cannot find symbol
+    static List<List<Integer>> cartN(any lists) {
+                                     ^
+  symbol:   class any
+  location: class CartesianProductOfTwoOrMoreLists2
+/tmp/TestMochiToJavacartesian-product-of-two-or-more-lists-23554706625/001/CartesianProductOfTwoOrMoreLists2.java:10: error: incompatible types: String cannot be converted to Number
+            s = s + ((Number)String.valueOf(xs.get(i))).doubleValue();
+                                           ^
+/tmp/TestMochiToJavacartesian-product-of-two-or-more-lists-23554706625/001/CartesianProductOfTwoOrMoreLists2.java:23: error: incompatible types: String cannot be converted to Number
+            s = s + ((Number)listStr(lst.get(i))).doubleValue();
+                                    ^
+/tmp/TestMochiToJavacartesian-product-of-two-or-more-lists-23554706625/001/CartesianProductOfTwoOrMoreLists2.java:58: error: incompatible types: Object cannot be converted to Integer
+                row.add(((List)a.get(j)).get(idx.get(j)));
+                                            ^
+/tmp/TestMochiToJavacartesian-product-of-two-or-more-lists-23554706625/001/CartesianProductOfTwoOrMoreLists2.java:64: error: incompatible types: double cannot be converted to Integer
+                idx.set(k, ((Number)idx.get(k)).doubleValue() + 1);
+                                                              ^
+Note: Some messages have been simplified; recompile with -Xdiags:verbose to get full output
+5 errors
---FILE---
@@ -0,0 +1,100 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:52Z
+// cartesian-product-of-two-or-more-lists-2.mochi
+import java.util.*;
+
+public class CartesianProductOfTwoOrMoreLists2 {
+    static String listStr(List<Integer> xs) {
+        String s = "[";
+        int i = 0;
+        while (i < xs.size()) {
+            s = s + ((Number)String.valueOf(xs.get(i))).doubleValue();
+            if (i < xs.size() - 1) {
+                s = s + " ";
+            }
+            i = (int)(i + 1);
+        }
+        s = s + "]";
+        return s;
+    }
+    static String llStr(List<List<Integer>> lst) {
+        String s = "[";
+        int i = 0;
+        while (i < lst.size()) {
+            s = s + ((Number)listStr(lst.get(i))).doubleValue();
+            if (i < lst.size() - 1) {
+                s = s + " ";
+            }
+            i = (int)(i + 1);
+        }
+        s = s + "]";
+        return s;
+    }
+    static List<List<Integer>> cartN(any lists) {
+        if (Objects.equals(lists, null)) {
+            return Arrays.asList();
+        }
+        List<List<Integer>> a = (List<List<Integer>>)lists;
+        if (Objects.equals(a.size(), 0)) {
+            return Arrays.asList(Arrays.asList());
+        }
+        int c = 1;
+        for (List<Integer> xs : a) {
+            c = (int)(c * xs.size());
+        }
+        if (c == 0) {
+            return Arrays.asList();
+        }
+        List<List<Integer>> res = Arrays.asList();
+        List<Integer> idx = Arrays.asList();
+        for (List<Integer> unused0 : a) {
+            idx.add(0);
+        }
+        int n = a.size();
+        int count = 0;
+        while (count < c) {
+            List<Integer> row = Arrays.asList();
+            int j = 0;
+            while (j < n) {
+                row.add(((List)a.get(j)).get(idx.get(j)));
+                j = (int)(j + 1);
+            }
+            res.add(row);
+            int k = n - 1;
+            while (k >= 0) {
+                idx.set(k, ((Number)idx.get(k)).doubleValue() + 1);
+                if (String.valueOf(idx.get(k)).compareTo(String.valueOf(a.get(k).size())) < 0) {
+                    break;
+                }
+                idx.set(k, 0);
+                k = (int)(k - 1);
+            }
+            count = (int)(count + 1);
+        }
+        return res;
+    }
+    static void main() {
+        System.out.println(llStr(cartN(Arrays.asList(Arrays.asList(1, 2), Arrays.asList(3, 4)))));
+        System.out.println(llStr(cartN(Arrays.asList(Arrays.asList(3, 4), Arrays.asList(1, 2)))));
+        System.out.println(llStr(cartN(Arrays.asList(Arrays.asList(1, 2), Arrays.asList()))));
+        System.out.println(llStr(cartN(Arrays.asList(Arrays.asList(), Arrays.asList(1, 2)))));
+        System.out.println("");
+        System.out.println("[");
+        for (List<Integer> p : cartN(Arrays.asList(Arrays.asList(1776, 1789), Arrays.asList(7, 12), Arrays.asList(4, 14, 23), Arrays.asList(0, 1)))) {
+            System.out.println(" " + listStr(p));
+        }
+        System.out.println("]");
+        System.out.println(llStr(cartN(Arrays.asList(Arrays.asList(1, 2, 3), Arrays.asList(30), Arrays.asList(500, 100)))));
+        System.out.println(llStr(cartN(Arrays.asList(Arrays.asList(1, 2, 3), Arrays.asList(), Arrays.asList(500, 100)))));
+        System.out.println("");
+        System.out.println(llStr(cartN(null)));
+        System.out.println(llStr(cartN(Arrays.asList())));
+    }
+    static <T> List<T> append(List<T> list, T item) {
+        List<T> res = new ArrayList<>(list);
+        res.add(item);
+        return res;
+    }
+    public static void main(String[] args) {
+    main();
+    }
+}
---FILE---
@@ -1 +1,24 @@
-compile error: unsupported cast to List<List<Integer>>
\ No newline at end of file
+javac error: exit status 1
+/tmp/TestMochiToJavacartesian-product-of-two-or-more-lists-31003686636/001/CartesianProductOfTwoOrMoreLists3.java:42: error: cannot find symbol
+    static List<List<Integer>> cartN(any lists) {
+                                     ^
+  symbol:   class any
+  location: class CartesianProductOfTwoOrMoreLists3
+/tmp/TestMochiToJavacartesian-product-of-two-or-more-lists-31003686636/001/CartesianProductOfTwoOrMoreLists3.java:10: error: incompatible types: String cannot be converted to Number
+            s = s + ((Number)String.valueOf(xs.get(i))).doubleValue();
+                                           ^
+/tmp/TestMochiToJavacartesian-product-of-two-or-more-lists-31003686636/001/CartesianProductOfTwoOrMoreLists3.java:23: error: incompatible types: String cannot be converted to Number
+            s = s + ((Number)listStr(lst.get(i))).doubleValue();
+                                    ^
+/tmp/TestMochiToJavacartesian-product-of-two-or-more-lists-31003686636/001/CartesianProductOfTwoOrMoreLists3.java:52: error: incompatible types: List<Integer> cannot be converted to List<List<Integer>>
+        for (List<Integer> x : (List<List<Integer>>)a.get(0)) {
+                                                         ^
+/tmp/TestMochiToJavacartesian-product-of-two-or-more-lists-31003686636/001/CartesianProductOfTwoOrMoreLists3.java:54: error: incompatible types: inference variable T has incompatible bounds
+                out.add(java.util.stream.Stream.concat(Arrays.asList(x).stream(), p.stream()).collect(java.util.stream.Collectors.toList()));
+                   ^
+    equality constraints: Integer
+    lower bounds: Object
+  where T is a type-variable:
+    T extends Object declared in method <T>toList()
+Note: Some messages have been simplified; recompile with -Xdiags:verbose to get full output
+5 errors
---FILE---
@@ -0,0 +1,84 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:53Z
+// cartesian-product-of-two-or-more-lists-3.mochi
+import java.util.*;
+
+public class CartesianProductOfTwoOrMoreLists3 {
+    static String listStr(List<Integer> xs) {
+        String s = "[";
+        int i = 0;
+        while (i < xs.size()) {
+            s = s + ((Number)String.valueOf(xs.get(i))).doubleValue();
+            if (i < xs.size() - 1) {
+                s = s + " ";
+            }
+            i = (int)(i + 1);
+        }
+        s = s + "]";
+        return s;
+    }
+    static String llStr(List<List<Integer>> lst) {
+        String s = "[";
+        int i = 0;
+        while (i < lst.size()) {
+            s = s + ((Number)listStr(lst.get(i))).doubleValue();
+            if (i < lst.size() - 1) {
+                s = s + " ";
+            }
+            i = (int)(i + 1);
+        }
+        s = s + "]";
+        return s;
+    }
+    static List<Integer> concat(List<Integer> a, List<Integer> b) {
+        List<Integer> out = Arrays.asList();
+        for (Integer v : a) {
+            out.add(v);
+        }
+        for (Integer v : b) {
+            out.add(v);
+        }
+        return out;
+    }
+    static List<List<Integer>> cartN(any lists) {
+        if (Objects.equals(lists, null)) {
+            return Arrays.asList();
+        }
+        List<List<Integer>> a = (List<List<Integer>>)lists;
+        if (Objects.equals(a.size(), 0)) {
+            return Arrays.asList(Arrays.asList());
+        }
+        List<List<Integer>> out = Arrays.asList();
+        List<List<Integer>> rest = cartN(((List)a).subList(1, a.size()));
+        for (List<Integer> x : (List<List<Integer>>)a.get(0)) {
+            for (List<Integer> p : rest) {
+                out.add(java.util.stream.Stream.concat(Arrays.asList(x).stream(), p.stream()).collect(java.util.stream.Collectors.toList()));
+            }
+        }
+        return out;
+    }
+    static void main() {
+        System.out.println(llStr(cartN(Arrays.asList(Arrays.asList(1, 2), Arrays.asList(3, 4)))));
+        System.out.println(llStr(cartN(Arrays.asList(Arrays.asList(3, 4), Arrays.asList(1, 2)))));
+        System.out.println(llStr(cartN(Arrays.asList(Arrays.asList(1, 2), Arrays.asList()))));
+        System.out.println(llStr(cartN(Arrays.asList(Arrays.asList(), Arrays.asList(1, 2)))));
+        System.out.println("");
+        System.out.println("[");
+        for (List<Integer> p : cartN(Arrays.asList(Arrays.asList(1776, 1789), Arrays.asList(7, 12), Arrays.asList(4, 14, 23), Arrays.asList(0, 1)))) {
+            System.out.println(" " + listStr(p));
+        }
+        System.out.println("]");
+        System.out.println(llStr(cartN(Arrays.asList(Arrays.asList(1, 2, 3), Arrays.asList(30), Arrays.asList(500, 100)))));
+        System.out.println(llStr(cartN(Arrays.asList(Arrays.asList(1, 2, 3), Arrays.asList(), Arrays.asList(500, 100)))));
+        System.out.println("");
+        System.out.println(llStr(cartN(null)));
+        System.out.println(llStr(cartN(Arrays.asList())));
+    }
+    static <T> List<T> append(List<T> list, T item) {
+        List<T> res = new ArrayList<>(list);
+        res.add(item);
+        return res;
+    }
+    public static void main(String[] args) {
+    main();
+    }
+}
---FILE---
@@ -1 +1,20 @@
-compile error: unsupported cast to List<List<Integer>>
\ No newline at end of file
+javac error: exit status 1
+/tmp/TestMochiToJavacartesian-product-of-two-or-more-lists-41555211713/001/CartesianProductOfTwoOrMoreLists4.java:39: error: cannot find symbol
+    static List<List<Integer>> cartN(any lists) {
+                                     ^
+  symbol:   class any
+  location: class CartesianProductOfTwoOrMoreLists4
+/tmp/TestMochiToJavacartesian-product-of-two-or-more-lists-41555211713/001/CartesianProductOfTwoOrMoreLists4.java:10: error: incompatible types: String cannot be converted to Number
+            s = s + ((Number)String.valueOf(xs.get(i))).doubleValue();
+                                           ^
+/tmp/TestMochiToJavacartesian-product-of-two-or-more-lists-41555211713/001/CartesianProductOfTwoOrMoreLists4.java:23: error: incompatible types: String cannot be converted to Number
+            s = s + ((Number)listStr(lst.get(i))).doubleValue();
+                                    ^
+/tmp/TestMochiToJavacartesian-product-of-two-or-more-lists-41555211713/001/CartesianProductOfTwoOrMoreLists4.java:51: error: incompatible types: List<Integer> cannot be converted to List<List<Integer>>
+            for (List<Integer> x : (List<List<Integer>>)a.get(last)) {
+                                                             ^
+/tmp/TestMochiToJavacartesian-product-of-two-or-more-lists-41555211713/001/CartesianProductOfTwoOrMoreLists4.java:53: error: incompatible types: List<Integer> cannot be converted to Integer
+                row.add(x);
+                        ^
+Note: Some messages have been simplified; recompile with -Xdiags:verbose to get full output
+5 errors
---FILE---
@@ -0,0 +1,84 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:54Z
+// cartesian-product-of-two-or-more-lists-4.mochi
+import java.util.*;
+
+public class CartesianProductOfTwoOrMoreLists4 {
+    static String listStr(List<Integer> xs) {
+        String s = "[";
+        int i = 0;
+        while (i < xs.size()) {
+            s = s + ((Number)String.valueOf(xs.get(i))).doubleValue();
+            if (i < xs.size() - 1) {
+                s = s + " ";
+            }
+            i = (int)(i + 1);
+        }
+        s = s + "]";
+        return s;
+    }
+    static String llStr(List<List<Integer>> lst) {
+        String s = "[";
+        int i = 0;
+        while (i < lst.size()) {
+            s = s + ((Number)listStr(lst.get(i))).doubleValue();
+            if (i < lst.size() - 1) {
+                s = s + " ";
+            }
+            i = (int)(i + 1);
+        }
+        s = s + "]";
+        return s;
+    }
+    static List<Integer> copy(List<Integer> xs) {
+        List<Integer> out = Arrays.asList();
+        for (Integer v : xs) {
+            out.add(v);
+        }
+        return out;
+    }
+    static List<List<Integer>> cartN(any lists) {
+        if (Objects.equals(lists, null)) {
+            return Arrays.asList();
+        }
+        List<List<Integer>> a = (List<List<Integer>>)lists;
+        if (Objects.equals(a.size(), 0)) {
+            return Arrays.asList(Arrays.asList());
+        }
+        List<List<Integer>> out = Arrays.asList();
+        int last = a.size() - 1;
+        List<List<Integer>> left = cartN(((List)a).subList(0, last));
+        for (List<Integer> p : left) {
+            for (List<Integer> x : (List<List<Integer>>)a.get(last)) {
+                List<Integer> row = copy(p);
+                row.add(x);
+                out.add(row);
+            }
+        }
+        return out;
+    }
+    static void main() {
+        System.out.println(llStr(cartN(Arrays.asList(Arrays.asList(1, 2), Arrays.asList(3, 4)))));
+        System.out.println(llStr(cartN(Arrays.asList(Arrays.asList(3, 4), Arrays.asList(1, 2)))));
+        System.out.println(llStr(cartN(Arrays.asList(Arrays.asList(1, 2), Arrays.asList()))));
+        System.out.println(llStr(cartN(Arrays.asList(Arrays.asList(), Arrays.asList(1, 2)))));
+        System.out.println("");
+        System.out.println("[");
+        for (List<Integer> p : cartN(Arrays.asList(Arrays.asList(1776, 1789), Arrays.asList(7, 12), Arrays.asList(4, 14, 23), Arrays.asList(0, 1)))) {
+            System.out.println(" " + listStr(p));
+        }
+        System.out.println("]");
+        System.out.println(llStr(cartN(Arrays.asList(Arrays.asList(1, 2, 3), Arrays.asList(30), Arrays.asList(500, 100)))));
+        System.out.println(llStr(cartN(Arrays.asList(Arrays.asList(1, 2, 3), Arrays.asList(), Arrays.asList(500, 100)))));
+        System.out.println("");
+        System.out.println(llStr(cartN(null)));
+        System.out.println(llStr(cartN(Arrays.asList())));
+    }
+    static <T> List<T> append(List<T> list, T item) {
+        List<T> res = new ArrayList<>(list);
+        res.add(item);
+        return res;
+    }
+    public static void main(String[] args) {
+    main();
+    }
+}
---FILE---
@@ -0,0 +1,101 @@
+javac error: exit status 1
+/tmp/TestMochiToJavacase-sensitivity-of-identifiers3853636154/001/CaseSensitivityOfIdentifiers.java:10: error: incompatible types: Object is not a functional interface
+        Object packageSees = (d1, d2, d3) -> {
+                             ^
+/tmp/TestMochiToJavacase-sensitivity-of-identifiers3853636154/001/CaseSensitivityOfIdentifiers.java:12: error: cannot find symbol
+            return new PkgDogDogPkgDOG(true, true, true);
+                       ^
+  symbol:   class PkgDogDogPkgDOG
+  location: class CaseSensitivityOfIdentifiers
+/tmp/TestMochiToJavacase-sensitivity-of-identifiers3853636154/001/CaseSensitivityOfIdentifiers.java:14: error: cannot find symbol
+        Object d = packageSees(pkg_dog, Dog, pkg_DOG);
+                   ^
+  symbol:   method packageSees(String,String,String)
+  location: class CaseSensitivityOfIdentifiers
+/tmp/TestMochiToJavacase-sensitivity-of-identifiers3853636154/001/CaseSensitivityOfIdentifiers.java:15: error: cannot find symbol
+        System.out.println("There are " + String.valueOf(d.size()) + " dogs.\n");
+                                                          ^
+  symbol:   method size()
+  location: variable d of type Object
+/tmp/TestMochiToJavacase-sensitivity-of-identifiers3853636154/001/CaseSensitivityOfIdentifiers.java:17: error: cannot find symbol
+        d = packageSees(pkg_dog, Dog, pkg_DOG);
+            ^
+  symbol:   method packageSees(String,String,String)
+  location: class CaseSensitivityOfIdentifiers
+/tmp/TestMochiToJavacase-sensitivity-of-identifiers3853636154/001/CaseSensitivityOfIdentifiers.java:19: error: incompatible types: String cannot be converted to CAP#1
+        ((Map<?,?>)d).put("dog", true);
+                          ^
+  where CAP#1 is a fresh type-variable:
+    CAP#1 extends Object from capture of ?
+/tmp/TestMochiToJavacase-sensitivity-of-identifiers3853636154/001/CaseSensitivityOfIdentifiers.java:20: error: incompatible types: String cannot be converted to CAP#1
+        ((Map<?,?>)d).put("Dog", true);
+                          ^
+  where CAP#1 is a fresh type-variable:
+    CAP#1 extends Object from capture of ?
+/tmp/TestMochiToJavacase-sensitivity-of-identifiers3853636154/001/CaseSensitivityOfIdentifiers.java:21: error: incompatible types: String cannot be converted to CAP#1
+        ((Map<?,?>)d).put("pkg_DOG", true);
+                          ^
+  where CAP#1 is a fresh type-variable:
+    CAP#1 extends Object from capture of ?
+/tmp/TestMochiToJavacase-sensitivity-of-identifiers3853636154/001/CaseSensitivityOfIdentifiers.java:22: error: cannot find symbol
+        System.out.println("There are " + String.valueOf(d.size()) + " dogs.\n");
+                                                          ^
+  symbol:   method size()
+  location: variable d of type Object
+/tmp/TestMochiToJavacase-sensitivity-of-identifiers3853636154/001/CaseSensitivityOfIdentifiers.java:24: error: cannot find symbol
+        d = packageSees(pkg_dog, Dog, pkg_DOG);
+            ^
+  symbol:   method packageSees(String,String,String)
+  location: class CaseSensitivityOfIdentifiers
+/tmp/TestMochiToJavacase-sensitivity-of-identifiers3853636154/001/CaseSensitivityOfIdentifiers.java:26: error: incompatible types: String cannot be converted to CAP#1
+        ((Map<?,?>)d).put("dog", true);
+                          ^
+  where CAP#1 is a fresh type-variable:
+    CAP#1 extends Object from capture of ?
+/tmp/TestMochiToJavacase-sensitivity-of-identifiers3853636154/001/CaseSensitivityOfIdentifiers.java:27: error: incompatible types: String cannot be converted to CAP#1
+        ((Map<?,?>)d).put("Dog", true);
+                          ^
+  where CAP#1 is a fresh type-variable:
+    CAP#1 extends Object from capture of ?
+/tmp/TestMochiToJavacase-sensitivity-of-identifiers3853636154/001/CaseSensitivityOfIdentifiers.java:28: error: incompatible types: String cannot be converted to CAP#1
+        ((Map<?,?>)d).put("pkg_DOG", true);
+                          ^
+  where CAP#1 is a fresh type-variable:
+    CAP#1 extends Object from capture of ?
+/tmp/TestMochiToJavacase-sensitivity-of-identifiers3853636154/001/CaseSensitivityOfIdentifiers.java:29: error: cannot find symbol
+        System.out.println("There are " + String.valueOf(d.size()) + " dogs.\n");
+                                                          ^
+  symbol:   method size()
+  location: variable d of type Object
+/tmp/TestMochiToJavacase-sensitivity-of-identifiers3853636154/001/CaseSensitivityOfIdentifiers.java:31: error: cannot find symbol
+        d = packageSees(pkg_dog, Dog, pkg_DOG);
+            ^
+  symbol:   method packageSees(String,String,String)
+  location: class CaseSensitivityOfIdentifiers
+/tmp/TestMochiToJavacase-sensitivity-of-identifiers3853636154/001/CaseSensitivityOfIdentifiers.java:33: error: incompatible types: String cannot be converted to CAP#1
+        ((Map<?,?>)d).put("dog", true);
+                          ^
+  where CAP#1 is a fresh type-variable:
+    CAP#1 extends Object from capture of ?
+/tmp/TestMochiToJavacase-sensitivity-of-identifiers3853636154/001/CaseSensitivityOfIdentifiers.java:34: error: incompatible types: String cannot be converted to CAP#1
+        ((Map<?,?>)d).put("Dog", true);
+                          ^
+  where CAP#1 is a fresh type-variable:
+    CAP#1 extends Object from capture of ?
+/tmp/TestMochiToJavacase-sensitivity-of-identifiers3853636154/001/CaseSensitivityOfIdentifiers.java:35: error: incompatible types: String cannot be converted to CAP#1
+        ((Map<?,?>)d).put("pkg_DOG", true);
+                          ^
+  where CAP#1 is a fresh type-variable:
+    CAP#1 extends Object from capture of ?
+/tmp/TestMochiToJavacase-sensitivity-of-identifiers3853636154/001/CaseSensitivityOfIdentifiers.java:36: error: incompatible types: String cannot be converted to CAP#1
+        ((Map<?,?>)d).put("DOG", true);
+                          ^
+  where CAP#1 is a fresh type-variable:
+    CAP#1 extends Object from capture of ?
+/tmp/TestMochiToJavacase-sensitivity-of-identifiers3853636154/001/CaseSensitivityOfIdentifiers.java:37: error: cannot find symbol
+        System.out.println("There are " + String.valueOf(d.size()) + " dogs.");
+                                                          ^
+  symbol:   method size()
+  location: variable d of type Object
+Note: Some messages have been simplified; recompile with -Xdiags:verbose to get full output
+20 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:54Z
 // case-sensitivity-of-identifiers.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,61 @@
+javac error: exit status 1
+/tmp/TestMochiToJavacasting-out-nines753715179/001/CastingOutNines.java:86: error: incompatible types: BaseBeginEndKaprekar cannot be converted to List<BaseBeginEndKaprekar>
+        List<BaseBeginEndKaprekar> tc = testCases.get(idx);
+                                                     ^
+/tmp/TestMochiToJavacasting-out-nines753715179/001/CastingOutNines.java:87: error: incompatible types: String cannot be converted to Number
+        System.out.println(((Number)((Number)((Number)((Number)((Number)"\nTest case base = " + ((Number)String.valueOf(tc.get("base"))).doubleValue()).doubleValue() + ", begin = ").doubleValue() + ((Number)tc.get("begin")).doubleValue()).doubleValue() + ", end = ").doubleValue() + ((Number)tc.get("end")).doubleValue()).doubleValue() + ":");
+                                                                        ^
+/tmp/TestMochiToJavacasting-out-nines753715179/001/CastingOutNines.java:87: error: incompatible types: String cannot be converted to int
+        System.out.println(((Number)((Number)((Number)((Number)((Number)"\nTest case base = " + ((Number)String.valueOf(tc.get("base"))).doubleValue()).doubleValue() + ", begin = ").doubleValue() + ((Number)tc.get("begin")).doubleValue()).doubleValue() + ", end = ").doubleValue() + ((Number)tc.get("end")).doubleValue()).doubleValue() + ":");
+                                                                                                                               ^
+/tmp/TestMochiToJavacasting-out-nines753715179/001/CastingOutNines.java:87: error: cannot find symbol
+        System.out.println(((Number)((Number)((Number)((Number)((Number)"\nTest case base = " + ((Number)String.valueOf(tc.get("base"))).doubleValue()).doubleValue() + ", begin = ").doubleValue() + ((Number)tc.get("begin")).doubleValue()).doubleValue() + ", end = ").doubleValue() + ((Number)tc.get("end")).doubleValue()).doubleValue() + ":");
+                                                                                                                                                                                     ^
+  symbol:   method doubleValue()
+  location: class String
+/tmp/TestMochiToJavacasting-out-nines753715179/001/CastingOutNines.java:87: error: incompatible types: String cannot be converted to int
+        System.out.println(((Number)((Number)((Number)((Number)((Number)"\nTest case base = " + ((Number)String.valueOf(tc.get("base"))).doubleValue()).doubleValue() + ", begin = ").doubleValue() + ((Number)tc.get("begin")).doubleValue()).doubleValue() + ", end = ").doubleValue() + ((Number)tc.get("end")).doubleValue()).doubleValue() + ":");
+                                                                                                                                                                                                                      ^
+/tmp/TestMochiToJavacasting-out-nines753715179/001/CastingOutNines.java:87: error: bad operand types for binary operator '+'
+        System.out.println(((Number)((Number)((Number)((Number)((Number)"\nTest case base = " + ((Number)String.valueOf(tc.get("base"))).doubleValue()).doubleValue() + ", begin = ").doubleValue() + ((Number)tc.get("begin")).doubleValue()).doubleValue() + ", end = ").doubleValue() + ((Number)tc.get("end")).doubleValue()).doubleValue() + ":");
+                                                                                                                                                                                                    ^
+  first type:  Number
+  second type: double
+/tmp/TestMochiToJavacasting-out-nines753715179/001/CastingOutNines.java:87: error: cannot find symbol
+        System.out.println(((Number)((Number)((Number)((Number)((Number)"\nTest case base = " + ((Number)String.valueOf(tc.get("base"))).doubleValue()).doubleValue() + ", begin = ").doubleValue() + ((Number)tc.get("begin")).doubleValue()).doubleValue() + ", end = ").doubleValue() + ((Number)tc.get("end")).doubleValue()).doubleValue() + ":");
+                                                                                                                                                                                                                                                                          ^
+  symbol:   method doubleValue()
+  location: class String
+/tmp/TestMochiToJavacasting-out-nines753715179/001/CastingOutNines.java:87: error: incompatible types: String cannot be converted to int
+        System.out.println(((Number)((Number)((Number)((Number)((Number)"\nTest case base = " + ((Number)String.valueOf(tc.get("base"))).doubleValue()).doubleValue() + ", begin = ").doubleValue() + ((Number)tc.get("begin")).doubleValue()).doubleValue() + ", end = ").doubleValue() + ((Number)tc.get("end")).doubleValue()).doubleValue() + ":");
+                                                                                                                                                                                                                                                                                                           ^
+/tmp/TestMochiToJavacasting-out-nines753715179/001/CastingOutNines.java:87: error: bad operand types for binary operator '+'
+        System.out.println(((Number)((Number)((Number)((Number)((Number)"\nTest case base = " + ((Number)String.valueOf(tc.get("base"))).doubleValue()).doubleValue() + ", begin = ").doubleValue() + ((Number)tc.get("begin")).doubleValue()).doubleValue() + ", end = ").doubleValue() + ((Number)tc.get("end")).doubleValue()).doubleValue() + ":");
+                                                                                                                                                                                                                                                                                         ^
+  first type:  Number
+  second type: double
+/tmp/TestMochiToJavacasting-out-nines753715179/001/CastingOutNines.java:88: error: incompatible types: String cannot be converted to int
+        List<String> s = subset(tc.get("base"), tc.get("begin"), tc.get("end"));
+                                       ^
+/tmp/TestMochiToJavacasting-out-nines753715179/001/CastingOutNines.java:88: error: incompatible types: String cannot be converted to int
+        List<String> s = subset(tc.get("base"), tc.get("begin"), tc.get("end"));
+                                                       ^
+/tmp/TestMochiToJavacasting-out-nines753715179/001/CastingOutNines.java:88: error: incompatible types: String cannot be converted to int
+        List<String> s = subset(tc.get("base"), tc.get("begin"), tc.get("end"));
+                                                                        ^
+/tmp/TestMochiToJavacasting-out-nines753715179/001/CastingOutNines.java:90: error: incompatible types: String cannot be converted to int
+        System.out.println("Kaprekar:" + ((Number)String.valueOf(tc.get("kaprekar"))).doubleValue());
+                                                                        ^
+/tmp/TestMochiToJavacasting-out-nines753715179/001/CastingOutNines.java:94: error: incompatible types: String cannot be converted to int
+        while (i < ((Number)tc.get("kaprekar").size()).doubleValue()) {
+                                   ^
+/tmp/TestMochiToJavacasting-out-nines753715179/001/CastingOutNines.java:95: error: incompatible types: String cannot be converted to int
+            List<BaseBeginEndKaprekar> k = ((Map<?,?>)((List)tc.get("kaprekar"))).get(i);
+                                                                    ^
+/tmp/TestMochiToJavacasting-out-nines753715179/001/CastingOutNines.java:95: error: incompatible types: CAP#1 cannot be converted to List<BaseBeginEndKaprekar>
+            List<BaseBeginEndKaprekar> k = ((Map<?,?>)((List)tc.get("kaprekar"))).get(i);
+                                                                                     ^
+  where CAP#1 is a fresh type-variable:
+    CAP#1 extends Object from capture of ?
+Note: Some messages have been simplified; recompile with -Xdiags:verbose to get full output
+16 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:55Z
 // casting-out-nines.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,9 @@
+javac error: exit status 1
+/tmp/TestMochiToJavacatalan-numbers-13535628042/001/CatalanNumbers1.java:17: error: incompatible types: int cannot be converted to String
+            res = (int)(Integer.parseInt((res / i)));
+                                              ^
+/tmp/TestMochiToJavacatalan-numbers-13535628042/001/CatalanNumbers1.java:22: error: incompatible types: int cannot be converted to String
+        return Integer.parseInt((binom(2 * n, n) / (n + 1)));
+                                                 ^
+Note: Some messages have been simplified; recompile with -Xdiags:verbose to get full output
+2 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:56Z
 // catalan-numbers-1.mochi
 public class CatalanNumbers1 {
     static int binom(int n, int k) {
---FILE---
@@ -0,0 +1,6 @@
+javac error: exit status 1
+/tmp/TestMochiToJavacatalan-numbers-22865833318/001/CatalanNumbers2.java:12: error: incompatible types: int cannot be converted to String
+        return Integer.parseInt((t5 / (n + 1)));
+                                    ^
+Note: Some messages have been simplified; recompile with -Xdiags:verbose to get full output
+1 error
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:56Z
 // catalan-numbers-2.mochi
 public class CatalanNumbers2 {
     static int catalanRec(int n) {
---FILE---
@@ -0,0 +1,8 @@
+type error: error[T015]: index must be an integer
+  --> /workspace/mochi/tests/rosetta/x/Mochi/catalan-numbers-pascals-triangle.mochi:19:4
+
+ 19 |   t[i+1] = t[i]
+    |    ^
+
+help:
+  Use an `int` value for indexing (e.g., `list[0]`).
\ No newline at end of file
---FILE---
@@ -0,0 +1,23 @@
+javac error: exit status 1
+/tmp/TestMochiToJavacatamorphism3011279078/001/Catamorphism.java:16: error: incompatible types: Integer cannot be converted to List<Integer>
+        List<Integer> r = xs.get(0);
+                                ^
+/tmp/TestMochiToJavacatamorphism3011279078/001/Catamorphism.java:19: error: cannot find symbol
+            r = f(r, xs.get(i));
+                ^
+  symbol:   method f(List<Integer>,Integer)
+  location: class Catamorphism
+/tmp/TestMochiToJavacatamorphism3011279078/001/Catamorphism.java:22: error: incompatible types: List<Integer> cannot be converted to int
+        return r;
+               ^
+/tmp/TestMochiToJavacatamorphism3011279078/001/Catamorphism.java:26: error: incompatible types: Object is not a functional interface
+    System.out.println(fold((a, b) -> add(a, b), n));
+                       ^
+/tmp/TestMochiToJavacatamorphism3011279078/001/Catamorphism.java:27: error: incompatible types: Object is not a functional interface
+    System.out.println(fold((a, b) -> sub(a, b), n));
+                       ^
+/tmp/TestMochiToJavacatamorphism3011279078/001/Catamorphism.java:28: error: incompatible types: Object is not a functional interface
+    System.out.println(fold((a, b) -> mul(a, b), n));
+                       ^
+Note: Some messages have been simplified; recompile with -Xdiags:verbose to get full output
+6 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:57Z
 // catamorphism.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,283 @@
+javac error: exit status 1
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:323: error: cannot find symbol
+    static List<any> cmcSubdiv(List<Point> points, List<List<Integer>> faces) {
+                ^
+  symbol:   class any
+  location: class CatmullClarkSubdivisionSurface
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:80: error: incompatible types: double cannot be converted to String
+        y = Double.parseDouble(String.valueOf((Integer.parseInt(y)))) / 10000.000000;
+                                                                ^
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:126: error: incompatible types: List<Integer> cannot be converted to List<List<Integer>>
+            List<List<Integer>> face = faces.get(i);
+                                                ^
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:129: error: incompatible types: List<Integer> cannot be converted to int
+                fp = sumPoint(fp, points.get(idx));
+                                             ^
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:141: error: incompatible types: List<Integer> cannot be converted to List<List<Integer>>
+            List<List<Integer>> min = tmp.get(0);
+                                             ^
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:145: error: incompatible types: List<Integer> cannot be converted to List<List<Integer>>
+                List<List<Integer>> e = tmp.get(j);
+                                               ^
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:152: error: incompatible types: List<List<Integer>> cannot be converted to List<Integer>
+            res.add(min);
+                    ^
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:169: error: incompatible types: List<Integer> cannot be converted to List<List<Integer>>
+            List<List<Integer>> face = faces.get(fnum);
+                                                ^
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:173: error: incompatible types: List<Integer> cannot be converted to List<List<Integer>>
+                List<List<Integer>> pn1 = face.get(pi);
+                                                  ^
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:176: error: incompatible types: List<Integer> cannot be converted to int
+                    pn2 = (int)(face.get(pi + 1));
+                               ^
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:179: error: incompatible types: List<Integer> cannot be converted to int
+                    pn2 = (int)(face.get(0));
+                               ^
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:181: error: bad operand types for binary operator '>'
+                if (pn1 > pn2) {
+                        ^
+  first type:  List<List<Integer>>
+  second type: int
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:183: error: incompatible types: int cannot be converted to List<List<Integer>>
+                    pn1 = pn2;
+                          ^
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:184: error: incompatible types: List<List<Integer>> cannot be converted to int
+                    pn2 = (int)(tmpn);
+                               ^
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:186: error: incompatible types: inference variable T has incompatible bounds
+                edges.add(Arrays.asList(pn1, pn2, fnum));
+                     ^
+    equality constraints: Integer
+    lower bounds: Integer,List<List<Integer>>
+  where T is a type-variable:
+    T extends Object declared in method <T>asList(T...)
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:195: error: incompatible types: List<Integer> cannot be converted to List<List<Integer>>
+            List<List<Integer>> e1 = edges.get(idx);
+                                              ^
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:197: error: incompatible types: List<Integer> cannot be converted to List<List<Integer>>
+                List<List<Integer>> e2 = edges.get(idx + 1);
+                                                  ^
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:199: error: incompatible types: inference variable T has incompatible bounds
+                    merged.add(Arrays.asList(e1.get(0), e1.get(1), e1.get(2), e2.get(2)));
+                          ^
+    equality constraints: Integer
+    lower bounds: List<Integer>
+  where T is a type-variable:
+    T extends Object declared in method <T>asList(T...)
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:204: error: incompatible types: inference variable T has incompatible bounds
+            merged.add(Arrays.asList(e1.get(0), e1.get(1), e1.get(2), -1));
+                  ^
+    equality constraints: Integer
+    lower bounds: Integer,List<Integer>
+  where T is a type-variable:
+    T extends Object declared in method <T>asList(T...)
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:209: error: incompatible types: Point cannot be converted to List<Point>
+            List<Point> p1 = points.get(me.get(0));
+                                       ^
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:210: error: incompatible types: Point cannot be converted to List<Point>
+            List<Point> p2 = points.get(me.get(1));
+                                       ^
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:211: error: incompatible types: List<Point> cannot be converted to Point
+            Point cp = centerPoint(p1, p2);
+                                   ^
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:220: error: incompatible types: Edge cannot be converted to List<Edge>
+            List<Edge> edge = edgesFaces.get(i);
+                                            ^
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:221: error: cannot find symbol
+            Object cp = edge.cp;
+                            ^
+  symbol:   variable cp
+  location: variable edge of type List<Edge>
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:222: error: cannot find symbol
+            List<Point> fp1 = facePoints.get(edge.fn1);
+                                                 ^
+  symbol:   variable fn1
+  location: variable edge of type List<Edge>
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:224: error: cannot find symbol
+            if (!Objects.equals(edge.fn2, 0 - 1)) {
+                                    ^
+  symbol:   variable fn2
+  location: variable edge of type List<Edge>
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:225: error: cannot find symbol
+                fp2 = facePoints.get(edge.fn2);
+                                         ^
+  symbol:   variable fn2
+  location: variable edge of type List<Edge>
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:227: error: incompatible types: List<Point> cannot be converted to Point
+            Point cfp = centerPoint(fp1, fp2);
+                                    ^
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:228: error: incompatible types: Object cannot be converted to Point
+            edgePoints.add(centerPoint(cp, cfp));
+                                       ^
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:243: error: incompatible types: Point cannot be converted to List<Point>
+            List<Point> fp = facePoints.get(fnum);
+                                           ^
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:244: error: incompatible types: List<Integer> cannot be converted to List<List<Integer>>
+            for (List<Integer> pn : (List<List<Integer>>)faces.get(fnum)) {
+                                                                  ^
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:245: error: incompatible types: List<Integer> cannot be converted to int
+                List<PointEx> tp = temp.get(pn);
+                                            ^
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:246: error: cannot find symbol
+                temp.set(pn, new PointEx(sumPoint(tp.p, fp), tp.n + 1));
+                                                               ^
+  symbol:   variable n
+  location: variable tp of type List<PointEx>
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:246: error: cannot find symbol
+                temp.set(pn, new PointEx(sumPoint(tp.p, fp), tp.n + 1));
+                                                    ^
+  symbol:   variable p
+  location: variable tp of type List<PointEx>
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:246: error: incompatible types: List<Integer> cannot be converted to int
+                temp.set(pn, new PointEx(sumPoint(tp.p, fp), tp.n + 1));
+                         ^
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:253: error: incompatible types: PointEx cannot be converted to List<PointEx>
+            List<PointEx> tp = temp.get(j);
+                                       ^
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:254: error: cannot find symbol
+            avg.add(divPoint(tp.p, Double.parseDouble(String.valueOf(tp.n))));
+                               ^
+  symbol:   variable p
+  location: variable tp of type List<PointEx>
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:254: error: cannot find symbol
+            avg.add(divPoint(tp.p, Double.parseDouble(String.valueOf(tp.n))));
+                                                                       ^
+  symbol:   variable n
+  location: variable tp of type List<PointEx>
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:271: error: incompatible types: PointEx cannot be converted to List<PointEx>
+                List<PointEx> tp = temp.get(pn);
+                                           ^
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:272: error: cannot find symbol
+                temp.set(pn, new PointEx(sumPoint(tp.p, cp), tp.n + 1));
+                                                               ^
+  symbol:   variable n
+  location: variable tp of type List<PointEx>
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:272: error: cannot find symbol
+                temp.set(pn, new PointEx(sumPoint(tp.p, cp), tp.n + 1));
+                                                    ^
+  symbol:   variable p
+  location: variable tp of type List<PointEx>
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:278: error: incompatible types: PointEx cannot be converted to List<PointEx>
+            List<PointEx> tp = temp.get(j);
+                                       ^
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:279: error: cannot find symbol
+            avg.add(divPoint(tp.p, Double.parseDouble(String.valueOf(tp.n))));
+                               ^
+  symbol:   variable p
+  location: variable tp of type List<PointEx>
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:279: error: cannot find symbol
+            avg.add(divPoint(tp.p, Double.parseDouble(String.valueOf(tp.n))));
+                                                                       ^
+  symbol:   variable n
+  location: variable tp of type List<PointEx>
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:293: error: incompatible types: List<Integer> cannot be converted to List<List<Integer>>
+            for (List<Integer> pn : (List<List<Integer>>)faces.get(fnum)) {
+                                                                  ^
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:294: error: incompatible types: List<Integer> cannot be converted to int
+                pf.set(pn, ((Number)pf.get(pn)).doubleValue() + 1);
+                                           ^
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:294: error: incompatible types: List<Integer> cannot be converted to int
+                pf.set(pn, ((Number)pf.get(pn)).doubleValue() + 1);
+                       ^
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:304: error: incompatible types: Integer cannot be converted to List
+            double n = Double.parseDouble(String.valueOf(((List)pf.get(i))));
+                                                                      ^
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:308: error: incompatible types: Point cannot be converted to List<Point>
+            List<Point> old = points.get(i);
+                                        ^
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:309: error: incompatible types: List<Point> cannot be converted to Point
+            Point p1 = mulPoint(old, m1);
+                                ^
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:341: error: incompatible types: Edge cannot be converted to List<Edge>
+            List<Edge> e = edgesFaces.get(idx);
+                                         ^
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:343: error: cannot find symbol
+            edgePointNums.put(key(e.pn1, e.pn2), nextPoint);
+                                   ^
+  symbol:   variable pn1
+  location: variable e of type List<Edge>
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:343: error: cannot find symbol
+            edgePointNums.put(key(e.pn1, e.pn2), nextPoint);
+                                          ^
+  symbol:   variable pn2
+  location: variable e of type List<Edge>
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:350: error: incompatible types: List<Integer> cannot be converted to List<List<Integer>>
+            List<List<Integer>> oldFace = faces.get(fnum);
+                                                   ^
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:352: error: incompatible types: List<Integer> cannot be converted to List<List<Integer>>
+                List<List<Integer>> a = oldFace.get(0);
+                                                   ^
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:353: error: incompatible types: List<Integer> cannot be converted to List<List<Integer>>
+                List<List<Integer>> b = oldFace.get(1);
+                                                   ^
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:354: error: incompatible types: List<Integer> cannot be converted to List<List<Integer>>
+                List<List<Integer>> c = oldFace.get(2);
+                                                   ^
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:355: error: incompatible types: List<Integer> cannot be converted to List<List<Integer>>
+                List<List<Integer>> d = oldFace.get(3);
+                                                   ^
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:356: error: incompatible types: Integer cannot be converted to List<Integer>
+                List<Integer> fpnum = facePointNums.get(fnum);
+                                                       ^
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:357: error: incompatible types: List<List<Integer>> cannot be converted to int
+                Map<String,Integer> ab = edgePointNums.get(key(a, b));
+                                                               ^
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:358: error: incompatible types: List<List<Integer>> cannot be converted to int
+                Map<String,Integer> da = edgePointNums.get(key(d, a));
+                                                               ^
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:359: error: incompatible types: List<List<Integer>> cannot be converted to int
+                Map<String,Integer> bc = edgePointNums.get(key(b, c));
+                                                               ^
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:360: error: incompatible types: List<List<Integer>> cannot be converted to int
+                Map<String,Integer> cd = edgePointNums.get(key(c, d));
+                                                               ^
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:361: error: incompatible types: inference variable T has incompatible bounds
+                newFaces.add(Arrays.asList(a, ab, fpnum, da));
+                        ^
+    equality constraints: Integer
+    lower bounds: List<Integer>,Map<String,Integer>,List<List<Integer>>
+  where T is a type-variable:
+    T extends Object declared in method <T>asList(T...)
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:362: error: incompatible types: inference variable T has incompatible bounds
+                newFaces.add(Arrays.asList(b, bc, fpnum, ab));
+                        ^
+    equality constraints: Integer
+    lower bounds: List<Integer>,Map<String,Integer>,List<List<Integer>>
+  where T is a type-variable:
+    T extends Object declared in method <T>asList(T...)
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:363: error: incompatible types: inference variable T has incompatible bounds
+                newFaces.add(Arrays.asList(c, cd, fpnum, bc));
+                        ^
+    equality constraints: Integer
+    lower bounds: List<Integer>,Map<String,Integer>,List<List<Integer>>
+  where T is a type-variable:
+    T extends Object declared in method <T>asList(T...)
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:364: error: incompatible types: inference variable T has incompatible bounds
+                newFaces.add(Arrays.asList(d, da, fpnum, cd));
+                        ^
+    equality constraints: Integer
+    lower bounds: List<Integer>,Map<String,Integer>,List<List<Integer>>
+  where T is a type-variable:
+    T extends Object declared in method <T>asList(T...)
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:377: error: incompatible types: String cannot be converted to Number
+        int s = "[" + ((Number)fmt2(f.get(0))).doubleValue();
+                                   ^
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:380: error: incompatible types: String cannot be converted to Number
+            s = (int)(s + " " + ((Number)fmt2(f.get(i))).doubleValue());
+                                             ^
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:383: error: incompatible types: String cannot be converted to int
+        s = (int)(s + "]");
+                 ^
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:384: error: incompatible types: int cannot be converted to String
+        return s;
+               ^
+/tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java:393: error: cannot find symbol
+            List<any> res = cmcSubdiv(outputPoints, outputFaces);
+                 ^
+  symbol:   class any
+  location: class CatmullClarkSubdivisionSurface
+Note: /tmp/TestMochiToJavacatmull-clark-subdivision-surface1170581468/001/CatmullClarkSubdivisionSurface.java uses unchecked or unsafe operations.
+Note: Recompile with -Xlint:unchecked for details.
+Note: Some messages have been simplified; recompile with -Xdiags:verbose to get full output
+72 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:58Z
 // catmull-clark-subdivision-surface.mochi
 import java.util.*;
 
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:59Z
 // chaocipher.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,29 @@
+javac error: exit status 1
+/tmp/TestMochiToJavachaos-game3648022889/001/ChaosGame.java:17: error: incompatible types: double cannot be converted to String
+    int height = Integer.parseInt((Double.parseDouble(String.valueOf(width)) * 0.866025));
+                                                                             ^
+/tmp/TestMochiToJavachaos-game3648022889/001/ChaosGame.java:32: error: incompatible types: int cannot be converted to String
+    List<List<Integer>> vertices = Arrays.asList(Arrays.asList(0, height - 1), Arrays.asList(width - 1, height - 1), Arrays.asList(Integer.parseInt((width / 2)), 0));
+                                                                                                                                                           ^
+/tmp/TestMochiToJavachaos-game3648022889/001/ChaosGame.java:33: error: incompatible types: int cannot be converted to String
+    int px = Integer.parseInt((width / 2));
+                                     ^
+/tmp/TestMochiToJavachaos-game3648022889/001/ChaosGame.java:34: error: incompatible types: int cannot be converted to String
+    int py = Integer.parseInt((height / 2));
+                                      ^
+/tmp/TestMochiToJavachaos-game3648022889/001/ChaosGame.java:39: error: incompatible types: Integer cannot be converted to List
+        int idx = Integer.parseInt(((List)r.get(1)));
+                                               ^
+/tmp/TestMochiToJavachaos-game3648022889/001/ChaosGame.java:40: error: incompatible types: List<Integer> cannot be converted to List<List<Integer>>
+        List<List<Integer>> v = vertices.get(idx);
+                                            ^
+/tmp/TestMochiToJavachaos-game3648022889/001/ChaosGame.java:41: error: incompatible types: double cannot be converted to String
+        px = (int)(Integer.parseInt((((Number)(px + ((Number)v.get(0)).doubleValue())).doubleValue() / 2)));
+                                                                                                     ^
+/tmp/TestMochiToJavachaos-game3648022889/001/ChaosGame.java:42: error: incompatible types: double cannot be converted to String
+        py = (int)(Integer.parseInt((((Number)(py + ((Number)v.get(1)).doubleValue())).doubleValue() / 2)));
+                                                                                                     ^
+Note: /tmp/TestMochiToJavachaos-game3648022889/001/ChaosGame.java uses unchecked or unsafe operations.
+Note: Recompile with -Xlint:unchecked for details.
+Note: Some messages have been simplified; recompile with -Xdiags:verbose to get full output
+8 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:32:59Z
 // chaos-game.mochi
 import java.util.*;
 
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:33:00Z
 // character-codes-1.mochi
 import java.util.*;
 
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:33:00Z
 // character-codes-2.mochi
 import java.util.*;
 
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:33:01Z
 // character-codes-3.mochi
 import java.util.*;
 
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:33:02Z
 // character-codes-4.mochi
 public class CharacterCodes4 {
     static String chr(int n) {
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:33:02Z
 // character-codes-5.mochi
 public class CharacterCodes5 {
     static String chr(int n) {
---FILE---
@@ -0,0 +1,49 @@
+javac error: exit status 1
+/tmp/TestMochiToJavachat-server1658506088/001/ChatServer.java:17: error: incompatible types: Object is not a functional interface
+        Object broadcast = msg -> {
+                           ^
+/tmp/TestMochiToJavachat-server1658506088/001/ChatServer.java:20: error: incompatible types: Object is not a functional interface
+        Object add = name -> {
+                     ^
+/tmp/TestMochiToJavachat-server1658506088/001/ChatServer.java:24: error: incompatible types: Object is not a functional interface
+        Object send = (name, msg) -> {
+                      ^
+/tmp/TestMochiToJavachat-server1658506088/001/ChatServer.java:27: error: incompatible types: Object is not a functional interface
+        Object remove = name -> {
+                        ^
+/tmp/TestMochiToJavachat-server1658506088/001/ChatServer.java:31: error: cannot find symbol
+        add("Alice");
+        ^
+  symbol:   method add(String)
+  location: class ChatServer
+/tmp/TestMochiToJavachat-server1658506088/001/ChatServer.java:32: error: cannot find symbol
+        add("Bob");
+        ^
+  symbol:   method add(String)
+  location: class ChatServer
+/tmp/TestMochiToJavachat-server1658506088/001/ChatServer.java:33: error: cannot find symbol
+        send("Alice", "Hello Bob!");
+        ^
+  symbol:   method send(String,String)
+  location: class ChatServer
+/tmp/TestMochiToJavachat-server1658506088/001/ChatServer.java:34: error: cannot find symbol
+        send("Bob", "Hi Alice!");
+        ^
+  symbol:   method send(String,String)
+  location: class ChatServer
+/tmp/TestMochiToJavachat-server1658506088/001/ChatServer.java:35: error: cannot find symbol
+        remove("Bob");
+        ^
+  symbol:   method remove(String)
+  location: class ChatServer
+/tmp/TestMochiToJavachat-server1658506088/001/ChatServer.java:36: error: cannot find symbol
+        remove("Alice");
+        ^
+  symbol:   method remove(String)
+  location: class ChatServer
+/tmp/TestMochiToJavachat-server1658506088/001/ChatServer.java:37: error: cannot find symbol
+        broadcast("Server stopping!\n");
+        ^
+  symbol:   method broadcast(String)
+  location: class ChatServer
+11 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:33:03Z
 // chat-server.mochi
 import java.util.*;
 
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:33:04Z
 // check-that-file-exists.mochi
 import java.util.*;
 
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:33:05Z
 // checkpoint-synchronization-1.mochi
 import java.util.*;
 
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:33:05Z
 // checkpoint-synchronization-2.mochi
 import java.util.*;
 
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:33:06Z
 // checkpoint-synchronization-3.mochi
 import java.util.*;
 
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:33:06Z
 // checkpoint-synchronization-4.mochi
 public class CheckpointSynchronization4 {
     public static void main(String[] args) {
---FILE---
@@ -0,0 +1,12 @@
+javac error: exit status 1
+/tmp/TestMochiToJavachernicks-carmichael-numbers1373781846/001/ChernicksCarmichaelNumbers.java:57: error: bad operand types for binary operator '*'
+            int prod = ((Number)((Number)a.get(i)).doubleValue() * m).doubleValue() + carry;
+                                                                 ^
+  first type:  Number
+  second type: int
+/tmp/TestMochiToJavachernicks-carmichael-numbers1373781846/001/ChernicksCarmichaelNumbers.java:72: error: incompatible types: String cannot be converted to Number
+            s = s + ((Number)String.valueOf(a.get(i))).doubleValue();
+                                           ^
+Note: /tmp/TestMochiToJavachernicks-carmichael-numbers1373781846/001/ChernicksCarmichaelNumbers.java uses unchecked or unsafe operations.
+Note: Recompile with -Xlint:unchecked for details.
+2 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:33:07Z
 // chernicks-carmichael-numbers.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,13 @@
+javac error: exit status 1
+/tmp/TestMochiToJavacheryls-birthday2593317129/001/CherylsBirthday.java:50: error: incompatible types: String cannot be converted to Number
+        return ((Number)((Number)months.get(b.month)).doubleValue() + " ").doubleValue() + String.valueOf(b.day);
+                                           ^
+/tmp/TestMochiToJavacheryls-birthday2593317129/001/CherylsBirthday.java:50: error: cannot find symbol
+        return ((Number)((Number)months.get(b.month)).doubleValue() + " ").doubleValue() + String.valueOf(b.day);
+                                                                          ^
+  symbol:   method doubleValue()
+  location: class String
+/tmp/TestMochiToJavacheryls-birthday2593317129/001/CherylsBirthday.java:84: error: incompatible types: String cannot be converted to Number
+        System.out.println("Cheryl's birthday is " + ((Number)bstr(filtered4.get(0))).doubleValue());
+                                                                  ^
+3 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:33:08Z
 // cheryls-birthday.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,53 @@
+javac error: exit status 1
+/tmp/TestMochiToJavachinese-remainder-theorem3772263613/001/ChineseRemainderTheorem.java:14: error: incompatible types: Integer cannot be converted to List<Integer>
+        List<Integer> g = res.get(0);
+                                 ^
+/tmp/TestMochiToJavachinese-remainder-theorem3772263613/001/ChineseRemainderTheorem.java:15: error: incompatible types: Integer cannot be converted to List<Integer>
+        List<Integer> x1 = res.get(1);
+                                  ^
+/tmp/TestMochiToJavachinese-remainder-theorem3772263613/001/ChineseRemainderTheorem.java:16: error: incompatible types: Integer cannot be converted to List<Integer>
+        List<Integer> y1 = res.get(2);
+                                  ^
+/tmp/TestMochiToJavachinese-remainder-theorem3772263613/001/ChineseRemainderTheorem.java:17: error: bad operand types for binary operator '*'
+        return Arrays.asList(g, y1 - (b / a) * x1, x1);
+                                             ^
+  first type:  int
+  second type: List<Integer>
+/tmp/TestMochiToJavachinese-remainder-theorem3772263613/001/ChineseRemainderTheorem.java:24: error: incompatible types: Integer cannot be converted to List<Integer>
+        List<Integer> x = r.get(1);
+                               ^
+/tmp/TestMochiToJavachinese-remainder-theorem3772263613/001/ChineseRemainderTheorem.java:25: error: bad operand types for binary operator '<'
+        if (x < 0) {
+              ^
+  first type:  List<Integer>
+  second type: int
+/tmp/TestMochiToJavachinese-remainder-theorem3772263613/001/ChineseRemainderTheorem.java:26: error: bad operand types for binary operator '+'
+            return x + m;
+                     ^
+  first type:  List<Integer>
+  second type: int
+/tmp/TestMochiToJavachinese-remainder-theorem3772263613/001/ChineseRemainderTheorem.java:28: error: incompatible types: List<Integer> cannot be converted to int
+        return x;
+               ^
+/tmp/TestMochiToJavachinese-remainder-theorem3772263613/001/ChineseRemainderTheorem.java:40: error: incompatible types: Integer cannot be converted to List<Integer>
+            List<Integer> ni = n.get(i);
+                                    ^
+/tmp/TestMochiToJavachinese-remainder-theorem3772263613/001/ChineseRemainderTheorem.java:41: error: incompatible types: Integer cannot be converted to List<Integer>
+            List<Integer> ai = a.get(i);
+                                    ^
+/tmp/TestMochiToJavachinese-remainder-theorem3772263613/001/ChineseRemainderTheorem.java:42: error: bad operand types for binary operator '/'
+            double p = prod / ni;
+                            ^
+  first type:  int
+  second type: List<Integer>
+/tmp/TestMochiToJavachinese-remainder-theorem3772263613/001/ChineseRemainderTheorem.java:43: error: bad operand types for binary operator '%'
+            int inv = modInv(p % ni, ni);
+                               ^
+  first type:  double
+  second type: List<Integer>
+/tmp/TestMochiToJavachinese-remainder-theorem3772263613/001/ChineseRemainderTheorem.java:44: error: bad operand types for binary operator '*'
+            x = (int)(x + ai * inv * p);
+                             ^
+  first type:  List<Integer>
+  second type: int
+13 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:33:08Z
 // chinese-remainder-theorem.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,18 @@
+javac error: exit status 1
+/tmp/TestMochiToJavachinese-zodiac3967852928/001/ChineseZodiac.java:35: error: incompatible types: String cannot be converted to Number
+        int sb = ((Number)sc.get(stem)).doubleValue() + ((Number)bc.get(branch)).doubleValue();
+                                ^
+/tmp/TestMochiToJavachinese-zodiac3967852928/001/ChineseZodiac.java:35: error: incompatible types: String cannot be converted to Number
+        int sb = ((Number)sc.get(stem)).doubleValue() + ((Number)bc.get(branch)).doubleValue();
+                                                                       ^
+/tmp/TestMochiToJavachinese-zodiac3967852928/001/ChineseZodiac.java:36: error: incompatible types: int cannot be converted to String
+        return new Info(String.valueOf(((List)animal.get(branch))), String.valueOf(((List)yinYang.get(stem % 2))), String.valueOf(((List)element.get(Integer.parseInt((stem / 2))))), sb, y % 60 + 1);
+                                                                                                                                                                            ^
+/tmp/TestMochiToJavachinese-zodiac3967852928/001/ChineseZodiac.java:36: error: incompatible types: String cannot be converted to List
+        return new Info(String.valueOf(((List)animal.get(branch))), String.valueOf(((List)yinYang.get(stem % 2))), String.valueOf(((List)element.get(Integer.parseInt((stem / 2))))), sb, y % 60 + 1);
+                                                                                                     ^
+/tmp/TestMochiToJavachinese-zodiac3967852928/001/ChineseZodiac.java:36: error: incompatible types: String cannot be converted to List
+        return new Info(String.valueOf(((List)animal.get(branch))), String.valueOf(((List)yinYang.get(stem % 2))), String.valueOf(((List)element.get(Integer.parseInt((stem / 2))))), sb, y % 60 + 1);
+                                                        ^
+Note: Some messages have been simplified; recompile with -Xdiags:verbose to get full output
+5 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:33:09Z
 // chinese-zodiac.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,102 @@
+javac error: exit status 1
+/tmp/TestMochiToJavacholesky-decomposition-13935201937/001/CholeskyDecomposition1.java:15: error: cannot find symbol
+    static Map<String,any> makeSym(int order, List<? extends Number> elements) {
+                      ^
+  symbol:   class any
+  location: class CholeskyDecomposition1
+/tmp/TestMochiToJavacholesky-decomposition-13935201937/001/CholeskyDecomposition1.java:18: error: cannot find symbol
+    static List<List<Double>> unpackSym(Map<String,any> m) {
+                                                   ^
+  symbol:   class any
+  location: class CholeskyDecomposition1
+/tmp/TestMochiToJavacholesky-decomposition-13935201937/001/CholeskyDecomposition1.java:66: error: cannot find symbol
+    static void printSym(Map<String,any> m) {
+                                    ^
+  symbol:   class any
+  location: class CholeskyDecomposition1
+/tmp/TestMochiToJavacholesky-decomposition-13935201937/001/CholeskyDecomposition1.java:69: error: cannot find symbol
+    static void printLower(Map<String,any> m) {
+                                      ^
+  symbol:   class any
+  location: class CholeskyDecomposition1
+/tmp/TestMochiToJavacholesky-decomposition-13935201937/001/CholeskyDecomposition1.java:92: error: cannot find symbol
+    static Map<String,any> choleskyLower(Map<String,any> a) {
+                                                    ^
+  symbol:   class any
+  location: class CholeskyDecomposition1
+/tmp/TestMochiToJavacholesky-decomposition-13935201937/001/CholeskyDecomposition1.java:92: error: cannot find symbol
+    static Map<String,any> choleskyLower(Map<String,any> a) {
+                      ^
+  symbol:   class any
+  location: class CholeskyDecomposition1
+/tmp/TestMochiToJavacholesky-decomposition-13935201937/001/CholeskyDecomposition1.java:134: error: cannot find symbol
+    static void demo(Map<String,any> a) {
+                                ^
+  symbol:   class any
+  location: class CholeskyDecomposition1
+/tmp/TestMochiToJavacholesky-decomposition-13935201937/001/CholeskyDecomposition1.java:16: error: cannot find symbol
+        return new OrderEle(order, elements);
+                   ^
+  symbol:   class OrderEle
+  location: class CholeskyDecomposition1
+/tmp/TestMochiToJavacholesky-decomposition-13935201937/001/CholeskyDecomposition1.java:19: error: cannot find symbol
+        Map<String,any> n = m.get("order");
+                   ^
+  symbol:   class any
+  location: class CholeskyDecomposition1
+/tmp/TestMochiToJavacholesky-decomposition-13935201937/001/CholeskyDecomposition1.java:20: error: cannot find symbol
+        Map<String,any> ele = m.get("ele");
+                   ^
+  symbol:   class any
+  location: class CholeskyDecomposition1
+/tmp/TestMochiToJavacholesky-decomposition-13935201937/001/CholeskyDecomposition1.java:56: error: incompatible types: String cannot be converted to Number
+                line = line + ((Number)String.valueOf(((List)m.get(i)).get(j))).doubleValue();
+                                                     ^
+/tmp/TestMochiToJavacholesky-decomposition-13935201937/001/CholeskyDecomposition1.java:57: error: bad operand types for binary operator '-'
+                if (j < ((Number)((Number)m.get(i).size()).doubleValue() - 1).doubleValue()) {
+                                                                         ^
+  first type:  Number
+  second type: int
+/tmp/TestMochiToJavacholesky-decomposition-13935201937/001/CholeskyDecomposition1.java:70: error: cannot find symbol
+        Map<String,any> n = m.get("order");
+                   ^
+  symbol:   class any
+  location: class CholeskyDecomposition1
+/tmp/TestMochiToJavacholesky-decomposition-13935201937/001/CholeskyDecomposition1.java:71: error: cannot find symbol
+        Map<String,any> ele = m.get("ele");
+                   ^
+  symbol:   class any
+  location: class CholeskyDecomposition1
+/tmp/TestMochiToJavacholesky-decomposition-13935201937/001/CholeskyDecomposition1.java:93: error: cannot find symbol
+        Map<String,any> n = a.get("order");
+                   ^
+  symbol:   class any
+  location: class CholeskyDecomposition1
+/tmp/TestMochiToJavacholesky-decomposition-13935201937/001/CholeskyDecomposition1.java:94: error: cannot find symbol
+        Map<String,any> ae = a.get("ele");
+                   ^
+  symbol:   class any
+  location: class CholeskyDecomposition1
+/tmp/TestMochiToJavacholesky-decomposition-13935201937/001/CholeskyDecomposition1.java:107: error: cannot find symbol
+            Map<String,any> e = ae.get(i);
+                       ^
+  symbol:   class any
+  location: class CholeskyDecomposition1
+/tmp/TestMochiToJavacholesky-decomposition-13935201937/001/CholeskyDecomposition1.java:117: error: bad operand types for binary operator '*'
+                    le.set(j, ((Number)le.get(j)).doubleValue() + ((Number)d * ((Number)le.get(cx)).doubleValue()).doubleValue());
+                                                                             ^
+  first type:  Number
+  second type: double
+/tmp/TestMochiToJavacholesky-decomposition-13935201937/001/CholeskyDecomposition1.java:132: error: cannot find symbol
+        return new OrderEle(n, le);
+                   ^
+  symbol:   class OrderEle
+  location: class CholeskyDecomposition1
+/tmp/TestMochiToJavacholesky-decomposition-13935201937/001/CholeskyDecomposition1.java:138: error: cannot find symbol
+        Map<String,any> l = choleskyLower(a);
+                   ^
+  symbol:   class any
+  location: class CholeskyDecomposition1
+Note: /tmp/TestMochiToJavacholesky-decomposition-13935201937/001/CholeskyDecomposition1.java uses unchecked or unsafe operations.
+Note: Recompile with -Xlint:unchecked for details.
+20 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:33:10Z
 // cholesky-decomposition-1.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,27 @@
+javac error: exit status 1
+/tmp/TestMochiToJavacholesky-decomposition3095801576/001/CholeskyDecomposition.java:33: error: incompatible types: Object cannot be converted to List<List<Double>>
+                List<List<Double>> sum = ((List)a.get(i)).get(j);
+                                                             ^
+/tmp/TestMochiToJavacholesky-decomposition3095801576/001/CholeskyDecomposition.java:36: error: bad operand types for binary operator '*'
+                    sum = sum - ((Number)((Number)((List)l.get(i)).get(k)).doubleValue() * ((Number)((List)l.get(j)).get(k)).doubleValue()).doubleValue();
+                                                                                         ^
+  first type:  Number
+  second type: double
+/tmp/TestMochiToJavacholesky-decomposition3095801576/001/CholeskyDecomposition.java:40: error: incompatible types: List<List<Double>> cannot be converted to double
+                    ((List)l.get(i)).set(j, sqrtApprox(sum));
+                                                       ^
+/tmp/TestMochiToJavacholesky-decomposition3095801576/001/CholeskyDecomposition.java:43: error: bad operand types for binary operator '/'
+                    ((List)l.get(i)).set(j, sum / ((Number)((List)l.get(j)).get(j)).doubleValue());
+                                                ^
+  first type:  List<List<Double>>
+  second type: double
+/tmp/TestMochiToJavacholesky-decomposition3095801576/001/CholeskyDecomposition.java:57: error: incompatible types: String cannot be converted to Number
+                line = line + ((Number)String.valueOf(((List)m.get(i)).get(j))).doubleValue();
+                                                     ^
+/tmp/TestMochiToJavacholesky-decomposition3095801576/001/CholeskyDecomposition.java:58: error: bad operand types for binary operator '-'
+                if (j < ((Number)((Number)m.get(i).size()).doubleValue() - 1).doubleValue()) {
+                                                                         ^
+  first type:  Number
+  second type: int
+Note: Some messages have been simplified; recompile with -Xdiags:verbose to get full output
+6 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:33:11Z
 // cholesky-decomposition.mochi
 import java.util.*;
 
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:33:11Z
 // chowla-numbers.mochi
 public class ChowlaNumbers {
     public static void main(String[] args) {
---FILE---
@@ -0,0 +1,68 @@
+javac error: exit status 1
+/tmp/TestMochiToJavacircles-of-given-radius-through-two-points3840323616/001/CirclesOfGivenRadiusThroughTwoPoints.java:34: error: cannot find symbol
+    static List<any> circles(Point p1, Point p2, double r) {
+                ^
+  symbol:   class any
+  location: class CirclesOfGivenRadiusThroughTwoPoints
+/tmp/TestMochiToJavacircles-of-given-radius-through-two-points3840323616/001/CirclesOfGivenRadiusThroughTwoPoints.java:66: error: incompatible types: cannot infer type arguments for ArrayList<>
+    List<List<Point>> td = new ArrayList<>(Arrays.asList(Arrays.asList(new Point(0.123400, 0.987600), new Point(0.876500, 0.234500), 2.000000), Arrays.asList(new Point(0.000000, 2.000000), new Point(0.000000, 0.000000), 1.000000), Arrays.asList(new Point(0.123400, 0.987600), new Point(0.123400, 0.987600), 2.000000), Arrays.asList(new Point(0.123400, 0.987600), new Point(0.876500, 0.234500), 0.500000), Arrays.asList(new Point(0.123400, 0.987600), new Point(0.123400, 0.987600), 0.000000)));
+                                        ^
+    reason: inference variable T has incompatible bounds
+      equality constraints: Point
+      lower bounds: Double,Point
+  where T is a type-variable:
+    T extends Object declared in method <T>asList(T...)
+/tmp/TestMochiToJavacircles-of-given-radius-through-two-points3840323616/001/CirclesOfGivenRadiusThroughTwoPoints.java:68: error: incompatible types: Point cannot be converted to List<Point>
+        List<Point> p1 = tc.get(0);
+                               ^
+/tmp/TestMochiToJavacircles-of-given-radius-through-two-points3840323616/001/CirclesOfGivenRadiusThroughTwoPoints.java:69: error: incompatible types: Point cannot be converted to List<Point>
+        List<Point> p2 = tc.get(1);
+                               ^
+/tmp/TestMochiToJavacircles-of-given-radius-through-two-points3840323616/001/CirclesOfGivenRadiusThroughTwoPoints.java:70: error: incompatible types: Point cannot be converted to List<Point>
+        List<Point> r = tc.get(2);
+                              ^
+/tmp/TestMochiToJavacircles-of-given-radius-through-two-points3840323616/001/CirclesOfGivenRadiusThroughTwoPoints.java:71: error: cannot find symbol
+        System.out.println("p1:  {" + String.valueOf(p1.x) + " " + String.valueOf(p1.y) + "}");
+                                                       ^
+  symbol:   variable x
+  location: variable p1 of type List<Point>
+/tmp/TestMochiToJavacircles-of-given-radius-through-two-points3840323616/001/CirclesOfGivenRadiusThroughTwoPoints.java:71: error: cannot find symbol
+        System.out.println("p1:  {" + String.valueOf(p1.x) + " " + String.valueOf(p1.y) + "}");
+                                                                                    ^
+  symbol:   variable y
+  location: variable p1 of type List<Point>
+/tmp/TestMochiToJavacircles-of-given-radius-through-two-points3840323616/001/CirclesOfGivenRadiusThroughTwoPoints.java:72: error: cannot find symbol
+        System.out.println("p2:  {" + String.valueOf(p2.x) + " " + String.valueOf(p2.y) + "}");
+                                                       ^
+  symbol:   variable x
+  location: variable p2 of type List<Point>
+/tmp/TestMochiToJavacircles-of-given-radius-through-two-points3840323616/001/CirclesOfGivenRadiusThroughTwoPoints.java:72: error: cannot find symbol
+        System.out.println("p2:  {" + String.valueOf(p2.x) + " " + String.valueOf(p2.y) + "}");
+                                                                                    ^
+  symbol:   variable y
+  location: variable p2 of type List<Point>
+/tmp/TestMochiToJavacircles-of-given-radius-through-two-points3840323616/001/CirclesOfGivenRadiusThroughTwoPoints.java:74: error: cannot find symbol
+        List<any> res = circles(p1, p2, r);
+             ^
+  symbol:   class any
+  location: class CirclesOfGivenRadiusThroughTwoPoints
+/tmp/TestMochiToJavacircles-of-given-radius-through-two-points3840323616/001/CirclesOfGivenRadiusThroughTwoPoints.java:74: error: incompatible types: List<Point> cannot be converted to Point
+        List<any> res = circles(p1, p2, r);
+                                ^
+/tmp/TestMochiToJavacircles-of-given-radius-through-two-points3840323616/001/CirclesOfGivenRadiusThroughTwoPoints.java:75: error: cannot find symbol
+        List<any> c1 = res.get(0);
+             ^
+  symbol:   class any
+  location: class CirclesOfGivenRadiusThroughTwoPoints
+/tmp/TestMochiToJavacircles-of-given-radius-through-two-points3840323616/001/CirclesOfGivenRadiusThroughTwoPoints.java:76: error: cannot find symbol
+        List<any> c2 = res.get(1);
+             ^
+  symbol:   class any
+  location: class CirclesOfGivenRadiusThroughTwoPoints
+/tmp/TestMochiToJavacircles-of-given-radius-through-two-points3840323616/001/CirclesOfGivenRadiusThroughTwoPoints.java:77: error: cannot find symbol
+        List<any> caseStr = res.get(2);
+             ^
+  symbol:   class any
+  location: class CirclesOfGivenRadiusThroughTwoPoints
+Note: Some messages have been simplified; recompile with -Xdiags:verbose to get full output
+14 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:33:12Z
 // circles-of-given-radius-through-two-points.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,31 @@
+javac error: exit status 1
+/tmp/TestMochiToJavacircular-primes3179652710/001/CircularPrimes.java:54: error: incompatible types: String cannot be converted to Number
+            out = out + ((Number)String.valueOf(xs.get(i))).doubleValue();
+                                               ^
+/tmp/TestMochiToJavacircular-primes3179652710/001/CircularPrimes.java:75: error: incompatible types: Integer cannot be converted to List<Integer>
+        List<Integer> f = q.get(0);
+                               ^
+/tmp/TestMochiToJavacircular-primes3179652710/001/CircularPrimes.java:76: error: incompatible types: Integer cannot be converted to List<Integer>
+        List<Integer> fd = fq.get(0);
+                                 ^
+/tmp/TestMochiToJavacircular-primes3179652710/001/CircularPrimes.java:77: error: incompatible types: List<Integer> cannot be converted to int
+        if (isPrime(f) && isCircular(f)) {
+                    ^
+/tmp/TestMochiToJavacircular-primes3179652710/001/CircularPrimes.java:77: error: incompatible types: List<Integer> cannot be converted to int
+        if (isPrime(f) && isCircular(f)) {
+                                     ^
+/tmp/TestMochiToJavacircular-primes3179652710/001/CircularPrimes.java:78: error: incompatible types: List<Integer> cannot be converted to Integer
+            circs.add(f);
+                      ^
+/tmp/TestMochiToJavacircular-primes3179652710/001/CircularPrimes.java:88: error: bad operand types for binary operator '*'
+                q.add(f * 10 + d);
+                        ^
+  first type:  List<Integer>
+  second type: int
+/tmp/TestMochiToJavacircular-primes3179652710/001/CircularPrimes.java:89: error: incompatible types: List<Integer> cannot be converted to Integer
+                fq.add(fd);
+                       ^
+Note: /tmp/TestMochiToJavacircular-primes3179652710/001/CircularPrimes.java uses unchecked or unsafe operations.
+Note: Recompile with -Xlint:unchecked for details.
+Note: Some messages have been simplified; recompile with -Xdiags:verbose to get full output
+8 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:33:12Z
 // circular-primes.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,22 @@
+javac error: exit status 1
+/tmp/TestMochiToJavacsv-data-manipulation1686164110/001/CsvDataManipulation.java:14: error: incompatible types: String cannot be converted to Number
+            res = res + ((Number)xs.get(i)).doubleValue();
+                                       ^
+/tmp/TestMochiToJavacsv-data-manipulation1686164110/001/CsvDataManipulation.java:27: error: cannot find symbol
+        M0123456789 digits = new M0123456789(0, 1, 2, 3, 4, 5, 6, 7, 8, 9);
+        ^
+  symbol:   class M0123456789
+  location: class CsvDataManipulation
+/tmp/TestMochiToJavacsv-data-manipulation1686164110/001/CsvDataManipulation.java:27: error: cannot find symbol
+        M0123456789 digits = new M0123456789(0, 1, 2, 3, 4, 5, 6, 7, 8, 9);
+                                 ^
+  symbol:   class M0123456789
+  location: class CsvDataManipulation
+/tmp/TestMochiToJavacsv-data-manipulation1686164110/001/CsvDataManipulation.java:47: error: incompatible types: List<String> cannot be converted to List<List<String>>
+        for (List<String> s : (List<List<String>>)rows.get(i)) {
+                                                          ^
+/tmp/TestMochiToJavacsv-data-manipulation1686164110/001/CsvDataManipulation.java:48: error: incompatible types: List<String> cannot be converted to String
+            sum = (int)(sum + parseIntStr(s));
+                                          ^
+Note: Some messages have been simplified; recompile with -Xdiags:verbose to get full output
+5 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:33:13Z
 // csv-data-manipulation.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,15 @@
+javac error: exit status 1
+/tmp/TestMochiToJavacsv-to-html-translation-1863715047/001/CsvToHtmlTranslation1.java:12: error: incompatible types: String cannot be converted to int
+    int c = "Character,Speech\n" + "The multitude,The messiah! Show us the messiah!\n" + "Brians mother,<angry>Now you listen here! He's not the messiah; he's a very naughty boy! Now go away!</angry>\n" + "The multitude,Who are you?\n" + "Brians mother,I'm his mother; that's who!\n" + "The multitude,Behold his mother! Behold his mother!";
+            ^
+/tmp/TestMochiToJavacsv-to-html-translation-1863715047/001/CsvToHtmlTranslation1.java:14: error: cannot find symbol
+    for (Number line : split(c, "\n")) {
+                       ^
+  symbol:   method split(int,String)
+  location: class CsvToHtmlTranslation1
+/tmp/TestMochiToJavacsv-to-html-translation-1863715047/001/CsvToHtmlTranslation1.java:15: error: cannot find symbol
+        rows.add(split(line, ","));
+                 ^
+  symbol:   method split(Number,String)
+  location: class CsvToHtmlTranslation1
+3 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:33:14Z
 // csv-to-html-translation-1.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,21 @@
+javac error: exit status 1
+/tmp/TestMochiToJavacsv-to-html-translation-22816921157/001/CsvToHtmlTranslation2.java:12: error: incompatible types: String cannot be converted to int
+    int c = "Character,Speech\n" + "The multitude,The messiah! Show us the messiah!\n" + "Brians mother,<angry>Now you listen here! He's not the messiah; he's a very naughty boy! Now go away!</angry>\n" + "The multitude,Who are you?\n" + "Brians mother,I'm his mother; that's who!\n" + "The multitude,Behold his mother! Behold his mother!";
+            ^
+/tmp/TestMochiToJavacsv-to-html-translation-22816921157/001/CsvToHtmlTranslation2.java:14: error: cannot find symbol
+    for (Number line : split(c, "\n")) {
+                       ^
+  symbol:   method split(int,String)
+  location: class CsvToHtmlTranslation2
+/tmp/TestMochiToJavacsv-to-html-translation-22816921157/001/CsvToHtmlTranslation2.java:15: error: cannot find symbol
+        rows.add(split(line, ","));
+                 ^
+  symbol:   method split(Number,String)
+  location: class CsvToHtmlTranslation2
+/tmp/TestMochiToJavacsv-to-html-translation-22816921157/001/CsvToHtmlTranslation2.java:22: error: incompatible types: List<String> cannot be converted to List<List<String>>
+            for (List<String> h : (List<List<String>>)rows.get(0)) {
+                                                              ^
+/tmp/TestMochiToJavacsv-to-html-translation-22816921157/001/CsvToHtmlTranslation2.java:32: error: incompatible types: List<String> cannot be converted to List<List<String>>
+                for (List<String> cell : (List<List<String>>)rows.get(i)) {
+                                                                     ^
+5 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:33:14Z
 // csv-to-html-translation-2.mochi
 import java.util.*;
 
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:33:15Z
 // csv-to-html-translation-3.mochi
 public class CsvToHtmlTranslation3 {
     public static void main(String[] args) {
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:33:16Z
 // csv-to-html-translation-4.mochi
 public class CsvToHtmlTranslation4 {
     public static void main(String[] args) {
---FILE---
@@ -0,0 +1,9 @@
+javac error: exit status 1
+/tmp/TestMochiToJavacsv-to-html-translation-52027275310/001/CsvToHtmlTranslation5.java:42: error: incompatible types: String cannot be converted to int
+    int c = "Character,Speech\n" + "The multitude,The messiah! Show us the messiah!\n" + "Brians mother,<angry>Now you listen here! He's not the messiah; he's a very naughty boy! Now go away!</angry>\n" + "The multitude,Who are you?\n" + "Brians mother,I'm his mother; that's who!\n" + "The multitude,Behold his mother! Behold his mother!";
+            ^
+/tmp/TestMochiToJavacsv-to-html-translation-52027275310/001/CsvToHtmlTranslation5.java:44: error: incompatible types: int cannot be converted to String
+    for (String line : split(c, "\n")) {
+                             ^
+Note: Some messages have been simplified; recompile with -Xdiags:verbose to get full output
+2 errors
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:33:16Z
 // csv-to-html-translation-5.mochi
 import java.util.*;
 
---FILE---
@@ -0,0 +1,7 @@
+javac error: exit status 1
+/tmp/TestMochiToJavamd51906253794/001/Md5.java:13: error: cannot find symbol
+        Object sum = testpkg.MD5Hex(pair.get(1));
+                            ^
+  symbol:   method MD5Hex(String)
+  location: class testpkg
+1 error
---FILE---
@@ -1,3 +1,4 @@
+// Generated by Mochi compiler v0.10.26 on 2025-07-16T11:33:17Z
 // md5.mochi
 import java.util.*;
 

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR description accurately describes the generic cast fallback compiler update, regeneration of Java golden test files, and TASKS documentation update matching the code changes.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Implementation matches description: compiler.go adds generic cast fallback for types containing "<", hundreds of test files regenerated, and TASKS.md documents the improvement.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR description precisely matches the implementation - compiler enhancement, test regeneration, and documentation update are all accurately described.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
