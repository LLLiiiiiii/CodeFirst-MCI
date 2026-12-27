# PR Annotation: 3095576295

## 📊 PR Metadata

- **PR ID:** 3095576295
- **PR Number:** #1028
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/MontrealAI/AGI-Alpha-Agent-v0/pull/1028

## 📈 Code Change Statistics

- **Files Changed:** 7
  - Source files: 4
  - Test files: 2
  - Doc files: 1
  - Config files: 0
- **Lines:** +169 / -43 (total churn: 212)
- **File types:** .py:6|.md:1

---

## 📝 PR Title

```
[alpha_factory] Add RFC7807 problem responses
```

## 📄 PR Description (Body)

```
## Summary
- implement `problem_response` helper for RFC 7807 errors
- return standard problem JSON from API endpoints
- verify error payloads in API server tests
- document error response format

## Testing
- `python check_env.py --auto-install`
- `pytest -q`

```

---

## 📁 Files Changed

alpha_factory_v1/demos/alpha_agi_insight_v1/src/interface/api_server.py|alpha_factory_v1/demos/alpha_agi_insight_v1/src/interface/problem_json.py|alpha_factory_v1/demos/alpha_agi_insight_v1/tests/test_api_server_static.py|docs/API.md|src/interface/api_server.py|src/interface/problem_json.py|tests/test_api_server_subprocess.py

---

## 🔧 Code Patches (Full Diffs)

@@ -45,11 +45,12 @@ class ForecastTrajectoryPoint(Protocol):
     from fastapi import FastAPI, HTTPException, WebSocket, Request, Depends
     from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
     from starlette.middleware.base import BaseHTTPMiddleware, RequestResponseEndpoint
-    from starlette.responses import Response, PlainTextResponse
+    from starlette.responses import Response, PlainTextResponse, JSONResponse
     from fastapi.staticfiles import StaticFiles
     from fastapi.middleware.cors import CORSMiddleware
     from pydantic import BaseModel
     import uvicorn
+    from .problem_json import problem_response
 except Exception as exc:  # pragma: no cover - optional
     FastAPI = None  # type: ignore
     HTTPException = None  # type: ignore
@@ -278,33 +279,45 @@ async def readiness() -> str:
         return "ok"
 
     @app.post("/simulate", response_model=SimStartResponse)
-    async def simulate(req: SimRequest, _: None = Depends(verify_token)) -> SimStartResponse:
-        sim_id = secrets.token_hex(8)
-        asyncio.create_task(_background_run(sim_id, req))
-        return SimStartResponse(id=sim_id)
+    async def simulate(req: SimRequest, _: None = Depends(verify_token)) -> SimStartResponse | JSONResponse:
+        try:
+            sim_id = secrets.token_hex(8)
+            asyncio.create_task(_background_run(sim_id, req))
+            return SimStartResponse(id=sim_id)
+        except HTTPException as exc:
+            return problem_response(exc)
 
     @app.get("/results/{sim_id}", response_model=ResultsResponse)
-    async def get_results(sim_id: str, _: None = Depends(verify_token)) -> ResultsResponse:
-        result = _simulations.get(sim_id)
-        if result is None:
-            raise HTTPException(status_code=404)
-        return result
+    async def get_results(sim_id: str, _: None = Depends(verify_token)) -> ResultsResponse | JSONResponse:
+        try:
+            result = _simulations.get(sim_id)
+            if result is None:
+                raise HTTPException(status_code=404)
+            return result
+        except HTTPException as exc:
+            return problem_response(exc)
 
     @app.get("/results", response_model=ResultsResponse)
-    async def get_latest(_: None = Depends(verify_token)) -> ResultsResponse:
-        if _latest_id is None:
-            raise HTTPException(status_code=404)
-        result = _simulations.get(_latest_id)
-        if result is None:
-            raise HTTPException(status_code=404)
-        return result
+    async def get_latest(_: None = Depends(verify_token)) -> ResultsResponse | JSONResponse:
+        try:
+            if _latest_id is None:
+                raise HTTPException(status_code=404)
+            result = _simulations.get(_latest_id)
+            if result is None:
+                raise HTTPException(status_code=404)
+            return result
+        except HTTPException as exc:
+            return problem_response(exc)
 
     @app.get("/population/{sim_id}", response_model=PopulationResponse)
-    async def get_population(sim_id: str, _: None = Depends(verify_token)) -> PopulationResponse:
-        result = _simulations.get(sim_id)
-        if result is None:
-            raise HTTPException(status_code=404)
-        return PopulationResponse(id=sim_id, population=result.population or [])
+    async def get_population(sim_id: str, _: None = Depends(verify_token)) -> PopulationResponse | JSONResponse:
+        try:
+            result = _simulations.get(sim_id)
+            if result is None:
+                raise HTTPException(status_code=404)
+            return PopulationResponse(id=sim_id, population=result.population or [])
+        except HTTPException as exc:
+            return problem_response(exc)
 
     @app.get("/runs", response_model=RunsResponse)
     async def list_runs(_: None = Depends(verify_token)) -> RunsResponse:
