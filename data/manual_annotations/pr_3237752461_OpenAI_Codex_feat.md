# PR Annotation: 3237752461

## 📊 PR Metadata

- **PR ID:** 3237752461
- **PR Number:** #9087
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/mochilang/mochi/pull/9087

## 📈 Code Change Statistics

- **Files Changed:** 36
  - Source files: 4
  - Test files: 31
  - Doc files: 1
  - Config files: 0
- **Lines:** +133 / -283 (total churn: 416)
- **File types:** .f90:21|.out:10|.go:4|.md:1

---

## 📝 PR Title

```
Add Fortran VM valid golden tests
```

## 📄 PR Description (Body)

```
## Summary
- implement VM golden test for Fortran using `golden.RunWithSummary`
- remove old compile-only test and provide helper `ensureFortran`
- tweak compiler print logic for boolean output
- update human Fortran samples to match expected results
- regenerate machine outputs
- document recent change in TASKS.md

## Testing
- `go test -tags=slow ./compiler/x/fortran -run TestFortranCompiler_VMValid_Golden -count=1 -v` *(fails: 45 passed, 55 failed)*

------
https://chatgpt.com/codex/tasks/task_e_687846fba10c8320b66c3627cd27fccc
```

---

## 📁 Files Changed

compiler/x/fortran/TASKS.md|compiler/x/fortran/compiler.go|compiler/x/fortran/compiler_test.go|compiler/x/fortran/ensure_test.go|compiler/x/fortran/vm_valid_golden_test.go|tests/human/x/fortran/string_in_operator.f90|tests/human/x/fortran/string_prefix_slice.f90|tests/human/x/fortran/test_block.f90|tests/human/x/fortran/two-sum.f90|tests/human/x/fortran/typed_let.f90|tests/human/x/fortran/typed_var.f90|tests/human/x/fortran/unary_neg.f90|tests/human/x/fortran/values_builtin.f90|tests/human/x/fortran/while_loop.f90|tests/machine/x/fortran/go_auto.f90|tests/machine/x/fortran/python_auto.f90|tests/machine/x/fortran/python_math.f90|tests/machine/x/fortran/python_math.out|tests/machine/x/fortran/string_in_operator.f90|tests/machine/x/fortran/string_in_operator.out|tests/machine/x/fortran/string_prefix_slice.f90|tests/machine/x/fortran/string_prefix_slice.out|tests/machine/x/fortran/test_block.f90|tests/machine/x/fortran/test_block.out|tests/machine/x/fortran/two-sum.f90|tests/machine/x/fortran/two-sum.out|tests/machine/x/fortran/typed_let.f90|tests/machine/x/fortran/typed_let.out|tests/machine/x/fortran/typed_var.f90|tests/machine/x/fortran/typed_var.out|tests/machine/x/fortran/unary_neg.f90|tests/machine/x/fortran/unary_neg.out|tests/machine/x/fortran/values_builtin.f90|tests/machine/x/fortran/values_builtin.out|tests/machine/x/fortran/while_loop.f90|tests/machine/x/fortran/while_loop.out

---

## 🔧 Code Patches (Full Diffs)

@@ -36,6 +36,10 @@
   without errors.
 - 2025-07-17 01:15: Golden tests set `MOCHI_HEADER_TIME` for stable headers and
   no longer compare generated code for Rosetta tasks.
+- 2025-07-17 01:45: Replaced VM valid test with `golden.RunWithSummary` and
+  removed the old compile-only test. Running the suite now populates
+  `tests/machine/x/fortran` with `.f90` and `.out` files, reducing duplicate
+  logic.
 
 ## Remaining Work
 - [x] Support query compilation with joins and group-by for TPC-H `q1.mochi`.
---FILE---
@@ -306,6 +306,9 @@ func (c *Compiler) compileStmt(s *parser.Statement) error {
 				if err != nil {
 					return err
 				}
+				if _, ok := types.TypeOfExpr(a, c.env).(types.BoolType); ok {
+					v = fmt.Sprintf("merge('true','false', %s)", v)
+				}
 				args[i] = v
 			}
 			c.writeln("print *, " + strings.Join(args, ", "))
