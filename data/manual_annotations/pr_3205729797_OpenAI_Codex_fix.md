# PR Annotation: 3205729797

## 📊 PR Metadata

- **PR ID:** 3205729797
- **PR Number:** #2999
- **Agent:** OpenAI Codex
- **Task Type:** Bug Fix
- **GitHub URL:** https://github.com/MontrealAI/AGI-Alpha-Agent-v0/pull/2999

## 📈 Code Change Statistics

- **Files Changed:** 27
  - Source files: 21
  - Test files: 6
  - Doc files: 0
  - Config files: 0
- **Lines:** +61 / -39 (total churn: 100)
- **File types:** .py:17|.sh:6|.ts:2|.pyi:1|.js:1

---

## 📝 PR Title

```
Fix lint issues and format scripts
```

## 📄 PR Description (Body)

```
## Summary
- run black and ruff formatting
- correct slice whitespace warnings in backend and tests
- update shell scripts to satisfy shellcheck
- mark generated protobuf for mypy ignore
- declare globals for JS tests
- remove duplicate module stub

## Testing
- `pre-commit run --files stubs/alpha_factory_v1/__init__.pyi alpha_factory_v1/backend/alpha_model.py alpha_factory_v1/backend/risk_management.py alpha_factory_v1/core/self_edit/tools.py alpha_factory_v1/core/utils/a2a_pb2.py edge_runner.py scripts/verify_alpha_colab_requirements_lock.py scripts/verify_alpha_requirements_lock.py tests/test_bus_large_payloads_property.py tests/test_notebooks.py tests/test_prompt_sampler.py`

------
https://chatgpt.com/codex/tasks/task_e_6869a4da42188333a6e3cff017be3b66
```

---

## 📁 Files Changed

alpha_factory_v1/backend/agents/plugins.py|alpha_factory_v1/backend/alpha_model.py|alpha_factory_v1/backend/memory_vector.py|alpha_factory_v1/backend/risk_management.py|alpha_factory_v1/backend/world_model.py|alpha_factory_v1/core/self_edit/tools.py|alpha_factory_v1/core/utils/a2a_pb2.py|alpha_factory_v1/demos/aiga_meta_evolution/__init__.py|alpha_factory_v1/demos/alpha_agi_insight_v1/src/agents/__init__.py|alpha_factory_v1/demos/finance_alpha/deploy_alpha_factory_demo.sh|alpha_factory_v1/demos/muzero_planning/run_muzero_demo.sh|alpha_factory_v1/demos/muzeromctsllmagent_v0/install_and_launch.sh|alpha_factory_v1/demos/sovereign_agentic_agialpha_agent_v0/deploy_sovereign_agentic_agialpha_agent_v0.sh|edge_runner.py|scripts/demo_setup.sh|scripts/generate_demo_docs.py|scripts/health_check.py|scripts/run_eslint.sh|scripts/verify_alpha_colab_requirements_lock.py|scripts/verify_alpha_requirements_lock.py|stubs/alpha_factory_v1/__init__.pyi|tests/gpu_flag.test.js|tests/memeplex.test.ts|tests/taxonomy.test.ts|tests/test_bus_large_payloads_property.py|tests/test_notebooks.py|tests/test_prompt_sampler.py

---

## 🔧 Code Patches (Full Diffs)

@@ -28,9 +28,7 @@ def verify_wheel(path: Path) -> bool:
             return False
         pub_bytes = base64.b64decode(_WHEEL_PUBKEY)
         signature = base64.b64decode(sig_b64)
-        ed25519.Ed25519PublicKey.from_public_bytes(pub_bytes).verify(
-            signature, path.read_bytes()
-        )
+        ed25519.Ed25519PublicKey.from_public_bytes(pub_bytes).verify(signature, path.read_bytes())
         return True
     except InvalidSignature:
         logger.error("Invalid signature for %s", path.name)
---FILE---
@@ -64,13 +64,13 @@ def sma_crossover(prices: Sequence[float], fast: int = 20, slow: int = 50) -> in
         prices_arr = np.asarray(prices, dtype=float)
         fast_now = float(np.mean(prices_arr[-fast:]))
         slow_now = float(np.mean(prices_arr[-slow:]))
-        fast_prev = float(np.mean(prices_arr[-fast - 1 : -1]))
-        slow_prev = float(np.mean(prices_arr[-slow - 1 : -1]))
+        fast_prev = float(np.mean(prices_arr[-fast - 1 : -1]))  # noqa: E203
+        slow_prev = float(np.mean(prices_arr[-slow - 1 : -1]))  # noqa: E203
     else:  # fallback to pure Python
         fast_now = sum(prices[-fast:]) / fast
         slow_now = sum(prices[-slow:]) / slow
