# PR Annotation: 3172477002

## 📊 PR Metadata

- **PR ID:** 3172477002
- **PR Number:** #2861
- **Agent:** OpenAI Codex
- **Task Type:** Documentation
- **GitHub URL:** https://github.com/mochilang/mochi/pull/2861

## 📈 Code Change Statistics

- **Files Changed:** 2
  - Source files: 0
  - Test files: 0
  - Doc files: 2
  - Config files: 0
- **Lines:** +47 / -0 (total churn: 47)
- **File types:** .md:2

---

## 📝 PR Title

```
Add v0.9.3 release notes
```

## 📄 PR Description (Body)

```
## Summary
- document v0.9.3 release notes
- update CHANGELOG for v0.9.3

## Testing
- `go test ./... --vet=off`

------
https://chatgpt.com/codex/tasks/task_e_685ac686d2a483209b0a0fb269a70e27
```

---

## 📁 Files Changed

CHANGELOG.md|releases/v0.9.3.md

---

## 🔧 Code Patches (Full Diffs)

@@ -1,4 +1,25 @@
 # 📦 CHANGELOG.md
+## [0.9.3] – 2025-06-24T22:34:20+07:00
+
+### Added
+
+* String indexing and concatenation in the VM
+* `min` and `max` builtins
+* Join, multi join and left join dataset queries
+* `sort`, `skip`, `take`, `load`, `save` and `group by` operations
+* List set operators in C, Dart and Elixir
+* List operation inference in the C# compiler
+* Basic query expression compilation with identifier map keys
+* Erlang tests for list operators
+
+### Changed
+
+* Benchmarks refreshed
+
+### Fixed
+
+* Identifier map keys handled correctly in the VM
+
 ## [0.9.2] – 2025-06-25
 
 ### Added
---FILE---
@@ -0,0 +1,26 @@
+# Jun 2025 (v0.9.3)
+
+Released on Tue Jun 24 22:34:20 2025 +0700.
+
+Mochi v0.9.3 extends dataset queries and string capabilities. The VM introduces
+join operations and new builtins while compilers implement list set operators and
+inference improvements.
+
+## Runtime
+
+- String indexing and concatenation
+- `min` and `max` builtins
+- Join queries with multi and left join support
+- `sort`, `skip`, `take`, `load`, `save` and `group by` operations
+- Identifier map key handling and basic query compilation
+
+## Compilers
+
+- List set operators in C, Dart and Elixir
+- List operation inference in the C# compiler
+- Erlang tests for list operators
+
+## Tooling
+
+- Benchmarks refreshed
+- Documentation clarifies unsupported VM features

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The PR text states it adds v0.9.3 release notes and updates the changelog, which directly matches the new changelog section and dedicated release notes file.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Changes are purely documentation and exactly implement the described 0.9.3 notes and changelog updates without extra undocumented work.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators see a tight match between the stated goal of documenting v0.9.3 and the actual doc-only edits performed.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
