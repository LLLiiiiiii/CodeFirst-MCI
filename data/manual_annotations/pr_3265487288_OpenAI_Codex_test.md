# PR Annotation: 3265487288

## 📊 PR Metadata

- **PR ID:** 3265487288
- **PR Number:** #13395
- **Agent:** OpenAI Codex
- **Task Type:** Test
- **GitHub URL:** https://github.com/mochilang/mochi/pull/13395

## 📈 Code Change Statistics

- **Files Changed:** 12
  - Source files: 0
  - Test files: 10
  - Doc files: 3
  - Config files: 0
- **Lines:** +1659 / -670 (total churn: 2329)
- **File types:** .ir:5|.bench:4|.txt:2|.md:1

---

## 📝 PR Title

```
Update rosetta VM outputs
```

## 📄 PR Description (Body)

```
## Summary
- generate runtime/vm output and benchmarks for indices 230-233
- regenerate alphabetical index files

## Testing
- `MOCHI_ROSETTA_INDEX=230 MOCHI_BENCHMARK=1 ./vm.test -test.run TestVM_Rosetta_Golden`
- `MOCHI_ROSETTA_INDEX=231 MOCHI_BENCHMARK=1 ./vm.test -test.run TestVM_Rosetta_Golden`
- `MOCHI_ROSETTA_INDEX=232 MOCHI_BENCHMARK=1 ./vm.test -test.run TestVM_Rosetta_Golden`
- `MOCHI_ROSETTA_INDEX=233 MOCHI_BENCHMARK=1 ./vm.test -test.run TestVM_Rosetta_Golden`


------
https://chatgpt.com/codex/tasks/task_e_6884b90423008320b94b0d52fae8bd7b
```

---

## 📁 Files Changed

rosetta_mochi_index.txt|runtime/vm/ROSETTA.md|tests/rosetta/ir/constrained-genericity-4.bench|tests/rosetta/ir/constrained-genericity-4.ir|tests/rosetta/ir/constrained-random-points-on-a-circle-1.bench|tests/rosetta/ir/constrained-random-points-on-a-circle-1.ir|tests/rosetta/ir/constrained-random-points-on-a-circle-2.bench|tests/rosetta/ir/constrained-random-points-on-a-circle-2.ir|tests/rosetta/ir/continued-fraction.bench|tests/rosetta/ir/continued-fraction.ir|tests/rosetta/ir/convert-decimal-number-to-rational.ir|tests/rosetta/x/Mochi/index.txt

---

## 🔧 Code Patches (Full Diffs)

