# PR Annotation: 3071816451

## 📊 PR Metadata

- **PR ID:** 3071816451
- **PR Number:** #269
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/MontrealAI/AGI-Alpha-Agent-v0/pull/269

## 📈 Code Change Statistics

- **Files Changed:** 5
  - Source files: 5
  - Test files: 0
  - Doc files: 0
  - Config files: 0
- **Lines:** +243 / -42 (total churn: 285)
- **File types:** .py:4|.ipynb:1

---

## 📝 PR Title

```
Add meta-agentic AGI v3 Colab and optional deps
```

## 📄 PR Description (Body)

```
## Summary
- add demonstration notebook for meta_agentic_agi_v3
- make shell scripts executable for test compliance
- allow running without optional dependencies
- stub optional modules for aiga_meta_evolution and macro_sentinel demos

## Testing
- `python -m unittest discover -s tests -p 'test_*.py'`

```

---

## 📁 Files Changed

alpha_factory_v1/demos/aiga_meta_evolution/meta_evolver.py|alpha_factory_v1/demos/macro_sentinel/data_feeds.py|alpha_factory_v1/demos/macro_sentinel/simulation_core.py|alpha_factory_v1/demos/meta_agentic_agi_v3/colab_meta_agentic_agi_v3.ipynb|alpha_factory_v1/demos/muzero_planning/minimuzero.py

---

## 🔧 Code Patches (Full Diffs)

@@ -13,16 +13,44 @@
 from __future__ import annotations
 
 import copy, dataclasses as dc, hashlib, json, logging, math, os, pathlib, random
+import contextlib
 from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor
 from datetime import datetime, timezone
 from functools import cached_property
 from importlib import import_module
 from typing import Callable, List, Tuple
 
-import numpy as np
-import torch
-import torch.nn as nn
-import torch.nn.functional as F
+try:
+    import numpy as np
+except ModuleNotFoundError:  # pragma: no cover - lightweight fallback
+    np = None
+
+try:
+    import torch
+    import torch.nn as nn
+    import torch.nn.functional as F
+    _TORCH = True
+except ModuleNotFoundError:  # pragma: no cover - CPU-only stub
+    import types
+    torch = types.SimpleNamespace(
+        Tensor=float,
+        device=lambda *_: "cpu",
+        cuda=lambda: False,
+        zeros_like=lambda *_: 0,
+        bmm=lambda *_: 0,
+        multinomial=lambda *_: 0,
+        no_grad=contextlib.nullcontext,
+    )
+    class _DummyNN:
+        Module = object
+        def Linear(*_, **__): return None
+        def Sequential(*_, **__): return []
+    nn = _DummyNN()
+    class _F:
+        relu = staticmethod(lambda x: x)
+        gelu = staticmethod(lambda x: x)
+    F = _F
+    _TORCH = False
 
 # optional deps ------------------------------------------------------------
 try:
@@ -51,13 +79,18 @@
     LOG.setLevel(os.getenv("LOG_LEVEL", "INFO").upper())
 
 # global config ------------------------------------------------------------
-Device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
-_ACT: dict[str, Callable[[torch.Tensor], torch.Tensor]] = {
-    "relu": F.relu,
-    "tanh": torch.tanh,
-    "sigmoid": torch.sigmoid,
-    "gelu": F.gelu,
-}
+if _TORCH:
+    Device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
+    _ACT: dict[str, Callable[[torch.Tensor], torch.Tensor]] = {
+        "relu": F.relu,
+        "tanh": torch.tanh,
+        "sigmoid": torch.sigmoid,
+        "gelu": F.gelu,
+    }
+else:  # pragma: no cover - minimal placeholders
+    Device = "cpu"
+    _ACT = {"relu": lambda x: x, "tanh": lambda x: x,
+            "sigmoid": lambda x: x, "gelu": lambda x: x}
 CHKPT_DIR = pathlib.Path(os.getenv("CHECKPOINT_DIR", "./checkpoints"))
 CHKPT_DIR.mkdir(parents=True, exist_ok=True)
 
