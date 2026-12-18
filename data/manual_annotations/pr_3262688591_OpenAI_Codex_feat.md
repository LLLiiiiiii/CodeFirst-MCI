# PR Annotation: 3262688591

## 📊 PR Metadata

- **PR ID:** 3262688591
- **PR Number:** #13024
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/mochilang/mochi/pull/13024

## 📈 Code Change Statistics

- **Files Changed:** 40
  - Source files: 0
  - Test files: 37
  - Doc files: 3
  - Config files: 0
- **Lines:** +182 / -74 (total churn: 256)
- **File types:** .ts:19|.bench:18|.md:3

---

## 📝 PR Title

```
Update TypeScript rosetta outputs 13-30
```

## 📄 PR Description (Body)

```
## Summary
- regenerate TypeScript code and benchmark data for Rosetta programs 13-30
- update ROSETTA progress with new benchmarks

## Testing
- `MOCHI_ROSETTA_INDEX=13 MOCHI_BENCHMARK=1 go test ./transpiler/x/ts -run Rosetta -count=1 -tags slow`
- `MOCHI_ROSETTA_INDEX=14 MOCHI_BENCHMARK=1 go test ./transpiler/x/ts -run Rosetta -count=1 -tags slow`
- `MOCHI_ROSETTA_INDEX=15 MOCHI_BENCHMARK=1 go test ./transpiler/x/ts -run Rosetta -count=1 -tags slow`
- `MOCHI_ROSETTA_INDEX=16 MOCHI_BENCHMARK=1 go test ./transpiler/x/ts -run Rosetta -count=1 -tags slow`
- `MOCHI_ROSETTA_INDEX=17 MOCHI_BENCHMARK=1 go test ./transpiler/x/ts -run Rosetta -count=1 -tags slow`
- `MOCHI_ROSETTA_INDEX=18 MOCHI_BENCHMARK=1 go test ./transpiler/x/ts -run Rosetta -count=1 -tags slow`
- `MOCHI_ROSETTA_INDEX=19 MOCHI_BENCHMARK=1 go test ./transpiler/x/ts -run Rosetta -count=1 -tags slow`
- `MOCHI_ROSETTA_INDEX=20 MOCHI_BENCHMARK=1 go test ./transpiler/x/ts -run Rosetta -count=1 -tags slow`
- `MOCHI_ROSETTA_INDEX=21 MOCHI_BENCHMARK=1 go test ./transpiler/x/ts -run Rosetta -count=1 -tags slow`
- `MOCHI_ROSETTA_INDEX=22 MOCHI_BENCHMARK=1 go test ./transpiler/x/ts -run Rosetta -count=1 -tags slow`
- `MOCHI_ROSETTA_INDEX=23 MOCHI_BENCHMARK=1 go test ./transpiler/x/ts -run Rosetta -count=1 -tags slow`
- `MOCHI_ROSETTA_INDEX=24 MOCHI_BENCHMARK=1 go test ./transpiler/x/ts -run Rosetta -count=1 -tags slow`
- `MOCHI_ROSETTA_INDEX=25 MOCHI_BENCHMARK=1 go test ./transpiler/x/ts -run Rosetta -count=1 -tags slow`
- `MOCHI_ROSETTA_INDEX=26 MOCHI_BENCHMARK=1 go test ./transpiler/x/ts -run Rosetta -count=1 -tags slow`
- `MOCHI_ROSETTA_INDEX=27 MOCHI_BENCHMARK=1 go test ./transpiler/x/ts -run Rosetta -count=1 -tags slow`
- `MOCHI_ROSETTA_INDEX=28 MOCHI_BENCHMARK=1 go test ./transpiler/x/ts -run Rosetta -count=1 -tags slow`
- `MOCHI_ROSETTA_INDEX=29 MOCHI_BENCHMARK=1 go test ./transpiler/x/ts -run Rosetta -count=1 -tags slow`
- `MOCHI_ROSETTA_INDEX=30 MOCHI_BENCHMARK=1 go test ./transpiler/x/ts -run Rosetta -count=1 -tags slow`


------
https://chatgpt.com/codex/tasks/task_e_68835151624c832089ff7db655d4472f
```