---FILE---
@@ -0,0 +1,32 @@
+# SPDX-License-Identifier: Apache-2.0
+"""Helpers for RFC 7807 problem responses."""
+
+from __future__ import annotations
+
+from http import HTTPStatus
+from typing import Any
+
+from fastapi import HTTPException
+from fastapi.responses import JSONResponse
+
+__all__ = ["problem_response"]
+
+
+def problem_response(exc: HTTPException) -> JSONResponse:
+    """Return an RFC 7807 compliant response for ``exc``."""
+
+    try:
+        title = HTTPStatus(exc.status_code).phrase
+    except Exception:  # pragma: no cover - unknown status code
+        title = str(exc.status_code)
+
+    detail = (
+        exc.detail if isinstance(exc.detail, str) else str(exc.detail) if exc.detail else ""
+    )
+
+    body: dict[str, Any] = {"type": "about:blank", "title": title, "status": exc.status_code}
+    if detail:
+        body["detail"] = detail
+
+    return JSONResponse(status_code=exc.status_code, content=body)
+
---FILE---
@@ -21,3 +21,16 @@ def test_root_serves_index() -> None:
     resp = client.get("/")
     assert resp.status_code == 200
     assert '<div id="root"></div>' in resp.text
+
+
+def test_problem_json_404() -> None:
+    from alpha_factory_v1.demos.alpha_agi_insight_v1.src.interface import api_server
+
+    client = TestClient(api_server.app)
+    headers = {"Authorization": "Bearer test-token"}
+    resp = client.get("/results/missing", headers=headers)
+    assert resp.status_code == 404
+    data = resp.json()
+    assert data.get("type") == "about:blank"
+    assert data.get("status") == 404
+    assert "title" in data
---FILE---
@@ -17,6 +17,20 @@ shut down on exit. Available endpoints are:
 - `GET /openapi.json` – FastAPI auto-generated schema.
 - `GET /metrics` – Prometheus metrics for monitoring.
 
