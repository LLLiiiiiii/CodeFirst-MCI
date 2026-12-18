# PR Annotation: 3119831952

## 📊 PR Metadata

- **PR ID:** 3119831952
- **PR Number:** #1581
- **Agent:** OpenAI Codex
- **Task Type:** Documentation
- **GitHub URL:** https://github.com/MontrealAI/AGI-Alpha-Agent-v0/pull/1581

## 📈 Code Change Statistics

- **Files Changed:** 5
  - Source files: 1
  - Test files: 0
  - Doc files: 4
  - Config files: 0
- **Lines:** +6 / -4 (total churn: 10)
- **File types:** .md:4|.sh:1

---

## 📝 PR Title

```
[alpha_factory] expose orchestrator docs port
```

## 📄 PR Description (Body)

```
## Summary
- map orchestrator port 8000 in `run_business_v1_demo.sh`
- mention REST docs on port 8000 in various READMEs

## Testing
- `python check_env.py --auto-install`
- `pytest -q` *(fails: Duplicated timeseries in Collector)*
- `pre-commit run --files alpha_factory_v1/demos/alpha_agi_business_v1/run_business_v1_demo.sh README.md alpha_factory_v1/README.md alpha_factory_v1/demos/README.md alpha_factory_v1/demos/alpha_agi_business_v1/README.md` *(fails: proto-verify)*

------
https://chatgpt.com/codex/tasks/task_e_6841206e9248833397657751ecf55940
```

---

## 📁 Files Changed

README.md|alpha_factory_v1/README.md|alpha_factory_v1/demos/README.md|alpha_factory_v1/demos/alpha_agi_business_v1/README.md|alpha_factory_v1/demos/alpha_agi_business_v1/run_business_v1_demo.sh

---

## 🔧 Code Patches (Full Diffs)

@@ -530,7 +530,7 @@ sequenceDiagram
 | # | Folder | Emoji | Lightning Pitch | Alpha Contribution | Start Locally |
 |---|--------|-------|-----------------|--------------------|---------------|
 |1|`aiga_meta_evolution`|🧬|Agents *evolve* new agents; genetic tests auto‑score fitness.|Expands strategy space, surfacing fringe alpha.|`cd alpha_factory_v1/demos/aiga_meta_evolution && ./run_aiga_demo.sh`|
-|2|`alpha_agi_business_v1`|🏦|Auto‑incorporates a digital‑first company end‑to‑end.|Shows AGI turning ideas → registered business.|`./alpha_factory_v1/demos/alpha_agi_business_v1/run_business_v1_demo.sh [--pull] [--gpu]`|
+|2|`alpha_agi_business_v1`|🏦|Auto‑incorporates a digital‑first company end‑to‑end.|Shows AGI turning ideas → registered business.|`./alpha_factory_v1/demos/alpha_agi_business_v1/run_business_v1_demo.sh [--pull] [--gpu]` (docs: `http://localhost:8000/docs`)|
 |3|`alpha_agi_business_2_v1`|🏗|Iterates business model with live market data RAG.|Continuous adaptation → durable competitive alpha.|`./alpha_factory_v1/demos/alpha_agi_business_2_v1/run_business_2_demo.sh`|
 |4|`alpha_agi_business_3_v1`|📊|Financial forecasting & fundraising agent swarm.|Optimises capital stack for ROI alpha.|`./alpha_factory_v1/demos/alpha_agi_business_3_v1/run_business_3_demo.sh`|
 |5|`alpha_agi_marketplace_v1`|🛒|Peer‑to‑peer agent marketplace simulating price discovery.|Validates micro‑alpha extraction via agent barter.|`docker compose -f demos/docker-compose.marketplace.yml up`|
---FILE---
@@ -245,7 +245,7 @@ sequenceDiagram
 | # | Folder | Emoji | Lightning Pitch | Alpha Contribution | Start Locally |
 |---|--------|-------|-----------------|--------------------|---------------|
 |1|`aiga_meta_evolution`|🧬|Agents *evolve* new agents; genetic tests auto‑score fitness.|Expands strategy space, surfacing fringe alpha.|`cd alpha_factory_v1/demos/aiga_meta_evolution && ./run_aiga_demo.sh`|
