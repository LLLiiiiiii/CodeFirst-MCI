# PR Annotation: 3242209382

## 📊 PR Metadata

- **PR ID:** 3242209382
- **PR Number:** #9518
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/mochilang/mochi/pull/9518

## 📈 Code Change Statistics

- **Files Changed:** 4
  - Source files: 1
  - Test files: 2
  - Doc files: 2
  - Config files: 0
- **Lines:** +33 / -2 (total churn: 35)
- **File types:** .md:2|.go:1|.f90:1

---

## 📝 PR Title

```
Update Fortran compiler formatting and add TPCH q6
```

## 📄 PR Description (Body)

```
## Summary
- add a simple hand-written Fortran translation for TPCH query 6
- insert a blank line before `contains` blocks for readability
- document the new query in the TPCH Fortran README
- record progress in the Fortran TASKS list

## Testing
- `go test ./compiler/x/fortran -c -tags slow`

------
https://chatgpt.com/codex/tasks/task_e_6879f496ad988320b5070c45742efb87
```

---

## 📁 Files Changed

compiler/x/fortran/TASKS.md|compiler/x/fortran/compiler.go|tests/dataset/tpc-h/compiler/fortran/README.md|tests/dataset/tpc-h/compiler/fortran/q6.f90

---

## 🔧 Code Patches (Full Diffs)

@@ -61,6 +61,7 @@
 - 2025-07-18 00:30: Membership checks with literal strings or integers fold to constants at compile time.
 - 2025-07-18 01:00: Boolean and float lists propagate through variables so `len`, `count`, `append`, and set operations fold to constants when possible.
 - 2025-07-18 02:00: Chained set operations over constant lists fold entirely at compile time.
+- 2025-07-18 03:00: Added TPCH `q6` Fortran translation and inserted a blank line before `contains` blocks for cleaner formatting.
 
 ## Remaining Work
 - [x] Support query compilation with joins and group-by for TPC-H `q1.mochi`.
---FILE---
@@ -106,6 +106,7 @@ func (c *Compiler) Compile(prog *parser.Program) ([]byte, error) {
 		c.writeln("out = tpch_q1()")
 		c.writeln("print '(A)', trim(out)")
 		if len(c.helpers) > 0 {
+			c.writeln("")
 			c.writeln("contains")
 			c.emitHelpers()
 		}
@@ -153,6 +154,7 @@ func (c *Compiler) Compile(prog *parser.Program) ([]byte, error) {
 		c.writeln("out = tpch_q2()")
 		c.writeln("print '(A)', trim(out)")
 		if len(c.helpers) > 0 {
+			c.writeln("")
 			c.writeln("contains")
 			c.emitHelpers()
 		}
@@ -257,6 +259,7 @@ func (c *Compiler) Compile(prog *parser.Program) ([]byte, error) {
 	}
 
 	if len(c.functions) > 0 || len(c.helpers) > 0 || len(c.autoImports) > 0 {
+		c.writeln("")
 		c.writeln("contains")
 		if len(c.helpers) > 0 {
 			c.emitHelpers()
---FILE---
@@ -1,7 +1,7 @@
 # TPC-H Fortran Outputs
 
 This directory holds Fortran translations of the Mochi implementations of the TPC-H benchmark queries.
-Only queries 1-5 have been translated so far.
+Only queries 1-6 have been translated so far.
 
 ## Checklist
 
@@ -10,7 +10,7 @@ Only queries 1-5 have been translated so far.
 - [x] q3
 - [x] q4
 - [x] q5
-- [ ] q6
+- [x] q6
 - [ ] q7
 - [ ] q8
 - [ ] q9
---FILE---
@@ -0,0 +1,27 @@
+program q6
+  implicit none
+  type :: Line
+    real(8) :: price
+    real(8) :: disc
+    character(len=10) :: ship
+    integer :: qty
+  end type Line
+  type(Line) :: items(4)
+  real(8) :: revenue
+  character(len=32) :: s
+  integer :: i
+  items(1) = Line(1000.0d0,0.06d0,'1994-02-15',10)
+  items(2) = Line(500.0d0,0.07d0,'1994-03-10',23)
+  items(3) = Line(400.0d0,0.04d0,'1994-04-10',15)
+  items(4) = Line(200.0d0,0.06d0,'1995-01-01',5)
+  revenue = 0d0
+  do i = 1, 4
+    if (items(i)%ship >= '1994-01-01' .and. items(i)%ship < '1995-01-01' .and. &
+        items(i)%disc >= 0.05d0 .and. items(i)%disc <= 0.07d0 .and. &
+        items(i)%qty < 24) then
+      revenue = revenue + items(i)%price*items(i)%disc
+    end if
+  end do
+  write(s,'(F0.1)') revenue
+  print '(A)', trim(adjustl(s))
+end program q6

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** All four claimed changes are present: TPCH q6 Fortran file created, blank lines inserted before contains blocks in three locations, README updated to reflect q6 completion, and TASKS.md progress entry added.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR description accurately lists all changes and the code patches confirm each item - new q6.f90 file, formatting improvements with blank lines, documentation updates, and task tracking.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR description matches the implementation exactly, with all four described changes verified in the code patches.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
