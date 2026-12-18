# PR Annotation: 3071829552

## 📊 PR Metadata

- **PR ID:** 3071829552
- **PR Number:** #279
- **Agent:** OpenAI Codex
- **Task Type:** Bug Fix
- **GitHub URL:** https://github.com/MontrealAI/AGI-Alpha-Agent-v0/pull/279

## 📈 Code Change Statistics

- **Files Changed:** 2
  - Source files: 2
  - Test files: 0
  - Doc files: 0
  - Config files: 0
- **Lines:** +44 / -24 (total churn: 68)
- **File types:** .ipynb:1|.py:1

---

## 📝 PR Title

```
Improve Macro-Sentinel Colab demo
```

## 📄 PR Description (Body)

```
## Summary
- add legal disclaimer cell to Macro-Sentinel Colab notebook
- make MiniMu policy return object compatible with `.sum()` when torch/numpy are missing

## Testing
- `python -m alpha_factory_v1.scripts.run_tests`
```

---

## 📁 Files Changed

alpha_factory_v1/demos/macro_sentinel/colab_macro_sentinel.ipynb|alpha_factory_v1/demos/muzero_planning/minimuzero.py

---

## 🔧 Code Patches (Full Diffs)

@@ -5,8 +5,8 @@
    "id": "768347ff",
    "metadata": {},
    "source": [
-    "# 🌐 Macro‑Sentinel · Colab Notebook\n",
-    "*Alpha‑Factory v1 👁️✨ — Cross‑asset macro risk radar*"
+    "# \ud83c\udf10\u00a0Macro\u2011Sentinel \u00b7 Colab Notebook\n",
+    "*Alpha\u2011Factory\u00a0v1\u00a0\ud83d\udc41\ufe0f\u2728\u00a0\u2014 Cross\u2011asset macro risk radar*"
    ]
   },
   {
@@ -16,23 +16,32 @@
    "source": [
     "### Why this notebook?\n",
     "\n",
-    "Run the full **Macro‑Sentinel** agent stack in <10 min without Docker.\n",
-    "Ideal for quick experimentation, hackathons, classrooms, or due‑diligence.\n",
+    "Run the full **Macro\u2011Sentinel** agent stack in <10\u202fmin without Docker.\n",
+    "Ideal for quick experimentation, hackathons, classrooms, or due\u2011diligence.\n",
     "\n",
     "| Mode | LLM | Data feeds |\n",
     "|------|-----|------------|\n",
-    "| **Offline** (default) | Mixtral‑8x7B (Ollama) | bundled CSV snapshots |\n",
-    "| **Online**            | GPT‑4o (OpenAI)       | FRED API, Fed RSS, on‑chain flows |\n",
+    "| **Offline** (default) | Mixtral\u20118x7B (Ollama) | bundled CSV snapshots |\n",
+    "| **Online**            | GPT\u20114o (OpenAI)       | FRED API, Fed RSS, on\u2011chain flows |\n",
     "\n",
     "---"
    ]
   },
+  {
+   "cell_type": "markdown",
+   "metadata": {},
+   "source": [
+    "### Disclaimer\n",
+    "This notebook is provided for **research and educational purposes only**.\n",
+    "It does **not** constitute financial advice. Use responsibly and at your own risk."
+   ]
+  },
   {
    "cell_type": "markdown",
    "id": "541cda31",
    "metadata": {},
    "source": [
-    "## 0 · Runtime check"
+    "##\u00a00 \u00b7 Runtime check"
    ]
   },
   {
@@ -42,16 +51,16 @@
    "metadata": {},
    "outputs": [],
    "source": [
-    "!nvidia-smi -L || echo '🔹 GPU not detected — running on CPU'"
+    "!nvidia-smi -L || echo '\ud83d\udd39 GPU not detected \u2014 running on CPU'"
    ]
   },
   {
    "cell_type": "markdown",
    "id": "9721caf1",
    "metadata": {},
    "source": [
-    "## 1 · Clone repo & install Python deps\n",
-    "*(≈ 90 s; wheels cached by Colab)*"
+    "##\u00a01 \u00b7 Clone repo & install Python deps\n",
+    "*(\u2248\u202f90\u202fs; wheels cached by Colab)*"
    ]
   },
   {
@@ -74,7 +83,7 @@
    "id": "ef4ee381",
    "metadata": {},
    "source": [
-    "### 🛜 Optional: pull Mixtral for offline mode (~4 GB)"
+    "###\u00a0\ud83d\udedc Optional: pull Mixtral for offline mode (~4\u202fGB)"
    ]
   },
   {
@@ -92,7 +101,7 @@
     "        subprocess.run([\"ollama\", \"serve\"], check=False, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)\n",
     "        subprocess.run([\"ollama\", \"pull\", \"mixtral:instruct\"], check=True)\n",
     "    except FileNotFoundError:\n",
-    "        print(\"⚠️ Ollama not found; offline LLM will not work.\")\n",
+    "        print(\"\u26a0\ufe0f Ollama not found; offline LLM will not work.\")\n",
     "PY\n"
    ]
   },
