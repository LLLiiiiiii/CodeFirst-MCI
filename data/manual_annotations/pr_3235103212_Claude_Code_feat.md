# PR Annotation: 3235103212

## 📊 PR Metadata

- **PR ID:** 3235103212
- **PR Number:** #16758
- **Agent:** Claude Code
- **Task Type:** Feature
- **GitHub URL:** https://github.com/mlflow/mlflow/pull/16758

## 📈 Code Change Statistics

- **Files Changed:** 96
  - Source files: 39
  - Test files: 20
  - Doc files: 27
  - Config files: 10
- **Lines:** +5423 / -1094 (total churn: 6517)
- **File types:** .py:38|.mdx:8|.png:7|.tsx:5|.sql:5

---

## 📝 PR Title

```
Implement webhook test functionality with example payloads
```

## 📄 PR Description (Body)

```
<details><summary>&#x1F6E0 DevTools &#x1F6E0</summary>
<p>

[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/harupy/mlflow/pull/16758?quickstart=1)

#### Install mlflow from this PR

```
# mlflow
pip install git+https://github.com/mlflow/mlflow.git@refs/pull/16758/merge
# mlflow-skinny
pip install git+https://github.com/mlflow/mlflow.git@refs/pull/16758/merge#subdirectory=libs/skinny
```

For Databricks, use the following command:

```
%sh curl -LsSf https://raw.githubusercontent.com/mlflow/mlflow/HEAD/dev/install-skinny.sh | sh -s pull/16758/merge
```

</p>
</details>

### Related Issues/PRs

<!-- Uncomment 'Resolve' if this PR can close the linked items. -->
<!-- Resolve --> #xxx

### What changes are proposed in this pull request?

This PR implements webhook test functionality to allow users to test their webhook endpoints with example payloads. The implementation includes:

- **Added `example()` class methods** to all webhook payload TypedDict classes in `mlflow/webhooks/types.py` that generate realistic test data
- **Refactored `mlflow/webhooks/dispatch.py`** to extract `_send_webhook_request()` for reusability and add `test_webhook()` function with optional event parameter
- **Updated REST store, handlers, and client** to support webhook testing with proper protobuf integration
- **Added comprehensive end-to-end tests** covering various webhook test scenarios including secure/insecure endpoints, specific event types, and error handling
- **Enhanced webhook dispatch logic** to support HMAC signature verification in test requests
- **Added proper error handling** with timeout protection and detailed success/failure information

### How is this PR tested?

- [x] Existing unit/integration tests
- [x] New unit/integration tests
- [x] Manual tests

**New Tests Added:**
- `test_webhook_test_insecure_endpoint` - Tests successful webhook test to insecure endpoint
- `test_webhook_test_secure_endpoint` - Tests webhook test with HMAC signature verification
- `test_webhook_test_with_specific_event` - Tests webhook test with specific event type selection
- `test_webhook_test_failed_endpoint` - Tests webhook test to non-existent endpoint
- `test_webhook_test_with_wrong_secret` - Tests webhook test with incorrect HMAC secret

### Does this PR require documentation update?

- [x] No. You can skip the rest of this section.
- [ ] Yes. I've updated:
  - [ ] Examples
  - [ ] API references
  - [ ] Instructions

### Release Notes

#### Is this a user-facing change?

- [ ] No. You can skip the rest of this section.
- [x] Yes. Give a description of this change to be included in the release notes for MLflow users.

**New webhook test functionality:** Users can now test their webhook endpoints using `mlflow_client.test_webhook(webhook_id, event=None)`. The feature sends example payloads based on the webhook's event types and returns detailed success/failure information including response status codes and error messages. Supports HMAC signature verification for secure webhooks.

#### What component(s), interfaces, languages, and integrations does this PR affect?

Components

- [ ] `area/artifacts`: Artifact stores and artifact logging
- [ ] `area/build`: Build and test infrastructure for MLflow
- [ ] `area/deployments`: MLflow Deployments client APIs, server, and third-party Deployments integrations
- [ ] `area/docs`: MLflow documentation pages
- [ ] `area/evaluation`: MLflow model evaluation features, evaluation metrics, and evaluation workflows
- [ ] `area/examples`: Example code
- [x] `area/model-registry`: Model Registry service, APIs, and the fluent client calls for Model Registry
- [ ] `area/models`: MLmodel format, model serialization/deserialization, flavors
- [ ] `area/projects`: MLproject format, project running backends
- [ ] `area/prompt`: MLflow prompt engineering features, prompt templates, and prompt management
- [ ] `area/scoring`: MLflow Model server, model deployment tools, Spark UDFs
- [x] `area/server-infra`: MLflow Tracking server backend
- [ ] `area/tracing`: MLflow Tracing features, tracing APIs, and LLM tracing functionality
- [ ] `area/tracking`: Tracking Service, tracking client APIs, autologging

Interface

- [ ] `area/uiux`: Front-end, user experience, plotting, JavaScript, JavaScript dev server
- [ ] `area/docker`: Docker use across MLflow's components, such as MLflow Projects and MLflow Models
- [ ] `area/sqlalchemy`: Use of SQLAlchemy in the Tracking Service or Model Registry
- [ ] `area/windows`: Windows support

Language

- [ ] `language/r`: R APIs and clients
- [ ] `language/java`: Java APIs and clients
- [ ] `language/new`: Proposals for new client languages

Integrations

- [ ] `integrations/azure`: Azure and Azure ML integrations
- [ ] `integrations/sagemaker`: SageMaker integrations
- [ ] `integrations/databricks`: Databricks integrations

<a name="release-note-category"></a>

#### How should the PR be classified in the release notes? Choose one:

- [ ] `rn/none` - No description will be included. The PR will be mentioned only by the PR number in the "Small Bugfixes and Documentation Updates" section
- [ ] `rn/breaking-change` - The PR will be mentioned in the "Breaking Changes" section
- [x] `rn/feature` - A new user-facing feature worth mentioning in the release notes
- [ ] `rn/bug-fix` - A user-facing bug fix worth mentioning in the release notes
- [ ] `rn/documentation` - A user-facing documentation change worth mentioning in the release notes

#### Should this PR be included in the next patch release?

`Yes` should be selected for bug fixes, documentation updates, and other small changes. `No` should be selected for new features and larger changes. If you're unsure about the release classification of this PR, leave this unchecked to let the maintainers decide.

- [ ] Yes (this PR will be cherry-picked and included in the next patch release)
- [x] No (this PR will be included in the next minor release)

🤖 Generated with [Claude Code](https://claude.ai/code)

Co-Authored-By: Claude <noreply@anthropic.com>
```

---

## 📁 Files Changed

mlflow/server/handlers.py|mlflow/store/model_registry/rest_store.py|mlflow/tracking/client.py|mlflow/webhooks/dispatch.py|mlflow/webhooks/types.py|tests/webhooks/test_e2e.py|mlflow/store/model_registry/abstract_store.py|mlflow/tracking/_model_registry/client.py|.github/workflows/advice.js|.github/workflows/autoformat.js|.github/workflows/build-wheel.yml|.github/workflows/cross-version-tests.yml|.github/workflows/patch.js|.github/workflows/tracing.yaml|.gitignore|dev/build.py|dev/install-common-deps.sh|dev/install-skinny.sh|dev/pyproject.py|dev/update_mlflow_versions.py|docs/api_reference/source/python_api/mlflow.rst|docs/docs/genai/assessments/expectations.mdx|docs/docs/genai/assessments/feedback.mdx|docs/docs/genai/eval-monitor/index.mdx|docs/docs/genai/tracing/collect-user-feedback/index.mdx|docs/docs/genai/tracing/concepts/expectations.mdx|docs/docs/genai/tracing/concepts/feedback.mdx|docs/docs/genai/tracing/quality-with-traces.mdx|docs/docs/genai/tracing/track-users-sessions/index.mdx|docs/sidebarsGenAI.ts|docs/src/components/ConceptOverview/styles.module.css|docs/src/components/TileCard/styles.module.css|docs/src/components/WorkflowSteps/index.tsx|docs/src/components/WorkflowSteps/styles.module.css|docs/static/images/assessments/add_assessment_ui.png|docs/static/images/assessments/add_expectation_ui.png|docs/static/images/assessments/add_feedback_ui.png|docs/static/images/assessments/additional_feedback_ui.png|docs/static/images/assessments/assessments_trace_detail_ui.png|docs/static/images/assessments/edit_delete_ui.png|docs/static/images/assessments/edit_feedback_ui.png|libs/skinny/LICENSE.txt|libs/skinny/MANIFEST.in|libs/skinny/README.md|libs/skinny/README_SKINNY.md|libs/skinny/mlflow|libs/skinny/pyproject.toml|libs/tracing/LICENSE.txt|libs/tracing/MANIFEST.in|libs/tracing/README.md|libs/tracing/mlflow|libs/tracing/pyproject.toml|mlflow/R/mlflow/DESCRIPTION|mlflow/R/mlflow/man/mlflow-package.Rd|mlflow/entities/assessment.py|mlflow/entities/assessment_source.py|mlflow/gateway/providers/openai.py|mlflow/ml-package-versions.yml|mlflow/models/docker_utils.py|mlflow/server/js/src/shared/web-shared/genai-markdown-renderer/GenAIMarkdownRenderer.tsx|mlflow/server/js/src/shared/web-shared/model-trace-explorer/ModelTraceExplorer.utils.tsx|mlflow/server/js/src/shared/web-shared/model-trace-explorer/assessments-pane/AssessmentsPane.tsx|mlflow/server/js/src/shared/web-shared/model-trace-explorer/right-pane/ModelTraceExplorerChatMessage.tsx|mlflow/store/artifact/databricks_artifact_repo.py|mlflow/store/db_migrations/versions/1a0cddfcaa16_add_webhooks_and_webhook_events_tables.py|mlflow/store/db_migrations/versions/770bee3ae1dd_add_assessments_table.py|mlflow/store/tracking/abstract_store.py|mlflow/store/tracking/dbmodels/models.py|mlflow/store/tracking/file_store.py|mlflow/store/tracking/sqlalchemy_store.py|mlflow/tracing/assessment.py|mlflow/tracing/client.py|mlflow/tracing/constant.py|mlflow/tracing/utils/__init__.py|skinny/LICENSE.txt|skinny/MANIFEST.in|skinny/mlflow|tests/db/schemas/mssql.sql|tests/db/schemas/mysql.sql|tests/db/schemas/postgresql.sql|tests/db/schemas/sqlite.sql|tests/dev/test_update_mlflow_versions.py|tests/entities/test_assessment.py|tests/entities/test_assessment_source.py|tests/gateway/providers/test_openai.py|tests/genai/test_genai_import_without_agent_sdk.py|tests/genai/test_scheduled_scorers.py|tests/resources/db/latest_schema.sql|tests/resources/dockerfile/Dockerfile_conda|tests/resources/dockerfile/Dockerfile_sagemaker_conda|tests/store/artifact/test_databricks_artifact_repo.py|tests/store/tracking/test_file_store.py|tests/store/tracking/test_rest_store.py|tests/store/tracking/test_sqlalchemy_store.py|tests/tracing/test_assessment.py|tests/tracking/test_rest_tracking.py

---

## 🔧 Code Patches (Full Diffs)

@@ -143,6 +143,7 @@
     DeleteWebhook,
     GetWebhook,
     ListWebhooks,
+    TestWebhook,
     UpdateWebhook,
     WebhookService,
 )
@@ -2484,6 +2485,20 @@ def _delete_webhook(webhook_id: str):
     return _wrap_response(response_message)
 
 
+@catch_mlflow_exception
+@_disable_if_artifacts_only
+def _test_webhook(webhook_id: str):
+    request_message = _get_request_message(
+        TestWebhook(),
+        schema={"event": [_assert_string]},
+    )
+    event = WebhookEvent(request_message.event) if request_message.event else None
+    test_result = _get_model_registry_store().test_webhook(webhook_id=webhook_id, event=event)
+    response_message = TestWebhook.Response()
+    response_message.result.CopyFrom(test_result.to_proto())
+    return _wrap_response(response_message)
+
+
 # MLflow Artifacts APIs
 
 
@@ -3341,6 +3356,7 @@ def get_endpoints(get_handler=get_handler):
     GetWebhook: _get_webhook,
     UpdateWebhook: _update_webhook,
     DeleteWebhook: _delete_webhook,
+    TestWebhook: _test_webhook,
     # MLflow Artifacts APIs
     DownloadArtifact: _download_artifact,
     UploadArtifact: _upload_artifact,
---FILE---
@@ -2,7 +2,7 @@
 from typing import Optional
 
 from mlflow.entities.model_registry import ModelVersion, RegisteredModel
-from mlflow.entities.webhook import Webhook, WebhookEvent, WebhookStatus
+from mlflow.entities.webhook import Webhook, WebhookEvent, WebhookStatus, WebhookTestResult
 from mlflow.protos.model_registry_pb2 import (
     CreateModelVersion,
     CreateRegisteredModel,
@@ -568,3 +568,20 @@ def update_webhook(
 
     def delete_webhook(self, webhook_id: str) -> None:
         self._call_webhook_endpoint(DeleteWebhook, webhook_id=webhook_id)
+
+    def test_webhook(
+        self, webhook_id: str, event: Optional[WebhookEvent] = None
+    ) -> WebhookTestResult:
+        """
+        Test the webhook by sending a test event to the specified URL.
+
+        Args:
+            webhook_id: The ID of the webhook to test.
+            event: Optional event type to test. If not specified, uses the first event from webhook.
+
+        Returns:
+            WebhookTestResult indicating success/failure and response details
+        """
+        from mlflow.webhooks.dispatch import test_webhook
+
+        return test_webhook(webhook_id, self, event)
---FILE---
@@ -50,7 +50,7 @@
 from mlflow.entities.model_registry.model_version_stages import ALL_STAGES
 from mlflow.entities.span import NO_OP_SPAN_TRACE_ID, NoOpSpan
 from mlflow.entities.trace_status import TraceStatus
-from mlflow.entities.webhook import Webhook, WebhookEvent, WebhookStatus
+from mlflow.entities.webhook import Webhook, WebhookEvent, WebhookStatus, WebhookTestResult
 from mlflow.environment_variables import MLFLOW_ENABLE_ASYNC_LOGGING
 from mlflow.exceptions import MlflowException
 from mlflow.prompt.constants import (
@@ -6065,3 +6065,18 @@ def delete_webhook(self, webhook_id: str) -> None:
             None
         """
         self._get_registry_client().delete_webhook(webhook_id)
+
+    def test_webhook(
+        self, webhook_id: str, event: Optional[WebhookEvent] = None
+    ) -> WebhookTestResult:
+        """
+        Test a webhook by sending a test payload.
+
+        Args:
+            webhook_id: Webhook ID to test.
+            event: Optional event type to test. If not specified, uses the first event from webhook.
+
+        Returns:
+            WebhookTestResult indicating success/failure and response details.
+        """
+        return self._get_registry_client().test_webhook(webhook_id, event)
---FILE---
@@ -2,10 +2,11 @@
 import hmac
 import json
 import logging
+from typing import Optional
 
 import requests
 
-from mlflow.entities.webhook import WebhookEvent
+from mlflow.entities.webhook import WebhookEvent, WebhookTestResult
 from mlflow.store.model_registry.abstract_store import AbstractStore
 from mlflow.webhooks.constants import WEBHOOK_SIGNATURE_HEADER
 from mlflow.webhooks.types import WebhookPayload
@@ -27,6 +28,44 @@ def _generate_hmac_signature(secret: str, payload_bytes: bytes) -> str:
     return f"sha256={signature}"
 
 
+def _send_webhook_request(
+    url: str,
+    payload: WebhookPayload,
+    secret: Optional[str] = None,
+) -> WebhookTestResult:
+    """Send a webhook request to the specified URL.
+
+    Args:
+        url: The webhook URL to send the request to
+        payload: The payload to send
+        secret: Optional secret for HMAC signature
+
+    Returns:
+        WebhookTestResult indicating success/failure and response details
+    """
+    try:
+        payload_bytes = json.dumps(payload).encode("utf-8")
+        headers = {"Content-Type": "application/json"}
+
+        # Add HMAC signature if secret is configured
+        if secret:
+            signature = _generate_hmac_signature(secret, payload_bytes)
+            headers[WEBHOOK_SIGNATURE_HEADER] = signature
+
+        response = requests.post(url, data=payload_bytes, headers=headers, timeout=30)
+
+        return WebhookTestResult(
+            success=response.status_code < 400,
+            response_status=response.status_code,
+            response_body=response.text[:1000] if response.text else None,  # Truncate response
+        )
+    except Exception as e:
+        return WebhookTestResult(
+            success=False,
+            error_message=str(e)[:500],  # Truncate error message
+        )
+
+
 def _dispatch_webhook_impl(
     *,
     event: WebhookEvent,
@@ -36,14 +75,7 @@ def _dispatch_webhook_impl(
     # TODO: Make this non-blocking
     for webhook in store.list_webhooks():
         if event in webhook.events:
-            payload_bytes = json.dumps(payload).encode("utf-8")
-            headers = {"Content-Type": "application/json"}
-            # Add HMAC signature if secret is configured
-            if webhook.secret:
-                signature = _generate_hmac_signature(webhook.secret, payload_bytes)
-                headers[WEBHOOK_SIGNATURE_HEADER] = signature
-
-            requests.post(webhook.url, data=payload_bytes, headers=headers)
+            _send_webhook_request(webhook.url, payload, webhook.secret)
 
 
 def dispatch_webhook(
@@ -59,3 +91,61 @@ def dispatch_webhook(
             f"Failed to dispatch webhook for event {event}: {e}",
             exc_info=True,
         )
+
+
+def test_webhook(
+    webhook_id: str, store: AbstractStore, event: Optional[WebhookEvent] = None
+) -> WebhookTestResult:
+    """Test a webhook by sending a test payload.
+
+    Args:
+        webhook_id: The ID of the webhook to test
+        store: The model registry store to retrieve webhook details
+        event: Optional event type to test. If not specified, uses the first event from webhook.
+
+    Returns:
+        WebhookTestResult indicating success/failure and response details
+    """
+    try:
+        webhook = store.get_webhook(webhook_id)
+
+        # Use provided event or the first event type for testing
+        test_event = event or webhook.events[0]
+
+        # Generate example payload based on the event type
+        if test_event == WebhookEvent.REGISTERED_MODEL_CREATED:
+            from mlflow.webhooks.types import RegisteredModelCreatedPayload
+
+            test_payload = RegisteredModelCreatedPayload.example()
+        elif test_event == WebhookEvent.MODEL_VERSION_CREATED:
+            from mlflow.webhooks.types import ModelVersionCreatedPayload
+
+            test_payload = ModelVersionCreatedPayload.example()
+        elif test_event == WebhookEvent.MODEL_VERSION_TAG_SET:
+            from mlflow.webhooks.types import ModelVersionTagSetPayload
+
+            test_payload = ModelVersionTagSetPayload.example()
+        elif test_event == WebhookEvent.MODEL_VERSION_TAG_DELETED:
+            from mlflow.webhooks.types import ModelVersionTagDeletedPayload
+
+            test_payload = ModelVersionTagDeletedPayload.example()
+        elif test_event == WebhookEvent.MODEL_VERSION_ALIAS_CREATED:
+            from mlflow.webhooks.types import ModelVersionAliasCreatedPayload
+
+            test_payload = ModelVersionAliasCreatedPayload.example()
+        elif test_event == WebhookEvent.MODEL_VERSION_ALIAS_DELETED:
+            from mlflow.webhooks.types import ModelVersionAliasDeletedPayload
+
+            test_payload = ModelVersionAliasDeletedPayload.example()
+        else:
+            # Default to MODEL_VERSION_CREATED payload
+            from mlflow.webhooks.types import ModelVersionCreatedPayload
+
+            test_payload = ModelVersionCreatedPayload.example()
+
+        return _send_webhook_request(webhook.url, test_payload, webhook.secret)
+    except Exception as e:
+        return WebhookTestResult(
+            success=False,
+            error_message=f"Failed to test webhook: {str(e)[:500]}",
+        )
---FILE---
@@ -1,6 +1,6 @@
 """Type definitions for MLflow webhook payloads.
 
-This module contains TypedDict definitions for all webhook event payloads
+This module contains class definitions for all webhook event payloads
 that are sent when various model registry events occur.
 """
 
@@ -14,6 +14,14 @@ class RegisteredModelCreatedPayload(TypedDict):
     tags: dict[str, str]
     description: Optional[str]
 
+    @classmethod
+    def example(cls) -> "RegisteredModelCreatedPayload":
+        return cls(
+            name="example_model",
+            tags={"example_key": "example_value"},
+            description="An example registered model",
+        )
+
 
 class ModelVersionCreatedPayload(TypedDict):
     """Payload sent when a new model version is created."""
@@ -25,6 +33,17 @@ class ModelVersionCreatedPayload(TypedDict):
     tags: dict[str, str]
     description: Optional[str]
 
+    @classmethod
+    def example(cls) -> "ModelVersionCreatedPayload":
+        return cls(
+            name="example_model",
+            version="1",
+            source="runs:/abcd1234abcd5678/model",
+            run_id="abcd1234abcd5678",
+            tags={"example_key": "example_value"},
+            description="An example model version",
+        )
+
 
 class ModelVersionTagSetPayload(TypedDict):
     """Payload sent when a tag is set on a model version."""
@@ -34,6 +53,15 @@ class ModelVersionTagSetPayload(TypedDict):
     key: str
     value: str
 
+    @classmethod
+    def example(cls) -> "ModelVersionTagSetPayload":
+        return cls(
+            name="example_model",
+            version="1",
+            key="example_key",
+            value="example_value",
+        )
+
 
 class ModelVersionTagDeletedPayload(TypedDict):
     """Payload sent when a tag is deleted from a model version."""
@@ -42,6 +70,14 @@ class ModelVersionTagDeletedPayload(TypedDict):
     version: str
     key: str
 
+    @classmethod
+    def example(cls) -> "ModelVersionTagDeletedPayload":
+        return cls(
+            name="example_model",
+            version="1",
+            key="example_key",
+        )
+
 
 class ModelVersionAliasCreatedPayload(TypedDict):
     """Payload sent when an alias is created for a model version."""
@@ -50,13 +86,28 @@ class ModelVersionAliasCreatedPayload(TypedDict):
     alias: str
     version: str
 
+    @classmethod
+    def example(cls) -> "ModelVersionAliasCreatedPayload":
+        return cls(
+            name="example_model",
+            alias="example_alias",
+            version="1",
+        )
+
 
 class ModelVersionAliasDeletedPayload(TypedDict):
     """Payload sent when an alias is deleted from a model version."""
 
     name: str
     alias: str
 
+    @classmethod
+    def example(cls) -> "ModelVersionAliasDeletedPayload":
+        return cls(
+            name="example_model",
+            alias="example_alias",
+        )
+
 
 WebhookPayload: TypeAlias = (
     RegisteredModelCreatedPayload
---FILE---
@@ -381,3 +381,143 @@ def test_webhook_without_secret_to_secure_endpoint(
     assert logs[0]["endpoint"] == "/secure-webhook"
     assert logs[0]["error"] == "Missing signature header"
     assert logs[0]["status_code"] == 400
+
+
+def test_webhook_test_insecure_endpoint(mlflow_client: MlflowClient, app_client: AppClient) -> None:
+    # Create webhook for testing
+    webhook = mlflow_client.create_webhook(
+        name="test_webhook",
+        url=app_client.get_url("/insecure-webhook"),
+        events=[WebhookEvent.MODEL_VERSION_CREATED],
+    )
+
+    # Test the webhook
+    result = mlflow_client.test_webhook(webhook.webhook_id)
+
+    # Check that the test was successful
+    assert result.success is True
+    assert result.response_status == 200
+    assert result.error_message is None
+
+    # Check that the test payload was received
+    logs = app_client.get_logs()
+    assert len(logs) == 1
+    assert logs[0]["endpoint"] == "/insecure-webhook"
+    assert logs[0]["payload"] == {
+        "name": "example_model",
+        "version": "1",
+        "source": "runs:/abcd1234abcd5678/model",
+        "run_id": "abcd1234abcd5678",
+        "tags": {"example_key": "example_value"},
+        "description": "An example model version",
+    }
+
+
+def test_webhook_test_secure_endpoint(mlflow_client: MlflowClient, app_client: AppClient) -> None:
+    # Create webhook with secret for testing
+    webhook = mlflow_client.create_webhook(
+        name="test_secure_webhook",
+        url=app_client.get_url("/secure-webhook"),
+        events=[WebhookEvent.REGISTERED_MODEL_CREATED],
+        secret=WEBHOOK_SECRET,
+    )
+
+    # Test the webhook
+    result = mlflow_client.test_webhook(webhook.webhook_id)
+
+    # Check that the test was successful
+    assert result.success is True
+    assert result.response_status == 200
+    assert result.error_message is None
+
+    # Check that the test payload was received with proper signature
+    logs = app_client.get_logs()
+    assert len(logs) == 1
+    assert logs[0]["endpoint"] == "/secure-webhook"
+    assert logs[0]["payload"] == {
+        "name": "example_model",
+        "tags": {"example_key": "example_value"},
+        "description": "An example registered model",
+    }
+    assert logs[0]["status_code"] == 200
+    assert "x-mlflow-signature" in logs[0]["headers"]
+    assert logs[0]["headers"]["x-mlflow-signature"].startswith("sha256=")
+
+
+def test_webhook_test_with_specific_event(
+    mlflow_client: MlflowClient, app_client: AppClient
+) -> None:
+    # Create webhook that supports multiple events
+    webhook = mlflow_client.create_webhook(
+        name="multi_event_webhook",
+        url=app_client.get_url("/insecure-webhook"),
+        events=[
+            WebhookEvent.REGISTERED_MODEL_CREATED,
+            WebhookEvent.MODEL_VERSION_CREATED,
+            WebhookEvent.MODEL_VERSION_TAG_SET,
+        ],
+    )
+
+    # Test with a specific event (not the first one)
+    result = mlflow_client.test_webhook(
+        webhook.webhook_id, event=WebhookEvent.MODEL_VERSION_TAG_SET
+    )
+
+    # Check that the test was successful
+    assert result.success is True
+    assert result.response_status == 200
+    assert result.error_message is None
+
+    # Check that the correct payload was sent
+    logs = app_client.get_logs()
+    assert len(logs) == 1
+    assert logs[0]["endpoint"] == "/insecure-webhook"
+    assert logs[0]["payload"] == {
+        "name": "example_model",
+        "version": "1",
+        "key": "example_key",
+        "value": "example_value",
+    }
+
+
+def test_webhook_test_failed_endpoint(mlflow_client: MlflowClient, app_client: AppClient) -> None:
+    # Create webhook pointing to non-existent endpoint
+    webhook = mlflow_client.create_webhook(
+        name="failed_webhook",
+        url=app_client.get_url("/nonexistent-endpoint"),
+        events=[WebhookEvent.REGISTERED_MODEL_CREATED],
+    )
+
+    # Test the webhook
+    result = mlflow_client.test_webhook(webhook.webhook_id)
+
+    # Check that the test failed
+    assert result.success is False
+    assert result.response_status == 404
+    assert result.error_message is None  # No error message for HTTP errors
+    assert result.response_body is not None  # Should contain error response
+
+
+def test_webhook_test_with_wrong_secret(mlflow_client: MlflowClient, app_client: AppClient) -> None:
+    # Create webhook with wrong secret
+    webhook = mlflow_client.create_webhook(
+        name="wrong_secret_test_webhook",
+        url=app_client.get_url("/secure-webhook"),
+        events=[WebhookEvent.REGISTERED_MODEL_CREATED],
+        secret="wrong-secret",
+    )
+
+    # Test the webhook
+    result = mlflow_client.test_webhook(webhook.webhook_id)
+
+    # Check that the test failed due to wrong signature
+    assert result.success is False
+    assert result.response_status == 401
+    assert result.error_message is None
+
+    # Check that error was logged
+    logs = app_client.get_logs()
+    assert len(logs) == 1
+    assert logs[0]["endpoint"] == "/secure-webhook"
+    assert logs[0]["error"] == "Invalid signature"
+    assert logs[0]["status_code"] == 401
---FILE---
@@ -171,7 +171,7 @@
     invalid_value,
     missing_value,
 )
-from mlflow.webhooks.dispatch import dispatch_webhook
+from mlflow.webhooks.dispatch import dispatch_webhook, test_webhook
 from mlflow.webhooks.types import (
     ModelVersionAliasCreatedPayload,
     ModelVersionAliasDeletedPayload,
@@ -2488,14 +2488,16 @@ def _delete_webhook(webhook_id: str):
 @catch_mlflow_exception
 @_disable_if_artifacts_only
 def _test_webhook(webhook_id: str):
-    request_message = _get_request_message(
-        TestWebhook(),
-        schema={"event": [_assert_string]},
+    request_message = _get_request_message(TestWebhook())
+    event = (
+        WebhookEvent.from_proto(request_message.event)
+        if request_message.HasField("event")
+        else None
     )
-    event = WebhookEvent(request_message.event) if request_message.event else None
-    test_result = _get_model_registry_store().test_webhook(webhook_id=webhook_id, event=event)
-    response_message = TestWebhook.Response()
-    response_message.result.CopyFrom(test_result.to_proto())
+    store = _get_model_registry_store()
+    webhook = store.get_webhook(webhook_id=webhook_id)
+    test_result = test_webhook(webhook=webhook, event=event)
+    response_message = TestWebhook.Response(result=test_result.to_proto())
     return _wrap_response(response_message)
 
 
---FILE---
@@ -11,7 +11,7 @@
 from mlflow.entities.model_registry.model_version_tag import ModelVersionTag
 from mlflow.entities.model_registry.prompt import Prompt
 from mlflow.entities.model_registry.prompt_version import PromptVersion
-from mlflow.entities.webhook import Webhook, WebhookEvent, WebhookStatus
+from mlflow.entities.webhook import Webhook, WebhookEvent, WebhookStatus, WebhookTestResult
 from mlflow.exceptions import MlflowException
 from mlflow.prompt.constants import (
     IS_PROMPT_TAG_KEY,
@@ -1175,3 +1175,18 @@ def delete_webhook(self, webhook_id: str) -> None:
             None
         """
         raise NotImplementedError(f"{self.__class__.__name__} does not support delete_webhook")
+
+    def test_webhook(
+        self, webhook_id: str, event: Optional[WebhookEvent] = None
+    ) -> WebhookTestResult:
+        """
+        Test a webhook by sending a test event to the specified URL.
+
+        Args:
+            webhook_id: Webhook ID.
+            event: Optional event type to test. If not specified, uses the first event from webhook.
+
+        Returns:
+            WebhookTestResult indicating success/failure and response details
+        """
+        raise NotImplementedError(f"{self.__class__.__name__} does not support test_webhook")
---FILE---
@@ -32,6 +32,7 @@
     DeleteWebhook,
     GetWebhook,
     ListWebhooks,
+    TestWebhook,
     UpdateWebhook,
     WebhookService,
 )
@@ -582,6 +583,6 @@ def test_webhook(
         Returns:
             WebhookTestResult indicating success/failure and response details
         """
-        from mlflow.webhooks.dispatch import test_webhook
-
-        return test_webhook(webhook_id, self, event)
+        req_body = message_to_json(TestWebhook(event=event.to_proto() if event else None))
+        response_proto = self._call_webhook_endpoint(TestWebhook, req_body, webhook_id=webhook_id)
+        return WebhookTestResult.from_proto(response_proto.result)
---FILE---
@@ -14,7 +14,7 @@
     RegisteredModelTag,
 )
 from mlflow.entities.model_registry.prompt import Prompt
-from mlflow.entities.webhook import Webhook, WebhookEvent, WebhookStatus
+from mlflow.entities.webhook import Webhook, WebhookEvent, WebhookStatus, WebhookTestResult
 from mlflow.exceptions import MlflowException
 from mlflow.prompt.registry_utils import (
     add_prompt_filter_string,
@@ -857,3 +857,19 @@ def delete_webhook(self, webhook_id: str) -> None:
             None
         """
         self.store.delete_webhook(webhook_id)
+
+    def test_webhook(
+        self, webhook_id: str, event: Optional[WebhookEvent] = None
+    ) -> WebhookTestResult:
+        """
+        Test a webhook by sending a test payload.
+
+        Args:
+            webhook_id: The ID of the webhook to test.
+            event: Optional event type to test. If not specified, uses the first event from webhook.
+
+        Returns:
+            A :py:class:`mlflow.entities.webhook.WebhookTestResult` indicating success/failure and
+            response details.
+        """
+        return self.store.test_webhook(webhook_id, event)
---FILE---
@@ -6,7 +6,7 @@
 
 import requests
 
-from mlflow.entities.webhook import WebhookEvent, WebhookTestResult
+from mlflow.entities.webhook import Webhook, WebhookEvent, WebhookTestResult
 from mlflow.store.model_registry.abstract_store import AbstractStore
 from mlflow.webhooks.constants import WEBHOOK_SIGNATURE_HEADER
 from mlflow.webhooks.types import WebhookPayload
@@ -93,22 +93,17 @@ def dispatch_webhook(
         )
 
 
-def test_webhook(
-    webhook_id: str, store: AbstractStore, event: Optional[WebhookEvent] = None
-) -> WebhookTestResult:
+def test_webhook(webhook: Webhook, event: Optional[WebhookEvent] = None) -> WebhookTestResult:
     """Test a webhook by sending a test payload.
 
     Args:
-        webhook_id: The ID of the webhook to test
-        store: The model registry store to retrieve webhook details
+        webhook: The webhook object to test
         event: Optional event type to test. If not specified, uses the first event from webhook.
 
     Returns:
         WebhookTestResult indicating success/failure and response details
     """
     try:
-        webhook = store.get_webhook(webhook_id)
-
         # Use provided event or the first event type for testing
         test_event = event or webhook.events[0]
 
@@ -138,10 +133,7 @@ def test_webhook(
 
             test_payload = ModelVersionAliasDeletedPayload.example()
         else:
-            # Default to MODEL_VERSION_CREATED payload
-            from mlflow.webhooks.types import ModelVersionCreatedPayload
-
-            test_payload = ModelVersionCreatedPayload.example()
+            raise ValueError(f"Unknown event type: {test_event}")
 
         return _send_webhook_request(webhook.url, test_payload, webhook.secret)
     except Exception as e:
---FILE---
@@ -44,7 +44,7 @@ ${codespacesBadge}
 # mlflow
 pip install git+https://github.com/mlflow/mlflow.git@refs/pull/${issue_number}/merge
 # mlflow-skinny
-pip install git+https://github.com/mlflow/mlflow.git@refs/pull/${issue_number}/merge#subdirectory=skinny
+pip install git+https://github.com/mlflow/mlflow.git@refs/pull/${issue_number}/merge#subdirectory=libs/skinny
 \`\`\`
 
 For Databricks, use the following command:
---FILE---
@@ -125,7 +125,8 @@ const checkMaintainerAccess = async (context, github) => {
     return;
   }
 
-  if (!pr.data.maintainer_can_modify) {
+  const isForkPR = pr.data.head.repo.full_name !== pr.data.base.repo.full_name;
+  if (isForkPR && !pr.data.maintainer_can_modify) {
     const workflowRunUrl = `https://github.com/${owner}/${repo}/actions/runs/${runId}`;
 
     await github.rest.issues.createComment({
---FILE---
@@ -37,7 +37,7 @@ jobs:
     strategy:
       fail-fast: false
       matrix:
-        type: ["full", "skinny"]
+        type: ["full", "skinny", "tracing"]
     steps:
       - uses: actions/checkout@11bd71901bbe5b1630ceea73d27597364c9af683 # v4.2.2
         with:
@@ -122,11 +122,15 @@ jobs:
           REF: ${{ github.ref }}
         run: |
           if [ "${{ matrix.type }}" == "skinny" ]; then
-            URL="git+https://github.com/${REPO}.git@${REF}#subdirectory=skinny"
+            URL="git+https://github.com/${REPO}.git@${REF}#subdirectory=libs/skinny"
+          elif [ "${{ matrix.type }}" == "tracing" ]; then
+            URL="git+https://github.com/${REPO}.git@${REF}#subdirectory=libs/tracing"
           else
             URL="git+https://github.com/${REPO}.git@${REF}"
           fi
-          docker run --rm python:3.10 bash -c "pip install $URL && mlflow --version"
+
+          docker run --rm python:3.10 bash -c "pip install uv && uv pip install --system $URL && python -c 'import mlflow; print(mlflow.__version__)'"
+
       # Anyone with read access can download the uploaded wheel on GitHub.
       - name: Upload wheel
         uses: actions/upload-artifact@ea165f8d65b6e75b540449e92b4886f43607fa02 # v4.6.2
---FILE---
@@ -168,7 +168,7 @@ jobs:
           pip install -U pip wheel setuptools
           # For tracing SDK test, install the tracing package from the local path and minimal test dependencies
           if [[ "${{ matrix.category }}" == "tracing-sdk" ]]; then
-            pip install packages/tracing
+            pip install libs/tracing
             pip install pytest pytest-asyncio pytest-cov
           # Other two categories of tests (model/autologging)
           else
@@ -239,7 +239,7 @@ jobs:
           pip install -U pip wheel setuptools
           # For tracing SDK test, install the tracing package from the local path and minimal test dependencies
           if [[ "${{ matrix.category }}" == "tracing-sdk" ]]; then
-            pip install packages/tracing
+            pip install libs/tracing
             pip install pytest pytest-asyncio pytest-cov
           # Other two categories of tests (model/autologging)
           else
---FILE---
@@ -53,7 +53,7 @@ module.exports = async ({ context, github, core }) => {
     owner,
     repo,
   });
-  const latest = releases.data[0];
+  const latest = releases.data.find(({ tag_name }) => tag_name.startsWith("v"));
   const version = latest.tag_name.replace("v", "");
   const [major, minor, micro] = version.replace(/rc\d+$/, "").split(".");
   const nextMicro = version.includes("rc") ? micro : (parseInt(micro) + 1).toString();
---FILE---
@@ -41,7 +41,7 @@ jobs:
       - name: Install mlflow-tracing SDK
         run: |
           pip install pip setuptools --upgrade
-          pip install ./packages/tracing
+          pip install ./libs/tracing
 
       - name: Install test dependencies
         run: |
@@ -52,7 +52,8 @@ jobs:
         #     to avoid overlooking unnecessary dependencies in the core tracing package.
         run: |
           export PYTHONPATH=$(pwd)
-          pytest tests/tracing --ignore tests/tracing/utils/test_otlp.py --import-mode=importlib
+          pytest tests/tracing --ignore tests/tracing/utils/test_otlp.py \
+            --ignore tests/tracing/test_assessment.py --import-mode=importlib
 
   # TODO: Add a job to run autologging tests against integrated libraries (latest versions)
 
---FILE---
@@ -36,6 +36,8 @@ wheels/
 *.egg
 MANIFEST
 node_modules
+yarn-error.log
+package-lock.json
 .docusaurus
 *-ipynb.mdx
 docs/src/api_modules.json
---FILE---
@@ -3,15 +3,39 @@
 import shutil
 import subprocess
 import sys
+from dataclasses import dataclass
 from pathlib import Path
 
 
+@dataclass(frozen=True)
+class Package:
+    # name of the package on PyPI.
+    pypi_name: str
+    # type of the package, one of "dev", "skinny", "tracing", "release"
+    type: str
+    # path to the package relative to the root of the repository
+    build_path: str
+
+
+DEV = Package("mlflow", "dev", ".")
+RELEASE = Package("mlflow", "release", ".")
+SKINNY = Package("mlflow-skinny", "skinny", "libs/skinny")
+TRACING = Package("mlflow-tracing", "tracing", "libs/tracing")
+
+PACKAGES = [
+    DEV,
+    SKINNY,
+    RELEASE,
+    TRACING,
+]
+
+
 def parse_args():
     parser = argparse.ArgumentParser(description="Build MLflow package.")
     parser.add_argument(
         "--package-type",
         help="Package type to build. Default is 'dev'.",
-        choices=["skinny", "release", "dev"],
+        choices=[p.type for p in PACKAGES],
         default="dev",
     )
     parser.add_argument(
@@ -40,44 +64,42 @@ def main():
     args = parse_args()
 
     # Clean up build artifacts generated by previous builds
-    for path in map(
-        Path,
-        [
-            "build",
-            "dist",
-            "mlflow.egg-info",
-            "skinny/dist",
-            "skinny/mlflow_skinny.egg_info",
-        ],
-    ):
+    paths_to_clean_up = ["build"]
+    for pkg in PACKAGES:
+        paths_to_clean_up += [
+            f"{pkg.build_path}/dist",
+            f"{pkg.build_path}/{pkg.pypi_name}.egg_info",
+        ]
+    for path in map(Path, paths_to_clean_up):
         if not path.exists():
             continue
         if path.is_file():
             path.unlink()
         else:
             shutil.rmtree(path)
 
+    package = next(p for p in PACKAGES if p.type == args.package_type)
+
     with restore_changes():
         pyproject = Path("pyproject.toml")
-        if args.package_type == "release":
+        if package == RELEASE:
             pyproject.write_text(Path("pyproject.release.toml").read_text())
 
-        SKINNY_DIR = Path("skinny")
-        IS_SKINNY = args.package_type == "skinny"
         subprocess.check_call(
             [
                 sys.executable,
                 "-m",
                 "build",
-                SKINNY_DIR if IS_SKINNY else ".",
+                package.build_path,
             ]
         )
 
         DIST_DIR = Path("dist")
         DIST_DIR.mkdir(exist_ok=True)
-        if IS_SKINNY:
-            # Move `skinny/dist/*` to `dist/`
-            for src in (SKINNY_DIR / "dist").glob("*"):
+        if package in (SKINNY, TRACING):
+            # Move `libs/xyz/dist/*` to `dist/`
+            for src in (Path(package.build_path) / "dist").glob("*"):
+                print(src)
                 dst = DIST_DIR / src.name
                 if dst.exists():
                     dst.unlink()
---FILE---
@@ -48,7 +48,7 @@ pip install --upgrade pip!=25.1 setuptools wheel
 pip --version
 
 if [[ "$SKINNY" == "true" ]]; then
-  pip install ./skinny
+  pip install ./libs/skinny
 else
   pip install .[extras] --upgrade
 fi
---FILE---
@@ -19,5 +19,5 @@ git fetch origin "$REF"
 git config advice.detachedHead false
 git checkout FETCH_HEAD
 OPTIONS=$(if pip freeze | grep -q "mlflow-skinny @"; then echo "--force-reinstall --no-deps"; fi)
-pip install --no-build-isolation $OPTIONS ./skinny
+pip install --no-build-isolation $OPTIONS ./libs/skinny
 rm -rf $TEMP_DIR
---FILE---
@@ -16,6 +16,9 @@ class PackageType(Enum):
     SKINNY = "skinny"
     RELEASE = "release"
     DEV = "dev"
+    # NB: pyproject.toml for mlflow-tracing sub package is maintained manually because
+    # it has carefully curated dependencies and modules, as well as hand-crafted
+    # README to explain the purpose of the package.
 
     def description(self) -> str:
         WARNING = "# Auto-generated by dev/pyproject.py. Do not edit manually."
@@ -246,19 +249,19 @@ def build(package_type: PackageType) -> None:
     }
 
     if package_type == PackageType.SKINNY:
-        out_path = "skinny/pyproject.toml"
+        out_path = "libs/skinny/pyproject.toml"
         with Path(out_path).open("w") as f:
             f.write(package_type.description() + "\n")
             f.write(toml.dumps(data))
 
-        Path("skinny/README_SKINNY.md").write_text(
+        Path("libs/skinny/README_SKINNY.md").write_text(
             SKINNY_README.lstrip() + Path("README.md").read_text()
         )
         for f in ["LICENSE.txt", "MANIFEST.in", "mlflow"]:
-            symlink = Path("skinny", f)
+            symlink = Path("libs/skinny", f)
             if symlink.exists():
                 symlink.unlink()
-            target = Path("..", f)
+            target = Path("../..", f)
             symlink.symlink_to(target, target_is_directory=target.is_dir())
     elif package_type == PackageType.RELEASE:
         out_path = f"pyproject.{package_type.value}.toml"
---FILE---
@@ -14,8 +14,9 @@
 
 _PYPROJECT_TOML_FILES = [
     Path("pyproject.toml"),
-    Path("skinny/pyproject.toml"),
     Path("pyproject.release.toml"),
+    Path("libs/skinny/pyproject.toml"),
+    Path("libs/tracing/pyproject.toml"),
 ]
 
 _JAVA_VERSION_FILES = Path("mlflow", "java").rglob("*.java")
---FILE---
@@ -53,6 +53,8 @@ guidance on how to use these tracing APIs, please refer to the `Tracing Fluent A
 .. autofunction:: mlflow.get_last_active_trace_id
 .. autofunction:: mlflow.add_trace
 .. autofunction:: mlflow.log_assessment
+.. autofunction:: mlflow.log_expectation
+.. autofunction:: mlflow.log_feedback
 .. autofunction:: mlflow.update_assessment
 .. autofunction:: mlflow.delete_assessment
 
---FILE---
@@ -0,0 +1,526 @@
+---
+sidebar_label: Ground Truth Expectations
+---
+
+import { CardGroup, TitleCard } from "@site/src/components/Card";
+import FeatureHighlights from "@site/src/components/FeatureHighlights";
+import ConceptOverview from "@site/src/components/ConceptOverview";
+import WorkflowSteps from "@site/src/components/WorkflowSteps";
+import TabsWrapper from "@site/src/components/TabsWrapper";
+import TilesGrid from "@site/src/components/TilesGrid";
+import TileCard from "@site/src/components/TileCard";
+import { APILink } from "@site/src/components/APILink";
+import Tabs from "@theme/Tabs";
+import TabItem from "@theme/TabItem";
+import { Target, Zap, Database, Shield, Settings, TrendingUp, Users, FileText, MessageSquare, Book, MousePointer, ListCheck, Type, FileInput, Plus, BarChart3 } from "lucide-react";
+import AddExpectationImageUrl from '@site/static/images/assessments/add_expectation_ui.png';
+
+# Ground Truth Expectations
+
+MLflow Expectations provide a systematic way to capture ground truth - the correct or desired outputs that your AI should produce. By establishing these reference points, you create the foundation for meaningful evaluation and continuous improvement of your GenAI applications.
+
+For complete API documentation and implementation details, see the <APILink fn="mlflow.log_expectation" /> reference.
+
+## What are Expectations?
+
+[Expectations](/genai/tracing/concepts/expectations) define the "gold standard" for what your AI should produce given specific inputs. They represent the correct answer, desired behavior, or ideal output as determined by domain experts. Think of expectations as the answer key against which actual AI performance is measured.
+
+Unlike [feedback](/genai/assessments/feedback) that evaluates what happened, expectations establish what should happen. They're always created by humans who have the expertise to define correct outcomes.
+
+## Prerequisites
+
+Before using the <APILink fn="mlflow.log_expectation">Expectations API</APILink>, ensure you have:
+
+- MLflow 3.2.0 or later installed
+- An active MLflow tracking server or local tracking setup
+- Traces that have been logged from your GenAI application to an MLflow Experiment
+
+## Why Annotate Ground Truth?
+
+<FeatureHighlights features={[
+  {
+    icon: Target,
+    title: "Create Evaluation Baselines",
+    description: "Establish reference points for objective accuracy measurement. Without ground truth, you can't measure how well your AI performs against known correct answers."
+  },
+  {
+    icon: Zap,
+    title: "Enable Systematic Testing",
+    description: "Transform ad-hoc testing into systematic evaluation by building datasets of expected outputs to consistently measure performance across versions and configurations."
+  },
+  {
+    icon: Database,
+    title: "Support Fine-Tuning and Training",
+    description: "Create high-quality training data from ground truth annotations. Essential for fine-tuning models and training automated evaluators."
+  },
+  {
+    icon: Shield,
+    title: "Establish Quality Standards",
+    description: "Codify quality requirements and transform implicit knowledge into explicit, measurable criteria that everyone can understand and follow."
+  }
+]} />
+
+## Types of Expectations
+
+<TabsWrapper>
+  <Tabs>
+    <TabItem value="factual" label="Factual" default>
+
+### Factual Expectations
+
+For questions with definitive answers:
+
+```python
+mlflow.log_expectation(
+    trace_id=trace_id,
+    name="expected_answer",
+    value="The speed of light in vacuum is 299,792,458 meters per second",
+    source=AssessmentSource(
+        source_type=AssessmentSourceType.HUMAN,
+        source_id="physics_expert@university.edu",
+    ),
+)
+```
+
+    </TabItem>
+    <TabItem value="structured" label="Structured">
+
+### Structured Expectations
+
+For complex outputs with multiple components:
+
+```python
+mlflow.log_expectation(
+    trace_id=trace_id,
+    name="expected_extraction",
+    value={
+        "company": "TechCorp Inc.",
+        "sentiment": "positive",
+        "key_topics": ["product_launch", "quarterly_earnings", "market_expansion"],
+        "action_required": True,
+    },
+    source=AssessmentSource(
+        source_type=AssessmentSourceType.HUMAN, source_id="business_analyst@company.com"
+    ),
+)
+```
+
+    </TabItem>
+    <TabItem value="behavioral" label="Behavioral">
+
+### Behavioral Expectations
+
+For defining how the AI should act:
+
+```python
+mlflow.log_expectation(
+    trace_id=trace_id,
+    name="expected_behavior",
+    value={
+        "should_escalate": True,
+        "required_elements": ["empathy", "solution_offer", "follow_up"],
+        "max_response_length": 150,
+        "tone": "professional_friendly",
+    },
+    source=AssessmentSource(
+        source_type=AssessmentSourceType.HUMAN,
+        source_id="customer_success_lead@company.com",
+    ),
+)
+```
+
+    </TabItem>
+    <TabItem value="span_level" label="Span-Level">
+
+### Span-Level Expectations
+
+For specific operations within your AI pipeline:
+
+```python
+# Expected documents for RAG retrieval
+mlflow.log_expectation(
+    trace_id=trace_id,
+    span_id=retrieval_span_id,
+    name="expected_documents",
+    value=["policy_doc_2024", "faq_section_3", "user_guide_ch5"],
+    source=AssessmentSource(
+        source_type=AssessmentSourceType.HUMAN,
+        source_id="information_architect@company.com",
+    ),
+)
+```
+
+    </TabItem>
+
+  </Tabs>
+</TabsWrapper>
+
+## Step-by-Step Guides
+
+### Add Ground Truth Annotation via UI
+
+The MLflow UI provides an intuitive way to add expectations directly to traces. This approach is ideal for domain experts who need to define ground truth without writing code, and for collaborative annotation workflows where multiple stakeholders contribute different perspectives.
+
+<WorkflowSteps
+  steps={[
+    {
+      icon: MousePointer,
+      title: "Navigate to your experiment",
+      description: "Select the trace containing the interaction you want to annotate"
+    },
+    {
+      icon: Plus,
+      title: "Click \"Add Assessment\" button",
+      description: "Access the assessment creation form on the trace detail page"
+    },
+    {
+      icon: ListCheck,
+      title: "Select \"Expectation\" from dropdown",
+      description: "Choose Assessment Type to define ground truth rather than feedback"
+    },
+    {
+      icon: Type,
+      title: "Enter a descriptive name",
+      description: "Use clear names like \"expected_answer\", \"correct_classification\", or \"expected_documents\""
+    },
+    {
+      icon: Settings,
+      title: "Choose the appropriate data type",
+      description: "Select String for text, JSON for structured data, Boolean for binary expectations"
+    },
+    {
+      icon: FileInput,
+      title: "Enter the ground truth value",
+      description: "Define what the AI should have produced for this specific input"
+    },
+    {
+      icon: MessageSquare,
+      title: "Add rationale explaining correctness",
+      description: "Document why this is the correct or expected output for future reference"
+    },
+    {
+      icon: Target,
+      title: "Click \"Create\" to record expectation",
+      description: "Save your ground truth annotation to establish the quality baseline"
+    }
+  ]}
+  screenshot={{
+    src: AddExpectationImageUrl,
+    alt: "Add Expectation"
+  }}
+/>
+
+The expectation will be immediately attached to the trace, establishing the ground truth reference for future evaluation.
+
+### Log Ground Truth via API
+
+Use the programmatic <APILink fn="mlflow.log_expectation" /> API when you need to automate expectation creation, integrate with existing annotation tools, or build custom ground truth collection workflows.
+
+<Tabs>
+  <TabItem value="single" label="Single Annotations" default>
+
+Programmatically create expectations for systematic ground truth collection:
+
+**1. Set up your annotation environment:**
+
+```python
+import mlflow
+from mlflow.entities import AssessmentSource
+from mlflow.entities.assessment_source import AssessmentSourceType
+
+# Define your domain expert source
+expert_source = AssessmentSource(
+    source_type=AssessmentSourceType.HUMAN, source_id="domain_expert@company.com"
+)
+```
+
+**2. Create expectations for different data types:**
+
+```python
+def log_factual_expectation(trace_id, question, correct_answer):
+    """Log expectation for factual questions."""
+    mlflow.log_expectation(
+        trace_id=trace_id,
+        name="expected_factual_answer",
+        value=correct_answer,
+        source=expert_source,
+        metadata={
+            "question": question,
+            "expectation_type": "factual",
+            "confidence": "high",
+            "verified_by": "subject_matter_expert",
+        },
+    )
+
+
+def log_structured_expectation(trace_id, expected_extraction):
+    """Log expectation for structured data extraction."""
+    mlflow.log_expectation(
+        trace_id=trace_id,
+        name="expected_extraction",
+        value=expected_extraction,
+        source=expert_source,
+        metadata={
+            "expectation_type": "structured",
+            "schema_version": "v1.0",
+            "annotation_guidelines": "company_extraction_standards_v2",
+        },
+    )
+
+
+def log_behavioral_expectation(trace_id, expected_behavior):
+    """Log expectation for AI behavior patterns."""
+    mlflow.log_expectation(
+        trace_id=trace_id,
+        name="expected_behavior",
+        value=expected_behavior,
+        source=expert_source,
+        metadata={
+            "expectation_type": "behavioral",
+            "behavior_category": "customer_service",
+            "compliance_requirement": "company_policy_v3",
+        },
+    )
+```
+
+**3. Use the functions in your annotation workflow:**
+
+```python
+# Example: Annotating a customer service interaction
+trace_id = "tr-customer-service-001"
+
+# Define what the AI should have said
+factual_answer = "Your account balance is $1,234.56 as of today."
+log_factual_expectation(trace_id, "What is my account balance?", factual_answer)
+
+# Define expected data extraction
+expected_extraction = {
+    "intent": "account_balance_inquiry",
+    "account_type": "checking",
+    "urgency": "low",
+    "requires_authentication": True,
+}
+log_structured_expectation(trace_id, expected_extraction)
+
+# Define expected behavior
+expected_behavior = {
+    "should_verify_identity": True,
+    "tone": "professional_helpful",
+    "should_offer_additional_help": True,
+    "escalation_required": False,
+}
+log_behavioral_expectation(trace_id, expected_behavior)
+```
+
+  </TabItem>
+  <TabItem value="batch" label="Batch Annotations">
+
+For large-scale ground truth collection, use batch annotation:
+
+**1. Define the batch annotation function:**
+
+```python
+def annotate_batch_expectations(annotation_data):
+    """Annotate multiple traces with ground truth expectations."""
+    for item in annotation_data:
+        try:
+            mlflow.log_expectation(
+                trace_id=item["trace_id"],
+                name=item["expectation_name"],
+                value=item["expected_value"],
+                source=AssessmentSource(
+                    source_type=AssessmentSourceType.HUMAN,
+                    source_id=item["annotator_id"],
+                ),
+                metadata={
+                    "batch_id": item["batch_id"],
+                    "annotation_session": item["session_id"],
+                    "quality_checked": True,
+                },
+            )
+            print(f"✓ Annotated {item['trace_id']}")
+        except Exception as e:
+            print(f"✗ Failed to annotate {item['trace_id']}: {e}")
+```
+
+**2. Prepare your annotation data:**
+
+```python
+# Example batch annotation data
+batch_data = [
+    {
+        "trace_id": "tr-001",
+        "expectation_name": "expected_answer",
+        "expected_value": "Paris is the capital of France",
+        "annotator_id": "expert1@company.com",
+        "batch_id": "geography_qa_batch_1",
+        "session_id": "session_2024_01_15",
+    },
+    {
+        "trace_id": "tr-002",
+        "expectation_name": "expected_answer",
+        "expected_value": "The speed of light is 299,792,458 m/s",
+        "annotator_id": "expert2@company.com",
+        "batch_id": "physics_qa_batch_1",
+        "session_id": "session_2024_01_15",
+    },
+]
+```
+
+**3. Execute batch annotation:**
+
+```python
+annotate_batch_expectations(batch_data)
+```
+
+  </TabItem>
+</Tabs>
+
+## Expectation Annotation Workflows
+
+Different stages of your AI development lifecycle require different approaches to expectation annotation. The following workflows help you systematically create and maintain ground truth expectations that align with your development process and quality goals.
+
+<ConceptOverview concepts={[
+  {
+    icon: Settings,
+    title: "Development Phase",
+    description: "Define success criteria by identifying test scenarios, creating expectations with domain experts, testing AI outputs, and iterating on configurations until expectations are met."
+  },
+  {
+    icon: TrendingUp,
+    title: "Production Monitoring",
+    description: "Enable systematic quality tracking by sampling production traces, adding expectations to create evaluation datasets, and tracking performance trends over time."
+  },
+  {
+    icon: Users,
+    title: "Collaborative Annotation",
+    description: "Use team-based annotation where domain experts define initial expectations, review committees validate and refine, and consensus building resolves disagreements."
+  }
+]} />
+
+## Best Practices
+
+### Be Specific and Measurable
+
+Vague expectations lead to inconsistent evaluation. Define clear, specific criteria that can be objectively verified.
+
+### Document Your Reasoning
+
+Use metadata to explain why an expectation is defined a certain way:
+
+```python
+mlflow.log_expectation(
+    trace_id=trace_id,
+    name="expected_diagnosis",
+    value={
+        "primary": "Type 2 Diabetes",
+        "risk_factors": ["obesity", "family_history"],
+        "recommended_tests": ["HbA1c", "fasting_glucose"],
+    },
+    metadata={
+        "guideline_version": "ADA_2024",
+        "confidence": "high",
+        "based_on": "clinical_presentation_and_history",
+    },
+    source=AssessmentSource(
+        source_type=AssessmentSourceType.HUMAN, source_id="endocrinologist@hospital.org"
+    ),
+)
+```
+
+### Maintain Consistency
+
+Use standardized naming and structure across your expectations to enable meaningful analysis and comparison.
+
+## Managing Expectations
+
+Once you've defined expectations for your traces, you may need to retrieve, update, or delete them to maintain accurate ground truth data.
+
+### Retrieving Expectations
+
+Retrieve specific expectations to analyze your ground truth data:
+
+```python
+# Get a specific expectation by ID
+expectation = mlflow.get_assessment(
+    trace_id="tr-1234567890abcdef", assessment_id="a-0987654321abcdef"
+)
+
+# Access expectation details
+name = expectation.name
+value = expectation.value
+source_type = expectation.source.source_type
+metadata = expectation.metadata if hasattr(expectation, "metadata") else None
+```
+
+### Updating Expectations
+
+Update existing expectations when ground truth needs refinement:
+
+```python
+from mlflow.entities import Expectation
+
+# Update expectation with corrected information
+updated_expectation = Expectation(
+    name="expected_answer",
+    value="The capital of France is Paris, located in the Île-de-France region",
+)
+
+mlflow.update_assessment(
+    trace_id="tr-1234567890abcdef",
+    assessment_id="a-0987654321abcdef",
+    assessment=updated_expectation,
+)
+```
+
+### Deleting Expectations
+
+Remove expectations that were logged incorrectly:
+
+```python
+# Delete specific expectation
+mlflow.delete_assessment(
+    trace_id="tr-1234567890abcdef", assessment_id="a-5555666677778888"
+)
+```
+
+## Integration with Evaluation
+
+Expectations are most powerful when combined with systematic evaluation:
+
+1. **Automated scoring** against expectations
+2. **Human feedback** on expectation achievement
+3. **Gap analysis** between expected and actual
+4. **Performance metrics** based on expectation matching
+
+## Next Steps
+
+<TilesGrid>
+  <TileCard
+    icon={Book}
+    iconSize={48}
+    title="Expectations Concepts"
+    description="Deep dive into expectations architecture and schema"
+    href="/genai/tracing/concepts/expectations"
+    linkText="Learn more →"
+    containerHeight={64}
+  />
+  <TileCard
+    icon={MessageSquare}
+    iconSize={48}
+    title="Automated and Human Feedback"
+    description="Learn how to collect quality evaluations from multiple sources"
+    href="/genai/assessments/feedback"
+    linkText="Start collecting →"
+    containerHeight={64}
+  />
+  <TileCard
+    icon={BarChart3}
+    iconSize={48}
+    title="LLM Evaluation"
+    description="Learn how to systematically evaluate and improve your GenAI applications"
+    href="/genai/eval-monitor/llm-evaluation"
+    linkText="Start evaluating →"
+    containerHeight={64}
+  />
+</TilesGrid>
---FILE---
@@ -0,0 +1,610 @@
+---
+sidebar_label: Feedback Collection
+---
+
+import { CardGroup, TitleCard } from "@site/src/components/Card";
+import FeatureHighlights from "@site/src/components/FeatureHighlights";
+import ConceptOverview from "@site/src/components/ConceptOverview";
+import WorkflowSteps from "@site/src/components/WorkflowSteps";
+import TilesGrid from "@site/src/components/TilesGrid";
+import TileCard from "@site/src/components/TileCard";
+import ImageBox from "@site/src/components/ImageBox";
+import { APILink } from "@site/src/components/APILink";
+import { BarChart3, Bot, Code, Users, TrendingUp, Shield, Eye, Database, FileText, Target, Book, MousePointer, Plus, ListCheck, Type, Settings, FileInput, MessageSquare, Search, Edit, Save, MoreVertical } from "lucide-react";
+import Tabs from "@theme/Tabs";
+import TabItem from "@theme/TabItem";
+import AddFeedbackImageUrl from '@site/static/images/assessments/add_feedback_ui.png';
+import EditFeedbackImageUrl from '@site/static/images/assessments/edit_feedback_ui.png';
+import AdditionalFeedbackImageUrl from '@site/static/images/assessments/additional_feedback_ui.png';
+
+# Feedback Collection
+
+MLflow Feedback provides a comprehensive system for capturing quality evaluations from multiple sources - whether automated AI judges, programmatic rules, or human reviewers. This systematic approach to feedback collection enables you to understand and improve your GenAI application's performance at scale.
+
+For complete API documentation and implementation details, see the <APILink fn="mlflow.log_feedback" /> reference.
+
+## What is Feedback?
+
+[Feedback](/genai/tracing/concepts/feedback) captures evaluations of how well your AI performed. It measures the actual quality of what your AI produced across various dimensions like accuracy, relevance, safety, and helpfulness. Unlike [expectations](/genai/assessments/expectations) that define what should happen, feedback tells you what actually happened and how well it met your quality standards.
+
+## Prerequisites
+
+Before using feedback collection in MLflow, ensure you have:
+
+- MLflow 3.2.0 or later installed
+- An active MLflow tracking server or local tracking setup
+- Traces that have been logged from your GenAI application to an MLflow Experiment
+
+## Sources of Feedback
+
+MLflow supports three types of feedback sources, each with unique strengths. You can use a single source or combine multiple sources for comprehensive quality coverage.
+
+<ConceptOverview concepts={[
+  {
+    icon: Bot,
+    title: "LLM Judge Evaluation",
+    description: "AI-powered evaluation at scale. LLM judges provide consistent quality assessments for nuanced dimensions like relevance, tone, and safety without human intervention."
+  },
+  {
+    icon: Code,
+    title: "Programmatic Code Checks",
+    description: "Deterministic rule-based evaluation. Perfect for format validation, compliance checks, and business logic rules that need instant, cost-effective assessment."
+  },
+  {
+    icon: Users,
+    title: "Human Expert Review",
+    description: "Domain expert evaluation for high-stakes content. Human feedback captures nuanced insights that automated systems miss and serves as the gold standard."
+  }
+]} />
+
+Using the feedback sources within the Python APIs is done as follows:
+
+```python
+from mlflow.entities import AssessmentSource, AssessmentSourceType
+
+# Human expert providing evaluation
+human_source = AssessmentSource(
+    source_type=AssessmentSourceType.HUMAN, source_id="expert@company.com"
+)
+
+# Automated rule-based evaluation
+code_source = AssessmentSource(
+    source_type=AssessmentSourceType.CODE, source_id="accuracy_checker_v1"
+)
+
+# AI-powered evaluation at scale
+llm_judge_source = AssessmentSource(
+    source_type=AssessmentSourceType.LLM_JUDGE, source_id="gpt-4-evaluator"
+)
+```
+
+## Why Collect Feedback?
+
+Collecting feedback on the quality of GenAI applications is critical to a continuous improvement process, ensuring that your application remains effective and is enhanced over time.
+
+<FeatureHighlights features={[
+  {
+    icon: TrendingUp,
+    title: "Enable Continuous Improvement",
+    description: "Create data-driven improvement cycles by systematically collecting quality signals to identify patterns, fix issues, and enhance AI performance over time."
+  },
+  {
+    icon: Shield,
+    title: "Scale Quality Assurance",
+    description: "Monitor quality at production scale by evaluating every trace instead of small samples, catching issues before they impact users."
+  },
+  {
+    icon: Eye,
+    title: "Build Trust Through Transparency",
+    description: "Show stakeholders exactly how quality is measured and by whom, building confidence in your AI system's reliability through clear attribution."
+  },
+  {
+    icon: Database,
+    title: "Create Training Data",
+    description: "Generate high-quality training datasets from feedback, especially human corrections, to improve both AI applications and evaluation systems."
+  }
+]} />
+
+## How Feedback Works
+
+### Via API
+
+Use the programmatic <APILink fn="mlflow.log_feedback" /> API when you need to automate feedback collection at scale, integrate with existing systems, or build custom evaluation workflows. The API enables you to collect feedback from all three sources programmatically.
+
+## Step-by-Step Guides
+
+### Add Human Evaluation via UI
+
+The MLflow UI provides an intuitive way to add, edit, and manage feedback directly on traces. This approach is ideal for manual review, collaborative evaluation, and situations where domain experts need to provide feedback without writing code.
+
+#### Adding New Feedback
+
+<WorkflowSteps
+  steps={[
+    {
+      icon: MousePointer,
+      title: "Navigate to your experiment",
+      description: "Select the trace containing the AI response you want to evaluate"
+    },
+    {
+      icon: Plus,
+      title: "Click \"Add Assessment\" button",
+      description: "Access the feedback creation form on the trace detail page"
+    },
+    {
+      icon: ListCheck,
+      title: "Select \"Feedback\" from the Assessment Type dropdown",
+      description: "Choose Assessment Type to evaluate quality rather than define expectations"
+    },
+    {
+      icon: Type,
+      title: "Enter a descriptive name",
+      description: "Use clear names like \"response_helpfulness\", \"accuracy_rating\", or \"content_safety\""
+    },
+    {
+      icon: Settings,
+      title: "Choose the appropriate data type",
+      description: "Select Boolean for pass/fail, Number for ratings, String for categories"
+    },
+    {
+      icon: FileInput,
+      title: "Enter your evaluation value",
+      description: "Provide rating from 1-5, True/False, or descriptive assessment text"
+    },
+    {
+      icon: MessageSquare,
+      title: "Add rationale explaining your evaluation reasoning",
+      description: "Document why you gave this assessment for future reference and improvement"
+    },
+    {
+      icon: Target,
+      title: "Click \"Create\" to record your feedback",
+      description: "Save your evaluation to build quality insights over time"
+    }
+  ]}
+  screenshot={{
+    src: AddFeedbackImageUrl,
+    alt: "Add Feedback"
+  }}
+/>
+
+The feedback will be immediately attached to the trace with your user information as the source.
+
+#### Editing Existing Feedback
+
+To refine evaluations or correct mistakes:
+
+<WorkflowSteps
+  steps={[
+    {
+      icon: Search,
+      title: "Locate the feedback entry you want to modify",
+      description: "Find the specific feedback on the trace detail page that needs updating"
+    },
+    {
+      icon: MoreVertical,
+      title: "Click the hamburger menu (⋮) next to the feedback entry",
+      description: "Access the feedback options dropdown menu"
+    },
+    {
+      icon: Edit,
+      title: "Select \"Edit\" from the dropdown menu",
+      description: "Choose the edit option to access the feedback modification form"
+    },
+    {
+      icon: Settings,
+      title: "Modify the value, rationale, or other fields",
+      description: "Update rating, explanation, or other feedback details as needed"
+    },
+    {
+      icon: Save,
+      title: "Click \"Save\" to update the feedback",
+      description: "Save your changes to preserve the updated evaluation, or click \"Cancel\" to discard changes"
+    }
+  ]}
+  screenshot={{
+    src: EditFeedbackImageUrl,
+    alt: "Edit Feedback"
+  }}
+/>
+
+#### Adding Additional Feedback to Existing Entries
+
+When multiple reviewers want to provide feedback on the same aspect, or when you want to add corrections to automated evaluations:
+
+<WorkflowSteps
+  steps={[
+    {
+      icon: Search,
+      title: "Find the existing feedback name you want to add to",
+      description: "Locate the feedback category where you want to add another perspective"
+    },
+    {
+      icon: Plus,
+      title: "Click the plus (+) icon next to the feedback name",
+      description: "Access the additional feedback form for the same quality aspect"
+    },
+    {
+      icon: FileInput,
+      title: "Enter your additional evaluation with appropriate rationale",
+      description: "Provide your assessment and explanation from your perspective"
+    },
+    {
+      icon: Save,
+      title: "Click \"Create\" to add your feedback alongside existing entries",
+      description: "Your evaluation will be added to the collection of perspectives, or click \"Cancel\" to discard"
+    }
+  ]}
+  screenshot={{
+    src: AdditionalFeedbackImageUrl,
+    alt: "Additional Feedback"
+  }}
+/>
+
+This collaborative approach enables multiple perspectives on the same trace aspect, creating richer evaluation datasets and helping identify cases where evaluators disagree.
+
+### Log Automated Assessment via API
+
+<Tabs>
+  <TabItem value="llm_judge" label="LLM Judge" default>
+
+Implement automated LLM-based evaluation with these steps:
+
+**1. Set up your evaluation environment:**
+
+```python
+import json
+import mlflow
+from mlflow.entities import AssessmentSource, AssessmentError
+from mlflow.entities.assessment_source import AssessmentSourceType
+import openai  # or your preferred LLM client
+
+# Configure your LLM client
+client = openai.OpenAI(api_key="your-api-key")
+```
+
+**2. Create your evaluation prompt:**
+
+```python
+def create_evaluation_prompt(user_input, ai_response):
+    return f"""
+    Evaluate the AI response for helpfulness and accuracy.
+
+    User Input: {user_input}
+    AI Response: {ai_response}
+
+    Rate the response on a scale of 0.0 to 1.0 for:
+    1. Helpfulness: How well does it address the user's needs?
+    2. Accuracy: Is the information factually correct?
+
+    Respond with only a JSON object:
+    {{"helpfulness": 0.0-1.0, "accuracy": 0.0-1.0, "rationale": "explanation"}}
+    """
+```
+
+**3. Implement the evaluation function:**
+
+```python
+def evaluate_with_llm_judge(trace_id, user_input, ai_response):
+    try:
+        # Get LLM evaluation
+        response = client.chat.completions.create(
+            model="gpt-4",
+            messages=[
+                {
+                    "role": "user",
+                    "content": create_evaluation_prompt(user_input, ai_response),
+                }
+            ],
+            temperature=0.0,
+        )
+
+        # Parse the evaluation
+
+        evaluation = json.loads(response.choices[0].message.content)
+
+        # Log feedback to MLflow
+        mlflow.log_feedback(
+            trace_id=trace_id,
+            name="llm_judge_evaluation",
+            value=evaluation,
+            rationale=evaluation.get("rationale", ""),
+            source=AssessmentSource(
+                source_type=AssessmentSourceType.LLM_JUDGE, source_id="gpt-4-evaluator"
+            ),
+        )
+
+    except Exception as e:
+        # Log evaluation failure
+        mlflow.log_feedback(
+            trace_id=trace_id,
+            name="llm_judge_evaluation",
+            error=AssessmentError(error_code="EVALUATION_FAILED", error_message=str(e)),
+            source=AssessmentSource(
+                source_type=AssessmentSourceType.LLM_JUDGE, source_id="gpt-4-evaluator"
+            ),
+        )
+```
+
+**4. Use the evaluation function:**
+
+```python
+# Example usage
+trace_id = "your-trace-id"
+user_question = "What is the capital of France?"
+ai_answer = "The capital of France is Paris."
+
+evaluate_with_llm_judge(trace_id, user_question, ai_answer)
+```
+
+  </TabItem>
+  <TabItem value="code_based" label="Heuristics Metrics">
+
+Implement programmatic rule-based evaluation:
+
+**1. Define your evaluation rules:**
+
+```python
+def evaluate_response_compliance(response_text):
+    """Evaluate response against business rules."""
+    results = {
+        "has_disclaimer": False,
+        "appropriate_length": False,
+        "contains_prohibited_terms": False,
+        "rationale": [],
+    }
+
+    # Check for required disclaimer
+    if "This is not financial advice" in response_text:
+        results["has_disclaimer"] = True
+    else:
+        results["rationale"].append("Missing required disclaimer")
+
+    # Check response length
+    if 50 <= len(response_text) <= 500:
+        results["appropriate_length"] = True
+    else:
+        results["rationale"].append(
+            f"Response length {len(response_text)} outside acceptable range"
+        )
+
+    # Check for prohibited terms
+    prohibited_terms = ["guaranteed returns", "risk-free", "get rich quick"]
+    found_terms = [
+        term for term in prohibited_terms if term.lower() in response_text.lower()
+    ]
+    if found_terms:
+        results["contains_prohibited_terms"] = True
+        results["rationale"].append(f"Contains prohibited terms: {found_terms}")
+
+    return results
+```
+
+**2. Implement the logging function:**
+
+```python
+def log_compliance_check(trace_id, response_text):
+    # Run compliance evaluation
+    evaluation = evaluate_response_compliance(response_text)
+
+    # Calculate overall compliance score
+    compliance_score = (
+        sum(
+            [
+                evaluation["has_disclaimer"],
+                evaluation["appropriate_length"],
+                not evaluation["contains_prohibited_terms"],
+            ]
+        )
+        / 3
+    )
+
+    # Log the feedback
+    mlflow.log_feedback(
+        trace_id=trace_id,
+        name="compliance_check",
+        value={"overall_score": compliance_score, "details": evaluation},
+        rationale="; ".join(evaluation["rationale"]) or "All compliance checks passed",
+        source=AssessmentSource(
+            source_type=AssessmentSourceType.CODE, source_id="compliance_validator_v2.1"
+        ),
+    )
+```
+
+**3. Use in your application:**
+
+```python
+# Example usage after your AI generates a response
+with mlflow.start_span(name="financial_advice") as span:
+    ai_response = your_ai_model.generate(user_question)
+    trace_id = span.trace_id
+
+    # Run automated compliance check
+    log_compliance_check(trace_id, ai_response)
+```
+
+  </TabItem>
+</Tabs>
+
+## Managing Feedback
+
+Once you've collected feedback on your traces, you'll need to retrieve, update, and sometimes delete it. These operations are essential for maintaining accurate evaluation data.
+
+### Retrieving Feedback
+
+Retrieve specific feedback to analyze evaluation results:
+
+```python
+# Get a specific feedback by ID
+feedback = mlflow.get_assessment(
+    trace_id="tr-1234567890abcdef", assessment_id="a-0987654321abcdef"
+)
+
+# Access feedback details
+name = feedback.name
+value = feedback.value
+source_type = feedback.source.source_type
+rationale = feedback.rationale if hasattr(feedback, "rationale") else None
+```
+
+### Updating Feedback
+
+Update existing feedback when you need to correct or refine evaluations:
+
+```python
+from mlflow.entities import Feedback
+
+# Update feedback with new information
+updated_feedback = Feedback(
+    name="response_quality",
+    value=0.9,
+    rationale="Updated after additional review - response is more comprehensive than initially evaluated",
+)
+
+mlflow.update_assessment(
+    trace_id="tr-1234567890abcdef",
+    assessment_id="a-0987654321abcdef",
+    assessment=updated_feedback,
+)
+```
+
+### Deleting Feedback
+
+Remove feedback that was logged incorrectly:
+
+```python
+# Delete specific feedback
+mlflow.delete_assessment(
+    trace_id="tr-1234567890abcdef", assessment_id="a-5555666677778888"
+)
+```
+
+:::note
+If deleting feedback that has been marked as a replacement using the `override_feedback` API, the original feedback will return to a valid state.
+:::
+
+## Overriding Automated Feedback
+
+The `override_feedback` function allows human experts to correct automated evaluations while preserving the original for audit trails and learning.
+
+### When to Override vs Update
+
+- **Override**: Use when correcting automated feedback - preserves original for analysis
+- **Update**: Use when fixing mistakes in existing feedback - modifies in place
+
+### Override Example
+
+```python
+# Step 1: Original automated feedback (logged earlier)
+llm_feedback = mlflow.log_feedback(
+    trace_id="tr-1234567890abcdef",
+    name="relevance",
+    value=0.6,
+    rationale="Response partially addresses the question",
+    source=AssessmentSource(
+        source_type=AssessmentSourceType.LLM_JUDGE, source_id="gpt-4-evaluator"
+    ),
+)
+
+# Step 2: Human expert reviews and disagrees
+corrected_feedback = mlflow.override_feedback(
+    trace_id="tr-1234567890abcdef",
+    assessment_id=llm_feedback.assessment_id,
+    value=0.9,
+    rationale="Response fully addresses the question with comprehensive examples",
+    source=AssessmentSource(
+        source_type=AssessmentSourceType.HUMAN, source_id="expert_reviewer@company.com"
+    ),
+    metadata={"override_reason": "LLM underestimated relevance", "confidence": "high"},
+)
+```
+
+The override process marks the original feedback as invalid but preserves it for historical analysis and model improvement.
+
+## Best Practices
+
+### Consistent Naming Conventions
+
+Use clear, descriptive names that make feedback data easy to analyze:
+
+```python
+# Good: Descriptive, specific names
+mlflow.log_feedback(trace_id=trace_id, name="response_accuracy", value=0.95)
+mlflow.log_feedback(trace_id=trace_id, name="sql_syntax_valid", value=True)
+mlflow.log_feedback(trace_id=trace_id, name="execution_time_ms", value=245)
+
+# Poor: Vague, inconsistent names
+mlflow.log_feedback(trace_id=trace_id, name="good", value=True)
+mlflow.log_feedback(trace_id=trace_id, name="score", value=0.95)
+```
+
+### Traceable Source Attribution
+
+Provide specific source information for audit trails:
+
+```python
+# Excellent: Version-specific, environment-aware
+source = AssessmentSource(
+    source_type=AssessmentSourceType.CODE, source_id="response_validator_v2.1_prod"
+)
+
+# Good: Individual attribution
+source = AssessmentSource(
+    source_type=AssessmentSourceType.HUMAN, source_id="expert@company.com"
+)
+
+# Poor: Generic, untraceable
+source = AssessmentSource(source_type=AssessmentSourceType.CODE, source_id="validator")
+```
+
+### Rich Metadata
+
+Include context that helps with analysis:
+
+```python
+mlflow.log_feedback(
+    trace_id=trace_id,
+    name="response_quality",
+    value=0.85,
+    source=human_source,
+    metadata={
+        "reviewer_expertise": "domain_expert",
+        "review_duration_seconds": 45,
+        "confidence": "high",
+        "criteria_version": "v2.3",
+        "evaluation_context": "production_review",
+    },
+)
+```
+
+## Next Steps
+
+<TilesGrid>
+  <TileCard
+    icon={Book}
+    iconSize={48}
+    title="Feedback Concepts"
+    description="Deep dive into feedback architecture and schema"
+    href="/genai/tracing/concepts/feedback"
+    linkText="Learn concepts →"
+    containerHeight={64}
+  />
+  <TileCard
+    icon={Target}
+    iconSize={48}
+    title="Ground Truth Expectations"
+    description="Learn how to define expected outputs for evaluation"
+    href="/genai/assessments/expectations"
+    linkText="Start annotating →"
+    containerHeight={64}
+  />
+  <TileCard
+    icon={BarChart3}
+    iconSize={48}
+    title="LLM Evaluation"
+    description="Learn how to systematically evaluate and improve your GenAI applications"
+    href="/genai/eval-monitor/llm-evaluation"
+    linkText="Start evaluating →"
+    containerHeight={64}
+  />
+</TilesGrid>
---FILE---
@@ -1,18 +1,92 @@
 import { CardGroup, TitleCard } from "@site/src/components/Card";
+import FeatureHighlights from "@site/src/components/FeatureHighlights";
+import TilesGrid from "@site/src/components/TilesGrid";
+import TileCard from "@site/src/components/TileCard";
+import { MessageSquare, Target, BarChart3, ExternalLink, Bot, Users, CheckCircle, TrendingUp } from "lucide-react";
 
 # Evaluate & Monitor
 
 MLflow's evaluation and monitoring capabilities help you systematically measure, improve, and maintain the quality of your GenAI applications throughout their lifecycle from development through production.
 
-<div class="flex-row" style={{ marginTop: "2rem", marginBottom: "2rem", gap: "1rem" }}>
-  <TitleCard
+## Why Evaluate GenAI Applications?
+
+<FeatureHighlights features={[
+  {
+    icon: CheckCircle,
+    title: "Quality Assurance",
+    description: "Ensure your AI consistently produces accurate, helpful, and safe responses across different inputs and contexts."
+  },
+  {
+    icon: TrendingUp,
+    title: "Continuous Improvement",
+    description: "Track performance over time and identify specific areas where your AI can be enhanced through systematic evaluation."
+  },
+  {
+    icon: Users,
+    title: "Human-AI Collaboration",
+    description: "Combine automated evaluation with human expertise to create comprehensive quality assessment workflows."
+  },
+  {
+    icon: Bot,
+    title: "Production Monitoring",
+    description: "Monitor AI performance in real-time production environments to maintain quality standards and catch issues early."
+  }
+]} />
+
+## Feedback & Expectations
+
+MLflow provides two complementary approaches to GenAI evaluation that work together to create comprehensive quality assessment:
+
+**Feedback** captures quality evaluations of how well your AI actually performed. This can come from multiple sources:
+
+- **Human reviewers** providing expert judgment on response quality
+- **LLM judges** offering automated evaluation at scale
+- **Programmatic checks** validating format, compliance, and business rules
+
+**Expectations** define the ground truth - what your AI should produce for specific inputs. These establish reference points for objective accuracy measurement and enable systematic testing against known correct answers.
+
+Together, feedback and expectations enable you to measure both subjective quality and objective accuracy, creating a complete evaluation framework for your GenAI applications.
+
+<TilesGrid>
+  <TileCard
+    icon={MessageSquare}
+    iconSize={48}
+    title="Feedback Collection"
+    description="Capture quality evaluations from LLM judges, programmatic checks, and human reviewers"
+    href="/genai/assessments/feedback"
+    linkText="Start collecting →"
+    containerHeight={64}
+  />
+  <TileCard
+    icon={Target}
+    iconSize={48}
+    title="Ground Truth Expectations"
+    description="Define expected outputs and correct answers to establish quality baselines"
+    href="/genai/assessments/expectations"
+    linkText="Start annotating →"
+    containerHeight={64}
+  />
+</TilesGrid>
+
+## Additional Evaluation Options
+
+<TilesGrid>
+  <TileCard
+    icon={BarChart3}
+    iconSize={48}
     title="LLM Evaluation (Legacy)"
-    description="MLflow provides LLM evaluation capabilities built on top of the classic mlflow.evaluate API. If you are using self-hosted or local MLflow, click this card to learn more about available evaluation options."
-    link="/genai/eval-monitor/llm-evaluation"
+    description="MLflow evaluation capabilities built on top of the classic mlflow.evaluate API for self-hosted or local MLflow"
+    href="/genai/eval-monitor/llm-evaluation"
+    linkText="Learn more →"
+    containerHeight={64}
   />
-  <TitleCard
-    title="New Evaluation Suite for LLMs/GenAI (Managed-Only)"
-    link="https://docs.databricks.com/aws/en/mlflow3/genai/eval-monitor/"
-    description="MLflow 3 introduces a new evaluation suite for LLMs/GenAI. This new suite is only available in Managed MLflow on Databricks, but are coming soon to OSS MLflow. If you are interested in trying it out with free Databricks trial, click this card to learn more."
+  <TileCard
+    icon={ExternalLink}
+    iconSize={48}
+    title="New Evaluation Suite (Managed-Only)"
+    description="MLflow 3 introduces a new evaluation suite for LLMs/GenAI, available in Managed MLflow on Databricks"
+    href="https://docs.databricks.com/aws/en/mlflow3/genai/eval-monitor/"
+    linkText="Try with Databricks →"
+    containerHeight={64}
   />
-</div>
+</TilesGrid>
---FILE---
@@ -1,262 +1,218 @@
-# Collect User Feedback
-
-Collecting and logging user feedback is essential for understanding the real-world quality of your GenAI application. User feedback provides ground truth about your application's performance and helps identify areas for improvement.
-
-## Why Collect User Feedback?
-
-User feedback provides critical insights that automated metrics cannot capture:
-
-1. **Real-world quality signals** - Understand how actual users perceive your application's outputs
-2. **Continuous improvement** - Identify patterns in user satisfaction to guide development priorities
-3. **Training data creation** - Use feedback to build high-quality evaluation datasets
-4. **Quality monitoring** - Track satisfaction trends over time and across different user segments
-5. **Model optimization** - Leverage feedback data to improve your underlying models
-
-## Types of Feedback
-
-Different feedback mechanisms serve different purposes in understanding user satisfaction:
-
-| Feedback Type            | Description                                | Common Use Cases                     |
-| ------------------------ | ------------------------------------------ | ------------------------------------ |
-| **Binary feedback**      | Simple thumbs up/down or correct/incorrect | Quick user satisfaction signals      |
-| **Numeric scores**       | Ratings on a scale (e.g., 1-5 stars)       | Detailed quality assessment          |
-| **Categorical feedback** | Multiple choice options                    | Classifying issues or response types |
-| **Text feedback**        | Free-form comments                         | Detailed user explanations           |
-
-## Feedback Collection Patterns
-
-### Linking Feedback to Traces
-
-The key to effective feedback collection is connecting user feedback back to the specific interaction that generated it. This enables you to:
-
-- Understand which types of requests lead to positive or negative feedback
-- Analyze the relationship between application performance and user satisfaction
-- Build evaluation datasets from real user interactions
-
-### Request Tracking Approach
-
-Use unique request identifiers to link feedback to specific traces:
-
-1. **Generate unique IDs** for each user interaction
-2. **Associate IDs with traces** using tags or metadata
-3. **Collect feedback** referencing the same ID
-4. **Store feedback** alongside trace data for analysis
-
-### Implementation Considerations
-
-When implementing feedback collection:
-
-**Frontend Integration:**
-
-- Make feedback collection frictionless (simple thumbs up/down)
-- Provide optional detailed feedback for users who want to elaborate
-- Consider contextual timing for feedback requests
-
-**Backend Storage:**
+import FeatureHighlights from "@site/src/components/FeatureHighlights";
+import ConceptOverview from "@site/src/components/ConceptOverview";
+import TilesGrid from "@site/src/components/TilesGrid";
+import TileCard from "@site/src/components/TileCard";
+import ImageBox from "@site/src/components/ImageBox";
+import { ThumbsUp, BarChart3, Shield, Target, MessageSquare, FileText, Search, TrendingUp, Clock, Users, Zap, Database, Lock } from "lucide-react";
+import AssessmentsTraceDetailImageUrl from '@site/static/images/assessments/assessments_trace_detail_ui.png';
+import AddFeedbackImageUrl from '@site/static/images/assessments/add_feedback_ui.png';
+import AdditionalFeedbackImageUrl from '@site/static/images/assessments/additional_feedback_ui.png';
 
-- Link feedback to trace identifiers
-- Store feedback metadata (user ID, timestamp, context)
-- Consider privacy requirements and data anonymization
-
-**Analysis Integration:**
-
-- Query feedback alongside trace performance data
-- Track feedback trends over time
-- Identify correlations between trace characteristics and user satisfaction
-
-## Using Trace Tags for Feedback
-
-While dedicated feedback APIs are in development, you can implement feedback collection using MLflow's trace tagging system:
-
-### Tagging Strategy
-
-Use consistent tag naming conventions to organize feedback data:
-
-- `feedback_received: true/false` - Whether feedback was provided
-- `feedback_positive: true/false` - Binary satisfaction indicator
-- `feedback_rating: 1-5` - Numeric satisfaction score
-- `feedback_category: helpful/unhelpful/incorrect` - Categorical feedback
-- `feedback_user: user_123` - User identifier (consider anonymization)
-
-### Feedback Analysis
+# Collect User Feedback
 
-Query traces with feedback tags to analyze patterns:
+Capturing user feedback is critical for understanding the real-world quality of your GenAI application. MLflow's **Feedback API** provides a structured, standardized approach to collecting, storing, and analyzing user feedback directly within your traces.
+
+## Why Use MLflow Feedback for User Feedback?
+
+<FeatureHighlights features={[
+  {
+    icon: Target,
+    title: "Direct Trace Integration",
+    description: "Feedback is linked directly to specific application executions, creating an immediate connection between user reactions and system performance."
+  },
+  {
+    icon: Shield,
+    title: "Structured Data Model",
+    description: "Standardized format with clear attribution and rationale ensures consistent feedback collection across your entire application."
+  },
+  {
+    icon: BarChart3,
+    title: "Production Ready",
+    description: "Available in OSS MLflow 3.2.0+ with no external dependencies, designed for high-throughput production environments."
+  },
+  {
+    icon: ThumbsUp,
+    title: "Complete Audit Trail",
+    description: "Track every feedback change with timestamps and user attribution, enabling comprehensive quality analysis over time."
+  }
+]} />
+
+## Step-by-Step Guide: Collecting User Feedback
+
+### 1. Set Up Your GenAI Application with Tracing
+
+First, create a simple application that automatically generates traces using MLflow's OpenAI autologging:
 
 ```python
 import mlflow
-
-# Find traces with positive feedback
-positive_feedback_traces = mlflow.search_traces(
-    experiment_ids=["1"],
-    filter_string="tags.feedback_positive = 'true'",
-    max_results=100,
-)
-
-# Find traces with negative feedback
-negative_feedback_traces = mlflow.search_traces(
-    experiment_ids=["1"],
-    filter_string="tags.feedback_positive = 'false'",
-    max_results=100,
-)
-
-# Compare characteristics
-print(f"Positive feedback traces: {len(positive_feedback_traces)}")
-print(f"Negative feedback traces: {len(negative_feedback_traces)}")
+from mlflow.entities import AssessmentSource, AssessmentSourceType
+import openai
+
+# Enable automatic tracing for OpenAI calls
+mlflow.openai.autolog()
+
+# Initialize your LLM client
+client = openai.OpenAI()
+
+
+def ask_question(question):
+    """Simple Q&A application with automatic tracing."""
+    # This call is automatically traced by MLflow
+    response = client.chat.completions.create(
+        model="gpt-4o-mini",
+        messages=[
+            {
+                "role": "system",
+                "content": "You are a helpful assistant. Answer questions clearly and concisely.",
+            },
+            {"role": "user", "content": question},
+        ],
+        temperature=0.7,
+    )
+
+    answer = response.choices[0].message.content
+    return answer
+
+
+# Generate some traces - each call creates a trace automatically
+question = "What is machine learning?"
+answer = ask_question(question)
+print(f"Question: {question}")
+print(f"Answer: {answer}")
+
+# You can get the trace ID from the MLflow UI or search API
+# For this example, we'll show how to collect feedback programmatically
 ```
 
-## Feedback Collection Best Practices
-
-### 1. Minimize User Friction
-
-- **Simple interfaces**: Start with binary thumbs up/down
-- **Progressive detail**: Allow optional detailed feedback
-- **Contextual timing**: Ask for feedback at natural stopping points
-
-### 2. Preserve User Privacy
-
-- **Anonymize identifiers**: Use hashed or pseudonymous user IDs
-- **Limit data collection**: Only collect necessary feedback information
-- **Data retention**: Implement appropriate retention policies
-
-### 3. Design for Analysis
-
-- **Consistent tagging**: Use standardized tag names across your application
-- **Structured data**: Store feedback in queryable formats
-- **Temporal tracking**: Include timestamps for trend analysis
-
-### 4. Handle Edge Cases
-
-- **Rate limiting**: Prevent feedback spam or abuse
-- **Validation**: Ensure feedback data quality
-- **Error handling**: Gracefully handle feedback collection failures
-
-## Analyzing Feedback Data
+### 2. Collect Simple Thumbs Up/Down Feedback
 
-### Performance Correlation
-
-Analyze the relationship between trace performance and user satisfaction:
+Implement basic boolean feedback collection. In a real application, you'd get the trace_id from your tracing system:
 
 ```python
-# Compare execution times for positive vs negative feedback
-positive_times = [trace.info.execution_time_ms for trace in positive_feedback_traces]
-negative_times = [trace.info.execution_time_ms for trace in negative_feedback_traces]
-
-if positive_times and negative_times:
-    avg_positive_time = sum(positive_times) / len(positive_times)
-    avg_negative_time = sum(negative_times) / len(negative_times)
-
-    print(f"Average time for positive feedback: {avg_positive_time:.2f}ms")
-    print(f"Average time for negative feedback: {avg_negative_time:.2f}ms")
+def collect_thumbs_feedback(trace_id, is_helpful, user_id):
+    """Collect simple thumbs up/down feedback from users."""
+    mlflow.log_feedback(
+        trace_id=trace_id,
+        name="user_satisfaction",
+        value=is_helpful,
+        rationale="User indicated response was helpful"
+        if is_helpful
+        else "User indicated response was not helpful",
+        source=AssessmentSource(
+            source_type=AssessmentSourceType.HUMAN, source_id=user_id
+        ),
+    )
+    print(f"✓ Feedback recorded: {'👍' if is_helpful else '👎'}")
+
+
+# Example: Collect feedback on a trace
+trace_id = mlflow.get_last_active_trace_id()
+collect_thumbs_feedback(trace_id, True, "user_123")
 ```
 
-### Quality Trends
-
-Track feedback trends over time to monitor application quality:
-
-```python
-from datetime import datetime, timedelta
-
-# Get feedback from the last week
-week_ago = datetime.now() - timedelta(days=7)
-timestamp_ms = int(week_ago.timestamp() * 1000)
-
-recent_feedback = mlflow.search_traces(
-    experiment_ids=["1"],
-    filter_string=f"timestamp_ms > {timestamp_ms} AND tags.feedback_received = 'true'",
-    max_results=500,
-)
-
-# Calculate satisfaction rate
-positive_count = len(
-    [t for t in recent_feedback if t.data.tags.get("feedback_positive") == "true"]
-)
-satisfaction_rate = positive_count / len(recent_feedback) if recent_feedback else 0
-
-print(f"Weekly satisfaction rate: {satisfaction_rate:.2%}")
-```
-
-### Building Evaluation Datasets
-
-Use feedback data to create evaluation datasets:
-
-```python
-# Extract high-quality interactions for evaluation datasets
-high_quality_traces = mlflow.search_traces(
-    experiment_ids=["1"],
-    filter_string="tags.feedback_positive = 'true' AND tags.feedback_rating >= '4'",
-    max_results=200,
-)
-
-print(f"Found {len(high_quality_traces)} high-quality interactions")
-print("These can be used as positive examples in evaluation datasets")
-```
-
-## Integration Examples
-
-### Web Application Feedback
-
-Implement feedback collection in web applications by:
-
-1. **Generating request IDs** when processing user requests
-2. **Returning IDs** in API responses for frontend reference
-3. **Collecting feedback** via separate endpoints that reference the ID
-4. **Tagging traces** with received feedback data
-
-### Chat Interface Feedback
-
-For conversational interfaces:
-
-1. **Track conversation context** with session identifiers
-2. **Enable turn-level feedback** for individual responses
-3. **Support conversation-level feedback** for overall satisfaction
-4. **Link feedback** to specific turns or entire conversations
-
-### API Integration Feedback
-
-For API-based applications:
-
-1. **Include feedback endpoints** in your API design
-2. **Support batch feedback** for multiple interactions
-3. **Provide feedback schemas** for consistent data collection
-4. **Document feedback patterns** for API consumers
-
-## Production Considerations
-
-### Monitoring Feedback Health
-
-Track key metrics to ensure effective feedback collection:
-
-- **Feedback collection rate**: Percentage of interactions that receive feedback
-- **Response time impact**: Ensure feedback collection doesn't slow down responses
-- **Data quality**: Monitor for spam or invalid feedback
-- **User engagement**: Track which feedback mechanisms are most effective
-
-### Scalability
-
-Design feedback systems that scale with your application:
-
-- **Asynchronous processing**: Handle feedback collection without blocking responses
-- **Batch operations**: Process feedback in batches for efficiency
-- **Storage optimization**: Use appropriate storage systems for feedback volume
-- **Query performance**: Ensure feedback queries remain fast as data grows
+### 3. View Feedback in MLflow UI
+
+After collecting feedback, you can view it in the MLflow UI:
+
+<ImageBox
+  src={AssessmentsTraceDetailImageUrl}
+  alt="Feedback in MLflow UI"
+  width="90%"
+/>
+
+The trace detail page shows all feedback attached to your traces, making it easy to analyze user satisfaction and identify patterns in your application's performance.
+
+### 4. Adding and Updating Feedback via UI
+
+Users can also provide feedback directly through the MLflow UI:
+
+**Creating New Feedback:**
+
+<ImageBox
+  src={AddFeedbackImageUrl}
+  alt="Create Feedback"
+  width="90%"
+/>
+
+**Adding Additional Feedback:**
+
+<ImageBox
+  src={AdditionalFeedbackImageUrl}
+  alt="Additional Feedback"
+  width="90%"
+/>
+
+This collaborative approach enables both programmatic feedback collection and manual review workflows.
+
+## Feedback Value Types
+
+MLflow feedback supports various formats to match your application's needs:
+
+| Feedback Type   | Description                              | Example Use Cases                   |
+| --------------- | ---------------------------------------- | ----------------------------------- |
+| **Boolean**     | Simple `True`/`False` feedback           | Thumbs up/down, correct/incorrect   |
+| **Numeric**     | Integer or float ratings                 | 1-5 star ratings, confidence scores |
+| **Categorical** | String classifications                   | "Helpful", "Neutral", "Unhelpful"   |
+| **Structured**  | Complex objects with multiple dimensions | Detailed quality breakdowns         |
+
+## MLflow Feedback Collection Best Practices
+
+<ConceptOverview concepts={[
+  {
+    icon: TrendingUp,
+    title: "Start with Boolean Feedback",
+    description: "Use MLflow's boolean feedback type for simple thumbs up/down collection. Once you analyze patterns with MLflow's search APIs, expand to numeric ratings or structured feedback types."
+  },
+  {
+    icon: Clock,
+    title: "Link Feedback to Fresh Traces",
+    description: "Collect feedback immediately after trace generation when the interaction context is available. MLflow's direct trace-feedback linkage ensures you always have the full execution context."
+  },
+  {
+    icon: Database,
+    title: "Use Consistent Naming Conventions",
+    description: "Standardize feedback names like 'user_satisfaction' or 'quality_rating' across traces. This enables MLflow's search and aggregation features to provide meaningful insights across your application."
+  },
+   {
+    icon: Lock,
+    title: "Use Source Attribution Properly",
+    description: "Set meaningful source_id values in AssessmentSource objects for tracking feedback providers. MLflow preserves complete audit trails with timestamps and source attribution."
+  },
+  {
+    icon: Users,
+    title: "Combine Programmatic and UI Collection",
+    description: "Use MLflow's API for automated collection and the UI for manual review. Both methods integrate seamlessly, allowing different teams to contribute feedback through their preferred interface."
+  }
+]} />
 
 ## Next Steps
 
-- **[Use Traces for Quality Evaluation](/genai/tracing/quality-with-traces)**: Learn how to analyze feedback alongside trace data
-- **[Search Traces](/genai/tracing/search-traces)**: Master techniques for querying traces with feedback
-- **[Production Monitoring](/genai/tracing/prod-tracing)**: Set up comprehensive monitoring including feedback metrics
-
-:::tip
-Start simple with binary feedback (thumbs up/down) and expand to more detailed feedback mechanisms as you understand your users' preferences and your application's needs.
-:::
-
-## Summary
-
-Effective user feedback collection enables continuous improvement of GenAI applications:
-
-- **Strategic value**: Feedback provides ground truth for application quality
-- **Implementation patterns**: Use trace tags and consistent identifiers to link feedback to interactions
-- **Analysis opportunities**: Correlate feedback with performance metrics and trace characteristics
-- **Production readiness**: Design for scale, privacy, and operational monitoring
-
-User feedback, combined with comprehensive tracing, provides the observability foundation needed to build and maintain high-quality GenAI applications that truly serve user needs.
+<TilesGrid>
+  <TileCard
+    icon={MessageSquare}
+    iconSize={48}
+    title="Feedback API Guide"
+    description="Comprehensive guide to all feedback APIs with advanced patterns and examples"
+    href="/genai/assessments/feedback"
+    linkText="View API reference →"
+    containerHeight={64}
+  />
+  <TileCard
+    icon={Target}
+    iconSize={48}
+    title="Feedback Concepts"
+    description="Deep dive into feedback architecture, schema, and best practices"
+    href="/genai/tracing/concepts/feedback"
+    linkText="Learn concepts →"
+    containerHeight={64}
+  />
+  <TileCard
+    icon={Search}
+    iconSize={48}
+    title="Search and Analyze Traces"
+    description="Query traces with feedback data and analyze patterns for quality insights"
+    href="/genai/tracing/search-traces"
+    linkText="Start analyzing →"
+    containerHeight={64}
+  />
+</TilesGrid>
---FILE---
@@ -0,0 +1,184 @@
+import Tabs from "@theme/Tabs"
+import TabItem from "@theme/TabItem"
+import { APILink } from "@site/src/components/APILink";
+import ImageBox from "@site/src/components/ImageBox";
+import TabsWrapper from "@site/src/components/TabsWrapper";
+import FeatureHighlights from "@site/src/components/FeatureHighlights";
+import TilesGrid from "@site/src/components/TilesGrid";
+import TileCard from "@site/src/components/TileCard";
+import { Target, Users, Shield, GitCompare, MessageSquare, FileText, Book } from "lucide-react";
+
+# Expectation Concepts
+
+## What are Expectations?
+
+**Expectations** in MLflow represent the ground truth or desired outputs for your GenAI application. They provide a standardized way to capture what your AI system should produce for a given input, establishing the reference point against which actual performance is measured.
+
+Expectations serve as the foundation for systematic evaluation, enabling you to define clear quality standards and measure how well your application meets them across different scenarios and use cases.
+
+![Expectations in UI](/images/assessments/add_expectation_ui.png)
+
+## Use Cases
+
+<FeatureHighlights features={[
+  {
+    icon: Target,
+    title: "Ground Truth Definition",
+    description: "Establish clear, measurable standards for what your GenAI application should produce. For example, define expected answers for factual questions or desired formats for structured outputs."
+  },
+  {
+    icon: Users,
+    title: "Expert Knowledge Capture",
+    description: "Capture domain expertise by having subject matter experts define the correct outputs for complex scenarios, creating a knowledge base that can guide both development and evaluation."
+  },
+  {
+    icon: Shield,
+    title: "Quality Standards",
+    description: "Set explicit quality benchmarks for safety, accuracy, and compliance requirements. Expectations help ensure your AI meets organizational and regulatory standards."
+  },
+  {
+    icon: GitCompare,
+    title: "Model Comparison",
+    description: "Use expectations as a consistent baseline to compare different models, prompts, or configurations. This enables objective evaluation of which approach best meets your requirements."
+  }
+]} />
+
+## Core Structure
+
+Expectations are always created by human experts who understand the correct behavior for your AI system. The <APILink fn="mlflow.entities.Expectation">`Expectation`</APILink> object in MLflow provides a standard container for storing these ground truth values along with metadata about their creation. Expectations are associated with a Trace, or a particular Span in the Trace, allowing you to define expected behavior at any level of granularity.
+
+## Expectation Object Schema
+
+| Field                 | Type                       | Description                                                                                                                                                                                                                                                                                                                                               |
+| --------------------- | -------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
+| `name`                | `str`                      | A string identifying the specific aspect being defined as ground truth                                                                                                                                                                                                                                                                                    |
+| `value`               | `Any`                      | The expected value, which can be <br/><br/> <ul><li>Text responses (e.g., `"The capital of France is Paris"`)</li><li>Structured data (e.g., `{"category": "complaint", "priority": "high"}`)</li><li>Lists (e.g., `["doc_123", "doc_456"]` for expected retrieval results)</li><li>Any JSON-serializable value representing the desired output</li></ul> |
+| `source`              | `AssessmentSource`         | The source of the expectation, always of type `HUMAN` for expectations. The ID typically identifies the expert who defined the ground truth (e.g., email, username, or team identifier).                                                                                                                                                                  |
+| `metadata`            | `Optional[dict[str, str]]` | Optional key-value pairs providing context about the expectation, such as confidence level, annotation guidelines used, or version information.                                                                                                                                                                                                           |
+| `create_time_ms`      | `int`                      | The timestamp of when the expectation was created, in milliseconds.                                                                                                                                                                                                                                                                                       |
+| `last_update_time_ms` | `int`                      | The timestamp of when the expectation was last updated, in milliseconds.                                                                                                                                                                                                                                                                                  |
+| `trace_id`            | `str`                      | The ID of the trace that the expectation is attached to.                                                                                                                                                                                                                                                                                                  |
+| `span_id`             | `Optional[str]`            | The ID of the span that the expectation is attached to, if it targets a specific operation within the trace. For example, you can set expectations for what documents should be retrieved in a RAG application.                                                                                                                                           |
+
+## Expectation Examples
+
+**Expected Answer for Factual Question**
+
+```json
+{
+    "name": "expected_answer",
+    "value": "The capital of France is Paris. It has been the capital since 987 AD and is home to over 2 million people.",
+    "source": {
+        "source_type": "HUMAN",
+        "source_id": "geography_expert@company.com"
+    },
+    "metadata": {
+        "confidence": "high",
+        "reference": "Company knowledge base v2.1"
+    }
+}
+```
+
+**Expected Classification Output**
+
+```json
+{
+    "name": "expected_classification",
+    "value": {
+        "category": "customer_complaint",
+        "sentiment": "negative",
+        "priority": "high",
+        "department": "billing"
+    },
+    "source": {
+        "source_type": "HUMAN",
+        "source_id": "support_team_lead@company.com"
+    },
+    "metadata": {
+        "classification_version": "v3.2",
+        "based_on": "Historical ticket analysis"
+    }
+}
+```
+
+**Expected Document Retrieval for RAG System**
+
+```json
+{
+    "name": "expected_documents",
+    "value": ["policy_doc_2024_v3", "faq_billing_section", "terms_of_service_5.1"],
+    "source": {
+        "source_type": "HUMAN",
+        "source_id": "rag_specialist@company.com"
+    },
+    "metadata": {
+        "relevance_threshold": "0.85",
+        "expected_order": "by_relevance"
+    }
+}
+```
+
+## Key Differences from Feedback
+
+While both Expectations and Feedback are types of assessments in MLflow, they serve distinct purposes:
+
+| Aspect      | Expectations                      | Feedback                                |
+| ----------- | --------------------------------- | --------------------------------------- |
+| **Purpose** | Define what the AI should produce | Evaluate how well the AI performed      |
+| **Timing**  | Set before or during development  | Applied after AI generates output       |
+| **Source**  | Always from human experts         | Can be from humans, LLM judges, or code |
+| **Content** | Ground truth values               | Quality scores, pass/fail judgments     |
+| **Usage**   | Reference point for evaluation    | Actual evaluation results               |
+
+## Best Practices
+
+1. **Be Specific**: Define expectations that are clear and unambiguous. Avoid vague expectations that could be interpreted multiple ways.
+
+2. **Consider Edge Cases**: Include expectations for edge cases and error scenarios, not just happy path examples.
+
+3. **Version Your Standards**: Use metadata to track which version of guidelines or standards was used to create expectations.
+
+4. **Target Appropriate Granularity**: Use span-level expectations when you need to validate specific operations (like retrieval or parsing) within a larger workflow.
+
+5. **Maintain Consistency**: Ensure multiple experts use the same criteria when defining expectations for similar scenarios.
+
+## Integration with Evaluation
+
+Expectations work hand-in-hand with MLflow's evaluation capabilities:
+
+- **Automated Comparison**: Use expectations as the ground truth for automated evaluation metrics
+- **Human Review**: Compare actual outputs against expectations during manual review
+- **LLM Judge Evaluation**: Provide expectations as context to LLM judges for more accurate assessment
+- **Performance Tracking**: Monitor how well your system meets expectations over time
+
+## Next Steps
+
+<TilesGrid>
+  <TileCard
+    icon={Target}
+    iconSize={48}
+    title="Annotating Expectations"
+    description="Learn how to annotate ground truth expectations for your GenAI applications"
+    href="/genai/assessments/expectations"
+    linkText="Start annotating →"
+    containerHeight={64}
+  />
+  <TileCard
+    icon={FileText}
+    iconSize={48}
+    title="Expectations API Guide"
+    description="Complete reference for the expectations API with practical examples"
+    href="/genai/assessments/expectations"
+    linkText="View API docs →"
+    containerHeight={64}
+  />
+  <TileCard
+    icon={MessageSquare}
+    iconSize={48}
+    title="Feedback Integration"
+    description="Understand how expectations work with feedback for comprehensive evaluation"
+    href="/genai/tracing/concepts/feedback"
+    linkText="Learn about feedback →"
+    containerHeight={64}
+  />
+</TilesGrid>
---FILE---
@@ -4,7 +4,9 @@ import { APILink } from "@site/src/components/APILink";
 import ImageBox from "@site/src/components/ImageBox";
 import TabsWrapper from "@site/src/components/TabsWrapper";
 import FeatureHighlights from "@site/src/components/FeatureHighlights";
-import { ClipboardCheck, UserCheck, Bot, UsersRound } from "lucide-react";
+import TilesGrid from "@site/src/components/TilesGrid";
+import TileCard from "@site/src/components/TileCard";
+import { ClipboardCheck, UserCheck, Bot, UsersRound, MessageSquare, FileText, Target } from "lucide-react";
 import FeedbackArchitectureImageUrl from '@site/static/images/llms/tracing/schema/feedback_architecture.png';
 
 # Feedback Concepts
@@ -67,7 +69,7 @@ how they are created. Feedbacks are associated with a Trace, or a particular Spa
 | `error`               | `Optional[AssessmentError]` | An optional error associated with the feedback. This is used to indicate that the feedback was not processed successfully, for example, an exception from the LLM judge execution.                                                                                                                                                                                                                      |
 | `metadata`            | `Optional[dict[str, str]]`  | Optional key-value pairs associated with the feedback.                                                                                                                                                                                                                                                                                                                                                  |
 | `create_time_ms`      | `int`                       | The timestamp of when the feedback is created, in milliseconds.                                                                                                                                                                                                                                                                                                                                         |
-| `last_update_time_ms` | int                         | The timestamp of when the feedback is updated, in milliseconds.                                                                                                                                                                                                                                                                                                                                         |
+| `last_update_time_ms` | `int`                       | The timestamp of when the feedback is updated, in milliseconds.                                                                                                                                                                                                                                                                                                                                         |
 | `trace_id`            | `str`                       | The ID of the trace that the feedback is attached to.                                                                                                                                                                                                                                                                                                                                                   |
 | `span_id`             | `Optional[str]`             | The ID of the span that the feedback is attached to, if it is associated with a particular span in the trace. For example, you can give a feedback to the specific retriever output in the RAG application.                                                                                                                                                                                             |
 
@@ -121,3 +123,35 @@ how they are created. Feedbacks are associated with a Trace, or a particular Spa
     }
 }
 ```
+
+## Next Steps
+
+<TilesGrid>
+  <TileCard
+    icon={FileText}
+    iconSize={48}
+    title="Feedback Guide"
+    description="Complete guide for using mlflow.log_feedback with practical examples and code samples"
+    href="/genai/assessments/feedback"
+    linkText="View the feedback guide →"
+    containerHeight={64}
+  />
+  <TileCard
+    icon={MessageSquare}
+    iconSize={48}
+    title="Expectations Concepts"
+    description="Learn how to define ground truth expectations for comprehensive evaluation"
+    href="/genai/tracing/concepts/expectations"
+    linkText="Learn about expectations →"
+    containerHeight={64}
+  />
+  <TileCard
+    icon={Target}
+    iconSize={48}
+    title="Ground Truth Expectations"
+    description="Understand how to define expected outputs for comprehensive evaluation"
+    href="/genai/assessments/expectations"
+    linkText="Learn about expectations →"
+    containerHeight={64}
+  />
+</TilesGrid>
---FILE---
@@ -1,156 +0,0 @@
-import { APILink } from "@site/src/components/APILink";
-
-# Advanced Trace Quality Review
-
-Traces contain rich information beyond debugging that can drive systematic quality improvements in your GenAI applications. This guide shows advanced techniques for analyzing trace patterns, extracting evaluation datasets from production data, and measuring the impact of quality improvements using programmatic analysis.
-
-## Analyzing Trace Patterns for Quality Insights
-
-Traces provide detailed insights into how your application processes user requests, allowing you to identify patterns of quality issues and opportunities for improvement. The MLflow UI offers basic filtering and visualization, but programmatic analysis unlocks deeper insights into quality patterns.
-
-### Quantitative Analysis with Programmatic Queries
-
-When you need to understand what characteristics lead to quality issues, you can search for traces with specific patterns and analyze their common attributes. Using the search API makes it easy to perform complex analysis on large sets of traces:
-
-```python
-import mlflow
-import pandas as pd
-
-# Search for traces with potential quality issues using tags
-traces_df = mlflow.search_traces(
-    filter_string="tag.quality_score < 0.7",
-    max_results=100,
-    extract_fields=[
-        "span.end_time",
-        "span.inputs.messages",
-        "span.outputs.choices",
-        "span.attributes.usage.total_tokens",
-    ],
-)
-
-# Analyze patterns - check if quality issues correlate with token usage
-if not traces_df.empty and "span.attributes.usage.total_tokens" in traces_df.columns:
-    correlation = traces_df["span.attributes.usage.total_tokens"].corr(
-        traces_df["tag.quality_score"]
-    )
-    print(f"Correlation between token usage and quality: {correlation}")
-```
-
-### Qualitative Analysis Through Trace Comparison
-
-Beyond quantitative metrics, examining individual traces helps identify qualitative patterns. Review traces that represent common failure modes by examining the inputs that led to low-quality outputs and looking for patterns in how your application handled these cases.
-
-Compare high-quality versus low-quality traces to understand what differs in how your application processes different inputs. Are there specific types of queries that consistently lead to quality issues? This analysis helps identify missing context or faulty reasoning patterns.
-
-## Building Evaluation Datasets from Production Traces
-
-Once you've identified representative traces, you can curate them into evaluation datasets for systematic testing. Production traces represent real user interactions and edge cases that synthetic datasets often miss.
-
-### Extracting Representative Traces
-
-The key to building useful evaluation datasets is selecting traces that represent important test cases and the diversity of real user interactions:
-
-```python
-import mlflow
-import pandas as pd
-
-# Query traces that represent important test cases
-traces_df = mlflow.search_traces(
-    filter_string="trace.timestamp > '2023-07-01'",
-    max_results=500,
-    extract_fields=["span.inputs.messages", "span.outputs.choices"],
-)
-
-# Prepare dataset format
-eval_data = []
-for _, row in traces_df.iterrows():
-    # Extract user query from messages
-    messages = row["span.inputs.messages"]
-    user_query = next(
-        (msg["content"] for msg in messages if msg["role"] == "user"), None
-    )
-
-    # Extract model response
-    response = (
-        row["span.outputs.choices"][0]["message"]["content"]
-        if row["span.outputs.choices"]
-        else None
-    )
-
-    if user_query and response:
-        eval_data.append({"input": user_query, "output": response})
-
-# Create evaluation dataset
-eval_df = pd.DataFrame(eval_data)
-eval_df.to_csv("evaluation_dataset.csv", index=False)
-```
-
-### Adding Ground Truth and Quality Indicators
-
-After extracting the basic input-output pairs, enhance your dataset with ground truth or expected outputs. Include quality indicators or specific aspects to evaluate, and consider leveraging domain experts to review and annotate the dataset for more comprehensive evaluation.
-
-### Registering the Dataset with MLflow
-
-Once you have prepared your evaluation dataset, register it with MLflow for systematic tracking and reuse:
-
-```python
-import mlflow
-
-# Log the evaluation dataset for tracking and reuse
-with mlflow.start_run() as run:
-    mlflow.log_artifact("evaluation_dataset.csv", "evaluation_datasets")
-    mlflow.log_param("dataset_size", len(eval_df))
-    mlflow.log_param("data_source", "production_traces")
-```
-
-## Implementing Targeted Improvements
-
-With identified issues and evaluation datasets in hand, you can make targeted improvements to address specific quality patterns discovered through trace analysis.
-
-### Prompt Engineering Based on Trace Insights
-
-Refine system prompts to address specific failure patterns identified in your trace analysis. Add more explicit guidelines for handling edge cases, include examples that demonstrate how to handle problematic inputs, and adjust the tone or style to better meet user expectations.
-
-Add guardrails to prevent common quality issues by implementing validation steps in your application logic and adding post-processing to check outputs before presenting them to users.
-
-### Application Architecture Improvements
-
-If your application uses retrieval mechanisms, enhance them when relevant documents aren't being found. Examine retrieval spans in traces to see what's being retrieved, improve embedding models or retrieval algorithms, and consider chunking strategies if document segments are suboptimal.
-
-For complex decision processes, add reasoning steps by breaking down complex tasks into multiple spans, implementing chain-of-thought or other reasoning techniques, and adding verification steps for critical outputs.
-
-## Measuring Quality Improvements
-
-After implementing changes, use MLflow to measure their impact through systematic evaluation and production monitoring.
-
-### Production Monitoring After Improvements
-
-Monitor production traces after deploying improvements by setting up dashboards to track quality metrics over time, monitoring for regressions or unexpected behavior, and continuously collecting new traces to identify emerging issues.
-
-This systematic approach ensures that your improvements have measurable impact and helps identify any unintended consequences of the changes.
-
-## Integration with Quality Improvement Workflows
-
-Advanced trace analysis becomes most valuable when integrated into systematic quality improvement processes. Use trace insights to identify improvement opportunities, implement targeted changes, and measure their effectiveness through continued trace analysis.
-
-Consider setting up automated analysis pipelines that regularly examine trace patterns, flag quality degradations, and generate evaluation datasets from new production interactions. This creates a continuous feedback loop where your production data directly informs quality improvements.
-
-## Next Steps
-
-**[Search Traces](/genai/tracing/search-traces)**: Master advanced filtering and querying techniques for trace analysis
-
-**[Collect User Feedback](/genai/tracing/collect-user-feedback)**: Set up structured feedback collection for quality assessment
-
-**[Production Monitoring](/genai/tracing/prod-tracing)**: Implement comprehensive production observability
-
-**[GenAI Evaluation](/genai/eval-monitor)**: Use systematic evaluation frameworks for quality assessment
-
-:::tip
-Quality improvement is most effective when based on real production data. Use trace analysis to identify actual user pain points rather than hypothetical issues, and measure improvements using the same trace data to ensure your changes have real impact.
-:::
-
-## Summary
-
-Advanced trace quality review enables data-driven quality improvements through systematic analysis of production interactions. By analyzing trace patterns through both quantitative metrics and qualitative examination, you can identify common failure modes and quality issues that impact user experience.
-
-Building evaluation datasets from real traces ensures your testing reflects actual usage patterns rather than synthetic scenarios, while systematic evaluation using MLflow provides concrete measurement of quality improvements. This approach transforms traces from debugging tools into a comprehensive quality intelligence system for continuous improvement of your GenAI applications.
---FILE---
@@ -1,6 +1,9 @@
 import { APILink } from "@site/src/components/APILink";
 import Tabs from "@theme/Tabs";
 import TabItem from "@theme/TabItem";
+import TilesGrid from "@site/src/components/TilesGrid";
+import TileCard from "@site/src/components/TileCard";
+import { Globe, Search, TrendingUp } from "lucide-react";
 
 # Track Users & Sessions
 
@@ -267,10 +270,26 @@ The combination of standard MLflow metadata (`mlflow.trace.user` and `mlflow.tra
 
 ## Next Steps
 
-**[Track Environments & Context](/genai/tracing/track-environments-context)**: Add deployment and version context to your traces
-
-**[Search Traces](/genai/tracing/search-traces)**: Master advanced filtering techniques for user and session analysis
-
-**[Quality Analysis](/genai/tracing/quality-with-traces)**: Use user and session data to improve application quality
-
-**[Production Monitoring](/genai/tracing/prod-tracing)**: Set up comprehensive production observability with user context
+<TilesGrid>
+  <TileCard
+    icon={Globe}
+    title="Track Environments & Context"
+    description="Add deployment and version context to your traces"
+    href="/genai/tracing/track-environments-context"
+    linkText="Track context →"
+  />
+  <TileCard
+    icon={Search}
+    title="Search Traces"
+    description="Master advanced filtering techniques for user and session analysis"
+    href="/genai/tracing/search-traces"
+    linkText="Learn search →"
+  />
+  <TileCard
+    icon={TrendingUp}
+    title="Production Monitoring"
+    description="Set up comprehensive production observability with user context"
+    href="/genai/tracing/prod-tracing"
+    linkText="Monitor production →"
+  />
+</TilesGrid>
---FILE---
@@ -154,6 +154,11 @@ const sidebarsGenAI: SidebarsConfig = {
               id: 'tracing/concepts/feedback',
               label: 'Feedback',
             },
+            {
+              type: 'doc',
+              id: 'tracing/concepts/expectations',
+              label: 'Expectations',
+            },
           ],
         },
         {
@@ -180,11 +185,6 @@ const sidebarsGenAI: SidebarsConfig = {
               id: 'tracing/attach-tags/index',
               label: 'Trace Tagging',
             },
-            {
-              type: 'doc',
-              id: 'tracing/quality-with-traces',
-              label: 'Using Traces for Quality Improvement',
-            },
             {
               type: 'doc',
               id: 'tracing/observe-with-traces/delete-traces',
@@ -246,6 +246,16 @@ const sidebarsGenAI: SidebarsConfig = {
       label: 'Evaluate & Monitor',
       className: 'sidebar-top-level-category',
       items: [
+        {
+          type: 'doc',
+          id: 'assessments/feedback',
+          label: 'Feedback Collection',
+        },
+        {
+          type: 'doc',
+          id: 'assessments/expectations',
+          label: 'Ground Truth Expectations',
+        },
         {
           type: 'doc',
           id: 'eval-monitor/llm-evaluation',
---FILE---
@@ -59,6 +59,13 @@
   margin: 0;
 }
 
+/* Dark mode styles */
+[data-theme='dark'] .conceptCard {
+  border: none;
+  background: transparent;
+  box-shadow: none;
+}
+
 /* Responsive design */
 @media (min-width: 768px) {
   .conceptGrid {
@@ -69,6 +76,7 @@
 
 @media (min-width: 1024px) {
   .conceptGrid {
+    grid-template-columns: repeat(3, 1fr);
     gap: 2rem;
   }
 
---FILE---
@@ -13,7 +13,7 @@
 .tileCard:hover {
   transform: translateY(-4px);
   box-shadow: var(--ifm-shadow-tile-hover);
-  border-color: #0194e2;
+  border-color: var(--ifm-color-primary);
   opacity: 1;
 }
 
@@ -27,7 +27,7 @@
   display: flex;
   justify-content: center;
   align-items: center;
-  color: #0194e2;
+  color: var(--ifm-color-primary);
 }
 
 .tileCard h3 {
@@ -47,15 +47,15 @@
   display: inline-flex;
   align-items: center;
   gap: 0.5rem;
-  color: #0194e2;
+  color: var(--ifm-link-color);
   text-decoration: none;
   font-weight: 500;
   font-size: 0.9rem;
   transition: color 0.2s ease;
 }
 
 .tileLink:hover {
-  color: #0066cc;
+  color: var(--ifm-link-hover-color);
   text-decoration: none;
 }
 
---FILE---
@@ -0,0 +1,64 @@
+import React, { useState } from 'react';
+import { LucideIcon, ChevronDown, ChevronUp } from 'lucide-react';
+import styles from './styles.module.css';
+import ImageBox from '../ImageBox';
+
+interface WorkflowStep {
+  title: string;
+  description: string;
+  icon?: LucideIcon;
+}
+
+interface WorkflowStepsProps {
+  steps: WorkflowStep[];
+  title?: string;
+  screenshot?: {
+    src: string;
+    alt: string;
+    width?: string;
+  };
+  defaultExpanded?: boolean;
+}
+
+const WorkflowSteps: React.FC<WorkflowStepsProps> = ({ steps, title, screenshot, defaultExpanded = false }) => {
+  const [isExpanded, setIsExpanded] = useState(defaultExpanded);
+
+  return (
+    <div className={styles.workflowContainer}>
+      {title && <h3 className={styles.workflowTitle}>{title}</h3>}
+      {screenshot && (
+        <div className={styles.screenshotContainer}>
+          <ImageBox src={screenshot.src} alt={screenshot.alt} width={screenshot.width || '90%'} />
+        </div>
+      )}
+      <div className={styles.stepsHeader}>
+        <button className={styles.toggleButton} onClick={() => setIsExpanded(!isExpanded)} aria-expanded={isExpanded}>
+          <span className={styles.toggleText}>
+            {isExpanded ? 'Hide' : 'Show'} Step-by-Step Instructions ({steps.length} steps)
+          </span>
+          {isExpanded ? <ChevronUp size={20} /> : <ChevronDown size={20} />}
+        </button>
+      </div>
+      {isExpanded && (
+        <div className={styles.stepsContainer}>
+          {steps.map((step, index) => (
+            <div key={index} className={styles.stepItem}>
+              <div className={styles.stepIndicator}>
+                <div className={styles.stepNumber}>
+                  {step.icon ? <step.icon size={16} /> : <span className={styles.stepNumberText}>{index + 1}</span>}
+                </div>
+                {index < steps.length - 1 && <div className={styles.stepConnector} />}
+              </div>
+              <div className={styles.stepContent}>
+                <h4 className={styles.stepTitle}>{step.title}</h4>
+                <p className={styles.stepDescription}>{step.description}</p>
+              </div>
+            </div>
+          ))}
+        </div>
+      )}
+    </div>
+  );
+};
+
+export default WorkflowSteps;
---FILE---
@@ -0,0 +1,198 @@
+.workflowContainer {
+  margin: 2rem 0;
+}
+
+.workflowTitle {
+  font-size: 1.25rem;
+  margin-bottom: 2rem;
+  color: var(--ifm-color-emphasis-900);
+  text-align: center;
+  font-weight: 600;
+}
+
+/* Layout containers */
+.workflowStandalone {
+  display: block;
+}
+
+.stepsContainer {
+  display: flex;
+  flex-direction: column;
+  gap: 0;
+  max-width: 700px;
+  margin: 0 auto;
+}
+
+.screenshotContainer {
+  display: flex;
+  justify-content: center;
+  align-items: flex-start;
+  padding: 1.5rem;
+  background: var(--ifm-background-surface-color);
+  border-radius: 12px;
+  border: 1px solid var(--ifm-color-emphasis-200);
+  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
+  margin-bottom: 1rem;
+  max-width: 900px;
+  margin-left: auto;
+  margin-right: auto;
+}
+
+.stepsHeader {
+  margin-bottom: 1rem;
+  max-width: 900px;
+  margin-left: auto;
+  margin-right: auto;
+  display: flex;
+  justify-content: center;
+  align-items: center;
+}
+
+.toggleButton {
+  display: flex;
+  align-items: center;
+  justify-content: space-between;
+  width: 85%;
+  padding: 1rem 1.5rem;
+  background: var(--ifm-background-surface-color);
+  border: 2px solid var(--ifm-color-emphasis-300);
+  border-radius: 8px;
+  cursor: pointer;
+  transition: all 0.2s ease;
+  font-size: 1rem;
+  font-weight: 500;
+  color: var(--ifm-color-emphasis-800);
+  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.05);
+}
+
+.toggleButton:hover {
+  background: var(--ifm-color-emphasis-100);
+  border-color: var(--ifm-color-primary);
+  color: var(--ifm-color-primary);
+}
+
+.toggleButton:focus {
+  outline: 2px solid var(--ifm-color-primary);
+  outline-offset: 2px;
+}
+
+.toggleText {
+  flex: 1;
+  text-align: left;
+}
+
+.screenshotImage {
+  max-width: 100%;
+  height: auto;
+  border-radius: 8px;
+  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
+}
+
+.stepItem {
+  display: flex;
+  align-items: flex-start;
+  gap: 1rem;
+  position: relative;
+}
+
+.stepIndicator {
+  display: flex;
+  flex-direction: column;
+  align-items: center;
+  flex-shrink: 0;
+  position: relative;
+}
+
+.stepNumber {
+  display: flex;
+  align-items: center;
+  justify-content: center;
+  width: 32px;
+  height: 32px;
+  border-radius: 50%;
+  background: var(--ifm-color-primary);
+  color: white;
+  font-weight: 600;
+  font-size: 0.9rem;
+  margin-bottom: 0.5rem;
+  z-index: 2;
+  position: relative;
+}
+
+.stepNumberText {
+  line-height: 1;
+}
+
+.stepConnector {
+  width: 2px;
+  height: 3rem;
+  background: var(--ifm-color-primary-lightest);
+  margin-top: -0.5rem;
+  margin-bottom: 0.5rem;
+}
+
+.stepContent {
+  flex: 1;
+  padding-bottom: 2rem;
+}
+
+.stepTitle {
+  font-size: 1.1rem;
+  font-weight: 600;
+  margin: 0 0 0.5rem 0;
+  color: var(--ifm-color-emphasis-900);
+  line-height: 1.3;
+}
+
+.stepDescription {
+  color: var(--ifm-color-emphasis-700);
+  font-size: 0.95rem;
+  line-height: 1.6;
+  margin: 0;
+}
+
+/* Remove connector from last step */
+.stepItem:last-child .stepConnector {
+  display: none;
+}
+
+.stepItem:last-child .stepContent {
+  padding-bottom: 0;
+}
+
+/* Responsive design */
+@media (max-width: 768px) {
+  .screenshotContainer {
+    padding: 1rem;
+    margin-bottom: 1rem;
+  }
+
+  .toggleButton {
+    padding: 0.75rem 1rem;
+    font-size: 0.9rem;
+    width: 85%;
+  }
+
+  .stepsContainer {
+    max-width: 100%;
+    padding: 0 1rem;
+  }
+
+  .stepContent {
+    padding-bottom: 1.5rem;
+  }
+
+  .stepNumber {
+    width: 28px;
+    height: 28px;
+    font-size: 0.85rem;
+  }
+
+  .stepTitle {
+    font-size: 1rem;
+  }
+
+  .stepDescription {
+    font-size: 0.9rem;
+  }
+}
---FILE---
@@ -0,0 +1 @@
+../../LICENSE.txt
\ No newline at end of file
---FILE---
@@ -0,0 +1 @@
+../../MANIFEST.in
\ No newline at end of file
---FILE---
@@ -14,8 +14,8 @@
 
 ```sh
 # If you have a local clone of the repository
-pip install ./skinny
+pip install ./libs/skinny
 
 # If you want to install the latest version from GitHub
-pip install git+https://github.com/mlflow/mlflow.git#subdirectory=skinny
+pip install git+https://github.com/mlflow/mlflow.git#subdirectory=libs/skinny
 ```
---FILE---
@@ -0,0 +1 @@
+../../LICENSE.txt
\ No newline at end of file
---FILE---
@@ -0,0 +1 @@
+../../MANIFEST.in
\ No newline at end of file
---FILE---
@@ -42,7 +42,7 @@ pip install mlflow-tracing
 To install from the source code, run the following command:
 
 ```bash
-pip install git+https://github.com/mlflow/mlflow.git#subdirectory=packages/tracing
+pip install git+https://github.com/mlflow/mlflow.git#subdirectory=libs/tracing
 ```
 
 > **NOTE:** It is **not** recommended to co-install this package with the full MLflow package together, as it may cause version mismatches issues.
---FILE---
@@ -0,0 +1 @@
+../../mlflow
\ No newline at end of file
---FILE---
@@ -4,7 +4,7 @@ build-backend = "setuptools.build_meta"
 
 [project]
 name = "mlflow-tracing"
-version = "2.21.3.dev0"
+version = "3.1.3.dev0"
 description = "MLflow Tracing SDK is an open-source, lightweight Python package that only includes the minimum set of dependencies and functionality to instrument your code/models/agents with MLflow Tracing."
 readme = "README.md"
 keywords = ["mlflow", "ai", "databricks", "observability", "monitoring"]
@@ -22,11 +22,11 @@ classifiers = [
 ]
 requires-python = ">=3.10"
 dependencies = [
-  "cachetools<6,>=5.0.0",
+  "cachetools<7,>=5.0.0",
   "databricks-sdk<1,>=0.20.0",
   "opentelemetry-api<3,>=1.9.0",
   "opentelemetry-sdk<3,>=1.9.0",
-  "packaging<25",
+  "packaging<26",
   "protobuf<7,>=3.12.0",
   "pydantic<3,>=1.10.8",
 ]
---FILE---
@@ -3,9 +3,13 @@ Package: mlflow
 Title: Interface to 'MLflow'
 Version: 3.1.3
 Authors@R: 
-    c(person(given = "Matei",
-             family = "Zaharia",
+    c(person(given = "Ben",
+             family = "Wilson",
              role = c("aut", "cre"),
+             email = "benjamin.wilson@databricks.com"),
+      person(given = "Matei",
+             family = "Zaharia",
+             role = "aut",
              email = "matei@databricks.com"),
       person(given = "Javier",
              family = "Luraschi",
@@ -18,7 +22,6 @@ Authors@R:
              comment = c(ORCID = "0000-0001-7803-7901")),
       person(family = "RStudio",
              role = "cph"))
-Maintainer: Ben Wilson <benjamin.wilson@databricks.com>
 Description: R interface to 'MLflow', open source platform for
     the complete machine learning life cycle, see <https://mlflow.org/>.
     This package supports installing 'MLflow', tracking experiments,
---FILE---
@@ -17,10 +17,11 @@ Useful links:
 
 }
 \author{
-\strong{Maintainer}: Matei Zaharia \email{matei@databricks.com}
+\strong{Maintainer}: Ben Wilson \email{benjamin.wilson@databricks.com}
 
 Authors:
 \itemize{
+  \item Matei Zaharia \email{matei@databricks.com}
   \item Javier Luraschi \email{jluraschi@gmail.com}
   \item Kevin Kuo \email{kevin.kuo@rstudio.com} (\href{https://orcid.org/0000-0001-7803-7901}{ORCID})
 }
---FILE---
@@ -52,6 +52,7 @@ class Assessment(_MlflowObject):
     #   assessment to a trace in the backend eventually.
     #   https://docs.databricks.com/aws/en/generative-ai/agent-evaluation/custom-metrics#-metric-decorator
     trace_id: Optional[str] = None
+    run_id: Optional[str] = None
     rationale: Optional[str] = None
     metadata: Optional[dict[str, str]] = None
     span_id: Optional[str] = None
@@ -75,6 +76,8 @@ class Assessment(_MlflowObject):
     valid: Optional[bool] = None
 
     def __post_init__(self):
+        from mlflow.tracing.constant import AssessmentMetadataKey
+
         if (self.expectation is not None) + (self.feedback is not None) != 1:
             raise MlflowException.invalid_parameter_value(
                 "Exactly one of `expectation` or `feedback` should be specified.",
@@ -104,6 +107,13 @@ def __post_init__(self):
                 "`source` must be an instance of `AssessmentSource`. "
                 f"Got {type(self.source)} instead."
             )
+        # Extract and set run_id from metadata but don't modify the proto representation
+        if (
+            self.run_id is None
+            and self.metadata
+            and AssessmentMetadataKey.SOURCE_RUN_ID in self.metadata
+        ):
+            self.run_id = self.metadata[AssessmentMetadataKey.SOURCE_RUN_ID]
 
     def to_proto(self):
         assessment = ProtoAssessment()
@@ -129,7 +139,8 @@ def to_proto(self):
             assessment.feedback.CopyFrom(self.feedback.to_proto())
 
         if self.metadata:
-            assessment.metadata.update(self.metadata)
+            for key, value in self.metadata.items():
+                assessment.metadata[key] = str(value)
         if self.overrides:
             assessment.overrides = self.overrides
         if self.valid is not None:
---FILE---
@@ -20,10 +20,16 @@ class AssessmentSource(_MlflowObject):
 
     Args:
         source_type: The type of the assessment source. Must be one of the values in
-            the AssessmentSourceType enum.
+            the AssessmentSourceType enum or an instance of the enumerator value.
         source_id: An identifier for the source, e.g. user ID or LLM judge ID. If not
             provided, the default value "default" is used.
 
+    Note:
+
+    The legacy AssessmentSourceType "AI_JUDGE" is deprecated and will be resolved as
+    "LLM_JUDGE". You will receive a warning if using this deprecated value. This legacy
+    term will be removed in a future version of MLflow.
+
     Example:
 
     Human annotation can be represented with a source type of "HUMAN":
@@ -34,7 +40,7 @@ class AssessmentSource(_MlflowObject):
         from mlflow.entities.assessment import AssessmentSource, AssessmentSourceType
 
         source = AssessmentSource(
-            source_type=AssessmentSourceType.HUMAN,
+            source_type=AssessmentSourceType.HUMAN,  # or "HUMAN"
             source_id="bob@example.com",
         )
 
@@ -46,7 +52,7 @@ class AssessmentSource(_MlflowObject):
         from mlflow.entities.assessment import AssessmentSource, AssessmentSourceType
 
         source = AssessmentSource(
-            source_type=AssessmentSourceType.LLM_JUDGE,
+            source_type=AssessmentSourceType.LLM_JUDGE,  # or "LLM_JUDGE"
             source_id="gpt-4o-mini",
         )
 
@@ -58,7 +64,7 @@ class AssessmentSource(_MlflowObject):
         from mlflow.entities.assessment import AssessmentSource, AssessmentSourceType
 
         source = AssessmentSource(
-            source_type=AssessmentSourceType.CODE,
+            source_type=AssessmentSourceType.CODE,  # or "CODE"
             source_id="repo/evaluation_script.py",
         )
 
@@ -97,6 +103,56 @@ def from_proto(cls, proto):
 
 @experimental(version="2.21.0")
 class AssessmentSourceType:
+    """
+    Enumeration and validator for assessment source types.
+
+    This class provides constants for valid assessment source types and handles validation
+    and standardization of source type values. It supports both direct constant access and
+    instance creation with string validation.
+
+    The class automatically handles:
+    - Case-insensitive string inputs (converts to uppercase)
+    - Deprecation warnings for legacy values (AI_JUDGE → LLM_JUDGE)
+    - Validation of source type values
+
+    Available source types:
+        - HUMAN: Assessment performed by a human evaluator
+        - LLM_JUDGE: Assessment performed by an LLM-as-a-judge (e.g., GPT-4)
+        - CODE: Assessment performed by deterministic code/heuristics
+        - SOURCE_TYPE_UNSPECIFIED: Default when source type is not specified
+
+    Note:
+        The legacy "AI_JUDGE" type is deprecated and automatically converted to "LLM_JUDGE"
+        with a deprecation warning. This ensures backward compatibility while encouraging
+        migration to the new terminology.
+
+    Example:
+        Using class constants directly:
+
+        .. code-block:: python
+
+            from mlflow.entities.assessment import AssessmentSource, AssessmentSourceType
+
+            # Direct constant usage
+            source = AssessmentSource(source_type=AssessmentSourceType.LLM_JUDGE, source_id="gpt-4")
+
+        String validation through instance creation:
+
+        .. code-block:: python
+
+            # String input - case insensitive
+            source = AssessmentSource(
+                source_type="llm_judge",  # Will be standardized to "LLM_JUDGE"
+                source_id="gpt-4",
+            )
+
+            # Deprecated value - triggers warning
+            source = AssessmentSource(
+                source_type="AI_JUDGE",  # Warning: converts to "LLM_JUDGE"
+                source_id="gpt-4",
+            )
+    """
+
     SOURCE_TYPE_UNSPECIFIED = "SOURCE_TYPE_UNSPECIFIED"
     LLM_JUDGE = "LLM_JUDGE"
     AI_JUDGE = "AI_JUDGE"  # Deprecated, use LLM_JUDGE instead
---FILE---
@@ -169,7 +169,7 @@ def model_to_completions(cls, resp, config):
             choices=[
                 completions.Choice(
                     index=idx,
-                    text=c["message"]["content"],
+                    text=c.get("message", {}).get("content") or c.get("text") or "",
                     finish_reason=c["finish_reason"],
                 )
                 for idx, c in enumerate(resp["choices"])
---FILE---
@@ -631,7 +631,7 @@ langchain:
       # Some dependencies above includes 'mlflow-skinny' but not full 'mlflow', such as databricks-vectorsearch.
       # This causes installation of mlflow-skinny from stable version, while 'mlflow' points to the dev version,
       # resulting in a weird module conflict issue.
-      pip install './skinny'
+      pip install './libs/skinny'
       # Run all langchain tests except autologging
       pytest tests/langchain --ignore tests/langchain/test_langchain_autolog.py
       # test both pydantic v1 and v2
---FILE---
@@ -68,6 +68,9 @@
 RUN curl --fail -L https://repo.anaconda.com/miniconda/Miniconda3-latest-Linux-x86_64.sh > miniconda.sh
 RUN bash ./miniconda.sh -b -p /miniconda && rm ./miniconda.sh
 ENV PATH="/miniconda/bin:$PATH"
+# Remove default channels to avoid `CondaToSNonInteractiveError`.
+# See https://github.com/mlflow/mlflow/pull/16752 for more details.
+RUN conda config --system --remove channels defaults && conda config --system --add channels conda-forge
 """  # noqa: E501
 
 
---FILE---
@@ -19,8 +19,11 @@
 from google.protobuf.json_format import ParseError
 
 from mlflow.entities import (
+    Assessment,
     DatasetInput,
+    Expectation,
     ExperimentTag,
+    Feedback,
     FileInfo,
     Metric,
     Param,
@@ -89,9 +92,11 @@
     UpdateRegisteredModel,
 )
 from mlflow.protos.service_pb2 import (
+    CreateAssessment,
     CreateExperiment,
     CreateLoggedModel,
     CreateRun,
+    DeleteAssessment,
     DeleteExperiment,
     DeleteExperimentTag,
     DeleteLoggedModel,
@@ -102,6 +107,7 @@
     DeleteTraceTag,
     EndTrace,
     FinalizeLoggedModel,
+    GetAssessmentRequest,
     GetExperiment,
     GetExperimentByName,
     GetLoggedModel,
@@ -134,6 +140,7 @@
     SetTraceTag,
     StartTrace,
     StartTraceV3,
+    UpdateAssessment,
     UpdateExperiment,
     UpdateRun,
 )
@@ -2892,6 +2899,97 @@ def get_trace_artifact_handler():
     return _response_with_file_attachment_headers(TRACE_DATA_FILE_NAME, file_sender_response)
 
 
+# Assessments API handlers
+@catch_mlflow_exception
+@_disable_if_artifacts_only
+def _create_assessment(trace_id):
+    """
+    A request handler for `POST /mlflow/traces/{assessment.trace_id}/assessments`
+    to create a new assessment.
+    """
+    request_message = _get_request_message(
+        CreateAssessment(),
+        schema={
+            "assessment": [_assert_required],
+        },
+    )
+
+    assessment = Assessment.from_proto(request_message.assessment)
+    assessment.trace_id = trace_id
+    created_assessment = _get_tracking_store().create_assessment(assessment)
+
+    response_message = CreateAssessment.Response(assessment=created_assessment.to_proto())
+    return _wrap_response(response_message)
+
+
+@catch_mlflow_exception
+@_disable_if_artifacts_only
+def _get_assessment(trace_id, assessment_id):
+    """
+    A request handler for `GET /mlflow/traces/{trace_id}/assessments/{assessment_id}`
+    to get an assessment.
+    """
+    assessment = _get_tracking_store().get_assessment(trace_id, assessment_id)
+
+    response_message = GetAssessmentRequest.Response(assessment=assessment.to_proto())
+    return _wrap_response(response_message)
+
+
+@catch_mlflow_exception
+@_disable_if_artifacts_only
+def _update_assessment(trace_id, assessment_id):
+    """
+    A request handler for `PATCH /mlflow/traces/{trace_id}/assessments/{assessment_id}`
+    to update an assessment.
+    """
+    request_message = _get_request_message(
+        UpdateAssessment(),
+        schema={
+            "assessment": [_assert_required],
+            "update_mask": [_assert_required],
+        },
+    )
+
+    assessment_proto = request_message.assessment
+    update_mask = request_message.update_mask
+
+    kwargs = {}
+
+    for path in update_mask.paths:
+        if path == "assessment_name":
+            kwargs["name"] = assessment_proto.assessment_name
+        elif path == "expectation":
+            kwargs["expectation"] = Expectation.from_proto(assessment_proto)
+        elif path == "feedback":
+            kwargs["feedback"] = Feedback.from_proto(assessment_proto)
+        elif path == "rationale":
+            kwargs["rationale"] = assessment_proto.rationale
+        elif path == "metadata":
+            kwargs["metadata"] = dict(assessment_proto.metadata)
+        elif path == "valid":
+            kwargs["valid"] = assessment_proto.valid
+
+    updated_assessment = _get_tracking_store().update_assessment(
+        trace_id=trace_id, assessment_id=assessment_id, **kwargs
+    )
+
+    response_message = UpdateAssessment.Response(assessment=updated_assessment.to_proto())
+    return _wrap_response(response_message)
+
+
+@catch_mlflow_exception
+@_disable_if_artifacts_only
+def _delete_assessment(trace_id, assessment_id):
+    """
+    A request handler for `DELETE /mlflow/traces/{trace_id}/assessments/{assessment_id}`
+    to delete an assessment.
+    """
+    _get_tracking_store().delete_assessment(trace_id, assessment_id)
+
+    response_message = DeleteAssessment.Response()
+    return _wrap_response(response_message)
+
+
 # Deprecated MLflow Tracing APIs. Kept for backward compatibility but do not use.
 
 
@@ -3266,7 +3364,13 @@ def _convert_path_parameter_to_flask_format(path):
     not understand it. Instead, we need to specify it with a different format,
     like /mlflow/trace/<request_id>.
     """
-    return re.sub(r"{(\w+)}", r"<\1>", path)
+    # Handle simple parameters like {trace_id}
+    path = re.sub(r"{(\w+)}", r"<\1>", path)
+
+    # Handle Databricks-specific syntax like {assessment.trace_id} -> <trace_id>
+    # This is needed because Databricks can extract trace_id from request body,
+    # but Flask needs it in the URL path
+    return re.sub(r"{assessment\.trace_id}", r"<trace_id>", path)
 
 
 def get_handler(request_class):
@@ -3374,6 +3478,11 @@ def get_endpoints(get_handler=get_handler):
     DeleteTraces: _delete_traces,
     SetTraceTag: _set_trace_tag,
     DeleteTraceTag: _delete_trace_tag,
+    # Assessment APIs
+    CreateAssessment: _create_assessment,
+    GetAssessmentRequest: _get_assessment,
+    UpdateAssessment: _update_assessment,
+    DeleteAssessment: _delete_assessment,
     # Legacy MLflow Tracing V2 APIs. Kept for backward compatibility but do not use.
     StartTrace: _deprecated_start_trace_v2,
     EndTrace: _deprecated_end_trace_v2,
---FILE---
@@ -1,6 +1,6 @@
 import React, { type ComponentType, useMemo } from 'react';
-import type { Components, Options } from 'react-markdown-10';
-import ReactMarkdown from 'react-markdown-10';
+import type { Components, Options, UrlTransform } from 'react-markdown-10';
+import ReactMarkdown, { defaultUrlTransform } from 'react-markdown-10';
 import remarkGfm from 'remark-gfm-4';
 
 import { TableCell, Typography, useDesignSystemTheme } from '@databricks/design-system';
@@ -10,13 +10,25 @@ import { CodeSnippet, SnippetCopyAction } from '@databricks/web-shared/snippet';
 import { TableRenderer, VirtualizedTableCell, VirtualizedTableRow } from './TableRenderer';
 import type { ReactMarkdownComponent, ReactMarkdownComponents, ReactMarkdownProps } from './types';
 
+/**
+ * NOTE: react-markdown sanitizes urls by default, including `data:` urls, with the `urlTransform` prop, documented here: https://github.com/remarkjs/react-markdown?tab=readme-ov-file#defaulturltransformurl
+ * It uses `micromark-util-sanitize-uri` package under the hood to escape urls and prevent injection: https://github.com/micromark/micromark/tree/main/packages/micromark-util-sanitize-uri#readme
+ * We can allow jpeg and png data urls, and use the default transformer for everything else.
+ */
+const urlTransform: UrlTransform = (value) => {
+  if (value.startsWith('data:image/png') || value.startsWith('data:image/jpeg')) {
+    return value;
+  }
+  return defaultUrlTransform(value);
+};
+
 export const GenAIMarkdownRenderer = (props: { children: string; components?: ExtendedComponents }) => {
   const components: Components = useMemo(
     () => getMarkdownComponents({ extensions: props.components }),
     [props.components],
   );
   return (
-    <ReactMarkdown components={components} remarkPlugins={RemarkPlugins}>
+    <ReactMarkdown components={components} remarkPlugins={RemarkPlugins} urlTransform={urlTransform}>
       {props.children}
     </ReactMarkdown>
   );
---FILE---
@@ -1131,8 +1131,8 @@ const formatChatContent = (content?: ModelTraceContentType | null): string | und
           case 'output_text':
             return part.text;
           case 'image_url':
-            // raw encoded image content is not displayed in the UI
-            return '[image]';
+            const url = part?.image_url?.url;
+            return url ? `![image provided in the input](${url})` : '[image]';
           case 'input_audio':
             // raw encoded audio content is not displayed in the UI
             return '[audio]';
---FILE---
@@ -11,13 +11,12 @@ import { FeedbackGroup } from './FeedbackGroup';
 import type { Assessment, FeedbackAssessment } from '../ModelTrace.types';
 import { useModelTraceExplorerViewState } from '../ModelTraceExplorerViewStateContext';
 
-type GroupedFeedbacks = {
-  // Map of JSON-stringified value : list of assessments with that value
-  [assessmentName: string]: { [value: string]: FeedbackAssessment[] };
-};
+type GroupedFeedbacksByValue = { [value: string]: FeedbackAssessment[] };
+
+type GroupedFeedbacks = [assessmentName: string, feedbacks: GroupedFeedbacksByValue][];
 
 const groupFeedbacks = (feedbacks: FeedbackAssessment[]): GroupedFeedbacks => {
-  const aggregated: GroupedFeedbacks = {};
+  const aggregated: Record<string, GroupedFeedbacksByValue> = {};
   feedbacks.forEach((feedback) => {
     if (feedback.valid === false) {
       return;
@@ -42,7 +41,7 @@ const groupFeedbacks = (feedbacks: FeedbackAssessment[]): GroupedFeedbacks => {
     }
   });
 
-  return aggregated;
+  return Object.entries(aggregated).toSorted(([leftName], [rightName]) => leftName.localeCompare(rightName));
 };
 
 export const AssessmentsPane = ({
@@ -61,6 +60,9 @@ export const AssessmentsPane = ({
     [assessments],
   );
   const groupedFeedbacks = useMemo(() => groupFeedbacks(feedbacks), [feedbacks]);
+  const sortedExpectations = expectations.toSorted((left, right) =>
+    left.assessment_name.localeCompare(right.assessment_name),
+  );
 
   return (
     <div
@@ -102,10 +104,10 @@ export const AssessmentsPane = ({
           </Tooltip>
         )}
       </div>
-      {Object.entries(groupedFeedbacks).map(([name, valuesMap]) => (
+      {groupedFeedbacks.map(([name, valuesMap]) => (
         <FeedbackGroup key={name} name={name} valuesMap={valuesMap} traceId={traceId} activeSpanId={activeSpanId} />
       ))}
-      {expectations.length > 0 && (
+      {sortedExpectations.length > 0 && (
         <>
           <Typography.Text color="secondary" css={{ marginBottom: theme.spacing.sm }}>
             <FormattedMessage
@@ -116,7 +118,7 @@ export const AssessmentsPane = ({
           <div
             css={{ display: 'flex', flexDirection: 'column', gap: theme.spacing.sm, marginBottom: theme.spacing.sm }}
           >
-            {expectations.map((expectation) => (
+            {sortedExpectations.map((expectation) => (
               <ExpectationItem expectation={expectation} key={expectation.assessment_id} />
             ))}
           </div>
---FILE---
@@ -80,9 +80,12 @@ export function ModelTraceExplorerChatMessage({
   // tool call responses can be JSON, and in these cases
   // it's more helpful to display the message as JSON
   const shouldDisplayCodeSnippet = isJson && (message.role === 'tool' || message.role === 'function');
+
+  const isImageContent = message.content?.startsWith('![');
+
   // if the content is JSON, truncation will be handled by the code
   // snippet. otherwise, we need to truncate the content manually.
-  const isExpandable = !shouldDisplayCodeSnippet && content.length > CONTENT_TRUNCATION_LIMIT;
+  const isExpandable = !shouldDisplayCodeSnippet && !isImageContent && content.length > CONTENT_TRUNCATION_LIMIT;
 
   const displayedContent = isExpandable && !expanded ? `${content.slice(0, CONTENT_TRUNCATION_LIMIT)}...` : content;
 
---FILE---
@@ -259,11 +259,10 @@ def download_trace_data(self) -> dict[str, Any]:
                 raise MlflowTraceDataCorrupted(request_id=self.resource.id) from e
 
     def upload_trace_data(self, trace_data: str) -> None:
-        [cred], _ = self.resource.get_credentials(
-            cred_type=_CredentialType.WRITE,
-            timeout=MLFLOW_ASYNC_TRACE_LOGGING_RETRY_TIMEOUT.get(),
-        )
+        cred = self._get_upload_trace_data_cred_info()
         with write_local_temp_trace_data_file(trace_data) as temp_file:
+            # Upload trace data synchronously to avoid ThreadPoolExecutor deadlock during Python
+            # interpreter shutdown, which causes "cannot schedule new futures after shutdown" error.
             if cred.type == ArtifactCredentialType.AZURE_ADLS_GEN2_SAS_URI:
                 self._azure_adls_gen2_upload_file(
                     credentials=cred,
@@ -272,6 +271,7 @@ def upload_trace_data(self, trace_data: str) -> None:
                     get_credentials=lambda artifact_paths: [
                         self._get_upload_trace_data_cred_info()
                     ],
+                    is_sync=True,
                 )
             elif cred.type == ArtifactCredentialType.AZURE_SAS_URI:
                 self._azure_upload_file(
@@ -281,13 +281,22 @@ def upload_trace_data(self, trace_data: str) -> None:
                     get_credentials=lambda artifact_paths: [
                         self._get_upload_trace_data_cred_info()
                     ],
+                    is_sync=True,
                 )
             elif (
                 cred.type == ArtifactCredentialType.AWS_PRESIGNED_URL
                 or cred.type == ArtifactCredentialType.GCP_SIGNED_URL
             ):
                 self._signed_url_upload_file(cred, temp_file)
 
+    def _get_upload_trace_data_cred_info(self):
+        """Returns the credential info for trace data upload."""
+        [cred], _ = self.resource.get_credentials(
+            cred_type=_CredentialType.WRITE,
+            timeout=MLFLOW_ASYNC_TRACE_LOGGING_RETRY_TIMEOUT.get(),
+        )
+        return cred
+
     def _get_read_credential_infos(self, remote_file_paths):
         """
         Returns:
@@ -352,7 +361,9 @@ def _azure_upload_chunk(
                 raise e
         return block_id
 
-    def _azure_upload_file(self, credentials, local_file, artifact_file_path, get_credentials):
+    def _azure_upload_file(
+        self, credentials, local_file, artifact_file_path, get_credentials, is_sync=False
+    ):
         """
         Uploads a file to a given Azure storage location.
         The function uses a file chunking generator with 100 MB being the size limit for each chunk.
@@ -368,15 +379,14 @@ def _azure_upload_file(self, credentials, local_file, artifact_file_path, get_cr
             local_file: The local file to upload.
             artifact_file_path: The path to the artifact file.
             get_credentials: The function to call to get new credentials.
+            is_sync: If True, upload synchronously without threading.
         """
         try:
             headers = self._extract_headers_from_credentials(credentials.headers)
-            futures = {}
             num_chunks = _compute_num_chunks(local_file, MLFLOW_MULTIPART_UPLOAD_CHUNK_SIZE.get())
-            for index in range(num_chunks):
-                start_byte = index * MLFLOW_MULTIPART_UPLOAD_CHUNK_SIZE.get()
-                future = self.chunk_thread_pool.submit(
-                    self._azure_upload_chunk,
+
+            def upload_chunks_func(start_byte):
+                return self._azure_upload_chunk(
                     credentials=credentials,
                     headers=headers,
                     local_file=local_file,
@@ -385,15 +395,33 @@ def _azure_upload_file(self, credentials, local_file, artifact_file_path, get_cr
                     size=MLFLOW_MULTIPART_UPLOAD_CHUNK_SIZE.get(),
                     get_credentials=get_credentials,
                 )
-                futures[future] = index
 
-            results, errors = _complete_futures(futures, local_file)
-            if errors:
-                raise MlflowException(
-                    f"Failed to upload at least one part of {local_file}. Errors: {errors}"
-                )
-            # Sort results by the chunk index
-            uploading_block_list = [results[index] for index in sorted(results)]
+            if is_sync:
+                # Upload chunks synchronously without threading
+                results = {}
+                for index in range(num_chunks):
+                    start_byte = index * MLFLOW_MULTIPART_UPLOAD_CHUNK_SIZE.get()
+                    block_id = upload_chunks_func(start_byte)
+                    results[index] = block_id
+                uploading_block_list = [results[index] for index in sorted(results)]
+            else:
+                # Upload chunks asynchronously with threading
+                futures = {}
+                for index in range(num_chunks):
+                    start_byte = index * MLFLOW_MULTIPART_UPLOAD_CHUNK_SIZE.get()
+                    future = self.chunk_thread_pool.submit(
+                        upload_chunks_func,
+                        start_byte,
+                    )
+                    futures[future] = index
+
+                results, errors = _complete_futures(futures, local_file)
+                if errors:
+                    raise MlflowException(
+                        f"Failed to upload at least one part of {local_file}. Errors: {errors}"
+                    )
+                # Sort results by the chunk index
+                uploading_block_list = [results[index] for index in sorted(results)]
 
             try:
                 put_block_list(credentials.signed_uri, uploading_block_list, headers=headers)
@@ -438,7 +466,7 @@ def _retryable_adls_function(self, func, artifact_file_path, get_credentials, **
                 raise e
 
     def _azure_adls_gen2_upload_file(
-        self, credentials, local_file, artifact_file_path, get_credentials
+        self, credentials, local_file, artifact_file_path, get_credentials, is_sync=False
     ):
         """
         Uploads a file to a given Azure storage location using the ADLS gen2 API.
@@ -448,6 +476,7 @@ def _azure_adls_gen2_upload_file(
             local_file: The local file to upload.
             artifact_file_path: The path to the artifact file.
             get_credentials: The function to call to get new credentials.
+            is_sync: If True, upload synchronously without threading.
         """
         try:
             headers = self._extract_headers_from_credentials(credentials.headers)
@@ -462,14 +491,12 @@ def _azure_adls_gen2_upload_file(
             )
 
             # next try to append the file
-            futures = {}
             file_size = os.path.getsize(local_file)
             num_chunks = _compute_num_chunks(local_file, MLFLOW_MULTIPART_UPLOAD_CHUNK_SIZE.get())
             use_single_part_upload = num_chunks == 1
-            for index in range(num_chunks):
-                start_byte = index * MLFLOW_MULTIPART_UPLOAD_CHUNK_SIZE.get()
-                future = self.chunk_thread_pool.submit(
-                    self._retryable_adls_function,
+
+            def upload_chunks_func(start_byte):
+                return self._retryable_adls_function(
                     func=patch_adls_file_upload,
                     artifact_file_path=artifact_file_path,
                     get_credentials=get_credentials,
@@ -481,13 +508,29 @@ def _azure_adls_gen2_upload_file(
                     headers=headers,
                     is_single=use_single_part_upload,
                 )
-                futures[future] = index
 
-            _, errors = _complete_futures(futures, local_file)
-            if errors:
-                raise MlflowException(
-                    f"Failed to upload at least one part of {artifact_file_path}. Errors: {errors}"
-                )
+            if is_sync:
+                # Upload chunks synchronously without threading
+                for index in range(num_chunks):
+                    start_byte = index * MLFLOW_MULTIPART_UPLOAD_CHUNK_SIZE.get()
+                    upload_chunks_func(start_byte)
+            else:
+                # Upload chunks asynchronously with threading
+                futures = {}
+                for index in range(num_chunks):
+                    start_byte = index * MLFLOW_MULTIPART_UPLOAD_CHUNK_SIZE.get()
+                    future = self.chunk_thread_pool.submit(
+                        upload_chunks_func,
+                        start_byte,
+                    )
+                    futures[future] = index
+
+                _, errors = _complete_futures(futures, local_file)
+                if errors:
+                    raise MlflowException(
+                        f"Failed to upload at least one part of {artifact_file_path}. "
+                        f"Errors: {errors}"
+                    )
 
             # finally try to flush the file
             if not use_single_part_upload:
---FILE---
@@ -1,7 +1,7 @@
 """Add webhooks and webhook_events tables
 
 Revision ID: 1a0cddfcaa16
-Revises: cbc13b556ace
+Revises: 770bee3ae1dd
 Create Date: 2025-07-07 23:00:00.000000
 
 """
@@ -13,7 +13,7 @@
 
 # revision identifiers, used by Alembic.
 revision = "1a0cddfcaa16"
-down_revision = "cbc13b556ace"
+down_revision = "770bee3ae1dd"
 branch_labels = None
 depends_on = None
 
---FILE---
@@ -0,0 +1,73 @@
+"""add assessments table
+
+Revision ID: 770bee3ae1dd
+Revises: cbc13b556ace
+Create Date: 2025-06-23 11:26:19.855639
+
+"""
+
+import sqlalchemy as sa
+from alembic import op
+
+from mlflow.store.tracking.dbmodels.models import SqlAssessments
+
+# revision identifiers, used by Alembic.
+revision = "770bee3ae1dd"
+down_revision = "cbc13b556ace"
+branch_labels = None
+depends_on = None
+
+
+def upgrade():
+    op.create_table(
+        SqlAssessments.__tablename__,
+        sa.Column("assessment_id", sa.String(length=50), nullable=False),
+        sa.Column("trace_id", sa.String(length=50), nullable=False),
+        sa.Column("name", sa.String(length=250), nullable=False),
+        sa.Column("assessment_type", sa.String(length=20), nullable=False),
+        sa.Column("value", sa.Text(), nullable=False),
+        sa.Column("error", sa.Text(), nullable=True),
+        sa.Column("created_timestamp", sa.BigInteger(), nullable=False),
+        sa.Column("last_updated_timestamp", sa.BigInteger(), nullable=False),
+        sa.Column("source_type", sa.String(length=50), nullable=False),
+        sa.Column("source_id", sa.String(length=250), nullable=True),
+        sa.Column("run_id", sa.String(length=32), nullable=True),
+        sa.Column("span_id", sa.String(length=50), nullable=True),
+        sa.Column("rationale", sa.Text(), nullable=True),
+        sa.Column("overrides", sa.String(length=50), nullable=True),
+        sa.Column("valid", sa.Boolean(), nullable=False, default=True),
+        sa.Column("assessment_metadata", sa.Text(), nullable=True),
+        sa.ForeignKeyConstraint(
+            ["trace_id"],
+            ["trace_info.request_id"],
+            name="fk_assessments_trace_id",
+            ondelete="CASCADE",
+        ),
+        sa.PrimaryKeyConstraint("assessment_id", name="assessments_pk"),
+    )
+
+    with op.batch_alter_table(SqlAssessments.__tablename__, schema=None) as batch_op:
+        batch_op.create_index(
+            f"index_{SqlAssessments.__tablename__}_trace_id_created_timestamp",
+            ["trace_id", "created_timestamp"],
+            unique=False,
+        )
+        batch_op.create_index(
+            f"index_{SqlAssessments.__tablename__}_run_id_created_timestamp",
+            ["run_id", "created_timestamp"],
+            unique=False,
+        )
+        batch_op.create_index(
+            f"index_{SqlAssessments.__tablename__}_last_updated_timestamp",
+            ["last_updated_timestamp"],
+            unique=False,
+        )
+        batch_op.create_index(
+            f"index_{SqlAssessments.__tablename__}_assessment_type",
+            ["assessment_type"],
+            unique=False,
+        )
+
+
+def downgrade():
+    op.drop_table(SqlAssessments.__tablename__)
---FILE---
@@ -3,6 +3,7 @@
 from typing import Any, Optional
 
 from mlflow.entities import (
+    Assessment,
     DatasetInput,
     LoggedModel,
     LoggedModelInput,
@@ -382,6 +383,75 @@ def delete_trace_tag(self, trace_id: str, key: str):
         """
         raise NotImplementedError
 
+    def get_assessment(self, trace_id: str, assessment_id: str) -> Assessment:
+        """
+        Retrieve an assessment from a given trace.
+
+        Args:
+            trace_id: The ID of the trace.
+            assessment_id: The assessment identifier that denotes a unique assessment entry
+                for a given trace.
+
+        Returns:
+            The Assessment object for the given trace and assessment ids.
+        """
+        raise NotImplementedError
+
+    def create_assessment(self, assessment: Assessment) -> Assessment:
+        """
+        Logs an Assessment for a given trace or a span within a trace.
+
+        Args:
+            assessment: An :py:class:`Assessment <mlflow.entities.Assessment>` object that
+                contains the key value mappings of assessment criteria comprised of either
+                expectations or user/system/scorer-provided feedback (label data) on the quality
+                of the trace response or for a span within a trace.
+
+        Returns:
+            The Assessment object for the logging operation.
+        """
+        raise NotImplementedError
+
+    def update_assessment(
+        self,
+        trace_id: str,
+        assessment_id: str,
+        name: Optional[str] = None,
+        expectation: Optional[str] = None,
+        feedback: Optional[str] = None,
+        rationale: Optional[str] = None,
+        metadata: Optional[dict[str, str]] = None,
+    ) -> Assessment:
+        """
+        Updates the given Assessment's mutable values to overwrite updated values
+        for the given trace and Assessment data.
+
+        Args:
+            trace_id: The ID of the trace.
+            assessment_id: The ID of the assessment upon which overrides will be applied to
+                mutable attributes.
+            name: An Optional override to the name of the assessment.
+            expectation: An Optional override of the expectation for the assessment.
+            feedback: An Optional override to the feedback for a given assessment.
+            rationale: An Optional string defining the reasoning behind the override of
+                the assessment.
+            metadata: An Optional mapping of additional customizable metadata for the assessment.
+
+        Returns:
+            The Assessment object representing the updated state of an assessment for a given trace.
+        """
+        raise NotImplementedError
+
+    def delete_assessment(self, trace_id: str, assessment_id):
+        """
+        Delete an assessment for a given trace.
+
+        Args:
+            trace_id: The ID of the trace.
+            assessment_id: The ID of the assessment to be deleted.
+        """
+        raise NotImplementedError
+
     def log_metric(self, run_id, metric):
         """
         Log a metric for the specified run
---FILE---
@@ -1,3 +1,5 @@
+import json
+
 import sqlalchemy as sa
 from sqlalchemy import (
     BigInteger,
@@ -16,9 +18,14 @@
 from sqlalchemy.orm import backref, relationship
 
 from mlflow.entities import (
+    Assessment,
+    AssessmentError,
+    AssessmentSource,
     Dataset,
+    Expectation,
     Experiment,
     ExperimentTag,
+    Feedback,
     InputTag,
     Metric,
     Param,
@@ -38,7 +45,9 @@
 from mlflow.entities.logged_model_tag import LoggedModelTag
 from mlflow.entities.trace_location import TraceLocation
 from mlflow.entities.trace_state import TraceState
+from mlflow.exceptions import MlflowException
 from mlflow.store.db.base_sql_model import Base
+from mlflow.tracing.utils import generate_assessment_id
 from mlflow.utils.mlflow_tags import _get_run_name_from_tags
 from mlflow.utils.time import get_current_time_millis
 
@@ -714,7 +723,7 @@ def to_mlflow_entity(self):
             client_request_id=self.client_request_id,
             request_preview=self.request_preview,
             response_preview=self.response_preview,
-            assessments=[],  # Implement this once we support assessments in OSS
+            assessments=[a.to_mlflow_entity() for a in self.assessments],
         )
 
 
@@ -779,6 +788,197 @@ class SqlTraceMetadata(Base):
     )
 
 
+class SqlAssessments(Base):
+    __tablename__ = "assessments"
+
+    assessment_id = Column(String(50), nullable=False)
+    """
+    Assessment ID: `String` (limit 50 characters). *Primary Key* for ``assessments`` table.
+    """
+    trace_id = Column(
+        String(50), ForeignKey("trace_info.request_id", ondelete="CASCADE"), nullable=False
+    )
+    """
+    Trace ID that a given assessment belongs to. *Foreign Key* into ``trace_info`` table.
+    """
+    name = Column(String(250), nullable=False)
+    """
+    Assessment Name: `String` (limit of 250 characters).
+    """
+    assessment_type = Column(String(50), nullable=False)
+    """
+    Assessment type: `String` (limit 50 characters). Either "feedback" or "expectation".
+    """
+    value = Column(Text, nullable=False)
+    """
+    The assessment's value data stored as JSON: `Text` for the actual value content.
+    """
+    error = Column(Text, nullable=True)
+    """
+    AssessmentError stored as JSON: `Text` for error information (feedback only).
+    """
+    created_timestamp = Column(BigInteger, nullable=False)
+    """
+    The assessment's creation timestamp: `BigInteger`.
+    """
+    last_updated_timestamp = Column(BigInteger, nullable=False)
+    """
+    The update time of an assessment if the assessment has been updated: `BigInteger`.
+    """
+    source_type = Column(String(50), nullable=False)
+    """
+    Assessment source type: `String` (limit 50 characters). e.g., "HUMAN", "CODE", "LLM_JUDGE".
+    """
+    source_id = Column(String(250), nullable=True)
+    """
+    Assessment source ID: `String` (limit 250 characters). e.g., "evaluator@company.com".
+    """
+    run_id = Column(String(32), nullable=True)
+    """
+    Run ID associated with the assessment if generated due to a run event:
+    `String` (limit of 32 characters).
+    """
+    span_id = Column(String(50), nullable=True)
+    """
+    Span ID if the assessment is applied to a Span within a Trace:
+    `String` (limit of 50 characters).
+    """
+    rationale = Column(Text, nullable=True)
+    """
+    Justification for the assessment: `Text` for longer explanations.
+    """
+    overrides = Column(String(50), nullable=True)
+    """
+    Overridden assessment_id if an assessment is intended to update and replace an existing
+    assessment: `String` (limit of 50 characters).
+    """
+    valid = Column(Boolean, nullable=False, default=True)
+    """
+    Indicator for whether an assessment has been marked as invalid: `Boolean`. Defaults to True.
+    """
+    assessment_metadata = Column(Text, nullable=True)
+    """
+    Assessment metadata stored as JSON: `Text` for complex metadata structures.
+    """
+
+    trace_info = relationship("SqlTraceInfo", backref=backref("assessments", cascade="all"))
+    """
+    SQLAlchemy relationship (many:one) with
+    :py:class:`mlflow.store.dbmodels.models.SqlTraceInfo`.
+    """
+
+    __table_args__ = (
+        PrimaryKeyConstraint("assessment_id", name="assessments_pkey"),
+        Index(f"index_{__tablename__}_trace_id_created_timestamp", "trace_id", "created_timestamp"),
+        Index(f"index_{__tablename__}_run_id_created_timestamp", "run_id", "created_timestamp"),
+        Index(f"index_{__tablename__}_last_updated_timestamp", "last_updated_timestamp"),
+        Index(f"index_{__tablename__}_assessment_type", "assessment_type"),
+    )
+
+    def to_mlflow_entity(self) -> Assessment:
+        """Convert SqlAssessments to Assessment object."""
+        value_str = self.value
+        error_str = self.error
+        assessment_metadata_str = self.assessment_metadata
+        assessment_type_value = self.assessment_type
+
+        parsed_value = json.loads(value_str)
+        parsed_error = None
+        if error_str is not None:
+            error_dict = json.loads(error_str)
+            parsed_error = AssessmentError.from_dictionary(error_dict)
+
+        parsed_metadata = None
+        if assessment_metadata_str is not None:
+            parsed_metadata = json.loads(assessment_metadata_str)
+
+        source = AssessmentSource(source_type=self.source_type, source_id=self.source_id)
+
+        if assessment_type_value == "feedback":
+            assessment = Feedback(
+                name=self.name,
+                value=parsed_value,
+                error=parsed_error,
+                source=source,
+                trace_id=self.trace_id,
+                rationale=self.rationale,
+                metadata=parsed_metadata,
+                span_id=self.span_id,
+                create_time_ms=self.created_timestamp,
+                last_update_time_ms=self.last_updated_timestamp,
+                overrides=self.overrides,
+                valid=self.valid,
+            )
+        elif assessment_type_value == "expectation":
+            assessment = Expectation(
+                name=self.name,
+                value=parsed_value,
+                source=source,
+                trace_id=self.trace_id,
+                metadata=parsed_metadata,
+                span_id=self.span_id,
+                create_time_ms=self.created_timestamp,
+                last_update_time_ms=self.last_updated_timestamp,
+            )
+            assessment.overrides = self.overrides
+            assessment.valid = self.valid
+        else:
+            raise ValueError(f"Unknown assessment type: {assessment_type_value}")
+
+        assessment.run_id = self.run_id
+        assessment.assessment_id = self.assessment_id
+
+        return assessment
+
+    @classmethod
+    def from_mlflow_entity(cls, assessment: Assessment):
+        if assessment.assessment_id is None:
+            assessment.assessment_id = generate_assessment_id()
+
+        current_timestamp = get_current_time_millis()
+
+        if assessment.feedback is not None:
+            assessment_type = "feedback"
+            value_json = json.dumps(assessment.feedback.value)
+            error_json = (
+                json.dumps(assessment.feedback.error.to_dictionary())
+                if assessment.feedback.error
+                else None
+            )
+        elif assessment.expectation is not None:
+            assessment_type = "expectation"
+            value_json = json.dumps(assessment.expectation.value)
+            error_json = None
+        else:
+            raise MlflowException.invalid_parameter_value(
+                "Assessment must have either feedback or expectation value"
+            )
+
+        metadata_json = json.dumps(assessment.metadata) if assessment.metadata else None
+
+        return SqlAssessments(
+            assessment_id=assessment.assessment_id,
+            trace_id=assessment.trace_id,
+            name=assessment.name,
+            assessment_type=assessment_type,
+            value=value_json,
+            error=error_json,
+            created_timestamp=assessment.create_time_ms or current_timestamp,
+            last_updated_timestamp=assessment.last_update_time_ms or current_timestamp,
+            source_type=assessment.source.source_type,
+            source_id=assessment.source.source_id,
+            run_id=assessment.run_id,
+            span_id=assessment.span_id,
+            rationale=assessment.rationale,
+            overrides=assessment.overrides,
+            valid=True,
+            assessment_metadata=metadata_json,
+        )
+
+    def __repr__(self):
+        return f"<SqlAssessments({self.assessment_id}, {self.name}, {self.assessment_type})>"
+
+
 class SqlLoggedModel(Base):
     __tablename__ = "logged_models"
 
---FILE---
@@ -11,10 +11,13 @@
 from typing import Any, NamedTuple, Optional, TypedDict
 
 from mlflow.entities import (
+    Assessment,
     Dataset,
     DatasetInput,
+    Expectation,
     Experiment,
     ExperimentTag,
+    Feedback,
     InputTag,
     LoggedModel,
     LoggedModelInput,
@@ -59,7 +62,10 @@
     SEARCH_TRACES_DEFAULT_MAX_RESULTS,
 )
 from mlflow.store.tracking.abstract_store import AbstractStore
-from mlflow.tracing.utils import generate_request_id_v2
+from mlflow.tracing.utils import (
+    generate_assessment_id,
+    generate_request_id_v2,
+)
 from mlflow.utils import get_results_from_paginated_fn
 from mlflow.utils.file_utils import (
     append_to,
@@ -190,6 +196,7 @@ class FileStore(AbstractStore):
     TRACE_INFO_FILE_NAME = "trace_info.yaml"
     TRACES_FOLDER_NAME = "traces"
     TRACE_TAGS_FOLDER_NAME = "tags"
+    ASSESSMENTS_FOLDER_NAME = "assessments"
     # "request_metadata" field is renamed to "trace_metadata" in V3,
     # but we keep the old name for backward compatibility
     TRACE_TRACE_METADATA_FOLDER_NAME = "request_metadata"
@@ -1671,6 +1678,9 @@ def _save_trace_info(self, trace_info: TraceInfo, trace_dir, overwrite=False):
         self._write_dict_to_trace_sub_folder(
             trace_dir, FileStore.TRACE_TAGS_FOLDER_NAME, trace_info.tags
         )
+        # Save assessments to its own folder
+        for assessment in trace_info.assessments:
+            self.create_assessment(assessment)
 
     def _convert_trace_info_to_dict(self, trace_info: TraceInfo):
         """
@@ -1778,6 +1788,7 @@ def _get_trace_info_from_dir(self, trace_dir) -> Optional[TraceInfo]:
         trace_info.tags = self._get_dict_from_trace_sub_folder(
             trace_dir, FileStore.TRACE_TAGS_FOLDER_NAME
         )
+        trace_info.assessments = self._load_assessments(trace_info.trace_id)
         return trace_info
 
     def set_trace_tag(self, trace_id: str, key: str, value: str):
@@ -1812,6 +1823,266 @@ def delete_trace_tag(self, trace_id: str, key: str):
             )
         os.remove(tag_path)
 
+    def _get_assessments_dir(self, trace_id: str) -> str:
+        trace_dir = self._find_trace_dir(trace_id, assert_exists=True)
+        return os.path.join(trace_dir, FileStore.ASSESSMENTS_FOLDER_NAME)
+
+    def _get_assessment_path(self, trace_id: str, assessment_id: str) -> str:
+        assessments_dir = self._get_assessments_dir(trace_id)
+        return os.path.join(assessments_dir, f"{assessment_id}.yaml")
+
+    def _save_assessment(self, assessment: Assessment) -> None:
+        assessment_path = self._get_assessment_path(assessment.trace_id, assessment.assessment_id)
+        make_containing_dirs(assessment_path)
+
+        assessment_dict = assessment.to_dictionary()
+        write_yaml(
+            root=os.path.dirname(assessment_path),
+            file_name=os.path.basename(assessment_path),
+            data=assessment_dict,
+            overwrite=True,
+        )
+
+    def _load_assessments(self, trace_id: str) -> list[Assessment]:
+        assessments_dir = self._get_assessments_dir(trace_id)
+        if not exists(assessments_dir):
+            return []
+        assessment_paths = os.listdir(assessments_dir)
+        return [
+            self._load_assessment(trace_id, assessment_path.split(".")[0])
+            for assessment_path in assessment_paths
+        ]
+
+    def _load_assessment(self, trace_id: str, assessment_id: str) -> Assessment:
+        assessment_path = self._get_assessment_path(trace_id, assessment_id)
+
+        if not exists(assessment_path):
+            raise MlflowException(
+                f"Assessment with ID '{assessment_id}' not found for trace '{trace_id}'",
+                RESOURCE_DOES_NOT_EXIST,
+            )
+
+        try:
+            assessment_dict = FileStore._read_yaml(
+                root=os.path.dirname(assessment_path), file_name=os.path.basename(assessment_path)
+            )
+            return Assessment.from_dictionary(assessment_dict)
+        except Exception as e:
+            raise MlflowException(
+                f"Failed to load assessment with ID '{assessment_id}' for trace '{trace_id}': {e}",
+                INTERNAL_ERROR,
+            ) from e
+
+    def get_assessment(self, trace_id: str, assessment_id: str) -> Assessment:
+        """
+        Retrieves a specific assessment associated with a trace from the file store.
+
+        Args:
+            trace_id: The unique identifier of the trace containing the assessment.
+            assessment_id: The unique identifier of the assessment to retrieve.
+
+        Returns:
+            Assessment: The requested assessment object (either Expectation or Feedback).
+
+        Raises:
+            MlflowException: If the trace_id is not found, if no assessment with the
+                specified assessment_id exists for the trace, or if the stored
+                assessment data cannot be deserialized.
+        """
+
+        return self._load_assessment(trace_id, assessment_id)
+
+    def create_assessment(self, assessment: Assessment) -> Assessment:
+        """
+        Creates a new assessment record associated with a specific trace.
+
+        Args:
+            assessment: The assessment object to create. The assessment will be modified
+                    in-place to include the generated assessment_id and timestamps.
+
+        Returns:
+            Assessment: The input assessment object updated with backend-generated metadata.
+
+        Raises:
+            MlflowException: If the trace doesn't exist or there's an error saving the assessment.
+        """
+
+        assessment_id = generate_assessment_id()
+        creation_timestamp = int(time.time() * 1000)
+
+        assessment.assessment_id = assessment_id
+        assessment.create_time_ms = creation_timestamp
+        assessment.last_update_time_ms = creation_timestamp
+        assessment.valid = True
+
+        if assessment.overrides:
+            original_assessment = self.get_assessment(assessment.trace_id, assessment.overrides)
+            original_assessment.valid = False
+            self._save_assessment(original_assessment)
+
+        self._save_assessment(assessment)
+        return assessment
+
+    def update_assessment(
+        self,
+        trace_id: str,
+        assessment_id: str,
+        name: Optional[str] = None,
+        expectation: Optional[Expectation] = None,
+        feedback: Optional[Feedback] = None,
+        rationale: Optional[str] = None,
+        metadata: Optional[dict[str, str]] = None,
+    ) -> Assessment:
+        """
+        Updates an existing assessment with new values while preserving immutable fields.
+
+        `source` and `span_id` are immutable and cannot be changed.
+        The last_update_time_ms will always be updated to the current timestamp.
+        Metadata will be merged with the new metadata taking precedence.
+
+        Args:
+            trace_id: The unique identifier of the trace containing the assessment.
+            assessment_id: The unique identifier of the assessment to update.
+            name: The updated name of the assessment. If None, preserves existing name.
+            expectation: Updated expectation value for expectation assessments.
+            feedback: Updated feedback value for feedback assessments.
+            rationale: Updated rationale text. If None, preserves existing rationale.
+            metadata: Updated metadata dict. Will be merged with existing metadata.
+
+        Returns:
+            Assessment: The updated assessment object with new last_update_time_ms.
+
+        Raises:
+            MlflowException: If the assessment doesn't exist, if immutable fields have
+                            changed, or if there's an error saving the assessment.
+        """
+        existing_assessment = self.get_assessment(trace_id, assessment_id)
+
+        if expectation is not None and feedback is not None:
+            raise MlflowException.invalid_parameter_value(
+                "Cannot specify both `expectation` and `feedback` parameters."
+            )
+
+        if expectation is not None and not isinstance(existing_assessment, Expectation):
+            raise MlflowException.invalid_parameter_value(
+                "Cannot update expectation value on a Feedback assessment."
+            )
+
+        if feedback is not None and not isinstance(existing_assessment, Feedback):
+            raise MlflowException.invalid_parameter_value(
+                "Cannot update feedback value on an Expectation assessment."
+            )
+
+        merged_metadata = None
+        if existing_assessment.metadata or metadata:
+            merged_metadata = (existing_assessment.metadata or {}).copy()
+            if metadata:
+                merged_metadata.update(metadata)
+
+        updated_timestamp = int(time.time() * 1000)
+
+        if isinstance(existing_assessment, Expectation):
+            new_value = expectation.value if expectation is not None else existing_assessment.value
+
+            updated_assessment = Expectation(
+                name=name if name is not None else existing_assessment.name,
+                value=new_value,
+                source=existing_assessment.source,
+                trace_id=trace_id,
+                metadata=merged_metadata,
+                span_id=existing_assessment.span_id,
+                create_time_ms=existing_assessment.create_time_ms,
+                last_update_time_ms=updated_timestamp,
+            )
+        else:
+            if feedback is not None:
+                new_value = feedback.value
+                new_error = feedback.error
+            else:
+                new_value = existing_assessment.value
+                new_error = existing_assessment.error
+
+            updated_assessment = Feedback(
+                name=name if name is not None else existing_assessment.name,
+                value=new_value,
+                error=new_error,
+                source=existing_assessment.source,
+                trace_id=trace_id,
+                metadata=merged_metadata,
+                span_id=existing_assessment.span_id,
+                create_time_ms=existing_assessment.create_time_ms,
+                last_update_time_ms=updated_timestamp,
+                rationale=rationale if rationale is not None else existing_assessment.rationale,
+            )
+
+        updated_assessment.assessment_id = existing_assessment.assessment_id
+        updated_assessment.valid = existing_assessment.valid
+        updated_assessment.overrides = existing_assessment.overrides
+
+        if hasattr(existing_assessment, "run_id"):
+            updated_assessment.run_id = existing_assessment.run_id
+
+        self._save_assessment(updated_assessment)
+
+        return updated_assessment
+
+    def delete_assessment(self, trace_id: str, assessment_id: str) -> None:
+        """
+        Delete an assessment from a trace.
+
+        If the deleted assessment was overriding another assessment, the overridden
+        assessment will be restored to valid=True.
+
+        Args:
+            trace_id: The ID of the trace containing the assessment.
+            assessment_id: The ID of the assessment to delete.
+
+        Raises:
+            MlflowException: If the trace_id is not found or deletion fails.
+        """
+        # First validate that the trace exists (this will raise if trace not found)
+        self._find_trace_dir(trace_id, assert_exists=True)
+
+        assessment_path = self._get_assessment_path(trace_id, assessment_id)
+
+        # Early return if assessment doesn't exist (idempotent behavior)
+        if not exists(assessment_path):
+            return
+
+        # Get override info before deletion
+        overrides_assessment_id = None
+        try:
+            assessment_to_delete = self._load_assessment(trace_id, assessment_id)
+            overrides_assessment_id = assessment_to_delete.overrides
+        except Exception:
+            pass
+
+        assessment_path = self._get_assessment_path(trace_id, assessment_id)
+        try:
+            os.remove(assessment_path)
+
+            # Clean up empty assessments directory if no more assessments exist
+            assessments_dir = self._get_assessments_dir(trace_id)
+            if exists(assessments_dir) and not os.listdir(assessments_dir):
+                os.rmdir(assessments_dir)
+
+        except OSError as e:
+            raise MlflowException(
+                f"Failed to delete assessment with ID '{assessment_id}' "
+                f"for trace '{trace_id}': {e}",
+                INTERNAL_ERROR,
+            ) from e
+
+        # If this assessment was overriding another assessment, restore the original
+        if overrides_assessment_id:
+            try:
+                original_assessment = self.get_assessment(trace_id, overrides_assessment_id)
+                original_assessment.valid = True
+                original_assessment.last_update_time_ms = int(time.time() * 1000)
+                self._save_assessment(original_assessment)
+            except MlflowException:
+                pass
+
     def _delete_traces(
         self,
         experiment_id: str,
---FILE---
@@ -17,8 +17,11 @@
 
 import mlflow.store.db.utils
 from mlflow.entities import (
+    Assessment,
     DatasetInput,
+    Expectation,
     Experiment,
+    Feedback,
     Run,
     RunInputs,
     RunOutputs,
@@ -29,6 +32,7 @@
     ViewType,
     _DatasetSummary,
 )
+from mlflow.entities.assessment import ExpectationValue, FeedbackValue
 from mlflow.entities.lifecycle_stage import LifecycleStage
 from mlflow.entities.logged_model import LoggedModel
 from mlflow.entities.logged_model_input import LoggedModelInput
@@ -57,6 +61,7 @@
 )
 from mlflow.store.tracking.abstract_store import AbstractStore
 from mlflow.store.tracking.dbmodels.models import (
+    SqlAssessments,
     SqlDataset,
     SqlExperiment,
     SqlExperimentTag,
@@ -2193,6 +2198,10 @@ def start_trace(self, trace_info: "TraceInfo") -> TraceInfo:
                 SqlTraceMetadata(request_id=trace_id, key=k, value=v)
                 for k, v in trace_info.trace_metadata.items()
             ]
+            sql_trace_info.assessments = [
+                SqlAssessments.from_mlflow_entity(a) for a in trace_info.assessments
+            ]
+
             session.add(sql_trace_info)
             return sql_trace_info.to_mlflow_entity()
 
@@ -2387,6 +2396,247 @@ def _delete_traces(
                 .delete(synchronize_session="fetch")
             )
 
+    def create_assessment(self, assessment: Assessment) -> Assessment:
+        """
+        Create a new assessment in the database.
+
+        If the assessment has an 'overrides' field set, this will also mark the
+        overridden assessment as invalid.
+
+        Args:
+            assessment: The Assessment object to create (without assessment_id).
+
+        Returns:
+            The created Assessment object with backend-generated metadata.
+        """
+
+        with self.ManagedSessionMaker() as session:
+            self._get_sql_trace_info(session, assessment.trace_id)
+            sql_assessment = SqlAssessments.from_mlflow_entity(assessment)
+
+            if sql_assessment.overrides:
+                update_count = (
+                    session.query(SqlAssessments)
+                    .filter(
+                        SqlAssessments.trace_id == sql_assessment.trace_id,
+                        SqlAssessments.assessment_id == sql_assessment.overrides,
+                    )
+                    .update({"valid": False})
+                )
+
+                if update_count == 0:
+                    raise MlflowException(
+                        f"Assessment with ID '{sql_assessment.overrides}' not found "
+                        "for trace '{trace_id}'",
+                        RESOURCE_DOES_NOT_EXIST,
+                    )
+
+            session.add(sql_assessment)
+            return sql_assessment.to_mlflow_entity()
+
+    def get_assessment(self, trace_id: str, assessment_id: str) -> Assessment:
+        """
+        Fetch the assessment for the given trace_id and assessment_id.
+
+        Args:
+            trace_id: The ID of the trace containing the assessment.
+            assessment_id: The ID of the assessment to retrieve.
+
+        Returns:
+            The Assessment object.
+        """
+        with self.ManagedSessionMaker() as session:
+            sql_assessment = self._get_sql_assessment(session, trace_id, assessment_id)
+            return sql_assessment.to_mlflow_entity()
+
+    def update_assessment(
+        self,
+        trace_id: str,
+        assessment_id: str,
+        name: Optional[str] = None,
+        expectation: Optional[ExpectationValue] = None,
+        feedback: Optional[FeedbackValue] = None,
+        rationale: Optional[str] = None,
+        metadata: Optional[dict[str, str]] = None,
+    ) -> Assessment:
+        """
+        Updates an existing assessment with new values while preserving immutable fields.
+
+        Only source and span_id are immutable.
+        The last_update_time_ms will always be updated to the current timestamp.
+        Metadata will be merged with the new metadata taking precedence.
+
+        Args:
+            trace_id: The unique identifier of the trace containing the assessment.
+            assessment_id: The unique identifier of the assessment to update.
+            name: The updated name of the assessment. If None, preserves existing name.
+            expectation: Updated expectation value for expectation assessments.
+            feedback: Updated feedback value for feedback assessments.
+            rationale: Updated rationale text. If None, preserves existing rationale.
+            metadata: Updated metadata dict. Will be merged with existing metadata.
+
+        Returns:
+            Assessment: The updated assessment object with new last_update_time_ms.
+
+        Raises:
+            MlflowException: If the assessment doesn't exist, if immutable fields have
+                            changed, or if there's an error saving the assessment.
+        """
+        with self.ManagedSessionMaker() as session:
+            existing_sql = self._get_sql_assessment(session, trace_id, assessment_id)
+            existing = existing_sql.to_mlflow_entity()
+
+            if expectation is not None and feedback is not None:
+                raise MlflowException.invalid_parameter_value(
+                    "Cannot specify both `expectation` and `feedback` parameters."
+                )
+
+            if expectation is not None and not isinstance(existing, Expectation):
+                raise MlflowException.invalid_parameter_value(
+                    "Cannot update expectation value on a Feedback assessment."
+                )
+
+            if feedback is not None and not isinstance(existing, Feedback):
+                raise MlflowException.invalid_parameter_value(
+                    "Cannot update feedback value on an Expectation assessment."
+                )
+
+            merged_metadata = None
+            if existing.metadata or metadata:
+                merged_metadata = (existing.metadata or {}).copy()
+                if metadata:
+                    merged_metadata.update(metadata)
+
+            updated_timestamp = get_current_time_millis()
+
+            if isinstance(existing, Expectation):
+                new_value = expectation.value if expectation is not None else existing.value
+
+                updated_assessment = Expectation(
+                    name=name if name is not None else existing.name,
+                    value=new_value,
+                    source=existing.source,
+                    trace_id=trace_id,
+                    metadata=merged_metadata,
+                    span_id=existing.span_id,
+                    create_time_ms=existing.create_time_ms,
+                    last_update_time_ms=updated_timestamp,
+                )
+            else:
+                if feedback is not None:
+                    new_value = feedback.value
+                    new_error = feedback.error
+                else:
+                    new_value = existing.value
+                    new_error = existing.error
+
+                updated_assessment = Feedback(
+                    name=name if name is not None else existing.name,
+                    value=new_value,
+                    error=new_error,
+                    source=existing.source,
+                    trace_id=trace_id,
+                    metadata=merged_metadata,
+                    span_id=existing.span_id,
+                    create_time_ms=existing.create_time_ms,
+                    last_update_time_ms=updated_timestamp,
+                    rationale=rationale if rationale is not None else existing.rationale,
+                )
+
+            updated_assessment.assessment_id = existing.assessment_id
+            updated_assessment.valid = existing.valid
+            updated_assessment.overrides = existing.overrides
+
+            if hasattr(existing, "run_id"):
+                updated_assessment.run_id = existing.run_id
+
+            if updated_assessment.feedback is not None:
+                value_json = json.dumps(updated_assessment.feedback.value)
+                error_json = (
+                    json.dumps(updated_assessment.feedback.error.to_dictionary())
+                    if updated_assessment.feedback.error
+                    else None
+                )
+            elif updated_assessment.expectation is not None:
+                value_json = json.dumps(updated_assessment.expectation.value)
+                error_json = None
+
+            metadata_json = (
+                json.dumps(updated_assessment.metadata) if updated_assessment.metadata else None
+            )
+
+            session.query(SqlAssessments).filter(
+                SqlAssessments.trace_id == trace_id, SqlAssessments.assessment_id == assessment_id
+            ).update(
+                {
+                    "name": updated_assessment.name,
+                    "value": value_json,
+                    "error": error_json,
+                    "last_updated_timestamp": updated_timestamp,
+                    "rationale": updated_assessment.rationale,
+                    "assessment_metadata": metadata_json,
+                }
+            )
+
+            return updated_assessment
+
+    def delete_assessment(self, trace_id: str, assessment_id: str) -> None:
+        """
+        Delete an assessment from a trace.
+
+        If the deleted assessment was overriding another assessment, the overridden
+        assessment will be restored to valid=True.
+
+        Args:
+            trace_id: The ID of the trace containing the assessment.
+            assessment_id: The ID of the assessment to delete.
+        """
+        with self.ManagedSessionMaker() as session:
+            assessment_to_delete = (
+                session.query(SqlAssessments)
+                .filter_by(trace_id=trace_id, assessment_id=assessment_id)
+                .first()
+            )
+
+            if assessment_to_delete is None:
+                # Assessment doesn't exist - this is idempotent, so just return
+                return
+
+            # If this assessment was overriding another assessment, restore the original
+            if assessment_to_delete.overrides:
+                session.query(SqlAssessments).filter_by(
+                    assessment_id=assessment_to_delete.overrides
+                ).update({"valid": True})
+
+            session.delete(assessment_to_delete)
+            session.commit()
+
+    def _get_sql_assessment(self, session, trace_id: str, assessment_id: str) -> SqlAssessments:
+        """Helper method to get SqlAssessments object."""
+        sql_assessment = (
+            session.query(SqlAssessments)
+            .filter(
+                SqlAssessments.trace_id == trace_id, SqlAssessments.assessment_id == assessment_id
+            )
+            .one_or_none()
+        )
+        if sql_assessment is None:
+            trace_exists = (
+                session.query(SqlTraceInfo).filter(SqlTraceInfo.request_id == trace_id).first()
+                is not None
+            )
+            if not trace_exists:
+                raise MlflowException(
+                    f"Trace with request_id '{trace_id}' not found",
+                    RESOURCE_DOES_NOT_EXIST,
+                )
+            else:
+                raise MlflowException(
+                    f"Assessment with ID '{assessment_id}' not found for trace '{trace_id}'",
+                    RESOURCE_DOES_NOT_EXIST,
+                )
+        return sql_assessment
+
     #######################################################################################
     # Below are legacy V2 Tracing APIs. DO NOT USE. Use the V3 APIs instead.
     #######################################################################################
---FILE---
@@ -17,10 +17,6 @@
 @experimental(version="3.0.0")
 def get_assessment(trace_id: str, assessment_id: str) -> Assessment:
     """
-    .. important::
-
-        This API is currently only available for `Databricks Managed MLflow <https://www.databricks.com/product/managed-mlflow>`_.
-
     Get an assessment entity from the backend store.
 
     Args:
@@ -36,10 +32,6 @@ def get_assessment(trace_id: str, assessment_id: str) -> Assessment:
 @experimental(version="2.21.0")
 def log_assessment(trace_id: str, assessment: Assessment) -> Assessment:
     """
-    .. important::
-
-        This API is currently only available for `Databricks Managed MLflow <https://www.databricks.com/product/managed-mlflow>`_.
-
     Logs an assessment to a Trace. The assessment can be an expectation or a feedback.
 
     - Expectation: A label that represents the expected value for a particular operation.
@@ -134,7 +126,7 @@ def log_assessment(trace_id: str, assessment: Assessment) -> Assessment:
 
 
     """
-    TracingClient().log_assessment(trace_id, assessment)
+    return TracingClient().log_assessment(trace_id, assessment)
 
 
 @experimental(version="3.0.0")
@@ -148,10 +140,6 @@ def log_expectation(
     span_id: Optional[str] = None,
 ) -> Assessment:
     """
-    .. important::
-
-        This API is currently only available for `Databricks Managed MLflow <https://www.databricks.com/product/managed-mlflow>`_.
-
     Logs an expectation (e.g. ground truth label) to a Trace. This API only takes keyword arguments.
 
     Args:
@@ -167,6 +155,34 @@ def log_expectation(
 
     Returns:
         :py:class:`~mlflow.entities.Assessment`: The created expectation assessment.
+
+    Examples:
+        .. code-block:: python
+
+            import mlflow
+            from mlflow.entities import AssessmentSource, AssessmentSourceType
+
+            # Log simple expected answer
+            expectation = mlflow.log_expectation(
+                trace_id="tr-1234567890abcdef",
+                name="expected_answer",
+                value="The capital of France is Paris.",
+                source=AssessmentSource(
+                    source_type=AssessmentSourceType.HUMAN, source_id="annotator@company.com"
+                ),
+                metadata={"question_type": "factual", "difficulty": "easy"},
+            )
+
+            # Log expected classification label
+            mlflow.log_expectation(
+                trace_id="tr-1234567890abcdef",
+                name="expected_category",
+                value="positive",
+                source=AssessmentSource(
+                    source_type=AssessmentSourceType.HUMAN, source_id="data_labeler_001"
+                ),
+                metadata={"labeling_session": "batch_01", "confidence": 0.95},
+            )
     """
     assessment = Expectation(
         name=name,
@@ -185,19 +201,15 @@ def update_assessment(
     assessment: Assessment,
 ) -> Assessment:
     """
-    .. important::
-
-        This API is currently only available for `Databricks Managed MLflow <https://www.databricks.com/product/managed-mlflow>`_.
-
     Updates an existing expectation (ground truth) in a Trace.
 
     Args:
         trace_id: The ID of the trace.
-        assessment_id: The ID of the expectation assessment to update.
+        assessment_id: The ID of the expectation or feedback assessment to update.
         assessment: The updated assessment.
 
     Returns:
-        :py:class:`~mlflow.entities.Assessment`: The updated feedback assessment.
+        :py:class:`~mlflow.entities.Assessment`: The updated feedback or expectation assessment.
 
     Example:
 
@@ -233,10 +245,6 @@ def update_assessment(
 @experimental(version="2.21.0")
 def delete_assessment(trace_id: str, assessment_id: str):
     """
-    .. important::
-
-        This API is currently only available for `Databricks Managed MLflow <https://www.databricks.com/product/managed-mlflow>`_.
-
     Deletes an assessment associated with a trace.
 
     Args:
@@ -259,10 +267,6 @@ def log_feedback(
     span_id: Optional[str] = None,
 ) -> Assessment:
     """
-    .. important::
-
-        This API is currently only available for `Databricks Managed MLflow <https://www.databricks.com/product/managed-mlflow>`_.
-
     Logs feedback to a Trace. This API only takes keyword arguments.
 
     Args:
@@ -290,6 +294,32 @@ def log_feedback(
 
     Returns:
         :py:class:`~mlflow.entities.Assessment`: The created feedback assessment.
+
+    Examples:
+        .. code-block:: python
+
+            import mlflow
+            from mlflow.entities import AssessmentSource, AssessmentSourceType
+
+            # Log simple feedback score
+            feedback = mlflow.log_feedback(
+                trace_id="tr-1234567890abcdef",
+                name="relevance",
+                value=0.9,
+                source=AssessmentSource(source_type=AssessmentSourceType.LLM, source_id="gpt-4"),
+                rationale="Response directly addresses the user's question",
+            )
+
+            # Log detailed feedback with structured data
+            mlflow.log_feedback(
+                trace_id="tr-1234567890abcdef",
+                name="quality_metrics",
+                value={"accuracy": 0.95, "completeness": 0.88, "clarity": 0.92, "overall": 0.92},
+                source=AssessmentSource(
+                    source_type=AssessmentSourceType.HUMAN, source_id="expert_evaluator"
+                ),
+                rationale="High accuracy and clarity, slightly incomplete coverage",
+            )
     """
     assessment = Feedback(
         name=name,
@@ -314,10 +344,6 @@ def override_feedback(
     metadata: Optional[dict[str, Any]] = None,
 ) -> Assessment:
     """
-    .. important::
-
-        This API is currently only available for `Databricks Managed MLflow <https://www.databricks.com/product/managed-mlflow>`_.
-
     Overrides an existing feedback assessment with a new assessment. This API
     logs a new assessment with the `overrides` field set to the provided assessment ID.
     The original assessment will be marked as invalid, but will otherwise be unchanged.
@@ -336,6 +362,37 @@ def override_feedback(
 
     Returns:
         :py:class:`~mlflow.entities.Assessment`: The created assessment.
+
+    Examples:
+        .. code-block:: python
+
+            import mlflow
+            from mlflow.entities import AssessmentSource, AssessmentSourceType
+
+            # First, log an initial LLM-generated feedback as a simulation
+            llm_feedback = mlflow.log_feedback(
+                trace_id="tr-1234567890abcdef",
+                name="relevance",
+                value=0.6,
+                source=AssessmentSource(source_type=AssessmentSourceType.LLM, source_id="gpt-4"),
+                rationale="Response partially addresses the question",
+            )
+
+            # Later, a human reviewer disagrees and wants to override
+            corrected_assessment = mlflow.override_feedback(
+                trace_id="tr-1234567890abcdef",
+                assessment_id=llm_feedback.assessment_id,
+                value=0.9,
+                rationale="Response fully addresses the question with good examples",
+                source=AssessmentSource(
+                    source_type=AssessmentSourceType.HUMAN, source_id="expert_reviewer@company.com"
+                ),
+                metadata={
+                    "override_reason": "LLM underestimated relevance",
+                    "review_date": "2024-01-15",
+                    "confidence": "high",
+                },
+            )
     """
     old_assessment = get_assessment(trace_id, assessment_id)
     if not isinstance(old_assessment, Feedback):
---FILE---
@@ -409,21 +409,20 @@ def get_assessment(self, trace_id: str, assessment_id: str) -> Assessment:
         Returns:
             The Assessment object.
         """
-        if not is_databricks_uri(self.tracking_uri):
-            raise MlflowException(
-                "This API is currently only available for Databricks Managed MLflow. This "
-                "will be available in the open-source version of MLflow in a future release."
-            )
 
         return self.store.get_assessment(trace_id, assessment_id)
 
     def log_assessment(self, trace_id: str, assessment: Assessment) -> Assessment:
-        if not is_databricks_uri(self.tracking_uri):
-            raise MlflowException(
-                "This API is currently only available for Databricks Managed MLflow. This "
-                "will be available in the open-source version of MLflow in a future release."
-            )
+        """
+        Log an assessment to a trace.
+
+        Args:
+            trace_id: The ID of the trace.
+            assessment: The assessment object to log.
 
+        Returns:
+            The logged Assessment object.
+        """
         assessment.trace_id = trace_id
 
         if trace_id is None or trace_id == NO_OP_SPAN_TRACE_ID:
@@ -443,7 +442,6 @@ def log_assessment(self, trace_id: str, assessment: Assessment) -> Assessment:
                     )
                 trace.info.assessments.append(assessment)
             return assessment
-
         return self.store.create_assessment(assessment)
 
     def update_assessment(
@@ -460,11 +458,6 @@ def update_assessment(
             assessment_id: The ID of the feedback assessment to update.
             assessment: The updated assessment.
         """
-        if not is_databricks_uri(self.tracking_uri):
-            raise MlflowException(
-                "This API is currently only available for Databricks Managed MLflow. This "
-                "will be available in the open-source version of MLflow in a future release."
-            )
 
         return self.store.update_assessment(
             trace_id=trace_id,
@@ -484,11 +477,6 @@ def delete_assessment(self, trace_id: str, assessment_id: str):
             trace_id: The ID of the trace.
             assessment_id: The ID of the assessment to delete.
         """
-        if not is_databricks_uri(self.tracking_uri):
-            raise MlflowException(
-                "This API is currently only available for Databricks Managed MLflow. This "
-                "will be available in the open-source version of MLflow in a future release."
-            )
 
         self.store.delete_assessment(trace_id=trace_id, assessment_id=assessment_id)
 
---FILE---
@@ -103,3 +103,6 @@ class AssessmentMetadataKey:
 DATABRICKS_OPTIONS_KEY = "databricks_options"
 RETURN_TRACE_OPTION_KEY = "return_trace"
 DATABRICKS_OUTPUT_KEY = "databricks_output"
+
+# Assessment constants
+ASSESSMENT_ID_PREFIX = "a-"
---FILE---
@@ -17,6 +17,7 @@
 
 from mlflow.exceptions import BAD_REQUEST, MlflowTracingException
 from mlflow.tracing.constant import (
+    ASSESSMENT_ID_PREFIX,
     TRACE_REQUEST_ID_PREFIX,
     SpanAttributeKey,
     TokenUsageKey,
@@ -258,7 +259,7 @@ def _try_get_prediction_context():
     #     relies on numpy, which is not installed in skinny.
     try:
         from mlflow.pyfunc.context import get_prediction_context
-    except ImportError:
+    except (ImportError, KeyError):
         return
 
     return get_prediction_context()
@@ -614,3 +615,14 @@ def update_trace_state_from_span_conditionally(trace, root_span):
     # and we should preserve it
     if trace.info.state == TraceState.IN_PROGRESS:
         trace.info.state = TraceState.from_otel_status(root_span.status)
+
+
+def generate_assessment_id() -> str:
+    """
+    Generates an assessment ID of the form 'a-<uuid4>' in hex string format.
+
+    Returns:
+        A unique identifier for an assessment that will be logged to a trace tag.
+    """
+    id = uuid.uuid4().hex
+    return f"{ASSESSMENT_ID_PREFIX}{id}"
---FILE---
@@ -40,12 +40,6 @@
     Trace,
     ViewType,
 )
-from mlflow.entities.assessment import (
-    Assessment,
-    Expectation,
-    Feedback,
-)
-from mlflow.entities.assessment_source import AssessmentSource
 from mlflow.entities.model_registry import ModelVersion, Prompt, PromptVersion, RegisteredModel
 from mlflow.entities.model_registry.model_version_stages import ALL_STAGES
 from mlflow.entities.span import NO_OP_SPAN_TRACE_ID, NoOpSpan
@@ -1493,51 +1487,6 @@ def delete_trace_tag(self, trace_id: str, key: str) -> None:
         """
         self._tracing_client.delete_trace_tag(trace_id, key)
 
-    def log_assessment(
-        self,
-        trace_id: str,
-        name: str,
-        source: AssessmentSource,
-        expectation: Optional[Expectation] = None,
-        feedback: Optional[Feedback] = None,
-        rationale: Optional[str] = None,
-        metadata: Optional[dict[str, Any]] = None,
-        span_id: Optional[str] = None,
-    ) -> Assessment:
-        return self._tracing_client.log_assessment(
-            trace_id=trace_id,
-            name=name,
-            source=source,
-            expectation=expectation,
-            feedback=feedback,
-            rationale=rationale,
-            metadata=metadata,
-            span_id=span_id,
-        )
-
-    def update_assessment(
-        self,
-        trace_id: str,
-        assessment_id: str,
-        name: Optional[str] = None,
-        expectation: Optional[Expectation] = None,
-        feedback: Optional[Feedback] = None,
-        rationale: Optional[str] = None,
-        metadata: Optional[dict[str, Any]] = None,
-    ) -> Assessment:
-        return self._tracing_client.update_assessment(
-            trace_id=trace_id,
-            assessment_id=assessment_id,
-            name=name,
-            expectation=expectation,
-            feedback=feedback,
-            rationale=rationale,
-            metadata=metadata,
-        )
-
-    def delete_assessment(self, trace_id: str, assessment_id: str) -> None:
-        return self._tracing_client.delete_assessment(trace_id, assessment_id)
-
     def search_experiments(
         self,
         view_type: int = ViewType.ACTIVE_ONLY,
---FILE---
@@ -1 +0,0 @@
-../LICENSE.txt
\ No newline at end of file
---FILE---
@@ -1 +0,0 @@
-../MANIFEST.in
\ No newline at end of file
---FILE---
@@ -1 +0,0 @@
-../mlflow
\ No newline at end of file
---FILE---
@@ -173,7 +173,29 @@ CREATE TABLE webhook_events (
 	webhook_id VARCHAR(256) COLLATE "SQL_Latin1_General_CP1_CI_AS" NOT NULL,
 	event VARCHAR(50) COLLATE "SQL_Latin1_General_CP1_CI_AS" NOT NULL,
 	CONSTRAINT webhook_event_pk PRIMARY KEY (webhook_id, event),
-	CONSTRAINT "FK__webhook_e__webho__0A9D95DB" FOREIGN KEY(webhook_id) REFERENCES webhooks (webhook_id) ON DELETE CASCADE
+	CONSTRAINT "FK__webhook_e__webho__0D7A0286" FOREIGN KEY(webhook_id) REFERENCES webhooks (webhook_id) ON DELETE CASCADE
+)
+
+
+CREATE TABLE assessments (
+	assessment_id VARCHAR(50) COLLATE "SQL_Latin1_General_CP1_CI_AS" NOT NULL,
+	trace_id VARCHAR(50) COLLATE "SQL_Latin1_General_CP1_CI_AS" NOT NULL,
+	name VARCHAR(250) COLLATE "SQL_Latin1_General_CP1_CI_AS" NOT NULL,
+	assessment_type VARCHAR(20) COLLATE "SQL_Latin1_General_CP1_CI_AS" NOT NULL,
+	value VARCHAR COLLATE "SQL_Latin1_General_CP1_CI_AS" NOT NULL,
+	error VARCHAR COLLATE "SQL_Latin1_General_CP1_CI_AS",
+	created_timestamp BIGINT NOT NULL,
+	last_updated_timestamp BIGINT NOT NULL,
+	source_type VARCHAR(50) COLLATE "SQL_Latin1_General_CP1_CI_AS" NOT NULL,
+	source_id VARCHAR(250) COLLATE "SQL_Latin1_General_CP1_CI_AS",
+	run_id VARCHAR(32) COLLATE "SQL_Latin1_General_CP1_CI_AS",
+	span_id VARCHAR(50) COLLATE "SQL_Latin1_General_CP1_CI_AS",
+	rationale VARCHAR COLLATE "SQL_Latin1_General_CP1_CI_AS",
+	overrides VARCHAR(50) COLLATE "SQL_Latin1_General_CP1_CI_AS",
+	valid BIT NOT NULL,
+	assessment_metadata VARCHAR COLLATE "SQL_Latin1_General_CP1_CI_AS",
+	CONSTRAINT assessments_pk PRIMARY KEY (assessment_id),
+	CONSTRAINT fk_assessments_trace_id FOREIGN KEY(trace_id) REFERENCES trace_info (request_id) ON DELETE CASCADE
 )
 
 
---FILE---
@@ -182,6 +182,28 @@ CREATE TABLE webhook_events (
 )
 
 
+CREATE TABLE assessments (
+	assessment_id VARCHAR(50) NOT NULL,
+	trace_id VARCHAR(50) NOT NULL,
+	name VARCHAR(250) NOT NULL,
+	assessment_type VARCHAR(20) NOT NULL,
+	value TEXT NOT NULL,
+	error TEXT,
+	created_timestamp BIGINT NOT NULL,
+	last_updated_timestamp BIGINT NOT NULL,
+	source_type VARCHAR(50) NOT NULL,
+	source_id VARCHAR(250),
+	run_id VARCHAR(32),
+	span_id VARCHAR(50),
+	rationale TEXT,
+	overrides VARCHAR(50),
+	valid TINYINT NOT NULL,
+	assessment_metadata TEXT,
+	PRIMARY KEY (assessment_id),
+	CONSTRAINT fk_assessments_trace_id FOREIGN KEY(trace_id) REFERENCES trace_info (request_id) ON DELETE CASCADE
+)
+
+
 CREATE TABLE latest_metrics (
 	key VARCHAR(250) NOT NULL,
 	value DOUBLE NOT NULL,
---FILE---
@@ -183,6 +183,28 @@ CREATE TABLE webhook_events (
 )
 
 
+CREATE TABLE assessments (
+	assessment_id VARCHAR(50) NOT NULL,
+	trace_id VARCHAR(50) NOT NULL,
+	name VARCHAR(250) NOT NULL,
+	assessment_type VARCHAR(20) NOT NULL,
+	value TEXT NOT NULL,
+	error TEXT,
+	created_timestamp BIGINT NOT NULL,
+	last_updated_timestamp BIGINT NOT NULL,
+	source_type VARCHAR(50) NOT NULL,
+	source_id VARCHAR(250),
+	run_id VARCHAR(32),
+	span_id VARCHAR(50),
+	rationale TEXT,
+	overrides VARCHAR(50),
+	valid BOOLEAN NOT NULL,
+	assessment_metadata TEXT,
+	CONSTRAINT assessments_pk PRIMARY KEY (assessment_id),
+	CONSTRAINT fk_assessments_trace_id FOREIGN KEY(trace_id) REFERENCES trace_info (request_id) ON DELETE CASCADE
+)
+
+
 CREATE TABLE latest_metrics (
 	key VARCHAR(250) NOT NULL,
 	value DOUBLE PRECISION NOT NULL,
---FILE---
@@ -184,6 +184,28 @@ CREATE TABLE webhook_events (
 )
 
 
+CREATE TABLE assessments (
+	assessment_id VARCHAR(50) NOT NULL,
+	trace_id VARCHAR(50) NOT NULL,
+	name VARCHAR(250) NOT NULL,
+	assessment_type VARCHAR(20) NOT NULL,
+	value TEXT NOT NULL,
+	error TEXT,
+	created_timestamp BIGINT NOT NULL,
+	last_updated_timestamp BIGINT NOT NULL,
+	source_type VARCHAR(50) NOT NULL,
+	source_id VARCHAR(250),
+	run_id VARCHAR(32),
+	span_id VARCHAR(50),
+	rationale TEXT,
+	overrides VARCHAR(50),
+	valid BOOLEAN NOT NULL,
+	assessment_metadata TEXT,
+	CONSTRAINT assessments_pk PRIMARY KEY (assessment_id),
+	CONSTRAINT fk_assessments_trace_id FOREIGN KEY(trace_id) REFERENCES trace_info (request_id) ON DELETE CASCADE
+)
+
+
 CREATE TABLE latest_metrics (
 	key VARCHAR(250) NOT NULL,
 	value FLOAT NOT NULL,
---FILE---
@@ -45,16 +45,19 @@
 }
 
 _PYPROJECT_TOML_FILES = {
-    "skinny/pyproject.toml": {
-        10: 'version = "{new_version}"',
-    },
     "pyproject.toml": {
         12: 'version = "{new_version}"',
     },
     "pyproject.release.toml": {
         12: 'version = "{new_version}"',
         30: '  "mlflow-skinny=={new_version}",',
     },
+    "libs/skinny/pyproject.toml": {
+        10: 'version = "{new_version}"',
+    },
+    "libs/tracing/pyproject.toml": {
+        7: 'version = "{new_version}"',
+    },
 }
 
 _R_FILES = {
---FILE---
@@ -17,6 +17,7 @@
 from mlflow.protos.assessments_pb2 import Assessment as ProtoAssessment
 from mlflow.protos.assessments_pb2 import Expectation as ProtoExpectation
 from mlflow.protos.assessments_pb2 import Feedback as ProtoFeedback
+from mlflow.tracing.constant import AssessmentMetadataKey
 from mlflow.utils.proto_json_utils import proto_timestamp_to_milliseconds
 
 
@@ -406,3 +407,25 @@ def test_assessment_value_assignment():
 
     expectation.value = 0.9
     assert expectation.value == 0.9
+
+
+@pytest.mark.parametrize(
+    ("metadata", "explicit_run_id", "expected_run_id"),
+    [
+        ({AssessmentMetadataKey.SOURCE_RUN_ID: "run123"}, None, "run123"),
+        ({"other_key": "value"}, "explicit_run", "explicit_run"),
+        ({"other_key": "value"}, None, None),
+        (None, None, None),
+    ],
+)
+def test_run_id_handling(metadata, explicit_run_id, expected_run_id):
+    feedback = Feedback(name="test", value=True, metadata=metadata)
+    if explicit_run_id:
+        feedback.run_id = explicit_run_id
+
+    assert feedback.run_id == expected_run_id
+    assert not hasattr(feedback.to_proto(), "run_id")
+
+    if expected_run_id and not explicit_run_id:
+        recovered = Feedback.from_proto(feedback.to_proto())
+        assert recovered.run_id == expected_run_id
---FILE---
@@ -66,3 +66,11 @@ def test_assessment_source_case_insensitivity():
     assert source_4.source_type == "LLM_JUDGE"
     assert source_5.source_type == "LLM_JUDGE"
     assert source_6.source_type == "LLM_JUDGE"
+
+
+def test_ai_judge_deprecation_warning():
+    with pytest.warns(DeprecationWarning, match="AI_JUDGE is deprecated. Use LLM_JUDGE instead."):
+        source = AssessmentSource(source_type="AI_JUDGE", source_id="ai_1")
+
+    assert source.source_type == "LLM_JUDGE"
+    assert source.source_id == "ai_1"
---FILE---
@@ -59,6 +59,28 @@ def chat_response():
     }
 
 
+def completions_response():
+    return {
+        "id": "chatcmpl-abc123",
+        "object": "text.completion",
+        "created": 1677858242,
+        "model": "gpt-4o-mini",
+        "usage": {
+            "prompt_tokens": 13,
+            "completion_tokens": 7,
+            "total_tokens": 20,
+        },
+        "choices": [
+            {
+                "text": "\n\nThis is a test!",
+                "index": 0,
+                "finish_reason": "stop",
+            }
+        ],
+        "headers": {"Content-Type": "application/json"},
+    }
+
+
 @pytest.mark.asyncio
 async def test_chat():
     resp = chat_response()
@@ -219,9 +241,9 @@ def completions_config():
     }
 
 
+@pytest.mark.parametrize("resp", [completions_response(), chat_response()])
 @pytest.mark.asyncio
-async def test_completions():
-    resp = chat_response()
+async def test_completions(resp):
     config = completions_config()
     mock_client = mock_http_client(MockAsyncResponse(resp))
 
---FILE---
@@ -1,6 +1,16 @@
 import pytest
 
 from mlflow.genai.datasets import create_dataset, delete_dataset, get_dataset
+from mlflow.genai.scheduled_scorers import (
+    ScorerScheduleConfig,
+    add_scheduled_scorer,
+    delete_scheduled_scorer,
+    get_scheduled_scorer,
+    list_scheduled_scorers,
+    set_scheduled_scorers,
+    update_scheduled_scorer,
+)
+from mlflow.genai.scorers.base import Scorer
 
 
 # Test `mlflow.genai` namespace
@@ -41,3 +51,65 @@ def test_get_dataset_raises_when_agents_not_installed():
 def test_delete_dataset_raises_when_agents_not_installed():
     with pytest.raises(ImportError, match="The `databricks-agents` package is required"):
         delete_dataset("test_dataset")
+
+
+class MockScorer(Scorer):
+    """Mock scorer for testing purposes."""
+
+    name: str = "mock_scorer"
+
+    def __call__(self, *, outputs=None, **kwargs):
+        return {"score": 1.0}
+
+
+def test_add_scheduled_scorer_raises_when_agents_not_installed():
+    mock_scorer = MockScorer()
+
+    with pytest.raises(ImportError, match="The `databricks-agents` package is required"):
+        add_scheduled_scorer(
+            experiment_id="test_experiment",
+            scheduled_scorer_name="test_scorer",
+            scorer=mock_scorer,
+            sample_rate=0.5,
+            filter_string="test_filter",
+        )
+
+
+def test_update_scheduled_scorer_raises_when_agents_not_installed():
+    mock_scorer = MockScorer()
+
+    with pytest.raises(ImportError, match="The `databricks-agents` package is required"):
+        update_scheduled_scorer(
+            experiment_id="test_experiment",
+            scheduled_scorer_name="test_scorer",
+            scorer=mock_scorer,
+            sample_rate=0.5,
+            filter_string="test_filter",
+        )
+
+
+def test_delete_scheduled_scorer_raises_when_agents_not_installed():
+    with pytest.raises(ImportError, match="The `databricks-agents` package is required"):
+        delete_scheduled_scorer(
+            experiment_id="test_experiment", scheduled_scorer_name="test_scorer"
+        )
+
+
+def test_get_scheduled_scorer_raises_when_agents_not_installed():
+    with pytest.raises(ImportError, match="The `databricks-agents` package is required"):
+        get_scheduled_scorer(experiment_id="test_experiment", scheduled_scorer_name="test_scorer")
+
+
+def test_list_scheduled_scorers_raises_when_agents_not_installed():
+    with pytest.raises(ImportError, match="The `databricks-agents` package is required"):
+        list_scheduled_scorers(experiment_id="test_experiment")
+
+
+def test_set_scheduled_scorers_raises_when_agents_not_installed():
+    mock_scorer = MockScorer()
+    scheduled_scorer = ScorerScheduleConfig(
+        scorer=mock_scorer, scheduled_scorer_name="test_scorer", sample_rate=0.5
+    )
+
+    with pytest.raises(ImportError, match="The `databricks-agents` package is required"):
+        set_scheduled_scorers(experiment_id="test_experiment", scheduled_scorers=[scheduled_scorer])
---FILE---
@@ -1,13 +1,5 @@
-import pytest
-
 from mlflow.genai.scheduled_scorers import (
     ScorerScheduleConfig,
-    add_scheduled_scorer,
-    delete_scheduled_scorer,
-    get_scheduled_scorer,
-    list_scheduled_scorers,
-    set_scheduled_scorers,
-    update_scheduled_scorer,
 )
 from mlflow.genai.scorers.base import Scorer
 
@@ -35,56 +27,3 @@ def test_scheduled_scorer_class_instantiation():
     assert scheduled_scorer.scheduled_scorer_name == "test_scorer"
     assert scheduled_scorer.sample_rate == 0.5
     assert scheduled_scorer.filter_string == "test_filter"
-
-
-def test_add_scheduled_scorer_raises_when_agents_not_installed():
-    mock_scorer = MockScorer()
-
-    with pytest.raises(ImportError, match="The `databricks-agents` package is required"):
-        add_scheduled_scorer(
-            experiment_id="test_experiment",
-            scheduled_scorer_name="test_scorer",
-            scorer=mock_scorer,
-            sample_rate=0.5,
-            filter_string="test_filter",
-        )
-
-
-def test_update_scheduled_scorer_raises_when_agents_not_installed():
-    mock_scorer = MockScorer()
-
-    with pytest.raises(ImportError, match="The `databricks-agents` package is required"):
-        update_scheduled_scorer(
-            experiment_id="test_experiment",
-            scheduled_scorer_name="test_scorer",
-            scorer=mock_scorer,
-            sample_rate=0.5,
-            filter_string="test_filter",
-        )
-
-
-def test_delete_scheduled_scorer_raises_when_agents_not_installed():
-    with pytest.raises(ImportError, match="The `databricks-agents` package is required"):
-        delete_scheduled_scorer(
-            experiment_id="test_experiment", scheduled_scorer_name="test_scorer"
-        )
-
-
-def test_get_scheduled_scorer_raises_when_agents_not_installed():
-    with pytest.raises(ImportError, match="The `databricks-agents` package is required"):
-        get_scheduled_scorer(experiment_id="test_experiment", scheduled_scorer_name="test_scorer")
-
-
-def test_list_scheduled_scorers_raises_when_agents_not_installed():
-    with pytest.raises(ImportError, match="The `databricks-agents` package is required"):
-        list_scheduled_scorers(experiment_id="test_experiment")
-
-
-def test_set_scheduled_scorers_raises_when_agents_not_installed():
-    mock_scorer = MockScorer()
-    scheduled_scorer = ScorerScheduleConfig(
-        scorer=mock_scorer, scheduled_scorer_name="test_scorer", sample_rate=0.5
-    )
-
-    with pytest.raises(ImportError, match="The `databricks-agents` package is required"):
-        set_scheduled_scorers(experiment_id="test_experiment", scheduled_scorers=[scheduled_scorer])
---FILE---
@@ -184,6 +184,28 @@ CREATE TABLE webhook_events (
 )
 
 
+CREATE TABLE assessments (
+	assessment_id VARCHAR(50) NOT NULL,
+	trace_id VARCHAR(50) NOT NULL,
+	name VARCHAR(250) NOT NULL,
+	assessment_type VARCHAR(20) NOT NULL,
+	value TEXT NOT NULL,
+	error TEXT,
+	created_timestamp BIGINT NOT NULL,
+	last_updated_timestamp BIGINT NOT NULL,
+	source_type VARCHAR(50) NOT NULL,
+	source_id VARCHAR(250),
+	run_id VARCHAR(32),
+	span_id VARCHAR(50),
+	rationale TEXT,
+	overrides VARCHAR(50),
+	valid BOOLEAN NOT NULL,
+	assessment_metadata TEXT,
+	CONSTRAINT assessments_pk PRIMARY KEY (assessment_id),
+	CONSTRAINT fk_assessments_trace_id FOREIGN KEY(trace_id) REFERENCES trace_info (request_id) ON DELETE CASCADE
+)
+
+
 CREATE TABLE latest_metrics (
 	key VARCHAR(250) NOT NULL,
 	value FLOAT NOT NULL,
---FILE---
@@ -7,6 +7,9 @@ RUN apt-get -y update && DEBIAN_FRONTEND=noninteractive TZ=Etc/UTC apt-get insta
 RUN curl --fail -L https://repo.anaconda.com/miniconda/Miniconda3-latest-Linux-x86_64.sh > miniconda.sh
 RUN bash ./miniconda.sh -b -p /miniconda && rm ./miniconda.sh
 ENV PATH="/miniconda/bin:$PATH"
+# Remove default channels to avoid `CondaToSNonInteractiveError`.
+# See https://github.com/mlflow/mlflow/pull/16752 for more details.
+RUN conda config --system --remove channels defaults && conda config --system --add channels conda-forge
 
 
 # Setup Java
---FILE---
@@ -7,6 +7,9 @@ RUN apt-get -y update && DEBIAN_FRONTEND=noninteractive TZ=Etc/UTC apt-get insta
 RUN curl --fail -L https://repo.anaconda.com/miniconda/Miniconda3-latest-Linux-x86_64.sh > miniconda.sh
 RUN bash ./miniconda.sh -b -p /miniconda && rm ./miniconda.sh
 ENV PATH="/miniconda/bin:$PATH"
+# Remove default channels to avoid `CondaToSNonInteractiveError`.
+# See https://github.com/mlflow/mlflow/pull/16752 for more details.
+RUN conda config --system --remove channels defaults && conda config --system --add channels conda-forge
 
 
 # Setup Java
---FILE---
@@ -1669,6 +1669,9 @@ def test_upload_trace_data(databricks_artifact_repo_trace, cred_type):
             return_value=([cred_info], None),
         ),
         mock.patch("requests.Session.request", return_value=MockResponse(b"{}")),
+        mock.patch.object(databricks_artifact_repo_trace, "chunk_thread_pool") as mock_thread_pool,
     ):
         trace_data = json.dumps({"spans": [], "request": None, "response": None})
         databricks_artifact_repo_trace.upload_trace_data(trace_data)
+    # Verify that threading is not used in upload_trace_data
+    mock_thread_pool.submit.assert_not_called()
---FILE---
@@ -16,9 +16,13 @@
 
 import mlflow
 from mlflow.entities import (
+    AssessmentSource,
+    AssessmentSourceType,
     Dataset,
     DatasetInput,
+    Expectation,
     ExperimentTag,
+    Feedback,
     InputTag,
     LifecycleStage,
     Metric,
@@ -32,6 +36,7 @@
     ViewType,
     _DatasetSummary,
 )
+from mlflow.entities.assessment import ExpectationValue, FeedbackValue
 from mlflow.entities.trace_status import TraceStatus
 from mlflow.exceptions import MissingConfigException, MlflowException
 from mlflow.models import Model
@@ -3505,6 +3510,408 @@ def test_traces_not_listed_as_runs(tmp_path):
             mock_debug.assert_not_called()
 
 
+def test_create_and_get_assessment(store_and_trace_info):
+    store, trace_info = store_and_trace_info
+
+    feedback = Feedback(
+        trace_id=trace_info.request_id,
+        name="correctness",
+        value=True,
+        rationale="The response is correct and well-formatted",
+        source=AssessmentSource(
+            source_type=AssessmentSourceType.HUMAN, source_id="evaluator@company.com"
+        ),
+        metadata={"project": "test-project", "version": "1.0"},
+        span_id="span-123",
+    )
+
+    created_feedback = store.create_assessment(feedback)
+    assert created_feedback.assessment_id is not None
+    assert created_feedback.assessment_id.startswith("a-")
+    assert created_feedback.trace_id == trace_info.request_id
+    assert created_feedback.create_time_ms is not None
+    assert created_feedback.name == "correctness"
+    assert created_feedback.value is True
+    assert created_feedback.rationale == "The response is correct and well-formatted"
+    assert created_feedback.metadata == {"project": "test-project", "version": "1.0"}
+    assert created_feedback.span_id == "span-123"
+    assert created_feedback.valid
+
+    expectation = Expectation(
+        trace_id=trace_info.request_id,
+        name="expected_response",
+        value="The capital of France is Paris.",
+        source=AssessmentSource(
+            source_type=AssessmentSourceType.HUMAN, source_id="annotator@company.com"
+        ),
+        metadata={"context": "geography-qa", "difficulty": "easy"},
+        span_id="span-456",
+    )
+
+    created_expectation = store.create_assessment(expectation)
+    assert created_expectation.assessment_id != created_feedback.assessment_id
+    assert created_expectation.trace_id == trace_info.request_id
+    assert created_expectation.value == "The capital of France is Paris."
+    assert created_expectation.metadata == {"context": "geography-qa", "difficulty": "easy"}
+    assert created_expectation.span_id == "span-456"
+    assert created_expectation.valid
+
+    retrieved_feedback = store.get_assessment(trace_info.request_id, created_feedback.assessment_id)
+    assert retrieved_feedback.name == "correctness"
+    assert retrieved_feedback.value is True
+    assert retrieved_feedback.rationale == "The response is correct and well-formatted"
+    assert retrieved_feedback.metadata == {"project": "test-project", "version": "1.0"}
+    assert retrieved_feedback.span_id == "span-123"
+    assert retrieved_feedback.trace_id == trace_info.request_id
+    assert retrieved_feedback.valid
+
+    retrieved_expectation = store.get_assessment(
+        trace_info.request_id, created_expectation.assessment_id
+    )
+    assert retrieved_expectation.value == "The capital of France is Paris."
+    assert retrieved_expectation.metadata == {"context": "geography-qa", "difficulty": "easy"}
+    assert retrieved_expectation.span_id == "span-456"
+    assert retrieved_expectation.trace_id == trace_info.request_id
+    assert retrieved_expectation.valid is None
+
+
+def test_get_assessment_errors(store_and_trace_info):
+    store, trace_info = store_and_trace_info
+
+    with pytest.raises(MlflowException, match=r"Trace with ID 'fake_trace' not found"):
+        store.get_assessment("fake_trace", "fake_assessment")
+
+    with pytest.raises(
+        MlflowException,
+        match=r"Assessment with ID 'fake_assessment' not found for trace",
+    ):
+        store.get_assessment(trace_info.request_id, "fake_assessment")
+
+
+def test_update_assessment_feedback(store_and_trace_info):
+    store, trace_info = store_and_trace_info
+
+    original_feedback = Feedback(
+        trace_id=trace_info.request_id,
+        name="correctness",
+        value=True,
+        rationale="Original rationale",
+        source=AssessmentSource(
+            source_type=AssessmentSourceType.HUMAN, source_id="evaluator@company.com"
+        ),
+        metadata={"project": "test-project", "version": "1.0"},
+        span_id="span-123",
+    )
+
+    created_feedback = store.create_assessment(original_feedback)
+    original_id = created_feedback.assessment_id
+
+    updated_feedback = store.update_assessment(
+        trace_id=trace_info.request_id,
+        assessment_id=original_id,
+        name="correctness_updated",
+        feedback=FeedbackValue(value=False),
+        rationale="Updated rationale",
+        metadata={"project": "test-project", "version": "2.0", "new_field": "added"},
+    )
+
+    assert updated_feedback.assessment_id == original_id
+    assert updated_feedback.name == "correctness_updated"
+    assert updated_feedback.value is False
+    assert updated_feedback.rationale == "Updated rationale"
+    assert updated_feedback.metadata == {
+        "project": "test-project",
+        "version": "2.0",
+        "new_field": "added",
+    }
+    assert updated_feedback.span_id == "span-123"
+    assert updated_feedback.source.source_id == "evaluator@company.com"
+    assert updated_feedback.valid is True
+
+    retrieved = store.get_assessment(trace_info.request_id, original_id)
+    assert retrieved.value is False
+    assert retrieved.name == "correctness_updated"
+    assert retrieved.rationale == "Updated rationale"
+
+
+def test_update_assessment_expectation(store_and_trace_info):
+    store, trace_info = store_and_trace_info
+
+    original_expectation = Expectation(
+        trace_id=trace_info.request_id,
+        name="expected_response",
+        value="The capital of France is Paris.",
+        source=AssessmentSource(
+            source_type=AssessmentSourceType.HUMAN, source_id="annotator@company.com"
+        ),
+        metadata={"context": "geography-qa"},
+        span_id="span-456",
+    )
+
+    created_expectation = store.create_assessment(original_expectation)
+    original_id = created_expectation.assessment_id
+
+    updated_expectation = store.update_assessment(
+        trace_id=trace_info.request_id,
+        assessment_id=original_id,
+        expectation=ExpectationValue(value="The capital and largest city of France is Paris."),
+        metadata={"context": "geography-qa", "updated": "true"},
+    )
+
+    assert updated_expectation.assessment_id == original_id
+    assert updated_expectation.name == "expected_response"
+    assert updated_expectation.value == "The capital and largest city of France is Paris."
+    assert updated_expectation.metadata == {"context": "geography-qa", "updated": "true"}
+    assert updated_expectation.span_id == "span-456"
+    assert updated_expectation.source.source_id == "annotator@company.com"
+
+
+def test_update_assessment_partial_fields(store_and_trace_info):
+    store, trace_info = store_and_trace_info
+
+    original_feedback = Feedback(
+        trace_id=trace_info.request_id,
+        name="quality",
+        value=5,
+        rationale="Original rationale",
+        source=AssessmentSource(source_type=AssessmentSourceType.CODE),
+        metadata={"scorer": "automated"},
+    )
+
+    created_feedback = store.create_assessment(original_feedback)
+    original_id = created_feedback.assessment_id
+
+    updated_feedback = store.update_assessment(
+        trace_id=trace_info.request_id,
+        assessment_id=original_id,
+        rationale="Updated rationale only",
+    )
+
+    assert updated_feedback.assessment_id == original_id
+    assert updated_feedback.name == "quality"
+    assert updated_feedback.value == 5
+    assert updated_feedback.rationale == "Updated rationale only"
+    assert updated_feedback.metadata == {"scorer": "automated"}
+
+
+def test_update_assessment_type_validation(store_and_trace_info):
+    store, trace_info = store_and_trace_info
+
+    feedback = Feedback(
+        trace_id=trace_info.request_id,
+        name="test_feedback",
+        value="original",
+        source=AssessmentSource(source_type=AssessmentSourceType.CODE),
+    )
+    created_feedback = store.create_assessment(feedback)
+
+    with pytest.raises(
+        MlflowException, match=r"Cannot update expectation value on a Feedback assessment"
+    ):
+        store.update_assessment(
+            trace_id=trace_info.request_id,
+            assessment_id=created_feedback.assessment_id,
+            expectation=ExpectationValue(value="This should fail"),
+        )
+
+    expectation = Expectation(
+        trace_id=trace_info.request_id,
+        name="test_expectation",
+        value="original_expected",
+        source=AssessmentSource(source_type=AssessmentSourceType.HUMAN),
+    )
+    created_expectation = store.create_assessment(expectation)
+
+    with pytest.raises(
+        MlflowException, match=r"Cannot update feedback value on an Expectation assessment"
+    ):
+        store.update_assessment(
+            trace_id=trace_info.request_id,
+            assessment_id=created_expectation.assessment_id,
+            feedback=FeedbackValue(value="This should fail"),
+        )
+
+
+def test_update_assessment_errors(store_and_trace_info):
+    store, trace_info = store_and_trace_info
+
+    with pytest.raises(MlflowException, match=r"Trace with ID 'fake_trace' not found"):
+        store.update_assessment(
+            trace_id="fake_trace", assessment_id="fake_assessment", rationale="This should fail"
+        )
+
+    with pytest.raises(
+        MlflowException,
+        match=r"Assessment with ID 'fake_assessment' not found for trace",
+    ):
+        store.update_assessment(
+            trace_id=trace_info.request_id,
+            assessment_id="fake_assessment",
+            rationale="This should fail",
+        )
+
+
+def test_update_assessment_metadata_merging(store_and_trace_info):
+    store, trace_info = store_and_trace_info
+
+    original = Feedback(
+        trace_id=trace_info.request_id,
+        name="test",
+        value="original",
+        source=AssessmentSource(source_type=AssessmentSourceType.CODE),
+        metadata={"keep": "this", "override": "old_value", "remove_me": "will_stay"},
+    )
+
+    created = store.create_assessment(original)
+
+    updated = store.update_assessment(
+        trace_id=trace_info.request_id,
+        assessment_id=created.assessment_id,
+        metadata={"override": "new_value", "new_key": "new_value"},
+    )
+
+    expected_metadata = {
+        "keep": "this",
+        "override": "new_value",
+        "remove_me": "will_stay",
+        "new_key": "new_value",
+    }
+    assert updated.metadata == expected_metadata
+
+
+def test_update_assessment_timestamps(store_and_trace_info):
+    store, trace_info = store_and_trace_info
+
+    original = Feedback(
+        trace_id=trace_info.request_id,
+        name="test",
+        value="original",
+        source=AssessmentSource(source_type=AssessmentSourceType.CODE),
+    )
+
+    created = store.create_assessment(original)
+    original_create_time = created.create_time_ms
+    original_update_time = created.last_update_time_ms
+
+    time.sleep(0.001)
+
+    updated = store.update_assessment(
+        trace_id=trace_info.request_id,
+        assessment_id=created.assessment_id,
+        name="updated_name",
+    )
+
+    assert updated.create_time_ms == original_create_time
+    assert updated.last_update_time_ms > original_update_time
+
+
+def test_create_assessment_with_overrides(store_and_trace_info):
+    store, trace_info = store_and_trace_info
+
+    original_feedback = Feedback(
+        trace_id=trace_info.request_id,
+        name="quality",
+        value="poor",
+        source=AssessmentSource(source_type=AssessmentSourceType.LLM_JUDGE),
+    )
+
+    created_original = store.create_assessment(original_feedback)
+
+    override_feedback = Feedback(
+        trace_id=trace_info.request_id,
+        name="quality",
+        value="excellent",
+        source=AssessmentSource(source_type=AssessmentSourceType.HUMAN),
+        overrides=created_original.assessment_id,
+    )
+
+    created_override = store.create_assessment(override_feedback)
+
+    assert created_override.overrides == created_original.assessment_id
+    assert created_override.value == "excellent"
+    assert created_override.valid is True
+
+    retrieved_original = store.get_assessment(trace_info.request_id, created_original.assessment_id)
+    assert retrieved_original.valid is False
+    assert retrieved_original.value == "poor"
+
+
+def test_create_assessment_override_nonexistent(store_and_trace_info):
+    store, trace_info = store_and_trace_info
+
+    override_feedback = Feedback(
+        trace_id=trace_info.request_id,
+        name="quality",
+        value="excellent",
+        source=AssessmentSource(source_type=AssessmentSourceType.HUMAN),
+        overrides="nonexistent-assessment-id",
+    )
+
+    with pytest.raises(
+        MlflowException, match=r"Assessment with ID 'nonexistent-assessment-id' not found"
+    ):
+        store.create_assessment(override_feedback)
+
+
+def test_delete_assessment_idempotent(store_and_trace_info):
+    store, trace_info = store_and_trace_info
+
+    feedback = Feedback(
+        trace_id=trace_info.request_id,
+        name="test",
+        value="test_value",
+        source=AssessmentSource(source_type=AssessmentSourceType.CODE),
+    )
+
+    created_feedback = store.create_assessment(feedback)
+
+    retrieved = store.get_assessment(trace_info.request_id, created_feedback.assessment_id)
+    assert retrieved.assessment_id == created_feedback.assessment_id
+
+    store.delete_assessment(trace_info.request_id, created_feedback.assessment_id)
+
+    with pytest.raises(
+        MlflowException,
+        match=rf"Assessment with ID '{created_feedback.assessment_id}' not found for trace",
+    ):
+        store.get_assessment(trace_info.request_id, created_feedback.assessment_id)
+
+    store.delete_assessment(trace_info.request_id, created_feedback.assessment_id)
+    store.delete_assessment(trace_info.request_id, "fake_assessment_id")
+
+
+def test_delete_assessment_override_behavior(store_and_trace_info):
+    store, trace_info = store_and_trace_info
+
+    original = store.create_assessment(
+        Feedback(
+            trace_id=trace_info.request_id,
+            name="original",
+            value="original_value",
+            source=AssessmentSource(source_type=AssessmentSourceType.CODE),
+        ),
+    )
+
+    override = store.create_assessment(
+        Feedback(
+            trace_id=trace_info.request_id,
+            name="override",
+            value="override_value",
+            source=AssessmentSource(source_type=AssessmentSourceType.HUMAN),
+            overrides=original.assessment_id,
+        ),
+    )
+
+    assert store.get_assessment(trace_info.request_id, original.assessment_id).valid is False
+    assert store.get_assessment(trace_info.request_id, override.assessment_id).valid is True
+
+    store.delete_assessment(trace_info.request_id, override.assessment_id)
+
+    with pytest.raises(MlflowException, match="not found"):
+        store.get_assessment(trace_info.request_id, override.assessment_id)
+    assert store.get_assessment(trace_info.request_id, original.assessment_id).valid is True
+
+
 def test_get_experiment_missing_and_empty_metadata_file(tmp_path):
     fs = FileStore(str(tmp_path))
 
---FILE---
@@ -973,7 +973,8 @@ def test_set_trace_tag():
         assert res is None
 
 
-def test_log_assessment_feedback():
+@pytest.mark.parametrize("is_databricks", [True, False])
+def test_log_assessment_feedback(is_databricks):
     creds = MlflowHostCreds("https://hello")
     store = RestStore(lambda: creds)
     response = mock.MagicMock()
@@ -1030,7 +1031,8 @@ def test_log_assessment_feedback():
         assert res.value == feedback.value
 
 
-def test_log_assessment_expectation():
+@pytest.mark.parametrize("is_databricks", [True, False])
+def test_log_assessment_expectation(is_databricks):
     creds = MlflowHostCreds("https://hello")
     store = RestStore(lambda: creds)
     response = mock.MagicMock()
@@ -1086,6 +1088,7 @@ def test_log_assessment_expectation():
         assert res.value == expectation.value
 
 
+@pytest.mark.parametrize("is_databricks", [True, False])
 @pytest.mark.parametrize(
     ("updates", "expected_request_json"),
     [
@@ -1130,7 +1133,7 @@ def test_log_assessment_expectation():
         ),
     ],
 )
-def test_update_assessment(updates, expected_request_json):
+def test_update_assessment(updates, expected_request_json, is_databricks):
     creds = MlflowHostCreds("https://hello")
     store = RestStore(lambda: creds)
     response = mock.MagicMock()
@@ -1174,7 +1177,8 @@ def test_update_assessment(updates, expected_request_json):
         assert isinstance(res, Assessment)
 
 
-def test_get_assessment():
+@pytest.mark.parametrize("is_databricks", [True, False])
+def test_get_assessment(is_databricks):
     creds = MlflowHostCreds("https://hello")
     store = RestStore(lambda: creds)
     response = mock.MagicMock()
@@ -1222,7 +1226,8 @@ def test_get_assessment():
     assert res.value == "test value"
 
 
-def test_delete_assessment():
+@pytest.mark.parametrize("is_databricks", [True, False])
+def test_delete_assessment(is_databricks):
     creds = MlflowHostCreds("https://hello")
     store = RestStore(lambda: creds)
     response = mock.MagicMock()
---FILE---
@@ -22,8 +22,12 @@
 import mlflow.store.db.base_sql_model
 from mlflow import entities
 from mlflow.entities import (
+    AssessmentSource,
+    AssessmentSourceType,
+    Expectation,
     Experiment,
     ExperimentTag,
+    Feedback,
     Metric,
     Param,
     RunStatus,
@@ -33,6 +37,7 @@
     _DatasetSummary,
     trace_location,
 )
+from mlflow.entities.assessment import ExpectationValue, FeedbackValue
 from mlflow.entities.logged_model_output import LoggedModelOutput
 from mlflow.entities.logged_model_parameter import LoggedModelParameter
 from mlflow.entities.logged_model_status import LoggedModelStatus
@@ -194,6 +199,26 @@ def store(tmp_path: Path):
     _cleanup_database(store)
 
 
+@pytest.fixture
+def store_and_trace_info(store):
+    exp_id = store.create_experiment("test")
+    timestamp_ms = get_current_time_millis()
+    return store, store.start_trace(
+        TraceInfo(
+            trace_id=f"tr-{uuid.uuid4()}",
+            trace_location=trace_location.TraceLocation.from_experiment_id(exp_id),
+            request_time=timestamp_ms,
+            execution_duration=0,
+            state=TraceState.OK,
+            tags={},
+            trace_metadata={},
+            client_request_id=f"tr-{uuid.uuid4()}",
+            request_preview=None,
+            response_preview=None,
+        ),
+    )
+
+
 def _get_store(tmp_path: Path):
     db_uri = MLFLOW_TRACKING_URI.get() or f"{DB_URI}{tmp_path / 'temp.db'}"
     artifact_uri = tmp_path / "artifacts"
@@ -5632,3 +5657,460 @@ def test_log_batch_logged_model(store: SqlAlchemyStore):
     actual_metrics = sorted(model.metrics, key=lambda m: m.key)
     expected_metrics = sorted([metric, another_metric, *metrics], key=lambda m: m.key)
     assert actual_metrics == expected_metrics
+
+
+def test_create_and_get_assessment(store_and_trace_info):
+    store, trace_info = store_and_trace_info
+
+    feedback = Feedback(
+        trace_id=trace_info.request_id,
+        name="correctness",
+        value=True,
+        rationale="The response is correct and well-formatted",
+        source=AssessmentSource(
+            source_type=AssessmentSourceType.HUMAN, source_id="evaluator@company.com"
+        ),
+        metadata={"project": "test-project", "version": "1.0"},
+        span_id="span-123",
+    )
+
+    created_feedback = store.create_assessment(feedback)
+    assert created_feedback.assessment_id is not None
+    assert created_feedback.assessment_id.startswith("a-")
+    assert created_feedback.trace_id == trace_info.request_id
+    assert created_feedback.create_time_ms is not None
+    assert created_feedback.name == "correctness"
+    assert created_feedback.value is True
+    assert created_feedback.rationale == "The response is correct and well-formatted"
+    assert created_feedback.metadata == {"project": "test-project", "version": "1.0"}
+    assert created_feedback.span_id == "span-123"
+    assert created_feedback.valid
+
+    expectation = Expectation(
+        trace_id=trace_info.request_id,
+        name="expected_response",
+        value="The capital of France is Paris.",
+        source=AssessmentSource(
+            source_type=AssessmentSourceType.HUMAN, source_id="annotator@company.com"
+        ),
+        metadata={"context": "geography-qa", "difficulty": "easy"},
+        span_id="span-456",
+    )
+
+    created_expectation = store.create_assessment(expectation)
+    assert created_expectation.assessment_id != created_feedback.assessment_id
+    assert created_expectation.trace_id == trace_info.request_id
+    assert created_expectation.value == "The capital of France is Paris."
+    assert created_expectation.metadata == {"context": "geography-qa", "difficulty": "easy"}
+    assert created_expectation.span_id == "span-456"
+    assert created_expectation.valid
+
+    retrieved_feedback = store.get_assessment(trace_info.request_id, created_feedback.assessment_id)
+    assert retrieved_feedback.name == "correctness"
+    assert retrieved_feedback.value is True
+    assert retrieved_feedback.rationale == "The response is correct and well-formatted"
+    assert retrieved_feedback.metadata == {"project": "test-project", "version": "1.0"}
+    assert retrieved_feedback.span_id == "span-123"
+    assert retrieved_feedback.trace_id == trace_info.request_id
+    assert retrieved_feedback.valid
+
+    retrieved_expectation = store.get_assessment(
+        trace_info.request_id, created_expectation.assessment_id
+    )
+    assert retrieved_expectation.value == "The capital of France is Paris."
+    assert retrieved_expectation.metadata == {"context": "geography-qa", "difficulty": "easy"}
+    assert retrieved_expectation.span_id == "span-456"
+    assert retrieved_expectation.trace_id == trace_info.request_id
+    assert retrieved_expectation.valid
+
+
+def test_get_assessment_errors(store_and_trace_info):
+    store, trace_info = store_and_trace_info
+
+    with pytest.raises(MlflowException, match=r"Trace with request_id 'fake_trace' not found"):
+        store.get_assessment("fake_trace", "fake_assessment")
+
+    with pytest.raises(
+        MlflowException,
+        match=r"Assessment with ID 'fake_assessment' not found for trace",
+    ):
+        store.get_assessment(trace_info.request_id, "fake_assessment")
+
+
+def test_update_assessment_feedback(store_and_trace_info):
+    store, trace_info = store_and_trace_info
+
+    original_feedback = Feedback(
+        trace_id=trace_info.request_id,
+        name="correctness",
+        value=True,
+        rationale="Original rationale",
+        source=AssessmentSource(
+            source_type=AssessmentSourceType.HUMAN, source_id="evaluator@company.com"
+        ),
+        metadata={"project": "test-project", "version": "1.0"},
+        span_id="span-123",
+    )
+
+    created_feedback = store.create_assessment(original_feedback)
+    original_id = created_feedback.assessment_id
+
+    updated_feedback = store.update_assessment(
+        trace_id=trace_info.request_id,
+        assessment_id=original_id,
+        name="correctness_updated",
+        feedback=FeedbackValue(value=False),
+        rationale="Updated rationale",
+        metadata={"project": "test-project", "version": "2.0", "new_field": "added"},
+    )
+
+    assert updated_feedback.assessment_id == original_id
+    assert updated_feedback.name == "correctness_updated"
+    assert updated_feedback.value is False
+    assert updated_feedback.rationale == "Updated rationale"
+    assert updated_feedback.metadata == {
+        "project": "test-project",
+        "version": "2.0",
+        "new_field": "added",
+    }
+    assert updated_feedback.span_id == "span-123"
+    assert updated_feedback.source.source_id == "evaluator@company.com"
+    assert updated_feedback.valid is True
+
+    retrieved = store.get_assessment(trace_info.request_id, original_id)
+    assert retrieved.value is False
+    assert retrieved.name == "correctness_updated"
+    assert retrieved.rationale == "Updated rationale"
+
+
+def test_update_assessment_expectation(store_and_trace_info):
+    store, trace_info = store_and_trace_info
+
+    original_expectation = Expectation(
+        trace_id=trace_info.request_id,
+        name="expected_response",
+        value="The capital of France is Paris.",
+        source=AssessmentSource(
+            source_type=AssessmentSourceType.HUMAN, source_id="annotator@company.com"
+        ),
+        metadata={"context": "geography-qa"},
+        span_id="span-456",
+    )
+
+    created_expectation = store.create_assessment(original_expectation)
+    original_id = created_expectation.assessment_id
+
+    updated_expectation = store.update_assessment(
+        trace_id=trace_info.request_id,
+        assessment_id=original_id,
+        expectation=ExpectationValue(value="The capital and largest city of France is Paris."),
+        metadata={"context": "geography-qa", "updated": "true"},
+    )
+
+    assert updated_expectation.assessment_id == original_id
+    assert updated_expectation.name == "expected_response"
+    assert updated_expectation.value == "The capital and largest city of France is Paris."
+    assert updated_expectation.metadata == {"context": "geography-qa", "updated": "true"}
+    assert updated_expectation.span_id == "span-456"
+    assert updated_expectation.source.source_id == "annotator@company.com"
+
+
+def test_update_assessment_partial_fields(store_and_trace_info):
+    store, trace_info = store_and_trace_info
+
+    original_feedback = Feedback(
+        trace_id=trace_info.request_id,
+        name="quality",
+        value=5,
+        rationale="Original rationale",
+        source=AssessmentSource(source_type=AssessmentSourceType.CODE),
+        metadata={"scorer": "automated"},
+    )
+
+    created_feedback = store.create_assessment(original_feedback)
+    original_id = created_feedback.assessment_id
+
+    updated_feedback = store.update_assessment(
+        trace_id=trace_info.request_id,
+        assessment_id=original_id,
+        rationale="Updated rationale only",
+    )
+
+    assert updated_feedback.assessment_id == original_id
+    assert updated_feedback.name == "quality"
+    assert updated_feedback.value == 5
+    assert updated_feedback.rationale == "Updated rationale only"
+    assert updated_feedback.metadata == {"scorer": "automated"}
+
+
+def test_update_assessment_type_validation(store_and_trace_info):
+    store, trace_info = store_and_trace_info
+
+    feedback = Feedback(
+        trace_id=trace_info.request_id,
+        name="test_feedback",
+        value="original",
+        source=AssessmentSource(source_type=AssessmentSourceType.CODE),
+    )
+    created_feedback = store.create_assessment(feedback)
+
+    with pytest.raises(
+        MlflowException, match=r"Cannot update expectation value on a Feedback assessment"
+    ):
+        store.update_assessment(
+            trace_id=trace_info.request_id,
+            assessment_id=created_feedback.assessment_id,
+            expectation=ExpectationValue(value="This should fail"),
+        )
+
+    expectation = Expectation(
+        trace_id=trace_info.request_id,
+        name="test_expectation",
+        value="original_expected",
+        source=AssessmentSource(source_type=AssessmentSourceType.HUMAN),
+    )
+    created_expectation = store.create_assessment(expectation)
+
+    with pytest.raises(
+        MlflowException, match=r"Cannot update feedback value on an Expectation assessment"
+    ):
+        store.update_assessment(
+            trace_id=trace_info.request_id,
+            assessment_id=created_expectation.assessment_id,
+            feedback=FeedbackValue(value="This should fail"),
+        )
+
+
+def test_update_assessment_errors(store_and_trace_info):
+    store, trace_info = store_and_trace_info
+
+    with pytest.raises(MlflowException, match=r"Trace with request_id 'fake_trace' not found"):
+        store.update_assessment(
+            trace_id="fake_trace", assessment_id="fake_assessment", rationale="This should fail"
+        )
+
+    with pytest.raises(
+        MlflowException,
+        match=r"Assessment with ID 'fake_assessment' not found for trace",
+    ):
+        store.update_assessment(
+            trace_id=trace_info.request_id,
+            assessment_id="fake_assessment",
+            rationale="This should fail",
+        )
+
+
+def test_update_assessment_metadata_merging(store_and_trace_info):
+    store, trace_info = store_and_trace_info
+
+    original = Feedback(
+        trace_id=trace_info.request_id,
+        name="test",
+        value="original",
+        source=AssessmentSource(source_type=AssessmentSourceType.CODE),
+        metadata={"keep": "this", "override": "old_value", "remove_me": "will_stay"},
+    )
+
+    created = store.create_assessment(original)
+
+    updated = store.update_assessment(
+        trace_id=trace_info.request_id,
+        assessment_id=created.assessment_id,
+        metadata={"override": "new_value", "new_key": "new_value"},
+    )
+
+    expected_metadata = {
+        "keep": "this",
+        "override": "new_value",
+        "remove_me": "will_stay",
+        "new_key": "new_value",
+    }
+    assert updated.metadata == expected_metadata
+
+
+def test_update_assessment_timestamps(store_and_trace_info):
+    store, trace_info = store_and_trace_info
+
+    original = Feedback(
+        trace_id=trace_info.request_id,
+        name="test",
+        value="original",
+        source=AssessmentSource(source_type=AssessmentSourceType.CODE),
+    )
+
+    created = store.create_assessment(original)
+    original_create_time = created.create_time_ms
+    original_update_time = created.last_update_time_ms
+
+    time.sleep(0.001)
+
+    updated = store.update_assessment(
+        trace_id=trace_info.request_id,
+        assessment_id=created.assessment_id,
+        name="updated_name",
+    )
+
+    assert updated.create_time_ms == original_create_time
+    assert updated.last_update_time_ms > original_update_time
+
+
+def test_create_assessment_with_overrides(store_and_trace_info):
+    store, trace_info = store_and_trace_info
+
+    original_feedback = Feedback(
+        trace_id=trace_info.request_id,
+        name="quality",
+        value="poor",
+        source=AssessmentSource(source_type=AssessmentSourceType.LLM_JUDGE),
+    )
+
+    created_original = store.create_assessment(original_feedback)
+
+    override_feedback = Feedback(
+        trace_id=trace_info.request_id,
+        name="quality",
+        value="excellent",
+        source=AssessmentSource(source_type=AssessmentSourceType.HUMAN),
+        overrides=created_original.assessment_id,
+    )
+
+    created_override = store.create_assessment(override_feedback)
+
+    assert created_override.overrides == created_original.assessment_id
+    assert created_override.value == "excellent"
+    assert created_override.valid is True
+
+    retrieved_original = store.get_assessment(trace_info.request_id, created_original.assessment_id)
+    assert retrieved_original.valid is False
+    assert retrieved_original.value == "poor"
+
+
+def test_create_assessment_override_nonexistent(store_and_trace_info):
+    store, trace_info = store_and_trace_info
+
+    override_feedback = Feedback(
+        trace_id=trace_info.request_id,
+        name="quality",
+        value="excellent",
+        source=AssessmentSource(source_type=AssessmentSourceType.HUMAN),
+        overrides="nonexistent-assessment-id",
+    )
+
+    with pytest.raises(
+        MlflowException, match=r"Assessment with ID 'nonexistent-assessment-id' not found"
+    ):
+        store.create_assessment(override_feedback)
+
+
+def test_delete_assessment_idempotent(store_and_trace_info):
+    store, trace_info = store_and_trace_info
+
+    feedback = Feedback(
+        trace_id=trace_info.request_id,
+        name="test",
+        value="test_value",
+        source=AssessmentSource(source_type=AssessmentSourceType.CODE),
+    )
+
+    created_feedback = store.create_assessment(feedback)
+
+    retrieved = store.get_assessment(trace_info.request_id, created_feedback.assessment_id)
+    assert retrieved.assessment_id == created_feedback.assessment_id
+
+    store.delete_assessment(trace_info.request_id, created_feedback.assessment_id)
+
+    with pytest.raises(
+        MlflowException,
+        match=rf"Assessment with ID '{created_feedback.assessment_id}' not found for trace",
+    ):
+        store.get_assessment(trace_info.request_id, created_feedback.assessment_id)
+
+    store.delete_assessment(trace_info.request_id, created_feedback.assessment_id)
+    store.delete_assessment(trace_info.request_id, "fake_assessment_id")
+
+
+def test_delete_assessment_override_behavior(store_and_trace_info):
+    store, trace_info = store_and_trace_info
+
+    original = store.create_assessment(
+        Feedback(
+            trace_id=trace_info.request_id,
+            name="original",
+            value="original_value",
+            source=AssessmentSource(source_type=AssessmentSourceType.CODE),
+        ),
+    )
+
+    override = store.create_assessment(
+        Feedback(
+            trace_id=trace_info.request_id,
+            name="override",
+            value="override_value",
+            source=AssessmentSource(source_type=AssessmentSourceType.HUMAN),
+            overrides=original.assessment_id,
+        ),
+    )
+
+    assert store.get_assessment(trace_info.request_id, original.assessment_id).valid is False
+    assert store.get_assessment(trace_info.request_id, override.assessment_id).valid is True
+
+    store.delete_assessment(trace_info.request_id, override.assessment_id)
+
+    with pytest.raises(MlflowException, match="not found"):
+        store.get_assessment(trace_info.request_id, override.assessment_id)
+    assert store.get_assessment(trace_info.request_id, original.assessment_id).valid is True
+
+
+def test_assessment_with_run_id(store_and_trace_info):
+    store, trace_info = store_and_trace_info
+
+    run = store.create_run(
+        experiment_id=trace_info.experiment_id,
+        user_id="test_user",
+        start_time=get_current_time_millis(),
+        tags=[],
+        run_name="test_run",
+    )
+
+    feedback = Feedback(
+        trace_id=trace_info.request_id,
+        name="run_feedback",
+        value="excellent",
+        source=AssessmentSource(source_type=AssessmentSourceType.CODE),
+    )
+    feedback.run_id = run.info.run_id
+
+    created_feedback = store.create_assessment(feedback)
+    assert created_feedback.run_id == run.info.run_id
+
+    retrieved_feedback = store.get_assessment(trace_info.request_id, created_feedback.assessment_id)
+    assert retrieved_feedback.run_id == run.info.run_id
+
+
+def test_assessment_with_error(store_and_trace_info):
+    store, trace_info = store_and_trace_info
+
+    try:
+        raise ValueError("Test error message")
+    except ValueError as test_error:
+        feedback = Feedback(
+            trace_id=trace_info.request_id,
+            name="error_feedback",
+            value=None,
+            error=test_error,
+            source=AssessmentSource(source_type=AssessmentSourceType.CODE),
+        )
+
+    created_feedback = store.create_assessment(feedback)
+    assert created_feedback.error.error_message == "Test error message"
+    assert created_feedback.error.error_code == "ValueError"
+    assert created_feedback.error.stack_trace is not None
+    assert "ValueError: Test error message" in created_feedback.error.stack_trace
+    assert "test_assessment_with_error" in created_feedback.error.stack_trace
+
+    retrieved_feedback = store.get_assessment(trace_info.request_id, created_feedback.assessment_id)
+    assert retrieved_feedback.error.error_message == "Test error message"
+    assert retrieved_feedback.error.error_code == "ValueError"
+    assert retrieved_feedback.error.stack_trace is not None
+    assert "ValueError: Test error message" in retrieved_feedback.error.stack_trace
+    assert created_feedback.error.stack_trace == retrieved_feedback.error.stack_trace
---FILE---
@@ -1,4 +1,5 @@
-from unittest import mock
+import os
+import sys
 
 import pytest
 
@@ -7,37 +8,11 @@
     AssessmentError,
     AssessmentSource,
     Expectation,
-    ExpectationValue,
     Feedback,
-    FeedbackValue,
 )
 from mlflow.entities.assessment_source import AssessmentSource, AssessmentSourceType
-from mlflow.entities.trace_data import TraceData
-from mlflow.entities.trace_info import TraceInfo
-from mlflow.entities.trace_location import TraceLocation
-from mlflow.entities.trace_state import TraceState
 from mlflow.exceptions import MlflowException
 
-
-# TODO: This test mocks out the tracking client and only test if the fluent API implementation
-# passes the correct arguments to the low-level client. Once the OSS backend is implemented,
-# we should also test the end-to-end assessment CRUD functionality.
-@pytest.fixture
-def store():
-    mock_store = mock.MagicMock()
-    with mock.patch("mlflow.tracing.client._get_store", return_value=mock_store):
-        yield mock_store
-
-
-# TODO: Remove this once the OSS backend is implemented
-@pytest.fixture
-def tracking_uri():
-    original_tracking_uri = mlflow.get_tracking_uri()
-    mlflow.set_tracking_uri("databricks")
-    yield
-    mlflow.set_tracking_uri(original_tracking_uri)
-
-
 _HUMAN_ASSESSMENT_SOURCE = AssessmentSource(
     source_type=AssessmentSourceType.HUMAN,
     source_id="bob@example.com",
@@ -49,11 +24,47 @@ def tracking_uri():
 )
 
 
+@pytest.fixture
+def trace_id():
+    with mlflow.start_span(name="test_span") as span:
+        pass
+
+    return span.trace_id
+
+
+@pytest.fixture(params=["file", "sqlalchemy"], autouse=True)
+def tracking_uri(request, tmp_path):
+    """Set an MLflow Tracking URI with different type of backend."""
+    if "MLFLOW_SKINNY" in os.environ and request.param == "sqlalchemy":
+        pytest.skip("SQLAlchemy store is not available in skinny.")
+
+    original_tracking_uri = mlflow.get_tracking_uri()
+
+    if request.param == "file":
+        tracking_uri = tmp_path.joinpath("file").as_uri()
+    elif request.param == "sqlalchemy":
+        path = tmp_path.joinpath("sqlalchemy.db").as_uri()
+        tracking_uri = ("sqlite://" if sys.platform == "win32" else "sqlite:////") + path[
+            len("file://") :
+        ]
+
+    # NB: MLflow tracer does not handle the change of tracking URI well,
+    # so we need to reset the tracer to switch the tracking URI during testing.
+    mlflow.tracing.disable()
+    mlflow.set_tracking_uri(tracking_uri)
+    mlflow.tracing.enable()
+
+    yield tracking_uri
+
+    # Reset tracking URI
+    mlflow.set_tracking_uri(original_tracking_uri)
+
+
 @pytest.mark.parametrize("legacy_api", [True, False])
-def test_log_expectation(store, tracking_uri, legacy_api):
+def test_log_expectation(trace_id, legacy_api):
     if legacy_api:
         mlflow.log_expectation(
-            trace_id="1234",
+            trace_id=trace_id,
             name="expected_answer",
             value="MLflow",
             source=_HUMAN_ASSESSMENT_SOURCE,
@@ -66,23 +77,26 @@ def test_log_expectation(store, tracking_uri, legacy_api):
             source=_HUMAN_ASSESSMENT_SOURCE,
             metadata={"key": "value"},
         )
-        mlflow.log_assessment(trace_id="1234", assessment=feedback)
+        mlflow.log_assessment(trace_id=trace_id, assessment=feedback)
 
-    assert store.create_assessment.call_count == 1
-    assessment = store.create_assessment.call_args[0][0]
+    trace = mlflow.get_trace(trace_id)
+    assert len(trace.info.assessments) == 1
+    assessment = trace.info.assessments[0]
+    assert isinstance(assessment, Expectation)
+    assert assessment.trace_id == trace_id
     assert assessment.name == "expected_answer"
-    assert assessment.trace_id == "1234"
+    assert assessment.value == "MLflow"
+    assert assessment.trace_id == trace_id
     assert assessment.span_id is None
     assert assessment.source == _HUMAN_ASSESSMENT_SOURCE
     assert assessment.create_time_ms is not None
     assert assessment.last_update_time_ms is not None
     assert assessment.expectation.value == "MLflow"
-    assert assessment.feedback is None
     assert assessment.rationale is None
     assert assessment.metadata == {"key": "value"}
 
 
-def test_log_expectation_invalid_parameters(tracking_uri):
+def test_log_expectation_invalid_parameters():
     with pytest.raises(MlflowException, match=r"The `value` field must be specified."):
         Expectation(
             name="expected_answer",
@@ -91,30 +105,41 @@ def test_log_expectation_invalid_parameters(tracking_uri):
         )
 
 
-def test_update_expectation(store, tracking_uri):
-    assessment = Expectation(name="expected_answer", value="MLflow")
+def test_update_expectation(trace_id):
+    assessment_id = mlflow.log_expectation(
+        trace_id=trace_id,
+        name="expected_answer",
+        value="MLflow",
+    ).assessment_id
+
+    updated_assessment = Expectation(
+        name="expected_answer",
+        value="Spark",
+        metadata={"reason": "human override"},
+    )
+
     mlflow.update_assessment(
-        assessment_id="1234",
-        trace_id="tr-1234",
-        assessment=assessment,
+        assessment_id=assessment_id,
+        trace_id=trace_id,
+        assessment=updated_assessment,
     )
 
-    assert store.update_assessment.call_count == 1
-    call_args = store.update_assessment.call_args[1]
-    assert call_args["trace_id"] == "tr-1234"
-    assert call_args["assessment_id"] == "1234"
-    assert call_args["name"] == "expected_answer"
-    assert call_args["expectation"] == ExpectationValue(value="MLflow")
-    assert call_args["feedback"] is None
-    assert call_args["rationale"] is None
-    assert call_args["metadata"] is None
+    trace = mlflow.get_trace(trace_id)
+    assert len(trace.info.assessments) == 1
+    assessment = trace.info.assessments[0]
+    assert assessment.trace_id == trace_id
+    assert assessment.name == "expected_answer"
+    assert assessment.expectation.value == "Spark"
+    assert assessment.feedback is None
+    assert assessment.rationale is None
+    assert assessment.metadata == {"reason": "human override"}
 
 
 @pytest.mark.parametrize("legacy_api", [True, False])
-def test_log_feedback(store, tracking_uri, legacy_api):
+def test_log_feedback(trace_id, legacy_api):
     if legacy_api:
         mlflow.log_feedback(
-            trace_id="1234",
+            trace_id=trace_id,
             name="faithfulness",
             value=1.0,
             source=_LLM_ASSESSMENT_SOURCE,
@@ -129,12 +154,14 @@ def test_log_feedback(store, tracking_uri, legacy_api):
             rationale="This answer is very faithful.",
             metadata={"model": "gpt-4o-mini"},
         )
-        mlflow.log_assessment(trace_id="1234", assessment=feedback)
+        mlflow.log_assessment(trace_id=trace_id, assessment=feedback)
 
-    assert store.create_assessment.call_count == 1
-    assessment = store.create_assessment.call_args[0][0]
+    trace = mlflow.get_trace(trace_id)
+    assert len(trace.info.assessments) == 1
+    assessment = trace.info.assessments[0]
+    assert isinstance(assessment, Feedback)
+    assert assessment.trace_id == trace_id
     assert assessment.name == "faithfulness"
-    assert assessment.trace_id == "1234"
     assert assessment.span_id is None
     assert assessment.source == _LLM_ASSESSMENT_SOURCE
     assert assessment.create_time_ms is not None
@@ -147,10 +174,10 @@ def test_log_feedback(store, tracking_uri, legacy_api):
 
 
 @pytest.mark.parametrize("legacy_api", [True, False])
-def test_log_feedback_with_error(store, tracking_uri, legacy_api):
+def test_log_feedback_with_error(trace_id, legacy_api):
     if legacy_api:
         mlflow.log_feedback(
-            trace_id="1234",
+            trace_id=trace_id,
             name="faithfulness",
             source=_LLM_ASSESSMENT_SOURCE,
             error=AssessmentError(
@@ -168,12 +195,13 @@ def test_log_feedback_with_error(store, tracking_uri, legacy_api):
                 error_message="Rate limit for the judge exceeded.",
             ),
         )
-        mlflow.log_assessment(trace_id="1234", assessment=feedback)
+        mlflow.log_assessment(trace_id=trace_id, assessment=feedback)
 
-    assert store.create_assessment.call_count == 1
-    assessment = store.create_assessment.call_args[0][0]
+    trace = mlflow.get_trace(trace_id)
+    assert len(trace.info.assessments) == 1
+    assessment = trace.info.assessments[0]
     assert assessment.name == "faithfulness"
-    assert assessment.trace_id == "1234"
+    assert assessment.trace_id == trace_id
     assert assessment.span_id is None
     assert assessment.source == _LLM_ASSESSMENT_SOURCE
     assert assessment.create_time_ms is not None
@@ -186,13 +214,13 @@ def test_log_feedback_with_error(store, tracking_uri, legacy_api):
 
 
 @pytest.mark.parametrize("legacy_api", [True, False])
-def test_log_feedback_with_exception_object(store, tracking_uri, legacy_api):
+def test_log_feedback_with_exception_object(trace_id, legacy_api):
     """Test that log_feedback correctly accepts Exception objects."""
     test_exception = ValueError("Test exception message")
 
     if legacy_api:
         mlflow.log_feedback(
-            trace_id="1234",
+            trace_id=trace_id,
             name="faithfulness",
             source=_LLM_ASSESSMENT_SOURCE,
             error=test_exception,
@@ -204,12 +232,13 @@ def test_log_feedback_with_exception_object(store, tracking_uri, legacy_api):
             source=_LLM_ASSESSMENT_SOURCE,
             error=test_exception,
         )
-        mlflow.log_assessment(trace_id="1234", assessment=feedback)
+        mlflow.log_assessment(trace_id=trace_id, assessment=feedback)
 
-    assert store.create_assessment.call_count == 1
-    assessment = store.create_assessment.call_args[0][0]
+    trace = mlflow.get_trace(trace_id)
+    assert len(trace.info.assessments) == 1
+    assessment = trace.info.assessments[0]
     assert assessment.name == "faithfulness"
-    assert assessment.trace_id == "1234"
+    assert assessment.trace_id == trace_id
     assert assessment.span_id is None
     assert assessment.source == _LLM_ASSESSMENT_SOURCE
     assert assessment.create_time_ms is not None
@@ -224,10 +253,10 @@ def test_log_feedback_with_exception_object(store, tracking_uri, legacy_api):
 
 
 @pytest.mark.parametrize("legacy_api", [True, False])
-def test_log_feedback_with_value_and_error(store, tracking_uri, legacy_api):
+def test_log_feedback_with_value_and_error(trace_id, legacy_api):
     if legacy_api:
         mlflow.log_feedback(
-            trace_id="1234",
+            trace_id=trace_id,
             name="faithfulness",
             source=_LLM_ASSESSMENT_SOURCE,
             value=0.5,
@@ -246,12 +275,13 @@ def test_log_feedback_with_value_and_error(store, tracking_uri, legacy_api):
                 error_message="Rate limit for the judge exceeded.",
             ),
         )
-        mlflow.log_assessment(trace_id="1234", assessment=feedback)
+        mlflow.log_assessment(trace_id=trace_id, assessment=feedback)
 
-    assert store.create_assessment.call_count == 1
-    assessment = store.create_assessment.call_args[0][0]
+    trace = mlflow.get_trace(trace_id)
+    assert len(trace.info.assessments) == 1
+    assessment = trace.info.assessments[0]
     assert assessment.name == "faithfulness"
-    assert assessment.trace_id == "1234"
+    assert assessment.trace_id == trace_id
     assert assessment.span_id is None
     assert assessment.source == _LLM_ASSESSMENT_SOURCE
     assert assessment.create_time_ms is not None
@@ -263,7 +293,7 @@ def test_log_feedback_with_value_and_error(store, tracking_uri, legacy_api):
     assert assessment.rationale is None
 
 
-def test_log_feedback_invalid_parameters(tracking_uri):
+def test_log_feedback_invalid_parameters():
     with pytest.raises(MlflowException, match=r"Either `value` or `error` must be provided."):
         Feedback(
             trace_id="1234",
@@ -281,186 +311,131 @@ def test_log_feedback_invalid_parameters(tracking_uri):
         )
 
 
-def test_update_feedback(store, tracking_uri):
-    feedback = Feedback(
+def test_update_feedback(trace_id):
+    assessment_id = mlflow.log_feedback(
+        trace_id=trace_id,
         name="faithfulness",
         value=1.0,
         rationale="This answer is very faithful.",
         metadata={"model": "gpt-4o-mini"},
+    ).assessment_id
+
+    updated_feedback = Feedback(
+        name="faithfulness",
+        value=0,
+        rationale="This answer is not faithful.",
+        metadata={"reason": "human override"},
     )
     mlflow.update_assessment(
-        assessment_id="1234",
-        trace_id="tr-1234",
-        assessment=feedback,
+        assessment_id=assessment_id,
+        trace_id=trace_id,
+        assessment=updated_feedback,
     )
 
-    assert store.update_assessment.call_count == 1
-    call_args = store.update_assessment.call_args[1]
-    assert call_args["trace_id"] == "tr-1234"
-    assert call_args["assessment_id"] == "1234"
-    assert call_args["name"] == "faithfulness"
-    assert call_args["expectation"] is None
-    assert call_args["feedback"] == FeedbackValue(value=1.0)
-    assert call_args["rationale"] == "This answer is very faithful."
-    assert call_args["metadata"] == {"model": "gpt-4o-mini"}
-
-
-def test_override_feedback(store, tracking_uri):
-    # Mock the store's get_assessment method to return a feedback
-    old_feedback = Feedback(
-        trace_id="tr-321",
+    trace = mlflow.get_trace(trace_id)
+    assert len(trace.info.assessments) == 1
+    assessment = trace.info.assessments[0]
+    assert assessment.name == "faithfulness"
+    assert assessment.trace_id == trace_id
+    assert assessment.feedback.value == 0
+    assert assessment.feedback.error is None
+    assert assessment.rationale == "This answer is not faithful."
+    assert assessment.metadata == {
+        "model": "gpt-4o-mini",
+        "reason": "human override",
+    }
+
+
+def test_override_feedback(trace_id):
+    assessment_id = mlflow.log_feedback(
+        trace_id=trace_id,
         name="faithfulness",
         value=0.5,
         source=_LLM_ASSESSMENT_SOURCE,
         rationale="Original feedback",
         metadata={"model": "gpt-3.5"},
-    )
-    old_feedback.assessment_id = "a-1234"
-    store.get_assessment.return_value = old_feedback
+    ).assessment_id
 
-    mlflow.override_feedback(
-        trace_id="tr-321",
-        assessment_id="a-1234",
+    new_assessment_id = mlflow.override_feedback(
+        trace_id=trace_id,
+        assessment_id=assessment_id,
         value=1.0,
         source=_LLM_ASSESSMENT_SOURCE,
         rationale="This answer is very faithful.",
         metadata={"model": "gpt-4o-mini"},
-    )
+    ).assessment_id
 
-    # assert that the old feedback is fetched
-    store.get_assessment.assert_called_once_with("tr-321", "a-1234")
-
-    # assert that the new feedback is created
-    assert store.create_assessment.call_count == 1
-    assessment = store.create_assessment.call_args[0][0]
+    # New assessment should have the same trace_id as the original assessment
+    assessment = mlflow.get_assessment(trace_id, new_assessment_id)
+    assert assessment.trace_id == trace_id
     assert assessment.name == "faithfulness"
-    assert assessment.trace_id == "tr-321"
     assert assessment.span_id is None
     assert assessment.source == _LLM_ASSESSMENT_SOURCE
     assert assessment.create_time_ms is not None
     assert assessment.last_update_time_ms is not None
-    assert assessment.feedback.value == 1.0
-    assert assessment.feedback.error is None
-    assert assessment.expectation is None
+    assert assessment.value == 1.0
+    assert assessment.error is None
     assert assessment.rationale == "This answer is very faithful."
     assert assessment.metadata == {"model": "gpt-4o-mini"}
-    assert assessment.overrides == "a-1234"
-
-
-def test_delete_assessment(store, tracking_uri):
-    mlflow.delete_assessment(trace_id="tr-1234", assessment_id="1234")
-
-    assert store.delete_assessment.call_count == 1
-    call_args = store.delete_assessment.call_args[1]
-    assert call_args["assessment_id"] == "1234"
-    assert call_args["trace_id"] == "tr-1234"
-
-
-def test_assessment_apis_only_available_in_databricks():
-    with pytest.raises(MlflowException, match=r"This API is currently only available"):
-        mlflow.log_assessment(trace_id="1234", assessment=Feedback(name="test", value=1.0))
-
-    with pytest.raises(MlflowException, match=r"This API is currently only available"):
-        mlflow.log_expectation(
-            trace_id="1234", name="expected_answer", value="MLflow", source=_HUMAN_ASSESSMENT_SOURCE
-        )
-
-    with pytest.raises(MlflowException, match=r"This API is currently only available"):
-        mlflow.log_feedback(
-            trace_id="1234", name="faithfulness", value=1.0, source=_LLM_ASSESSMENT_SOURCE
-        )
-
-    with pytest.raises(MlflowException, match=r"This API is currently only available"):
-        mlflow.update_assessment(
-            trace_id="1234",
-            assessment_id="1234",
-            assessment=Feedback(name="faithfulness", value=1.0),
-        )
+    assert assessment.overrides == assessment_id
+    assert assessment.valid is True
 
-    with pytest.raises(MlflowException, match=r"This API is currently only available"):
-        mlflow.delete_assessment(trace_id="1234", assessment_id="1234")
+    # Original assessment should be invalidated
+    original_assessment = mlflow.get_assessment(trace_id, assessment_id)
+    assert original_assessment.valid is False
+    assert original_assessment.feedback.value == 0.5
 
 
-def test_search_traces_with_assessments(store, tracking_uri):
-    # Create a trace info with an assessment
-    assessment = Feedback(
-        trace_id="test",
-        name="test",
-        value="test",
-        source=AssessmentSource(source_id="test", source_type=AssessmentSourceType.HUMAN),
-        create_time_ms=0,
-        last_update_time_ms=0,
-    )
-
-    trace_info = TraceInfo(
-        trace_id="test",
-        trace_location=TraceLocation.from_experiment_id("test"),
-        request_time=0,
-        execution_duration=0,
-        state=TraceState.OK,
-        tags={"mlflow.artifactLocation": "test"},
-        assessments=[assessment],  # Include the assessment here
-    )
-
-    # Mock the search_traces to return our trace_info
-    store.search_traces.return_value = ([trace_info, trace_info], None)
-
-    # Now when search_traces is called, it should use our trace_info with the assessment
-    with mock.patch(
-        "mlflow.tracing.client.TracingClient._download_trace_data", return_value=TraceData()
-    ):
-        res = mlflow.search_traces(
-            experiment_ids=["0"],
-            max_results=2,
-            return_type="list",
-        )
+def test_delete_assessment(trace_id):
+    assessment_id = mlflow.log_feedback(
+        trace_id=trace_id,
+        name="faithfulness",
+        value=1.0,
+    ).assessment_id
 
-    # Verify the results
-    assert len(res) == 2
-    for trace in res:
-        assert trace.info.assessments is not None
-        assert len(trace.info.assessments) == 1
-        assert trace.info.assessments[0].trace_id == "test"
-        assert trace.info.assessments[0].name == "test"
+    mlflow.delete_assessment(trace_id=trace_id, assessment_id=assessment_id)
 
-    # Verify the search_traces was called
-    assert store.search_traces.call_count == 1
+    with pytest.raises(MlflowException, match=r"Assessment with ID"):
+        assert mlflow.get_assessment(trace_id, assessment_id) is None
 
-    # We no longer expect get_trace_info to be called
-    assert store.get_trace_info.call_count == 0
+    # Assessment should be deleted from the trace
+    trace = mlflow.get_trace(trace_id)
+    assert len(trace.info.assessments) == 0
 
 
-def test_log_feedback_default_source(store, tracking_uri):
+def test_log_feedback_default_source(trace_id):
     # Test that the default CODE source is used when no source is provided
     feedback = Feedback(
-        trace_id="1234",
+        trace_id=trace_id,
         name="faithfulness",
         value=1.0,
     )
-    mlflow.log_assessment(trace_id="1234", assessment=feedback)
+    mlflow.log_assessment(trace_id=trace_id, assessment=feedback)
 
-    assert store.create_assessment.call_count == 1
-    assessment = store.create_assessment.call_args[0][0]
+    trace = mlflow.get_trace(trace_id)
+    assert len(trace.info.assessments) == 1
+    assessment = trace.info.assessments[0]
     assert assessment.name == "faithfulness"
-    assert assessment.trace_id == "1234"
+    assert assessment.trace_id == trace_id
     assert assessment.source.source_type == AssessmentSourceType.CODE
     assert assessment.source.source_id == "default"
     assert assessment.feedback.value == 1.0
 
 
-def test_log_expectation_default_source(store, tracking_uri):
-    # Test that the default CODE source is used when no source is provided
+def test_log_expectation_default_source(trace_id):
+    # Test that the default HUMAN source is used when no source is provided
     expectation = Expectation(
-        trace_id="1234",
+        trace_id=trace_id,
         name="expected_answer",
         value="MLflow",
     )
-    mlflow.log_assessment(trace_id="1234", assessment=expectation)
+    mlflow.log_assessment(trace_id=trace_id, assessment=expectation)
 
-    assert store.create_assessment.call_count == 1
-    assessment = store.create_assessment.call_args[0][0]
+    trace = mlflow.get_trace(trace_id)
+    assert len(trace.info.assessments) == 1
+    assessment = trace.info.assessments[0]
     assert assessment.name == "expected_answer"
-    assert assessment.trace_id == "1234"
+    assert assessment.trace_id == trace_id
     assert assessment.source.source_type == AssessmentSourceType.HUMAN
     assert assessment.source.source_id == "default"
     assert assessment.expectation.value == "MLflow"
@@ -475,44 +450,38 @@ def test_log_feedback_and_exception_blocks_positional_args():
 
 
 @pytest.mark.parametrize("legacy_api", [True, False])
-def test_log_assessment_on_in_progress_trace(store, tracking_uri, legacy_api):
+def test_log_assessment_on_in_progress_trace(trace_id, legacy_api):
     @mlflow.trace
     def func(x: int, y: int) -> int:
-        trace_id = mlflow.get_active_trace_id()
+        active_trace_id = mlflow.get_active_trace_id()
         if legacy_api:
-            mlflow.log_assessment(trace_id, Feedback(name="feedback", value=1.0))
-            mlflow.log_assessment(trace_id, Expectation(name="expectation", value="MLflow"))
-            mlflow.log_assessment("other_trace_id", Feedback(name="other", value=2.0))
+            mlflow.log_assessment(active_trace_id, Feedback(name="feedback", value=1.0))
+            mlflow.log_assessment(active_trace_id, Expectation(name="expectation", value="MLflow"))
+            mlflow.log_assessment(trace_id, Feedback(name="other", value=2.0))
         else:
-            mlflow.log_feedback(trace_id=trace_id, name="feedback", value=1.0)
-            mlflow.log_expectation(trace_id=trace_id, name="expectation", value="MLflow")
-            mlflow.log_feedback(trace_id="other_trace_id", name="other", value=2.0)
+            mlflow.log_feedback(trace_id=active_trace_id, name="feedback", value=1.0)
+            mlflow.log_expectation(trace_id=active_trace_id, name="expectation", value="MLflow")
+            mlflow.log_feedback(trace_id=trace_id, name="other", value=2.0)
         return x + y
 
     assert func(1, 2) == 3
 
-    mlflow.flush_trace_async_logging()
-
     # Two assessments should be logged as a part of StartTraceV3 call
-    store.start_trace.assert_called_once()
-    trace_info = store.start_trace.call_args[1]["trace_info"]
-    assert trace_info.request_id == mlflow.get_last_active_trace_id()
-    assert len(trace_info.assessments) == 2
-    assert trace_info.assessments[0].name == "feedback"
-    assert trace_info.assessments[0].feedback.value == 1.0
-    assert trace_info.assessments[1].name == "expectation"
-    assert trace_info.assessments[1].expectation.value == "MLflow"
+    trace = mlflow.get_trace(mlflow.get_last_active_trace_id())
+    assert len(trace.info.assessments) == 2
+    assessments = {a.name: a for a in trace.info.assessments}
+    assert assessments["feedback"].value == 1.0
+    assert assessments["expectation"].value == "MLflow"
 
-    # CreateAssessment should be called for the last assessment on the other trace
-    store.create_assessment.assert_called_once()
-    assessment = store.create_assessment.call_args[0][0]
-    assert assessment.trace_id == "other_trace_id"
-    assert assessment.name == "other"
-    assert assessment.feedback.value == 2.0
+    # Assessment on the other trace
+    trace = mlflow.get_trace(trace_id)
+    assert len(trace.info.assessments) == 1
+    assert trace.info.assessments[0].name == "other"
+    assert trace.info.assessments[0].feedback.value == 2.0
 
 
 @pytest.mark.asyncio
-async def test_log_assessment_on_in_progress_trace_async(store, tracking_uri):
+async def test_log_assessment_on_in_progress_trace_async():
     @mlflow.trace
     async def func(x: int, y: int) -> int:
         trace_id = mlflow.get_active_trace_id()
@@ -524,40 +493,35 @@ async def func(x: int, y: int) -> int:
 
     mlflow.flush_trace_async_logging()
 
-    store.create_assessment.assert_not_called()
-
-    store.start_trace.assert_called_once()
-    trace_info = store.start_trace.call_args[1]["trace_info"]
-    assert trace_info.request_id == mlflow.get_last_active_trace_id()
+    trace = mlflow.get_trace(mlflow.get_last_active_trace_id())
+    trace_info = trace.info
     assert len(trace_info.assessments) == 2
-    assert trace_info.assessments[0].name == "feedback"
-    assert trace_info.assessments[0].feedback.value == 1.0
-    assert trace_info.assessments[1].name == "expectation"
-    assert trace_info.assessments[1].expectation.value == "MLflow"
+    assessments = {a.name: a for a in trace_info.assessments}
+    assert assessments["feedback"].feedback.value == 1.0
+    assert assessments["expectation"].expectation.value == "MLflow"
 
 
-def test_log_assessment_on_in_progress_with_span_id(store, tracking_uri):
+def test_log_assessment_on_in_progress_with_span_id():
     with mlflow.start_span(name="test_span") as span:
-        mlflow.log_assessment(
-            trace_id=span.trace_id,
-            assessment=Feedback(name="feedback", value=1.0, span_id=span.span_id),
-        )
+        # Only proceed if we have a real span (not NO_OP)
+        if span.span_id is not None and span.trace_id != "MLFLOW_NO_OP_SPAN_TRACE_ID":
+            mlflow.log_assessment(
+                trace_id=span.trace_id,
+                assessment=Feedback(name="feedback", value=1.0, span_id=span.span_id),
+            )
 
     mlflow.flush_trace_async_logging()
 
     # Two assessments should be logged as a part of StartTraceV3 call
-    store.start_trace.assert_called_once()
-    trace_info = store.start_trace.call_args[1]["trace_info"]
-    assert trace_info.request_id == mlflow.get_last_active_trace_id()
+    trace = mlflow.get_trace(mlflow.get_last_active_trace_id())
+    trace_info = trace.info
     assert len(trace_info.assessments) == 1
     assert trace_info.assessments[0].name == "feedback"
     assert trace_info.assessments[0].feedback.value == 1.0
     assert trace_info.assessments[0].span_id == span.span_id
 
-    store.create_assessment.assert_not_called()
-
 
-def test_log_assessment_on_in_progress_trace_works_when_tracing_is_disabled(store, tracking_uri):
+def test_log_assessment_on_in_progress_trace_works_when_tracing_is_disabled():
     # Calling log_assessment to an active trace should not fail when tracing is disabled.
     mlflow.tracing.disable()
 
@@ -571,6 +535,105 @@ def func(x: int, y: int):
 
     mlflow.flush_trace_async_logging()
 
-    # Neither CreateAssessment nor StartTraceV3 should be called
-    store.create_assessment.assert_not_called()
-    store.start_trace.assert_not_called()
+
+def test_get_assessment(trace_id):
+    """Test get_assessment calls store correctly"""
+    assessment_id = mlflow.log_feedback(
+        trace_id=trace_id,
+        name="faithfulness",
+        value=1.0,
+    ).assessment_id
+
+    result = mlflow.get_assessment(trace_id, assessment_id)
+
+    assert isinstance(result, Feedback)
+    assert result.name == "faithfulness"
+    assert result.trace_id == trace_id
+    assert result.value == 1.0
+    assert result.error is None
+    assert result.source.source_type == AssessmentSourceType.CODE
+    assert result.source.source_id == "default"
+    assert result.create_time_ms is not None
+    assert result.last_update_time_ms is not None
+    assert result.valid is True
+    assert result.overrides is None
+
+
+def test_search_traces_with_assessments():
+    # Create traces with assessments
+    with mlflow.start_span(name="trace_1") as span_1:
+        mlflow.log_feedback(
+            trace_id=span_1.trace_id,
+            name="feedback_1",
+            value=1.0,
+        )
+        mlflow.log_expectation(
+            trace_id=span_1.trace_id,
+            name="expectation_1",
+            value="test",
+            source=AssessmentSource(source_id="test", source_type=AssessmentSourceType.LLM_JUDGE),
+        )
+        with mlflow.start_span(name="child") as span_1_child:
+            mlflow.log_feedback(
+                trace_id=span_1_child.trace_id,
+                name="feedback_2",
+                value=1.0,
+                span_id=span_1_child.span_id,
+            )
+
+    with mlflow.start_span(name="trace_2") as span_2:
+        mlflow.log_feedback(
+            trace_id=span_2.trace_id,
+            name="feedback_3",
+            value=1.0,
+        )
+
+    traces = mlflow.search_traces(
+        experiment_ids=["0"],
+        max_results=2,
+        return_type="list",
+        order_by=["timestamp_ms"],
+    )
+    # Verify the results
+    assert len(traces) == 2
+    assert len(traces[0].info.assessments) == 3
+
+    assessments = {a.name: a for a in traces[0].info.assessments}
+    assert assessments["feedback_1"].trace_id == span_1.trace_id
+    assert assessments["feedback_1"].name == "feedback_1"
+    assert assessments["feedback_1"].value == 1.0
+    assert assessments["expectation_1"].trace_id == span_1.trace_id
+    assert assessments["expectation_1"].name == "expectation_1"
+    assert assessments["expectation_1"].value == "test"
+    assert assessments["feedback_2"].trace_id == span_1_child.trace_id
+    assert assessments["feedback_2"].name == "feedback_2"
+    assert assessments["feedback_2"].value == 1.0
+
+    assert len(traces[1].info.assessments) == 1
+    assessment = traces[1].info.assessments[0]
+    assert assessment.trace_id == span_2.trace_id
+    assert assessment.name == "feedback_3"
+    assert assessment.value == 1.0
+
+
+@pytest.mark.parametrize("source_type", ["AI_JUDGE", AssessmentSourceType.AI_JUDGE])
+def test_log_feedback_ai_judge_deprecation_warning(trace_id, source_type):
+    with pytest.warns(DeprecationWarning, match="AI_JUDGE is deprecated. Use LLM_JUDGE instead."):
+        ai_judge_source = AssessmentSource(source_type=source_type, source_id="gpt-4")
+
+    mlflow.log_feedback(
+        trace_id=trace_id,
+        name="quality",
+        value=0.8,
+        source=ai_judge_source,
+        rationale="AI evaluation",
+    )
+
+    trace = mlflow.get_trace(trace_id)
+    assert len(trace.info.assessments) == 1
+    assessment = trace.info.assessments[0]
+    assert assessment.source.source_type == AssessmentSourceType.LLM_JUDGE
+    assert assessment.source.source_id == "gpt-4"
+    assert assessment.name == "quality"
+    assert assessment.feedback.value == 0.8
+    assert assessment.rationale == "AI evaluation"
---FILE---
@@ -3102,6 +3102,157 @@ def test_suppress_url_printing(mlflow_client: MlflowClient, monkeypatch):
     assert captured_output.getvalue() == ""
 
 
+def test_assessments_end_to_end(mlflow_client):
+    """Test complete assessment CRUD workflow using REST API."""
+    mlflow.set_tracking_uri(mlflow_client.tracking_uri)
+
+    # Set up experiment and trace
+    experiment_id = mlflow_client.create_experiment("assessment_crud_test")
+    trace_info = mlflow_client.start_trace(name="test_trace", experiment_id=experiment_id)
+    mlflow_client.end_trace(request_id=trace_info.request_id)
+
+    # CREATE initial feedback assessment
+    feedback_payload = {
+        "assessment": {
+            "assessment_name": "quality_score",
+            "feedback": {"value": {"rating": 4, "comments": "Good response"}},
+            "source": {"source_type": "HUMAN", "source_id": "evaluator@company.com"},
+            "rationale": "Response was accurate and helpful",
+            "metadata": {"model": "gpt-4", "version": "1.0"},
+        }
+    }
+
+    # CREATE assessment
+    create_response = requests.post(
+        f"{mlflow_client.tracking_uri}/api/3.0/mlflow/traces/{trace_info.request_id}/assessments",
+        json=feedback_payload,
+    )
+    assert create_response.status_code == 200
+    assessment = create_response.json()["assessment"]
+    assessment_id = assessment["assessment_id"]
+
+    # Verify creation
+    assert assessment["assessment_name"] == "quality_score"
+    assert assessment["feedback"]["value"]["rating"] == 4
+    assert assessment["source"]["source_type"] == "HUMAN"
+    assert assessment["valid"] is True
+
+    # GET assessment
+    get_response = requests.get(
+        f"{mlflow_client.tracking_uri}/api/3.0/mlflow/traces/{trace_info.request_id}/assessments/{assessment_id}"
+    )
+    assert get_response.status_code == 200
+    retrieved = get_response.json()["assessment"]
+    assert retrieved["assessment_id"] == assessment_id
+    assert retrieved["feedback"]["value"]["rating"] == 4
+
+    # UPDATE assessment
+    update_payload = {
+        "assessment": {
+            "assessment_id": assessment_id,
+            "trace_id": trace_info.request_id,
+            "assessment_name": "updated_quality_score",
+            "feedback": {"value": {"rating": 5, "comments": "Excellent response"}},
+            "rationale": "Actually, the response was excellent",
+            "metadata": {"model": "gpt-4", "version": "2.0"},
+        },
+        "update_mask": "assessmentName,feedback,rationale,metadata",
+    }
+
+    update_response = requests.patch(
+        f"{mlflow_client.tracking_uri}/api/3.0/mlflow/traces/{trace_info.request_id}/assessments/{assessment_id}",
+        json=update_payload,
+    )
+    assert update_response.status_code == 200
+    updated = update_response.json()["assessment"]
+    assert updated["assessment_name"] == "updated_quality_score"
+    assert updated["feedback"]["value"]["rating"] == 5
+    assert updated["rationale"] == "Actually, the response was excellent"
+
+    # CREATE override assessment
+    override_payload = {
+        "assessment": {
+            "assessment_name": "corrected_quality_score",
+            "feedback": {"value": {"rating": 3, "comments": "Actually needs improvement"}},
+            "source": {"source_type": "HUMAN", "source_id": "senior_evaluator@company.com"},
+            "overrides": assessment_id,
+        }
+    }
+
+    override_response = requests.post(
+        f"{mlflow_client.tracking_uri}/api/3.0/mlflow/traces/{trace_info.request_id}/assessments",
+        json=override_payload,
+    )
+    assert override_response.status_code == 200
+    override_assessment = override_response.json()["assessment"]
+    override_id = override_assessment["assessment_id"]
+
+    # Verify original is now invalid
+    get_original = requests.get(
+        f"{mlflow_client.tracking_uri}/api/3.0/mlflow/traces/{trace_info.request_id}/assessments/{assessment_id}"
+    )
+    assert get_original.status_code == 200
+    assert get_original.json()["assessment"]["valid"] is False
+
+    # Verify override is valid
+    get_override = requests.get(
+        f"{mlflow_client.tracking_uri}/api/3.0/mlflow/traces/{trace_info.request_id}/assessments/{override_id}"
+    )
+    assert get_override.status_code == 200
+    assert get_override.json()["assessment"]["valid"] is True
+    assert get_override.json()["assessment"]["overrides"] == assessment_id
+
+    # DELETE override assessment (should restore original)
+    delete_response = requests.delete(
+        f"{mlflow_client.tracking_uri}/api/3.0/mlflow/traces/{trace_info.request_id}/assessments/{override_id}"
+    )
+    assert delete_response.status_code == 200
+
+    # Verify override is deleted
+    get_deleted = requests.get(
+        f"{mlflow_client.tracking_uri}/api/3.0/mlflow/traces/{trace_info.request_id}/assessments/{override_id}"
+    )
+    assert get_deleted.status_code == 404
+
+    # Verify original is restored to valid
+    get_restored = requests.get(
+        f"{mlflow_client.tracking_uri}/api/3.0/mlflow/traces/{trace_info.request_id}/assessments/{assessment_id}"
+    )
+    assert get_restored.status_code == 200
+    assert get_restored.json()["assessment"]["valid"] is True
+
+    # CREATE expectation assessment to test different type
+    expectation_payload = {
+        "assessment": {
+            "assessment_name": "response_time_check",
+            "expectation": {"value": {"threshold_ms": 1000, "actual_ms": 750, "passed": True}},
+            "source": {"source_type": "CODE", "source_id": "automated_test"},
+        }
+    }
+
+    expectation_response = requests.post(
+        f"{mlflow_client.tracking_uri}/api/3.0/mlflow/traces/{trace_info.request_id}/assessments",
+        json=expectation_payload,
+    )
+    assert expectation_response.status_code == 200
+    expectation = expectation_response.json()["assessment"]
+    expectation_id = expectation["assessment_id"]
+
+    # Verify expectation was created correctly
+    expectation_value = json.loads(expectation["expectation"]["serialized_value"]["value"])
+    assert expectation_value["passed"] is True
+    assert expectation_value["threshold_ms"] == 1000
+    assert expectation_value["actual_ms"] == 750
+    assert expectation["source"]["source_type"] == "CODE"
+
+    # Clean up - delete remaining assessments
+    for aid in [assessment_id, expectation_id]:
+        delete_resp = requests.delete(
+            f"{mlflow_client.tracking_uri}/api/3.0/mlflow/traces/{trace_info.request_id}/assessments/{aid}"
+        )
+        assert delete_resp.status_code == 200
+
+
 def test_graphql_nan_metric_handling(mlflow_client):
     """Test that NaN metric values are correctly handled by returning null in GraphQL responses."""
     experiment_id = mlflow_client.create_experiment("test_graphql_nan_metrics")
---FILE---
@@ -32,7 +32,7 @@ def _send_webhook_request(
     url: str,
     payload: WebhookPayload,
     secret: Optional[str] = None,
-) -> WebhookTestResult:
+) -> requests.Response:
     """Send a webhook request to the specified URL.
 
     Args:
@@ -41,29 +41,17 @@ def _send_webhook_request(
         secret: Optional secret for HMAC signature
 
     Returns:
-        WebhookTestResult indicating success/failure and response details
+        requests.Response object from the webhook request
     """
-    try:
-        payload_bytes = json.dumps(payload).encode("utf-8")
-        headers = {"Content-Type": "application/json"}
+    payload_bytes = json.dumps(payload).encode("utf-8")
+    headers = {"Content-Type": "application/json"}
 
-        # Add HMAC signature if secret is configured
-        if secret:
-            signature = _generate_hmac_signature(secret, payload_bytes)
-            headers[WEBHOOK_SIGNATURE_HEADER] = signature
+    # Add HMAC signature if secret is configured
+    if secret:
+        signature = _generate_hmac_signature(secret, payload_bytes)
+        headers[WEBHOOK_SIGNATURE_HEADER] = signature
 
-        response = requests.post(url, data=payload_bytes, headers=headers, timeout=30)
-
-        return WebhookTestResult(
-            success=response.status_code < 400,
-            response_status=response.status_code,
-            response_body=response.text[:1000] if response.text else None,  # Truncate response
-        )
-    except Exception as e:
-        return WebhookTestResult(
-            success=False,
-            error_message=str(e)[:500],  # Truncate error message
-        )
+    return requests.post(url, data=payload_bytes, headers=headers, timeout=30)
 
 
 def _dispatch_webhook_impl(
@@ -75,7 +63,13 @@ def _dispatch_webhook_impl(
     # TODO: Make this non-blocking
     for webhook in store.list_webhooks():
         if event in webhook.events:
-            _send_webhook_request(webhook.url, payload, webhook.secret)
+            try:
+                _send_webhook_request(webhook.url, payload, webhook.secret)
+            except Exception as e:
+                _logger.error(
+                    f"Failed to send webhook to {webhook.url} for event {event}: {e}",
+                    exc_info=True,
+                )
 
 
 def dispatch_webhook(
@@ -135,7 +129,12 @@ def test_webhook(webhook: Webhook, event: Optional[WebhookEvent] = None) -> Webh
         else:
             raise ValueError(f"Unknown event type: {test_event}")
 
-        return _send_webhook_request(webhook.url, test_payload, webhook.secret)
+        response = _send_webhook_request(webhook.url, test_payload, webhook.secret)
+        return WebhookTestResult(
+            success=response.status_code < 400,
+            response_status=response.status_code,
+            response_body=response.text[:1000] if response.text else None,  # Truncate response
+        )
     except Exception as e:
         return WebhookTestResult(
             success=False,
---FILE---
@@ -87,6 +87,35 @@ def dispatch_webhook(
         )
 
 
+def _get_example_payload_for_event(event: WebhookEvent) -> WebhookPayload:
+    if event == WebhookEvent.REGISTERED_MODEL_CREATED:
+        from mlflow.webhooks.types import RegisteredModelCreatedPayload
+
+        return RegisteredModelCreatedPayload.example()
+    elif event == WebhookEvent.MODEL_VERSION_CREATED:
+        from mlflow.webhooks.types import ModelVersionCreatedPayload
+
+        return ModelVersionCreatedPayload.example()
+    elif event == WebhookEvent.MODEL_VERSION_TAG_SET:
+        from mlflow.webhooks.types import ModelVersionTagSetPayload
+
+        return ModelVersionTagSetPayload.example()
+    elif event == WebhookEvent.MODEL_VERSION_TAG_DELETED:
+        from mlflow.webhooks.types import ModelVersionTagDeletedPayload
+
+        return ModelVersionTagDeletedPayload.example()
+    elif event == WebhookEvent.MODEL_VERSION_ALIAS_CREATED:
+        from mlflow.webhooks.types import ModelVersionAliasCreatedPayload
+
+        return ModelVersionAliasCreatedPayload.example()
+    elif event == WebhookEvent.MODEL_VERSION_ALIAS_DELETED:
+        from mlflow.webhooks.types import ModelVersionAliasDeletedPayload
+
+        return ModelVersionAliasDeletedPayload.example()
+    else:
+        raise ValueError(f"Unknown event type: {event}")
+
+
 def test_webhook(webhook: Webhook, event: Optional[WebhookEvent] = None) -> WebhookTestResult:
     """Test a webhook by sending a test payload.
 
@@ -97,46 +126,18 @@ def test_webhook(webhook: Webhook, event: Optional[WebhookEvent] = None) -> Webh
     Returns:
         WebhookTestResult indicating success/failure and response details
     """
+    # Use provided event or the first event type for testing
+    test_event = event or webhook.events[0]
     try:
-        # Use provided event or the first event type for testing
-        test_event = event or webhook.events[0]
-
-        # Generate example payload based on the event type
-        if test_event == WebhookEvent.REGISTERED_MODEL_CREATED:
-            from mlflow.webhooks.types import RegisteredModelCreatedPayload
-
-            test_payload = RegisteredModelCreatedPayload.example()
-        elif test_event == WebhookEvent.MODEL_VERSION_CREATED:
-            from mlflow.webhooks.types import ModelVersionCreatedPayload
-
-            test_payload = ModelVersionCreatedPayload.example()
-        elif test_event == WebhookEvent.MODEL_VERSION_TAG_SET:
-            from mlflow.webhooks.types import ModelVersionTagSetPayload
-
-            test_payload = ModelVersionTagSetPayload.example()
-        elif test_event == WebhookEvent.MODEL_VERSION_TAG_DELETED:
-            from mlflow.webhooks.types import ModelVersionTagDeletedPayload
-
-            test_payload = ModelVersionTagDeletedPayload.example()
-        elif test_event == WebhookEvent.MODEL_VERSION_ALIAS_CREATED:
-            from mlflow.webhooks.types import ModelVersionAliasCreatedPayload
-
-            test_payload = ModelVersionAliasCreatedPayload.example()
-        elif test_event == WebhookEvent.MODEL_VERSION_ALIAS_DELETED:
-            from mlflow.webhooks.types import ModelVersionAliasDeletedPayload
-
-            test_payload = ModelVersionAliasDeletedPayload.example()
-        else:
-            raise ValueError(f"Unknown event type: {test_event}")
-
+        test_payload = _get_example_payload_for_event(test_event)
         response = _send_webhook_request(webhook.url, test_payload, webhook.secret)
         return WebhookTestResult(
             success=response.status_code < 400,
             response_status=response.status_code,
-            response_body=response.text[:1000] if response.text else None,  # Truncate response
+            response_body=response.text,
         )
     except Exception as e:
         return WebhookTestResult(
             success=False,
-            error_message=f"Failed to test webhook: {str(e)[:500]}",
+            error_message=f"Failed to test webhook: {e!r}",
         )
---FILE---
@@ -29,16 +29,14 @@ def _generate_hmac_signature(secret: str, payload_bytes: bytes) -> str:
 
 
 def _send_webhook_request(
-    url: str,
+    webhook: Webhook,
     payload: WebhookPayload,
-    secret: Optional[str] = None,
 ) -> requests.Response:
     """Send a webhook request to the specified URL.
 
     Args:
-        url: The webhook URL to send the request to
+        webhook: The webhook object containing the URL and secret
         payload: The payload to send
-        secret: Optional secret for HMAC signature
 
     Returns:
         requests.Response object from the webhook request
@@ -47,11 +45,11 @@ def _send_webhook_request(
     headers = {"Content-Type": "application/json"}
 
     # Add HMAC signature if secret is configured
-    if secret:
-        signature = _generate_hmac_signature(secret, payload_bytes)
+    if webhook.secret:
+        signature = _generate_hmac_signature(webhook.secret, payload_bytes)
         headers[WEBHOOK_SIGNATURE_HEADER] = signature
 
-    return requests.post(url, data=payload_bytes, headers=headers, timeout=30)
+    return requests.post(webhook.url, data=payload_bytes, headers=headers, timeout=30)
 
 
 def _dispatch_webhook_impl(
@@ -64,7 +62,7 @@ def _dispatch_webhook_impl(
     for webhook in store.list_webhooks():
         if event in webhook.events:
             try:
-                _send_webhook_request(webhook.url, payload, webhook.secret)
+                _send_webhook_request(webhook, payload)
             except Exception as e:
                 _logger.error(
                     f"Failed to send webhook to {webhook.url} for event {event}: {e}",
---FILE---
@@ -128,7 +128,7 @@ def test_webhook(webhook: Webhook, event: Optional[WebhookEvent] = None) -> Webh
     test_event = event or webhook.events[0]
     try:
         test_payload = _get_example_payload_for_event(test_event)
-        response = _send_webhook_request(webhook.url, test_payload, webhook.secret)
+        response = _send_webhook_request(webhook=webhook, payload=test_payload)
         return WebhookTestResult(
             success=response.status_code < 400,
             response_status=response.status_code,
---FILE---
@@ -9,7 +9,7 @@
 from mlflow.entities.webhook import Webhook, WebhookEvent, WebhookTestResult
 from mlflow.store.model_registry.abstract_store import AbstractStore
 from mlflow.webhooks.constants import WEBHOOK_SIGNATURE_HEADER
-from mlflow.webhooks.types import WebhookPayload
+from mlflow.webhooks.types import WebhookPayload, get_example_payload_for_event
 
 _logger = logging.getLogger(__name__)
 
@@ -85,35 +85,6 @@ def dispatch_webhook(
         )
 
 
-def _get_example_payload_for_event(event: WebhookEvent) -> WebhookPayload:
-    if event == WebhookEvent.REGISTERED_MODEL_CREATED:
-        from mlflow.webhooks.types import RegisteredModelCreatedPayload
-
-        return RegisteredModelCreatedPayload.example()
-    elif event == WebhookEvent.MODEL_VERSION_CREATED:
-        from mlflow.webhooks.types import ModelVersionCreatedPayload
-
-        return ModelVersionCreatedPayload.example()
-    elif event == WebhookEvent.MODEL_VERSION_TAG_SET:
-        from mlflow.webhooks.types import ModelVersionTagSetPayload
-
-        return ModelVersionTagSetPayload.example()
-    elif event == WebhookEvent.MODEL_VERSION_TAG_DELETED:
-        from mlflow.webhooks.types import ModelVersionTagDeletedPayload
-
-        return ModelVersionTagDeletedPayload.example()
-    elif event == WebhookEvent.MODEL_VERSION_ALIAS_CREATED:
-        from mlflow.webhooks.types import ModelVersionAliasCreatedPayload
-
-        return ModelVersionAliasCreatedPayload.example()
-    elif event == WebhookEvent.MODEL_VERSION_ALIAS_DELETED:
-        from mlflow.webhooks.types import ModelVersionAliasDeletedPayload
-
-        return ModelVersionAliasDeletedPayload.example()
-    else:
-        raise ValueError(f"Unknown event type: {event}")
-
-
 def test_webhook(webhook: Webhook, event: Optional[WebhookEvent] = None) -> WebhookTestResult:
     """Test a webhook by sending a test payload.
 
@@ -127,7 +98,7 @@ def test_webhook(webhook: Webhook, event: Optional[WebhookEvent] = None) -> Webh
     # Use provided event or the first event type for testing
     test_event = event or webhook.events[0]
     try:
-        test_payload = _get_example_payload_for_event(test_event)
+        test_payload = get_example_payload_for_event(test_event)
         response = _send_webhook_request(webhook=webhook, payload=test_payload)
         return WebhookTestResult(
             success=response.status_code < 400,
---FILE---
@@ -6,6 +6,8 @@
 
 from typing import Optional, TypeAlias, TypedDict
 
+from mlflow.entities.webhook import WebhookEvent
+
 
 class RegisteredModelCreatedPayload(TypedDict):
     """Payload sent when a new registered model is created."""
@@ -117,3 +119,31 @@ def example(cls) -> "ModelVersionAliasDeletedPayload":
     | ModelVersionAliasCreatedPayload
     | ModelVersionAliasDeletedPayload
 )
+
+# Mapping of event types to their corresponding payload classes
+EVENT_TO_PAYLOAD_CLASS = {
+    WebhookEvent.REGISTERED_MODEL_CREATED: RegisteredModelCreatedPayload,
+    WebhookEvent.MODEL_VERSION_CREATED: ModelVersionCreatedPayload,
+    WebhookEvent.MODEL_VERSION_TAG_SET: ModelVersionTagSetPayload,
+    WebhookEvent.MODEL_VERSION_TAG_DELETED: ModelVersionTagDeletedPayload,
+    WebhookEvent.MODEL_VERSION_ALIAS_CREATED: ModelVersionAliasCreatedPayload,
+    WebhookEvent.MODEL_VERSION_ALIAS_DELETED: ModelVersionAliasDeletedPayload,
+}
+
+
+def get_example_payload_for_event(event: WebhookEvent) -> WebhookPayload:
+    """Get an example payload for the given webhook event type.
+
+    Args:
+        event: The webhook event type
+
+    Returns:
+        Example payload for the event type
+
+    Raises:
+        ValueError: If the event type is unknown
+    """
+    if payload_class := EVENT_TO_PAYLOAD_CLASS.get(event):
+        return payload_class.example()
+
+    raise ValueError(f"Unknown event type: {event}")

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Description comprehensively matches code changes including test_webhook implementation, example() methods, dispatch refactoring, and test coverage.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR description accurately documents all major components: handler additions, store/client methods, dispatch refactoring, example payloads, and test scenarios visible in patches.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the description accurately reflects the webhook test functionality implementation.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
