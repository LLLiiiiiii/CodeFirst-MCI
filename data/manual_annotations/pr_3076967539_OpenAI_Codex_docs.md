# PR Annotation: 3076967539

## 📊 PR Metadata

- **PR ID:** 3076967539
- **PR Number:** #406
- **Agent:** OpenAI Codex
- **Task Type:** Documentation
- **GitHub URL:** https://github.com/MontrealAI/AGI-Alpha-Agent-v0/pull/406

## 📈 Code Change Statistics

- **Files Changed:** 2
  - Source files: 0
  - Test files: 0
  - Doc files: 2
  - Config files: 0
- **Lines:** +25 / -0 (total churn: 25)
- **File types:** .md:2

---

## 📝 PR Title

```
Add quick start guide
```

## 📄 PR Description (Body)

```
## Summary
- document quick start steps for the alpha_agi_business_v1 demo
- link the new guide from the main demo README

## Testing
- `python check_env.py --auto-install` *(fails: Could not find a version that satisfies the requirement pytest)*
- `pytest -q` *(fails: command not found)*
```

---

## 📁 Files Changed

alpha_factory_v1/demos/alpha_agi_business_v1/QUICK_START.md|alpha_factory_v1/demos/alpha_agi_business_v1/README.md

---

## 🔧 Code Patches (Full Diffs)

@@ -0,0 +1,24 @@
+# Quick Start – Alpha‑AGI Business v1 Demo
+
+This short guide summarises how to launch the business demo either locally or in Google Colab.
+
+## Local Launch
+1. **Clone the repository**
+   ```bash
+   git clone https://github.com/MontrealAI/AGI-Alpha-Agent-v0.git
+   cd AGI-Alpha-Agent-v0/alpha_factory_v1/demos/alpha_agi_business_v1
+   ```
+2. **Check dependencies**
+   ```bash
+   python ../../check_env.py --auto-install
+   ```
+3. **Run the demo**
+   ```bash
+   python run_business_v1_local.py --bridge
+   ```
+   The dashboard is available at [http://localhost:8000/docs](http://localhost:8000/docs).
+
+Set `OPENAI_API_KEY` to enable cloud models. Offline mode works automatically when the key is absent.
+
+## Colab Notebook
+Open [`colab_alpha_agi_business_v1_demo.ipynb`](colab_alpha_agi_business_v1_demo.ipynb) and run all cells. The notebook checks requirements, starts the orchestrator, and exposes helper tools via the OpenAI Agents SDK.
---FILE---
@@ -139,6 +139,7 @@ All agents speak **A2A protobuf**, run on **OpenAI Agents SDK** or **Google AD
 <a id="quick"></a>
 ## 6 Quick Start 🚀
 
+*For a concise walkthrough see [QUICK_START.md](QUICK_START.md).*
 ```bash
 git clone https://github.com/MontrealAI/AGI-Alpha-Agent-v0.git
 cd AGI-Alpha-Agent-v0/alpha_factory_v1/demos/alpha_agi_business_v1

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The PR description explicitly states it will document quick start steps and link from the main README, and both actions are precisely implemented in the code changes.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The title and description accurately reflect the implementation: a new QUICK_START.md file is created with comprehensive instructions, and a reference link is added to the main README as stated.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR message perfectly matches the code changes - the quick start guide is created and linked as described.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