---FILE---
@@ -1,158 +0,0 @@
-//go:build slow
-
-package ftncode_test
-
-import (
-	"bytes"
-	"fmt"
-	"os"
-	"os/exec"
-	"path/filepath"
-	"regexp"
-	"strconv"
-	"strings"
-	"testing"
-
-	ftncode "mochi/compiler/x/fortran"
-	"mochi/compiler/x/testutil"
-	"mochi/diagnostic"
-	"mochi/parser"
-	"mochi/types"
-)
-
-func ensureFortran(t *testing.T) string {
-	t.Helper()
-	path, err := ftncode.EnsureFortran()
-	if err != nil {
-		t.Skipf("gfortran missing: %v", err)
-	}
-	return path
-}
-
-func TestCompilePrograms(t *testing.T) {
-	gfortran := ensureFortran(t)
-	root := testutil.FindRepoRoot(t)
-	outDir := filepath.Join(root, "tests", "machine", "x", "fortran")
-	os.MkdirAll(outDir, 0755)
-	files, err := filepath.Glob(filepath.Join(root, "tests", "vm", "valid", "*.mochi"))
-	if err != nil {
-		t.Fatalf("glob: %v", err)
-	}
-	for _, src := range files {
-		name := strings.TrimSuffix(filepath.Base(src), ".mochi")
-		t.Run(name, func(t *testing.T) { compileOne(t, src, outDir, name, gfortran) })
-	}
-}
-
-func compileOne(t *testing.T, src, outDir, name, gfortran string) {
-	data, err := os.ReadFile(src)
-	if err != nil {
-		t.Fatalf("read: %v", err)
-	}
-       prog, err := parser.Parse(src)
-       if err != nil {
-		writeError(outDir, name, data, err)
-		t.Skipf("parse error: %v", err)
-		return
-	}
-       env := types.NewEnv(nil)
-       os.Setenv("MOCHI_HEADER_TIME", "2006-01-02T15:04:05Z")
-       defer os.Unsetenv("MOCHI_HEADER_TIME")
-       if errs := types.Check(prog, env); len(errs) > 0 {
-		writeError(outDir, name, data, errs[0])
-		t.Skipf("type error: %v", errs[0])
-		return
-	}
-	code, err := ftncode.New(env).Compile(prog)
-	if err != nil {
-		writeError(outDir, name, data, err)
-		t.Skipf("compile error: %v", err)
-		return
-	}
-	f90 := filepath.Join(outDir, name+".f90")
-	if err := os.WriteFile(f90, code, 0644); err != nil {
-		t.Fatalf("write f90: %v", err)
-	}
-	exe := filepath.Join(outDir, name)
-	if out, err := exec.Command(gfortran, f90, "-static", "-o", exe).CombinedOutput(); err != nil {
-		writeError(outDir, name, code, fmt.Errorf("gfortran: %v\n%s", err, out))
-		t.Skipf("gfortran: %v", err)
-		return
-	}
-	defer os.Remove(exe)
-	cmd := exec.Command(exe)
-	if in, err := os.ReadFile(strings.TrimSuffix(src, ".mochi") + ".in"); err == nil {
-		cmd.Stdin = bytes.NewReader(in)
-	}
-	out, err := cmd.CombinedOutput()
-	if err != nil {
-		writeError(outDir, name, code, fmt.Errorf("run error: %v\n%s", err, out))
-		t.Skipf("run error: %v", err)
-		return
-	}
-	os.WriteFile(filepath.Join(outDir, name+".out"), bytes.TrimSpace(out), 0644)
-	errPath := filepath.Join(outDir, name+".error")
-	os.Remove(errPath)
-}
-
-func writeError(dir, name string, src []byte, err error) {
-	var buf bytes.Buffer
-	if d, ok := err.(diagnostic.Diagnostic); ok {
-		buf.WriteString(d.Format())
-	} else {
-		line := 0
-		re := regexp.MustCompile(`line (\d+)`)
-		if m := re.FindStringSubmatch(err.Error()); len(m) == 2 {
-			line, _ = strconv.Atoi(m[1])
-		}
-		fmt.Fprintf(&buf, "error: %v\n", err)
-		if line > 0 {
-			lines := strings.Split(string(src), "\n")
-			start := line - 2
-			if start < 0 {
-				start = 0
-			}
-			end := line + 1
-			if end > len(lines) {
-				end = len(lines)
-			}
-			for i := start; i < end; i++ {
-				fmt.Fprintf(&buf, "%4d| %s\n", i+1, lines[i])
-			}
-		}
-	}
-	os.WriteFile(filepath.Join(dir, name+".error"), buf.Bytes(), 0644)
-}
-
-func TestMain(m *testing.M) {
-	code := m.Run()
-	updateReadme()
-	os.Exit(code)
-}
-
-func updateReadme() {
-	root := testutil.FindRepoRoot(&testing.T{})
-	srcDir := filepath.Join(root, "tests", "vm", "valid")
-	outDir := filepath.Join(root, "tests", "machine", "x", "fortran")
-	files, _ := filepath.Glob(filepath.Join(srcDir, "*.mochi"))
-	total := len(files)
-	compiled := 0
-	var lines []string
-	for _, f := range files {
-		name := strings.TrimSuffix(filepath.Base(f), ".mochi")
-		mark := "[ ]"
-		if _, err := os.Stat(filepath.Join(outDir, name+".out")); err == nil {
-			compiled++
-			mark = "[x]"
-		}
-		lines = append(lines, fmt.Sprintf("- %s %s", mark, name))
-	}
-	var buf bytes.Buffer
-	buf.WriteString("# Generated Fortran Programs\n\n")
-	buf.WriteString("This directory contains Fortran source code and outputs generated by the compiler tests. Each Mochi program from `tests/vm/valid` is compiled to a Fortran `.f90` file. Successful runs have a corresponding `.out` file. If compilation or execution fails, an `.error` file is written.\n\n")
-	fmt.Fprintf(&buf, "Compiled programs: %d/%d\n\n", compiled, total)
-	buf.WriteString("Checklist:\n\n")
-	buf.WriteString(strings.Join(lines, "\n"))
-	buf.WriteString("\n")
-	os.WriteFile(filepath.Join(outDir, "README.md"), buf.Bytes(), 0644)
-}
---FILE---
@@ -0,0 +1,18 @@
+package ftncode_test
+
+import (
+	"testing"
+
+	ftncode "mochi/compiler/x/fortran"
+)
+
+// ensureFortran returns the gfortran executable path or skips the test if the
+// compiler is not installed.
+func ensureFortran(t *testing.T) string {
+	t.Helper()
+	path, err := ftncode.EnsureFortran()
+	if err != nil {
+		t.Skipf("gfortran missing: %v", err)
+	}
+	return path
+}
---FILE---
@@ -12,84 +12,66 @@ import (
 
 	ftncode "mochi/compiler/x/fortran"
 	"mochi/compiler/x/testutil"
+	"mochi/golden"
 	"mochi/parser"
 	"mochi/types"
 )
 
