# PR Annotation: 3095534823

## 📊 PR Metadata

- **PR ID:** 3095534823
- **PR Number:** #1026
- **Agent:** OpenAI Codex
- **Task Type:** Test
- **GitHub URL:** https://github.com/MontrealAI/AGI-Alpha-Agent-v0/pull/1026

## 📈 Code Change Statistics

- **Files Changed:** 1
  - Source files: 0
  - Test files: 1
  - Doc files: 0
  - Config files: 0
- **Lines:** +121 / -0 (total churn: 121)
- **File types:** .py:1

---

## 📝 PR Title

```
[alpha_factory] add metrics endpoint subprocess test
```

## 📄 PR Description (Body)

```
## Summary
- add metrics subprocess test for the API server
- verify OTEL exporter endpoint can be configured

## Testing
- `ruff check tests/test_metrics.py`
- `black tests/test_metrics.py --check`
- `mypy --config-file mypy.ini tests/test_metrics.py`
- `pytest -q`

Failed to run `pre-commit` and install `pytest-cov` due to missing network access.
```

---

## 📁 Files Changed

tests/test_metrics.py

---

## 🔧 Code Patches (Full Diffs)

@@ -0,0 +1,121 @@
+# SPDX-License-Identifier: Apache-2.0
+"""Integration tests for the `/metrics` endpoint."""
+
+from __future__ import annotations
+
+import os
+import socket
+import subprocess
+import sys
+import time
+from contextlib import nullcontext
+from typing import Any, cast
+
+import pytest
+
+pytest.importorskip("fastapi")
+httpx = pytest.importorskip("httpx")
+
+os.environ.setdefault("API_TOKEN", "test-token")
+os.environ.setdefault("API_RATE_LIMIT", "1000")
+
+
+def _free_port() -> int:
+    with socket.socket() as s:
+        s.bind(("127.0.0.1", 0))
+        return int(s.getsockname()[1])
+
+
+def _start_server(port: int, env: dict[str, str] | None = None) -> subprocess.Popen[bytes]:
+    cmd = [
+        sys.executable,
+        "-m",
+        "src.interface.api_server",
+        "--host",
+        "127.0.0.1",
+        "--port",
+        str(port),
+    ]
+    return subprocess.Popen(cmd, env=env or os.environ.copy())
+
+
+def _wait_ready(url: str) -> None:
+    for _ in range(50):
+        try:
+            r = httpx.get(f"{url}/metrics")
+            if r.status_code == 200:
+                return
+        except Exception:
+            time.sleep(0.1)
+    raise AssertionError("server did not start")
+
+
+def test_metrics_endpoint_subprocess() -> None:
+    port = _free_port()
+    proc = _start_server(port)
+    url = f"http://127.0.0.1:{port}"
+    try:
+        _wait_ready(url)
+        resp = httpx.get(f"{url}/metrics")
+        assert resp.status_code == 200
+        text = resp.text
+        assert "api_requests_total" in text
+        assert "api_request_duration_seconds" in text
+        assert text.startswith("# HELP")
+    finally:
+        proc.terminate()
+        proc.wait(timeout=5)
+
+
+def test_tracing_env_variable(monkeypatch: pytest.MonkeyPatch) -> None:
+    endpoint = "http://collector:4317"
+    called: list[str] = []
+
+    class DummyExporter:
+        def __init__(self, endpoint: str | None = None, *args: Any, **_kw: Any) -> None:  # noqa: D401 - simple init
+            called.append(endpoint or "")
+
+    class DummyTracer:
+        def __init__(self) -> None:
+            self.spans: list[str] = []
+
+        def start_as_current_span(self, name: str) -> Any:
+            self.spans.append(name)
+            return nullcontext()
+
+    class DummyTrace:
+        def __init__(self) -> None:
+            self.tracer = DummyTracer()
+
+        def set_tracer_provider(self, _provider: Any) -> None:
+            pass
+
+        def get_tracer(self, _name: str) -> DummyTracer:
+            return self.tracer
+
+    class DummyMetrics:
+        def set_meter_provider(self, _provider: Any) -> None:  # noqa: D401 - simple stub
+            pass
+
+        def get_meter(self, _name: str) -> None:
+            return None
+
+    import importlib
+    import alpha_factory_v1.demos.alpha_agi_insight_v1.src.utils.tracing as tracing
+
+    if not hasattr(tracing, "OTLPSpanExporter"):
+        pytest.skip("OTLP exporter not available")
+
+    monkeypatch.setattr(tracing, "OTLPSpanExporter", DummyExporter)
+    monkeypatch.setattr(tracing, "OTLPMetricExporter", DummyExporter)
+    monkeypatch.setattr(tracing, "trace", DummyTrace())
+    monkeypatch.setattr(tracing, "metrics", DummyMetrics())
+    monkeypatch.setenv("OTEL_EXPORTER_OTLP_ENDPOINT", endpoint)
+
+    tracing = importlib.reload(tracing)
+    assert called == [endpoint, endpoint]
+    assert tracing.tracer is not None
+    with tracing.span("demo"):
+        pass
+    dummy = cast(DummyTracer, tracing.tracer)
+    assert "demo" in dummy.spans

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The PR description accurately states it adds a metrics subprocess test and verifies OTEL exporter endpoint configuration, which matches both test functions in the code.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The code implements exactly what the description promises: a subprocess-based integration test for the metrics endpoint and a test verifying OTEL exporter endpoint configuration via environment variables.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR description accurately reflects the code changes, with the test file containing both the metrics endpoint subprocess test and the OTEL exporter configuration verification as described.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