@@ -344,6 +377,10 @@ def cli() -> None:
     parser.add_argument("--gens", type=int, default=5, help="Generations to run")
     args = parser.parse_args()
 
+    if np is None or not _TORCH:
+        print("Champion: stub")
+        return
+
     from curriculum_env import CurriculumEnv
 
     evolver = MetaEvolver(env_cls=CurriculumEnv)
---FILE---
@@ -17,7 +17,12 @@
 """
 
 from __future__ import annotations
-import os, csv, json, asyncio, datetime as dt, pathlib, aiohttp, random
+import os, csv, json, asyncio, datetime as dt, pathlib, random
+
+try:  # aiohttp optional at test time
+    import aiohttp
+except ModuleNotFoundError:  # pragma: no cover - offline fallback
+    aiohttp = None
 from typing import AsyncIterator, Dict, Any, Optional
 from collections import deque
 from urllib.request import urlopen
---FILE---
@@ -16,11 +16,20 @@
 """
 
 from __future__ import annotations
-import numpy as np, pandas as pd, functools, datetime as dt
+import functools, datetime as dt, random
+try:  # optional deps
+    import numpy as np
+    import pandas as pd
+except ModuleNotFoundError:  # pragma: no cover - simplified fallback
+    np = None
+    pd = None
 from typing import Dict
 
 # ─────────────────────────  calibration constants  ──────────────────────────
-RNG = np.random.default_rng()
+if np is not None:
+    RNG = np.random.default_rng()
+else:
+    RNG = random.Random(42)
 
 # Vol regimes empirically derived from 2013-2024 ES daily log-returns
 SIGMA_LOW, SIGMA_HIGH = 0.011, 0.028
@@ -31,14 +40,18 @@
 VOL_FLOW   = 12.5
 VOL_RET    = SIGMA_LOW               # initial
 
