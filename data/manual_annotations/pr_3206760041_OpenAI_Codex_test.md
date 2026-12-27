# PR Annotation: 3206760041

## 📊 PR Metadata

- **PR ID:** 3206760041
- **PR Number:** #5795
- **Agent:** OpenAI Codex
- **Task Type:** Test
- **GitHub URL:** https://github.com/mochilang/mochi/pull/5795

## 📈 Code Change Statistics

- **Files Changed:** 23
  - Source files: 1
  - Test files: 21
  - Doc files: 1
  - Config files: 0
- **Lines:** +277 / -2 (total churn: 279)
- **File types:** .out:21|.md:1|.go:1

---

## 📝 PR Title

```
Regenerate Java golden tests
```

## 📄 PR Description (Body)

```
## Summary
- expand Java compiler golden tests to also execute programs via the Mochi VM
- regenerate golden outputs for successful valid programs
- record failing cases in `compile/x/java/ERRORS.md`

## Testing
- `go test ./compile/x/java -tags slow -run TestJavaCompiler_GoldenOutput -count=1` *(fails: exit status 1)*

------
https://chatgpt.com/codex/tasks/task_e_686aa0402ad0832089e370f6f5f2506b
```

---

## 📁 Files Changed

compile/x/java/ERRORS.md|compile/x/java/compiler_test.go|tests/compiler/valid/closure.java.out|tests/compiler/valid/fold_pure_let.java.out|tests/compiler/valid/for_list_collection.java.out|tests/compiler/valid/for_loop.java.out|tests/compiler/valid/for_string_collection.java.out|tests/compiler/valid/fun_call.java.out|tests/compiler/valid/fun_expr_in_let.java.out|tests/compiler/valid/grouped_expr.java.out|tests/compiler/valid/if_else.java.out|tests/compiler/valid/len_builtin.java.out|tests/compiler/valid/let_and_print.java.out|tests/compiler/valid/map_index.java.out|tests/compiler/valid/map_iterate.java.out|tests/compiler/valid/map_ops.java.out|tests/compiler/valid/map_set.java.out|tests/compiler/valid/match_expr.java.out|tests/compiler/valid/print_hello.java.out|tests/compiler/valid/string_index.java.out|tests/compiler/valid/test_block.java.out|tests/compiler/valid/var_assignment.java.out|tests/compiler/valid/while_loop.java.out

---

## 🔧 Code Patches (Full Diffs)