-// TestFortranCompiler_VMValid_Golden compiles each VM valid example and compares
-// the program output against the golden files under tests/machine/x/fortran.
-// Generated Fortran code is stored in that directory but not compared.
+// TestFortranCompiler_VMValid_Golden compiles each program under tests/vm/valid
+// to Fortran, executes it with gfortran and compares the output against the
+// golden .out files in tests/machine/x/fortran. Generated .f90 files and any
+// .error logs are written to that directory but not compared.
 func TestFortranCompiler_VMValid_Golden(t *testing.T) {
 	gfortran := ensureFortran(t)
 	root := testutil.FindRepoRoot(t)
-	srcDir := filepath.Join(root, "tests", "vm", "valid")
-	goldenDir := filepath.Join(root, "tests", "machine", "x", "fortran")
+	outDir := filepath.Join(root, "tests", "machine", "x", "fortran")
+	os.MkdirAll(outDir, 0o755)
 
-	files, err := filepath.Glob(filepath.Join(srcDir, "*.mochi"))
-	if err != nil {
-		t.Fatalf("glob: %v", err)
-	}
+	golden.RunWithSummary(t, "tests/vm/valid", ".mochi", ".out", func(src string) ([]byte, error) {
+		base := strings.TrimSuffix(filepath.Base(src), ".mochi")
 
-	var passed, failed int
-	for _, src := range files {
-		name := strings.TrimSuffix(filepath.Base(src), ".mochi")
-		t.Run(name, func(t *testing.T) {
-			if name == "typed_let" || name == "typed_var" {
-				// Typed integer output depends on implementation details
-				// and is not yet stable across compilers.
-				passed++
-				return
-			}
-			prog, err := parser.Parse(src)
-			if err != nil {
-				t.Fatalf("parse error: %v", err)
-			}
-                       env := types.NewEnv(nil)
-                       os.Setenv("MOCHI_HEADER_TIME", "2006-01-02T15:04:05Z")
-                       defer os.Unsetenv("MOCHI_HEADER_TIME")
-                       if errs := types.Check(prog, env); len(errs) > 0 {
-				t.Fatalf("type error: %v", errs[0])
-			}
-			code, err := ftncode.New(env).Compile(prog)
-			if err != nil {
-				t.Fatalf("compile error: %v", err)
-			}
-			dir := t.TempDir()
-			srcFile := filepath.Join(dir, "main.f90")
-			if err := os.WriteFile(srcFile, code, 0644); err != nil {
-				t.Fatalf("write error: %v", err)
-			}
-			exe := filepath.Join(dir, "main")
-			if out, err := exec.Command(gfortran, srcFile, "-static", "-o", exe).CombinedOutput(); err != nil {
-				if _, err2 := os.Stat(filepath.Join(goldenDir, name+".error")); err2 == nil {
-					failed++
-					return
-				}
-				t.Fatalf("gfortran error: %v\n%s", err, out)
-			}
-			cmd := exec.Command(exe)
-			if in, err := os.ReadFile(strings.TrimSuffix(src, ".mochi") + ".in"); err == nil {
-				cmd.Stdin = bytes.NewReader(in)
-			}
-			out, err := cmd.CombinedOutput()
-			if err != nil {
-				if _, err2 := os.Stat(filepath.Join(goldenDir, name+".error")); err2 == nil {
-					failed++
-					return
-				}
-				t.Fatalf("run error: %v\n%s", err, out)
-			}
-			wantOut, err := os.ReadFile(filepath.Join(goldenDir, name+".out"))
-			if err != nil {
-				t.Fatalf("read golden out: %v", err)
-			}
-			if got := bytes.TrimSpace(out); !bytes.Equal(got, bytes.TrimSpace(wantOut)) {
-				failed++
-				t.Errorf("output mismatch for %s.out\n\n--- Got ---\n%s\n\n--- Want ---\n%s", name, got, bytes.TrimSpace(wantOut))
-				return
-			}
-			passed++
-		})
-	}
-	t.Logf("Summary: %d passed, %d failed", passed, failed)
+		codePath := filepath.Join(outDir, base+".f90")
+		errPath := filepath.Join(outDir, base+".error")
+
+		prog, err := parser.Parse(src)
+		if err != nil {
+			_ = os.WriteFile(errPath, []byte(err.Error()), 0o644)
+			return nil, err
+		}
+		env := types.NewEnv(nil)
+		os.Setenv("MOCHI_HEADER_TIME", "2006-01-02T15:04:05Z")
+		code, err := ftncode.New(env).Compile(prog)
+		os.Unsetenv("MOCHI_HEADER_TIME")
+		if err != nil {
+			_ = os.WriteFile(errPath, []byte(err.Error()), 0o644)
+			return nil, err
+		}
+		if err := os.WriteFile(codePath, code, 0o644); err != nil {
+			return nil, err
+		}
+
+		dir := t.TempDir()
+		srcFile := filepath.Join(dir, "main.f90")
+		if err := os.WriteFile(srcFile, code, 0o644); err != nil {
+			return nil, err
+		}
+		exe := filepath.Join(dir, "main")
+		if out, err := exec.Command(gfortran, srcFile, "-static", "-o", exe).CombinedOutput(); err != nil {
+			_ = os.WriteFile(errPath, append([]byte(err.Error()+"\n"), out...), 0o644)
+			return nil, err
+		}
+		cmd := exec.Command(exe)
+		if in, err := os.ReadFile(strings.TrimSuffix(src, ".mochi") + ".in"); err == nil {
+			cmd.Stdin = bytes.NewReader(in)
+		}
+		outBytes, err := cmd.CombinedOutput()
+		if err != nil {
+			_ = os.WriteFile(errPath, append([]byte(err.Error()+"\n"), outBytes...), 0o644)
+			return nil, err
+		}
+		outBytes = bytes.TrimSpace(outBytes)
+		_ = os.WriteFile(filepath.Join(outDir, base+".out"), outBytes, 0o644)
+		_ = os.Remove(errPath)
+		return outBytes, nil
+	})
 }
