# PR Annotation: 2964743634

## 📊 PR Metadata

- **PR ID:** 2964743634
- **PR Number:** #750
- **Agent:** Claude Code
- **Task Type:** Feature
- **GitHub URL:** https://github.com/mitsuhiko/insta/pull/750

## 📈 Code Change Statistics

- **Files Changed:** 2
  - Source files: 1
  - Test files: 0
  - Doc files: 1
  - Config files: 0
- **Lines:** +9 / -0 (total churn: 9)
- **File types:** .md:1|.rs:1

---

## 📝 PR Title

```
Add TTY environment check to `cargo insta review`
```

## 📄 PR Description (Body)

```
Co-authored-by: Claude <no-reply@anthropic.com>

```

---

## 📁 Files Changed

CHANGELOG.md|cargo-insta/src/cli.rs

---

## 🔧 Code Patches (Full Diffs)

@@ -12,6 +12,7 @@ All notable changes to insta and cargo-insta are documented here.
 - Add uppercase keyboard shortcuts for bulk operations in `cargo insta review`:
   `A` to accept all, `R` to reject all, and `S` to skip all remaining snapshots.
   #745
+- `cargo insta review` fails with a helpful error message when run in a non-TTY environment.
 
 ## 1.42.2
 
---FILE---
@@ -264,6 +264,14 @@ fn query_snapshot(
     show_info: &mut bool,
     show_diff: &mut bool,
 ) -> Result<Operation, Box<dyn Error>> {
+    // Check if we're running in a TTY environment
+    if !term.is_term() {
+        return Err(err_msg(
+            "Interactive review requires a terminal. Use `cargo insta accept` or `cargo insta reject` \
+            for non-interactive snapshot management, or run this command in a terminal environment."
+        ));
+    }
+
     loop {
         term.clear_screen()?;
 

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR title accurately describes the TTY check implementation, and changelog entry confirms the feature matches the code changes.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Title clearly states the feature, code implements TTY check with appropriate error message, and changelog documents the behavior.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR title accurately describes the implemented TTY environment check feature.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