@@ -1,332 +1,332 @@
-1 100-doors-2.mochi
-2 100-doors-3.mochi
-3 100-doors.mochi
-4 100-prisoners.mochi
-5 15-puzzle-game.mochi
-6 15-puzzle-solver.mochi
-7 2048.mochi
-8 21-game.mochi
-9 24-game-solve.mochi
-10 24-game.mochi
-11 4-rings-or-4-squares-puzzle.mochi
-12 9-billion-names-of-god-the-integer.mochi
-13 99-bottles-of-beer-2.mochi
-14 99-bottles-of-beer.mochi
-15 DNS-query.mochi
-16 Duffinian-numbers.mochi
-17 a+b.mochi
-18 abbreviations-automatic.mochi
-19 abbreviations-easy.mochi
-20 abbreviations-simple.mochi
-21 abc-problem.mochi
-22 abelian-sandpile-model-identity.mochi
-23 abelian-sandpile-model.mochi
-24 abstract-type.mochi
-25 abundant-deficient-and-perfect-number-classifications.mochi
-26 abundant-odd-numbers.mochi
-27 accumulator-factory.mochi
-28 achilles-numbers.mochi
-29 ackermann-function-2.mochi
-30 ackermann-function-3.mochi
-31 ackermann-function.mochi
-32 active-directory-connect.mochi
-33 active-directory-search-for-a-user.mochi
-34 active-object.mochi
-35 add-a-variable-to-a-class-instance-at-runtime.mochi
-36 additive-primes.mochi
-37 address-of-a-variable.mochi
-38 adfgvx-cipher.mochi
-39 aks-test-for-primes.mochi
-40 algebraic-data-types.mochi
-41 align-columns.mochi
-42 aliquot-sequence-classifications.mochi
-43 almkvist-giullera-formula-for-pi.mochi
-44 almost-prime.mochi
-45 amb.mochi
-46 amicable-pairs.mochi
-47 anagrams-deranged-anagrams.mochi
-48 anagrams.mochi
-49 angle-difference-between-two-bearings-1.mochi
-50 angle-difference-between-two-bearings-2.mochi
-51 angles-geometric-normalization-and-conversion.mochi
-52 animate-a-pendulum.mochi
-53 animation.mochi
-54 anonymous-recursion-1.mochi
-55 anonymous-recursion-2.mochi
-56 anonymous-recursion.mochi
-57 anti-primes.mochi
-58 append-a-record-to-the-end-of-a-text-file.mochi
-59 apply-a-callback-to-an-array-1.mochi
-60 apply-a-callback-to-an-array-2.mochi
-61 apply-a-digital-filter-direct-form-ii-transposed-.mochi
-62 approximate-equality.mochi
-63 arbitrary-precision-integers-included-.mochi
-64 archimedean-spiral.mochi
-65 arena-storage-pool.mochi
-66 arithmetic-complex.mochi
-67 arithmetic-derivative.mochi
-68 arithmetic-evaluation.mochi
-69 arithmetic-geometric-mean-calculate-pi.mochi
-70 arithmetic-geometric-mean.mochi
-71 arithmetic-integer-1.mochi
-72 arithmetic-integer-2.mochi
-73 arithmetic-numbers.mochi
-74 arithmetic-rational.mochi
-75 array-concatenation.mochi
-76 array-length.mochi
-77 arrays.mochi
-78 ascending-primes.mochi
-79 ascii-art-diagram-converter.mochi
-80 assertions.mochi
-81 associative-array-creation.mochi
-82 associative-array-iteration.mochi
-83 associative-array-merging.mochi
-84 atomic-updates.mochi
-85 attractive-numbers.mochi
-86 average-loop-length.mochi
-87 averages-arithmetic-mean.mochi
-88 averages-mean-time-of-day.mochi
-89 averages-median-1.mochi
-90 averages-median-2.mochi
-91 averages-median-3.mochi
-92 averages-mode.mochi
-93 averages-pythagorean-means.mochi
-94 averages-root-mean-square.mochi
-95 averages-simple-moving-average.mochi
-96 avl-tree.mochi
-97 b-zier-curves-intersections.mochi
-98 babbage-problem.mochi
-99 babylonian-spiral.mochi
-100 balanced-brackets.mochi
-101 balanced-ternary.mochi
-102 barnsley-fern.mochi
-103 base64-decode-data.mochi
-104 bell-numbers.mochi
-105 benfords-law.mochi
-106 bernoulli-numbers.mochi
-107 best-shuffle.mochi
-108 bifid-cipher.mochi
-109 bin-given-limits.mochi
-110 binary-digits.mochi
-111 binary-search.mochi
-112 binary-strings.mochi
-113 bioinformatics-base-count.mochi
-114 bioinformatics-global-alignment.mochi
-115 bioinformatics-sequence-mutation.mochi
-116 biorhythms.mochi
-117 bitcoin-address-validation.mochi
-118 bitmap-b-zier-curves-cubic.mochi
-119 bitmap-b-zier-curves-quadratic.mochi
-120 bitmap-bresenhams-line-algorithm.mochi
-121 bitmap-flood-fill.mochi
-122 bitmap-histogram.mochi
-123 bitmap-midpoint-circle-algorithm.mochi
-124 bitmap-ppm-conversion-through-a-pipe.mochi
-125 bitmap-read-a-ppm-file.mochi
-126 bitmap-read-an-image-through-a-pipe.mochi
-127 bitmap-write-a-ppm-file.mochi
-128 bitmap.mochi
-129 bitwise-io-1.mochi
-130 bitwise-io-2.mochi
-131 bitwise-operations.mochi
-132 blum-integer.mochi
-133 boolean-values.mochi
-134 box-the-compass.mochi
-135 boyer-moore-string-search.mochi
-136 brazilian-numbers.mochi
-137 break-oo-privacy.mochi
-138 brilliant-numbers.mochi
-139 brownian-tree.mochi
-140 bulls-and-cows-player.mochi
-141 bulls-and-cows.mochi
-142 burrows-wheeler-transform.mochi
-143 caesar-cipher-1.mochi
-144 caesar-cipher-2.mochi
-145 calculating-the-value-of-e.mochi
-146 calendar---for-real-programmers-1.mochi
-147 calendar---for-real-programmers-2.mochi
-148 calendar.mochi
-149 calkin-wilf-sequence.mochi
-150 call-a-foreign-language-function.mochi
-151 call-a-function-1.mochi
-152 call-a-function-10.mochi
-153 call-a-function-11.mochi
-154 call-a-function-12.mochi
-155 call-a-function-2.mochi
-156 call-a-function-3.mochi
-157 call-a-function-4.mochi
-158 call-a-function-5.mochi
-159 call-a-function-6.mochi
-160 call-a-function-7.mochi
-161 call-a-function-8.mochi
-162 call-a-function-9.mochi
-163 call-an-object-method-1.mochi
-164 call-an-object-method-2.mochi
-165 call-an-object-method-3.mochi
-166 call-an-object-method.mochi
-167 camel-case-and-snake-case.mochi
-168 canny-edge-detector.mochi
-169 canonicalize-cidr.mochi
-170 cantor-set.mochi
-171 carmichael-3-strong-pseudoprimes.mochi
-172 cartesian-product-of-two-or-more-lists-1.mochi
-173 cartesian-product-of-two-or-more-lists-2.mochi
-174 cartesian-product-of-two-or-more-lists-3.mochi
-175 cartesian-product-of-two-or-more-lists-4.mochi
-176 case-sensitivity-of-identifiers.mochi
-177 casting-out-nines.mochi
-178 catalan-numbers-1.mochi
-179 catalan-numbers-2.mochi
-180 catalan-numbers-pascals-triangle.mochi
-181 catamorphism.mochi
-182 catmull-clark-subdivision-surface.mochi
-183 chaocipher.mochi
-184 chaos-game.mochi
-185 character-codes-1.mochi
-186 character-codes-2.mochi
-187 character-codes-3.mochi
-188 character-codes-4.mochi
-189 character-codes-5.mochi
-190 chat-server.mochi
-191 check-machin-like-formulas.mochi
-192 check-that-file-exists.mochi
-193 checkpoint-synchronization-1.mochi
-194 checkpoint-synchronization-2.mochi
-195 checkpoint-synchronization-3.mochi
-196 checkpoint-synchronization-4.mochi
-197 chernicks-carmichael-numbers.mochi
-198 cheryls-birthday.mochi
-199 chinese-remainder-theorem.mochi
-200 chinese-zodiac.mochi
-201 cholesky-decomposition-1.mochi
-202 cholesky-decomposition.mochi
-203 chowla-numbers.mochi
-204 church-numerals-1.mochi
-205 church-numerals-2.mochi
-206 circles-of-given-radius-through-two-points.mochi
-207 circular-primes.mochi
-208 cistercian-numerals.mochi
-209 comma-quibbling.mochi
-210 compiler-virtual-machine-interpreter.mochi
-211 composite-numbers-k-with-no-single-digit-factors-whose-factors-are-all-substrings-of-k.mochi
-212 compound-data-type.mochi
-213 concurrent-computing-1.mochi
-214 concurrent-computing-2.mochi
-215 concurrent-computing-3.mochi
-216 conditional-structures-1.mochi
-217 conditional-structures-10.mochi
-218 conditional-structures-2.mochi
-219 conditional-structures-3.mochi
-220 conditional-structures-4.mochi
-221 conditional-structures-5.mochi
-222 conditional-structures-6.mochi
-223 conditional-structures-7.mochi
-224 conditional-structures-8.mochi
-225 conditional-structures-9.mochi
-226 consecutive-primes-with-ascending-or-descending-differences.mochi
-227 constrained-genericity-1.mochi
-228 constrained-genericity-2.mochi
-229 constrained-genericity-3.mochi
-230 constrained-genericity-4.mochi
-231 constrained-random-points-on-a-circle-1.mochi
-232 constrained-random-points-on-a-circle-2.mochi
-233 continued-fraction.mochi
-234 convert-decimal-number-to-rational.mochi
-235 convert-seconds-to-compound-duration.mochi
-236 convex-hull.mochi
-237 conways-game-of-life.mochi
-238 copy-a-string-1.mochi
-239 copy-a-string-2.mochi
-240 copy-stdin-to-stdout-1.mochi
-241 copy-stdin-to-stdout-2.mochi
-242 count-in-factors.mochi
-243 count-in-octal-1.mochi
-244 count-in-octal-2.mochi
-245 count-in-octal-3.mochi
-246 count-in-octal-4.mochi
-247 count-occurrences-of-a-substring.mochi
-248 count-the-coins-1.mochi
-249 count-the-coins-2.mochi
-250 cramers-rule.mochi
-251 crc-32-1.mochi
-252 crc-32-2.mochi
-253 create-a-file-on-magnetic-tape.mochi
-254 create-a-file.mochi
-255 create-a-two-dimensional-array-at-runtime-1.mochi
-256 create-an-html-table.mochi
-257 create-an-object-at-a-given-address.mochi
-258 csv-data-manipulation.mochi
-259 csv-to-html-translation-1.mochi
-260 csv-to-html-translation-2.mochi
-261 csv-to-html-translation-3.mochi
-262 csv-to-html-translation-4.mochi
-263 csv-to-html-translation-5.mochi
-264 cuban-primes.mochi
-265 cullen-and-woodall-numbers.mochi
-266 cumulative-standard-deviation.mochi
-267 currency.mochi
-268 currying.mochi
-269 curzon-numbers.mochi
-270 cusip.mochi
-271 cyclops-numbers.mochi
-272 damm-algorithm.mochi
-273 date-format.mochi
-274 date-manipulation.mochi
-275 day-of-the-week.mochi
-276 de-bruijn-sequences.mochi
-277 deal-cards-for-freecell.mochi
-278 death-star.mochi
-279 deceptive-numbers.mochi
-280 deconvolution-1d-2.mochi
-281 deconvolution-1d-3.mochi
-282 deconvolution-1d.mochi
-283 deepcopy-1.mochi
-284 define-a-primitive-data-type.mochi
-285 delegates.mochi
-286 demings-funnel.mochi
-287 department-numbers.mochi
-288 descending-primes.mochi
-289 detect-division-by-zero.mochi
-290 determine-if-a-string-has-all-the-same-characters.mochi
-291 determine-if-a-string-has-all-unique-characters.mochi
-292 determine-if-a-string-is-collapsible.mochi
-293 determine-if-a-string-is-numeric-1.mochi
-294 determine-if-a-string-is-numeric-2.mochi
-295 determine-if-a-string-is-squeezable.mochi
-296 determine-if-only-one-instance-is-running.mochi
-297 determine-if-two-triangles-overlap.mochi
-298 determine-sentence-type.mochi
-299 dice-game-probabilities-1.mochi
-300 dice-game-probabilities-2.mochi
-301 digital-root-multiplicative-digital-root.mochi
-302 dijkstras-algorithm.mochi
-303 dinesmans-multiple-dwelling-problem.mochi
-304 dining-philosophers-1.mochi
-305 dining-philosophers-2.mochi
-306 disarium-numbers.mochi
-307 discordian-date.mochi
-308 display-a-linear-combination.mochi
-309 display-an-outline-as-a-nested-table.mochi
-310 distance-and-bearing.mochi
-311 distributed-programming.mochi
-312 diversity-prediction-theorem.mochi
-313 documentation.mochi
-314 doomsday-rule.mochi
-315 dot-product.mochi
-316 doubly-linked-list-definition-1.mochi
-317 doubly-linked-list-definition-2.mochi
-318 doubly-linked-list-element-definition.mochi
-319 doubly-linked-list-traversal.mochi
-320 dragon-curve.mochi
-321 draw-a-clock.mochi
-322 draw-a-cuboid.mochi
-323 draw-a-pixel-1.mochi
-324 draw-a-rotating-cube.mochi
-325 draw-a-sphere.mochi
-326 dutch-national-flag-problem.mochi
-327 dynamic-variable-names.mochi
-328 earliest-difference-between-prime-gaps.mochi
-329 eban-numbers.mochi
-330 echo-server.mochi
-331 ekg-sequence-convergence.mochi
-332 md5.mochi
+     1	100-doors-2.mochi
+     2	100-doors-3.mochi
+     3	100-doors.mochi
+     4	100-prisoners.mochi
+     5	15-puzzle-game.mochi
+     6	15-puzzle-solver.mochi
+     7	2048.mochi
+     8	21-game.mochi
+     9	24-game-solve.mochi
+    10	24-game.mochi
+    11	4-rings-or-4-squares-puzzle.mochi
+    12	9-billion-names-of-god-the-integer.mochi
+    13	99-bottles-of-beer-2.mochi
+    14	99-bottles-of-beer.mochi
+    15	DNS-query.mochi
+    16	Duffinian-numbers.mochi
+    17	a+b.mochi
+    18	abbreviations-automatic.mochi
+    19	abbreviations-easy.mochi
+    20	abbreviations-simple.mochi
+    21	abc-problem.mochi
+    22	abelian-sandpile-model-identity.mochi
+    23	abelian-sandpile-model.mochi
+    24	abstract-type.mochi
+    25	abundant-deficient-and-perfect-number-classifications.mochi
+    26	abundant-odd-numbers.mochi
+    27	accumulator-factory.mochi
+    28	achilles-numbers.mochi
+    29	ackermann-function-2.mochi
+    30	ackermann-function-3.mochi
+    31	ackermann-function.mochi
+    32	active-directory-connect.mochi
+    33	active-directory-search-for-a-user.mochi
+    34	active-object.mochi
+    35	add-a-variable-to-a-class-instance-at-runtime.mochi
+    36	additive-primes.mochi
+    37	address-of-a-variable.mochi
+    38	adfgvx-cipher.mochi
+    39	aks-test-for-primes.mochi
+    40	algebraic-data-types.mochi
+    41	align-columns.mochi
+    42	aliquot-sequence-classifications.mochi
+    43	almkvist-giullera-formula-for-pi.mochi
+    44	almost-prime.mochi
+    45	amb.mochi
+    46	amicable-pairs.mochi
+    47	anagrams-deranged-anagrams.mochi
+    48	anagrams.mochi
+    49	angle-difference-between-two-bearings-1.mochi
+    50	angle-difference-between-two-bearings-2.mochi
+    51	angles-geometric-normalization-and-conversion.mochi
+    52	animate-a-pendulum.mochi
+    53	animation.mochi
+    54	anonymous-recursion-1.mochi
+    55	anonymous-recursion-2.mochi
+    56	anonymous-recursion.mochi
+    57	anti-primes.mochi
+    58	append-a-record-to-the-end-of-a-text-file.mochi
+    59	apply-a-callback-to-an-array-1.mochi
+    60	apply-a-callback-to-an-array-2.mochi
+    61	apply-a-digital-filter-direct-form-ii-transposed-.mochi
+    62	approximate-equality.mochi
+    63	arbitrary-precision-integers-included-.mochi
+    64	archimedean-spiral.mochi
+    65	arena-storage-pool.mochi
+    66	arithmetic-complex.mochi
+    67	arithmetic-derivative.mochi
+    68	arithmetic-evaluation.mochi
+    69	arithmetic-geometric-mean-calculate-pi.mochi
+    70	arithmetic-geometric-mean.mochi
+    71	arithmetic-integer-1.mochi
+    72	arithmetic-integer-2.mochi
+    73	arithmetic-numbers.mochi
+    74	arithmetic-rational.mochi
+    75	array-concatenation.mochi
+    76	array-length.mochi
+    77	arrays.mochi
+    78	ascending-primes.mochi
+    79	ascii-art-diagram-converter.mochi
+    80	assertions.mochi
+    81	associative-array-creation.mochi
+    82	associative-array-iteration.mochi
+    83	associative-array-merging.mochi
+    84	atomic-updates.mochi
+    85	attractive-numbers.mochi
+    86	average-loop-length.mochi
+    87	averages-arithmetic-mean.mochi
+    88	averages-mean-time-of-day.mochi
+    89	averages-median-1.mochi
+    90	averages-median-2.mochi
+    91	averages-median-3.mochi
+    92	averages-mode.mochi
+    93	averages-pythagorean-means.mochi
+    94	averages-root-mean-square.mochi
+    95	averages-simple-moving-average.mochi
+    96	avl-tree.mochi
+    97	b-zier-curves-intersections.mochi
+    98	babbage-problem.mochi
+    99	babylonian-spiral.mochi
+   100	balanced-brackets.mochi
+   101	balanced-ternary.mochi
+   102	barnsley-fern.mochi
+   103	base64-decode-data.mochi
+   104	bell-numbers.mochi
+   105	benfords-law.mochi
+   106	bernoulli-numbers.mochi
+   107	best-shuffle.mochi
+   108	bifid-cipher.mochi
+   109	bin-given-limits.mochi
+   110	binary-digits.mochi
+   111	binary-search.mochi
+   112	binary-strings.mochi
+   113	bioinformatics-base-count.mochi
+   114	bioinformatics-global-alignment.mochi
+   115	bioinformatics-sequence-mutation.mochi
+   116	biorhythms.mochi
+   117	bitcoin-address-validation.mochi
+   118	bitmap-b-zier-curves-cubic.mochi
+   119	bitmap-b-zier-curves-quadratic.mochi
+   120	bitmap-bresenhams-line-algorithm.mochi
+   121	bitmap-flood-fill.mochi
+   122	bitmap-histogram.mochi
+   123	bitmap-midpoint-circle-algorithm.mochi
+   124	bitmap-ppm-conversion-through-a-pipe.mochi
+   125	bitmap-read-a-ppm-file.mochi
+   126	bitmap-read-an-image-through-a-pipe.mochi
+   127	bitmap-write-a-ppm-file.mochi
+   128	bitmap.mochi
+   129	bitwise-io-1.mochi
+   130	bitwise-io-2.mochi
+   131	bitwise-operations.mochi
+   132	blum-integer.mochi
+   133	boolean-values.mochi
+   134	box-the-compass.mochi
+   135	boyer-moore-string-search.mochi
+   136	brazilian-numbers.mochi
+   137	break-oo-privacy.mochi
+   138	brilliant-numbers.mochi
+   139	brownian-tree.mochi
+   140	bulls-and-cows-player.mochi
+   141	bulls-and-cows.mochi
+   142	burrows-wheeler-transform.mochi
+   143	caesar-cipher-1.mochi
+   144	caesar-cipher-2.mochi
+   145	calculating-the-value-of-e.mochi
+   146	calendar---for-real-programmers-1.mochi
+   147	calendar---for-real-programmers-2.mochi
+   148	calendar.mochi
+   149	calkin-wilf-sequence.mochi
+   150	call-a-foreign-language-function.mochi
+   151	call-a-function-1.mochi
+   152	call-a-function-10.mochi
+   153	call-a-function-11.mochi
+   154	call-a-function-12.mochi
+   155	call-a-function-2.mochi
+   156	call-a-function-3.mochi
+   157	call-a-function-4.mochi
+   158	call-a-function-5.mochi
+   159	call-a-function-6.mochi
+   160	call-a-function-7.mochi
+   161	call-a-function-8.mochi
+   162	call-a-function-9.mochi
+   163	call-an-object-method-1.mochi
+   164	call-an-object-method-2.mochi
+   165	call-an-object-method-3.mochi
+   166	call-an-object-method.mochi
+   167	camel-case-and-snake-case.mochi
+   168	canny-edge-detector.mochi
+   169	canonicalize-cidr.mochi
+   170	cantor-set.mochi
+   171	carmichael-3-strong-pseudoprimes.mochi
+   172	cartesian-product-of-two-or-more-lists-1.mochi
+   173	cartesian-product-of-two-or-more-lists-2.mochi
+   174	cartesian-product-of-two-or-more-lists-3.mochi
+   175	cartesian-product-of-two-or-more-lists-4.mochi
+   176	case-sensitivity-of-identifiers.mochi
+   177	casting-out-nines.mochi
+   178	catalan-numbers-1.mochi
+   179	catalan-numbers-2.mochi
+   180	catalan-numbers-pascals-triangle.mochi
+   181	catamorphism.mochi
+   182	catmull-clark-subdivision-surface.mochi
+   183	chaocipher.mochi
+   184	chaos-game.mochi
+   185	character-codes-1.mochi
+   186	character-codes-2.mochi
+   187	character-codes-3.mochi
+   188	character-codes-4.mochi
+   189	character-codes-5.mochi
+   190	chat-server.mochi
+   191	check-machin-like-formulas.mochi
+   192	check-that-file-exists.mochi
+   193	checkpoint-synchronization-1.mochi
+   194	checkpoint-synchronization-2.mochi
+   195	checkpoint-synchronization-3.mochi
+   196	checkpoint-synchronization-4.mochi
+   197	chernicks-carmichael-numbers.mochi
+   198	cheryls-birthday.mochi
+   199	chinese-remainder-theorem.mochi
+   200	chinese-zodiac.mochi
+   201	cholesky-decomposition-1.mochi
+   202	cholesky-decomposition.mochi
+   203	chowla-numbers.mochi
+   204	church-numerals-1.mochi
+   205	church-numerals-2.mochi
+   206	circles-of-given-radius-through-two-points.mochi
+   207	circular-primes.mochi
+   208	cistercian-numerals.mochi
+   209	comma-quibbling.mochi
+   210	compiler-virtual-machine-interpreter.mochi
+   211	composite-numbers-k-with-no-single-digit-factors-whose-factors-are-all-substrings-of-k.mochi
+   212	compound-data-type.mochi
+   213	concurrent-computing-1.mochi
+   214	concurrent-computing-2.mochi
+   215	concurrent-computing-3.mochi
+   216	conditional-structures-1.mochi
+   217	conditional-structures-10.mochi
+   218	conditional-structures-2.mochi
+   219	conditional-structures-3.mochi
+   220	conditional-structures-4.mochi
+   221	conditional-structures-5.mochi
+   222	conditional-structures-6.mochi
+   223	conditional-structures-7.mochi
+   224	conditional-structures-8.mochi
+   225	conditional-structures-9.mochi
+   226	consecutive-primes-with-ascending-or-descending-differences.mochi
+   227	constrained-genericity-1.mochi
+   228	constrained-genericity-2.mochi
+   229	constrained-genericity-3.mochi
+   230	constrained-genericity-4.mochi
+   231	constrained-random-points-on-a-circle-1.mochi
+   232	constrained-random-points-on-a-circle-2.mochi
+   233	continued-fraction.mochi
+   234	convert-decimal-number-to-rational.mochi
+   235	convert-seconds-to-compound-duration.mochi
+   236	convex-hull.mochi
+   237	conways-game-of-life.mochi
+   238	copy-a-string-1.mochi
+   239	copy-a-string-2.mochi
+   240	copy-stdin-to-stdout-1.mochi
+   241	copy-stdin-to-stdout-2.mochi
+   242	count-in-factors.mochi
+   243	count-in-octal-1.mochi
+   244	count-in-octal-2.mochi
+   245	count-in-octal-3.mochi
+   246	count-in-octal-4.mochi
+   247	count-occurrences-of-a-substring.mochi
+   248	count-the-coins-1.mochi
+   249	count-the-coins-2.mochi
+   250	cramers-rule.mochi
+   251	crc-32-1.mochi
+   252	crc-32-2.mochi
+   253	create-a-file-on-magnetic-tape.mochi
+   254	create-a-file.mochi
+   255	create-a-two-dimensional-array-at-runtime-1.mochi
+   256	create-an-html-table.mochi
+   257	create-an-object-at-a-given-address.mochi
+   258	csv-data-manipulation.mochi
+   259	csv-to-html-translation-1.mochi
+   260	csv-to-html-translation-2.mochi
+   261	csv-to-html-translation-3.mochi
+   262	csv-to-html-translation-4.mochi
+   263	csv-to-html-translation-5.mochi
+   264	cuban-primes.mochi
+   265	cullen-and-woodall-numbers.mochi
+   266	cumulative-standard-deviation.mochi
+   267	currency.mochi
+   268	currying.mochi
+   269	curzon-numbers.mochi
+   270	cusip.mochi
+   271	cyclops-numbers.mochi
+   272	damm-algorithm.mochi
+   273	date-format.mochi
+   274	date-manipulation.mochi
+   275	day-of-the-week.mochi
+   276	de-bruijn-sequences.mochi
+   277	deal-cards-for-freecell.mochi
+   278	death-star.mochi
+   279	deceptive-numbers.mochi
+   280	deconvolution-1d-2.mochi
+   281	deconvolution-1d-3.mochi
+   282	deconvolution-1d.mochi
+   283	deepcopy-1.mochi
+   284	define-a-primitive-data-type.mochi
+   285	delegates.mochi
+   286	demings-funnel.mochi
+   287	department-numbers.mochi
+   288	descending-primes.mochi
+   289	detect-division-by-zero.mochi
+   290	determine-if-a-string-has-all-the-same-characters.mochi
+   291	determine-if-a-string-has-all-unique-characters.mochi
+   292	determine-if-a-string-is-collapsible.mochi
+   293	determine-if-a-string-is-numeric-1.mochi
+   294	determine-if-a-string-is-numeric-2.mochi
+   295	determine-if-a-string-is-squeezable.mochi
+   296	determine-if-only-one-instance-is-running.mochi
+   297	determine-if-two-triangles-overlap.mochi
+   298	determine-sentence-type.mochi
+   299	dice-game-probabilities-1.mochi
+   300	dice-game-probabilities-2.mochi
+   301	digital-root-multiplicative-digital-root.mochi
+   302	dijkstras-algorithm.mochi
+   303	dinesmans-multiple-dwelling-problem.mochi
+   304	dining-philosophers-1.mochi
+   305	dining-philosophers-2.mochi
+   306	disarium-numbers.mochi
+   307	discordian-date.mochi
+   308	display-a-linear-combination.mochi
+   309	display-an-outline-as-a-nested-table.mochi
+   310	distance-and-bearing.mochi
+   311	distributed-programming.mochi
+   312	diversity-prediction-theorem.mochi
+   313	documentation.mochi
+   314	doomsday-rule.mochi
+   315	dot-product.mochi
+   316	doubly-linked-list-definition-1.mochi
+   317	doubly-linked-list-definition-2.mochi
+   318	doubly-linked-list-element-definition.mochi
+   319	doubly-linked-list-traversal.mochi
+   320	dragon-curve.mochi
+   321	draw-a-clock.mochi
+   322	draw-a-cuboid.mochi
+   323	draw-a-pixel-1.mochi
+   324	draw-a-rotating-cube.mochi
+   325	draw-a-sphere.mochi
+   326	dutch-national-flag-problem.mochi
+   327	dynamic-variable-names.mochi
+   328	earliest-difference-between-prime-gaps.mochi
+   329	eban-numbers.mochi
+   330	echo-server.mochi
+   331	ekg-sequence-convergence.mochi
+   332	md5.mochi
---FILE---
@@ -2,9 +2,9 @@
 
 This checklist is auto-generated.
 Generated IR and outputs from programs in `tests/rosetta/x/Mochi` lives in `tests/rosetta/ir`.