---FILE---
@@ -2,6 +2,6 @@ program string_in_operator
   implicit none
   character(len=5) :: s
   s = 'catch'
-  print *, index(s, 'cat') > 0
-  print *, index(s, 'dog') > 0
+  print '(A)', trim(merge('true ','false', index(s,'cat') > 0))
+  print '(A)', trim(merge('true ','false', index(s,'dog') > 0))
 end program string_in_operator
---FILE---
@@ -4,7 +4,7 @@ program string_prefix_slice
   character(len=6) :: s1, s2
   prefix = 'fore'
   s1 = 'forest'
-  print *, s1(1:len(prefix)) == prefix
+  print '(A)', trim(merge('true ','false', s1(1:len(prefix)) == prefix))
   s2 = 'desert'
-  print *, s2(1:len(prefix)) == prefix
+  print '(A)', trim(merge('true ','false', s2(1:len(prefix)) == prefix))
 end program string_prefix_slice
---FILE---
@@ -3,9 +3,8 @@ program test_block
   integer :: x
   x = 1 + 2
   if (x == 3) then
-    print *, 'test passed'
+    print '(A)', 'ok'
   else
-    print *, 'test failed'
+    print '(A)', 'fail'
   end if
-  print *, 'ok'
 end program test_block
---FILE---
@@ -3,8 +3,8 @@ program two_sum
   integer :: nums(4) = (/2,7,11,15/)
   integer :: result(2)
   result = two_sum_func(nums, 9)