@@ -0,0 +1,18 @@
+# Errors
+
+The following tests failed during `TestJavaCompiler_GoldenOutput`:
+
+- break_continue
+- cross_join
+- generate_echo
+- generate_embedding
+- join
+- join_filter_pag
+- list_index
+- list_set
+- local_recursion
+- reduce
+- two_sum
+- union_inorder
+- union_match
+- union_slice
---FILE---
@@ -66,7 +66,11 @@ func TestJavaCompiler_SubsetPrograms(t *testing.T) {
 }
 
 func TestJavaCompiler_GoldenOutput(t *testing.T) {
-	golden.Run(t, "tests/compiler/java", ".mochi", ".java.out", func(src string) ([]byte, error) {
+	if err := javacode.EnsureJavac(); err != nil {
+		t.Skipf("javac not installed: %v", err)
+	}
+
+	runCompile := func(src string) ([]byte, error) {
 		prog, err := parser.Parse(src)
 		if err != nil {
 			return nil, fmt.Errorf("❌ parse error: %w", err)
@@ -75,12 +79,53 @@ func TestJavaCompiler_GoldenOutput(t *testing.T) {
 		if errs := types.Check(prog, env); len(errs) > 0 {
 			return nil, fmt.Errorf("❌ type error: %v", errs[0])
 		}
+
 		code, err := javacode.New(env).Compile(prog)
 		if err != nil {
 			return nil, fmt.Errorf("❌ compile error: %w", err)
 		}
+
+		dir := t.TempDir()
+		file := filepath.Join(dir, "Main.java")
+		if err := os.WriteFile(file, code, 0644); err != nil {
+			return nil, fmt.Errorf("write error: %w", err)
+		}
+		if out, err := exec.Command("javac", "-d", dir, file).CombinedOutput(); err != nil {
+			return nil, fmt.Errorf("❌ javac error: %w\n%s", err, out)
+		}
+
+		mainClass := "Main"
+		if prog.Package != "" {
+			mainClass = prog.Package + ".Main"
+		}
+		cmd := exec.Command("java", "-cp", dir, mainClass)
+		if data, err := os.ReadFile(strings.TrimSuffix(src, ".mochi") + ".in"); err == nil {
+			cmd.Stdin = bytes.NewReader(data)
+		}
+		gotOut, err := cmd.CombinedOutput()
+		if err != nil {
+			return nil, fmt.Errorf("❌ java run error: %w\n%s", err, gotOut)
+		}
+
+		modRoot, _ := mod.FindRoot(filepath.Dir(src))
+		interp := interpreter.New(prog, env, modRoot)
+		var wantBuf bytes.Buffer
+		interp.Env().SetWriter(&wantBuf)
+		if err := interp.Run(); err != nil {
+			return nil, fmt.Errorf("vm run error: %w", err)
+		}
+
+		got := bytes.TrimSpace(gotOut)
+		want := bytes.TrimSpace(wantBuf.Bytes())
+		if !bytes.Equal(got, want) {
+			return nil, fmt.Errorf("runtime output mismatch\n\n--- Got ---\n%s\n\n--- Want ---\n%s\n", got, want)
+		}
+
 		return bytes.TrimSpace(code), nil
-	})
+	}
+
+	golden.Run(t, "tests/compiler/valid", ".mochi", ".java.out", runCompile)
+	golden.Run(t, "tests/compiler/java", ".mochi", ".java.out", runCompile)
 }
 
 // runLeetExample compiles and runs the Mochi LeetCode example with the given id.
---FILE---
@@ -0,0 +1,12 @@
+public class Main {
+  static java.util.function.Function<Integer, Integer> makeAdder(int n) {
+    return (x) -> {
+      return (x + n);
+    };
+  }
+
+  public static void main(String[] args) {
+    java.util.function.Function<Integer, Integer> add10 = makeAdder(10);
+    System.out.println(add10.apply(7));
+  }
+}
---FILE---
@@ -0,0 +1,11 @@
+public class Main {
+  static int sumN(int n) {
+    return ((n * (n + 1)) / 2);
+  }
+
+  public static void main(String[] args) {
+    int n = 10;
+    System.out.println(sumN(n));
+    System.out.println(n);
+  }
+}
---FILE---
@@ -0,0 +1,7 @@
+public class Main {
+  public static void main(String[] args) {
+    for (var n : new int[] {1, 2, 3}) {
+      System.out.println(n);
+    }
+  }
+}
---FILE---
@@ -0,0 +1,7 @@
+public class Main {
+  public static void main(String[] args) {
+    for (int i = 1; i < 4; i++) {
+      System.out.println(i);
+    }
+  }
+}
---FILE---
@@ -0,0 +1,7 @@
+public class Main {
+  public static void main(String[] args) {
+    for (var ch : "hi".toCharArray()) {
+      System.out.println(ch);
+    }
+  }
+}
---FILE---
@@ -0,0 +1,9 @@
+public class Main {
+  static int add(int a, int b) {
+    return (a + b);
+  }
+
+  public static void main(String[] args) {
+    System.out.println(add(2, 3));
+  }
+}
---FILE---
@@ -0,0 +1,9 @@
+public class Main {
+  public static void main(String[] args) {
+    java.util.function.Function<Integer, Integer> square =
+        (x) -> {
+          return (x * x);
+        };
+    System.out.println(square.apply(6));
+  }
+}
---FILE---
@@ -0,0 +1,6 @@
+public class Main {
+  public static void main(String[] args) {
+    int value = ((1 + 2) * 3);
+    System.out.println(value);
+  }
+}
---FILE---
@@ -0,0 +1,10 @@
+public class Main {
+  public static void main(String[] args) {
+    int x = 5;
+    if ((x > 3)) {
+      System.out.println("big");
+    } else {
+      System.out.println("small");
+    }
+  }
+}
---FILE---
@@ -0,0 +1,5 @@
+public class Main {
+  public static void main(String[] args) {
+    System.out.println(new int[] {1, 2, 3}.length);
+  }
+}
---FILE---
@@ -0,0 +1,7 @@
+public class Main {
+  public static void main(String[] args) {
+    int a = 10;
+    int b = 20;
+    System.out.println((a + b));
+  }
+}
---FILE---
@@ -0,0 +1,7 @@
+public class Main {
+  public static void main(String[] args) {
+    java.util.Map<String, Integer> scores =
+        new java.util.HashMap<>(java.util.Map.of("Alice", 10, "Bob", 15));
+    System.out.println(scores.get("Bob"));
+  }
+}
---FILE---
@@ -0,0 +1,12 @@
+public class Main {
+  public static void main(String[] args) {
+    java.util.Map<Integer, Boolean> m = new java.util.HashMap<>();
+    m.put(1, true);
+    m.put(2, true);
+    int sum = 0;
+    for (var k : m.keySet()) {
+      sum = (sum + k);
+    }
+    System.out.println(sum);
+  }
+}
---FILE---
@@ -0,0 +1,30 @@
+public class Main {
+  public static void main(String[] args) {
+    java.util.Map<Integer, Integer> m = new java.util.HashMap<>();
+    m.put(1, 10);
+    m.put(2, 20);
+    if (_in(1, m)) {
+      System.out.println(m.get(1));
+    }
+    System.out.println(m.get(2));
+  }
+
+  static boolean _in(Object item, Object col) {
+    if (col instanceof String s && item instanceof String sub) return s.contains(sub);
+    if (col instanceof java.util.Map<?, ?> m) return m.containsKey(item);
+    if (col != null && col.getClass().isArray()) {
+      int n = java.lang.reflect.Array.getLength(col);
+      for (int i = 0; i < n; i++) {
+        if (java.util.Objects.equals(java.lang.reflect.Array.get(col, i), item)) return true;
+      }
+      return false;
+    }
+    if (col instanceof Iterable<?> it) {
+      for (Object v : it) {
+        if (java.util.Objects.equals(v, item)) return true;
+      }
+      return false;
+    }
+    return false;
+  }
+}
---FILE---
@@ -0,0 +1,7 @@
+public class Main {
+  public static void main(String[] args) {
+    java.util.Map<String, Integer> scores = new java.util.HashMap<>(java.util.Map.of("a", 1));
+    scores.put("b", 2);
+    System.out.println(scores.get("b"));
+  }
+}
---FILE---
@@ -0,0 +1,17 @@
+public class Main {
+  public static void main(String[] args) {
+    int x = 2;
+    String label =
+        (new java.util.function.Supplier<String>() {
+              public String get() {
+                Object _t = x;
+                if (java.util.Objects.equals(_t, 1)) return "one";
+                if (java.util.Objects.equals(_t, 2)) return "two";
+                if (java.util.Objects.equals(_t, 3)) return "three";
+                return "unknown";
+              }
+            })
+            .get();
+    System.out.println(label);
+  }
+}
---FILE---
@@ -0,0 +1,5 @@
+public class Main {
+  public static void main(String[] args) {
+    System.out.println("hello");
+  }
+}
---FILE---
@@ -0,0 +1,13 @@
+public class Main {
+  public static void main(String[] args) {
+    String text = "hello";
+    System.out.println(_indexString(text, 1));
+  }
+
+  static String _indexString(String s, int i) {
+    char[] runes = s.toCharArray();
+    if (i < 0) i += runes.length;
+    if (i < 0 || i >= runes.length) throw new RuntimeException("index out of range");
+    return String.valueOf(runes[i]);
+  }
+}
---FILE---
@@ -0,0 +1,15 @@
+public class Main {
+  static void test_addition_works() {
+    int x = (1 + 2);
+    expect((x == 3));
+  }
+
+  public static void main(String[] args) {
+    test_addition_works();
+    System.out.println("ok");
+  }
+
+  static void expect(boolean cond) {
+    if (!cond) throw new RuntimeException("expect failed");
+  }
+}
---FILE---
@@ -0,0 +1,7 @@
+public class Main {
+  public static void main(String[] args) {
+    int x = 1;
+    x = 2;
+    System.out.println(x);
+  }
+}
---FILE---
@@ -0,0 +1,9 @@
+public class Main {
+  public static void main(String[] args) {
+    int i = 0;
+    while ((i < 3)) {
+      System.out.println(i);
+      i = (i + 1);
+    }
+  }
+}

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Changes extend Java golden tests to compile and run via the VM, regenerate expected outputs, and record failing cases exactly as summarized in the PR body.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Diff shows new ERROR list, enhanced test harness, and many updated .out files consistent with the stated regeneration and execution of Java compiler tests.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Description and implementation both focus on regenerating Java golden tests and documenting failing cases, with no significant mismatch in scope or intent.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
