# PR Annotation: 3159550093

## 📊 PR Metadata

- **PR ID:** 3159550093
- **PR Number:** #2111
- **Agent:** OpenAI Codex
- **Task Type:** Test
- **GitHub URL:** https://github.com/mochilang/mochi/pull/2111

## 📈 Code Change Statistics

- **Files Changed:** 12
  - Source files: 0
  - Test files: 12
  - Doc files: 0
  - Config files: 0
- **Lines:** +119 / -0 (total churn: 119)
- **File types:** .out:8|.mochi:4

---

## 📝 PR Title

```
Add lua golden tests
```

## 📄 PR Description (Body)

```
## Summary
- add golden tests for arithmetic, bool_ops, fibonacci and hello_world
- ensure Lua compiler can emit runnable code for these

## Testing
- `go test ./compile/lua -tags slow -run TestLuaCompiler_GoldenOutput -count=1`
- `go test ./compile/lua -tags slow -run TestLuaCompiler_SubsetPrograms -count=1`


------
https://chatgpt.com/codex/tasks/task_e_6853cc027ae48320b830694492511ed7
```

---

## 📁 Files Changed

tests/compiler/lua/arithmetic.lua.out|tests/compiler/lua/arithmetic.mochi|tests/compiler/lua/arithmetic.out|tests/compiler/lua/bool_ops.lua.out|tests/compiler/lua/bool_ops.mochi|tests/compiler/lua/bool_ops.out|tests/compiler/lua/fibonacci.lua.out|tests/compiler/lua/fibonacci.mochi|tests/compiler/lua/fibonacci.out|tests/compiler/lua/hello_world.lua.out|tests/compiler/lua/hello_world.mochi|tests/compiler/lua/hello_world.out

---

## 🔧 Code Patches (Full Diffs)

@@ -0,0 +1,34 @@
+function __print(...)
+	local args = {...}
+	for i, a in ipairs(args) do
+		if i > 1 then io.write(' ') end
+		io.write(tostring(a))
+	end
+	io.write('\n')
+end
+
+function __div(a, b)
+	if math.type and math.type(a) == 'integer' and math.type(b) == 'integer' then
+		return a // b
+	end
+	return a / b
+end
+
+function __add(a, b)
+	if type(a) == 'table' and type(b) == 'table' then
+		local out = {}
+		for i = 1, #a do out[#out+1] = a[i] end
+		for i = 1, #b do out[#out+1] = b[i] end
+		return out
+	elseif type(a) == 'string' or type(b) == 'string' then
+		return tostring(a) .. tostring(b)
+	else
+		return a + b
+	end
+end
+
+__print(__add(1, 2))
+__print((5 - 3))
+__print((4 * 2))
+__print(__div(8, 2))
+__print((7 % 3))
---FILE---
@@ -0,0 +1,5 @@
+print(1 + 2)
+print(5 - 3)
+print(4 * 2)
+print(8 / 2)
+print(7 % 3)
---FILE---
@@ -0,0 +1,5 @@
+3
+2
+8
+4
+1
---FILE---
@@ -0,0 +1,12 @@
+function __print(...)
+	local args = {...}
+	for i, a in ipairs(args) do
+		if i > 1 then io.write(' ') end
+		io.write(tostring(a))
+	end
+	io.write('\n')
+end
+
+__print((true and false))
+__print((true or false))
+__print(not false)
---FILE---
@@ -0,0 +1,3 @@
+print(true && false)
+print(true || false)
+print(!false)
---FILE---
@@ -0,0 +1,3 @@
+false
+true
+true
---FILE---
@@ -0,0 +1,32 @@
+function __print(...)
+	local args = {...}
+	for i, a in ipairs(args) do
+		if i > 1 then io.write(' ') end
+		io.write(tostring(a))
+	end
+	io.write('\n')
+end
+
+function __add(a, b)
+	if type(a) == 'table' and type(b) == 'table' then
+		local out = {}
+		for i = 1, #a do out[#out+1] = a[i] end
+		for i = 1, #b do out[#out+1] = b[i] end
+		return out
+	elseif type(a) == 'string' or type(b) == 'string' then
+		return tostring(a) .. tostring(b)
+	else
+		return a + b
+	end
+end
+
+function fib(n)
+	if (n <= 1) then
+		return n
+	end
+	return __add(fib((n - 1)), fib((n - 2)))
+end
+
+__print(fib(0))
+__print(fib(1))
+__print(fib(6))
---FILE---
@@ -0,0 +1,10 @@
+fun fib(n: int): int {
+  if n <= 1 {
+    return n
+  }
+  return fib(n - 1) + fib(n - 2)
+}
+
+print(fib(0))
+print(fib(1))
+print(fib(6))
---FILE---
@@ -0,0 +1,3 @@
+0
+1
+8
---FILE---
@@ -0,0 +1,10 @@
+function __print(...)
+	local args = {...}
+	for i, a in ipairs(args) do
+		if i > 1 then io.write(' ') end
+		io.write(tostring(a))
+	end
+	io.write('\n')
+end
+
+__print("Hello, world")
---FILE---
@@ -0,0 +1 @@
+print("Hello, world")
---FILE---
@@ -0,0 +1 @@
+Hello, world

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The added Lua and Mochi files plus golden output snapshots directly exercise arithmetic, boolean ops, Fibonacci, and hello_world as described.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** All changes are new golden tests verifying that the Lua compiler emits runnable code for the stated examples without touching production code.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotations agree the implementation purely adds the intended Lua golden tests and aligns fully with the PR message.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
