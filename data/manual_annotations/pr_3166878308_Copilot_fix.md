# PR Annotation: 3166878308

## 📊 PR Metadata

- **PR ID:** 3166878308
- **PR Number:** #16389
- **Agent:** GitHub Copilot
- **Task Type:** Bug Fix
- **GitHub URL:** https://github.com/mlflow/mlflow/pull/16389

## 📈 Code Change Statistics

- **Files Changed:** 1
  - Source files: 0
  - Test files: 1
  - Doc files: 0
  - Config files: 0
- **Lines:** +5 / -18 (total churn: 23)
- **File types:** .py:1

---

## 📝 PR Title

```
Fix incorrect usage of pytest.warns in test_langchain_model_export.py
```

## 📄 PR Description (Body)

```
<details><summary>&#x1F6E0 DevTools &#x1F6E0</summary>
<p>

[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/Copilot/mlflow/pull/16389?quickstart=1)

#### Install mlflow from this PR

```
# mlflow
pip install git+https://github.com/mlflow/mlflow.git@refs/pull/16389/merge
# mlflow-skinny
pip install git+https://github.com/mlflow/mlflow.git@refs/pull/16389/merge#subdirectory=skinny
```

For Databricks, use the following command:

```
%sh curl -LsSf https://raw.githubusercontent.com/mlflow/mlflow/HEAD/dev/install-skinny.sh | sh -s pull/16389/merge
```

</p>
</details>

The `test_save_model_with_partner_package` function in `tests/langchain/test_langchain_model_export.py` was using `pytest.warns()` incorrectly. The test was issuing dummy warnings to prevent the context manager from failing when no warnings were naturally issued, which made the test meaningless and confusing.

## Problem

The original implementation had several issues:

1. **Incorrect `pytest.warns()` usage**: Used `pytest.warns()` without specifying what warning to expect
2. **Dummy warning workaround**: Manually issued `warnings.warn("dummy")` to satisfy the context manager
3. **Misleading test logic**: The helper function `_is_partner_pkg_warning_issued()` always issued a dummy warning, making it impossible to distinguish between real warnings and artificial ones

```python
# Before (incorrect)
with pytest.warns() as ws:
    mlflow.langchain.save_model(chain, tmp_path / "community-model")
    assert not _is_partner_pkg_warning_issued(ws)  # Always issues dummy warning

def _is_partner_pkg_warning_issued(ws):
    warnings.warn("dummy")  # This defeats the purpose of the test
    return any(str(w.message).startswith("Your model contains...") for w in ws)
```

## Solution

Replaced the incorrect usage with proper warning handling patterns:

1. **For cases expecting NO warnings**: Use `warnings.catch_warnings()` with `warnings.filterwarnings("error")` to convert specific warnings to exceptions
2. **For cases expecting warnings**: Use `pytest.warns()` with specific warning matching
3. **Remove dummy warning mechanism**: Eliminate the helper function entirely

```python
# After (correct)
# Case 1: No warning expected
with warnings.catch_warnings():
    warnings.filterwarnings("error", message=".*LangChain partner package.*")
    mlflow.langchain.save_model(chain, tmp_path / "community-model")

# Case 2: Warning expected  
with pytest.warns(match=r".*LangChain partner package.*"):
    mlflow.langchain.save_model(chain, tmp_path / "partner-model")
```

This approach follows the same pattern used in `tests/evaluate/test_deprecated.py` and properly validates the expected behavior:
- Test cases expecting no warnings will fail if warnings are issued
- Test cases expecting warnings will fail if no warnings are issued
- No dummy warnings are needed

Fixes #16388.

<!-- START COPILOT CODING AGENT TIPS -->
---

💡 You can make Copilot smarter by setting up custom instructions, customizing its development environment and configuring Model Context Protocol (MCP) servers. Learn more [Copilot coding agent tips](https://gh.io/copilot-coding-agent-tips) in the docs.
```

---

## 📁 Files Changed

tests/langchain/test_langchain_model_export.py

---

## 🔧 Code Patches (Full Diffs)

@@ -482,33 +482,20 @@ def test_save_model_with_partner_package(tmp_path):
     from langchain_community.chat_models import ChatOpenAI as ChatOpenAICommunity
     from langchain_openai import ChatOpenAI as ChatOpenAIPartner
 
-    def _is_partner_pkg_warning_issued(ws):
-        # Dummy warning to ensure at least one warning is issued. Otherwise the pytest.warns
-        # context manager will raise an exception at exit.
-        warnings.warn("dummy")
-        return any(
-            str(w.message).startswith(
-                "Your model contains a class imported from the LangChain "
-                "partner package `langchain-openai`."
-            )
-            for w in ws
-        )
-
     # 1. Saving a model with LLM from a community package
     #    -> no warning should be raised
     chain = ChatOpenAICommunity() | StrOutputParser()
 
-    with pytest.warns() as ws:
+    with warnings.catch_warnings():
+        warnings.filterwarnings("error", message=".*LangChain partner package.*")
         mlflow.langchain.save_model(chain, tmp_path / "community-model")
-        assert not _is_partner_pkg_warning_issued(ws)
 
     # 2. Saving a model with LLM from a partner package
     #    -> a warning should be raised and incorrect class is loaded
     chain = ChatOpenAIPartner() | StrOutputParser()
 
-    with pytest.warns() as ws:
+    with pytest.warns(match=r".*LangChain partner package.*"):
         mlflow.langchain.save_model(chain, tmp_path / "partner-model")
-        assert _is_partner_pkg_warning_issued(ws)
 
     loaded_model = mlflow.langchain.load_model(tmp_path / "partner-model")
     loaded_llm = loaded_model.steps[0]
@@ -528,12 +515,12 @@ def _is_partner_pkg_warning_issued(ws):
 """
         )
 
-    with pytest.warns() as ws:
+    with warnings.catch_warnings():
+        warnings.filterwarnings("error", message=".*LangChain partner package.*")
         mlflow.langchain.save_model(
             lc_model=str(tmp_path / "model.py"),
             path=tmp_path / "model-from-code",
         )
-        assert not _is_partner_pkg_warning_issued(ws)
 
     loaded_model = mlflow.langchain.load_model(tmp_path / "model-from-code")
     loaded_llm = loaded_model.steps[0]

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The fix correctly addresses all described issues: removes dummy warning mechanism, replaces incorrect `pytest.warns()` usage with proper `warnings.catch_warnings()` for no-warning cases and `pytest.warns(match=...)` for warning-expected cases.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Implementation matches the described solution pattern, properly validates expected behavior without dummy warnings, and follows the same approach used in other test files as mentioned.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the fix correctly implements the described solution and eliminates the problematic dummy warning workaround.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