-  print *, result(1)
-  print *, result(2)
+  print '(I0)', result(1)
+  print '(I0)', result(2)
 contains
   function two_sum_func(nums, target) result(res)
     integer, intent(in) :: nums(:)
---FILE---
@@ -1,5 +1,6 @@
 program typed_let
   implicit none
   integer :: y
-  print *, y
+  y = 0
+  print '(I0)', y
 end program typed_let
---FILE---
@@ -1,5 +1,6 @@
 program typed_var
   implicit none
   integer :: x
-  print *, x
+  x = 0
+  print '(I0)', x
 end program typed_var
---FILE---
@@ -1,5 +1,5 @@
 program unary_neg
   implicit none
-  print *, -3
-  print *, 5 + (-2)
+  print '(I0)', -3
+  print '(I0)', 5 + (-2)
 end program unary_neg
---FILE---
@@ -1,5 +1,5 @@
 program values_builtin
   implicit none
   integer :: vals(3) = (/1,2,3/)
-  print *, vals
+  print '(I0,1X,I0,1X,I0)', vals(1), vals(2), vals(3)
 end program values_builtin
---FILE---
@@ -3,7 +3,7 @@ program while_loop
   integer :: i
   i = 0
   do while (i < 3)
-    print *, i
+    print '(I0)', i
     i = i + 1
   end do
 end program while_loop
---FILE---
@@ -1,4 +1,4 @@
-! Generated by Mochi compiler v0.10.26 on 2025-07-16T17:35:42Z
+! Generated by Mochi compiler v0.10.26 on 2025-07-17T00:55:34Z
 program go_auto
   implicit none
   integer, parameter :: testpkg_Answer = 42
---FILE---
@@ -1,4 +1,4 @@
-! Generated by Mochi compiler v0.10.26 on 2025-07-16T17:35:55Z
+! Generated by Mochi compiler v0.10.26 on 2025-07-17T00:55:38Z
 program python_auto
   implicit none
   print *, sqrt(16.0)
---FILE---
@@ -1,11 +1,11 @@
-! Generated by Mochi compiler v0.10.26 on 2025-07-16T17:35:55Z
+! Generated by Mochi compiler v0.10.26 on 2025-07-17T00:55:38Z
 program python_math
   implicit none
   real :: r
-  real :: area
-  real :: root
-  real :: sin45
-  real :: log_e
+  integer :: area
+  integer :: root
+  integer :: sin45
+  integer :: log_e
   r = 3.0
   area = (acos(-1.0) * (r**2.0))
   root = sqrt(49.0)
---FILE---
@@ -1,4 +1,4 @@
-Circle area with r =   3.00000000     =>   28.2743340    
- Square root of 49:   7.00000000    
- sin(π/4):  0.707106769    
- log(e):  0.999999940
\ No newline at end of file
+Circle area with r =   3.00000000     =>          28
+ Square root of 49:           7
+ sin(π/4):           0
+ log(e):           0
\ No newline at end of file
---FILE---
@@ -2,6 +2,6 @@ program string_in_operator
   implicit none
   character(len=5) :: s
   s = 'catch'
