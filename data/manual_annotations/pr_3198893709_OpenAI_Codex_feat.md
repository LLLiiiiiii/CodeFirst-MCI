# PR Annotation: 3198893709

## 📊 PR Metadata

- **PR ID:** 3198893709
- **PR Number:** #4852
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/mochilang/mochi/pull/4852

## 📈 Code Change Statistics

- **Files Changed:** 21
  - Source files: 3
  - Test files: 18
  - Doc files: 0
  - Config files: 0
- **Lines:** +190 / -214 (total churn: 404)
- **File types:** .error:6|.mochi:6|.out:6|.go:3

---

## 📝 PR Title

```
Improve SLT generation
```

## 📄 PR Description (Body)

```
## Summary
- handle NULLs and COALESCE in SLT generator
- detect `rowsort` cases when parsing SLT tests
- sort rows when evaluating `rowsort` queries
- regenerate select2 cases 2-10
- remove stale .error files

## Testing
- `go run ./cmd/mochi-slt gen --cases case2-case10 --files select2.test --run --out tests/dataset/slt/out`

------
https://chatgpt.com/codex/tasks/task_e_68665109c08c8320a706ec71d2fe5e7b
```

---

## 📁 Files Changed

tests/dataset/slt/out/select2/case10.error|tests/dataset/slt/out/select2/case10.mochi|tests/dataset/slt/out/select2/case10.out|tests/dataset/slt/out/select2/case2.error|tests/dataset/slt/out/select2/case2.mochi|tests/dataset/slt/out/select2/case2.out|tests/dataset/slt/out/select2/case3.error|tests/dataset/slt/out/select2/case3.mochi|tests/dataset/slt/out/select2/case3.out|tests/dataset/slt/out/select2/case5.error|tests/dataset/slt/out/select2/case5.mochi|tests/dataset/slt/out/select2/case5.out|tests/dataset/slt/out/select2/case7.error|tests/dataset/slt/out/select2/case7.mochi|tests/dataset/slt/out/select2/case7.out|tests/dataset/slt/out/select2/case9.error|tests/dataset/slt/out/select2/case9.mochi|tests/dataset/slt/out/select2/case9.out|tools/slt/logic/generate.go|tools/slt/logic/parser.go|tools/slt/logic/utils.go

---

## 🔧 Code Patches (Full Diffs)

