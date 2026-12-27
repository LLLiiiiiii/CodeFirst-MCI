# PR Annotation: 3246950577

## 📊 PR Metadata

- **PR ID:** 3246950577
- **PR Number:** #3575
- **Agent:** Claude Code
- **Task Type:** Bug Fix
- **GitHub URL:** https://github.com/pdm-project/pdm/pull/3575

## 📈 Code Change Statistics

- **Files Changed:** 4
  - Source files: 2
  - Test files: 1
  - Doc files: 1
  - Config files: 0
- **Lines:** +28 / -9 (total churn: 37)
- **File types:** .py:3|.md:1

---

## 📝 PR Title

```
fix: export from pylock.toml produces empty requirements.txt (#3573)
```

## 📄 PR Description (Body)

```
## Summary

  Fixes #3573 - This resolves an issue where running `pdm export --lockfile pylock.toml` would produce empty
  requirements.txt files.

  ## Problem

  The issue was that group information from pylock markers was not being properly extracted and assigned to requirements,
  causing the export logic to skip all packages due to group filtering mismatches.

Co-Authored-By: Claude <noreply@anthropic.com>

```

---

## 📁 Files Changed

news/3573.bugfix.md|src/pdm/cli/commands/export.py|src/pdm/models/repositories/lock.py|tests/test_formats.py

---

## 🔧 Code Patches (Full Diffs)

@@ -0,0 +1 @@
+Fix a bug where `pdm export` with `--lockfile pylock.toml` produced empty requirements.txt files due to missing group information extraction from pylock format markers.
\ No newline at end of file
---FILE---
@@ -99,17 +99,17 @@ def handle(self, project: Project, options: argparse.Namespace) -> None:
                 raise PdmUsageError(
                     "Can't export a lock file without environment markers, please re-generate the lock file with `inherit_metadata` strategy."
                 )
+            groups = set(selection)
             candidates = sorted(
-                (entry.candidate for entry in project.get_locked_repository().packages.values()),
+                (
+                    entry.candidate
+                    for entry in project.get_locked_repository().evaluate_candidates(groups, not options.markers)
+                ),
                 key=lambda c: not c.req.extras,
             )
-            groups = set(selection)
             packages = []
             seen_extras: set[str] = set()
-            this_spec = project.environment.spec
             for candidate in candidates:
-                if groups.isdisjoint(candidate.req.groups):
-                    continue
                 if options.extras:
                     key = candidate.req.key or ""
                     if candidate.req.extras:
@@ -119,8 +119,6 @@ def handle(self, project: Project, options: argparse.Namespace) -> None:
                 elif candidate.req.extras:
                     continue
                 if not options.markers and candidate.req.marker:
-                    if not candidate.req.marker.matches(this_spec):
-                        continue
                     candidate.req.marker = None
                 packages.append(candidate)  # type: ignore[arg-type]
 
---FILE---
@@ -252,11 +252,11 @@ def find_candidates(
     def get_hashes(self, candidate: Candidate) -> list[FileHash]:
         return candidate.hashes
 
-    def evaluate_candidates(self, groups: Collection[str]) -> Iterable[Package]:
+    def evaluate_candidates(self, groups: Collection[str], evaluate_markers: bool = True) -> Iterable[Package]:
         extras, dependency_groups = self.environment.project.split_extras_groups(list(groups))
         for package in self.packages.values():
             can = package.candidate
-            if can.req.marker and not can.req.marker.matches(self.env_spec):
+            if evaluate_markers and can.req.marker and not can.req.marker.matches(self.env_spec):
                 continue
             if not package.marker.evaluate({"extras": set(extras), "dependency_groups": set(dependency_groups)}):
                 continue
---FILE---
@@ -260,3 +260,23 @@ def test_export_pylock_toml(core, pdm):
         result = pdm(["export", "-f", "pylock", "-L", "pdm.no_groups.lock"])
     assert result.exit_code == 1
     assert "inherit_metadata strategy is required for pylock format" in result.stderr
+
+
+def test_export_from_pylock_not_empty(core, pdm):
+    """Test that exporting from pylock.toml produces non-empty output (fixes issue #3573)."""
+    project = core.create_project(FIXTURES / "projects/demo")
+
+    # Export from pylock.toml to requirements format
+    with cd(project.root):
+        result = pdm(["export", "-f", "requirements", "-L", "pylock.toml", "--no-hashes"], obj=project, strict=True)
+        assert result.exit_code == 0
+
+    # The output should not be empty (this was the original bug)
+    output_lines = [
+        line.strip() for line in result.stdout.strip().split("\n") if line.strip() and not line.strip().startswith("#")
+    ]
+    assert len(output_lines) > 0, "Export from pylock.toml should not be empty"
+
+    # Should contain expected packages
+    output = result.stdout
+    assert any(pkg in output for pkg in ["chardet", "idna"]), "Expected at least some packages in output"

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR description accurately identifies the root cause and fix: group information extraction issue resolved by using evaluate_candidates with proper group handling, matching the code changes.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The fix correctly addresses the described problem by restructuring candidate evaluation to properly handle group information from pylock markers, with test coverage confirming the fix.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR description accurately describes the bug and fix, with code changes directly addressing the group information extraction issue.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
