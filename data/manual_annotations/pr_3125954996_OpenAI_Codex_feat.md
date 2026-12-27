# PR Annotation: 3125954996

## 📊 PR Metadata

- **PR ID:** 3125954996
- **PR Number:** #1699
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/MontrealAI/AGI-Alpha-Agent-v0/pull/1699

## 📈 Code Change Statistics

- **Files Changed:** 2
  - Source files: 2
  - Test files: 0
  - Doc files: 0
  - Config files: 0
- **Lines:** +83 / -35 (total churn: 118)
- **File types:** .py:2

---

## 📝 PR Title

```
[alpha_factory] make MetaEvolver socket optional
```

## 📄 PR Description (Body)

```
## Summary
- allow configuring A2A socket start in `MetaEvolver`
- control socket launch from `agent_aiga_entrypoint`
- update CLI to start socket when run directly

## Testing
- `pre-commit run --files alpha_factory_v1/demos/aiga_meta_evolution/meta_evolver.py alpha_factory_v1/demos/aiga_meta_evolution/agent_aiga_entrypoint.py`
- `pytest -q` *(fails: ModuleNotFoundError: No module named 'numpy')*


------
https://chatgpt.com/codex/tasks/task_e_68435eb3d98c8333a135878d60d934fb
```

---

## 📁 Files Changed

alpha_factory_v1/demos/aiga_meta_evolution/agent_aiga_entrypoint.py|alpha_factory_v1/demos/aiga_meta_evolution/meta_evolver.py

---

## 🔧 Code Patches (Full Diffs)

@@ -24,9 +24,7 @@
 from fastapi import FastAPI, BackgroundTasks, HTTPException
 from fastapi.middleware.cors import CORSMiddleware
 from fastapi.responses import JSONResponse
-from prometheus_client import (
-    Counter, Gauge, Histogram, generate_latest, CONTENT_TYPE_LATEST
-)
+from prometheus_client import Counter, Gauge, Histogram, generate_latest, CONTENT_TYPE_LATEST
 
 # optional‑imports block keeps runtime lean
 try:
@@ -49,9 +47,7 @@
 try:  # optional dependency
     from openai_agents import OpenAIAgent, Tool
 except ImportError as exc:  # pragma: no cover - missing package
-    raise SystemExit(
-        "openai_agents package is required. Install with `pip install openai-agents`"
-    ) from exc
+    raise SystemExit("openai_agents package is required. Install with `pip install openai-agents`") from exc
 try:
     from alpha_factory_v1.backend import adk_bridge
 except Exception:  # pragma: no cover - optional dependency
@@ -69,20 +65,20 @@
 # ---------------------------------------------------------------------------
 # CONFIG --------------------------------------------------------------------
 # ---------------------------------------------------------------------------
-SERVICE_NAME   = os.getenv("SERVICE_NAME", "aiga-meta-evolution")
-GRADIO_PORT    = int(os.getenv("GRADIO_PORT", "7862"))
-API_PORT       = int(os.getenv("API_PORT", "8000"))
-MODEL_NAME     = os.getenv("MODEL_NAME", "gpt-4o-mini")
+SERVICE_NAME = os.getenv("SERVICE_NAME", "aiga-meta-evolution")
+GRADIO_PORT = int(os.getenv("GRADIO_PORT", "7862"))
+API_PORT = int(os.getenv("API_PORT", "8000"))
+MODEL_NAME = os.getenv("MODEL_NAME", "gpt-4o-mini")
 OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
-OLLAMA_URL     = os.getenv("OLLAMA_BASE_URL", "http://ollama:11434/v1")
-MAX_GEN        = int(os.getenv("MAX_GEN", "1000"))  # safety rail
-ENABLE_OTEL    = os.getenv("ENABLE_OTEL", "false").lower() == "true"
-ENABLE_SENTRY  = os.getenv("ENABLE_SENTRY", "false").lower() == "true"
-SENTRY_DSN     = os.getenv("SENTRY_DSN", "")
-RATE_LIMIT     = int(os.getenv("RATE_LIMIT_PER_MIN", "120"))
-AUTH_TOKEN     = os.getenv("AUTH_BEARER_TOKEN")
+OLLAMA_URL = os.getenv("OLLAMA_BASE_URL", "http://ollama:11434/v1")
+MAX_GEN = int(os.getenv("MAX_GEN", "1000"))  # safety rail
+ENABLE_OTEL = os.getenv("ENABLE_OTEL", "false").lower() == "true"
+ENABLE_SENTRY = os.getenv("ENABLE_SENTRY", "false").lower() == "true"
+SENTRY_DSN = os.getenv("SENTRY_DSN", "")
+RATE_LIMIT = int(os.getenv("RATE_LIMIT_PER_MIN", "120"))
+AUTH_TOKEN = os.getenv("AUTH_BEARER_TOKEN")
 JWT_PUBLIC_KEY = os.getenv("JWT_PUBLIC_KEY")