-        fast_prev = sum(prices[-fast - 1 : -1]) / fast
-        slow_prev = sum(prices[-slow - 1 : -1]) / slow
+        fast_prev = sum(prices[-fast - 1 : -1]) / fast  # noqa: E203
+        slow_prev = sum(prices[-slow - 1 : -1]) / slow  # noqa: E203
 
     if fast_prev <= slow_prev and fast_now > slow_now:
         return +1
---FILE---
@@ -122,9 +122,11 @@ class _Noop:  # pylint: disable=too-few-public-methods
         def labels(self, *_a):  # noqa: D401
             return self
 
-        def inc(self, *_a): ...
+        def inc(self, *_a):
+            ...
 
-        def set(self, *_a): ...
+        def set(self, *_a):
+            ...
 
     _MET_ADD = _MET_QRY = _MET_SZ = _Noop()
 
---FILE---
@@ -139,7 +139,7 @@ def var_pct(self) -> float:
             return 0.05
 
         # compute daily log‑returns
-        eq = _np.array(self._equity_curve[-self.lookback :], dtype=float)
+        eq = _np.array(self._equity_curve[-self.lookback :], dtype=float)  # noqa: E203
         rets = _np.diff(_np.log(eq))
         if len(rets) < 10:  # not enough data
             return 0.05
---FILE---
@@ -235,9 +235,11 @@ def propose(self, kpis: Dict[str, float]) -> Optional[str]:
 else:
 
     class _Dummy(float):
-        def observe(self, *a: Any, **kw: Any) -> None: ...
+        def observe(self, *a: Any, **kw: Any) -> None:
+            ...
 
-        def set(self, *a: Any, **kw: Any) -> None: ...
+        def set(self, *a: Any, **kw: Any) -> None:
+            ...
 
     PLAN_LAT = RISK_SCR = _Dummy()
 
---FILE---
@@ -213,7 +213,7 @@ def insert_after(path: str | Path, anchor: str, code: str) -> None:
         if anchor in line:
             _record_history(p)
             insert_lines = code.splitlines()
-            lines[idx + 1 : idx + 1] = insert_lines
+            lines[idx + 1 : idx + 1] = insert_lines  # noqa: E203
             p.write_text("\n".join(lines), encoding="utf-8")
             return
     raise ValueError(f"anchor '{anchor}' not found in {p}")
---FILE---
@@ -2,6 +2,7 @@
 # SPDX-License-Identifier: Apache-2.0
 # Generated by the protocol buffer compiler.  DO NOT EDIT!
 # source: a2a.proto
+# mypy: ignore-errors
 """Generated protocol buffer code."""
 from google.protobuf.internal import builder as _builder
 from google.protobuf import descriptor as _descriptor
@@ -15,7 +16,7 @@
 
 
 DESCRIPTOR = _descriptor_pool.Default().AddSerializedFile(
-    b'\n\ta2a.proto\x12\x05utils\x1a\x1cgoogle/protobuf/struct.proto"c\n\x08\x45nvelope\x12\x0e\n\x06sender\x18\x01 \x01(\t\x12\x11\n\trecipient\x18\x02 \x01(\t\x12(\n\x07payload\x18\x03 \x01(\x0b\x32\x17.google.protobuf.Struct\x12\n\n\x02ts\x18\x04 \x01(\x01\x62\x06proto3'
+    b'\n\ta2a.proto\x12\x05utils\x1a\x1cgoogle/protobuf/struct.proto"c\n\x08\x45nvelope\x12\x0e\n\x06sender\x18\x01 \x01(\t\x12\x11\n\trecipient\x18\x02 \x01(\t\x12(\n\x07payload\x18\x03 \x01(\x0b\x32\x17.google.protobuf.Struct\x12\n\n\x02ts\x18\x04 \x01(\x01\x62\x06proto3'  # noqa: E501
 )
 
 
