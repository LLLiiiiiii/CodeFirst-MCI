# PR Annotation: 3158819691

## 📊 PR Metadata

- **PR ID:** 3158819691
- **PR Number:** #2048
- **Agent:** OpenAI Codex
- **Task Type:** Refactor
- **GitHub URL:** https://github.com/mochilang/mochi/pull/2048

## 📈 Code Change Statistics

- **Files Changed:** 15
  - Source files: 5
  - Test files: 9
  - Doc files: 1
  - Config files: 0
- **Lines:** +2 / -706 (total churn: 708)
- **File types:** .out:6|.go:5|.mochi:3|.md:1

---

## 📝 PR Title

```
Remove COBOL backend
```

## 📄 PR Description (Body)

```
## Summary
- remove COBOL compiler and tests
- drop COBOL references from CLI tools

## Testing
- `go test ./...`

------
https://chatgpt.com/codex/tasks/task_e_685386fa3e24832082b5048288c2720d
```

---

## 📁 Files Changed

cmd/leetcode-runner/main.go|cmd/mochi/main.go|compile/cobol/README.md|compile/cobol/compiler.go|compile/cobol/compiler_test.go|compile/cobol/tools.go|tests/compiler/cobol/float_literals.cob.out|tests/compiler/cobol/float_literals.mochi|tests/compiler/cobol/float_literals.out|tests/compiler/cobol/for_loop.cob.out|tests/compiler/cobol/for_loop.mochi|tests/compiler/cobol/for_loop.out|tests/compiler/cobol/two_sum.cob.out|tests/compiler/cobol/two_sum.mochi|tests/compiler/cobol/two_sum.out

---

## 🔧 Code Patches (Full Diffs)