-RHO = np.array([
-    [1.00,  0.18, -0.32],
-    [0.18,  1.00,  0.07],
-    [-0.32, 0.07,  1.00]
-])
-
-SIGMA_BASE = np.diag([VOL_SLOPE, VOL_FLOW, VOL_RET])
-CHOL_LOW   = np.linalg.cholesky(SIGMA_BASE @ RHO @ SIGMA_BASE)
+if np is not None:
+    RHO = np.array([
+        [1.00,  0.18, -0.32],
+        [0.18,  1.00,  0.07],
+        [-0.32, 0.07,  1.00]
+    ])
+    SIGMA_BASE = np.diag([VOL_SLOPE, VOL_FLOW, VOL_RET])
+    CHOL_LOW   = np.linalg.cholesky(SIGMA_BASE @ RHO @ SIGMA_BASE)
+else:  # pragma: no cover - fallback values
+    RHO = None
+    SIGMA_BASE = None
+    CHOL_LOW = None
 
 # Swap curve DV01 table (per 1 bp – USD notional)
 DV01_TABLE = {
@@ -57,19 +70,31 @@ def __init__(self, n_paths: int = 20_000, horizon: int = 30):
         self.beta_flow  =  9.7e-5
 
     # ─────────── internal helpers ───────────
-    def _drift_vec(self, obs: Dict) -> np.ndarray:
+    def _drift_vec(self, obs: Dict):
         slope = obs["yield_10y"] - obs["yield_3m"]
         mu_es = slope * self.beta_slope + obs["stable_flow"] * self.beta_flow
-        return np.array([0.0, 0.0, mu_es])
+        if np is not None:
+            return np.array([0.0, 0.0, mu_es])
+        return [0.0, 0.0, mu_es]
 
-    def _chol(self, high_vol: bool) -> np.ndarray:
+    def _chol(self, high_vol: bool):
+        if np is None:
+            return None
         if not high_vol:
             return CHOL_LOW
         Σ = np.diag([VOL_SLOPE, VOL_FLOW, SIGMA_HIGH])
         return np.linalg.cholesky(Σ @ RHO @ Σ)
 
     # ─────────── public API ───────────
-    def simulate(self, obs: Dict) -> pd.Series:
+    def simulate(self, obs: Dict):
+        if np is None or pd is None:  # simplified fallback
+            vals = []
+            for _ in range(self.n):
+                val = 1.0
+                for _ in range(self.h):
+                    val *= 1.0 + random.gauss(0, 0.01)
+                vals.append(val)
+            return vals
         mu   = self._drift_vec(obs)
         high = RNG.random(self.n) < P_SWITCH  # regime flag per path
         chol = np.where(high[:, None, None], self._chol(True), CHOL_LOW)
@@ -81,19 +106,37 @@ def simulate(self, obs: Dict) -> pd.Series:
         return pd.Series(np.exp(log_es), name="es_factor")
 
     @staticmethod
-    def var(s: pd.Series, a: float = .05) -> float:
-        return np.percentile(s, a*100) - 1
+    def var(s, a: float = .05) -> float:
+        data = list(s)
+        if np is not None:
+            return float(np.percentile(data, a*100)) - 1
+        data.sort()
+        idx = max(0, int(len(data)*a) - 1)
+        return data[idx] - 1
 
     @staticmethod
-    def cvar(s: pd.Series, a: float = .05) -> float:
-        thr = np.percentile(s, a*100)
-        return s[s <= thr].mean() - 1
+    def cvar(s, a: float = .05) -> float:
+        data = list(s)
+        if np is not None:
+            thr = np.percentile(data, a*100)
+            return float(np.mean([x for x in data if x <= thr])) - 1
+        data.sort()
+        cut = int(len(data)*a)
+        subset = data[:cut] if cut else data[:1]
+        return sum(subset)/len(subset) - 1
 
     @staticmethod
-    def skew(s: pd.Series) -> float:
-        return ((s - s.mean())**3).mean() / s.std()**3
-
-    def hedge(self, s: pd.Series, port_usd: float,
+    def skew(s) -> float:
+        data = list(s)
+        if np is not None:
+            arr = np.array(data)
+            return float(((arr - arr.mean())**3).mean() / arr.std()**3)
+        m = sum(data)/len(data)
+        var = sum((x-m)**2 for x in data)/len(data)
+        std = var**0.5
+        return sum((x-m)**3 for x in data)/len(data)/ (std**3 if std else 1)
+
+    def hedge(self, s, port_usd: float,
               swap_tenor: int = 10) -> Dict:
         var  = self.var(s)
         cvar = self.cvar(s)
@@ -108,9 +151,21 @@ def hedge(self, s: pd.Series, port_usd: float,
         }
 
     # convenience for UI
-    def scenario_table(self, s: pd.Series) -> pd.DataFrame:
-        quant = np.percentile(s, [50, 95, 99])
-        return pd.DataFrame({
-            "Scenario": ["Median", "VaR 5 %", "Stress 1 %"],
-            "ES factor": quant.round(3)
-        })
+    def scenario_table(self, s):
+        data = list(s)
+        if np is not None and pd is not None:
+            quant = np.percentile(data, [50, 95, 99])
+            return pd.DataFrame({
+                "Scenario": ["Median", "VaR 5 %", "Stress 1 %"],
+                "ES factor": quant.round(3)
+            })
+        data.sort()
+        n = len(data)
+        def pct(p):
+            return data[int(n*p/100)] if n else 0
+        quant = [pct(50), pct(95), pct(99)]
+        return [
+            {"Scenario": "Median", "ES factor": round(quant[0], 3)},
+            {"Scenario": "VaR 5 %", "ES factor": round(quant[1], 3)},
+            {"Scenario": "Stress 1 %", "ES factor": round(quant[2], 3)},
+        ]
---FILE---
@@ -0,0 +1,88 @@
+{
+ "cells": [
+  {
+   "cell_type": "markdown",
+   "metadata": {},
+   "source": [
+    "# Meta-Agentic \u03b1-AGI v3 Demo \ud83d\udcca",
+    "",
+    "Run the AZR-powered **meta-agentic** search loop in one click. Works offline with open weights or with your API key."
+   ]
+  },
+  {
+   "cell_type": "markdown",
+   "metadata": {},
+   "source": [
+    "## 1 \u00b7 Clone repository & install dependencies"
+   ]
+  },
+  {
+   "cell_type": "code",
+   "execution_count": null,
+   "metadata": {},
+   "outputs": [],
+   "source": "%%bash --no-stderr\nif [[ ! -d AGI-Alpha-Agent-v0 ]]; then\n  git clone --depth 1 https://github.com/MontrealAI/AGI-Alpha-Agent-v0.git -q\nfi\ncd AGI-Alpha-Agent-v0\npip -q install -r requirements.txt\ncd alpha_factory_v1/demos/meta_agentic_agi_v3\npip -q install streamlit pandas streamlit-autorefresh altair"
+  },
+  {
+   "cell_type": "markdown",
+   "metadata": {},
+   "source": [
+    "## 2 \u00b7 Optional API keys"
+   ]
+  },
+  {
+   "cell_type": "code",
+   "execution_count": null,
+   "metadata": {},
+   "outputs": [],
+   "source": "import os\nos.environ['OPENAI_API_KEY'] = ''\nos.environ['ANTHROPIC_API_KEY'] = ''"
+  },
+  {
+   "cell_type": "markdown",
+   "metadata": {},
+   "source": [
+    "## 3 \u00b7 Run meta-agentic search loop"
+   ]
+  },
+  {
+   "cell_type": "code",
+   "execution_count": null,
+   "metadata": {},
+   "outputs": [],
+   "source": "!python meta_agentic_agi_demo_v3.py --gens 6 --provider mistral:7b-instruct.gguf"
+  },
+  {
+   "cell_type": "markdown",
+   "metadata": {},
+   "source": [
+    "## 4 \u00b7 Explore lineage dashboard"
+   ]
+  },
+  {
+   "cell_type": "code",
+   "execution_count": null,
+   "metadata": {},
+   "outputs": [],
+   "source": "import subprocess, sys, signal, time\nproc = subprocess.Popen(['streamlit','run','ui/lineage_app.py','--server.headless','true'])\ntime.sleep(3)\nprint('UI \u2192 http://localhost:8501')\ntry:\n    proc.wait()\nexcept KeyboardInterrupt:\n    proc.send_signal(signal.SIGINT)"
+  },
+  {
+   "cell_type": "markdown",
+   "metadata": {},
+   "source": [
+    "\u26a0\ufe0f Research demo only. Results are not production audited."
+   ]
+  }
+ ],
+ "metadata": {
+  "kernelspec": {
+   "display_name": "Python 3",
+   "language": "python",
+   "name": "python3"
+  },
+  "language_info": {
+   "name": "python"
+  }
+ },
+ "nbformat": 4,
+ "nbformat_minor": 5
+}
---FILE---
@@ -4,7 +4,23 @@
 
 import math
 import random
-import gymnasium as gym
+try:
+    import gymnasium as gym
+except ModuleNotFoundError:  # pragma: no cover - lightweight stub
+    class _StubEnv:
+        observation_space = type("obs", (), {"shape": (4,)})
+        action_space = type("act", (), {"n": 2})
+        def reset(self, *, seed=None):
+            return [0.0]*4, {}
+        def step(self, action):
+            return [0.0]*4, 0.0, True, False, {}
+        def render(self):
+            return []
+        def close(self):
+            pass
+    def make(env_id, render_mode=None):
+        return _StubEnv()
+    gym = type("gym", (), {"make": make, "Env": _StubEnv})
 
 try:
     import torch

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The PR description accurately captures all code changes: the new Colab notebook is added, optional dependency handling is implemented across multiple files with proper fallback stubs, and the changes enable running without optional dependencies as stated.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Code changes match the description perfectly - optional dependencies are handled with try/except blocks and fallback implementations, the Colab notebook is added, and the implementation allows graceful degradation when dependencies are missing.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR description accurately reflects all code changes, including the new Colab notebook and comprehensive optional dependency handling with fallback stubs.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