---FILE---
@@ -6,4 +6,3 @@
 
 Entry point for the AIGA Meta Evolution demo package.
 """
-
---FILE---
@@ -9,6 +9,7 @@
 from .adk_adapter import ADKAdapter
 from .mcp_adapter import MCPAdapter
 from alpha_factory_v1.core.agents import base_agent as base_agent
+
 BaseAgent = base_agent.BaseAgent
 from .research_agent import ResearchAgent
 from .adk_summariser_agent import ADKSummariserAgent
---FILE---
@@ -18,8 +18,8 @@ set -euo pipefail
 
 SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
 if [ -f "${SCRIPT_DIR}/.env" ]; then
-  # shellcheck source=/dev/null
   set -a
+  # shellcheck source=/dev/null
   . "${SCRIPT_DIR}/.env"
   set +a
 fi
---FILE---
@@ -57,8 +57,8 @@ fi
 
 docker compose --project-name alpha_muzero -f "$compose" up -d --build
 
-echo -e "\n🎉  Open http://localhost:${HOST_PORT} for the live MuZero dashboard."
-echo "🛑  Stop → docker compose -p alpha_muzero down\n"
+printf '\n🎉  Open http://localhost:%s for the live MuZero dashboard.\n' "$HOST_PORT"
+printf '🛑  Stop → docker compose -p alpha_muzero down\n'
 
 # Automatically open the dashboard in a browser when possible
 if command -v xdg-open >/dev/null 2>&1; then
---FILE---
@@ -258,6 +258,7 @@ else
   if [ ! -d ".venv" ]; then
     python3 -m venv .venv
   fi
+  # shellcheck source=/dev/null
   source .venv/bin/activate
 
   cat <<'EOF' > requirements.txt
---FILE---
@@ -163,6 +163,7 @@ function show_download_progress() {
 ###############################################################################
 function interactive_ollama_model_selection() {
   if [ -f "$OLLAMA_CONFIG_FILE" ]; then
+    # shellcheck source=/dev/null
     source "$OLLAMA_CONFIG_FILE" || true
     if [ -n "$OLLAMA_MODEL" ]; then
       echo "Using previously selected local Ollama model: \"$OLLAMA_MODEL\" (from $OLLAMA_CONFIG_FILE)."
@@ -289,7 +290,7 @@ if [ -z "$OPENAI_API_KEY" ] && [ -z "$ANTHROPIC_API_KEY" ]; then
   PULL_OK=${PIPESTATUS[0]}
   set -e
 
-  if [ $PULL_OK -ne 0 ]; then
+  if [ "$PULL_OK" -ne 0 ]; then
     if echo "$PULL_OUT" | grep -q "412:"; then
       echo "Detected version mismatch. Attempting Ollama upgrade..."
       upgrade_ollama
---FILE---
@@ -1,5 +1,5 @@
 # SPDX-License-Identifier: Apache-2.0
-#!/usr/bin/env python3
+#!/usr/bin/env python3  # noqa: E265
 """Wrapper script forwarding to :mod:`alpha_factory_v1.edge_runner`."""
 from alpha_factory_v1.edge_runner import main
 from alpha_factory_v1.core.utils.config import init_config
---FILE---
@@ -20,7 +20,8 @@ if [[ "${1:-}" =~ ^(-h|--help)$ ]]; then
 fi
 
 if [[ -z "${WHEELHOUSE:-}" && -d wheels ]]; then
-  export WHEELHOUSE="$(pwd)/wheels"
+  WHEELHOUSE="$(pwd)/wheels"
+  export WHEELHOUSE
 fi
 PIP_ARGS=()
 if [[ -n "${WHEELHOUSE:-}" ]]; then
---FILE---
@@ -95,12 +95,14 @@ def build_page(demo: Path) -> str:
     ]
     if launch_link:
         content.extend(["", launch_link, ""])
-    content.extend([
-        readme_text,
-        "",
-        f"[View README](../../alpha_factory_v1/demos/{demo.name}/README.md)",
-        "",
-    ])
+    content.extend(
+        [
+            readme_text,
+            "",
+            f"[View README](../../alpha_factory_v1/demos/{demo.name}/README.md)",
+            "",
+        ]
+    )
 
     return "\n".join(content)
 
---FILE---
@@ -29,9 +29,7 @@ def _probe(url: str) -> bool:
 
 def main() -> None:
     parser = argparse.ArgumentParser(description="Check orchestrator health")
-    parser.add_argument(
-        "--host", default="http://localhost:8000", help="Orchestrator base URL"
-    )
+    parser.add_argument("--host", default="http://localhost:8000", help="Orchestrator base URL")
     args = parser.parse_args()
     base = args.host.rstrip("/")
     ok = True
---FILE---
@@ -12,5 +12,5 @@ ESLINT_USE_FLAT_CONFIG=true npx --prefix "$BROWSER_DIR" eslint \
     patterns=$(grep -v '^\s*$' "$BROWSER_DIR/.eslintignore" \
         | sed 's/^/--ignore-pattern /' | tr '\n' ' ')
     ESLINT_USE_FLAT_CONFIG=true npx --prefix "$BROWSER_DIR" eslint \
-        --config "$BROWSER_DIR/eslint.config.js" $patterns "$@"
+        --config "$BROWSER_DIR/eslint.config.js" "$patterns" "$@"
 }
---FILE---
@@ -39,7 +39,8 @@ def main() -> int:
                 extra = f"--no-index --find-links {wheelhouse} "
             msg = (
                 "alpha_factory_v1/requirements-colab.lock is outdated. Run 'pip-compile "
-                f"{extra}--generate-hashes --quiet alpha_factory_v1/requirements-colab.txt -o alpha_factory_v1/requirements-colab.lock'\n"
+                f"{extra}--generate-hashes --quiet alpha_factory_v1/requirements-colab.txt -o "
+                "alpha_factory_v1/requirements-colab.lock'\n"
             )
             sys.stderr.write(msg)
             return 1
---FILE---
@@ -39,7 +39,8 @@ def main() -> int:
                 extra = f"--no-index --find-links {wheelhouse} "
             msg = (
                 "alpha_factory_v1/requirements.lock is outdated. Run 'pip-compile "
-                f"{extra}--generate-hashes --quiet alpha_factory_v1/requirements.txt -o alpha_factory_v1/requirements.lock'\n"
+                f"{extra}--generate-hashes --quiet alpha_factory_v1/requirements.txt -o "
+                "alpha_factory_v1/requirements.lock'\n"
             )
             sys.stderr.write(msg)
             return 1
---FILE---
@@ -1,5 +1,4 @@
 # SPDX-License-Identifier: Apache-2.0
-
 from .core import BaseAgent
 
 __all__ = ["BaseAgent"]
---FILE---
@@ -1,4 +1,5 @@
 // SPDX-License-Identifier: Apache-2.0
+/* globals require */
 const path = require('path');
 
 jest.mock('../alpha_factory_v1/demos/alpha_agi_insight_v1/insight_browser_v1/src/evolve/mutate.ts', () => ({
---FILE---
@@ -1,4 +1,5 @@
 // SPDX-License-Identifier: Apache-2.0
+/* global indexedDB */
 import test from 'node:test';
 import assert from 'node:assert/strict';
 import { mineMemes, saveMemes, loadMemes } from '../src/memeplex.ts';
---FILE---
@@ -1,4 +1,5 @@
 // SPDX-License-Identifier: Apache-2.0
+/* global indexedDB, fetch */
 import test from 'node:test';
 import assert from 'node:assert/strict';
 import { mineTaxonomy, pruneTaxonomy, proposeSectorNodes, loadTaxonomy } from '.../src/taxonomy.ts';
---FILE---
@@ -20,9 +20,19 @@
     sender=st.text(min_size=1, max_size=64_000),
     recipient=st.text(min_size=1, max_size=64_000),
     payload_text=st.text(min_size=1, max_size=65_000),
-    ts=st.floats(min_value=-1e308, max_value=1e308, allow_infinity=False, allow_nan=False),
+    ts=st.floats(
+        min_value=-1e308,
+        max_value=1e308,
+        allow_infinity=False,
+        allow_nan=False,
+    ),
 )
-def test_large_payloads_delivered_intact(sender: str, recipient: str, payload_text: str, ts: float) -> None:  # type: ignore[misc]
+def test_large_payloads_delivered_intact(
+    sender: str,
+    recipient: str,
+    payload_text: str,
+    ts: float,
+) -> None:  # type: ignore[misc]
     """Envelopes with huge strings should round-trip through the bus."""
 
     bus = messaging.A2ABus(config.Settings(bus_port=0))
---FILE---
@@ -38,8 +38,10 @@ def test_macro_sentinel_notebook(tmp_path: Path) -> None:
                 "os.environ.setdefault('FRED_API_KEY', '')\n"
                 "os.environ.setdefault('TW_BEARER_TOKEN', '')\n"
                 "os.environ.setdefault('LIVE_FEED', '0')\n"
-                "os.environ['DEFAULT_PORTFOLIO_USD'] = '2000000'\n"
-                "print(json.dumps({k: os.getenv(k, '') for k in ['OPENAI_API_KEY','FRED_API_KEY','TW_BEARER_TOKEN','LIVE_FEED']}, indent=2))"
+                "os.environ['DEFAULT_PORTFOLIO_USD'] = '2000000'\n"(
+                    "print(json.dumps({k: os.getenv(k, '') for k in ['OPENAI_API_KEY',"
+                    " 'FRED_API_KEY','TW_BEARER_TOKEN','LIVE_FEED']}, indent=2))"
+                )
             )
         if "agent_macro_entrypoint.py" in src:
             cell.source = (
---FILE---
@@ -25,4 +25,4 @@ def test_placeholders_stable() -> None:
     for _ in range(5):
         prompt = construct_prompt(parent, exemplars, TEMPLATE)
         assert prompt.startswith(prefix)
-        assert prompt[len(prefix) :] in TEMPLATE["tokens"]
+        assert prompt[len(prefix) :] in TEMPLATE["tokens"]  # noqa: E203

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Edits implement linting, formatting, and small style fixes across Python, shell, JS, and protobuf files exactly as described without changing behavior.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Title and summary match the observed Ruff/Black formatting, noqa comments, shellcheck fixes, and minor JS test tweaks with no functional feature work.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both views agree the PR strictly addresses lint warnings and formatting issues across the listed files without introducing new behavior.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