-JWT_ISSUER     = os.getenv("JWT_ISSUER", "aiga.local")
+JWT_ISSUER = os.getenv("JWT_ISSUER", "aiga.local")
 
 SAVE_DIR = Path(os.getenv("CHECKPOINT_DIR", "/data/checkpoints"))
 SAVE_DIR.mkdir(parents=True, exist_ok=True)
@@ -99,6 +95,7 @@
 if ENABLE_SENTRY and SENTRY_DSN:
     try:
         import sentry_sdk  # type: ignore
+
         sentry_sdk.init(dsn=SENTRY_DSN, traces_sample_rate=1.0)
         log.info("Sentry enabled")
     except ImportError:  # pragma: no cover - optional
@@ -107,9 +104,9 @@
 # ---------------------------------------------------------------------------
 # METRICS --------------------------------------------------------------------
 # ---------------------------------------------------------------------------
-FITNESS_GAUGE   = Gauge("aiga_best_fitness", "Best fitness achieved so far")
-GEN_COUNTER     = Counter("aiga_generations_total", "Total generations processed")
-STEP_LATENCY    = Histogram("aiga_step_seconds", "Seconds spent per evolution step")
+FITNESS_GAUGE = Gauge("aiga_best_fitness", "Best fitness achieved so far")
+GEN_COUNTER = Counter("aiga_generations_total", "Total generations processed")
+STEP_LATENCY = Histogram("aiga_step_seconds", "Seconds spent per evolution step")
 REQUEST_COUNTER = Counter("aiga_http_requests", "API requests", ["route"])
 
 # rate-limit state
@@ -124,10 +121,12 @@
     base_url=(None if OPENAI_API_KEY else OLLAMA_URL),
 )
 
+
 @Tool(name="describe_candidate", description="Explain why this architecture might learn fast")
 async def describe_candidate(arch: str):
     return await LLM(f"In two sentences, explain why architecture '{arch}' might learn quickly.")
 
+
 # ---------------------------------------------------------------------------
 # CORE RUNTIME ---------------------------------------------------------------
 # ---------------------------------------------------------------------------
@@ -136,7 +135,12 @@ class AIGAMetaService:
 
     def __init__(self) -> None:
         self._lock = asyncio.Lock()
-        self.evolver = MetaEvolver(env_cls=CurriculumEnv, llm=LLM, checkpoint_dir=SAVE_DIR)
+        self.evolver = MetaEvolver(
+            env_cls=CurriculumEnv,
+            llm=LLM,
+            checkpoint_dir=SAVE_DIR,
+            start_socket=True,
+        )
         self._restore_if_any()
 
     # -------- public ops --------
@@ -182,6 +186,7 @@ def history_plot(self):
     def latest_log(self):
         return self.evolver.latest_log()
 
+
 service = AIGAMetaService()
 
 # ---------------------------------------------------------------------------
@@ -201,6 +206,7 @@ def latest_log(self):
 
 # ---------- routes ----------
 
+
 @app.middleware("http")
 async def _count_requests(request, call_next):
     path = request.url.path
@@ -234,6 +240,7 @@ async def _count_requests(request, call_next):
     _REQUEST_LOG[ip] = times
     return await call_next(request)
 
+
 @app.get("/health")
 async def read_health():
     return {
@@ -242,38 +249,44 @@ async def read_health():
         "best_fitness": service.evolver.best_fitness,
     }
 
+
 @app.get("/metrics")
 async def metrics():
     return generate_latest(), 200, {"Content-Type": CONTENT_TYPE_LATEST}
 
+
 @app.post("/evolve/{gens}")
 async def evolve_endpoint(gens: int, background_tasks: BackgroundTasks):
     if gens < 1 or gens > MAX_GEN:
         raise HTTPException(400, f"gens must be 1–{MAX_GEN}")
     background_tasks.add_task(service.evolve, gens)
     return {"msg": f"scheduled evolution for {gens} generations"}
 
+
 @app.post("/checkpoint")
 async def checkpoint_endpoint(background_tasks: BackgroundTasks):
     background_tasks.add_task(service.checkpoint)
     return {"msg": "checkpoint scheduled"}
 
+
 @app.post("/reset")
 async def reset_endpoint(background_tasks: BackgroundTasks):
     background_tasks.add_task(service.reset)
     return {"msg": "reset scheduled"}
 
