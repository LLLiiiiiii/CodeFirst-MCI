# PR Annotation: 3230468422

## 📊 PR Metadata

- **PR ID:** 3230468422
- **PR Number:** #16727
- **Agent:** GitHub Copilot
- **Task Type:** Documentation
- **GitHub URL:** https://github.com/mlflow/mlflow/pull/16727

## 📈 Code Change Statistics

- **Files Changed:** 1
  - Source files: 1
  - Test files: 0
  - Doc files: 0
  - Config files: 0
- **Lines:** +2 / -2 (total churn: 4)
- **File types:** .py:1

---

## 📝 PR Title

```
[DOC-FIX] Fix typos in mlflow.evaluate documentation
```

## 📄 PR Description (Body)

```
<details><summary>&#x1F6E0 DevTools &#x1F6E0</summary>
<p>

[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/Copilot/mlflow/pull/16727?quickstart=1)

#### Install mlflow from this PR

```
# mlflow
pip install git+https://github.com/mlflow/mlflow.git@refs/pull/16727/merge
# mlflow-skinny
pip install git+https://github.com/mlflow/mlflow.git@refs/pull/16727/merge#subdirectory=skinny
```

For Databricks, use the following command:

```
%sh curl -LsSf https://raw.githubusercontent.com/mlflow/mlflow/HEAD/dev/install-skinny.sh | sh -s pull/16727/merge
```

</p>
</details>

Fixed two minor typos in the `mlflow.evaluate` function documentation:

1. **Line 1384**: Changed "prerty" → "property" 
   - Fixed typo in: "should be specified via the `predictions` prerty of the PandasDataset"

2. **Line 1374**: Changed "model_output column" → "predictions column"
   - Fixed inconsistent parameter naming to match the actual `predictions` parameter used throughout the codebase

These changes improve the accuracy and clarity of the documentation for users of the `mlflow.evaluate` API.

Fixes #16725.

<!-- START COPILOT CODING AGENT TIPS -->
---

💡 You can make Copilot smarter by setting up custom instructions, customizing its development environment and configuring Model Context Protocol (MCP) servers. Learn more [Copilot coding agent tips](https://gh.io/copilot-coding-agent-tips) in the docs.
```

---

## 📁 Files Changed

mlflow/models/evaluation/base.py

---

## 🔧 Code Patches (Full Diffs)

@@ -1371,7 +1371,7 @@ def fn(model_input):
             - A Pandas DataFrame containing evaluation features, labels, and optionally model
                 outputs. Model outputs are required to be provided when model is unspecified.
                 If ``feature_names`` argument not specified, all columns except for the label
-                column and model_output column are regarded as feature columns. Otherwise,
+                column and predictions column are regarded as feature columns. Otherwise,
                 only column names present in ``feature_names`` are regarded as feature columns.
             -  A Spark DataFrame containing evaluation features and labels. If
                 ``feature_names`` argument not specified, all columns except for the label
@@ -1381,7 +1381,7 @@ def fn(model_input):
             - A :py:class:`mlflow.data.dataset.Dataset` instance containing evaluation
                 features, labels, and optionally model outputs. Model outputs are only supported
                 with a PandasDataset. Model outputs are required when model is unspecified, and
-                should be specified via the ``predictions`` prerty of the PandasDataset.
+                should be specified via the ``predictions`` property of the PandasDataset.
 
         model_type: (Optional) A string describing the model type. The default evaluator
             supports the following model types:

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR description accurately documents both typo fixes visible in the code patches.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Code changes exactly match the documented typo corrections in the PR description.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR description precisely matches the code changes.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