---

## 📁 Files Changed

tests/rosetta/transpiler/TypeScript/9-billion-names-of-god-the-integer.ts|tests/rosetta/transpiler/TypeScript/99-bottles-of-beer-2.bench|tests/rosetta/transpiler/TypeScript/99-bottles-of-beer-2.ts|tests/rosetta/transpiler/TypeScript/99-bottles-of-beer.bench|tests/rosetta/transpiler/TypeScript/99-bottles-of-beer.ts|tests/rosetta/transpiler/TypeScript/DNS-query.bench|tests/rosetta/transpiler/TypeScript/DNS-query.ts|tests/rosetta/transpiler/TypeScript/a+b.bench|tests/rosetta/transpiler/TypeScript/a+b.ts|tests/rosetta/transpiler/TypeScript/abbreviations-automatic.bench|tests/rosetta/transpiler/TypeScript/abbreviations-automatic.ts|tests/rosetta/transpiler/TypeScript/abbreviations-easy.bench|tests/rosetta/transpiler/TypeScript/abbreviations-easy.ts|tests/rosetta/transpiler/TypeScript/abbreviations-simple.bench|tests/rosetta/transpiler/TypeScript/abbreviations-simple.ts|tests/rosetta/transpiler/TypeScript/abc-problem.bench|tests/rosetta/transpiler/TypeScript/abc-problem.ts|tests/rosetta/transpiler/TypeScript/abelian-sandpile-model-identity.bench|tests/rosetta/transpiler/TypeScript/abelian-sandpile-model-identity.ts|tests/rosetta/transpiler/TypeScript/abelian-sandpile-model.bench|tests/rosetta/transpiler/TypeScript/abelian-sandpile-model.ts|tests/rosetta/transpiler/TypeScript/abstract-type.bench|tests/rosetta/transpiler/TypeScript/abstract-type.ts|tests/rosetta/transpiler/TypeScript/abundant-deficient-and-perfect-number-classifications.bench|tests/rosetta/transpiler/TypeScript/abundant-deficient-and-perfect-number-classifications.ts|tests/rosetta/transpiler/TypeScript/abundant-odd-numbers.bench|tests/rosetta/transpiler/TypeScript/abundant-odd-numbers.ts|tests/rosetta/transpiler/TypeScript/accumulator-factory.bench|tests/rosetta/transpiler/TypeScript/accumulator-factory.ts|tests/rosetta/transpiler/TypeScript/achilles-numbers.bench|tests/rosetta/transpiler/TypeScript/achilles-numbers.ts|tests/rosetta/transpiler/TypeScript/ackermann-function-2.bench|tests/rosetta/transpiler/TypeScript/ackermann-function-2.ts|tests/rosetta/transpiler/TypeScript/ackermann-function-3.bench|tests/rosetta/transpiler/TypeScript/ackermann-function-3.ts|tests/rosetta/transpiler/TypeScript/ackermann-function.bench|tests/rosetta/transpiler/TypeScript/ackermann-function.ts|transpiler/x/ts/README.md|transpiler/x/ts/ROSETTA.md|transpiler/x/ts/TASKS.md

---

## 🔧 Code Patches (Full Diffs)

@@ -1,4 +1,4 @@
-// Generated by Mochi v0.10.40 on 2025-07-25 14:34:12 GMT+7
+// Generated by Mochi v0.10.40 on 2025-07-25 16:47:38 GMT+7
 
 var _nowSeed = 0;
 var _nowSeeded = false;
---FILE---
@@ -1,5 +1,5 @@
 {
-  "duration_us": 571223,
-  "memory_bytes": 5505024,
+  "duration_us": 19802,
+  "memory_bytes": 5509120,
   "name": "main"
 }
\ No newline at end of file
---FILE---
@@ -1,4 +1,4 @@
-// Generated by Mochi v0.10.39 on 2025-07-25 10:17:22 GMT+7
+// Generated by Mochi v0.10.40 on 2025-07-25 16:50:00 GMT+7
 
 var _nowSeed = 0;
 var _nowSeeded = false;
@@ -26,6 +26,12 @@ function _now(): number {
     _nowSeed = (_nowSeed * 1664525 + 1013904223) % 2147483647;
     return _nowSeed;
   }