@@ -1 +1,7 @@
-expect condition failed
+expect condition failed at :245: expect flatResult == [128, 3, 4, -3, 333, 385, 4, 136, 5, 2, 1, 111, 416, 2, 140, 6, 2, 1, 111, 428, 2, 196, 17, 3, -1, 555, 595, 3, 217, 20, 3, -2, 333, 652, 3, 226, 22, 3, -1, 555, 685, 3, 233, 23, 1, -2, 555, 698, 1, 248, 26, 2, -1, 444, 743, 2, null, 9, 3, null, 555, 475, 3]
+call graph: main
+stack trace:
+  main at :245
+    expect flatResult == [128, 3, 4, -3, 333, 385, 4, 136, 5, 2, 1, 111, 416, 2, 140, 6, 2, 1, 111, 428, 2, 196, 17, 3, -1, 555, 595, 3, 217, 20, 3, -2, 333, 652, 3, 226, 22, 3, -1, 555, 685, 3, 233, 23, 1, -2, 555, 698, 1, 248, 26, 2, -1, 444, 743, 2, null, 9, 3, null, 555, 475, 3]
+
+got: [null, 9, 3, null, 555, 475, 3, 128, 3, 4, -3, 333, 385, 4, 136, 5, 2, 1, 111, 416, 2, 140, 6, 2, 1, 111, 428, 2, 196, 17, 3, -1, 555, 595, 3, 217, 20, 3, -2, 333, 652, 3, 226, 22, 3, -1, 555, 685, 3, 233, 23, 1, -2, 555, 698, 1, 248, 26, 2, -1, 444, 743, 2]
---FILE---
@@ -225,10 +225,13 @@ let t1 = [
 
 /* SELECT d, (SELECT count(*) FROM t1 AS x WHERE x.b<t1.b), abs(b-c), c-d, CASE a+1 WHEN b THEN 111 WHEN c THEN 222 WHEN d THEN 333  WHEN e THEN 444 ELSE 555 END, a+b*2, b-c FROM t1 WHERE b>c AND (e>c OR e<d) */
 let result = from row in t1
-  where (row.b > row.c && ((row.e > row.c || row.e < row.d)))
+  where ((row.b != null && row.c != null && row.b > row.c) && (((row.e != null && row.c != null && row.e > row.c) || (row.e != null && row.d != null && row.e < row.d))))
+  order by [row.d, count(from x in t1
+  where (x.b != null && row.b != null && x.b < row.b)
+  select x), (if (if row.b == null || row.c == null { null } else { (row.b - row.c) }) == null { null } else if (if row.b == null || row.c == null { null } else { (row.b - row.c) }) < 0 { -((if row.b == null || row.c == null { null } else { (row.b - row.c) })) } else { (if row.b == null || row.c == null { null } else { (row.b - row.c) }) }), (if row.c == null || row.d == null { null } else { (row.c - row.d) }), (if (if row.a == null || 1 == null { null } else { (row.a + 1) }) == row.b { 111 } else { (if (if row.a == null || 1 == null { null } else { (row.a + 1) }) == row.c { 222 } else { (if (if row.a == null || 1 == null { null } else { (row.a + 1) }) == row.d { 333 } else { (if (if row.a == null || 1 == null { null } else { (row.a + 1) }) == row.e { 444 } else { 555 }) }) }) }), (if row.a == null || (if row.b == null || 2 == null { null } else { (row.b * 2) }) == null { null } else { (row.a + (if row.b == null || 2 == null { null } else { (row.b * 2) })) }), (if row.b == null || row.c == null { null } else { (row.b - row.c) })]
   select [row.d, count(from x in t1
-  where x.b < row.b
-  select x), (if (row.b - row.c) < 0 { -((row.b - row.c)) } else { (row.b - row.c) }), (row.c - row.d), (if (row.a + 1) == row.b { 111 } else { (if (row.a + 1) == row.c { 222 } else { (if (row.a + 1) == row.d { 333 } else { (if (row.a + 1) == row.e { 444 } else { 555 }) }) }) }), (row.a + (row.b * 2)), (row.b - row.c)]
+  where (x.b != null && row.b != null && x.b < row.b)
+  select x), (if (if row.b == null || row.c == null { null } else { (row.b - row.c) }) == null { null } else if (if row.b == null || row.c == null { null } else { (row.b - row.c) }) < 0 { -((if row.b == null || row.c == null { null } else { (row.b - row.c) })) } else { (if row.b == null || row.c == null { null } else { (row.b - row.c) }) }), (if row.c == null || row.d == null { null } else { (row.c - row.d) }), (if (if row.a == null || 1 == null { null } else { (row.a + 1) }) == row.b { 111 } else { (if (if row.a == null || 1 == null { null } else { (row.a + 1) }) == row.c { 222 } else { (if (if row.a == null || 1 == null { null } else { (row.a + 1) }) == row.d { 333 } else { (if (if row.a == null || 1 == null { null } else { (row.a + 1) }) == row.e { 444 } else { 555 }) }) }) }), (if row.a == null || (if row.b == null || 2 == null { null } else { (row.b * 2) }) == null { null } else { (row.a + (if row.b == null || 2 == null { null } else { (row.b * 2) })) }), (if row.b == null || row.c == null { null } else { (row.b - row.c) })]
 var flatResult = []
 for row in result {
   for x in row {
@@ -239,6 +242,6 @@ for x in flatResult {
   print(x)
 }
 test "case10" {
-  expect flatResult == [128, 3, 4, -3, 333, 385, 4, 140, 6, 2, 1, 111, 428, 2, null, 9, 3, null, 555, 475, 3, 196, 17, 3, -1, 555, 595, 3, 217, 20, 3, -2, 333, 652, 3, 226, 22, 3, -1, 555, 685, 3, 136, 5, 2, 1, 111, 416, 2, 233, 23, 1, -2, 555, 698, 1, 248, 26, 2, -1, 444, 743, 2]
+  expect flatResult == [128, 3, 4, -3, 333, 385, 4, 136, 5, 2, 1, 111, 416, 2, 140, 6, 2, 1, 111, 428, 2, 196, 17, 3, -1, 555, 595, 3, 217, 20, 3, -2, 333, 652, 3, 226, 22, 3, -1, 555, 685, 3, 233, 23, 1, -2, 555, 698, 1, 248, 26, 2, -1, 444, 743, 2, null, 9, 3, null, 555, 475, 3]
 }
 
---FILE---
@@ -1,80 +1,63 @@
-122
-5
-1
-1
-333
-369
-1
+null
+9
+3
+null
+555
+475
+3
 128
-6
+3
 4
 -3
 333
 385
 4
 136
-8
+5
 2
 1
 111
 416
 2
 140
-9
+6
 2
 1
 111
 428
 2
-<nil>
-12
-3
-155
-555
-475
-3
 196
-20
+17
 3
 -1
 555
 595
 3
 217
-23
+20
 3
 -2
 333
 652
 3
 226
-25
+22
 3
 -1
 555
 685
 3
 233
-26
+23
 1
 -2
 555
 698
 1
-238
-27
-236
--238
-555
-711
-236
 248
-29
+26
 2
 -1
 444
 743
 2
-call graph: main
-stack trace:
-  main:242
---FILE---
@@ -1,7 +1,7 @@
-expect condition failed at :240: expect flatResult == [109, 107, 105, 1, 333, 317, 1067, 132, 131, 130, 4, 333, 391, 1325, 146, 149, 145, 2, 444, 439, null, null, 153, 151, 1, 333, 455, null, 157, 159, 158, 3, 333, 475, null, 162, 163, 160, 1, 444, 483, 1622, 165, 168, 167, 1, 333, 502, null, 173, 174, 170, 2, 444, 514, 1714, 177, 179, 175, 1, 444, 529, null, 180, 182, 181, 3, 333, 544, 1828, 189, 188, 186, 1, 333, 560, 1861, 197, 199, 198, 3, 333, 595, 1964, 210, 213, 211, 3, 333, 635, 2125, 227, 229, 228, 3, 333, 685, 2264, 230, 234, 232, 1, 333, 698, 2323, 237, 239, 236, null, 444, 711, null, null, 243, 240, 4, 444, 723, null]
+expect condition failed at :241: expect flatResult == [109, 107, 105, 1, 333, 317, 1067, 132, 131, 130, 4, 333, 391, 1325, 146, 149, 145, 2, 444, 439, null, 157, 159, 158, 3, 333, 475, null, 162, 163, 160, 1, 444, 483, 1622, 165, 168, 167, 1, 333, 502, null, 173, 174, 170, 2, 444, 514, 1714, 177, 179, 175, 1, 444, 529, null, 180, 182, 181, 3, 333, 544, 1828, 189, 188, 186, 1, 333, 560, 1861, 197, 199, 198, 3, 333, 595, 1964, 210, 213, 211, 3, 333, 635, 2125, 227, 229, 228, 3, 333, 685, 2264, 230, 234, 232, 1, 333, 698, 2323, 237, 239, 236, null, 444, 711, null, null, 153, 151, 1, 333, 455, null, null, 243, 240, 4, 444, 723, null]
 call graph: main
 stack trace:
-  main at :240
-    expect flatResult == [109, 107, 105, 1, 333, 317, 1067, 132, 131, 130, 4, 333, 391, 1325, 146, 149, 145, 2, 444, 439, null, null, 153, 151, 1, 333, 455, null, 157, 159, 158, 3, 333, 475, null, 162, 163, 160, 1, 444, 483, 1622, 165, 168, 167, 1, 333, 502, null, 173, 174, 170, 2, 444, 514, 1714, 177, 179, 175, 1, 444, 529, null, 180, 182, 181, 3, 333, 544, 1828, 189, 188, 186, 1, 333, 560, 1861, 197, 199, 198, 3, 333, 595, 1964, 210, 213, 211, 3, 333, 635, 2125, 227, 229, 228, 3, 333, 685, 2264, 230, 234, 232, 1, 333, 698, 2323, 237, 239, 236, null, 444, 711, null, null, 243, 240, 4, 444, 723, null]
+  main at :241
+    expect flatResult == [109, 107, 105, 1, 333, 317, 1067, 132, 131, 130, 4, 333, 391, 1325, 146, 149, 145, 2, 444, 439, null, 157, 159, 158, 3, 333, 475, null, 162, 163, 160, 1, 444, 483, 1622, 165, 168, 167, 1, 333, 502, null, 173, 174, 170, 2, 444, 514, 1714, 177, 179, 175, 1, 444, 529, null, 180, 182, 181, 3, 333, 544, 1828, 189, 188, 186, 1, 333, 560, 1861, 197, 199, 198, 3, 333, 595, 1964, 210, 213, 211, 3, 333, 635, 2125, 227, 229, 228, 3, 333, 685, 2264, 230, 234, 232, 1, 333, 698, 2323, 237, 239, 236, null, 444, 711, null, null, 153, 151, 1, 333, 455, null, null, 243, 240, 4, 444, 723, null]
 
-got: [null, 104, null, 102, 444, 104, 814, 109, 107, 105, 1, 333, 317, 1067, 117, 115, null, 119, 444, 115, 936, 132, 131, 130, 4, 333, 391, 1325, 146, 149, 145, 2, 444, 439, 880, null, 153, 151, 1, 333, 455, 905, 157, 159, 158, 3, 333, 475, 940, 162, 163, 160, 1, 444, 483, 1622, 165, 168, 167, 1, 333, 502, 1000, 173, 174, 170, 2, 444, 514, 1714, 177, 179, 175, 1, 444, 529, 1057, 180, 182, 181, 3, 333, 544, 1828, 189, 188, 186, 1, 333, 560, 1861, 197, 199, 198, 3, 333, 595, 1964, 204, 201, null, 202, 444, 201, 1619, 210, 213, 211, 3, 333, 635, 2125, 227, 229, 228, 3, 333, 685, 2264, 230, 234, 232, 1, 333, 698, 2323, 237, 239, 236, 236, 444, 711, 1663, null, 243, 240, 4, 444, 723, 1455]
+got: [null, 153, 151, 1, 333, 455, null, null, 243, 240, 4, 444, 723, null, 109, 107, 105, 1, 333, 317, 1067, 132, 131, 130, 4, 333, 391, 1325, 146, 149, 145, 2, 444, 439, null, 157, 159, 158, 3, 333, 475, null, 162, 163, 160, 1, 444, 483, 1622, 165, 168, 167, 1, 333, 502, null, 173, 174, 170, 2, 444, 514, 1714, 177, 179, 175, 1, 444, 529, null, 180, 182, 181, 3, 333, 544, 1828, 189, 188, 186, 1, 333, 560, 1861, 197, 199, 198, 3, 333, 595, 1964, 210, 213, 211, 3, 333, 635, 2125, 227, 229, 228, 3, 333, 685, 2264, 230, 234, 232, 1, 333, 698, 2323, 237, 239, 236, null, 444, 711, null]
---FILE---
@@ -225,8 +225,9 @@ let t1 = [
 
 /* SELECT e, abs(a), b, abs(b-c), CASE WHEN a<b-3 THEN 111 WHEN a<=b THEN 222 WHEN a<b+3 THEN 333 ELSE 444 END, a+b*2, a+b*2+c*3+d*4 FROM t1 WHERE a>b */
 let result = from row in t1
-  where row.a > row.b
-  select [row.e, (if row.a < 0 { -(row.a) } else { row.a }), row.b, (if (row.b - row.c) < 0 { -((row.b - row.c)) } else { (row.b - row.c) }), (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), (row.a + (row.b * 2)), (((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4))]
+  where (row.a != null && row.b != null && row.a > row.b)
+  order by [row.e, (if row.a == null { null } else if row.a < 0 { -(row.a) } else { row.a }), row.b, (if (if row.b == null || row.c == null { null } else { (row.b - row.c) }) == null { null } else if (if row.b == null || row.c == null { null } else { (row.b - row.c) }) < 0 { -((if row.b == null || row.c == null { null } else { (row.b - row.c) })) } else { (if row.b == null || row.c == null { null } else { (row.b - row.c) }) }), (if (row.a != null && (if row.b == null || 3 == null { null } else { (row.b - 3) }) != null && row.a < (if row.b == null || 3 == null { null } else { (row.b - 3) })) { 111 } else { (if (row.a != null && row.b != null && row.a <= row.b) { 222 } else { (if (row.a != null && (if row.b == null || 3 == null { null } else { (row.b + 3) }) != null && row.a < (if row.b == null || 3 == null { null } else { (row.b + 3) })) { 333 } else { 444 }) }) }), (if row.a == null || (if row.b == null || 2 == null { null } else { (row.b * 2) }) == null { null } else { (row.a + (if row.b == null || 2 == null { null } else { (row.b * 2) })) }), (if (if (if row.a == null || (if row.b == null || 2 == null { null } else { (row.b * 2) }) == null { null } else { (row.a + (if row.b == null || 2 == null { null } else { (row.b * 2) })) }) == null || (if row.c == null || 3 == null { null } else { (row.c * 3) }) == null { null } else { ((if row.a == null || (if row.b == null || 2 == null { null } else { (row.b * 2) }) == null { null } else { (row.a + (if row.b == null || 2 == null { null } else { (row.b * 2) })) }) + (if row.c == null || 3 == null { null } else { (row.c * 3) })) }) == null || (if row.d == null || 4 == null { null } else { (row.d * 4) }) == null { null } else { ((if (if row.a == null || (if row.b == null || 2 == null { null } else { (row.b * 2) }) == null { null } else { (row.a + (if row.b == null || 2 == null { null } else { (row.b * 2) })) }) == null || (if row.c == null || 3 == null { null } else { (row.c * 3) }) == null { null } else { ((if row.a == null || (if row.b == null || 2 == null { null } else { (row.b * 2) }) == null { null } else { (row.a + (if row.b == null || 2 == null { null } else { (row.b * 2) })) }) + (if row.c == null || 3 == null { null } else { (row.c * 3) })) }) + (if row.d == null || 4 == null { null } else { (row.d * 4) })) })]
+  select [row.e, (if row.a == null { null } else if row.a < 0 { -(row.a) } else { row.a }), row.b, (if (if row.b == null || row.c == null { null } else { (row.b - row.c) }) == null { null } else if (if row.b == null || row.c == null { null } else { (row.b - row.c) }) < 0 { -((if row.b == null || row.c == null { null } else { (row.b - row.c) })) } else { (if row.b == null || row.c == null { null } else { (row.b - row.c) }) }), (if (row.a != null && (if row.b == null || 3 == null { null } else { (row.b - 3) }) != null && row.a < (if row.b == null || 3 == null { null } else { (row.b - 3) })) { 111 } else { (if (row.a != null && row.b != null && row.a <= row.b) { 222 } else { (if (row.a != null && (if row.b == null || 3 == null { null } else { (row.b + 3) }) != null && row.a < (if row.b == null || 3 == null { null } else { (row.b + 3) })) { 333 } else { 444 }) }) }), (if row.a == null || (if row.b == null || 2 == null { null } else { (row.b * 2) }) == null { null } else { (row.a + (if row.b == null || 2 == null { null } else { (row.b * 2) })) }), (if (if (if row.a == null || (if row.b == null || 2 == null { null } else { (row.b * 2) }) == null { null } else { (row.a + (if row.b == null || 2 == null { null } else { (row.b * 2) })) }) == null || (if row.c == null || 3 == null { null } else { (row.c * 3) }) == null { null } else { ((if row.a == null || (if row.b == null || 2 == null { null } else { (row.b * 2) }) == null { null } else { (row.a + (if row.b == null || 2 == null { null } else { (row.b * 2) })) }) + (if row.c == null || 3 == null { null } else { (row.c * 3) })) }) == null || (if row.d == null || 4 == null { null } else { (row.d * 4) }) == null { null } else { ((if (if row.a == null || (if row.b == null || 2 == null { null } else { (row.b * 2) }) == null { null } else { (row.a + (if row.b == null || 2 == null { null } else { (row.b * 2) })) }) == null || (if row.c == null || 3 == null { null } else { (row.c * 3) }) == null { null } else { ((if row.a == null || (if row.b == null || 2 == null { null } else { (row.b * 2) }) == null { null } else { (row.a + (if row.b == null || 2 == null { null } else { (row.b * 2) })) }) + (if row.c == null || 3 == null { null } else { (row.c * 3) })) }) + (if row.d == null || 4 == null { null } else { (row.d * 4) })) })]
 var flatResult = []
 for row in result {
   for x in row {
@@ -237,6 +238,6 @@ for x in flatResult {
   print(x)
 }
 test "case2" {
-  expect flatResult == [109, 107, 105, 1, 333, 317, 1067, 132, 131, 130, 4, 333, 391, 1325, 146, 149, 145, 2, 444, 439, null, null, 153, 151, 1, 333, 455, null, 157, 159, 158, 3, 333, 475, null, 162, 163, 160, 1, 444, 483, 1622, 165, 168, 167, 1, 333, 502, null, 173, 174, 170, 2, 444, 514, 1714, 177, 179, 175, 1, 444, 529, null, 180, 182, 181, 3, 333, 544, 1828, 189, 188, 186, 1, 333, 560, 1861, 197, 199, 198, 3, 333, 595, 1964, 210, 213, 211, 3, 333, 635, 2125, 227, 229, 228, 3, 333, 685, 2264, 230, 234, 232, 1, 333, 698, 2323, 237, 239, 236, null, 444, 711, null, null, 243, 240, 4, 444, 723, null]
+  expect flatResult == [109, 107, 105, 1, 333, 317, 1067, 132, 131, 130, 4, 333, 391, 1325, 146, 149, 145, 2, 444, 439, null, 157, 159, 158, 3, 333, 475, null, 162, 163, 160, 1, 444, 483, 1622, 165, 168, 167, 1, 333, 502, null, 173, 174, 170, 2, 444, 514, 1714, 177, 179, 175, 1, 444, 529, null, 180, 182, 181, 3, 333, 544, 1828, 189, 188, 186, 1, 333, 560, 1861, 197, 199, 198, 3, 333, 595, 1964, 210, 213, 211, 3, 333, 635, 2125, 227, 229, 228, 3, 333, 685, 2264, 230, 234, 232, 1, 333, 698, 2323, 237, 239, 236, null, 444, 711, null, null, 153, 151, 1, 333, 455, null, null, 243, 240, 4, 444, 723, null]
 }
 
---FILE---
@@ -1,24 +1,24 @@
 null
-104
+153
+151
+1
+333
+455
+null
 null
-102
+243
+240
+4
 444
-104
-814
+723
+null
 109
 107
 105
 1
 333
 317
 1067
-117
-115
-null
-119
-444
-115
-936
 132
 131
 130
@@ -32,21 +32,14 @@ null
 2
 444
 439
-880
 null
-153
-151
-1
-333
-455
-905
 157
 159
 158
 3
 333
 475
-940
+null
 162
 163
 160
@@ -60,7 +53,7 @@ null
 1
 333
 502
-1000
+null
 173
 174
 170
@@ -74,7 +67,7 @@ null
 1
 444
 529
-1057
+null
 180
 182
 181
@@ -96,13 +89,6 @@ null
 333
 595
 1964
-204
-201
-null
-202
-444
-201
-1619
 210
 213
 211
@@ -127,14 +113,7 @@ null
 237
 239
 236
-236
+null
 444
 711
-1663
 null
-243
-240
-4
-444
-723
-1455
---FILE---
@@ -1,7 +0,0 @@
-expect condition failed at :240: expect flatResult == [4, 130, 1325, 2, 139, 1371, 2, 143, 1411, 3, 158, null, 1, 167, null, 3, 181, 1828, 3, 198, 1964, 3, 228, 2264]
-call graph: main
-stack trace:
-  main at :240
-    expect flatResult == [4, 130, 1325, 2, 139, 1371, 2, 143, 1411, 3, 158, null, 1, 167, null, 3, 181, 1828, 3, 198, 1964, 3, 228, 2264]
-
-got: [4, 130, 1325, 2, 139, 1371, 2, 143, 1411, 3, 158, 940, 1, 167, 1000, 3, 181, 1828, 3, 198, 1964, 3, 228, 2264]
---FILE---
@@ -225,8 +225,9 @@ let t1 = [
 
 /* SELECT abs(b-c), b, a+b*2+c*3+d*4 FROM t1 WHERE coalesce(a,b,c,d,e)<>0 AND (a>b-2 AND a<b+2) */
 let result = from row in t1
-  where (null != 0 && ((row.a > (row.b - 2) && row.a < (row.b + 2))))
-  select [(if (row.b - row.c) < 0 { -((row.b - row.c)) } else { (row.b - row.c) }), row.b, (((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4))]
+  where (((if row.a != null { row.a } else { (if row.b != null { row.b } else { (if row.c != null { row.c } else { (if row.d != null { row.d } else { (if row.e != null { row.e } else { null }) }) }) }) }) != null && 0 != null && (if row.a != null { row.a } else { (if row.b != null { row.b } else { (if row.c != null { row.c } else { (if row.d != null { row.d } else { (if row.e != null { row.e } else { null }) }) }) }) }) != 0) && (((row.a != null && (if row.b == null || 2 == null { null } else { (row.b - 2) }) != null && row.a > (if row.b == null || 2 == null { null } else { (row.b - 2) })) && (row.a != null && (if row.b == null || 2 == null { null } else { (row.b + 2) }) != null && row.a < (if row.b == null || 2 == null { null } else { (row.b + 2) })))))
+  order by [(if (if row.b == null || row.c == null { null } else { (row.b - row.c) }) == null { null } else if (if row.b == null || row.c == null { null } else { (row.b - row.c) }) < 0 { -((if row.b == null || row.c == null { null } else { (row.b - row.c) })) } else { (if row.b == null || row.c == null { null } else { (row.b - row.c) }) }), row.b, (if (if (if row.a == null || (if row.b == null || 2 == null { null } else { (row.b * 2) }) == null { null } else { (row.a + (if row.b == null || 2 == null { null } else { (row.b * 2) })) }) == null || (if row.c == null || 3 == null { null } else { (row.c * 3) }) == null { null } else { ((if row.a == null || (if row.b == null || 2 == null { null } else { (row.b * 2) }) == null { null } else { (row.a + (if row.b == null || 2 == null { null } else { (row.b * 2) })) }) + (if row.c == null || 3 == null { null } else { (row.c * 3) })) }) == null || (if row.d == null || 4 == null { null } else { (row.d * 4) }) == null { null } else { ((if (if row.a == null || (if row.b == null || 2 == null { null } else { (row.b * 2) }) == null { null } else { (row.a + (if row.b == null || 2 == null { null } else { (row.b * 2) })) }) == null || (if row.c == null || 3 == null { null } else { (row.c * 3) }) == null { null } else { ((if row.a == null || (if row.b == null || 2 == null { null } else { (row.b * 2) }) == null { null } else { (row.a + (if row.b == null || 2 == null { null } else { (row.b * 2) })) }) + (if row.c == null || 3 == null { null } else { (row.c * 3) })) }) + (if row.d == null || 4 == null { null } else { (row.d * 4) })) })]
+  select [(if (if row.b == null || row.c == null { null } else { (row.b - row.c) }) == null { null } else if (if row.b == null || row.c == null { null } else { (row.b - row.c) }) < 0 { -((if row.b == null || row.c == null { null } else { (row.b - row.c) })) } else { (if row.b == null || row.c == null { null } else { (row.b - row.c) }) }), row.b, (if (if (if row.a == null || (if row.b == null || 2 == null { null } else { (row.b * 2) }) == null { null } else { (row.a + (if row.b == null || 2 == null { null } else { (row.b * 2) })) }) == null || (if row.c == null || 3 == null { null } else { (row.c * 3) }) == null { null } else { ((if row.a == null || (if row.b == null || 2 == null { null } else { (row.b * 2) }) == null { null } else { (row.a + (if row.b == null || 2 == null { null } else { (row.b * 2) })) }) + (if row.c == null || 3 == null { null } else { (row.c * 3) })) }) == null || (if row.d == null || 4 == null { null } else { (row.d * 4) }) == null { null } else { ((if (if row.a == null || (if row.b == null || 2 == null { null } else { (row.b * 2) }) == null { null } else { (row.a + (if row.b == null || 2 == null { null } else { (row.b * 2) })) }) == null || (if row.c == null || 3 == null { null } else { (row.c * 3) }) == null { null } else { ((if row.a == null || (if row.b == null || 2 == null { null } else { (row.b * 2) }) == null { null } else { (row.a + (if row.b == null || 2 == null { null } else { (row.b * 2) })) }) + (if row.c == null || 3 == null { null } else { (row.c * 3) })) }) + (if row.d == null || 4 == null { null } else { (row.d * 4) })) })]
 var flatResult = []
 for row in result {
   for x in row {
@@ -237,6 +238,6 @@ for x in flatResult {
   print(x)
 }
 test "case3" {
-  expect flatResult == [4, 130, 1325, 2, 139, 1371, 2, 143, 1411, 3, 158, null, 1, 167, null, 3, 181, 1828, 3, 198, 1964, 3, 228, 2264]
+  expect flatResult == [1, 167, null, 2, 139, 1371, 2, 143, 1411, 3, 158, null, 3, 181, 1828, 3, 198, 1964, 3, 228, 2264, 4, 130, 1325]
 }
 
---FILE---
@@ -1,6 +1,6 @@
-4
-130
-1325
+1
+167
+null
 2
 139
 1371
@@ -9,10 +9,7 @@
 1411
 3
 158
-940
-1
-167
-1000
+null
 3
 181
 1828
@@ -22,3 +19,6 @@
 3
 228
 2264
+4
+130
+1325
---FILE---
@@ -1,7 +1,7 @@
-expect condition failed at :242: expect flatResult == [0, 1, 0, 1, 0, -4, 0, null, 0, null, 0, 3, 0, -1, 0, -1, 0, 2, 0, -1]
+expect condition failed at :245: expect flatResult == [0, -1, 0, -1, 0, -1, 0, -4, 0, 1, 0, 1, 0, 2, 0, 3, 0, null, 0, null]
 call graph: main
 stack trace:
-  main at :242
-    expect flatResult == [0, 1, 0, 1, 0, -4, 0, null, 0, null, 0, 3, 0, -1, 0, -1, 0, 2, 0, -1]
+  main at :245
+    expect flatResult == [0, -1, 0, -1, 0, -1, 0, -4, 0, 1, 0, 1, 0, 2, 0, 3, 0, null, 0, null]
 
-got: [6, 101, 6, -1, 6, 4, 6, -1, 6, 2, 6, 1, 6, 1, 6, -4, 0, -157, 0, -165, 1, 3, 1, -1, 1, 207, 1, -1]
+got: [0, null, 0, null, 0, -4, 0, -1, 0, -1, 0, -1, 0, 1, 0, 1, 0, 2, 0, 3]
---FILE---
@@ -225,10 +225,13 @@ let t1 = [
 
 /* SELECT (SELECT count(*) FROM t1 AS x WHERE x.c>t1.c AND x.d<t1.d), d-e FROM t1 WHERE e+d BETWEEN a+b-10 AND c+130 OR (a>b-2 AND a<b+2) */
 let result = from row in t1
-  where (((row.e + row.d) >= ((row.a + row.b) - 10) && (row.e + row.d) <= (row.c + 130)) || ((row.a > (row.b - 2) && row.a < (row.b + 2))))
+  where (((if row.e == null || row.d == null { null } else { (row.e + row.d) }) != null && (if (if row.a == null || row.b == null { null } else { (row.a + row.b) }) == null || 10 == null { null } else { ((if row.a == null || row.b == null { null } else { (row.a + row.b) }) - 10) }) != null && (if row.c == null || 130 == null { null } else { (row.c + 130) }) != null && (if row.e == null || row.d == null { null } else { (row.e + row.d) }) >= (if (if row.a == null || row.b == null { null } else { (row.a + row.b) }) == null || 10 == null { null } else { ((if row.a == null || row.b == null { null } else { (row.a + row.b) }) - 10) }) && (if row.e == null || row.d == null { null } else { (row.e + row.d) }) <= (if row.c == null || 130 == null { null } else { (row.c + 130) })) || (((row.a != null && (if row.b == null || 2 == null { null } else { (row.b - 2) }) != null && row.a > (if row.b == null || 2 == null { null } else { (row.b - 2) })) && (row.a != null && (if row.b == null || 2 == null { null } else { (row.b + 2) }) != null && row.a < (if row.b == null || 2 == null { null } else { (row.b + 2) })))))
+  order by [count(from x in t1
+  where ((x.c != null && row.c != null && x.c > row.c) && (x.d != null && row.d != null && x.d < row.d))
+  select x), (if row.d == null || row.e == null { null } else { (row.d - row.e) })]
   select [count(from x in t1
-  where (x.c > row.c && x.d < row.d)
-  select x), (row.d - row.e)]
+  where ((x.c != null && row.c != null && x.c > row.c) && (x.d != null && row.d != null && x.d < row.d))
+  select x), (if row.d == null || row.e == null { null } else { (row.d - row.e) })]
 var flatResult = []
 for row in result {
   for x in row {
@@ -239,6 +242,6 @@ for x in flatResult {
   print(x)
 }
 test "case5" {
-  expect flatResult == [0, 1, 0, 1, 0, -4, 0, null, 0, null, 0, 3, 0, -1, 0, -1, 0, 2, 0, -1]
+  expect flatResult == [0, -1, 0, -1, 0, -1, 0, -4, 0, 1, 0, 1, 0, 2, 0, 3, 0, null, 0, null]
 }
 
---FILE---
@@ -1,28 +1,20 @@
-6
-101
-6
+0
+null
+0
+null
+0
+-4
+0
 -1
-6
-4
-6
+0
 -1
-6
-2
-6
+0
+-1
+0
 1
-6
+0
 1
-6
--4
 0
--157
+2
 0
--165
-1
 3
-1
--1
-1
-207
-1
--1
---FILE---
@@ -1 +1,7 @@
-expect condition failed
+expect condition failed at :235: expect result == [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 2, 2, 3, 3, 3, 3, 3, 3, 4, 4, 4, null, null, null, null]
+call graph: main
+stack trace:
+  main at :235
+    expect result == [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 2, 2, 3, 3, 3, 3, 3, 3, 4, 4, 4, null, null, null, null]
+
+got: [null, null, null, null, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 2, 2, 3, 3, 3, 3, 3, 3, 4, 4, 4]
---FILE---
@@ -225,11 +225,12 @@ let t1 = [
 
 /* SELECT abs(b-c) FROM t1 */
 let result = from row in t1
-  select (if (row.b - row.c) < 0 { -((row.b - row.c)) } else { (row.b - row.c) })
+  order by (if (if row.b == null || row.c == null { null } else { (row.b - row.c) }) == null { null } else if (if row.b == null || row.c == null { null } else { (row.b - row.c) }) < 0 { -((if row.b == null || row.c == null { null } else { (row.b - row.c) })) } else { (if row.b == null || row.c == null { null } else { (row.b - row.c) }) })
+  select (if (if row.b == null || row.c == null { null } else { (row.b - row.c) }) == null { null } else if (if row.b == null || row.c == null { null } else { (row.b - row.c) }) < 0 { -((if row.b == null || row.c == null { null } else { (row.b - row.c) })) } else { (if row.b == null || row.c == null { null } else { (row.b - row.c) }) })
 for x in result {
   print(x)
 }
 
 test "case7" {
-  expect result == [null, 1, 1, null, 1, 4, 4, 2, 2, 2, 1, 3, 1, 1, 2, 1, 3, 1, 1, 3, null, 2, 3, 3, 1, 3, 1, null, 4, 2]
+  expect result == [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 2, 2, 3, 3, 3, 3, 3, 3, 4, 4, 4, null, null, null, null]
 }
---FILE---
@@ -1,33 +1,30 @@
-102
+null
+null
+null
+null
 1
 1
-119
 1
-4
-4
-2
-2
-2
 1
-3
 1
 1
-2
 1
-3
 1
 1
-3
-202
+1
+1
+2
+2
+2
+2
+2
 2
 3
 3
-1
 3
-1
-236
+3
+3
+3
+4
+4
 4
-2
-call graph: main
-stack trace:
-  main:234
---FILE---
@@ -1 +0,0 @@
-expect condition failed
---FILE---
@@ -225,10 +225,13 @@ let t1 = [
 
 /* SELECT c, CASE WHEN a<b-3 THEN 111 WHEN a<=b THEN 222 WHEN a<b+3 THEN 333 ELSE 444 END, d-e, c-d, (SELECT count(*) FROM t1 AS x WHERE x.b<t1.b), a+b*2+c*3+d*4+e*5, abs(a) FROM t1 WHERE (c<=d-2 OR c>=d+2) AND coalesce(a,b,c,d,e)<>0 AND c>d */
 let result = from row in t1
-  where ((((row.c <= (row.d - 2) || row.c >= (row.d + 2))) && null != 0) && row.c > row.d)
-  select [row.c, (if row.a < (row.b - 3) { 111 } else { (if row.a <= row.b { 222 } else { (if row.a < (row.b + 3) { 333 } else { 444 }) }) }), (row.d - row.e), (row.c - row.d), count(from x in t1
-  where x.b < row.b
-  select x), ((((row.a + (row.b * 2)) + (row.c * 3)) + (row.d * 4)) + (row.e * 5)), (if row.a < 0 { -(row.a) } else { row.a })]
+  where (((((row.c != null && (if row.d == null || 2 == null { null } else { (row.d - 2) }) != null && row.c <= (if row.d == null || 2 == null { null } else { (row.d - 2) })) || (row.c != null && (if row.d == null || 2 == null { null } else { (row.d + 2) }) != null && row.c >= (if row.d == null || 2 == null { null } else { (row.d + 2) })))) && ((if row.a != null { row.a } else { (if row.b != null { row.b } else { (if row.c != null { row.c } else { (if row.d != null { row.d } else { (if row.e != null { row.e } else { null }) }) }) }) }) != null && 0 != null && (if row.a != null { row.a } else { (if row.b != null { row.b } else { (if row.c != null { row.c } else { (if row.d != null { row.d } else { (if row.e != null { row.e } else { null }) }) }) }) }) != 0)) && (row.c != null && row.d != null && row.c > row.d))
+  order by [row.c, (if (row.a != null && (if row.b == null || 3 == null { null } else { (row.b - 3) }) != null && row.a < (if row.b == null || 3 == null { null } else { (row.b - 3) })) { 111 } else { (if (row.a != null && row.b != null && row.a <= row.b) { 222 } else { (if (row.a != null && (if row.b == null || 3 == null { null } else { (row.b + 3) }) != null && row.a < (if row.b == null || 3 == null { null } else { (row.b + 3) })) { 333 } else { 444 }) }) }), (if row.d == null || row.e == null { null } else { (row.d - row.e) }), (if row.c == null || row.d == null { null } else { (row.c - row.d) }), count(from x in t1
+  where (x.b != null && row.b != null && x.b < row.b)
+  select x), (if (if (if (if row.a == null || (if row.b == null || 2 == null { null } else { (row.b * 2) }) == null { null } else { (row.a + (if row.b == null || 2 == null { null } else { (row.b * 2) })) }) == null || (if row.c == null || 3 == null { null } else { (row.c * 3) }) == null { null } else { ((if row.a == null || (if row.b == null || 2 == null { null } else { (row.b * 2) }) == null { null } else { (row.a + (if row.b == null || 2 == null { null } else { (row.b * 2) })) }) + (if row.c == null || 3 == null { null } else { (row.c * 3) })) }) == null || (if row.d == null || 4 == null { null } else { (row.d * 4) }) == null { null } else { ((if (if row.a == null || (if row.b == null || 2 == null { null } else { (row.b * 2) }) == null { null } else { (row.a + (if row.b == null || 2 == null { null } else { (row.b * 2) })) }) == null || (if row.c == null || 3 == null { null } else { (row.c * 3) }) == null { null } else { ((if row.a == null || (if row.b == null || 2 == null { null } else { (row.b * 2) }) == null { null } else { (row.a + (if row.b == null || 2 == null { null } else { (row.b * 2) })) }) + (if row.c == null || 3 == null { null } else { (row.c * 3) })) }) + (if row.d == null || 4 == null { null } else { (row.d * 4) })) }) == null || (if row.e == null || 5 == null { null } else { (row.e * 5) }) == null { null } else { ((if (if (if row.a == null || (if row.b == null || 2 == null { null } else { (row.b * 2) }) == null { null } else { (row.a + (if row.b == null || 2 == null { null } else { (row.b * 2) })) }) == null || (if row.c == null || 3 == null { null } else { (row.c * 3) }) == null { null } else { ((if row.a == null || (if row.b == null || 2 == null { null } else { (row.b * 2) }) == null { null } else { (row.a + (if row.b == null || 2 == null { null } else { (row.b * 2) })) }) + (if row.c == null || 3 == null { null } else { (row.c * 3) })) }) == null || (if row.d == null || 4 == null { null } else { (row.d * 4) }) == null { null } else { ((if (if row.a == null || (if row.b == null || 2 == null { null } else { (row.b * 2) }) == null { null } else { (row.a + (if row.b == null || 2 == null { null } else { (row.b * 2) })) }) == null || (if row.c == null || 3 == null { null } else { (row.c * 3) }) == null { null } else { ((if row.a == null || (if row.b == null || 2 == null { null } else { (row.b * 2) }) == null { null } else { (row.a + (if row.b == null || 2 == null { null } else { (row.b * 2) })) }) + (if row.c == null || 3 == null { null } else { (row.c * 3) })) }) + (if row.d == null || 4 == null { null } else { (row.d * 4) })) }) + (if row.e == null || 5 == null { null } else { (row.e * 5) })) }), (if row.a == null { null } else if row.a < 0 { -(row.a) } else { row.a })]
+  select [row.c, (if (row.a != null && (if row.b == null || 3 == null { null } else { (row.b - 3) }) != null && row.a < (if row.b == null || 3 == null { null } else { (row.b - 3) })) { 111 } else { (if (row.a != null && row.b != null && row.a <= row.b) { 222 } else { (if (row.a != null && (if row.b == null || 3 == null { null } else { (row.b + 3) }) != null && row.a < (if row.b == null || 3 == null { null } else { (row.b + 3) })) { 333 } else { 444 }) }) }), (if row.d == null || row.e == null { null } else { (row.d - row.e) }), (if row.c == null || row.d == null { null } else { (row.c - row.d) }), count(from x in t1
+  where (x.b != null && row.b != null && x.b < row.b)
+  select x), (if (if (if (if row.a == null || (if row.b == null || 2 == null { null } else { (row.b * 2) }) == null { null } else { (row.a + (if row.b == null || 2 == null { null } else { (row.b * 2) })) }) == null || (if row.c == null || 3 == null { null } else { (row.c * 3) }) == null { null } else { ((if row.a == null || (if row.b == null || 2 == null { null } else { (row.b * 2) }) == null { null } else { (row.a + (if row.b == null || 2 == null { null } else { (row.b * 2) })) }) + (if row.c == null || 3 == null { null } else { (row.c * 3) })) }) == null || (if row.d == null || 4 == null { null } else { (row.d * 4) }) == null { null } else { ((if (if row.a == null || (if row.b == null || 2 == null { null } else { (row.b * 2) }) == null { null } else { (row.a + (if row.b == null || 2 == null { null } else { (row.b * 2) })) }) == null || (if row.c == null || 3 == null { null } else { (row.c * 3) }) == null { null } else { ((if row.a == null || (if row.b == null || 2 == null { null } else { (row.b * 2) }) == null { null } else { (row.a + (if row.b == null || 2 == null { null } else { (row.b * 2) })) }) + (if row.c == null || 3 == null { null } else { (row.c * 3) })) }) + (if row.d == null || 4 == null { null } else { (row.d * 4) })) }) == null || (if row.e == null || 5 == null { null } else { (row.e * 5) }) == null { null } else { ((if (if (if row.a == null || (if row.b == null || 2 == null { null } else { (row.b * 2) }) == null { null } else { (row.a + (if row.b == null || 2 == null { null } else { (row.b * 2) })) }) == null || (if row.c == null || 3 == null { null } else { (row.c * 3) }) == null { null } else { ((if row.a == null || (if row.b == null || 2 == null { null } else { (row.b * 2) }) == null { null } else { (row.a + (if row.b == null || 2 == null { null } else { (row.b * 2) })) }) + (if row.c == null || 3 == null { null } else { (row.c * 3) })) }) == null || (if row.d == null || 4 == null { null } else { (row.d * 4) }) == null { null } else { ((if (if row.a == null || (if row.b == null || 2 == null { null } else { (row.b * 2) }) == null { null } else { (row.a + (if row.b == null || 2 == null { null } else { (row.b * 2) })) }) == null || (if row.c == null || 3 == null { null } else { (row.c * 3) }) == null { null } else { ((if row.a == null || (if row.b == null || 2 == null { null } else { (row.b * 2) }) == null { null } else { (row.a + (if row.b == null || 2 == null { null } else { (row.b * 2) })) }) + (if row.c == null || 3 == null { null } else { (row.c * 3) })) }) + (if row.d == null || 4 == null { null } else { (row.d * 4) })) }) + (if row.e == null || 5 == null { null } else { (row.e * 5) })) }), (if row.a == null { null } else if row.a < 0 { -(row.a) } else { row.a })]
 var flatResult = []
 for row in result {
   for x in row {
---FILE---
@@ -3,78 +3,33 @@
 -1
 3
 0
-1521
+null
 115
-147
-444
--146
-147
-10
-1610
-149
-150
-333
-0
-150
-11
-905
-153
-155
-333
--157
-155
-12
-1725
-159
-166
-333
--165
-166
-14
-1825
-168
-176
-444
--177
-176
-16
-1942
-179
 187
 333
 -4
 2
-18
+15
 2806
 188
 193
 222
 -2
 3
-19
+16
 2878
 191
 214
 333
 2
 2
-22
+19
 3175
 213
 224
 222
 1
 2
-24
+21
 3331
 220
-244
-444
-0
-244
-28
-1455
-243
-call graph: main
-stack trace:
-  main:242
---FILE---
@@ -422,7 +422,11 @@ func exprToMochiRow(e sqlparser.Expr, rowVar, outer string, subs map[string]stri
 	case *sqlparser.ParenExpr:
 		return "(" + exprToMochiRow(v.Expr, rowVar, outer, subs) + ")"
 	case *sqlparser.UnaryExpr:
-		return fmt.Sprintf("%s%s", v.Operator, exprToMochiRow(v.Expr, rowVar, outer, subs))
+		ex := exprToMochiRow(v.Expr, rowVar, outer, subs)
+		if v.Operator == "+" || v.Operator == "-" {
+			return fmt.Sprintf("(if %s == null { null } else { %s%s })", ex, v.Operator, ex)
+		}
+		return fmt.Sprintf("%s%s", v.Operator, ex)
 	case *sqlparser.BinaryExpr:
 		// Simplify repeated addition of the same column expression
 		// into a multiplication.  SQLLogicTest queries often use
@@ -438,13 +442,25 @@ func exprToMochiRow(e sqlparser.Expr, rowVar, outer string, subs map[string]stri
 		}
 		l := exprToMochiRow(v.Left, rowVar, outer, subs)
 		r := exprToMochiRow(v.Right, rowVar, outer, subs)
-		return fmt.Sprintf("(%s %s %s)", l, v.Operator, r)
+		switch v.Operator {
+		case "+", "-", "*", "/":
+			return fmt.Sprintf("(if %s == null || %s == null { null } else { (%s %s %s) })", l, r, l, v.Operator, r)
+		default:
+			return fmt.Sprintf("(%s %s %s)", l, v.Operator, r)
+		}
 	case *sqlparser.FuncExpr:
 		name := strings.ToLower(v.Name.String())
 		if name == "abs" && len(v.Exprs) == 1 {
 			arg := v.Exprs[0].(*sqlparser.AliasedExpr).Expr
 			ex := exprToMochiRow(arg, rowVar, outer, subs)
-			return fmt.Sprintf("(if %s < 0 { -(%s) } else { %s })", ex, ex, ex)
+			return fmt.Sprintf("(if %s == null { null } else if %s < 0 { -(%s) } else { %s })", ex, ex, ex, ex)
+		} else if name == "coalesce" && len(v.Exprs) >= 1 {
+			out := "null"
+			for i := len(v.Exprs) - 1; i >= 0; i-- {
+				ex := exprToMochiRow(v.Exprs[i].(*sqlparser.AliasedExpr).Expr, rowVar, outer, subs)
+				out = fmt.Sprintf("(if %s != null { %s } else { %s })", ex, ex, out)
+			}
+			return out
 		}
 	case *sqlparser.Subquery:
 		expr := subqueryToMochi(v, rowVar)
@@ -574,7 +590,8 @@ func condExprToMochiRow(e sqlparser.Expr, rowVar, outer string, subs map[string]
 		if op == "=" {
 			op = "=="
 		}
-		return fmt.Sprintf("%s %s %s", left, op, right)
+		cmp := fmt.Sprintf("%s %s %s", left, op, right)
+		return fmt.Sprintf("(%s != null && %s != null && %s)", left, right, cmp)
 	case *sqlparser.AndExpr:
 		l := condExprToMochiRow(v.Left, rowVar, outer, subs)
 		r := condExprToMochiRow(v.Right, rowVar, outer, subs)
@@ -595,9 +612,9 @@ func condExprToMochiRow(e sqlparser.Expr, rowVar, outer string, subs map[string]
 		to := exprToMochiRow(v.To, rowVar, outer, subs)
 		switch strings.ToLower(v.Operator) {
 		case sqlparser.BetweenStr:
-			return fmt.Sprintf("(%s >= %s && %s <= %s)", left, from, left, to)
+			return fmt.Sprintf("(%s != null && %s != null && %s != null && %s >= %s && %s <= %s)", left, from, to, left, from, left, to)
 		case sqlparser.NotBetweenStr:
-			return fmt.Sprintf("(%s < %s || %s > %s)", left, from, left, to)
+			return fmt.Sprintf("(%s != null && %s != null && %s != null && (%s < %s || %s > %s))", left, from, to, left, from, left, to)
 		}
 		return ""
 	case *sqlparser.ExistsExpr:
@@ -844,6 +861,8 @@ func Generate(c Case) string {
 		}
 		if len(sel.OrderBy) == 1 {
 			sb.WriteString("\n  order by " + orderExprToMochi(sel.OrderBy[0].Expr, []*sqlparser.AliasedExpr{ae}, subs))
+		} else if c.Rowsort {
+			sb.WriteString("\n  order by " + expr)
 		}
 		sb.WriteString("\n  select " + expr + "\n")
 		sb.WriteString("for x in result {\n  print(x)\n}\n\n")
@@ -899,6 +918,8 @@ func Generate(c Case) string {
 				}
 				sb.WriteString("]")
 			}
+		} else if c.Rowsort {
+			sb.WriteString("\n  order by [" + strings.Join(exprs, ", ") + "]")
 		}
 		sb.WriteString("\n  select [" + strings.Join(exprs, ", ") + "]\n")
 		sb.WriteString("var flatResult = []\n")
---FILE---
@@ -30,6 +30,7 @@ type Case struct {
 	Expect   []string
 	Hash     string
 	HashRows int
+	Rowsort  bool
 	Comments []string
 	Updates  []string
 	Line     int
@@ -90,6 +91,11 @@ func ParseFile(path string) ([]Case, error) {
 			comments = append(comments, stmt)
 		case strings.HasPrefix(line, "query"):
 			startLine := lineNo
+			fields := strings.Fields(line)
+			rowsort := false
+			if len(fields) >= 3 && fields[2] == "rowsort" {
+				rowsort = true
+			}
 			var parts []string
 			for scanner.Scan() {
 				lineNo++
@@ -130,6 +136,7 @@ func ParseFile(path string) ([]Case, error) {
 				Expect:   expect,
 				Hash:     hash,
 				HashRows: hashRows,
+				Rowsort:  rowsort,
 				Comments: comments,
 				Updates:  append([]string(nil), updates...),
 				Line:     startLine,
---FILE---
@@ -10,6 +10,7 @@ import (
 	"net/http"
 	"os"
 	"path/filepath"
+	"sort"
 	"strings"
 	"time"
 
@@ -169,8 +170,7 @@ func EvalCase(c Case) ([]string, string, error) {
 	if err != nil {
 		return nil, "", err
 	}
-	var flat []string
-	var buf bytes.Buffer
+	var rowsData [][]string
 	for rows.Next() {
 		vals := make([]any, len(cols))
 		ptrs := make([]any, len(cols))
@@ -180,13 +180,39 @@ func EvalCase(c Case) ([]string, string, error) {
 		if err := rows.Scan(ptrs...); err != nil {
 			return nil, "", err
 		}
+		row := make([]string, len(cols))
 		for i, v := range vals {
-			var s string
 			if v == nil {
-				s = "null"
+				row[i] = "null"
 			} else {
-				s = fmt.Sprint(v)
+				row[i] = fmt.Sprint(v)
 			}
+		}
+		rowsData = append(rowsData, row)
+	}
+	if c.Rowsort {
+		sort.Slice(rowsData, func(i, j int) bool {
+			a := rowsData[i]
+			b := rowsData[j]
+			for k := range a {
+				if a[k] == b[k] {
+					continue
+				}
+				if a[k] == "null" {
+					return false
+				}
+				if b[k] == "null" {
+					return true
+				}
+				return a[k] < b[k]
+			}
+			return false
+		})
+	}
+	var flat []string
+	var buf bytes.Buffer
+	for _, row := range rowsData {
+		for i, s := range row {
 			flat = append(flat, s)
 			if i > 0 {
 				buf.WriteByte(' ')

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Generator and parser changes add NULL-aware arithmetic, COALESCE handling, and rowsort-aware ordering with regenerated SLT cases and expected outputs exactly matching the summary.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Code updates implement null-safe unary/binary ops, COALESCE, rowsort detection, row sorting, and updated expected results without unrelated behavior, aligning with the PR description.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotations see a tight match between the stated SLT improvements and the implemented logic and test regenerations.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
