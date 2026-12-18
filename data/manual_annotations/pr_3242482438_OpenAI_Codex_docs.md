# PR Annotation: 3242482438

## 📊 PR Metadata

- **PR ID:** 3242482438
- **PR Number:** #9575
- **Agent:** OpenAI Codex
- **Task Type:** Documentation
- **GitHub URL:** https://github.com/mochilang/mochi/pull/9575

## 📈 Code Change Statistics

- **Files Changed:** 1
  - Source files: 0
  - Test files: 0
  - Doc files: 1
  - Config files: 0
- **Lines:** +22 / -0 (total churn: 22)
- **File types:** .md:1

---

## 📝 PR Title

```
Add Rosetta VM checklist
```

## 📄 PR Description (Body)

```
## Summary
- document Rosetta code status for the VM in `runtime/vm/README.md`

## Testing
- `go vet ./...`


------
https://chatgpt.com/codex/tasks/task_e_687a08b940588320802f2ef8d7ecc089
```

---

## 📁 Files Changed

runtime/vm/README.md

---

## 🔧 Code Patches (Full Diffs)

@@ -164,3 +164,25 @@ from the disassembler:
 | `Sort` | Sort pairs in list B by first element | `Sort r0, r1` |
 | `First` | First element of list B | `First r0, r1` |
 
+## Rosetta program checklist
+
+The VM includes golden tests for all Mochi implementations of the Rosetta Code
+tasks located under `tests/rosetta/x/Mochi`. Out of 216 programs, 203 run
+successfully. Twelve programs fail to compile or execute and produce a `.error`
+file. One program (`21-game`) requires interactive input and is skipped.
+
+### Failing programs
+
+- 15-puzzle-game
+- add-a-variable-to-a-class-instance-at-runtime
+- adfgvx-cipher
+- balanced-brackets
+- bulls-and-cows
+- bulls-and-cows-player
+- call-a-function-10
+- call-a-function-2
+- call-a-function-3
+- call-a-function-7
+- call-a-function-8
+- call-a-function-9
+

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR message accurately describes adding Rosetta VM checklist documentation, matching the actual code change that adds the checklist section.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Title and description clearly match the documentation addition, providing accurate context for the change.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR message accurately describes the documentation addition with no discrepancies.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