+### Error Responses
+
+Errors follow the [RFC&nbsp;7807](https://datatracker.ietf.org/doc/html/rfc7807)
+`application/problem+json` format:
+
+```json
+{
+  "type": "about:blank",
+  "title": "Not Found",
+  "status": 404,
+  "detail": "Optional human readable message"
+}
+```
+
 ## Authentication
 
 All requests must include an `Authorization: Bearer $API_TOKEN` header so the
---FILE---
@@ -40,10 +40,11 @@ class ForecastTrajectoryPoint(Protocol):
     from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
     from starlette.middleware.base import BaseHTTPMiddleware, RequestResponseEndpoint
     from fastapi.middleware.cors import CORSMiddleware
-    from starlette.responses import Response, PlainTextResponse
+    from starlette.responses import Response, PlainTextResponse, JSONResponse
     from fastapi.staticfiles import StaticFiles
     from pydantic import BaseModel
     import uvicorn
+    from .problem_json import problem_response
 except Exception:  # pragma: no cover - optional
     FastAPI = None  # type: ignore
     HTTPException = None  # type: ignore
@@ -367,7 +368,7 @@ def eval_fn(genome: list[float]) -> tuple[float, float, float]:
 if app is not None:
 
     @app.post("/simulate", response_model=SimStartResponse)
-    async def simulate(req: SimRequest, _: None = Depends(verify_token)) -> SimStartResponse:
+    async def simulate(req: SimRequest, _: None = Depends(verify_token)) -> SimStartResponse | JSONResponse:
         """Start a simulation and return its identifier."""
 
         start = time.perf_counter()
@@ -378,13 +379,13 @@ async def simulate(req: SimRequest, _: None = Depends(verify_token)) -> SimStart
             return SimStartResponse(id=sim_id)
         except HTTPException as exc:
             status = str(exc.status_code)
-            raise
+            return problem_response(exc)
         finally:
             REQ_COUNT.labels("POST", "/simulate", status).inc()
             REQ_LAT.labels("POST", "/simulate").observe(time.perf_counter() - start)
 
     @app.get("/results/{sim_id}", response_model=ResultsResponse)
-    async def get_results(sim_id: str, _: None = Depends(verify_token)) -> ResultsResponse:
+    async def get_results(sim_id: str, _: None = Depends(verify_token)) -> ResultsResponse | JSONResponse:
         """Return final forecast data for ``sim_id`` if available."""
 
         start = time.perf_counter()
@@ -397,13 +398,13 @@ async def get_results(sim_id: str, _: None = Depends(verify_token)) -> ResultsRe
             return result
         except HTTPException as exc:
             status = str(exc.status_code)
-            raise
+            return problem_response(exc)
         finally:
             REQ_COUNT.labels("GET", "/results/{sim_id}", status).inc()
             REQ_LAT.labels("GET", "/results/{sim_id}").observe(time.perf_counter() - start)
 
     @app.get("/results", response_model=ResultsResponse)
-    async def get_latest(_: None = Depends(verify_token)) -> ResultsResponse:
+    async def get_latest(_: None = Depends(verify_token)) -> ResultsResponse | JSONResponse:
         """Return the most recently completed simulation."""
 
         start = time.perf_counter()
@@ -419,13 +420,13 @@ async def get_latest(_: None = Depends(verify_token)) -> ResultsResponse:
             return result
         except HTTPException as exc:
             status = str(exc.status_code)
-            raise
+            return problem_response(exc)
         finally:
             REQ_COUNT.labels("GET", "/results", status).inc()
             REQ_LAT.labels("GET", "/results").observe(time.perf_counter() - start)
 
     @app.get("/population/{sim_id}", response_model=PopulationResponse)
-    async def get_population(sim_id: str, _: None = Depends(verify_token)) -> PopulationResponse:
+    async def get_population(sim_id: str, _: None = Depends(verify_token)) -> PopulationResponse | JSONResponse:
         """Return the final population for ``sim_id`` if available."""
 
         start = time.perf_counter()
@@ -438,7 +439,7 @@ async def get_population(sim_id: str, _: None = Depends(verify_token)) -> Popula
             return PopulationResponse(id=sim_id, population=result.population or [])
         except HTTPException as exc:
             status = str(exc.status_code)
-            raise
+            return problem_response(exc)
         finally:
             REQ_COUNT.labels("GET", "/population/{sim_id}", status).inc()
             REQ_LAT.labels("GET", "/population/{sim_id}").observe(time.perf_counter() - start)
@@ -449,20 +450,23 @@ async def list_runs(_: None = Depends(verify_token)) -> RunsResponse:
         return RunsResponse(ids=list(_simulations.keys()))
 
     @app.post("/insight", response_model=InsightResponse)
-    async def insight(req: InsightRequest, _: None = Depends(verify_token)) -> InsightResponse:
+    async def insight(req: InsightRequest, _: None = Depends(verify_token)) -> InsightResponse | JSONResponse:
         """Return aggregated forecast data across runs."""
 
-        ids = req.ids or list(_simulations.keys())
-        forecasts = [_simulations[i].forecast for i in ids if i in _simulations]
-        if not forecasts:
-            raise HTTPException(status_code=404)
-
-        year_map: dict[int, list[float]] = {}
-        for fc in forecasts:
-            for point in fc:
-                year_map.setdefault(point.year, []).append(point.capability)
-        agg = [InsightPoint(year=year, capability=sum(vals) / len(vals)) for year, vals in sorted(year_map.items())]
-        return InsightResponse(forecast=agg)
+        try:
+            ids = req.ids or list(_simulations.keys())
+            forecasts = [_simulations[i].forecast for i in ids if i in _simulations]
+            if not forecasts:
+                raise HTTPException(status_code=404)
+
+            year_map: dict[int, list[float]] = {}
+            for fc in forecasts:
+                for point in fc:
+                    year_map.setdefault(point.year, []).append(point.capability)
+            agg = [InsightPoint(year=year, capability=sum(vals) / len(vals)) for year, vals in sorted(year_map.items())]
+            return InsightResponse(forecast=agg)
+        except HTTPException as exc:
+            return problem_response(exc)
 
     @app.websocket("/ws/progress")
     async def ws_progress(websocket: WebSocket) -> None:
---FILE---
@@ -0,0 +1,32 @@
+# SPDX-License-Identifier: Apache-2.0
+"""Helpers for RFC 7807 problem responses."""
+
+from __future__ import annotations
+
+from http import HTTPStatus
+from typing import Any
+
+from fastapi import HTTPException
+from fastapi.responses import JSONResponse
+
+__all__ = ["problem_response"]
+
+
+def problem_response(exc: HTTPException) -> JSONResponse:
+    """Return an RFC 7807 compliant response for ``exc``."""
+
+    try:
+        title = HTTPStatus(exc.status_code).phrase
+    except Exception:  # pragma: no cover - unknown status code
+        title = str(exc.status_code)
+
+    detail = (
+        exc.detail if isinstance(exc.detail, str) else str(exc.detail) if exc.detail else ""
+    )
+
+    body: dict[str, Any] = {"type": "about:blank", "title": title, "status": exc.status_code}
+    if detail:
+        body["detail"] = detail
+
+    return JSONResponse(status_code=exc.status_code, content=body)
+
---FILE---
@@ -151,3 +151,21 @@ def test_results_requires_auth_cors() -> None:
     finally:
         proc.terminate()
         proc.wait(timeout=5)
+
+
+def test_problem_json_subprocess() -> None:
+    port = _free_port()
+    proc = _start_server(port)
+    url = f"http://127.0.0.1:{port}"
+    headers = {"Authorization": "Bearer test-token"}
+    try:
+        _wait_running(url, headers)
+        r = httpx.get(f"{url}/results/missing", headers=headers)
+        assert r.status_code == 404
+        data = r.json()
+        assert data.get("type") == "about:blank"
+        assert data.get("status") == 404
+        assert "title" in data
+    finally:
+        proc.terminate()
+        proc.wait(timeout=5)

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** All four description items are implemented: problem_response helper exists, API endpoints return problem JSON, tests verify error payloads, and documentation describes the format.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The code implements exactly what's described: a problem_response helper function, integration into multiple endpoints, test coverage for error responses, and API documentation updates.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR description comprehensively matches the implementation, with all stated features present in the code changes.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
