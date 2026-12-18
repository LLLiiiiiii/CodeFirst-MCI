# PR Annotation: 3197412002

## 📊 PR Metadata

- **PR ID:** 3197412002
- **PR Number:** #2881
- **Agent:** OpenAI Codex
- **Task Type:** Chore
- **GitHub URL:** https://github.com/MontrealAI/AGI-Alpha-Agent-v0/pull/2881

## 📈 Code Change Statistics

- **Files Changed:** 13
  - Source files: 6
  - Test files: 1
  - Doc files: 5
  - Config files: 1
- **Lines:** +9 / -91 (total churn: 100)
- **File types:** .md:5|.sh:4|.py:3|.yaml:1

---

## 📝 PR Title

```
Remove obsolete disclaimer snippet script
```

## 📄 PR Description (Body)

```
## Summary
- remove references to deleted `verify_disclaimer_snippet.py`
- drop corresponding pre-commit hook and docs instructions
- clean up demo scripts
- delete outdated test

## Testing
- `pre-commit run --files .pre-commit-config.yaml AGENTS.md docs/ADVANCED_GITHUB_PAGES_DEMO_SPRINT.md docs/AT_THE_EDGE_OF_HUMAN_KNOWLEDGE_DEMO_TASKS_SPRINT.md docs/AT_THE_EDGE_OF_KNOWLEDGE_DEMO_TASKS_SPRINT.md docs/README.md scripts/build_gallery_site.sh scripts/deploy_gallery_pages.sh scripts/edge_human_knowledge_pages_sprint.py scripts/edge_of_knowledge_sprint.sh scripts/publish_demo_gallery.py scripts/publish_demo_gallery.sh tests/test_verify_disclaimer_snippet.py` *(fails: Interrupted)*
- `pytest -q` *(fails: 26 errors during collection)*

------
https://chatgpt.com/codex/tasks/task_e_6865b84d7e088333b2479069dff34f8c
```

---

## 📁 Files Changed

.pre-commit-config.yaml|AGENTS.md|docs/ADVANCED_GITHUB_PAGES_DEMO_SPRINT.md|docs/AT_THE_EDGE_OF_HUMAN_KNOWLEDGE_DEMO_TASKS_SPRINT.md|docs/AT_THE_EDGE_OF_KNOWLEDGE_DEMO_TASKS_SPRINT.md|docs/README.md|scripts/build_gallery_site.sh|scripts/deploy_gallery_pages.sh|scripts/edge_human_knowledge_pages_sprint.py|scripts/edge_of_knowledge_sprint.sh|scripts/publish_demo_gallery.py|scripts/publish_demo_gallery.sh|tests/test_verify_disclaimer_snippet.py

---

## 🔧 Code Patches (Full Diffs)

@@ -97,12 +97,6 @@ repos:
         entry: scripts/env_check.sh
         language: system
         pass_filenames: false
-      - id: verify-disclaimer-snippet
-        name: Verify Markdown, HTML and notebook files include disclaimer snippet
-        entry: python scripts/verify_disclaimer_snippet.py
-        language: python
-        pass_filenames: false
-        files: \.(md|ipynb|html)$
       - id: verify-disclaimer-helper
         name: Ensure scripts import disclaimer helper
         entry: python scripts/verify_disclaimer_helper.py
---FILE---
@@ -385,9 +385,6 @@ The **Deploy — Kind** workflow provisions a local kind cluster, builds the Ins
   `pip install pre-commit` and run `pre-commit install` once.
 - To reinstall the hooks, run `pip install -U pre-commit` and then
   `pre-commit install` again.
-- The `verify_disclaimer_snippet.py` hook now skips files ignored by Git. If you
-  see false positives from directories like `.pytest_cache`, ensure they are
-  listed in `.gitignore`.
 
 For detailed troubleshooting steps, see [`alpha_factory_v1/scripts/README.md`](alpha_factory_v1/scripts/README.md).
 
