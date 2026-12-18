# PR Annotation: 3096094015

## 📊 PR Metadata

- **PR ID:** 3096094015
- **PR Number:** #15929
- **Agent:** GitHub Copilot
- **Task Type:** Refactor
- **GitHub URL:** https://github.com/mlflow/mlflow/pull/15929

## 📈 Code Change Statistics

- **Files Changed:** 36
  - Source files: 10
  - Test files: 5
  - Doc files: 3
  - Config files: 18
- **Lines:** +2856 / -760 (total churn: 3616)
- **File types:** .yml:18|.py:13|.mdx:2|.md:1|.java:1

---

## 📝 PR Title

```
Refactor: Create a composite GitHub Action for github-script usage
```

## 📄 PR Description (Body)

```
This PR creates a new composite GitHub Action that wraps the `actions/github-script` action to improve maintainability and reduce duplication across our workflows.

## Changes

- Created a new composite action in `.github/actions/github-script/` with:
  - `action.yml` file that wraps the GitHub Script action with all its functionality
  - `README.md` file with usage instructions and examples

- Updated all 15 workflow files that were previously using `actions/github-script@60a0d83039c74a4aee543508d2ffcb1c3799cdea` to use the new composite action:
  - `.github/workflows/closing-pr.yml`
  - `.github/workflows/cross-version-tests.yml`
  - `.github/workflows/advice.yml`
  - `.github/workflows/rerun-cross-version-tests.yml`
  - `.github/workflows/autoformat.yml`
  - `.github/workflows/team-review.yml`
  - `.github/workflows/protect.yml`
  - `.github/workflows/cherry-picks-warn.yml`
  - `.github/workflows/labeling.yml`
  - `.github/workflows/rerun-workflow-run.yml`
  - `.github/workflows/release-note.yml`
  - `.github/workflows/cancel.yml`
  - `.github/workflows/patch.yml`
  - `.github/workflows/maintainer-approval.yml`
  - `.github/workflows/cross-version-test-runner.yml`

## Benefits

- Centralizes the GitHub Script version in one place
- Makes it easier to update the version or logic in the future
- Ensures consistent implementation across workflows
- Reduces duplication and maintenance overhead

## Usage Example

Before:
```yaml
- uses: actions/github-script@60a0d83039c74a4aee543508d2ffcb1c3799cdea # v7.0.1
  with:
    script: |
      const script = require('./.github/workflows/example.js');
      await script({ context, github });
```

After:
```yaml
- uses: ./.github/actions/github-script
  with:
    script: |
      const script = require('./.github/workflows/example.js');
      await script({ context, github });
```

Fixes #15927.

---

💡 You can make Copilot smarter by setting up custom instructions, customizing its development environment and configuring Model Context Protocol (MCP) servers. Learn more [Copilot coding agent tips](https://gh.io/copilot-coding-agent-tips) in the docs.
```

---

## 📁 Files Changed

.github/actions/github-script/README.md|.github/actions/github-script/action.yml|.github/workflows/advice.yml|.github/workflows/closing-pr.yml|.github/workflows/cross-version-tests.yml|.github/workflows/rerun-cross-version-tests.yml|.github/workflows/autoformat.yml|.github/workflows/protect.yml|.github/workflows/team-review.yml|.github/workflows/cherry-picks-warn.yml|.github/workflows/labeling.yml|.github/workflows/rerun-workflow-run.yml|.github/workflows/cancel.yml|.github/workflows/patch.yml|.github/workflows/release-note.yml|.github/workflows/cross-version-test-runner.yml|.github/workflows/maintainer-approval.yml|.github/workflows/protobuf-cross-test.yml|.github/workflows/requirements.yml|docs/docs/tracing/integrations/langchain.mdx|docs/docs/tracing/integrations/langgraph.mdx|mlflow/__init__.py|mlflow/java/client/src/main/java/org/mlflow/api/proto/Service.java|mlflow/langchain/langchain_tracer.py|mlflow/langchain/utils/chat.py|mlflow/protos/service.proto|mlflow/protos/service_pb2.py|mlflow/store/tracking/rest_store.py|mlflow/tracing/assessment.py|mlflow/tracing/client.py|mlflow/tracing/utils/__init__.py|tests/langchain/test_chat_utils.py|tests/langchain/test_langchain_autolog.py|tests/langgraph/sample_code/langgraph_prebuilt.py|tests/langgraph/test_langgraph_autolog.py|tests/store/tracking/test_rest_store.py

---

## 🔧 Code Patches (Full Diffs)

