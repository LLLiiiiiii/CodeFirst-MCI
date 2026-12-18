# PR Annotation: 3175710913

## 📊 PR Metadata

- **PR ID:** 3175710913
- **PR Number:** #2585
- **Agent:** OpenAI Codex
- **Task Type:** Documentation
- **GitHub URL:** https://github.com/MontrealAI/AGI-Alpha-Agent-v0/pull/2585

## 📈 Code Change Statistics

- **Files Changed:** 1
  - Source files: 0
  - Test files: 0
  - Doc files: 1
  - Config files: 0
- **Lines:** +38 / -1 (total churn: 39)
- **File types:** .md:1

---

## 📝 PR Title

```
[alpha_factory] Update hosting instructions
```

## 📄 PR Description (Body)

```
## Summary
- expand docs on building the Insight demo
- show how to copy insight_browser.zip into the docs
- document verifying the build output and serving via HTTP

## Testing
- `python scripts/check_python_deps.py`
- `python check_env.py --auto-install`
- `pytest -q` *(fails: 44 errors during collection)*
- `pre-commit run --files docs/HOSTING_INSTRUCTIONS.md` *(fails: proto-verify, verify-requirements-lock)*

------
https://chatgpt.com/codex/tasks/task_e_685bf488fc688333ae7ca196b1ac5c74
```

---

## 📁 Files Changed

docs/HOSTING_INSTRUCTIONS.md

---

## 🔧 Code Patches (Full Diffs)

@@ -16,6 +16,26 @@ Install MkDocs:
 pip install mkdocs mkdocs-material
 ```
 
+## Build the Insight Demo
+
+The static browser bundle lives under
+`alpha_factory_v1/demos/alpha_agi_insight_v1/insight_browser_v1`. Install the
+Node dependencies then create the distribution archive:
+
+```bash
+cd alpha_factory_v1/demos/alpha_agi_insight_v1/insight_browser_v1
+npm install
+npm run build:dist
+```
+
+`npm run build:dist` produces `insight_browser.zip`. Extract the archive and copy
+its contents into `docs/alpha_agi_insight_v1` so MkDocs can include the files:
+
+```bash
+unzip -o insight_browser.zip -d ../../../docs/alpha_agi_insight_v1
+```
+
+
 ## Building the Site
 
 Run the following from the repository root:
@@ -24,7 +44,24 @@ Run the following from the repository root:
 mkdocs build
 ```
 
-This generates the HTML under `site/`. The workflow
+This generates the HTML under `site/`. Verify that the Insight demo was copied
+correctly:
+
+```bash
+ls site/alpha_agi_insight_v1
+```
+
+Serve the site locally to test it:
+
+```bash
+python -m http.server --directory site 8000
+```
+
+Then browse to <http://localhost:8000/alpha_agi_insight_v1/>. Direct `file://`
+access is unsupported due to the service worker; use a minimal HTTP server or
+GitHub Pages.
+
+The workflow
 [`.github/workflows/docs.yml`](../.github/workflows/docs.yml) runs the same
 command, copies `docs/alpha_agi_insight_v1` into `site/` and then deploys.
 

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Documentation changes clearly implement the described Insight demo build, copy, verification, and HTTP serving steps.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The updated HOSTING_INSTRUCTIONS.md matches the title and summary by expanding build instructions and adding verification and local serve commands.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators see a tight match between the PR description and the doc edits with no unexpected behavior.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
