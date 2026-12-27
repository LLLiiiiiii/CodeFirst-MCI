# PR Annotation: 3069923749

## 📊 PR Metadata

- **PR ID:** 3069923749
- **PR Number:** #773
- **Agent:** Claude Code
- **Task Type:** Documentation
- **GitHub URL:** https://github.com/mitsuhiko/insta/pull/773

## 📈 Code Change Statistics

- **Files Changed:** 1
  - Source files: 0
  - Test files: 0
  - Doc files: 0
  - Config files: 1
- **Lines:** +10 / -5 (total churn: 15)
- **File types:** .yml:1

---

## 📝 PR Title

```
Add cargo-insta version fields to bug report template
```

## 📄 PR Description (Body)

```
Adds fields for `cargo-insta` version and the output of `cargo insta --version` to the bug report issue template. This helps gather necessary information for debugging issues related to the `cargo-insta` command.

Co-authored-by: Claude <no-reply@anthropic.com>

```

---

## 📁 Files Changed

.github/ISSUE_TEMPLATE/1-bug.yml

---

## 🔧 Code Patches (Full Diffs)

@@ -17,16 +17,21 @@ body:
         1. [First step]
         2. [Second step]
         3. etc.
-  - type: input
-    id: insta-version
-    attributes:
-      label: Insta Version
-      description: What version of insta are you using?
   - type: input
     id: rustc-version
     attributes:
       label: rustc Version
       description: What version of rustc are you using?
+  - type: input
+    id: cargo-insta-version
+    attributes:
+      label: cargo-insta Version
+      description: What version of cargo-insta are you using? (in Cargo.toml)
+  - type: input
+    id: cargo-insta-command-version
+    attributes:
+      label: cargo insta --version output
+      description: What does `cargo insta --version` output?
   - type: textarea
     id: expectations
     attributes:

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** The PR accurately describes the addition of two cargo-insta version fields but omits mention of removing the existing insta-version field, which is a significant change that affects the template structure.

---

### Annotator 2

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** The description correctly states what's being added, but the removal of the insta-version field should be mentioned for reviewers to understand the full scope of changes to the bug report template.

---

### Consensus (after discussion)

**Consensus Label:** partial

**Consensus Notes:** Both annotators agree the PR message accurately describes additions but fails to mention the removal of the insta-version field, making it partially aligned with the actual code changes.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