-Last updated: 2025-07-26 10:13 UTC
+Last updated: 2025-07-26 11:22 UTC
 
-## Rosetta Golden Test Checklist (214/332)
+## Rosetta Golden Test Checklist (218/332)
 | Index | Name | Status | Duration | Memory |
 |------:|------|:-----:|---------:|-------:|
 | 1 | 100-doors-2 | ✓ | 116µs | 11.7 KB |
@@ -236,10 +236,10 @@ Last updated: 2025-07-26 10:13 UTC
 | 227 | constrained-genericity-1 |   |  |  |
 | 228 | constrained-genericity-2 |   |  |  |
 | 229 | constrained-genericity-3 |   |  |  |
-| 230 | constrained-genericity-4 |   |  |  |
-| 231 | constrained-random-points-on-a-circle-1 |   |  |  |
-| 232 | constrained-random-points-on-a-circle-2 |   |  |  |
-| 233 | continued-fraction |   |  |  |
+| 230 | constrained-genericity-4 | ✓ | 56µs | 8.1 KB |
+| 231 | constrained-random-points-on-a-circle-1 | ✓ | 33.713ms |  |
+| 232 | constrained-random-points-on-a-circle-2 | ✓ | 74.269ms | 2.2 MB |
+| 233 | continued-fraction | ✓ | 792µs | 317.6 KB |
 | 234 | convert-decimal-number-to-rational |   |  |  |
 | 235 | convert-seconds-to-compound-duration |   |  |  |
 | 236 | convex-hull |   |  |  |