-|2|`alpha_agi_business_v1`|🏦|Auto‑incorporates a digital‑first company end‑to‑end.|Shows AGI turning ideas → registered business.|`./alpha_factory_v1/demos/alpha_agi_business_v1/run_business_v1_demo.sh [--pull] [--gpu]`|
+|2|`alpha_agi_business_v1`|🏦|Auto‑incorporates a digital‑first company end‑to‑end.|Shows AGI turning ideas → registered business.|`./alpha_factory_v1/demos/alpha_agi_business_v1/run_business_v1_demo.sh [--pull] [--gpu]` (docs: `http://localhost:8000/docs`)|
 |3|`alpha_agi_business_2_v1`|🏗|Iterates business model with live market data RAG.|Continuous adaptation → durable competitive alpha.|`./alpha_factory_v1/demos/alpha_agi_business_2_v1/run_business_2_demo.sh`|
 |4|`alpha_agi_business_3_v1`|📊|Financial forecasting & fundraising agent swarm.|Optimises capital stack for ROI alpha.|`./alpha_factory_v1/demos/alpha_agi_business_3_v1/run_business_3_demo.sh`|
 |5|`alpha_agi_marketplace_v1`|🛒|Peer‑to‑peer agent marketplace simulating price discovery.|Validates micro‑alpha extraction via agent barter.|`docker compose -f demos/docker-compose.marketplace.yml up`|
---FILE---
@@ -53,7 +53,7 @@ Opens **http://localhost:7860** with a Gradio portal to every demo. Works on ma
 | # | Folder | Emoji | Lightning Pitch | Alpha Contribution | Start Locally |
 |---|--------|-------|-----------------|--------------------|---------------|
 |1|`aiga_meta_evolution`|🧬|Agents *evolve* new agents; genetic tests auto‑score fitness.|Expands strategy space, surfacing fringe alpha.|`cd alpha_factory_v1/demos/aiga_meta_evolution && ./run_aiga_demo.sh`|
-|2|`alpha_agi_business_v1`|🏦|Auto‑incorporates a digital‑first company end‑to‑end.|Shows AGI turning ideas → registered business.|`./alpha_factory_v1/demos/alpha_agi_business_v1/run_business_v1_demo.sh`|
+|2|`alpha_agi_business_v1`|🏦|Auto‑incorporates a digital‑first company end‑to‑end.|Shows AGI turning ideas → registered business.|`./alpha_factory_v1/demos/alpha_agi_business_v1/run_business_v1_demo.sh` (docs: `http://localhost:8000/docs`)|
 |3|`alpha_agi_business_2_v1`|🏗️|Iterates business model with live market data RAG.|Continuous adaptation → durable competitive alpha.|`docker compose -f demos/docker-compose.business_2.yml up`|
 |4|`alpha_agi_business_3_v1`|📊|Financial forecasting & fundraising agent swarm.|Optimises capital stack for ROI alpha.|`docker compose -f demos/docker-compose.business_3.yml up`|
 |5|`alpha_agi_marketplace_v1`|🛒|Peer‑to‑peer agent marketplace simulating price discovery.|Validates micro‑alpha extraction via agent barter.|`docker compose -f demos/docker-compose.marketplace.yml up`|
---FILE---
@@ -160,6 +160,7 @@ python start_alpha_business.py --submit-best
 
 # Docker-based run (add --pull to use GHCR, --gpu for NVIDIA)
 ./run_business_v1_demo.sh [--pull] [--gpu]
+# REST docs → http://localhost:8000/docs
 # or run directly without Docker
 python run_business_v1_local.py --bridge --auto-install
 # expose orchestrator on a custom port
---FILE---
@@ -81,5 +81,6 @@ GPU_ARGS=()
 
 # ------------ RUN CONTAINER --------------------------------------------------
 cinfo "Launching Alpha‑AGI Business demo …"
-docker run -d --name "$CONTAINER" -p 7860:7860 -e OPENAI_API_KEY="${OPENAI_API_KEY:-}" \
+docker run -d --name "$CONTAINER" -p 7860:7860 -p 8000:8000 \
+  -e OPENAI_API_KEY="${OPENAI_API_KEY:-}" \
   "${GPU_ARGS[@]}" "$image" python -m alpha_factory_v1.demos.alpha_agi_business_v1

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR message accurately describes mapping port 8000 in the script and adding REST docs references in READMEs, which matches all code changes.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Code changes add the port mapping to docker run command and document the REST docs endpoint in multiple README files, exactly as described.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR message correctly describes the port mapping and documentation updates.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