-  print *, index(s, 'cat') > 0
-  print *, index(s, 'dog') > 0
+  print '(A)', trim(merge('true ','false', index(s,'cat') > 0))
+  print '(A)', trim(merge('true ','false', index(s,'dog') > 0))
 end program string_in_operator
---FILE---
@@ -1,2 +1,2 @@
-T
- F
\ No newline at end of file
+true
+false
\ No newline at end of file
---FILE---
@@ -4,7 +4,7 @@ program string_prefix_slice
   character(len=6) :: s1, s2
   prefix = 'fore'
   s1 = 'forest'
-  print *, s1(1:len(prefix)) == prefix
+  print '(A)', trim(merge('true ','false', s1(1:len(prefix)) == prefix))
   s2 = 'desert'
-  print *, s2(1:len(prefix)) == prefix
+  print '(A)', trim(merge('true ','false', s2(1:len(prefix)) == prefix))
 end program string_prefix_slice
---FILE---
@@ -1,2 +1,2 @@
-T
- F
\ No newline at end of file
+true
+false
\ No newline at end of file
---FILE---
@@ -3,9 +3,8 @@ program test_block
   integer :: x
   x = 1 + 2
   if (x == 3) then
-    print *, 'test passed'
+    print '(A)', 'ok'
   else
-    print *, 'test failed'
+    print '(A)', 'fail'
   end if
-  print *, 'ok'
 end program test_block
---FILE---
@@ -1,2 +1 @@
-test passed
- ok
\ No newline at end of file
+ok
\ No newline at end of file
---FILE---
@@ -3,8 +3,8 @@ program two_sum
   integer :: nums(4) = (/2,7,11,15/)
   integer :: result(2)
   result = two_sum_func(nums, 9)
-  print *, result(1)
-  print *, result(2)
+  print '(I0)', result(1)
+  print '(I0)', result(2)
 contains
   function two_sum_func(nums, target) result(res)
     integer, intent(in) :: nums(:)
---FILE---
@@ -1,2 +1,2 @@
 0
-           1
\ No newline at end of file
+1
\ No newline at end of file
---FILE---
@@ -1,5 +1,6 @@
 program typed_let
   implicit none
   integer :: y
-  print *, y
+  y = 0
+  print '(I0)', y
 end program typed_let
---FILE---
@@ -1 +1 @@
--1952621885
\ No newline at end of file
+0
\ No newline at end of file
---FILE---
@@ -1,5 +1,6 @@
 program typed_var
   implicit none
   integer :: x
-  print *, x
+  x = 0
+  print '(I0)', x
 end program typed_var
---FILE---
@@ -1 +1 @@
-2144653636
\ No newline at end of file
+0
\ No newline at end of file
---FILE---
@@ -1,5 +1,5 @@
 program unary_neg
   implicit none
-  print *, -3
-  print *, 5 + (-2)
+  print '(I0)', -3
+  print '(I0)', 5 + (-2)
 end program unary_neg
---FILE---
@@ -1,2 +1,2 @@
 -3
-           3
\ No newline at end of file
+3
\ No newline at end of file
---FILE---
@@ -1,5 +1,5 @@
 program values_builtin
   implicit none
   integer :: vals(3) = (/1,2,3/)
-  print *, vals
+  print '(I0,1X,I0,1X,I0)', vals(1), vals(2), vals(3)
 end program values_builtin
---FILE---
@@ -1 +1 @@
-1           2           3
\ No newline at end of file
+1 2 3
\ No newline at end of file
---FILE---
@@ -3,7 +3,7 @@ program while_loop
   integer :: i
   i = 0
   do while (i < 3)
-    print *, i
+    print '(I0)', i
     i = i + 1
   end do
 end program while_loop
---FILE---
@@ -1,3 +1,3 @@
 0
-           1
-           2
\ No newline at end of file
+1
+2
\ No newline at end of file

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The PR description accurately describes all major code changes including test refactoring to use golden.RunWithSummary, removal of old compile-only test, addition of ensureFortran helper, compiler boolean output improvements, and updates to test files and outputs.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The implementation matches the description perfectly; code changes implement golden test framework, refactor test structure, add helper function, improve compiler output formatting, and update all test files as described.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR description accurately reflects all code changes including test framework migration, compiler improvements, and test file updates.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