@@ -101,7 +110,7 @@
    "id": "8a832ea8",
    "metadata": {},
    "source": [
-    "## 2 · Configure credentials & runtime flags"
+    "##\u00a02 \u00b7 Configure credentials & runtime flags"
    ]
   },
   {
@@ -116,9 +125,9 @@
     "    if v is not None:\n",
     "        os.environ[k]=v\n",
     "\n",
-    "_set('OPENAI_API_KEY', getpass.getpass('🔑 OpenAI key (blank for offline): '))\n",
+    "_set('OPENAI_API_KEY', getpass.getpass('\ud83d\udd11 OpenAI key (blank for offline): '))\n",
     "_set('FRED_API_KEY',  '')\n",
-    "_set('LIVE_FEED',     input('Real‑time feeds? (0/1) → ') or '0')\n",
+    "_set('LIVE_FEED',     input('Real\u2011time feeds? (0/1) \u2192 ') or '0')\n",
     "os.environ['DEFAULT_PORTFOLIO_USD'] = '2000000'\n",
     "\n",
     "print(json.dumps({k:os.getenv(k,'') for k in ['OPENAI_API_KEY','FRED_API_KEY','LIVE_FEED']}, indent=2))\n"
@@ -129,7 +138,7 @@
    "id": "3f8da8c5",
    "metadata": {},
    "source": [
-    "## 3 · Launch Macro‑Sentinel dashboard"
+    "##\u00a03 \u00b7 Launch Macro\u2011Sentinel dashboard"
    ]
   },
   {
@@ -155,17 +164,17 @@
     "        if m: link_q.put(m.group(1))\n",
     "threading.Thread(target=_tail, daemon=True).start()\n",
     "\n",
-    "print('⏳ Waiting for Gradio tunnel...')\n",
+    "print('\u23f3 Waiting for Gradio tunnel...')\n",
     "url = link_q.get()\n",
-    "print(f'🎯 Open dashboard → {url}')\n"
+    "print(f'\ud83c\udfaf Open dashboard \u2192 {url}')\n"
    ]
   },
   {
    "cell_type": "markdown",
    "id": "c0c5419c",
    "metadata": {},
    "source": [
-    "## 4 · Programmatic agent call (optional)"
+    "##\u00a04 \u00b7 Programmatic agent call (optional)"
    ]
   },
   {
@@ -193,7 +202,7 @@
    "id": "600e950a",
    "metadata": {},
    "source": [
-    "## 5 · Chat over A2A protocol (bonus)"
+    "##\u00a05 \u00b7 Chat over A2A protocol (bonus)"
    ]
   },
   {
@@ -214,7 +223,7 @@
    "id": "3374dbcf",
    "metadata": {},
    "source": [
-    "## 6 · Graceful shutdown"
+    "##\u00a06 \u00b7 Graceful shutdown"
    ]
   },
   {
@@ -224,7 +233,7 @@
    "metadata": {},
    "outputs": [],
    "source": [
-    "proc.terminate(); print('✅ Sentinel stopped')"
+    "proc.terminate(); print('\u2705\u00a0Sentinel stopped')"
    ]
   },
   {
@@ -233,7 +242,7 @@
    "metadata": {},
    "source": [
     "---\n",
-    "© 2025 **MONTREAL.AI** • MIT License"
+    "\u00a9\u00a02025 **MONTREAL.AI** \u2022 MIT License"
    ]
   }
  ],
---FILE---
@@ -4,6 +4,11 @@
 
 import math
 import random
+
+try:
+    import numpy as np  # for policy arrays when torch absent
+except ModuleNotFoundError:  # pragma: no cover - optional dependency
+    np = None
 try:
     import gymnasium as gym
 except ModuleNotFoundError:  # pragma: no cover - lightweight stub
@@ -108,7 +113,13 @@ def mcts_policy(net: MiniMuNet, env: gym.Env, obs, num_simulations: int = 64):
     """Return policy via MuZero-style MCTS (random if torch unavailable)."""
     if not _TORCH:
         n = env.action_space.n
-        return [1 / n] * n
+        if np is not None:
+            return np.full(n, 1 / n)
+        class _P(list):
+            def sum(self):  # minimal numpy-like API
+                from builtins import sum as _sum
+                return _sum(self)
+        return _P([1 / n] * n)
 
     state, value, policy_logits = net.initial(obs)
     root = Node(prior=1.0, state=state)

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Both described changes are present: disclaimer cell added to notebook and MiniMu policy fix implements `.sum()` compatibility with fallback when torch/numpy unavailable.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR description accurately matches the functional code changes; unmentioned Unicode normalization in notebook is cosmetic and doesn't affect functionality.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR description accurately reflects the substantive code changes with the disclaimer addition and MiniMu compatibility fix implemented as described.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