+  if (typeof Deno !== 'undefined') {
+    return Math.trunc(performance.now() * 1e6);
+  }
+  if (typeof performance !== 'undefined') {
+    return Math.trunc(performance.now() * 1e6);
+  }
   return Date.now() * 1000;
 }
 function _mem(): number {
---FILE---
@@ -1,5 +1,5 @@
 {
-  "duration_us": 571223,
-  "memory_bytes": 3538944,
+  "duration_us": 14763,
+  "memory_bytes": 3276800,
   "name": "main"
 }
\ No newline at end of file
---FILE---
@@ -1,4 +1,4 @@
-// Generated by Mochi v0.10.39 on 2025-07-25 10:17:23 GMT+7
+// Generated by Mochi v0.10.40 on 2025-07-25 16:50:06 GMT+7
 
 var _nowSeed = 0;
 var _nowSeeded = false;
@@ -26,6 +26,12 @@ function _now(): number {
     _nowSeed = (_nowSeed * 1664525 + 1013904223) % 2147483647;
     return _nowSeed;
   }
+  if (typeof Deno !== 'undefined') {
+    return Math.trunc(performance.now() * 1e6);
+  }
+  if (typeof performance !== 'undefined') {
+    return Math.trunc(performance.now() * 1e6);
+  }
   return Date.now() * 1000;
 }
 function _mem(): number {
---FILE---
@@ -1,5 +1,5 @@
 {
-  "duration_us": 571223,
+  "duration_us": 828,
   "memory_bytes": 131072,
   "name": "main"
 }
\ No newline at end of file
---FILE---
@@ -1,4 +1,4 @@
-// Generated by Mochi v0.10.39 on 2025-07-25 10:17:23 GMT+7
+// Generated by Mochi v0.10.40 on 2025-07-25 16:50:12 GMT+7
 
 var _nowSeed = 0;
 var _nowSeeded = false;
@@ -26,6 +26,12 @@ function _now(): number {
     _nowSeed = (_nowSeed * 1664525 + 1013904223) % 2147483647;
     return _nowSeed;
   }
+  if (typeof Deno !== 'undefined') {
+    return Math.trunc(performance.now() * 1e6);
+  }
+  if (typeof performance !== 'undefined') {
+    return Math.trunc(performance.now() * 1e6);
+  }
   return Date.now() * 1000;
 }
 function _mem(): number {
---FILE---
@@ -1,5 +1,5 @@
 {
-  "duration_us": 571223,
+  "duration_us": 1782,
   "memory_bytes": 393216,
   "name": "main"
 }
\ No newline at end of file
---FILE---
@@ -1,4 +1,4 @@
-// Generated by Mochi v0.10.39 on 2025-07-25 10:17:24 GMT+7
+// Generated by Mochi v0.10.40 on 2025-07-25 16:50:19 GMT+7
 
 var _nowSeed = 0;
 var _nowSeeded = false;
@@ -26,6 +26,12 @@ function _now(): number {
     _nowSeed = (_nowSeed * 1664525 + 1013904223) % 2147483647;
     return _nowSeed;
   }
+  if (typeof Deno !== 'undefined') {
+    return Math.trunc(performance.now() * 1e6);
+  }
+  if (typeof performance !== 'undefined') {
+    return Math.trunc(performance.now() * 1e6);
+  }
   return Date.now() * 1000;
 }
 function _mem(): number {
---FILE---
@@ -1,5 +1,5 @@
 {
-  "duration_us": 571223,
-  "memory_bytes": 5505024,
+  "duration_us": 19434,
+  "memory_bytes": 5373952,
   "name": "main"
 }
\ No newline at end of file
---FILE---
@@ -1,4 +1,4 @@
-// Generated by Mochi v0.10.39 on 2025-07-25 10:17:24 GMT+7
+// Generated by Mochi v0.10.40 on 2025-07-25 16:50:25 GMT+7
 
 var _nowSeed = 0;
 var _nowSeeded = false;
@@ -26,6 +26,12 @@ function _now(): number {
     _nowSeed = (_nowSeed * 1664525 + 1013904223) % 2147483647;
     return _nowSeed;
   }
+  if (typeof Deno !== 'undefined') {
+    return Math.trunc(performance.now() * 1e6);
+  }
+  if (typeof performance !== 'undefined') {
+    return Math.trunc(performance.now() * 1e6);
+  }
   return Date.now() * 1000;
 }
 function _mem(): number {
---FILE---
@@ -1,5 +1,5 @@
 {
-  "duration_us": 571223,
+  "duration_us": 3481,
   "memory_bytes": 393216,
   "name": "main"
 }
\ No newline at end of file
---FILE---
@@ -1,4 +1,4 @@
-// Generated by Mochi v0.10.39 on 2025-07-25 10:17:24 GMT+7
+// Generated by Mochi v0.10.40 on 2025-07-25 16:50:34 GMT+7
 
 var _nowSeed = 0;
 var _nowSeeded = false;
@@ -26,6 +26,12 @@ function _now(): number {
     _nowSeed = (_nowSeed * 1664525 + 1013904223) % 2147483647;
     return _nowSeed;
   }
+  if (typeof Deno !== 'undefined') {
+    return Math.trunc(performance.now() * 1e6);
+  }
+  if (typeof performance !== 'undefined') {
+    return Math.trunc(performance.now() * 1e6);
+  }
   return Date.now() * 1000;
 }
 function _mem(): number {
---FILE---
@@ -1,5 +1,5 @@
 {
-  "duration_us": 571223,
+  "duration_us": 4580,
   "memory_bytes": 655360,
   "name": "main"
 }
\ No newline at end of file
---FILE---
@@ -1,4 +1,4 @@
-// Generated by Mochi v0.10.39 on 2025-07-25 10:17:25 GMT+7
+// Generated by Mochi v0.10.40 on 2025-07-25 16:50:40 GMT+7
 
 export interface Digits { "0": number; "1": number; "2": number; "3": number; "4": number; "5": number; "6": number; "7": number; "8": number; "9": number }
 var _nowSeed = 0;
@@ -27,6 +27,12 @@ function _now(): number {
     _nowSeed = (_nowSeed * 1664525 + 1013904223) % 2147483647;
     return _nowSeed;
   }
+  if (typeof Deno !== 'undefined') {
+    return Math.trunc(performance.now() * 1e6);
+  }
+  if (typeof performance !== 'undefined') {
+    return Math.trunc(performance.now() * 1e6);
+  }
   return Date.now() * 1000;
 }
 function _mem(): number {
---FILE---
@@ -1,5 +1,5 @@
 {
-  "duration_us": 571223,
-  "memory_bytes": 524288,
+  "duration_us": 2727,
+  "memory_bytes": 393216,
   "name": "main"
 }
\ No newline at end of file
---FILE---
@@ -1,4 +1,4 @@
-// Generated by Mochi v0.10.39 on 2025-07-25 10:17:25 GMT+7
+// Generated by Mochi v0.10.40 on 2025-07-25 16:50:45 GMT+7
 
 var _nowSeed = 0;
 var _nowSeeded = false;
@@ -26,6 +26,12 @@ function _now(): number {
     _nowSeed = (_nowSeed * 1664525 + 1013904223) % 2147483647;
     return _nowSeed;
   }
+  if (typeof Deno !== 'undefined') {
+    return Math.trunc(performance.now() * 1e6);
+  }
+  if (typeof performance !== 'undefined') {
+    return Math.trunc(performance.now() * 1e6);
+  }
   return Date.now() * 1000;
 }
 function _mem(): number {
---FILE---
@@ -1,5 +1,5 @@
 {
-  "duration_us": 571223,
+  "duration_us": 2310,
   "memory_bytes": 131072,
   "name": "main"
 }
\ No newline at end of file
---FILE---
@@ -1,4 +1,4 @@
-// Generated by Mochi v0.10.39 on 2025-07-25 10:17:26 GMT+7
+// Generated by Mochi v0.10.40 on 2025-07-25 16:50:52 GMT+7
 
 var _nowSeed = 0;
 var _nowSeeded = false;
@@ -26,6 +26,12 @@ function _now(): number {
     _nowSeed = (_nowSeed * 1664525 + 1013904223) % 2147483647;
     return _nowSeed;
   }
+  if (typeof Deno !== 'undefined') {
+    return Math.trunc(performance.now() * 1e6);
+  }
+  if (typeof performance !== 'undefined') {
+    return Math.trunc(performance.now() * 1e6);
+  }
   return Date.now() * 1000;
 }
 function _mem(): number {
---FILE---
@@ -1,5 +1,5 @@
 {
-  "duration_us": 571223,
+  "duration_us": 3004,
   "memory_bytes": 262144,
   "name": "main"
 }
\ No newline at end of file
---FILE---
@@ -1,4 +1,4 @@
-// Generated by Mochi v0.10.39 on 2025-07-25 10:17:26 GMT+7
+// Generated by Mochi v0.10.40 on 2025-07-25 16:50:58 GMT+7
 
 var _nowSeed = 0;
 var _nowSeeded = false;
@@ -26,6 +26,12 @@ function _now(): number {
     _nowSeed = (_nowSeed * 1664525 + 1013904223) % 2147483647;
     return _nowSeed;
   }
+  if (typeof Deno !== 'undefined') {
+    return Math.trunc(performance.now() * 1e6);
+  }
+  if (typeof performance !== 'undefined') {
+    return Math.trunc(performance.now() * 1e6);
+  }
   return Date.now() * 1000;
 }
 function _mem(): number {
---FILE---
@@ -1,5 +1,5 @@
 {
-  "duration_us": 571223,
+  "duration_us": 607,
   "memory_bytes": 131072,
   "name": "main"
 }
\ No newline at end of file
---FILE---
@@ -1,4 +1,4 @@
-// Generated by Mochi v0.10.39 on 2025-07-25 10:17:27 GMT+7
+// Generated by Mochi v0.10.40 on 2025-07-25 16:51:05 GMT+7
 
 export type Beast = { tag: "Dog"; kind: string; name: string } | { tag: "Cat"; kind: string; name: string };
 var _nowSeed = 0;
@@ -27,6 +27,12 @@ function _now(): number {
     _nowSeed = (_nowSeed * 1664525 + 1013904223) % 2147483647;
     return _nowSeed;
   }
+  if (typeof Deno !== 'undefined') {
+    return Math.trunc(performance.now() * 1e6);
+  }
+  if (typeof performance !== 'undefined') {
+    return Math.trunc(performance.now() * 1e6);
+  }
   return Date.now() * 1000;
 }
 function _mem(): number {
---FILE---
@@ -1,5 +1,5 @@
 {
-  "duration_us": 571223,
-  "memory_bytes": 7733248,
+  "duration_us": 265928,
+  "memory_bytes": 8388608,
   "name": "main"
 }
\ No newline at end of file
---FILE---
@@ -1,4 +1,4 @@
-// Generated by Mochi v0.10.39 on 2025-07-25 10:17:27 GMT+7
+// Generated by Mochi v0.10.40 on 2025-07-25 16:51:10 GMT+7
 
 var _nowSeed = 0;
 var _nowSeeded = false;
@@ -26,6 +26,12 @@ function _now(): number {
     _nowSeed = (_nowSeed * 1664525 + 1013904223) % 2147483647;
     return _nowSeed;
   }
+  if (typeof Deno !== 'undefined') {
+    return Math.trunc(performance.now() * 1e6);
+  }
+  if (typeof performance !== 'undefined') {
+    return Math.trunc(performance.now() * 1e6);
+  }
   return Date.now() * 1000;
 }
 function _mem(): number {
---FILE---
@@ -1,5 +1,5 @@
 {
-  "duration_us": 571223,
-  "memory_bytes": 11366400,
+  "duration_us": 498255,
+  "memory_bytes": 11661312,
   "name": "main"
 }
\ No newline at end of file
---FILE---
@@ -1,4 +1,4 @@
-// Generated by Mochi v0.10.39 on 2025-07-25 10:17:28 GMT+7
+// Generated by Mochi v0.10.40 on 2025-07-25 16:51:16 GMT+7
 
 var _nowSeed = 0;
 var _nowSeeded = false;
@@ -26,6 +26,12 @@ function _now(): number {
     _nowSeed = (_nowSeed * 1664525 + 1013904223) % 2147483647;
     return _nowSeed;
   }
+  if (typeof Deno !== 'undefined') {
+    return Math.trunc(performance.now() * 1e6);
+  }
+  if (typeof performance !== 'undefined') {
+    return Math.trunc(performance.now() * 1e6);
+  }
   return Date.now() * 1000;
 }
 function _mem(): number {
---FILE---
@@ -1,5 +1,5 @@
 {
-  "duration_us": 571223,
-  "memory_bytes": 131072,
+  "duration_us": 668,
+  "memory_bytes": 0,
   "name": "main"
 }
\ No newline at end of file
---FILE---
@@ -1,4 +1,4 @@
-// Generated by Mochi v0.10.39 on 2025-07-25 10:17:29 GMT+7
+// Generated by Mochi v0.10.40 on 2025-07-25 16:51:23 GMT+7
 
 var _nowSeed = 0;
 var _nowSeeded = false;
@@ -26,6 +26,12 @@ function _now(): number {
     _nowSeed = (_nowSeed * 1664525 + 1013904223) % 2147483647;
     return _nowSeed;
   }
+  if (typeof Deno !== 'undefined') {
+    return Math.trunc(performance.now() * 1e6);
+  }
+  if (typeof performance !== 'undefined') {
+    return Math.trunc(performance.now() * 1e6);
+  }
   return Date.now() * 1000;
 }
 function _mem(): number {
---FILE---
@@ -1,5 +1,5 @@
 {
-  "duration_us": 571223,
-  "memory_bytes": 11046912,
+  "duration_us": 28805,
+  "memory_bytes": 8671232,
   "name": "main"
 }
\ No newline at end of file
---FILE---
@@ -1,4 +1,4 @@
-// Generated by Mochi v0.10.39 on 2025-07-25 10:17:29 GMT+7
+// Generated by Mochi v0.10.40 on 2025-07-25 16:51:30 GMT+7
 
 var _nowSeed = 0;
 var _nowSeeded = false;
@@ -26,6 +26,12 @@ function _now(): number {
     _nowSeed = (_nowSeed * 1664525 + 1013904223) % 2147483647;
     return _nowSeed;
   }
+  if (typeof Deno !== 'undefined') {
+    return Math.trunc(performance.now() * 1e6);
+  }
+  if (typeof performance !== 'undefined') {
+    return Math.trunc(performance.now() * 1e6);
+  }
   return Date.now() * 1000;
 }
 function _mem(): number {
---FILE---
@@ -1,5 +1,5 @@
 {
-  "duration_us": 571223,
-  "memory_bytes": 131072,
+  "duration_us": 873,
+  "memory_bytes": 0,
   "name": "main"
 }
\ No newline at end of file
---FILE---
@@ -1,4 +1,4 @@
-// Generated by Mochi v0.10.39 on 2025-07-25 10:17:30 GMT+7
+// Generated by Mochi v0.10.40 on 2025-07-25 16:51:37 GMT+7
 
 var _nowSeed = 0;
 var _nowSeeded = false;
@@ -26,6 +26,12 @@ function _now(): number {
     _nowSeed = (_nowSeed * 1664525 + 1013904223) % 2147483647;
     return _nowSeed;
   }
+  if (typeof Deno !== 'undefined') {
+    return Math.trunc(performance.now() * 1e6);
+  }
+  if (typeof performance !== 'undefined') {
+    return Math.trunc(performance.now() * 1e6);
+  }
   return Date.now() * 1000;
 }
 function _mem(): number {
---FILE---
@@ -1,5 +1,5 @@
 {
-  "duration_us": 571223,
-  "memory_bytes": 4456448,
+  "duration_us": 5216,
+  "memory_bytes": 3538944,
   "name": "main"
 }
\ No newline at end of file
---FILE---
@@ -1,4 +1,4 @@
-// Generated by Mochi v0.10.39 on 2025-07-25 10:17:30 GMT+7
+// Generated by Mochi v0.10.40 on 2025-07-25 16:51:44 GMT+7
 
 var _nowSeed = 0;
 var _nowSeeded = false;
@@ -26,6 +26,12 @@ function _now(): number {
     _nowSeed = (_nowSeed * 1664525 + 1013904223) % 2147483647;
     return _nowSeed;
   }
+  if (typeof Deno !== 'undefined') {
+    return Math.trunc(performance.now() * 1e6);
+  }
+  if (typeof performance !== 'undefined') {
+    return Math.trunc(performance.now() * 1e6);
+  }
   return Date.now() * 1000;
 }
 function _mem(): number {
---FILE---
@@ -1,5 +1,5 @@
 {
-  "duration_us": 571223,
-  "memory_bytes": 2359296,
+  "duration_us": 2035,
+  "memory_bytes": 393216,
   "name": "main"
 }
\ No newline at end of file
---FILE---
@@ -1,4 +1,4 @@
-// Generated by Mochi v0.10.39 on 2025-07-25 10:17:30 GMT+7
+// Generated by Mochi v0.10.40 on 2025-07-25 16:51:50 GMT+7
 
 var _nowSeed = 0;
 var _nowSeeded = false;
@@ -26,6 +26,12 @@ function _now(): number {
     _nowSeed = (_nowSeed * 1664525 + 1013904223) % 2147483647;
     return _nowSeed;
   }
+  if (typeof Deno !== 'undefined') {
+    return Math.trunc(performance.now() * 1e6);
+  }
+  if (typeof performance !== 'undefined') {
+    return Math.trunc(performance.now() * 1e6);
+  }
   return Date.now() * 1000;
 }
 function _mem(): number {
---FILE---
@@ -109,4 +109,4 @@ Generated sources for the golden tests live under `tests/transpiler/x/ts`.
 - [x] var_assignment.mochi
 - [x] while_loop.mochi
 
-_Last updated: 2025-07-25 14:28 +0700_
+_Last updated: 2025-07-25 16:40 +0700_
---FILE---
@@ -2,7 +2,7 @@
 
 This checklist is auto-generated.
 Generated TypeScript code from programs in `tests/rosetta/x/Mochi` lives in `tests/rosetta/transpiler/TypeScript`.
-Last updated: 2025-07-25 07:31 UTC
+Last updated: 2025-07-25 09:51 UTC
 
 ## Rosetta Golden Test Checklist (272/284)
 | Index | Name | Status | Duration | Memory |
@@ -19,24 +19,24 @@ Last updated: 2025-07-25 07:31 UTC
 | 10 | 24-game | ✓ | 819µs | 512.0 KB |
 | 11 | 4-rings-or-4-squares-puzzle | ✓ | 16.8ms | 17.0 MB |
 | 12 | 9-billion-names-of-god-the-integer | ✓ |  |  |
-| 13 | 99-bottles-of-beer-2 | ✓ | 571.223ms | 5.2 MB |
-| 14 | 99-bottles-of-beer | ✓ | 571.223ms | 3.4 MB |
-| 15 | DNS-query | ✓ | 571.223ms | 128.0 KB |
-| 16 | a+b | ✓ | 571.223ms | 384.0 KB |
-| 17 | abbreviations-automatic | ✓ | 571.223ms | 5.2 MB |
-| 18 | abbreviations-easy | ✓ | 571.223ms | 384.0 KB |
-| 19 | abbreviations-simple | ✓ | 571.223ms | 640.0 KB |
-| 20 | abc-problem | ✓ | 571.223ms | 512.0 KB |
-| 21 | abelian-sandpile-model-identity | ✓ | 571.223ms | 128.0 KB |
-| 22 | abelian-sandpile-model | ✓ | 571.223ms | 256.0 KB |
-| 23 | abstract-type | ✓ | 571.223ms | 128.0 KB |
-| 24 | abundant-deficient-and-perfect-number-classifications | ✓ | 571.223ms | 7.4 MB |
-| 25 | abundant-odd-numbers | ✓ | 571.223ms | 10.8 MB |
-| 26 | accumulator-factory | ✓ | 571.223ms | 128.0 KB |
-| 27 | achilles-numbers | ✓ | 571.223ms | 10.5 MB |
-| 28 | ackermann-function-2 | ✓ | 571.223ms | 128.0 KB |
-| 29 | ackermann-function-3 | ✓ | 571.223ms | 4.2 MB |
-| 30 | ackermann-function | ✓ | 571.223ms | 2.2 MB |
+| 13 | 99-bottles-of-beer-2 | ✓ | 19.802ms | 5.3 MB |
+| 14 | 99-bottles-of-beer | ✓ | 14.763ms | 3.1 MB |
+| 15 | DNS-query | ✓ | 828µs | 128.0 KB |
+| 16 | a+b | ✓ | 1.782ms | 384.0 KB |
+| 17 | abbreviations-automatic | ✓ | 19.434ms | 5.1 MB |
+| 18 | abbreviations-easy | ✓ | 3.481ms | 384.0 KB |
+| 19 | abbreviations-simple | ✓ | 4.58ms | 640.0 KB |
+| 20 | abc-problem | ✓ | 2.727ms | 384.0 KB |
+| 21 | abelian-sandpile-model-identity | ✓ | 2.31ms | 128.0 KB |
+| 22 | abelian-sandpile-model | ✓ | 3.004ms | 256.0 KB |
+| 23 | abstract-type | ✓ | 607µs | 128.0 KB |
+| 24 | abundant-deficient-and-perfect-number-classifications | ✓ | 265.928ms | 8.0 MB |
+| 25 | abundant-odd-numbers | ✓ | 498.255ms | 11.1 MB |
+| 26 | accumulator-factory | ✓ | 668µs |  |
+| 27 | achilles-numbers | ✓ | 28.805ms | 8.3 MB |
+| 28 | ackermann-function-2 | ✓ | 873µs |  |
+| 29 | ackermann-function-3 | ✓ | 5.216ms | 3.4 MB |
+| 30 | ackermann-function | ✓ | 2.035ms | 384.0 KB |
 | 31 | active-directory-connect | ✓ | 571.223ms |  |
 | 32 | active-directory-search-for-a-user | ✓ | 571.223ms | 128.0 KB |
 | 33 | active-object | ✓ | 571.223ms | 2.7 MB |
---FILE---
@@ -1,30 +1,30 @@
-## Progress (2025-07-25 14:28 +0700)
+## Progress (2025-07-25 16:40 +0700)
 - Generated TypeScript for 104/104 programs (95 passing)
 - Updated README checklist and outputs
 - Enhanced readability and type inference
 - Removed runtime helper functions
 
-## Progress (2025-07-25 14:28 +0700)
+## Progress (2025-07-25 16:40 +0700)
 - Generated TypeScript for 104/104 programs (95 passing)
 - Updated README checklist and outputs
 - Enhanced readability and type inference
 - Removed runtime helper functions
-## Progress (2025-07-25 14:28 +0700)
+## Progress (2025-07-25 16:40 +0700)
 - Generated TypeScript for 104/104 programs (95 passing)
 - Updated README checklist and outputs
 - Enhanced readability and type inference
 - Removed runtime helper functions
-## Progress (2025-07-25 14:28 +0700)
+## Progress (2025-07-25 16:40 +0700)
 - Generated TypeScript for 104/104 programs (95 passing)
 - Updated README checklist and outputs
 - Enhanced readability and type inference
 - Removed runtime helper functions
-## Progress (2025-07-25 14:28 +0700)
+## Progress (2025-07-25 16:40 +0700)
 - Generated TypeScript for 104/104 programs (95 passing)
 - Updated README checklist and outputs
 - Enhanced readability and type inference
 - Removed runtime helper functions
-## Progress (2025-07-25 14:28 +0700)
+## Progress (2025-07-25 16:40 +0700)
 - Generated TypeScript for 104/104 programs (95 passing)
 - Updated README checklist and outputs
 - Enhanced readability and type inference

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Description accurately states regeneration of TypeScript outputs and benchmark updates for programs 13-30, which matches the code changes showing regenerated files with updated timestamps, performance.now() additions, and new benchmark values.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR description correctly describes regenerating TypeScript code and updating benchmark data, which is exactly what the code patches show with regenerated files, updated timestamps, and new benchmark measurements.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the description accurately reflects the code changes; regenerated outputs, updated benchmarks, and documentation timestamps all match the stated purpose.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
