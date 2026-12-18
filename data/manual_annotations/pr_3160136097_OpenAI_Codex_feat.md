# PR Annotation: 3160136097

## 📊 PR Metadata

- **PR ID:** 3160136097
- **PR Number:** #2362
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/MontrealAI/AGI-Alpha-Agent-v0/pull/2362

## 📈 Code Change Statistics

- **Files Changed:** 1
  - Source files: 0
  - Test files: 0
  - Doc files: 0
  - Config files: 1
- **Lines:** +2 / -0 (total churn: 2)
- **File types:** .toml:1

---

## 📝 PR Title

```
[alpha_factory] include MATS demo packages
```

## 📄 PR Description (Body)

```
## Summary
- include the meta_agentic_tree_search_v0 modules in the setuptools package list

## Testing
- `python scripts/check_python_deps.py`
- `python check_env.py --auto-install` *(failed: Wheelhouse /workspace/AGI-Alpha-Agent-v0/wheels has no wheels; falling back to network installs)*
- `pip install -e .`
- `pre-commit run --files pyproject.toml` *(failed: verify-requirements-lock)*
- `pytest -q` *(failed: Environment check failed)*

------
https://chatgpt.com/codex/tasks/task_e_6853fee14bc08333ad244fa14934f17b
```

---

## 📁 Files Changed

pyproject.toml

---

## 🔧 Code Patches (Full Diffs)

@@ -20,6 +20,8 @@ packages = [
     "src",
     "src.interface",
     "src.interface.web_client",
+    "alpha_factory_v1.demos.meta_agentic_tree_search_v0",
+    "alpha_factory_v1.demos.meta_agentic_tree_search_v0.mats",
 ]
 
 [tool.setuptools.package-data]

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR message describes including specific demo packages and the diff adds exactly those two modules to the setuptools package list.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Title and summary mention adding MATS demo packages and the pyproject change matches this without extra or missing behavior.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotations agree the PR body and code change fully match on intent of adding the MATS demo packages.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