+
 @app.get("/alpha")
 async def best_alpha():
     """Return current best architecture + LLM summary (meta‑explanation)."""
     return await service.best_alpha()
 
+
 # ---------------------------------------------------------------------------
 # GRADIO DASHBOARD -----------------------------------------------------------
 # ---------------------------------------------------------------------------
 async def _launch_gradio() -> None:  # noqa: D401
     with gr.Blocks(title="AI‑GA Meta‑Evolution Demo") as ui:
-        plot   = gr.LinePlot(label="Fitness by Generation")
+        plot = gr.LinePlot(label="Fitness by Generation")
         log_md = gr.Markdown()
 
         def on_step(g=5):
@@ -283,6 +296,7 @@ def on_step(g=5):
         gr.Button("Evolve 5 Generations").click(on_step, [], [plot, log_md])
     ui.launch(server_name="0.0.0.0", server_port=GRADIO_PORT, share=False)
 
+
 # ---------------------------------------------------------------------------
 # SIGNAL HANDLERS ------------------------------------------------------------
 # ---------------------------------------------------------------------------
@@ -292,6 +306,7 @@ async def _graceful_exit(*_):
     loop = asyncio.get_event_loop()
     loop.stop()
 
+
 # ---------------------------------------------------------------------------
 # MAIN -----------------------------------------------------------------------
 # ---------------------------------------------------------------------------
@@ -307,7 +322,7 @@ async def _graceful_exit(*_):
     if AgentRuntime:
         AgentRuntime.register(SERVICE_NAME, f"http://localhost:{API_PORT}")
     if A2ASocket:
-        A2ASocket(host="0.0.0.0", port=5555, app_id=SERVICE_NAME).start()
+        service.evolver.start_socket()
     if adk_bridge and adk_bridge.adk_enabled():
         evolver_agent = EvolverAgent()
         adk_bridge.auto_register([evolver_agent])
---FILE---
@@ -37,9 +37,11 @@
     import torch
     import torch.nn as nn
     import torch.nn.functional as F
+
     _TORCH = True
 except ModuleNotFoundError:  # pragma: no cover - CPU-only stub
     import types
+
     torch = types.SimpleNamespace(
         Tensor=float,
         device=lambda *_: "cpu",
@@ -49,32 +51,46 @@
         multinomial=lambda *_: 0,
         no_grad=contextlib.nullcontext,
     )
+
     class _DummyNN:
         Module = object
-        def Linear(*_, **__): return None
-        def Sequential(*_, **__): return []
+
+        def Linear(*_, **__):
+            return None
+
+        def Sequential(*_, **__):
+            return []
+
     nn = _DummyNN()
+
     class _F:
         relu = staticmethod(lambda x: x)
         gelu = staticmethod(lambda x: x)
+
     F = _F
     _TORCH = False
 
 # optional deps ------------------------------------------------------------
 try:
     import ray
+
     _HAS_RAY = True
 except ImportError:
     _HAS_RAY = False
 try:
     from prometheus_client import Gauge
+
     _fitness_gauge = Gauge("aiga_avg_fitness", "Average fitness per generation")
 except ImportError:
     _fitness_gauge = None
 try:
     from a2a import A2ASocket
-    _A2A = A2ASocket(host="localhost", port=5555, app_id="meta_evolver")
-    _A2A.start()
+
+    _A2A = A2ASocket(
+        host=os.getenv("A2A_HOST", "localhost"),
+        port=int(os.getenv("A2A_PORT", "5555")),
+        app_id="meta_evolver",
+    )
 except Exception:
     _A2A = None
 
@@ -97,11 +113,11 @@ class _F:
     }
 else:  # pragma: no cover - minimal placeholders
     Device = "cpu"
-    _ACT = {"relu": lambda x: x, "tanh": lambda x: x,
-            "sigmoid": lambda x: x, "gelu": lambda x: x}
+    _ACT = {"relu": lambda x: x, "tanh": lambda x: x, "sigmoid": lambda x: x, "gelu": lambda x: x}
 CHKPT_DIR = pathlib.Path(os.getenv("CHECKPOINT_DIR", "./checkpoints"))
 CHKPT_DIR.mkdir(parents=True, exist_ok=True)
 
+
 # ────────────────────────────── Genome ────────────────────────────────────
 @dc.dataclass(slots=True)
 class Genome:
@@ -132,7 +148,7 @@ def mutate(self) -> "Genome":
 
     # serialisation -------------------------------------------------------
     def to_json(self) -> str:
-        return json.dumps(dc.asdict(self), separators=(',', ':'))
+        return json.dumps(dc.asdict(self), separators=(",", ":"))
 
     @staticmethod
     def from_json(js: str | dict) -> "Genome":
@@ -142,6 +158,7 @@ def from_json(js: str | dict) -> "Genome":
     def sha(self) -> str:
         return hashlib.sha256(self.to_json().encode()).hexdigest()[:12]
 
+
 # ───────────────────────── network wrapper ────────────────────────────────
 class EvoNet(nn.Module):
     def __init__(self, obs_dim: int, act_dim: int, g: Genome):
@@ -179,6 +196,7 @@ def forward(self, x: torch.Tensor):
                 h = layer(h)
         return self.model[-1](h)
 
+
 # ────────────────────────── MetaEvolver core ──────────────────────────────
 class MetaEvolver:
     def __init__(
@@ -189,7 +207,9 @@ def __init__(
         parallel: bool = True,
         checkpoint_dir: pathlib.Path = CHKPT_DIR,
         llm: Callable[[str], str] | None = None,
-    ):
+        *,
+        start_socket: bool = False,
+    ) -> None:
         self.env_cls, self.pop_size, self.elitism = env_cls, pop_size, elitism
         self.parallel = parallel
         self.ckpt_dir = pathlib.Path(checkpoint_dir)
@@ -205,6 +225,8 @@ def __init__(
         self._init_population()
         if self.parallel and _HAS_RAY and not ray.is_initialized():
             ray.init(ignore_reinit_error=True, _temp_dir=str(self.ckpt_dir / "ray"))
+        if start_socket:
+            self.start_socket()
         LOG.info("Evolver ready ▶ pop=%d device=%s", self.pop_size, Device)
 
     # population -----------------------------------------------------------
@@ -213,6 +235,16 @@ def _init_population(self):
         self.population = [seed.mutate() for _ in range(self.pop_size)]
         self.best_genome = self.population[0]
 
+    # A2A -----------------------------------------------------------------
+    @staticmethod
+    def start_socket() -> None:
+        """Start the optional A2A socket if available."""
+        if _A2A:
+            try:
+                _A2A.start()
+            except Exception:  # pragma: no cover - best effort
+                LOG.warning("Failed to start A2A socket", exc_info=True)
+
     # evaluation util ------------------------------------------------------
     def _simulate(self, g: Genome) -> Tuple[float, np.ndarray]:
         env = self.env_cls()
@@ -310,7 +342,7 @@ def run_generations(self, n: int = 5):
             LOG.info("gen=%d avg=%.3f best=%.2f", self.gen, avg, self._best_fitness)
             if _A2A:
                 _A2A.sendjson({"gen": self.gen, "avg": avg, "sha": self.population_sha()})
-            elite_idx = sorted(range(self.pop_size), key=lambda i: scores[i], reverse=True)[:self.elitism]
+            elite_idx = sorted(range(self.pop_size), key=lambda i: scores[i], reverse=True)[: self.elitism]
             new_pop = [self.population[i] for i in elite_idx]
             while len(new_pop) < self.pop_size:
                 new_pop.append(self._select(scores).mutate())
@@ -329,7 +361,7 @@ def _save(self):
             "sha": self.population_sha(),
             "best_fitness": self._best_fitness,
             "best_genome": self.best_genome.to_json() if self.best_genome else None,
-            "ts": datetime.now(timezone.utc).isoformat()
+            "ts": datetime.now(timezone.utc).isoformat(),
         }
         p = self.ckpt_dir / f"gen_{self.gen:04d}.json.tmp"
         p.write_text(json.dumps(data))
@@ -376,6 +408,7 @@ def population_sha(self) -> str:
 
     def history_plot(self):
         import pandas as pd
+
         return pd.DataFrame(self.history, columns=["generation", "avg_fitness"])
 
     def latest_log(self):
@@ -408,7 +441,7 @@ def cli() -> None:
 
     from curriculum_env import CurriculumEnv
 
-    evolver = MetaEvolver(env_cls=CurriculumEnv)
+    evolver = MetaEvolver(env_cls=CurriculumEnv, start_socket=True)
     evolver.run_generations(args.gens)
     print(evolver.latest_log())
 

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** MetaEvolver now takes a start_socket flag, exposes a start_socket method, and entrypoints use it as described, with extra formatting and robustness tweaks.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Socket startup is moved from import-time to explicit configuration points in the service and CLI exactly matching the summary and leaving other behavior intact.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** The implementation cleanly reflects the stated goal of making the MetaEvolver socket optional and controlled by callers, with only minor style and config improvements added.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