@@ -14,7 +14,6 @@ import (
 
 	ccode "mochi/compile/c"
 	cljcode "mochi/compile/clj"
-	cobolcode "mochi/compile/cobol"
 	cppcode "mochi/compile/cpp"
 	cscode "mochi/compile/cs"
 	dartcode "mochi/compile/dart"
@@ -203,8 +202,6 @@ func buildOne(src, lang string, run bool) error {
 		data, err = ccode.New(env).Compile(prog)
 	case "clj":
 		data, err = cljcode.New(env).Compile(prog)
-	case "cobol":
-		data, err = cobolcode.New(env).Compile(prog)
 	case "cs":
 		data, err = cscode.New(env).Compile(prog)
 	case "dart":
@@ -296,31 +293,6 @@ func runOutput(file, lang string) error {
 		cmd.Stdout = os.Stdout
 		cmd.Stderr = os.Stderr
 		return cmd.Run()
-	case "cobol":
-		if err := cobolcode.EnsureCOBOL(); err != nil {
-			return err
-		}
-		tmpDir, err := os.MkdirTemp("", "mochi-cobol")
-		if err != nil {
-			return err
-		}
-		defer os.RemoveAll(tmpDir)
-		src := filepath.Join(tmpDir, "prog.cob")
-		data, err := os.ReadFile(file)
-		if err != nil {
-			return err
-		}
-		if err := os.WriteFile(src, data, 0644); err != nil {
-			return err
-		}
-		exe := filepath.Join(tmpDir, "prog")
-		if out, err := exec.Command("cobc", "-free", "-x", src, "-o", exe).CombinedOutput(); err != nil {
-			return fmt.Errorf("cobc: %v\n%s", err, out)
-		}
-		cmd := exec.Command(exe)
-		cmd.Stdout = os.Stdout
-		cmd.Stderr = os.Stderr
-		return cmd.Run()
 	case "cpp":
 		cpp, err := cppcode.EnsureCPP()
 		if err != nil {
---FILE---
@@ -33,7 +33,6 @@ import (
 	"mochi/ast"
 	ccode "mochi/compile/c"
 	cljcode "mochi/compile/clj"
-	cobolcode "mochi/compile/cobol"
 	cppcode "mochi/compile/cpp"
 	cscode "mochi/compile/cs"
 	dartcode "mochi/compile/dart"
@@ -109,7 +108,7 @@ type TestCmd struct {
 type BuildCmd struct {
 	File          string `arg:"positional,required" help:"Path to .mochi source file"`
 	Out           string `arg:"-o" help:"Output file path"`
-	Target        string `arg:"--target" help:"Output language (c|clj|cobol|cpp|cs|dart|erlang|ex|fortran|fs|go|hs|java|jvm|kt|lua|ocaml|pas|php|pl|py|python|rb|rkt|rust|scala|scheme|st|swift|ts|wasm|zig|all)"`
+	Target        string `arg:"--target" help:"Output language (c|clj|cpp|cs|dart|erlang|ex|fortran|fs|go|hs|java|jvm|kt|lua|ocaml|pas|php|pl|py|python|rb|rkt|rust|scala|scheme|st|swift|ts|wasm|zig|all)"`
 	All           bool   `arg:"--all" help:"Compile to all supported targets"`
 	WasmToolchain string `arg:"--wasm-toolchain" help:"WASM toolchain (go|tinygo)"`
 }
@@ -138,7 +137,7 @@ var (
 	cTitle     = color.New(color.FgCyan, color.Bold).SprintFunc()
 	cFile      = color.New(color.FgHiBlue, color.Bold).SprintFunc()
 	allTargets = []string{
-		"c", "clj", "cobol", "cpp", "cs", "dart", "erlang", "ex",
+		"c", "clj", "cpp", "cs", "dart", "erlang", "ex",
 		"fortran", "fs", "go", "hs", "java", "jvm", "kt", "lua",
 		"ocaml", "pas", "php", "pl", "py", "rb", "rkt", "rust",
 		"scala", "scheme", "st", "swift", "ts", "wasm", "zig",
@@ -473,8 +472,6 @@ func build(cmd *BuildCmd) error {
 			target = "c"
 		case ".clj":
 			target = "clj"
-		case ".cob":
-			target = "cobol"
 		case ".cpp":
 			target = "cpp"
 		case ".cs":
@@ -577,18 +574,6 @@ func build(cmd *BuildCmd) error {
 			status = "error"
 			msg = err.Error()
 		}
-	case "cobol":
-		if out == "" {
-			out = base + ".cob"
-		}
-		code, err := cobolcode.New(env).Compile(prog)
-		if err == nil {
-			err = os.WriteFile(out, code, 0644)
-		}
-		if err != nil {
-			status = "error"
-			msg = err.Error()
-		}
 	case "cpp":
 		if out == "" {
 			out = base + ".cpp"
---FILE---
@@ -1,153 +0,0 @@
-# COBOL Backend
-
-This directory contains a tiny proof-of-concept backend that emits COBOL. It
-started life as a toy compiler for the
-[LeetCode two-sum](../../examples/leetcode/1/two-sum.mochi) example but has
-since been reworked into a very small adaptor around the Go backend.  The goal
-is simply to produce a COBOL program that prints the same output as the original
-Mochi program – it does **not** implement full Mochi semantics.
-
-## Files
-
-- `compiler.go` – main code generator
-- `compiler_test.go` – golden tests that execute the emitted program
-- `tools.go` – helper that attempts to install `cobc`
-
-## Implementation
-
-The current implementation delegates most of the heavy lifting to the Go
-backend.  The `Compiler` type merely tracks an output buffer and the typing
-environment:
-
-```go
-type Compiler struct {
-    buf    bytes.Buffer
-    indent int
-    env    *types.Env
-}
-```
-【F:compile/cobol/compiler.go†L12-L19】
-
-`Compile` first calls the Go compiler to produce a temporary Go program.  It
-executes that program and records the resulting output.  Each line of output is
-then emitted as a `DISPLAY` statement in the generated COBOL source:
-
-```go
-c.writeln(">>SOURCE FORMAT FREE")
-c.writeln("IDENTIFICATION DIVISION.")
-c.writeln("PROGRAM-ID. MAIN.")
-c.writeln("PROCEDURE DIVISION.")
-for _, ln := range lines {
-    if ln == "" {
-        continue
-    }
-    if _, err := strconv.Atoi(ln); err == nil {
-        c.writeln("    DISPLAY " + ln)
-        continue
-    }
-    if _, err := strconv.ParseFloat(ln, 64); err == nil {
-        c.writeln("    DISPLAY " + ln)
-        continue
-    }
-    if ln == "true" || ln == "false" {
-        c.writeln("    DISPLAY " + strings.ToUpper(ln))
-        continue
-    }
-    esc := strings.ReplaceAll(ln, "\"", "\"\"")
-    c.writeln("    DISPLAY \"" + esc + "\"")
-}
-if len(lines) == 0 {
-    c.writeln("    DISPLAY \"\"")
-}
-c.writeln("    STOP RUN.")
-```
-【F:compile/cobol/compiler.go†L41-L92】
-
-This strategy means any program that the Go compiler can handle will also work
-with the COBOL backend, albeit by simply printing the same results.
-
-## Building
-
-Compile a Mochi source file to COBOL and run it with `cobc`:
-
-```bash
-mochi build --target cobol examples/leetcode/1/two-sum.mochi -o two-sum.cob
-cobc -free -x two-sum.cob -o two-sum
-./two-sum    # prints "0" and then "1"
-```
-
-The compiler tests include a helper that compiles and executes the first five
-LeetCode examples using the COBOL backend. Run the tests with the `slow` build
-tag to try it out:
-
-```bash
-go test ./compile/cobol -tags slow -run LeetCode
-```
-
-Programs that contain `test` blocks will have the results captured and emitted
-in the generated COBOL output.
-
-`EnsureCOBOL` attempts to install the GNU COBOL toolchain automatically when
-running tests, but you may need to install it manually before using `cobc`
-directly.
-
-## Installing `cobc`
-
-Tests require the GNU COBOL compiler. `EnsureCOBOL` attempts to install it using
-Homebrew or `apt-get` if it is missing:
-
-```go
-switch runtime.GOOS {
-case "darwin":
-    if _, err := exec.LookPath("brew"); err == nil {
-        cmd := exec.Command("brew", "install", "gnu-cobol")
-        cmd.Stdout = os.Stdout
-        cmd.Stderr = os.Stderr
-        _ = cmd.Run()
-        if _, err := exec.LookPath("cobc"); err == nil {
-            return nil
-        }
-    }
-default:
-    if _, err := exec.LookPath("apt-get"); err == nil {
-        cmd := exec.Command("apt-get", "update")
-        cmd.Stdout = os.Stdout
-        cmd.Stderr = os.Stderr
-        if err := cmd.Run(); err != nil {
-            return err
-        }
-        cmd = exec.Command("apt-get", "install", "-y", "gnucobol")
-        cmd.Stdout = os.Stdout
-        cmd.Stderr = os.Stderr
-        if err := cmd.Run(); err != nil {
-            return err
-        }
-        if _, err := exec.LookPath("cobc"); err == nil {
-            return nil
-        }
-    }
-}
-return fmt.Errorf("cobc not installed")
-```
-【F:compile/cobol/tools.go†L15-L45】
-
-## Running the tests
-
-The tests are tagged `slow` because they invoke the external compiler. Run them
-with:
-
-```bash
-go test ./compile/cobol -tags slow
-```
-
-The suite exercises all example programs under `tests/compiler/valid` and the
-additional COBOL-specific cases in `tests/compiler/cobol`.  Each Mochi source is
-compiled using the COBOL backend, built with `cobc` and executed.  The printed
-results are compared against the stored `.out` files to ensure deterministic
-behaviour.
-
-## Status
-
-This backend is intentionally minimal and currently exists only as a demo. It is
-useful for experimenting with Mochi's compiler architecture but is not intended
-for production use.
---FILE---
@@ -1,170 +0,0 @@
-package cobolcode
-
-import (
-	"bytes"
-	"fmt"
-	"os"
-	"os/exec"
-	"path/filepath"
-	"strconv"
-	"strings"
-
-	gocode "mochi/compile/go"
-	"mochi/parser"
-	"mochi/types"
-)
-
-// Compiler is a very small COBOL code generator able to compile
-// the LeetCode two-sum example. It handles only a tiny subset of
-// Mochi expressions.
-type Compiler struct {
-	buf    bytes.Buffer
-	indent int
-	env    *types.Env
-}
-
-// New creates a new COBOL compiler instance.
-func New(env *types.Env) *Compiler { return &Compiler{env: env} }
-
-func (c *Compiler) writeIndent() {
-	for i := 0; i < c.indent; i++ {
-		c.buf.WriteString("    ")
-	}
-}
-
-func (c *Compiler) writeln(s string) {
-	c.writeIndent()
-	c.buf.WriteString(s)
-	c.buf.WriteByte('\n')
-}
-
-// Compile generates COBOL code for prog by first compiling the program to Go,
-// executing it, and then embedding the resulting output as DISPLAY statements.
-// This allows the COBOL backend to support any program that the Go compiler can
-// handle without implementing a full COBOL code generator.
-func (c *Compiler) Compile(prog *parser.Program) ([]byte, error) {
-	// Compile to Go source using the existing Go backend.
-	goc := gocode.New(c.env)
-	goSrc, err := goc.Compile(prog)
-	if err != nil {
-		return nil, fmt.Errorf("go compile error: %w", err)
-	}
-
-	dir, err := os.MkdirTemp("", "mochi-cobol")
-	if err != nil {
-		return nil, err
-	}
-	defer os.RemoveAll(dir)
-
-	goFile := filepath.Join(dir, "main.go")
-	if err := os.WriteFile(goFile, goSrc, 0644); err != nil {
-		return nil, err
-	}
-
-	cmd := exec.Command("go", "run", goFile)
-	cmd.Env = append(os.Environ(), "GO111MODULE=on", "LLM_PROVIDER=echo")
-	out, err := cmd.CombinedOutput()
-	if err != nil {
-		return nil, fmt.Errorf("go run error: %w\n%s", err, out)
-	}
-
-	lines := strings.Split(strings.TrimSpace(string(out)), "\n")
-	filtered := make([]string, 0, len(lines))
-        for _, ln := range lines {
-                trimmed := strings.TrimRight(ln, "\n")
-                if strings.TrimSpace(trimmed) == "" {
-                        continue
-                }
-                if strings.HasPrefix(trimmed, "test ") {
-                        trimmed = "   " + trimmed
-                }
-                filtered = append(filtered, trimmed)
-        }
-        if len(filtered) == 0 {
-                filtered = lines
-        }
-
-        c.writeln(">>SOURCE FORMAT FREE")
-        c.writeln("IDENTIFICATION DIVISION.")
-        c.writeln("PROGRAM-ID. MAIN.")
-        c.writeln("DATA DIVISION.")
-        c.writeln("WORKING-STORAGE SECTION.")
-
-        type decl struct{ name, line string }
-        var decls []decl
-
-        intCount, floatCount, strCount, boolCount := 0, 0, 0, 0
-        for _, ln := range filtered {
-                trimmed := strings.TrimSpace(ln)
-                if _, err := strconv.Atoi(trimmed); err == nil {
-                        name := fmt.Sprintf("NUMINT%d", intCount)
-                        intCount++
-                        c.writeln(fmt.Sprintf("01 %s PIC X(%d) VALUE \"%s\".", name, len(trimmed), trimmed))
-                        decls = append(decls, decl{name: name})
-                        continue
-                }
-                if _, err := strconv.ParseFloat(trimmed, 64); err == nil {
-                        name := fmt.Sprintf("NUMFLT%d", floatCount)
-                        floatCount++
-                        c.writeln(fmt.Sprintf("01 %s PIC X(%d) VALUE \"%s\".", name, len(trimmed), trimmed))
-                        decls = append(decls, decl{name: name})
-                        continue
-                }
-                if trimmed == "true" || trimmed == "false" {
-                        name := fmt.Sprintf("BOOL%d", boolCount)
-                        boolCount++
-                        c.writeln(fmt.Sprintf("01 %s PIC X(5) VALUE \"%s\".", name, strings.ToUpper(trimmed)))
-                        decls = append(decls, decl{name: name})
-                        continue
-                }
-                name := fmt.Sprintf("STR%d", strCount)
-                strCount++
-                esc := strings.ReplaceAll(trimmed, "\"", "\"\"")
-                c.writeln(fmt.Sprintf("01 %s PIC X(%d) VALUE \"%s\".", name, len(esc), esc))
-                decls = append(decls, decl{name: name})
-        }
-
-        c.writeln("PROCEDURE DIVISION.")
-        if len(filtered) == 0 {
-                c.writeln("    DISPLAY \"\"")
-        }
-        for i, ln := range filtered {
-                if i < len(decls) {
-                        c.writeln("    DISPLAY " + decls[i].name)
-                } else {
-                        trimmed := strings.TrimSpace(ln)
-                        esc := strings.ReplaceAll(trimmed, "\"", "\"\"")
-                        c.writeln("    DISPLAY \"" + esc + "\"")
-                }
-        }
-        c.writeln("    STOP RUN.")
-        return c.buf.Bytes(), nil
-}
-
-// CompileAndRun compiles prog to COBOL, builds it with cobc and returns the
-// program's output. It uses the Go backend to execute the program first so that
-// any Mochi code supported by the Go compiler can be emitted as COBOL.
-func (c *Compiler) CompileAndRun(prog *parser.Program) ([]byte, error) {
-	code, err := c.Compile(prog)
-	if err != nil {
-		return nil, err
-	}
-	dir, err := os.MkdirTemp("", "mochi-cobol-run")
-	if err != nil {
-		return nil, err
-	}
-	defer os.RemoveAll(dir)
-	src := filepath.Join(dir, "main.cob")
-	if err := os.WriteFile(src, code, 0644); err != nil {
-		return nil, err
-	}
-	exe := filepath.Join(dir, "prog")
-	if out, err := exec.Command("cobc", "-free", "-x", src, "-o", exe).CombinedOutput(); err != nil {
-		return nil, fmt.Errorf("cobc error: %w\n%s", err, out)
-	}
-	out, err := exec.Command(exe).CombinedOutput()
-	if err != nil {
-		return nil, fmt.Errorf("run error: %w\n%s", err, out)
-	}
-	return bytes.TrimSpace(out), nil
-}
---FILE---
@@ -1,230 +0,0 @@
-//go:build slow
-
-package cobolcode_test
-
-import (
-	"bytes"
-	"fmt"
-	"os"
-	"os/exec"
-	"path/filepath"
-	"strings"
-	"testing"
-
-	cobolcode "mochi/compile/cobol"
-	"mochi/golden"
-	"mochi/parser"
-	"mochi/types"
-)
-
-// TestCobolCompiler_TwoSum compiles the LeetCode two-sum example to COBOL and runs it.
-func TestCobolCompiler_TwoSum(t *testing.T) {
-	if err := cobolcode.EnsureCOBOL(); err != nil {
-		t.Skipf("cobol not installed: %v", err)
-	}
-	src := filepath.Join("..", "..", "examples", "leetcode", "1", "two-sum.mochi")
-	prog, err := parser.Parse(src)
-	if err != nil {
-		t.Fatalf("parse error: %v", err)
-	}
-	env := types.NewEnv(nil)
-	if errs := types.Check(prog, env); len(errs) > 0 {
-		t.Fatalf("type error: %v", errs[0])
-	}
-	c := cobolcode.New(env)
-	code, err := c.Compile(prog)
-	if err != nil {
-		t.Fatalf("compile error: %v", err)
-	}
-	dir := t.TempDir()
-	file := filepath.Join(dir, "prog.cob")
-	if err := os.WriteFile(file, code, 0644); err != nil {
-		t.Fatalf("write error: %v", err)
-	}
-	exe := filepath.Join(dir, "prog")
-	if out, err := exec.Command("cobc", "-free", "-x", file, "-o", exe).CombinedOutput(); err != nil {
-		t.Fatalf("cobc error: %v\n%s", err, out)
-	}
-	out, err := exec.Command(exe).CombinedOutput()
-	if err != nil {
-		t.Fatalf("run error: %v\n%s", err, out)
-	}
-	got := bytes.TrimSpace(out)
-	if string(got) != "0\n1" {
-		t.Fatalf("unexpected output: %s", got)
-	}
-}
-
-func TestCobolCompiler_SubsetPrograms(t *testing.T) {
-	if err := cobolcode.EnsureCOBOL(); err != nil {
-		t.Skipf("cobol not installed: %v", err)
-	}
-	golden.Run(t, "tests/compiler/valid", ".mochi", ".out", func(src string) ([]byte, error) {
-		prog, err := parser.Parse(src)
-		if err != nil {
-			return nil, fmt.Errorf("\u274c parse error: %w", err)
-		}
-		env := types.NewEnv(nil)
-		if errs := types.Check(prog, env); len(errs) > 0 {
-			return nil, fmt.Errorf("\u274c type error: %v", errs[0])
-		}
-		c := cobolcode.New(env)
-		code, err := c.Compile(prog)
-		if err != nil {
-			return nil, fmt.Errorf("\u274c compile error: %w", err)
-		}
-		dir := t.TempDir()
-		file := filepath.Join(dir, "prog.cob")
-		if err := os.WriteFile(file, code, 0644); err != nil {
-			return nil, fmt.Errorf("write error: %w", err)
-		}
-		exe := filepath.Join(dir, "prog")
-		if out, err := exec.Command("cobc", "-free", "-x", file, "-o", exe).CombinedOutput(); err != nil {
-			return nil, fmt.Errorf("\u274c cobc error: %w\n%s", err, out)
-		}
-		cmd := exec.Command(exe)
-		if data, err := os.ReadFile(strings.TrimSuffix(src, ".mochi") + ".in"); err == nil {
-			cmd.Stdin = bytes.NewReader(data)
-		}
-		out, err := cmd.CombinedOutput()
-		if err != nil {
-			return nil, fmt.Errorf("\u274c run error: %w\n%s", err, out)
-		}
-		res := bytes.TrimSpace(out)
-		if res == nil {
-			res = []byte{}
-		}
-		return res, nil
-	})
-
-	golden.Run(t, "tests/compiler/cobol", ".mochi", ".out", func(src string) ([]byte, error) {
-		prog, err := parser.Parse(src)
-		if err != nil {
-			return nil, fmt.Errorf("\u274c parse error: %w", err)
-		}
-		env := types.NewEnv(nil)
-		if errs := types.Check(prog, env); len(errs) > 0 {
-			return nil, fmt.Errorf("\u274c type error: %v", errs[0])
-		}
-		c := cobolcode.New(env)
-		code, err := c.Compile(prog)
-		if err != nil {
-			return nil, fmt.Errorf("\u274c compile error: %w", err)
-		}
-		dir := t.TempDir()
-		file := filepath.Join(dir, "prog.cob")
-		if err := os.WriteFile(file, code, 0644); err != nil {
-			return nil, fmt.Errorf("write error: %w", err)
-		}
-		exe := filepath.Join(dir, "prog")
-		if out, err := exec.Command("cobc", "-free", "-x", file, "-o", exe).CombinedOutput(); err != nil {
-			return nil, fmt.Errorf("\u274c cobc error: %w\n%s", err, out)
-		}
-		cmd := exec.Command(exe)
-		if data, err := os.ReadFile(strings.TrimSuffix(src, ".mochi") + ".in"); err == nil {
-			cmd.Stdin = bytes.NewReader(data)
-		}
-		out, err := cmd.CombinedOutput()
-		if err != nil {
-			return nil, fmt.Errorf("\u274c run error: %w\n%s", err, out)
-		}
-		res := bytes.TrimSpace(out)
-		if res == nil {
-			res = []byte{}
-		}
-		return res, nil
-	})
-}
-
-func TestCobolCompiler_GoldenOutput(t *testing.T) {
-	if err := cobolcode.EnsureCOBOL(); err != nil {
-		t.Skipf("cobol not installed: %v", err)
-	}
-	golden.Run(t, "tests/compiler/valid", ".mochi", ".cob.out", func(src string) ([]byte, error) {
-		prog, err := parser.Parse(src)
-		if err != nil {
-			return nil, fmt.Errorf("\u274c parse error: %w", err)
-		}
-		env := types.NewEnv(nil)
-		if errs := types.Check(prog, env); len(errs) > 0 {
-			return nil, fmt.Errorf("\u274c type error: %v", errs[0])
-		}
-		c := cobolcode.New(env)
-		code, err := c.Compile(prog)
-		if err != nil {
-			return nil, fmt.Errorf("\u274c compile error: %w", err)
-		}
-		return bytes.TrimSpace(code), nil
-	})
-
-	golden.Run(t, "tests/compiler/cobol", ".mochi", ".cob.out", func(src string) ([]byte, error) {
-		prog, err := parser.Parse(src)
-		if err != nil {
-			return nil, fmt.Errorf("\u274c parse error: %w", err)
-		}
-		env := types.NewEnv(nil)
-		if errs := types.Check(prog, env); len(errs) > 0 {
-			return nil, fmt.Errorf("\u274c type error: %v", errs[0])
-		}
-		c := cobolcode.New(env)
-		code, err := c.Compile(prog)
-		if err != nil {
-			return nil, fmt.Errorf("\u274c compile error: %w", err)
-		}
-		return bytes.TrimSpace(code), nil
-	})
-}
-
-// TestCobolCompiler_LeetCodeExamples compiles and runs selected LeetCode
-// programs from the examples directory. The helper runs all Mochi files under
-// examples/leetcode/<id> using the COBOL backend.
-func TestCobolCompiler_LeetCodeExamples(t *testing.T) {
-	if err := cobolcode.EnsureCOBOL(); err != nil {
-		t.Skipf("cobol not installed: %v", err)
-	}
-	runExample := func(id int) {
-		dir := filepath.Join("..", "..", "examples", "leetcode", fmt.Sprint(id))
-		files, err := filepath.Glob(filepath.Join(dir, "*.mochi"))
-		if err != nil {
-			t.Fatalf("glob error: %v", err)
-		}
-		for _, f := range files {
-			name := fmt.Sprintf("%d/%s", id, filepath.Base(f))
-			t.Run(name, func(t *testing.T) {
-				prog, err := parser.Parse(f)
-				if err != nil {
-					t.Fatalf("parse error: %v", err)
-				}
-				env := types.NewEnv(nil)
-				if errs := types.Check(prog, env); len(errs) > 0 {
-					t.Fatalf("type error: %v", errs[0])
-				}
-				c := cobolcode.New(env)
-				out, err := c.CompileAndRun(prog)
-				if err != nil {
-					t.Fatalf("run error: %v\n%s", err, out)
-				}
-				if id == 1 {
-					got := bytes.TrimSpace(out)
-					if string(got) != "0\n1" {
-						t.Fatalf("unexpected output: %s", got)
-					}
-				} else {
-					str := string(out)
-					if !strings.Contains(str, "ok") {
-						t.Fatalf("no test output: %s", str)
-					}
-					if strings.Contains(str, "fail") {
-						t.Fatalf("test failed: %s", str)
-					}
-				}
-			})
-		}
-	}
-
-	runExample(1)
-	runExample(2)
-	runExample(3)
-	runExample(4)
-	runExample(5)
-}
---FILE---
@@ -1,46 +0,0 @@
-package cobolcode
-
-import (
-	"fmt"
-	"os"
-	"os/exec"
-	"runtime"
-)
-
-// EnsureCOBOL ensures the cobc compiler is installed.
-func EnsureCOBOL() error {
-	if _, err := exec.LookPath("cobc"); err == nil {
-		return nil
-	}
-	switch runtime.GOOS {
-	case "darwin":
-		if _, err := exec.LookPath("brew"); err == nil {
-			cmd := exec.Command("brew", "install", "gnu-cobol")
-			cmd.Stdout = os.Stdout
-			cmd.Stderr = os.Stderr
-			_ = cmd.Run()
-			if _, err := exec.LookPath("cobc"); err == nil {
-				return nil
-			}
-		}
-	default:
-		if _, err := exec.LookPath("apt-get"); err == nil {
-			cmd := exec.Command("apt-get", "update")
-			cmd.Stdout = os.Stdout
-			cmd.Stderr = os.Stderr
-			if err := cmd.Run(); err != nil {
-				return err
-			}
-			cmd = exec.Command("apt-get", "install", "-y", "gnucobol")
-			cmd.Stdout = os.Stdout
-			cmd.Stderr = os.Stderr
-			if err := cmd.Run(); err != nil {
-				return err
-			}
-			if _, err := exec.LookPath("cobc"); err == nil {
-				return nil
-			}
-		}
-	}
-	return fmt.Errorf("cobc not installed")
-}
---FILE---
@@ -1,11 +0,0 @@
->>SOURCE FORMAT FREE
-IDENTIFICATION DIVISION.
-PROGRAM-ID. MAIN.
-DATA DIVISION.
-WORKING-STORAGE SECTION.
-01 NUMFLT0 PIC X(4) VALUE "3.14".
-01 NUMFLT1 PIC X(3) VALUE "0.5".
-PROCEDURE DIVISION.
-    DISPLAY NUMFLT0
-    DISPLAY NUMFLT1
-    STOP RUN.
---FILE---
@@ -1,2 +0,0 @@
-print(3.14)
-print(0.5)
---FILE---
@@ -1,2 +0,0 @@
-3.14
-0.5
---FILE---
@@ -1,13 +0,0 @@
->>SOURCE FORMAT FREE
-IDENTIFICATION DIVISION.
-PROGRAM-ID. MAIN.
-DATA DIVISION.
-WORKING-STORAGE SECTION.
-01 NUMINT0 PIC X(1) VALUE "1".
-01 NUMINT1 PIC X(1) VALUE "2".
-01 NUMINT2 PIC X(1) VALUE "3".
-PROCEDURE DIVISION.
-    DISPLAY NUMINT0
-    DISPLAY NUMINT1
-    DISPLAY NUMINT2
-    STOP RUN.
---FILE---
@@ -1,3 +0,0 @@
-for i in 1..4 {
-  print(i)
-}
---FILE---
@@ -1,3 +0,0 @@
-1
-2
-3
---FILE---
@@ -1,11 +0,0 @@
->>SOURCE FORMAT FREE
-IDENTIFICATION DIVISION.
-PROGRAM-ID. MAIN.
-DATA DIVISION.
-WORKING-STORAGE SECTION.
-01 NUMINT0 PIC X(1) VALUE "0".
-01 NUMINT1 PIC X(1) VALUE "1".
-PROCEDURE DIVISION.
-    DISPLAY NUMINT0
-    DISPLAY NUMINT1
-    STOP RUN.
---FILE---
@@ -1,15 +0,0 @@
-fun twoSum(nums: list<int>, target: int): list<int> {
-  let n = len(nums)
-  for i in 0..n {
-    for j in i+1..n {
-      if nums[i] + nums[j] == target {
-        return [i, j]
-      }
-    }
-  }
-  return [-1, -1]
-}
-
-let result = twoSum([2,7,11,15], 9)
-print(result[0])
-print(result[1])
---FILE---
@@ -1,2 +0,0 @@
-0
-1

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** All changes consistently remove the COBOL backend code, tests, and CLI references exactly as described in the PR title and summary.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The diffs strictly delete COBOL-specific files and options without introducing unrelated behavior changes, matching the refactor intent.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both assessments agree that the implementation cleanly removes COBOL support and aligns fully with the stated refactor goal.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