---FILE---
@@ -21,11 +21,7 @@ Run `./scripts/edge_of_knowledge_sprint.sh` from the repository root for a compl
    python scripts/check_python_deps.py
    python check_env.py --auto-install
    ```
-5. Ensure every README embeds the disclaimer:
-   ```bash
-   python scripts/verify_disclaimer_snippet.py
-   ```
-6. Validate the demo packages:
+5. Validate the demo packages:
    ```bash
    python -m alpha_factory_v1.demos.validate_demos
    ```
---FILE---
@@ -28,11 +28,7 @@ The steps below triple-verify environment integrity, rebuild all assets and depl
    python scripts/check_python_deps.py
    python check_env.py --auto-install
    ```
-6. Confirm each README contains the standard disclaimer:
-   ```bash
-   python scripts/verify_disclaimer_snippet.py
-   ```
-7. Validate the demo packages:
+6. Validate the demo packages:
    ```bash
    python -m alpha_factory_v1.demos.validate_demos
    ```
---FILE---
@@ -19,12 +19,7 @@ Run `./scripts/edge_of_knowledge_sprint.sh` from the repository root for a one-c
    python scripts/check_python_deps.py
    python check_env.py --auto-install
    ```
-5. Verify every README includes the standard disclaimer:
-   ```bash
-   python scripts/verify_disclaimer_snippet.py
-   ```
-
-6. Validate the demo packages:
+5. Validate the demo packages:
    ```bash
    python -m alpha_factory_v1.demos.validate_demos
    ```
---FILE---
@@ -20,7 +20,6 @@
 - **Open Individual Demo** – run `./scripts/open_demo.sh <demo_dir>` to open a single page from the gallery.
 - **Open Subdirectory Gallery** – run `./scripts/open_subdir_gallery.py` to launch the mirror under `alpha_factory_v1/demos/`.
 - **Open Subdirectory Demo** – run `./scripts/open_subdir_demo.py <demo_dir>` to open a single page from that mirror.
-- **Verify Disclaimer Snippet** – run `python scripts/verify_disclaimer_snippet.py` to ensure each file contains the disclaimer text once.
 - **Offline Tests** – build a wheelhouse with `scripts/build_offline_wheels.sh` then run `python check_env.py --auto-install --wheelhouse <dir>` and `pytest` without network access.
 
 ## Building the React Dashboard
---FILE---
@@ -16,7 +16,7 @@ python alpha_factory_v1/scripts/preflight.py
 node "$BROWSER_DIR/build/version_check.js"
 python scripts/check_python_deps.py
 python check_env.py --auto-install
-python scripts/verify_disclaimer_snippet.py
+# disclaimer snippet verification removed; rely on pre-commit hooks
 python -m alpha_factory_v1.demos.validate_demos
 
 # Refresh browser assets and generate docs
---FILE---
@@ -17,7 +17,7 @@ python alpha_factory_v1/scripts/preflight.py
 node "$BROWSER_DIR/build/version_check.js"
 python scripts/check_python_deps.py
 python check_env.py --auto-install
-python scripts/verify_disclaimer_snippet.py
+# disclaimer snippet verification removed; rely on documentation updates
 python -m alpha_factory_v1.demos.validate_demos
 
 # Build the Insight docs and gallery
---FILE---
@@ -29,7 +29,7 @@ def main() -> None:
     run(["node", str(BROWSER_DIR / "build/version_check.js")])
     run(["python", "scripts/check_python_deps.py"])
     run(["python", "check_env.py", "--auto-install"])
-    run(["python", "scripts/verify_disclaimer_snippet.py"])
+    # disclaimer snippet verification removed; rely on documentation updates
     run(["python", "-m", "alpha_factory_v1.demos.validate_demos"])
     run(["python", "scripts/publish_demo_gallery.py"])
     run(["python", "scripts/verify_workbox_hash.py", "site/alpha_agi_insight_v1"])
---FILE---
@@ -15,8 +15,7 @@ node alpha_factory_v1/demos/alpha_agi_insight_v1/insight_browser_v1/build/versio
 python scripts/check_python_deps.py
 python check_env.py --auto-install
 
-# Confirm all documentation embeds the project disclaimer
-python scripts/verify_disclaimer_snippet.py
+# Disclaimer snippet verification removed; rely on documentation updates
 
 # Validate demo directories for basic quality
 python -m alpha_factory_v1.demos.validate_demos
---FILE---
@@ -29,7 +29,7 @@ def main() -> None:
     run(["node", str(BROWSER_DIR / "build/version_check.js")])
     run(["python", "scripts/check_python_deps.py"])
     run(["python", "check_env.py", "--auto-install"])
-    run(["python", "scripts/verify_disclaimer_snippet.py"])
+    # disclaimer snippet verification removed; rely on documentation updates
     run(["python", "-m", "alpha_factory_v1.demos.validate_demos"])
 
     # Rebuild docs and gallery
---FILE---
@@ -17,7 +17,7 @@ python alpha_factory_v1/scripts/preflight.py
 node "$BROWSER_DIR/build/version_check.js"
 python scripts/check_python_deps.py
 python check_env.py --auto-install
-python scripts/verify_disclaimer_snippet.py
+# disclaimer snippet verification removed; rely on documentation updates
 python -m alpha_factory_v1.demos.validate_demos
 
 # Rebuild docs and gallery
---FILE---
@@ -1,58 +0,0 @@
-"""Tests for verify_disclaimer_snippet script."""
-
-# SPDX-License-Identifier: Apache-2.0
-
-from pathlib import Path
-
-from scripts import verify_disclaimer_snippet
-
-
-SNIPPET_PATH = Path("docs/DISCLAIMER_SNIPPET.md")
-SNIPPET_TEXT = SNIPPET_PATH.read_text(encoding="utf-8")
-
-
-def _create_repo(tmpdir: Path, content: str) -> Path:
-    docs = tmpdir / "docs"
-    docs.mkdir()
-    (docs / "DISCLAIMER_SNIPPET.md").write_text(SNIPPET_TEXT)
-    (tmpdir / "README.md").write_text(content)
-    return tmpdir
-
-
-def _create_html_repo(tmpdir: Path, content: str) -> Path:
-    docs = tmpdir / "docs"
-    docs.mkdir()
-    (docs / "DISCLAIMER_SNIPPET.md").write_text(SNIPPET_TEXT)
-    (tmpdir / "index.html").write_text(content)
-    return tmpdir
-
-
-def test_single_disclaimer_passes(tmp_path: Path) -> None:
-    repo = _create_repo(tmp_path, SNIPPET_TEXT)
-    missing, duplicates = verify_disclaimer_snippet.check_repo(repo)
-    assert missing == []
-    assert duplicates == []
-
-
-def test_duplicate_disclaimer_fails(tmp_path: Path) -> None:
-    repo = _create_repo(tmp_path, SNIPPET_TEXT + "\n" + SNIPPET_TEXT)
-    missing, duplicates = verify_disclaimer_snippet.check_repo(repo)
-    assert duplicates == [repo / "README.md"]
-
-
-def test_html_single_disclaimer_passes(tmp_path: Path) -> None:
-    html = "<p><a href='docs/DISCLAIMER_SNIPPET.md'>See docs/DISCLAIMER_SNIPPET.md</a></p>"
-    repo = _create_html_repo(tmp_path, html)
-    missing, duplicates = verify_disclaimer_snippet.check_repo(repo)
-    assert missing == []
-    assert duplicates == []
-
-
-def test_html_duplicate_disclaimer_fails(tmp_path: Path) -> None:
-    html = (
-        "<p><a href='docs/DISCLAIMER_SNIPPET.md'>See docs/DISCLAIMER_SNIPPET.md</a></p>"
-        * 2
-    )
-    repo = _create_html_repo(tmp_path, html)
-    missing, duplicates = verify_disclaimer_snippet.check_repo(repo)
-    assert duplicates == [repo / "index.html"]

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Changes consistently remove the obsolete disclaimer snippet script, its hook, docs references, and related test exactly as described.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Diff shows only cleanup of verify_disclaimer_snippet usage and removal of its test, matching the chore-style cleanup in the PR message.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both views agree that the PR body accurately captures the scope and intent of the disclaimer script removal.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