---FILE---
@@ -0,0 +1,5 @@
+{
+  "duration_us": 56,
+  "memory_bytes": 8344,
+  "name": "main"
+}
\ No newline at end of file
---FILE---
@@ -0,0 +1,56 @@
+func main (regs=1)
+  // main()
+  Call         r0, main, 
+  Return       r0
+
+  // fun peelFirstEat(p: PeelFirst) {
+func peelFirstEat (regs=7)
+  // print("mm, that " + p.value + " was good!")
+  Const        r1, "mm, that "
+  Const        r2, "value"
+  Index        r3, r0, r2
+  Add          r4, r1, r3
+  Const        r5, " was good!"
+  Add          r6, r4, r5
+  Print        r6
+  Return       r0
+
+  // fun main() {
+func main (regs=28)
+  // PeelFirst{ value: "banana" },
+  Const        r2, "banana"
+  Const        r3, "__name"
+  Const        r4, "PeelFirst"
+  Const        r5, "value"
+  Move         r6, r2
+  MakeMap      r7, 2, r3
+  Move         r0, r7
+  // PeelFirst{ value: "mango" }
+  Const        r8, "mango"
+  Const        r9, "__name"
+  Const        r10, "PeelFirst"
+  Const        r11, "value"
+  Move         r12, r8
+  MakeMap      r13, 2, r9
+  Move         r1, r13
+  // items: [
+  MakeList     r14, 2, r0
+  // var fb: Foodbox = Foodbox{
+  Const        r15, "__name"
+  Const        r16, "Foodbox"
+  // items: [
+  Const        r17, "items"
+  Move         r18, r14
+  // var fb: Foodbox = Foodbox{
+  MakeMap      r19, 2, r15
+  Move         r20, r19
+  // var f0 = fb.items[0]
+  Const        r21, "items"
+  Index        r22, r20, r21
+  Const        r23, 0
+  Index        r24, r22, r23
+  Move         r25, r24
+  // peelFirstEat(f0)
+  Move         r26, r25
+  Call         r27, peelFirstEat, r26
+  Return       r0
---FILE---
@@ -0,0 +1,5 @@
+{
+  "duration_us": 33713,
+  "memory_bytes": -904976,
+  "name": "main"
+}
\ No newline at end of file
---FILE---
@@ -0,0 +1,226 @@
+func main (regs=88)
+  // let nPts = 100
+  Const        r12, 100
+  Move         r0, r12
+  SetGlobal    0,0,0,0
+  // let rMin = 10
+  Const        r13, 10
+  Move         r1, r13
+  SetGlobal    1,1,0,0
+  // let rMax = 15
+  Const        r14, 15
+  Move         r2, r14
+  SetGlobal    2,2,0,0
+  // let span = rMax + 1 + rMax
+  Const        r14, 15
+  Const        r15, 1
+  AddInt       r16, r14, r15
+  Const        r14, 15
+  AddInt       r17, r16, r14
+  Cast         r18, r17, bigint
+  Move         r3, r18
+  SetGlobal    3,3,0,0
+  // var rows: list<list<string>> = []
+  Const        r19, []
+  Move         r4, r19
+  SetGlobal    4,4,0,0
+  // var r = 0
+  Const        r20, 0
+  Move         r5, r20
+  SetGlobal    5,5,0,0
+L3:
+  // while r < span {
+  Const        r21, 31
+  Less         r22, r5, r21
+  JumpIfFalse  r22, L0
+  // var row: list<string> = []
+  Const        r19, []
+  Move         r23, r19
+  // var c = 0
+  Const        r20, 0
+  Move         r24, r20
+L2:
+  // while c < span * 2 {
+  Const        r21, 31
+  Const        r25, 2
+  Mul          r26, r21, r25
+  Less         r27, r24, r26
+  JumpIfFalse  r27, L1
+  // row = append(row, " ")
+  Const        r28, " "
+  Append       r29, r23, r28
+  Move         r23, r29
+  // c = c + 1
+  Const        r15, 1
+  AddInt       r30, r24, r15
+  Move         r24, r30
+  // while c < span * 2 {
+  Jump         L2
+L1:
+  // rows = append(rows, row)
+  Append       r31, r4, r23
+  Move         r4, r31
+  SetGlobal    4,4,0,0
+  // r = r + 1
+  Const        r15, 1
+  AddInt       r32, r5, r15
+  Move         r5, r32
+  SetGlobal    5,5,0,0
+  // while r < span {
+  Jump         L3
+L0:
+  // var u = 0
+  Const        r20, 0
+  Move         r6, r20
+  SetGlobal    6,6,0,0
+  // var seen: map<string, bool> = {}
+  Const        r33, {}
+  Move         r7, r33
+  SetGlobal    7,7,0,0
+  // let min2 = rMin * rMin
+  Const        r13, 10
+  Const        r13, 10
+  MulInt       r34, r13, r13
+  Cast         r35, r34, bigint
+  Move         r8, r35
+  SetGlobal    8,8,0,0
+  // let max2 = rMax * rMax
+  Const        r14, 15
+  Const        r14, 15
+  MulInt       r36, r14, r14
+  Cast         r37, r36, bigint
+  Move         r9, r37
+  SetGlobal    9,9,0,0
+  // var n = 0
+  Const        r20, 0
+  Move         r10, r20
+  SetGlobal    10,10,0,0
+L7:
+  // while n < nPts {
+  Const        r12, 100
+  LessInt      r38, r10, r12
+  JumpIfFalse  r38, L4
+  // var x = now() % span - rMax
+  Now          r39
+  Const        r21, 31
+  Mod          r40, r39, r21
+  Const        r14, 15
+  Sub          r41, r40, r14
+  Move         r42, r41
+  // var y = now() % span - rMax
+  Now          r43
+  Const        r21, 31
+  Mod          r44, r43, r21
+  Const        r14, 15
+  Sub          r45, r44, r14
+  Move         r46, r45
+  // let rs = x * x + y * y
+  Mul          r47, r42, r42
+  Mul          r48, r46, r46
+  Add          r49, r47, r48
+  Move         r50, r49
+  // if rs < min2 || rs > max2 { continue }
+  Const        r51, 100
+  Less         r52, r50, r51
+  Const        r53, 225
+  Less         r54, r53, r50
+  Move         r55, r52
+  JumpIfTrue   r55, L5
+  Move         r55, r54
+L5:
+  JumpIfFalse  r55, L6
+  Jump         L7
+L6:
+  // n = n + 1
+  Const        r15, 1
+  AddInt       r56, r10, r15
+  Move         r10, r56
+  SetGlobal    10,10,0,0
+  // let row = y + rMax
+  Const        r14, 15
+  Add          r57, r46, r14
+  Move         r58, r57
+  // let col = (x + rMax) * 2
+  Const        r14, 15
+  Add          r59, r42, r14
+  Const        r25, 2
+  Mul          r60, r59, r25
+  Move         r61, r60
+  // rows[row][col] = "*"
+  Index        r62, r4, r58
+  Const        r63, "*"
+  SetIndex     r62, r61, r63
+  SetGlobal    4,4,0,0
+  // let key = str(row) + "," + str(col)
+  Str          r64, r58
+  Const        r65, ","
+  Add          r66, r64, r65
+  Str          r67, r61
+  Add          r68, r66, r67
+  Move         r69, r68
+  // if !seen[key] {
+  Index        r70, r7, r69
+  Not          r71, r70
+  JumpIfFalse  r71, L7
+  // seen[key] = true
+  Const        r72, true
+  SetIndex     r7, r69, r72
+  SetGlobal    7,7,0,0
+  // u = u + 1
+  Const        r15, 1
+  AddInt       r73, r6, r15
+  Move         r6, r73
+  SetGlobal    6,6,0,0
+  // while n < nPts {
+  Jump         L7
+L4:
+  // var i = 0
+  Const        r20, 0
+  Move         r11, r20
+  SetGlobal    11,11,0,0
+L11:
+  // while i < span {
+  Const        r21, 31
+  Less         r74, r11, r21
+  JumpIfFalse  r74, L8
+  // var line = ""
+  Const        r75, ""
+  Move         r76, r75
+  // var j = 0
+  Const        r20, 0
+  Move         r77, r20
+L10:
+  // while j < span * 2 {
+  Const        r21, 31
+  Const        r25, 2
+  Mul          r78, r21, r25
+  Less         r79, r77, r78
+  JumpIfFalse  r79, L9
+  // line = line + rows[i][j]
+  Index        r80, r4, r11
+  Index        r81, r80, r77
+  Add          r82, r76, r81
+  Move         r76, r82
+  // j = j + 1
+  Const        r15, 1
+  AddInt       r83, r77, r15
+  Move         r77, r83
+  // while j < span * 2 {
+  Jump         L10
+L9:
+  // print(line)
+  Print        r76
+  // i = i + 1
+  Const        r15, 1
+  AddInt       r84, r11, r15
+  Move         r11, r84
+  SetGlobal    11,11,0,0
+  // while i < span {
+  Jump         L11
+L8:
+  // print(str(u) + " unique points")
+  Str          r85, r6
+  Const        r86, " unique points"
+  Add          r87, r85, r86
+  Print        r87
+  Return       r0
---FILE---
@@ -0,0 +1,5 @@
+{
+  "duration_us": 74269,
+  "memory_bytes": 2262152,
+  "name": "main"
+}
\ No newline at end of file
---FILE---
@@ -0,0 +1,278 @@
+func main (regs=107)
+  // let nPts = 100
+  Const        r14, 100
+  Move         r0, r14
+  SetGlobal    0,0,0,0
+  // let rMin = 10
+  Const        r15, 10
+  Move         r1, r15
+  SetGlobal    1,1,0,0
+  // let rMax = 15
+  Const        r16, 15
+  Move         r2, r16
+  SetGlobal    2,2,0,0
+  // let span = rMax + 1 + rMax
+  Const        r16, 15
+  Const        r17, 1
+  AddInt       r18, r16, r17
+  Const        r16, 15
+  AddInt       r19, r18, r16
+  Cast         r20, r19, bigint
+  Move         r3, r20
+  SetGlobal    3,3,0,0
+  // var poss: list<list<int>> = []
+  Const        r21, []
+  Move         r4, r21
+  SetGlobal    4,4,0,0
+  // let min2 = rMin * rMin
+  Const        r15, 10
+  Const        r15, 10
+  MulInt       r22, r15, r15
+  Cast         r23, r22, bigint
+  Move         r5, r23
+  SetGlobal    5,5,0,0
+  // let max2 = rMax * rMax
+  Const        r16, 15
+  Const        r16, 15
+  MulInt       r24, r16, r16
+  Cast         r25, r24, bigint
+  Move         r6, r25
+  SetGlobal    6,6,0,0
+  // var y = -rMax
+  Const        r16, 15
+  NegInt       r26, r16
+  Move         r7, r26
+  SetGlobal    7,7,0,0
+L5:
+  // while y <= rMax {
+  Const        r16, 15
+  LessEqInt    r27, r7, r16
+  JumpIfFalse  r27, L0
+  // var x = -rMax
+  Const        r16, 15
+  NegInt       r28, r16
+  Move         r29, r28
+L4:
+  // while x <= rMax {
+  Const        r16, 15
+  LessEqInt    r30, r29, r16
+  JumpIfFalse  r30, L1
+  // let r2 = x * x + y * y
+  MulInt       r31, r29, r29
+  MulInt       r32, r7, r7
+  AddInt       r33, r31, r32
+  Move         r34, r33
+  // if r2 >= min2 && r2 <= max2 {
+  Const        r35, 100
+  LessEq       r36, r35, r34
+  Const        r37, 225
+  LessEq       r38, r34, r37
+  Move         r39, r36
+  JumpIfFalse  r39, L2
+  Move         r39, r38
+L2:
+  JumpIfFalse  r39, L3
+  // poss = append(poss, [x, y])
+  Move         r40, r29
+  Move         r41, r7
+  MakeList     r42, 2, r40
+  Append       r43, r4, r42
+  Move         r4, r43
+  SetGlobal    4,4,0,0
+L3:
+  // x = x + 1
+  Const        r17, 1
+  AddInt       r44, r29, r17
+  Move         r29, r44
+  // while x <= rMax {
+  Jump         L4
+L1:
+  // y = y + 1
+  Const        r17, 1
+  AddInt       r45, r7, r17
+  Move         r7, r45
+  SetGlobal    7,7,0,0
+  // while y <= rMax {
+  Jump         L5
+L0:
+  // print(str(len(poss)) + " possible points")
+  Len          r46, r4
+  Str          r47, r46
+  Const        r48, " possible points"
+  Add          r49, r47, r48
+  Print        r49
+  // var rows: list<list<string>> = []
+  Const        r21, []
+  Move         r8, r21
+  SetGlobal    8,8,0,0
+  // var r = 0
+  Const        r50, 0
+  Move         r9, r50
+  SetGlobal    9,9,0,0
+L9:
+  // while r < span {
+  Const        r51, 31
+  Less         r52, r9, r51
+  JumpIfFalse  r52, L6
+  // var row: list<string> = []
+  Const        r21, []
+  Move         r53, r21
+  // var c = 0
+  Const        r50, 0
+  Move         r54, r50
+L8:
+  // while c < span * 2 {
+  Const        r51, 31
+  Const        r55, 2
+  Mul          r56, r51, r55
+  Less         r57, r54, r56
+  JumpIfFalse  r57, L7
+  // row = append(row, " ")
+  Const        r58, " "
+  Append       r59, r53, r58
+  Move         r53, r59
+  // c = c + 1
+  Const        r17, 1
+  AddInt       r60, r54, r17
+  Move         r54, r60
+  // while c < span * 2 {
+  Jump         L8
+L7:
+  // rows = append(rows, row)
+  Append       r61, r8, r53
+  Move         r8, r61
+  SetGlobal    8,8,0,0
+  // r = r + 1
+  Const        r17, 1
+  AddInt       r62, r9, r17
+  Move         r9, r62
+  SetGlobal    9,9,0,0
+  // while r < span {
+  Jump         L9
+L6:
+  // var u = 0
+  Const        r50, 0
+  Move         r10, r50
+  SetGlobal    10,10,0,0
+  // var seen: map<string, bool> = {}
+  Const        r63, {}
+  Move         r11, r63
+  SetGlobal    11,11,0,0
+  // var n = 0
+  Const        r50, 0
+  Move         r12, r50
+  SetGlobal    12,12,0,0
+L12:
+  // while n < nPts {
+  Const        r14, 100
+  LessInt      r64, r12, r14
+  JumpIfFalse  r64, L10
+  // var i = now() % len(poss)
+  Now          r65
+  Len          r66, r4
+  ModInt       r67, r65, r66
+  Move         r68, r67
+  // let x = poss[i][0]
+  Index        r69, r4, r68
+  Const        r50, 0
+  Index        r70, r69, r50
+  Move         r71, r70
+  // let yy = poss[i][1]
+  Index        r72, r4, r68
+  Const        r17, 1
+  Index        r73, r72, r17
+  Move         r74, r73
+  // let row = yy + rMax
+  Const        r16, 15
+  Add          r75, r74, r16
+  Move         r76, r75
+  // let col = (x + rMax) * 2
+  Const        r16, 15
+  Add          r77, r71, r16
+  Const        r55, 2
+  Mul          r78, r77, r55
+  Move         r79, r78
+  // rows[row][col] = "*"
+  Index        r80, r8, r76
+  Const        r81, "*"
+  SetIndex     r80, r79, r81
+  SetGlobal    8,8,0,0
+  // let key = str(row) + "," + str(col)
+  Str          r82, r76
+  Const        r83, ","
+  Add          r84, r82, r83
+  Str          r85, r79
+  Add          r86, r84, r85
+  Move         r87, r86
+  // if !seen[key] {
+  Index        r88, r11, r87
+  Not          r89, r88
+  JumpIfFalse  r89, L11
+  // seen[key] = true
+  Const        r90, true
+  SetIndex     r11, r87, r90
+  SetGlobal    11,11,0,0
+  // u = u + 1
+  Const        r17, 1
+  AddInt       r91, r10, r17
+  Move         r10, r91
+  SetGlobal    10,10,0,0
+L11:
+  // n = n + 1
+  Const        r17, 1
+  AddInt       r92, r12, r17
+  Move         r12, r92
+  SetGlobal    12,12,0,0
+  // while n < nPts {
+  Jump         L12
+L10:
+  // var i2 = 0
+  Const        r50, 0
+  Move         r13, r50
+  SetGlobal    13,13,0,0
+L16:
+  // while i2 < span {
+  Const        r51, 31
+  Less         r93, r13, r51
+  JumpIfFalse  r93, L13
+  // var line = ""
+  Const        r94, ""
+  Move         r95, r94
+  // var j = 0
+  Const        r50, 0
+  Move         r96, r50
+L15:
+  // while j < span * 2 {
+  Const        r51, 31
+  Const        r55, 2
+  Mul          r97, r51, r55
+  Less         r98, r96, r97
+  JumpIfFalse  r98, L14
+  // line = line + rows[i2][j]
+  Index        r99, r8, r13
+  Index        r100, r99, r96
+  Add          r101, r95, r100
+  Move         r95, r101
+  // j = j + 1
+  Const        r17, 1
+  AddInt       r102, r96, r17
+  Move         r96, r102
+  // while j < span * 2 {
+  Jump         L15
+L14:
+  // print(line)
+  Print        r95
+  // i2 = i2 + 1
+  Const        r17, 1
+  AddInt       r103, r13, r17
+  Move         r13, r103
+  SetGlobal    13,13,0,0
+  // while i2 < span {
+  Jump         L16
+L13:
+  // print(str(u) + " unique points")
+  Str          r104, r10
+  Const        r105, " unique points"
+  Add          r106, r104, r105
+  Print        r106
+  Return       r0
---FILE---
@@ -0,0 +1,5 @@
+{
+  "duration_us": 792,
+  "memory_bytes": 325240,
+  "name": "main"
+}
\ No newline at end of file
---FILE---
@@ -0,0 +1,236 @@
+func main (regs=1)
+  // main()
+  Call         r0, main, 
+  Return       r0
+
+  // fun newTerm(a: int, b: int): map<string, int> {
+func newTerm (regs=9)
+  // return {"a": a, "b": b}
+  Const        r2, "a"
+  Const        r3, "b"
+  Move         r4, r2
+  Move         r5, r0
+  Move         r6, r3
+  Move         r7, r1
+  MakeMap      r8, 2, r4
+  Return       r8
+
+  // fun cfSqrt2(nTerms: int): list<map<string, int>> {
+func cfSqrt2 (regs=16)
+  // var f: list<map<string, int>> = []
+  Const        r1, []
+  Move         r2, r1
+  // var n = 0
+  Const        r3, 0
+  Move         r4, r3
+L1:
+  // while n < nTerms {
+  Less         r5, r4, r0
+  JumpIfFalse  r5, L0
+  // f = append(f, newTerm(2, 1))
+  Const        r8, 2
+  Move         r6, r8
+  Const        r9, 1
+  Move         r7, r9
+  Call2        r10, newTerm, r6, r7
+  Append       r11, r2, r10
+  Move         r2, r11
+  // n = n + 1
+  Const        r9, 1
+  AddInt       r12, r4, r9
+  Move         r4, r12
+  // while n < nTerms {
+  Jump         L1
+L0:
+  // if nTerms > 0 { f[0]["a"] = 1 }
+  Const        r3, 0
+  Less         r13, r3, r0
+  JumpIfFalse  r13, L2
+  Const        r3, 0
+  Index        r14, r2, r3
+  Const        r9, 1
+  Const        r15, "a"
+  SetIndex     r14, r15, r9
+L2:
+  // return f
+  Return       r2
+
+  // fun cfNap(nTerms: int): list<map<string, int>> {
+func cfNap (regs=20)
+  // var f: list<map<string, int>> = []
+  Const        r1, []
+  Move         r2, r1
+  // var n = 0
+  Const        r3, 0
+  Move         r4, r3
+L1:
+  // while n < nTerms {
+  Less         r5, r4, r0
+  JumpIfFalse  r5, L0
+  // f = append(f, newTerm(n, n - 1))
+  Move         r6, r4
+  Const        r8, 1
+  SubInt       r9, r4, r8
+  Move         r7, r9
+  Call2        r10, newTerm, r6, r7
+  Append       r11, r2, r10
+  Move         r2, r11
+  // n = n + 1
+  Const        r8, 1
+  AddInt       r12, r4, r8
+  Move         r4, r12
+  // while n < nTerms {
+  Jump         L1
+L0:
+  // if nTerms > 0 { f[0]["a"] = 2 }
+  Const        r3, 0
+  Less         r13, r3, r0
+  JumpIfFalse  r13, L2
+  Const        r3, 0
+  Index        r14, r2, r3
+  Const        r15, 2
+  Const        r16, "a"
+  SetIndex     r14, r16, r15
+L2:
+  // if nTerms > 1 { f[1]["b"] = 1 }
+  Const        r8, 1
+  Less         r17, r8, r0
+  JumpIfFalse  r17, L3
+  Const        r8, 1
+  Index        r18, r2, r8
+  Const        r8, 1
+  Const        r19, "b"
+  SetIndex     r18, r19, r8
+L3:
+  // return f
+  Return       r2
+
+  // fun cfPi(nTerms: int): list<map<string, int>> {
+func cfPi (regs=22)
+  // var f: list<map<string, int>> = []
+  Const        r1, []
+  Move         r2, r1
+  // var n = 0
+  Const        r3, 0
+  Move         r4, r3
+L1:
+  // while n < nTerms {
+  Less         r5, r4, r0
+  JumpIfFalse  r5, L0
+  // let g = 2 * n - 1
+  Const        r6, 2
+  MulInt       r7, r6, r4
+  Const        r8, 1
+  SubInt       r9, r7, r8
+  Move         r10, r9
+  // f = append(f, newTerm(6, g * g))
+  Const        r13, 6
+  Move         r11, r13
+  MulInt       r14, r10, r10
+  Move         r12, r14
+  Call2        r15, newTerm, r11, r12
+  Append       r16, r2, r15
+  Move         r2, r16
+  // n = n + 1
+  Const        r8, 1
+  AddInt       r17, r4, r8
+  Move         r4, r17
+  // while n < nTerms {
+  Jump         L1
+L0:
+  // if nTerms > 0 { f[0]["a"] = 3 }
+  Const        r3, 0
+  Less         r18, r3, r0
+  JumpIfFalse  r18, L2
+  Const        r3, 0
+  Index        r19, r2, r3
+  Const        r20, 3
+  Const        r21, "a"
+  SetIndex     r19, r21, r20
+L2:
+  // return f
+  Return       r2
+
+  // fun real(f: list<map<string, int>>): float {
+func real (regs=26)
+  // var r = 0.0
+  Const        r1, 0.0
+  Move         r2, r1
+  // var i = len(f) - 1
+  Len          r3, r0
+  Const        r4, 1
+  SubInt       r5, r3, r4
+  Move         r6, r5
+L1:
+  // while i > 0 {
+  Const        r7, 0
+  LessInt      r8, r7, r6
+  JumpIfFalse  r8, L0
+  // r = (f[i]["b"] as float) / ((f[i]["a"] as float) + r)
+  Index        r9, r0, r6
+  Const        r10, "b"
+  Index        r11, r9, r10
+  Cast         r12, r11, float
+  Index        r13, r0, r6
+  Const        r14, "a"
+  Index        r15, r13, r14
+  Cast         r16, r15, float
+  AddFloat     r17, r16, r2
+  DivFloat     r18, r12, r17
+  Move         r2, r18
+  // i = i - 1
+  Const        r4, 1
+  SubInt       r19, r6, r4
+  Move         r6, r19
+  // while i > 0 {
+  Jump         L1
+L0:
+  // if len(f) > 0 { r = r + (f[0]["a"] as float) }
+  Len          r20, r0
+  Const        r7, 0
+  LessInt      r21, r7, r20
+  JumpIfFalse  r21, L2
+  Const        r7, 0
+  Index        r22, r0, r7
+  Const        r14, "a"
+  Index        r23, r22, r14
+  Cast         r24, r23, float
+  AddFloat     r25, r2, r24
+  Move         r2, r25
+L2:
+  // return r
+  Return       r2
+
+  // fun main() {
+func main (regs=22)
+  // print("sqrt2: " + str(real(cfSqrt2(20))))
+  Const        r0, "sqrt2: "
+  Const        r3, 20
+  Move         r2, r3
+  Call         r4, cfSqrt2, r2
+  Move         r1, r4
+  Call         r5, real, r1
+  Str          r6, r5
+  Add          r7, r0, r6
+  Print        r7
+  // print("nap:   " + str(real(cfNap(20))))
+  Const        r8, "nap:   "
+  Const        r3, 20
+  Move         r10, r3
+  Call         r11, cfNap, r10
+  Move         r9, r11
+  Call         r12, real, r9
+  Str          r13, r12
+  Add          r14, r8, r13
+  Print        r14
+  // print("pi:    " + str(real(cfPi(20))))
+  Const        r15, "pi:    "
+  Const        r3, 20
+  Move         r17, r3
+  Call         r18, cfPi, r17
+  Move         r16, r18
+  Call         r19, real, r16
+  Str          r20, r19
+  Add          r21, r15, r20
+  Print        r21
+  Return       r0
---FILE---
@@ -0,0 +1,173 @@
+func main (regs=1)
+  // main()
+  Call         r0, main, 
+  Return       r0
+
+  // fun gcd(a: int, b: int): int {
+func gcd (regs=12)
+  // var x = a
+  Move         r2, r0
+  // if x < 0 { x = -x }
+  Const        r3, 0
+  Less         r4, r2, r3
+  JumpIfFalse  r4, L0
+  Neg          r5, r2
+  Move         r2, r5
+L0:
+  // var y = b
+  Move         r6, r1
+  // if y < 0 { y = -y }
+  Const        r3, 0
+  Less         r7, r6, r3
+  JumpIfFalse  r7, L1
+  Neg          r8, r6
+  Move         r6, r8
+L1:
+  // while y != 0 {
+  Const        r3, 0
+  NotEqual     r9, r6, r3
+  JumpIfFalse  r9, L2
+  // let t = x % y
+  Mod          r10, r2, r6
+  Move         r11, r10
+  // x = y
+  Move         r2, r6
+  // y = t
+  Move         r6, r11
+  // while y != 0 {
+  Jump         L1
+L2:
+  // return x
+  Return       r2
+
+  // fun parseRational(s: string): map<string, int> {
+func parseRational (regs=47)
+  // var intPart = 0
+  Const        r1, 0
+  Move         r2, r1
+  // var fracPart = 0
+  Const        r1, 0
+  Move         r3, r1
+  // var denom = 1
+  Const        r4, 1
+  Move         r5, r4
+  // var afterDot = false
+  Const        r6, false
+  Move         r7, r6
+  // var i = 0
+  Const        r1, 0
+  Move         r8, r1
+L4:
+  // while i < len(s) {
+  Len          r9, r0
+  LessInt      r10, r8, r9
+  JumpIfFalse  r10, L0
+  // let ch = substring(s, i, i+1)
+  Const        r4, 1
+  AddInt       r11, r8, r4
+  Slice        r12, r0, r8, r11
+  Move         r13, r12
+  // if ch == "." {
+  Const        r14, "."
+  Equal        r15, r13, r14
+  JumpIfFalse  r15, L1
+  // afterDot = true
+  Const        r16, true
+  Move         r7, r16
+  // if ch == "." {
+  Jump         L2
+L1:
+  // let d = int(ch) - int("0")
+  Sub          r19, r17, r18
+  Move         r20, r19
+  // if !afterDot {
+  Not          r21, r7
+  JumpIfFalse  r21, L3
+  // intPart = intPart * 10 + d
+  Const        r22, 10
+  MulInt       r23, r2, r22
+  Add          r24, r23, r20
+  Move         r2, r24
+  // if !afterDot {
+  Jump         L2
+L3:
+  // fracPart = fracPart * 10 + d
+  Const        r22, 10
+  MulInt       r25, r3, r22
+  Add          r26, r25, r20
+  Move         r3, r26
+  // denom = denom * 10
+  Const        r22, 10
+  MulInt       r27, r5, r22
+  Move         r5, r27
+L2:
+  // i = i + 1
+  Const        r4, 1
+  AddInt       r28, r8, r4
+  Move         r8, r28
+  // while i < len(s) {
+  Jump         L4
+L0:
+  // var num = intPart * denom + fracPart
+  Mul          r29, r2, r5
+  Add          r30, r29, r3
+  Move         r31, r30
+  // let g = gcd(num, denom)
+  Move         r32, r31
+  Move         r33, r5
+  Call2        r34, gcd, r32, r33
+  Move         r35, r34
+  // return {"num": (num / g) as int, "den": (denom / g) as int}
+  Const        r36, "num"
+  Div          r37, r31, r35
+  Cast         r38, r37, int
+  Const        r39, "den"
+  Div          r40, r5, r35
+  Cast         r41, r40, int
+  Move         r42, r36
+  Move         r43, r38
+  Move         r44, r39
+  Move         r45, r41
+  MakeMap      r46, 2, r42
+  Return       r46
+
+  // fun main() {
+func main (regs=26)
+  // let inputs = ["0.9054054", "0.518518", "0.75"]
+  Const        r0, ["0.9054054", "0.518518", "0.75"]
+  Move         r1, r0
+  // for s in inputs {
+  Const        r2, ["0.9054054", "0.518518", "0.75"]
+  IterPrep     r3, r2
+  Len          r4, r3
+  Const        r5, 0
+L1:
+  LessInt      r6, r5, r4
+  JumpIfFalse  r6, L0
+  Index        r7, r3, r5
+  Move         r8, r7
+  // let r = parseRational(s)
+  Move         r9, r8
+  Call         r10, parseRational, r9
+  Move         r11, r10
+  // print(s + " = " + str(r["num"]) + "/" + str(r["den"]))
+  Const        r12, " = "
+  Add          r13, r8, r12
+  Const        r14, "num"
+  Index        r15, r11, r14
+  Str          r16, r15
+  Add          r17, r13, r16
+  Const        r18, "/"
+  Add          r19, r17, r18
+  Const        r20, "den"
+  Index        r21, r11, r20
+  Str          r22, r21
+  Add          r23, r19, r22
+  Print        r23
+  // for s in inputs {
+  Const        r24, 1
+  AddInt       r25, r5, r24
+  Move         r5, r25
+  Jump         L1
+L0:
+  Return       r0
---FILE---
@@ -1,332 +1,332 @@
-1 100-doors-2.mochi
-2 100-doors-3.mochi
-3 100-doors.mochi
-4 100-prisoners.mochi
-5 15-puzzle-game.mochi
-6 15-puzzle-solver.mochi
-7 2048.mochi
-8 21-game.mochi
-9 24-game-solve.mochi
-10 24-game.mochi
-11 4-rings-or-4-squares-puzzle.mochi
-12 9-billion-names-of-god-the-integer.mochi
-13 99-bottles-of-beer-2.mochi
-14 99-bottles-of-beer.mochi
-15 DNS-query.mochi
-16 Duffinian-numbers.mochi
-17 a+b.mochi
-18 abbreviations-automatic.mochi
-19 abbreviations-easy.mochi
-20 abbreviations-simple.mochi
-21 abc-problem.mochi
-22 abelian-sandpile-model-identity.mochi
-23 abelian-sandpile-model.mochi
-24 abstract-type.mochi
-25 abundant-deficient-and-perfect-number-classifications.mochi
-26 abundant-odd-numbers.mochi
-27 accumulator-factory.mochi
-28 achilles-numbers.mochi
-29 ackermann-function-2.mochi
-30 ackermann-function-3.mochi
-31 ackermann-function.mochi
-32 active-directory-connect.mochi
-33 active-directory-search-for-a-user.mochi
-34 active-object.mochi
-35 add-a-variable-to-a-class-instance-at-runtime.mochi
-36 additive-primes.mochi
-37 address-of-a-variable.mochi
-38 adfgvx-cipher.mochi
-39 aks-test-for-primes.mochi
-40 algebraic-data-types.mochi
-41 align-columns.mochi
-42 aliquot-sequence-classifications.mochi
-43 almkvist-giullera-formula-for-pi.mochi
-44 almost-prime.mochi
-45 amb.mochi
-46 amicable-pairs.mochi
-47 anagrams-deranged-anagrams.mochi
-48 anagrams.mochi
-49 angle-difference-between-two-bearings-1.mochi
-50 angle-difference-between-two-bearings-2.mochi
-51 angles-geometric-normalization-and-conversion.mochi
-52 animate-a-pendulum.mochi
-53 animation.mochi
-54 anonymous-recursion-1.mochi
-55 anonymous-recursion-2.mochi
-56 anonymous-recursion.mochi
-57 anti-primes.mochi
-58 append-a-record-to-the-end-of-a-text-file.mochi
-59 apply-a-callback-to-an-array-1.mochi
-60 apply-a-callback-to-an-array-2.mochi
-61 apply-a-digital-filter-direct-form-ii-transposed-.mochi
-62 approximate-equality.mochi
-63 arbitrary-precision-integers-included-.mochi
-64 archimedean-spiral.mochi
-65 arena-storage-pool.mochi
-66 arithmetic-complex.mochi
-67 arithmetic-derivative.mochi
-68 arithmetic-evaluation.mochi
-69 arithmetic-geometric-mean-calculate-pi.mochi
-70 arithmetic-geometric-mean.mochi
-71 arithmetic-integer-1.mochi
-72 arithmetic-integer-2.mochi
-73 arithmetic-numbers.mochi
-74 arithmetic-rational.mochi
-75 array-concatenation.mochi
-76 array-length.mochi
-77 arrays.mochi
-78 ascending-primes.mochi
-79 ascii-art-diagram-converter.mochi
-80 assertions.mochi
-81 associative-array-creation.mochi
-82 associative-array-iteration.mochi
-83 associative-array-merging.mochi
-84 atomic-updates.mochi
-85 attractive-numbers.mochi
-86 average-loop-length.mochi
-87 averages-arithmetic-mean.mochi
-88 averages-mean-time-of-day.mochi
-89 averages-median-1.mochi
-90 averages-median-2.mochi
-91 averages-median-3.mochi
-92 averages-mode.mochi
-93 averages-pythagorean-means.mochi
-94 averages-root-mean-square.mochi
-95 averages-simple-moving-average.mochi
-96 avl-tree.mochi
-97 b-zier-curves-intersections.mochi
-98 babbage-problem.mochi
-99 babylonian-spiral.mochi
-100 balanced-brackets.mochi
-101 balanced-ternary.mochi
-102 barnsley-fern.mochi
-103 base64-decode-data.mochi
-104 bell-numbers.mochi
-105 benfords-law.mochi
-106 bernoulli-numbers.mochi
-107 best-shuffle.mochi
-108 bifid-cipher.mochi
-109 bin-given-limits.mochi
-110 binary-digits.mochi
-111 binary-search.mochi
-112 binary-strings.mochi
-113 bioinformatics-base-count.mochi
-114 bioinformatics-global-alignment.mochi
-115 bioinformatics-sequence-mutation.mochi
-116 biorhythms.mochi
-117 bitcoin-address-validation.mochi
-118 bitmap-b-zier-curves-cubic.mochi
-119 bitmap-b-zier-curves-quadratic.mochi
-120 bitmap-bresenhams-line-algorithm.mochi
-121 bitmap-flood-fill.mochi
-122 bitmap-histogram.mochi
-123 bitmap-midpoint-circle-algorithm.mochi
-124 bitmap-ppm-conversion-through-a-pipe.mochi
-125 bitmap-read-a-ppm-file.mochi
-126 bitmap-read-an-image-through-a-pipe.mochi
-127 bitmap-write-a-ppm-file.mochi
-128 bitmap.mochi
-129 bitwise-io-1.mochi
-130 bitwise-io-2.mochi
-131 bitwise-operations.mochi
-132 blum-integer.mochi
-133 boolean-values.mochi
-134 box-the-compass.mochi
-135 boyer-moore-string-search.mochi
-136 brazilian-numbers.mochi
-137 break-oo-privacy.mochi
-138 brilliant-numbers.mochi
-139 brownian-tree.mochi
-140 bulls-and-cows-player.mochi
-141 bulls-and-cows.mochi
-142 burrows-wheeler-transform.mochi
-143 caesar-cipher-1.mochi
-144 caesar-cipher-2.mochi
-145 calculating-the-value-of-e.mochi
-146 calendar---for-real-programmers-1.mochi
-147 calendar---for-real-programmers-2.mochi
-148 calendar.mochi
-149 calkin-wilf-sequence.mochi
-150 call-a-foreign-language-function.mochi
-151 call-a-function-1.mochi
-152 call-a-function-10.mochi
-153 call-a-function-11.mochi
-154 call-a-function-12.mochi
-155 call-a-function-2.mochi
-156 call-a-function-3.mochi
-157 call-a-function-4.mochi
-158 call-a-function-5.mochi
-159 call-a-function-6.mochi
-160 call-a-function-7.mochi
-161 call-a-function-8.mochi
-162 call-a-function-9.mochi
-163 call-an-object-method-1.mochi
-164 call-an-object-method-2.mochi
-165 call-an-object-method-3.mochi
-166 call-an-object-method.mochi
-167 camel-case-and-snake-case.mochi
-168 canny-edge-detector.mochi
-169 canonicalize-cidr.mochi
-170 cantor-set.mochi
-171 carmichael-3-strong-pseudoprimes.mochi
-172 cartesian-product-of-two-or-more-lists-1.mochi
-173 cartesian-product-of-two-or-more-lists-2.mochi
-174 cartesian-product-of-two-or-more-lists-3.mochi
-175 cartesian-product-of-two-or-more-lists-4.mochi
-176 case-sensitivity-of-identifiers.mochi
-177 casting-out-nines.mochi
-178 catalan-numbers-1.mochi
-179 catalan-numbers-2.mochi
-180 catalan-numbers-pascals-triangle.mochi
-181 catamorphism.mochi
-182 catmull-clark-subdivision-surface.mochi
-183 chaocipher.mochi
-184 chaos-game.mochi
-185 character-codes-1.mochi
-186 character-codes-2.mochi
-187 character-codes-3.mochi
-188 character-codes-4.mochi
-189 character-codes-5.mochi
-190 chat-server.mochi
-191 check-machin-like-formulas.mochi
-192 check-that-file-exists.mochi
-193 checkpoint-synchronization-1.mochi
-194 checkpoint-synchronization-2.mochi
-195 checkpoint-synchronization-3.mochi
-196 checkpoint-synchronization-4.mochi
-197 chernicks-carmichael-numbers.mochi
-198 cheryls-birthday.mochi
-199 chinese-remainder-theorem.mochi
-200 chinese-zodiac.mochi
-201 cholesky-decomposition-1.mochi
-202 cholesky-decomposition.mochi
-203 chowla-numbers.mochi
-204 church-numerals-1.mochi
-205 church-numerals-2.mochi
-206 circles-of-given-radius-through-two-points.mochi
-207 circular-primes.mochi
-208 cistercian-numerals.mochi
-209 comma-quibbling.mochi
-210 compiler-virtual-machine-interpreter.mochi
-211 composite-numbers-k-with-no-single-digit-factors-whose-factors-are-all-substrings-of-k.mochi
-212 compound-data-type.mochi
-213 concurrent-computing-1.mochi
-214 concurrent-computing-2.mochi
-215 concurrent-computing-3.mochi
-216 conditional-structures-1.mochi
-217 conditional-structures-10.mochi
-218 conditional-structures-2.mochi
-219 conditional-structures-3.mochi
-220 conditional-structures-4.mochi
-221 conditional-structures-5.mochi
-222 conditional-structures-6.mochi
-223 conditional-structures-7.mochi
-224 conditional-structures-8.mochi
-225 conditional-structures-9.mochi
-226 consecutive-primes-with-ascending-or-descending-differences.mochi
-227 constrained-genericity-1.mochi
-228 constrained-genericity-2.mochi
-229 constrained-genericity-3.mochi
-230 constrained-genericity-4.mochi
-231 constrained-random-points-on-a-circle-1.mochi
-232 constrained-random-points-on-a-circle-2.mochi
-233 continued-fraction.mochi
-234 convert-decimal-number-to-rational.mochi
-235 convert-seconds-to-compound-duration.mochi
-236 convex-hull.mochi
-237 conways-game-of-life.mochi
-238 copy-a-string-1.mochi
-239 copy-a-string-2.mochi
-240 copy-stdin-to-stdout-1.mochi
-241 copy-stdin-to-stdout-2.mochi
-242 count-in-factors.mochi
-243 count-in-octal-1.mochi
-244 count-in-octal-2.mochi
-245 count-in-octal-3.mochi
-246 count-in-octal-4.mochi
-247 count-occurrences-of-a-substring.mochi
-248 count-the-coins-1.mochi
-249 count-the-coins-2.mochi
-250 cramers-rule.mochi
-251 crc-32-1.mochi
-252 crc-32-2.mochi
-253 create-a-file-on-magnetic-tape.mochi
-254 create-a-file.mochi
-255 create-a-two-dimensional-array-at-runtime-1.mochi
-256 create-an-html-table.mochi
-257 create-an-object-at-a-given-address.mochi
-258 csv-data-manipulation.mochi
-259 csv-to-html-translation-1.mochi
-260 csv-to-html-translation-2.mochi
-261 csv-to-html-translation-3.mochi
-262 csv-to-html-translation-4.mochi
-263 csv-to-html-translation-5.mochi
-264 cuban-primes.mochi
-265 cullen-and-woodall-numbers.mochi
-266 cumulative-standard-deviation.mochi
-267 currency.mochi
-268 currying.mochi
-269 curzon-numbers.mochi
-270 cusip.mochi
-271 cyclops-numbers.mochi
-272 damm-algorithm.mochi
-273 date-format.mochi
-274 date-manipulation.mochi
-275 day-of-the-week.mochi
-276 de-bruijn-sequences.mochi
-277 deal-cards-for-freecell.mochi
-278 death-star.mochi
-279 deceptive-numbers.mochi
-280 deconvolution-1d-2.mochi
-281 deconvolution-1d-3.mochi
-282 deconvolution-1d.mochi
-283 deepcopy-1.mochi
-284 define-a-primitive-data-type.mochi
-285 delegates.mochi
-286 demings-funnel.mochi
-287 department-numbers.mochi
-288 descending-primes.mochi
-289 detect-division-by-zero.mochi
-290 determine-if-a-string-has-all-the-same-characters.mochi
-291 determine-if-a-string-has-all-unique-characters.mochi
-292 determine-if-a-string-is-collapsible.mochi
-293 determine-if-a-string-is-numeric-1.mochi
-294 determine-if-a-string-is-numeric-2.mochi
-295 determine-if-a-string-is-squeezable.mochi
-296 determine-if-only-one-instance-is-running.mochi
-297 determine-if-two-triangles-overlap.mochi
-298 determine-sentence-type.mochi
-299 dice-game-probabilities-1.mochi
-300 dice-game-probabilities-2.mochi
-301 digital-root-multiplicative-digital-root.mochi
-302 dijkstras-algorithm.mochi
-303 dinesmans-multiple-dwelling-problem.mochi
-304 dining-philosophers-1.mochi
-305 dining-philosophers-2.mochi
-306 disarium-numbers.mochi
-307 discordian-date.mochi
-308 display-a-linear-combination.mochi
-309 display-an-outline-as-a-nested-table.mochi
-310 distance-and-bearing.mochi
-311 distributed-programming.mochi
-312 diversity-prediction-theorem.mochi
-313 documentation.mochi
-314 doomsday-rule.mochi
-315 dot-product.mochi
-316 doubly-linked-list-definition-1.mochi
-317 doubly-linked-list-definition-2.mochi
-318 doubly-linked-list-element-definition.mochi
-319 doubly-linked-list-traversal.mochi
-320 dragon-curve.mochi
-321 draw-a-clock.mochi
-322 draw-a-cuboid.mochi
-323 draw-a-pixel-1.mochi
-324 draw-a-rotating-cube.mochi
-325 draw-a-sphere.mochi
-326 dutch-national-flag-problem.mochi
-327 dynamic-variable-names.mochi
-328 earliest-difference-between-prime-gaps.mochi
-329 eban-numbers.mochi
-330 echo-server.mochi
-331 ekg-sequence-convergence.mochi
-332 md5.mochi
+     1	100-doors-2.mochi
+     2	100-doors-3.mochi
+     3	100-doors.mochi
+     4	100-prisoners.mochi
+     5	15-puzzle-game.mochi
+     6	15-puzzle-solver.mochi
+     7	2048.mochi
+     8	21-game.mochi
+     9	24-game-solve.mochi
+    10	24-game.mochi
+    11	4-rings-or-4-squares-puzzle.mochi
+    12	9-billion-names-of-god-the-integer.mochi
+    13	99-bottles-of-beer-2.mochi
+    14	99-bottles-of-beer.mochi
+    15	DNS-query.mochi
+    16	Duffinian-numbers.mochi
+    17	a+b.mochi
+    18	abbreviations-automatic.mochi
+    19	abbreviations-easy.mochi
+    20	abbreviations-simple.mochi
+    21	abc-problem.mochi
+    22	abelian-sandpile-model-identity.mochi
+    23	abelian-sandpile-model.mochi
+    24	abstract-type.mochi
+    25	abundant-deficient-and-perfect-number-classifications.mochi
+    26	abundant-odd-numbers.mochi
+    27	accumulator-factory.mochi
+    28	achilles-numbers.mochi
+    29	ackermann-function-2.mochi
+    30	ackermann-function-3.mochi
+    31	ackermann-function.mochi
+    32	active-directory-connect.mochi
+    33	active-directory-search-for-a-user.mochi
+    34	active-object.mochi
+    35	add-a-variable-to-a-class-instance-at-runtime.mochi
+    36	additive-primes.mochi
+    37	address-of-a-variable.mochi
+    38	adfgvx-cipher.mochi
+    39	aks-test-for-primes.mochi
+    40	algebraic-data-types.mochi
+    41	align-columns.mochi
+    42	aliquot-sequence-classifications.mochi
+    43	almkvist-giullera-formula-for-pi.mochi
+    44	almost-prime.mochi
+    45	amb.mochi
+    46	amicable-pairs.mochi
+    47	anagrams-deranged-anagrams.mochi
+    48	anagrams.mochi
+    49	angle-difference-between-two-bearings-1.mochi
+    50	angle-difference-between-two-bearings-2.mochi
+    51	angles-geometric-normalization-and-conversion.mochi
+    52	animate-a-pendulum.mochi
+    53	animation.mochi
+    54	anonymous-recursion-1.mochi
+    55	anonymous-recursion-2.mochi
+    56	anonymous-recursion.mochi
+    57	anti-primes.mochi
+    58	append-a-record-to-the-end-of-a-text-file.mochi
+    59	apply-a-callback-to-an-array-1.mochi
+    60	apply-a-callback-to-an-array-2.mochi
+    61	apply-a-digital-filter-direct-form-ii-transposed-.mochi
+    62	approximate-equality.mochi
+    63	arbitrary-precision-integers-included-.mochi
+    64	archimedean-spiral.mochi
+    65	arena-storage-pool.mochi
+    66	arithmetic-complex.mochi
+    67	arithmetic-derivative.mochi
+    68	arithmetic-evaluation.mochi
+    69	arithmetic-geometric-mean-calculate-pi.mochi
+    70	arithmetic-geometric-mean.mochi
+    71	arithmetic-integer-1.mochi
+    72	arithmetic-integer-2.mochi
+    73	arithmetic-numbers.mochi
+    74	arithmetic-rational.mochi
+    75	array-concatenation.mochi
+    76	array-length.mochi
+    77	arrays.mochi
+    78	ascending-primes.mochi
+    79	ascii-art-diagram-converter.mochi
+    80	assertions.mochi
+    81	associative-array-creation.mochi
+    82	associative-array-iteration.mochi
+    83	associative-array-merging.mochi
+    84	atomic-updates.mochi
+    85	attractive-numbers.mochi
+    86	average-loop-length.mochi
+    87	averages-arithmetic-mean.mochi
+    88	averages-mean-time-of-day.mochi
+    89	averages-median-1.mochi
+    90	averages-median-2.mochi
+    91	averages-median-3.mochi
+    92	averages-mode.mochi
+    93	averages-pythagorean-means.mochi
+    94	averages-root-mean-square.mochi
+    95	averages-simple-moving-average.mochi
+    96	avl-tree.mochi
+    97	b-zier-curves-intersections.mochi
+    98	babbage-problem.mochi
+    99	babylonian-spiral.mochi
+   100	balanced-brackets.mochi
+   101	balanced-ternary.mochi
+   102	barnsley-fern.mochi
+   103	base64-decode-data.mochi
+   104	bell-numbers.mochi
+   105	benfords-law.mochi
+   106	bernoulli-numbers.mochi
+   107	best-shuffle.mochi
+   108	bifid-cipher.mochi
+   109	bin-given-limits.mochi
+   110	binary-digits.mochi
+   111	binary-search.mochi
+   112	binary-strings.mochi
+   113	bioinformatics-base-count.mochi
+   114	bioinformatics-global-alignment.mochi
+   115	bioinformatics-sequence-mutation.mochi
+   116	biorhythms.mochi
+   117	bitcoin-address-validation.mochi
+   118	bitmap-b-zier-curves-cubic.mochi
+   119	bitmap-b-zier-curves-quadratic.mochi
+   120	bitmap-bresenhams-line-algorithm.mochi
+   121	bitmap-flood-fill.mochi
+   122	bitmap-histogram.mochi
+   123	bitmap-midpoint-circle-algorithm.mochi
+   124	bitmap-ppm-conversion-through-a-pipe.mochi
+   125	bitmap-read-a-ppm-file.mochi
+   126	bitmap-read-an-image-through-a-pipe.mochi
+   127	bitmap-write-a-ppm-file.mochi
+   128	bitmap.mochi
+   129	bitwise-io-1.mochi
+   130	bitwise-io-2.mochi
+   131	bitwise-operations.mochi
+   132	blum-integer.mochi
+   133	boolean-values.mochi
+   134	box-the-compass.mochi
+   135	boyer-moore-string-search.mochi
+   136	brazilian-numbers.mochi
+   137	break-oo-privacy.mochi
+   138	brilliant-numbers.mochi
+   139	brownian-tree.mochi
+   140	bulls-and-cows-player.mochi
+   141	bulls-and-cows.mochi
+   142	burrows-wheeler-transform.mochi
+   143	caesar-cipher-1.mochi
+   144	caesar-cipher-2.mochi
+   145	calculating-the-value-of-e.mochi
+   146	calendar---for-real-programmers-1.mochi
+   147	calendar---for-real-programmers-2.mochi
+   148	calendar.mochi
+   149	calkin-wilf-sequence.mochi
+   150	call-a-foreign-language-function.mochi
+   151	call-a-function-1.mochi
+   152	call-a-function-10.mochi
+   153	call-a-function-11.mochi
+   154	call-a-function-12.mochi
+   155	call-a-function-2.mochi
+   156	call-a-function-3.mochi
+   157	call-a-function-4.mochi
+   158	call-a-function-5.mochi
+   159	call-a-function-6.mochi
+   160	call-a-function-7.mochi
+   161	call-a-function-8.mochi
+   162	call-a-function-9.mochi
+   163	call-an-object-method-1.mochi
+   164	call-an-object-method-2.mochi
+   165	call-an-object-method-3.mochi
+   166	call-an-object-method.mochi
+   167	camel-case-and-snake-case.mochi
+   168	canny-edge-detector.mochi
+   169	canonicalize-cidr.mochi
+   170	cantor-set.mochi
+   171	carmichael-3-strong-pseudoprimes.mochi
+   172	cartesian-product-of-two-or-more-lists-1.mochi
+   173	cartesian-product-of-two-or-more-lists-2.mochi
+   174	cartesian-product-of-two-or-more-lists-3.mochi
+   175	cartesian-product-of-two-or-more-lists-4.mochi
+   176	case-sensitivity-of-identifiers.mochi
+   177	casting-out-nines.mochi
+   178	catalan-numbers-1.mochi
+   179	catalan-numbers-2.mochi
+   180	catalan-numbers-pascals-triangle.mochi
+   181	catamorphism.mochi
+   182	catmull-clark-subdivision-surface.mochi
+   183	chaocipher.mochi
+   184	chaos-game.mochi
+   185	character-codes-1.mochi
+   186	character-codes-2.mochi
+   187	character-codes-3.mochi
+   188	character-codes-4.mochi
+   189	character-codes-5.mochi
+   190	chat-server.mochi
+   191	check-machin-like-formulas.mochi
+   192	check-that-file-exists.mochi
+   193	checkpoint-synchronization-1.mochi
+   194	checkpoint-synchronization-2.mochi
+   195	checkpoint-synchronization-3.mochi
+   196	checkpoint-synchronization-4.mochi
+   197	chernicks-carmichael-numbers.mochi
+   198	cheryls-birthday.mochi
+   199	chinese-remainder-theorem.mochi
+   200	chinese-zodiac.mochi
+   201	cholesky-decomposition-1.mochi
+   202	cholesky-decomposition.mochi
+   203	chowla-numbers.mochi
+   204	church-numerals-1.mochi
+   205	church-numerals-2.mochi
+   206	circles-of-given-radius-through-two-points.mochi
+   207	circular-primes.mochi
+   208	cistercian-numerals.mochi
+   209	comma-quibbling.mochi
+   210	compiler-virtual-machine-interpreter.mochi
+   211	composite-numbers-k-with-no-single-digit-factors-whose-factors-are-all-substrings-of-k.mochi
+   212	compound-data-type.mochi
+   213	concurrent-computing-1.mochi
+   214	concurrent-computing-2.mochi
+   215	concurrent-computing-3.mochi
+   216	conditional-structures-1.mochi
+   217	conditional-structures-10.mochi
+   218	conditional-structures-2.mochi
+   219	conditional-structures-3.mochi
+   220	conditional-structures-4.mochi
+   221	conditional-structures-5.mochi
+   222	conditional-structures-6.mochi
+   223	conditional-structures-7.mochi
+   224	conditional-structures-8.mochi
+   225	conditional-structures-9.mochi
+   226	consecutive-primes-with-ascending-or-descending-differences.mochi
+   227	constrained-genericity-1.mochi
+   228	constrained-genericity-2.mochi
+   229	constrained-genericity-3.mochi
+   230	constrained-genericity-4.mochi
+   231	constrained-random-points-on-a-circle-1.mochi
+   232	constrained-random-points-on-a-circle-2.mochi
+   233	continued-fraction.mochi
+   234	convert-decimal-number-to-rational.mochi
+   235	convert-seconds-to-compound-duration.mochi
+   236	convex-hull.mochi
+   237	conways-game-of-life.mochi
+   238	copy-a-string-1.mochi
+   239	copy-a-string-2.mochi
+   240	copy-stdin-to-stdout-1.mochi
+   241	copy-stdin-to-stdout-2.mochi
+   242	count-in-factors.mochi
+   243	count-in-octal-1.mochi
+   244	count-in-octal-2.mochi
+   245	count-in-octal-3.mochi
+   246	count-in-octal-4.mochi
+   247	count-occurrences-of-a-substring.mochi
+   248	count-the-coins-1.mochi
+   249	count-the-coins-2.mochi
+   250	cramers-rule.mochi
+   251	crc-32-1.mochi
+   252	crc-32-2.mochi
+   253	create-a-file-on-magnetic-tape.mochi
+   254	create-a-file.mochi
+   255	create-a-two-dimensional-array-at-runtime-1.mochi
+   256	create-an-html-table.mochi
+   257	create-an-object-at-a-given-address.mochi
+   258	csv-data-manipulation.mochi
+   259	csv-to-html-translation-1.mochi
+   260	csv-to-html-translation-2.mochi
+   261	csv-to-html-translation-3.mochi
+   262	csv-to-html-translation-4.mochi
+   263	csv-to-html-translation-5.mochi
+   264	cuban-primes.mochi
+   265	cullen-and-woodall-numbers.mochi
+   266	cumulative-standard-deviation.mochi
+   267	currency.mochi
+   268	currying.mochi
+   269	curzon-numbers.mochi
+   270	cusip.mochi
+   271	cyclops-numbers.mochi
+   272	damm-algorithm.mochi
+   273	date-format.mochi
+   274	date-manipulation.mochi
+   275	day-of-the-week.mochi
+   276	de-bruijn-sequences.mochi
+   277	deal-cards-for-freecell.mochi
+   278	death-star.mochi
+   279	deceptive-numbers.mochi
+   280	deconvolution-1d-2.mochi
+   281	deconvolution-1d-3.mochi
+   282	deconvolution-1d.mochi
+   283	deepcopy-1.mochi
+   284	define-a-primitive-data-type.mochi
+   285	delegates.mochi
+   286	demings-funnel.mochi
+   287	department-numbers.mochi
+   288	descending-primes.mochi
+   289	detect-division-by-zero.mochi
+   290	determine-if-a-string-has-all-the-same-characters.mochi
+   291	determine-if-a-string-has-all-unique-characters.mochi
+   292	determine-if-a-string-is-collapsible.mochi
+   293	determine-if-a-string-is-numeric-1.mochi
+   294	determine-if-a-string-is-numeric-2.mochi
+   295	determine-if-a-string-is-squeezable.mochi
+   296	determine-if-only-one-instance-is-running.mochi
+   297	determine-if-two-triangles-overlap.mochi
+   298	determine-sentence-type.mochi
+   299	dice-game-probabilities-1.mochi
+   300	dice-game-probabilities-2.mochi
+   301	digital-root-multiplicative-digital-root.mochi
+   302	dijkstras-algorithm.mochi
+   303	dinesmans-multiple-dwelling-problem.mochi
+   304	dining-philosophers-1.mochi
+   305	dining-philosophers-2.mochi
+   306	disarium-numbers.mochi
+   307	discordian-date.mochi
+   308	display-a-linear-combination.mochi
+   309	display-an-outline-as-a-nested-table.mochi
+   310	distance-and-bearing.mochi
+   311	distributed-programming.mochi
+   312	diversity-prediction-theorem.mochi
+   313	documentation.mochi
+   314	doomsday-rule.mochi
+   315	dot-product.mochi
+   316	doubly-linked-list-definition-1.mochi
+   317	doubly-linked-list-definition-2.mochi
+   318	doubly-linked-list-element-definition.mochi
+   319	doubly-linked-list-traversal.mochi
+   320	dragon-curve.mochi
+   321	draw-a-clock.mochi
+   322	draw-a-cuboid.mochi
+   323	draw-a-pixel-1.mochi
+   324	draw-a-rotating-cube.mochi
+   325	draw-a-sphere.mochi
+   326	dutch-national-flag-problem.mochi
+   327	dynamic-variable-names.mochi
+   328	earliest-difference-between-prime-gaps.mochi
+   329	eban-numbers.mochi
+   330	echo-server.mochi
+   331	ekg-sequence-convergence.mochi
+   332	md5.mochi

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The PR description states generating VM outputs and benchmarks for indices 230-233, and the code patches show exactly that - new .ir and .bench files for those four indices, plus updates to ROSETTA.md checklist and regenerated index files matching the described changes.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The commit message accurately describes updating rosetta VM outputs, and the implementation matches perfectly - generates runtime outputs and benchmarks for indices 230-233 as specified, updates the checklist documentation, and regenerates alphabetical index files with proper formatting.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR message accurately describes the code changes with complete alignment between the described task and the actual implementation.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