@@ -0,0 +1,53 @@
+# GitHub Script Composite Action
+
+This is a composite action that wraps [actions/github-script](https://github.com/actions/github-script) to provide a consistent interface across the MLflow repository.
+
+## Usage
+
+### Basic usage with inline script
+
+```yaml
+- uses: ./.github/actions/github-script
+  with:
+    script: |
+      github.rest.issues.createComment({
+        owner: context.repo.owner,
+        repo: context.repo.repo,
+        issue_number: context.issue.number,
+        body: '👋 Thanks for reporting!'
+      })
+```
+
+### Using a script file
+
+```yaml
+- uses: ./.github/actions/github-script
+  with:
+    script-file: ./.github/workflows/my-script.js
+```
+
+### Passing script parameters
+
+```yaml
+- uses: ./.github/actions/github-script
+  with:
+    script: |
+      const script = require('./.github/workflows/my-script.js');
+      await script({ context, github });
+```
+
+## Inputs
+
+| Name                        | Description                                    | Required | Default               |
+| --------------------------- | ---------------------------------------------- | -------- | --------------------- |
+| `script`                    | Script to execute                              | No       | N/A                   |
+| `script-file`               | Path to the script file to execute             | No       | N/A                   |
+| `github-token`              | GitHub token                                   | No       | `${{ github.token }}` |
+| `debug`                     | Whether to show debug logs                     | No       | N/A                   |
+| `result-encoding`           | Encoding of the result (either json or string) | No       | N/A                   |
+| `retries`                   | Number of times to retry a request             | No       | N/A                   |
+| `retry-exempt-status-codes` | List of status codes that will not be retried  | No       | N/A                   |
+
+## Notes
+
+This action is a thin wrapper around actions/github-script@60a0d83039c74a4aee543508d2ffcb1c3799cdea (v7.0.1).
---FILE---
@@ -0,0 +1,38 @@
+name: "GitHub Script"
+description: "Run GitHub API queries and automate GitHub"
+inputs:
+  script:
+    description: "Script to execute"
+    required: false
+  script-file:
+    description: "Path to the script file to execute"
+    required: false
+  github-token:
+    description: "GitHub token"
+    required: false
+    default: ${{ github.token }}
+  debug:
+    description: "Whether to show debug logs"
+    required: false
+  result-encoding:
+    description: "Encoding of the result (either json or string)"
+    required: false
+  retries:
+    description: "Number of times to retry a request"
+    required: false
+  retry-exempt-status-codes:
+    description: "List of status codes that will not be retried"
+    required: false
+
+runs:
+  using: "composite"
+  steps:
+    - uses: actions/github-script@60a0d83039c74a4aee543508d2ffcb1c3799cdea # v7.0.1
+      with:
+        script: ${{ inputs.script }}
+        script-file: ${{ inputs.script-file }}
+        github-token: ${{ inputs.github-token }}
+        debug: ${{ inputs.debug }}
+        result-encoding: ${{ inputs.result-encoding }}
+        retries: ${{ inputs.retries }}
+        retry-exempt-status-codes: ${{ inputs.retry-exempt-status-codes }}
---FILE---
@@ -17,7 +17,7 @@ jobs:
         with:
           sparse-checkout: |
             .github
-      - uses: actions/github-script@60a0d83039c74a4aee543508d2ffcb1c3799cdea # v7.0.1
+      - uses: ./.github/actions/github-script
         with:
           script: |
             const script = require(
---FILE---
@@ -22,7 +22,7 @@ jobs:
         with:
           sparse-checkout: |
             .github
-      - uses: actions/github-script@60a0d83039c74a4aee543508d2ffcb1c3799cdea # v7.0.1
+      - uses: ./.github/actions/github-script
         with:
           script: |
             const script = require(
---FILE---
@@ -76,7 +76,7 @@ jobs:
           pip install -r dev/requirements.txt
           pip install pytest pytest-cov
       - name: Check labels
-        uses: actions/github-script@60a0d83039c74a4aee543508d2ffcb1c3799cdea # v7.0.1
+        uses: ./.github/actions/github-script
         id: check-labels
         with:
           script: |
---FILE---
@@ -22,7 +22,7 @@ jobs:
         with:
           sparse-checkout: |
             .github
-      - uses: actions/github-script@60a0d83039c74a4aee543508d2ffcb1c3799cdea # v7.0.1
+      - uses: ./.github/actions/github-script
         with:
           script: |
             const rerun = require(`${process.env.GITHUB_WORKSPACE}/.github/workflows/rerun-cross-version-tests.js`);
---FILE---
@@ -34,7 +34,7 @@ jobs:
       - uses: ./.github/actions/validate-author
       - name: judge
         id: judge
-        uses: actions/github-script@60a0d83039c74a4aee543508d2ffcb1c3799cdea # v7.0.1
+        uses: ./.github/actions/github-script
         with:
           script: |
             core.debug(JSON.stringify(context, null, 2));
@@ -231,7 +231,7 @@ jobs:
           sparse-checkout: |
             .github
       - name: Update status
-        uses: actions/github-script@60a0d83039c74a4aee543508d2ffcb1c3799cdea # v7.0.1
+        uses: ./.github/actions/github-script
         with:
           script: |
             const needs = ${{ toJson(needs) }};
---FILE---
@@ -31,7 +31,7 @@ jobs:
         with:
           sparse-checkout: |
             .github
-      - uses: actions/github-script@60a0d83039c74a4aee543508d2ffcb1c3799cdea # v7.0.1
+      - uses: ./.github/actions/github-script
         with:
           script: |
             const script = require('./.github/workflows/protect.js');
---FILE---
@@ -14,7 +14,7 @@ jobs:
     permissions:
       pull-requests: write
     steps:
-      - uses: actions/github-script@60a0d83039c74a4aee543508d2ffcb1c3799cdea # v7.0.1
+      - uses: ./.github/actions/github-script
         with:
           script: |
             const { owner, repo } = context.repo;
---FILE---
@@ -14,7 +14,7 @@ jobs:
     permissions:
       pull-requests: write # to post a comment on the PR
     steps:
-      - uses: actions/github-script@60a0d83039c74a4aee543508d2ffcb1c3799cdea # v7.0.1
+      - uses: ./.github/actions/github-script
         with:
           script: |
             await github.rest.issues.createComment({
---FILE---
@@ -27,7 +27,7 @@ jobs:
         with:
           sparse-checkout: |
             .github
-      - uses: actions/github-script@60a0d83039c74a4aee543508d2ffcb1c3799cdea # v7.0.1
+      - uses: ./.github/actions/github-script
         with:
           script: |
             const script = require('./.github/workflows/labeling.js');
---FILE---
@@ -22,7 +22,7 @@ jobs:
           sparse-checkout: |
             .github
       - name: Download PR number
-        uses: actions/github-script@60a0d83039c74a4aee543508d2ffcb1c3799cdea # v7.0.1
+        uses: ./.github/actions/github-script
         with:
           script: |
             const rerun = require(`${process.env.GITHUB_WORKSPACE}/.github/workflows/rerun.js`);
@@ -32,7 +32,7 @@ jobs:
         run: unzip pr_number.zip
 
       - name: Rerun workflows
-        uses: actions/github-script@60a0d83039c74a4aee543508d2ffcb1c3799cdea # v7.0.1
+        uses: ./.github/actions/github-script
         with:
           script: |
             const rerun = require(`${process.env.GITHUB_WORKSPACE}/.github/workflows/rerun.js`);
---FILE---
@@ -17,7 +17,7 @@ jobs:
         with:
           sparse-checkout: |
             .github
-      - uses: actions/github-script@60a0d83039c74a4aee543508d2ffcb1c3799cdea # v7.0.1
+      - uses: ./.github/actions/github-script
         with:
           script: |
             const script = require(
---FILE---
@@ -24,7 +24,7 @@ jobs:
         with:
           sparse-checkout: |
             .github
-      - uses: actions/github-script@60a0d83039c74a4aee543508d2ffcb1c3799cdea # v7.0.1
+      - uses: ./.github/actions/github-script
         with:
           script: |
             const script = require('./.github/workflows/patch.js');
---FILE---
@@ -37,7 +37,7 @@ jobs:
           sparse-checkout: |
             .github
       - name: validate-labeled
-        uses: actions/github-script@60a0d83039c74a4aee543508d2ffcb1c3799cdea # v7.0.1
+        uses: ./.github/actions/github-script
         with:
           script: |
             // https://github.com/actions/github-script#run-a-separate-file
@@ -56,7 +56,7 @@ jobs:
           sparse-checkout: |
             .github
       - name: post-merge
-        uses: actions/github-script@60a0d83039c74a4aee543508d2ffcb1c3799cdea # v7.0.1
+        uses: ./.github/actions/github-script
         with:
           script: |
             // https://github.com/actions/github-script#run-a-separate-file
---FILE---
@@ -21,7 +21,7 @@ jobs:
           sparse-checkout: |
             .github
       - uses: ./.github/actions/validate-author
-      - uses: actions/github-script@60a0d83039c74a4aee543508d2ffcb1c3799cdea # v7.0.1
+      - uses: ./.github/actions/github-script
         id: get-ref
         with:
           result-encoding: string
---FILE---
@@ -15,7 +15,7 @@ jobs:
           sparse-checkout: |
             .github
       - name: Fail without core maintainer approval
-        uses: actions/github-script@60a0d83039c74a4aee543508d2ffcb1c3799cdea # v7.0.1
+        uses: ./.github/actions/github-script
         with:
           script: |
             const script = require(`${process.env.GITHUB_WORKSPACE}/.github/workflows/require-core-maintainer-approval.js`);
---FILE---
@@ -1,53 +0,0 @@
-# GitHub Script Composite Action
-
-This is a composite action that wraps [actions/github-script](https://github.com/actions/github-script) to provide a consistent interface across the MLflow repository.
-
-## Usage
-
-### Basic usage with inline script
-
-```yaml
-- uses: ./.github/actions/github-script
-  with:
-    script: |
-      github.rest.issues.createComment({
-        owner: context.repo.owner,
-        repo: context.repo.repo,
-        issue_number: context.issue.number,
-        body: '👋 Thanks for reporting!'
-      })
-```
-
-### Using a script file
-
-```yaml
-- uses: ./.github/actions/github-script
-  with:
-    script-file: ./.github/workflows/my-script.js
-```
-
-### Passing script parameters
-
-```yaml
-- uses: ./.github/actions/github-script
-  with:
-    script: |
-      const script = require('./.github/workflows/my-script.js');
-      await script({ context, github });
-```
-
-## Inputs
-
-| Name                        | Description                                    | Required | Default               |
-| --------------------------- | ---------------------------------------------- | -------- | --------------------- |
-| `script`                    | Script to execute                              | No       | N/A                   |
-| `script-file`               | Path to the script file to execute             | No       | N/A                   |
-| `github-token`              | GitHub token                                   | No       | `${{ github.token }}` |
-| `debug`                     | Whether to show debug logs                     | No       | N/A                   |
-| `result-encoding`           | Encoding of the result (either json or string) | No       | N/A                   |
-| `retries`                   | Number of times to retry a request             | No       | N/A                   |
-| `retry-exempt-status-codes` | List of status codes that will not be retried  | No       | N/A                   |
-
-## Notes
-
-This action is a thin wrapper around actions/github-script@60a0d83039c74a4aee543508d2ffcb1c3799cdea (v7.0.1).
---FILE---
@@ -11,18 +11,9 @@ inputs:
     description: "GitHub token"
     required: false
     default: ${{ github.token }}
-  debug:
-    description: "Whether to show debug logs"
-    required: false
   result-encoding:
     description: "Encoding of the result (either json or string)"
     required: false
-  retries:
-    description: "Number of times to retry a request"
-    required: false
-  retry-exempt-status-codes:
-    description: "List of status codes that will not be retried"
-    required: false
 
 runs:
   using: "composite"
@@ -32,7 +23,4 @@ runs:
         script: ${{ inputs.script }}
         script-file: ${{ inputs.script-file }}
         github-token: ${{ inputs.github-token }}
-        debug: ${{ inputs.debug }}
         result-encoding: ${{ inputs.result-encoding }}
-        retries: ${{ inputs.retries }}
-        retry-exempt-status-codes: ${{ inputs.retry-exempt-status-codes }}
---FILE---
@@ -4,9 +4,6 @@ inputs:
   script:
     description: "Script to execute"
     required: false
-  script-file:
-    description: "Path to the script file to execute"
-    required: false
   github-token:
     description: "GitHub token"
     required: false
@@ -21,6 +18,5 @@ runs:
     - uses: actions/github-script@60a0d83039c74a4aee543508d2ffcb1c3799cdea # v7.0.1
       with:
         script: ${{ inputs.script }}
-        script-file: ${{ inputs.script-file }}
         github-token: ${{ inputs.github-token }}
         result-encoding: ${{ inputs.result-encoding }}
---FILE---
@@ -1,4 +1,4 @@
-name: "GitHub Script"
+name: github-script
 description: "Run GitHub API queries and automate GitHub"
 inputs:
   script:
---FILE---
@@ -12,11 +12,18 @@ inputs:
     description: "Encoding of the result (either json or string)"
     required: false
 
+outputs:
+  result:
+    description: "The result returned by the script."
+
 runs:
   using: "composite"
   steps:
     - uses: actions/github-script@60a0d83039c74a4aee543508d2ffcb1c3799cdea # v7.0.1
+      id: script
       with:
         script: ${{ inputs.script }}
         github-token: ${{ inputs.github-token }}
         result-encoding: ${{ inputs.result-encoding }}
+    - run: echo "result=${{ steps.script.outputs.result }}" >> $GITHUB_OUTPUT
+      shell: bash
---FILE---
@@ -15,6 +15,7 @@ inputs:
 outputs:
   result:
     description: "The result returned by the script."
+    value: ${{ steps.script.outputs.result }}
 
 runs:
   using: "composite"
@@ -25,5 +26,3 @@ runs:
         script: ${{ inputs.script }}
         github-token: ${{ inputs.github-token }}
         result-encoding: ${{ inputs.result-encoding }}
-    - run: echo "result=${{ steps.script.outputs.result }}" >> $GITHUB_OUTPUT
-      shell: bash
---FILE---
@@ -35,6 +35,7 @@ env:
   MLFLOW_CONDA_HOME: /usr/share/miniconda
   SPARK_LOCAL_IP: localhost
   PYTHONUTF8: "1"
+  PIP_CONSTRAINT: ${{ github.workspace }}/requirements/constraints.txt
 
 jobs:
   core_tests:
---FILE---
@@ -24,6 +24,7 @@ env:
   MLFLOW_CONDA_HOME: /usr/share/miniconda
   SPARK_LOCAL_IP: localhost
   PYTHON_VERSION: "3.10" # minimum supported version + 1
+  PIP_CONSTRAINT: ${{ github.workspace }}/requirements/constraints.txt
 
 defaults:
   run:
@@ -51,6 +52,7 @@ jobs:
       - name: Install dependencies
         run: |
           source ./dev/install-common-deps.sh --skinny
+      - uses: ./.github/actions/show-versions
       - name: Run tests
         run: |
           ./dev/run-python-skinny-tests.sh
@@ -82,6 +84,7 @@ jobs:
           pip install '.[gateway]'
           # transformers doesn't support Keras 3 yet. tf-keras needs to be installed as a workaround.
           pip install tf-keras
+      - uses: ./.github/actions/show-versions
       - name: Run tests
         run: |
           source dev/setup-ssh.sh
---FILE---
@@ -90,6 +90,57 @@ The following APIs are supported by auto tracing for LangChain.
 * ``get_relevant_documents`` (for retrievers)
 * ``__call__`` (for Chains and AgentExecutors)
 
+## Token Usage Tracking
+
+MLflow >= 3.1.0 supports token usage tracking for LangChain. The token usage for each LLM call during a chain invocation will be logged in the `mlflow.chat.tokenUsage` span attribute, and the total usage in the entire trace will be logged in the `mlflow.trace.tokenUsage` metadata field.
+
+```python
+import json
+import mlflow
+
+mlflow.langchain.autolog()
+
+# Execute the chain defined in the previous example
+chain.invoke(
+    {
+        "person": "Linus Torvalds",
+        "question": "Can I just set everyone's access to sudo to make things easier?",
+    }
+)
+
+# Get the trace object just created
+last_trace_id = mlflow.get_last_active_trace_id()
+trace = mlflow.get_trace(trace_id=last_trace_id)
+
+# Print the token usage
+total_usage = trace.info.token_usage
+print("== Total token usage: ==")
+print(f"  Input tokens: {total_usage['input_tokens']}")
+print(f"  Output tokens: {total_usage['output_tokens']}")
+print(f"  Total tokens: {total_usage['total_tokens']}")
+
+# Print the token usage for each LLM call
+print("\n== Token usage for each LLM call: ==")
+for span in trace.data.spans:
+    if usage := span.get_attribute("mlflow.chat.tokenUsage"):
+        print(f"{span.name}:")
+        print(f"  Input tokens: {usage['input_tokens']}")
+        print(f"  Output tokens: {usage['output_tokens']}")
+        print(f"  Total tokens: {usage['total_tokens']}")
+```
+
+```bash
+== Total token usage: ==
+  Input tokens: 81
+  Output tokens: 257
+  Total tokens: 338
+
+== Token usage for each LLM call: ==
+ChatOpenAI:
+  Input tokens: 81
+  Output tokens: 257
+  Total tokens: 338
+```
 
 ### Customize Tracing Behavior
 
---FILE---
@@ -31,7 +31,7 @@ MLflow LangGraph integration is not only about tracing. MLflow offers full track
 :::
 
 
-### Usage
+### Example Usage
 
 Running the following code will generate a trace for the graph as shown in the above video clip.
 
@@ -73,6 +73,58 @@ result = graph.invoke(
 )
 ```
 
+## Token Usage Tracking
+
+MLflow >= 3.1.0 supports token usage tracking for LangGraph. The token usage for each LLM call during a graph invocation will be logged in the `mlflow.chat.tokenUsage` span attribute, and the total usage in the entire trace will be logged in the `mlflow.trace.tokenUsage` metadata field.
+
+```python
+import json
+import mlflow
+
+mlflow.langchain.autolog()
+
+# Execute the agent graph defined in the previous example
+graph.invoke({"messages": [{"role": "user", "content": "what is the weather in sf?"}]})
+
+# Get the trace object just created
+last_trace_id = mlflow.get_last_active_trace_id()
+trace = mlflow.get_trace(trace_id=last_trace_id)
+
+# Print the token usage
+total_usage = trace.info.token_usage
+print("== Total token usage: ==")
+print(f"  Input tokens: {total_usage['input_tokens']}")
+print(f"  Output tokens: {total_usage['output_tokens']}")
+print(f"  Total tokens: {total_usage['total_tokens']}")
+
+# Print the token usage for each LLM call
+print("\n== Token usage for each LLM call: ==")
+for span in trace.data.spans:
+    if usage := span.get_attribute("mlflow.chat.tokenUsage"):
+        print(f"{span.name}:")
+        print(f"  Input tokens: {usage['input_tokens']}")
+        print(f"  Output tokens: {usage['output_tokens']}")
+        print(f"  Total tokens: {usage['total_tokens']}")
+```
+
+```bash
+== Total token usage: ==
+  Input tokens: 149
+  Output tokens: 135
+  Total tokens: 284
+
+== Token usage for each LLM call: ==
+ChatOpenAI_1:
+  Input tokens: 58
+  Output tokens: 87
+  Total tokens: 145
+ChatOpenAI_2:
+  Input tokens: 91
+  Output tokens: 48
+  Total tokens: 139
+```
+
+
 ### Adding spans within a node or a tool
 
 By combining auto-tracing with the [manual tracing APIs](/tracing/api/manual-instrumentation/), you can add child spans inside a node or tool, to get more detailed insights for the step.
---FILE---
@@ -161,6 +161,7 @@
 # Core modules required for mlflow-tracing
 from mlflow.tracing.assessment import (
     delete_assessment,
+    get_assessment,
     log_assessment,
     log_expectation,
     log_feedback,
@@ -214,6 +215,7 @@
     "trace",
     "update_current_trace",
     # Assessment APIs
+    "get_assessment",
     "delete_assessment",
     "log_assessment",
     "update_assessment",
---FILE---
@@ -25,6 +25,7 @@
 from mlflow.langchain.utils.chat import (
     convert_lc_generation_to_chat_message,
     convert_lc_message_to_chat_message,
+    parse_token_usage,
 )
 from mlflow.tracing.constant import SpanAttributeKey
 from mlflow.tracing.fluent import start_span_no_context
@@ -344,12 +345,18 @@ def on_llm_end(self, response: LLMResult, *, run_id: UUID, **kwargs: Any):
 
         # Record the chat messages attribute
         input_messages = llm_span.get_attribute(SpanAttributeKey.CHAT_MESSAGES) or []
-        output_messages = [
-            convert_lc_generation_to_chat_message(gen)
-            for gen_list in response.generations
-            for gen in gen_list
-        ]
+        # response.generations is a nested list of messages
+        generations = [g for gen_list in response.generations for g in gen_list]
+        output_messages = [convert_lc_generation_to_chat_message(g) for g in generations]
         set_span_chat_messages(llm_span, input_messages + output_messages)
+
+        # Record the token usage attribute
+        try:
+            if usage := parse_token_usage(generations):
+                llm_span.set_attribute(SpanAttributeKey.CHAT_USAGE, usage)
+        except Exception as e:
+            _logger.debug(f"Failed to log token usage for LangChain: {e}", exc_info=True)
+
         self._end_span(run_id, llm_span, outputs=response)
 
     def on_llm_error(
---FILE---
@@ -1,7 +1,8 @@
 import json
 import logging
 import time
-from typing import Any, Union
+from collections import defaultdict
+from typing import Any, Optional, Union
 
 import pydantic
 from langchain_core.messages import (
@@ -18,6 +19,7 @@
 
 from mlflow.environment_variables import MLFLOW_CONVERT_MESSAGES_DICT_FOR_LANGCHAIN
 from mlflow.exceptions import MlflowException
+from mlflow.tracing.constant import TokenUsageKey
 from mlflow.types.chat import (
     ChatChoice,
     ChatChoiceDelta,
@@ -33,6 +35,17 @@
 _logger = logging.getLogger(__name__)
 
 
+_TOKEN_USAGE_KEY_MAPPING = {
+    # OpenAI
+    "prompt_tokens": TokenUsageKey.INPUT_TOKENS,
+    "completion_tokens": TokenUsageKey.OUTPUT_TOKENS,
+    "total_tokens": TokenUsageKey.TOTAL_TOKENS,
+    # OpenAI Streaming, Anthropic, etc.
+    "input_tokens": TokenUsageKey.INPUT_TOKENS,
+    "output_tokens": TokenUsageKey.OUTPUT_TOKENS,
+}
+
+
 def convert_lc_message_to_chat_message(lc_message: Union[BaseMessage]) -> ChatMessage:
     """
     Convert LangChain's message format to the MLflow's standard chat message format.
@@ -345,3 +358,45 @@ def is_list_of_chat_messages(json_message: list[dict]):
             return request_json, False
     else:
         return request_json, False
+
+
+def parse_token_usage(
+    lc_generations: list[Generation],
+) -> Optional[dict[str, int]]:
+    """Parse the token usage from the LangChain generations."""
+    aggregated = defaultdict(int)
+    for generation in lc_generations:
+        if token_usage := _parse_token_usage_from_generation(generation):
+            for key in token_usage:
+                aggregated[key] += token_usage[key]
+
+    return dict(aggregated) if aggregated else None
+
+
+def _parse_token_usage_from_generation(generation: Generation) -> Optional[dict[str, int]]:
+    message = getattr(generation, "message", None)
+    if not message:
+        return None
+
+    metadata = (
+        message.usage_metadata
+        or message.response_metadata.get("usage")
+        or message.response_metadata.get("token_usage")
+    )
+    return _parse_token_counts(metadata) if metadata else None
+
+
+def _parse_token_counts(usage_metadata: dict[str, Any]) -> dict[str, int]:
+    """Standardize token usage metadata keys to MLflow's token usage keys."""
+    usage = {}
+    for key, value in usage_metadata.items():
+        if usage_key := _TOKEN_USAGE_KEY_MAPPING.get(key):
+            usage[usage_key] = value
+
+    # If the total tokens are not present, calculate it from the input and output tokens
+    if usage and usage.get(TokenUsageKey.TOTAL_TOKENS) is None:
+        usage[TokenUsageKey.TOTAL_TOKENS] = usage.get(TokenUsageKey.INPUT_TOKENS, 0) + usage.get(
+            TokenUsageKey.OUTPUT_TOKENS, 0
+        )
+
+    return usage
---FILE---
@@ -720,6 +720,18 @@ service MlflowService {
     };
   }
 
+  rpc GetAssessment(GetAssessmentRequest) returns (GetAssessmentRequest.Response) {
+    option (rpc) = {
+      endpoints: [{
+        method: "GET",
+        path: "/mlflow/traces/{trace_id}/assessments/{assessment_id}"
+        since {major: 2, minor: 0},
+      }],
+      visibility: PUBLIC_UNDOCUMENTED,
+      rpc_doc_title: "Get Assessment",
+    };
+  }
+
   // Create an assessment associated with a trace.
   rpc createAssessment(CreateAssessment) returns (CreateAssessment.Response) {
     option (rpc) = {
@@ -1666,6 +1678,19 @@ message DeleteAssessment {
   message Response {}
 }
 
+message GetAssessmentRequest {
+  option (scalapb.message).extends = "com.databricks.rpc.RPC[$this.Response]";
+  // The ID of the trace the assessment belongs to.
+  optional string trace_id = 1 [(validate_required) = true];
+  // The ID of the assessment.
+  optional string assessment_id = 2 [(validate_required) = true];
+
+  message Response {
+    // The requested assessment.
+    optional assessments.Assessment assessment = 1;
+  }
+}
+
 
 // TraceInfo. Represents metadata of a trace.
 message TraceInfo {
---FILE---
@@ -45,6 +45,7 @@
     DeleteTraceTag,
     EndTrace,
     FinalizeLoggedModel,
+    GetAssessmentRequest,
     GetExperiment,
     GetExperimentByName,
     GetLoggedModel,
@@ -609,6 +610,23 @@ def delete_trace_tag(self, request_id: str, key: str):
             endpoint=get_set_trace_tag_endpoint(request_id, is_databricks=False),
         )
 
+    def get_assessment(self, trace_id: str, assessment_id: str) -> Assessment:
+        """
+        Get an assessment entity from the backend store.
+        """
+        is_databricks = self._is_databricks_tracking_uri()
+        req_body = message_to_json(
+            GetAssessmentRequest(trace_id=trace_id, assessment_id=assessment_id)
+        )
+        response_proto = self._call_endpoint(
+            GetAssessmentRequest,
+            req_body,
+            endpoint=get_single_assessment_endpoint(
+                trace_id, assessment_id, is_databricks=is_databricks
+            ),
+        )
+        return Assessment.from_proto(response_proto.assessment)
+
     def create_assessment(self, assessment: Assessment) -> Assessment:
         """
         Create an assessment entity in the backend store.
---FILE---
@@ -13,6 +13,25 @@
 from mlflow.utils.annotations import experimental
 
 
+@experimental
+def get_assessment(trace_id: str, assessment_id: str) -> Assessment:
+    """
+    .. important::
+
+        This API is currently only available for `Databricks Managed MLflow <https://www.databricks.com/product/managed-mlflow>`_.
+
+    Get an assessment entity from the backend store.
+
+    Args:
+        trace_id: The ID of the trace.
+        assessment_id: The ID of the assessment to get.
+
+    Returns:
+        :py:class:`~mlflow.entities.Assessment`: The Assessment object.
+    """
+    return TracingClient().get_assessment(trace_id, assessment_id)
+
+
 @experimental
 def log_assessment(trace_id: str, assessment: Assessment) -> Assessment:
     """
---FILE---
@@ -467,6 +467,25 @@ def delete_trace_tag(self, request_id, key):
         else:
             self.store.delete_trace_tag(request_id, key)
 
+    def get_assessment(self, trace_id: str, assessment_id: str) -> Assessment:
+        """
+        Get an assessment entity from the backend store.
+
+        Args:
+            trace_id: The ID of the trace.
+            assessment_id: The ID of the assessment to get.
+
+        Returns:
+            The Assessment object.
+        """
+        if not is_databricks_uri(self.tracking_uri):
+            raise MlflowException(
+                "This API is currently only available for Databricks Managed MLflow. This "
+                "will be available in the open-source version of MLflow in a future release."
+            )
+
+        return self.store.get_assessment(trace_id, assessment_id)
+
     def log_assessment(self, trace_id: str, assessment: Assessment) -> Assessment:
         if not is_databricks_uri(self.tracking_uri):
             raise MlflowException(
---FILE---
@@ -196,9 +196,20 @@ def aggregate_usage_from_spans(spans: list[LiveSpan]) -> Optional[dict[str, int]
     input_tokens, output_tokens, total_tokens = 0, 0, 0
     has_usage_data = False
 
+    span_id_to_spans = {span.span_id: span for span in spans}
     for span in spans:
         # Get usage attribute from span
         if usage := span.get_attribute(SpanAttributeKey.CHAT_USAGE):
+            # If the parent span is also LLM/Chat span and has the token usage data,
+            # it tracks the same usage data by multiple flavors e.g. LangChain ChatOpenAI
+            # and OpenAI tracing. We should avoid double counting the usage data.
+            if (
+                span.parent_id
+                and (parent_span := span_id_to_spans.get(span.parent_id))
+                and parent_span.get_attribute(SpanAttributeKey.CHAT_USAGE)
+            ):
+                continue
+
             input_tokens += usage.get(TokenUsageKey.INPUT_TOKENS, 0)
             output_tokens += usage.get(TokenUsageKey.OUTPUT_TOKENS, 0)
             total_tokens += usage.get(TokenUsageKey.TOTAL_TOKENS, 0)
---FILE---
@@ -11,10 +11,13 @@
     SystemMessage,
     ToolMessage,
 )
+from langchain_core.outputs.chat_generation import ChatGeneration
+from langchain_core.outputs.generation import Generation
 from packaging.version import Version
 
 from mlflow.langchain.utils.chat import (
     convert_lc_message_to_chat_message,
+    parse_token_usage,
     transform_request_json_for_chat_if_necessary,
     try_transform_response_iter_to_chat_format,
     try_transform_response_to_chat_format,
@@ -181,3 +184,51 @@ def test_transform_request_json_for_chat_if_necessary_conversion():
         assert transformed_request[0][1][0] == AIMessage(content="What would you like to ask?")
         assert transformed_request[0][2][0] == HumanMessage(content="Who owns MLflow?")
         assert transformed_request[1] is True
+
+
+@pytest.mark.parametrize(
+    ("generation", "expected"),
+    [
+        (ChatGeneration(message=AIMessage(content="foo", id="123")), None),
+        (
+            ChatGeneration(
+                message=AIMessage(
+                    content="foo",
+                    id="123",
+                    usage_metadata={"input_tokens": 5, "output_tokens": 10, "total_tokens": 15},
+                )
+            ),
+            {"input_tokens": 5, "output_tokens": 10, "total_tokens": 15},
+        ),
+        (
+            ChatGeneration(
+                message=AIMessageChunk(
+                    content="foo",
+                    id="123",
+                    usage_metadata={"input_tokens": 5, "output_tokens": 10, "total_tokens": 15},
+                )
+            ),
+            {"input_tokens": 5, "output_tokens": 10, "total_tokens": 15},
+        ),
+        (
+            ChatGeneration(
+                message=AIMessage(
+                    content="foo",
+                    id="123",
+                    response_metadata={
+                        "usage": {"prompt_tokens": 5, "completion_tokens": 10, "total_tokens": 15}
+                    },
+                )
+            ),
+            {"input_tokens": 5, "output_tokens": 10, "total_tokens": 15},
+        ),
+        # Legacy completion generation object
+        (Generation(text="foo"), None),
+    ],
+)
+@pytest.mark.skipif(
+    Version(langchain.__version__) < Version("0.2.0"),
+    reason="Old version of LangChain does not support usage metadata",
+)
+def test_parse_token_usage(generation, expected):
+    assert parse_token_usage([generation]) == expected
---FILE---
@@ -88,7 +88,12 @@ def create_openai_runnable(temperature=0.9):
         input_variables=["product"],
         template="What is {product}?",
     )
-    return prompt | ChatOpenAI(temperature=temperature) | StrOutputParser()
+    if _LC_COMMUNITY_INSTALLED:
+        # langchain-community ChatOpenAI does not support stream_usage
+        llm = ChatOpenAI(temperature=temperature)
+    else:
+        llm = ChatOpenAI(temperature=temperature, stream_usage=True)
+    return prompt | llm | StrOutputParser()
 
 
 @pytest.fixture
@@ -878,6 +883,46 @@ def _invoke():
         assert trace.data.spans[0].name == "RunnableSequence"
 
 
+@pytest.mark.asyncio
+@pytest.mark.skipif(
+    Version(langchain.__version__) < Version("0.2.0"),
+    reason="Old version of LangChain does not support usage metadata",
+)
+async def test_langchain_autolog_token_usage():
+    mlflow.langchain.autolog()
+
+    model = create_openai_runnable()
+
+    def _validate_token_counts(trace):
+        actual = trace.info.token_usage
+        assert actual == {"input_tokens": 9, "output_tokens": 12, "total_tokens": 21}
+
+    # Normal invoke
+    model.invoke({"product": "MLflow"})
+    trace = mlflow.get_trace(mlflow.get_last_active_trace_id())
+    _validate_token_counts(trace)
+
+    # Invoke with streaming
+    # ChatOpenAI in langchain-community does not support streaming token usage
+    if not _LC_COMMUNITY_INSTALLED:
+        list(model.stream({"product": "MLflow"}))
+        trace = mlflow.get_trace(mlflow.get_last_active_trace_id())
+        _validate_token_counts(trace)
+
+    # Async invoke
+    await model.ainvoke({"product": "MLflow"})
+    trace = mlflow.get_trace(mlflow.get_last_active_trace_id())
+    _validate_token_counts(trace)
+
+    # When both OpenAI and LangChain autologging is enabled,
+    # no duplicated token usage should be logged
+    mlflow.openai.autolog()
+
+    model.invoke({"product": "MLflow"})
+    trace = mlflow.get_trace(mlflow.get_last_active_trace_id())
+    _validate_token_counts(trace)
+
+
 @pytest.mark.parametrize("log_traces", [True, False, None])
 def test_langchain_tracer_injection_for_arbitrary_runnables(log_traces, async_logging_enabled):
     from langchain.schema.runnable import RouterRunnable, RunnableLambda
---FILE---
@@ -18,8 +18,12 @@ def __init__(self, *args, **kwargs):
                 AIMessage(
                     content="",
                     tool_calls=[ToolCall(name="get_weather", args={"city": "sf"}, id="123")],
+                    usage_metadata={"input_tokens": 5, "output_tokens": 10, "total_tokens": 15},
+                ),
+                AIMessage(
+                    content="The weather in San Francisco is always sunny!",
+                    usage_metadata={"input_tokens": 10, "output_tokens": 20, "total_tokens": 30},
                 ),
-                AIMessage(content="The weather in San Francisco is always sunny!"),
             ]
         )
 
---FILE---
@@ -3,7 +3,7 @@
 import mlflow
 from mlflow.entities.span import SpanType
 from mlflow.entities.span_status import SpanStatusCode
-from mlflow.tracing.constant import TraceMetadataKey
+from mlflow.tracing.constant import TokenUsageKey, TraceMetadataKey
 
 from tests.tracing.helper import get_traces
 
@@ -102,6 +102,14 @@ def test_langgraph_tracing_prebuilt():
     assert tool_span.outputs["status"] == "success"
     assert tool_span.status.status_code == SpanStatusCode.OK
 
+    # Validate token usage
+    token_usage = json.loads(traces[0].info.trace_metadata[TraceMetadataKey.TOKEN_USAGE])
+    assert token_usage == {
+        TokenUsageKey.INPUT_TOKENS: 15,
+        TokenUsageKey.OUTPUT_TOKENS: 30,
+        TokenUsageKey.TOTAL_TOKENS: 45,
+    }
+
 
 def test_langgraph_tracing_diy_graph():
     mlflow.langchain.autolog()
---FILE---
@@ -1258,6 +1258,55 @@ def test_update_assessment(updates, expected_request_json):
             assert isinstance(res, Assessment)
 
 
+def test_get_assessment():
+    creds = MlflowHostCreds("https://hello")
+    store = RestStore(lambda: creds)
+    response = mock.MagicMock()
+    response.status_code = 200
+    response.text = json.dumps(
+        {
+            "assessment": {
+                "assessment_id": "1234",
+                "assessment_name": "assessment_name",
+                "trace_id": "tr-1234",
+                "source": {
+                    "source_type": "LLM_JUDGE",
+                    "source_id": "gpt-4o-mini",
+                },
+                "create_time": "2025-02-20T05:47:23Z",
+                "last_update_time": "2025-02-25T01:23:45Z",
+                "feedback": {"value": "test value"},
+                "rationale": "rationale",
+                "metadata": {"model": "gpt-4o-mini"},
+                "error": None,
+                "span_id": None,
+            }
+        }
+    )
+
+    with mock.patch.object(store, "_is_databricks_tracking_uri", return_value=True):
+        with mock.patch("mlflow.utils.rest_utils.http_request", return_value=response) as mock_http:
+            res = store.get_assessment(trace_id="tr-1234", assessment_id="1234")
+
+        expected_request_json = {"assessment_id": "1234", "trace_id": "tr-1234"}
+        _verify_requests(
+            mock_http,
+            creds,
+            "traces/tr-1234/assessments/1234",
+            "GET",
+            json.dumps(expected_request_json),
+            use_v3=True,
+        )
+
+    assert isinstance(res, Feedback)
+    assert res.assessment_id == "1234"
+    assert res.name == "assessment_name"
+    assert res.trace_id == "tr-1234"
+    assert res.source.source_type == AssessmentSourceType.LLM_JUDGE
+    assert res.source.source_id == "gpt-4o-mini"
+    assert res.value == "test value"
+
+
 def test_delete_assessment():
     creds = MlflowHostCreds("https://hello")
     store = RestStore(lambda: creds)

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** The PR description focuses solely on creating a composite GitHub Action, but the code changes include substantial additional features like token usage tracking for LangChain/LangGraph, assessment API additions, and workflow improvements that are not mentioned in the description.

---

### Annotator 2

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** While the described composite action refactoring is present and correctly implemented, the PR contains significant unrelated changes including token usage parsing, assessment retrieval APIs, and documentation updates that should have been documented or split into separate PRs.

---

### Consensus (after discussion)

**Consensus Label:** partial

**Consensus Notes:** Both annotators agree the PR is partially aligned - the core described refactoring is accurately implemented, but substantial undocumented changes (token usage tracking, assessment APIs, workflow enhancements) create a mismatch between description and actual scope.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
