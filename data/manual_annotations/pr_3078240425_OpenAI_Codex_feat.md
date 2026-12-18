# PR Annotation: 3078240425

## 📊 PR Metadata

- **PR ID:** 3078240425
- **PR Number:** #438
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/MontrealAI/AGI-Alpha-Agent-v0/pull/438

## 📈 Code Change Statistics

- **Files Changed:** 2
  - Source files: 1
  - Test files: 0
  - Doc files: 1
  - Config files: 0
- **Lines:** +72 / -3 (total churn: 75)
- **File types:** .md:1|.py:1

---

## 📝 PR Title

```
Extend Business demo OpenAI bridge
```

## 📄 PR Description (Body)

```
## Summary
- expose planning, research, strategy, market analysis, memory and safety
  agents via `openai_agents_bridge`
- document the expanded helper tools in the business demo README

## Testing
- `python -m alpha_factory_v1.scripts.run_tests`
```

---

## 📁 Files Changed

alpha_factory_v1/demos/alpha_agi_business_v1/README.md|alpha_factory_v1/demos/alpha_agi_business_v1/openai_agents_bridge.py

---

## 🔧 Code Patches (Full Diffs)

@@ -254,13 +254,22 @@ When the optional `google-adk` dependency is installed and `ALPHA_FACTORY_ENABLE
 the same helper agent is also exposed via an ADK gateway for A2A messaging.
 Visit `http://localhost:9000/docs` to explore the gateway when enabled (default port: 9000). To use a custom port, set the `GATEWAY_PORT` environment variable accordingly.
 
-The bridge exposes several helper tools:
+- The bridge exposes several helper tools:
 - `list_agents`
 - `trigger_discovery`
 - `trigger_opportunity`
 - `trigger_execution`
-- `recent_alpha` (to retrieve the latest opportunities)
-- `search_memory` (search stored alpha by keyword; parameters: `query` (string, required) to specify the search term, and `limit` (integer, optional) to limit the number of results)
+- `trigger_risk`
+- `trigger_compliance`
+- `trigger_portfolio`
+- `trigger_planning`
+- `trigger_research`
+- `trigger_strategy`
+- `trigger_market_analysis`
+- `trigger_memory`
+- `trigger_safety`
+- `recent_alpha` (retrieve latest opportunities)
+- `search_memory` (search stored alpha by keyword; parameters: `query` (string, required) and `limit` (integer, optional))
   Example usage:
   ```bash
   curl -X POST http://localhost:6001/v1/agents/search_memory \
---FILE---
@@ -174,6 +174,48 @@ async def trigger_portfolio() -> str:
     return "alpha_portfolio queued"
 
 
+@Tool(name="trigger_planning", description="Trigger the PlanningAgent")
+async def trigger_planning() -> str:
+    resp = requests.post(f"{HOST}/agent/planning/trigger", timeout=5)
+    resp.raise_for_status()
+    return "planning queued"
+
+
+@Tool(name="trigger_research", description="Trigger the ResearchAgent")
+async def trigger_research() -> str:
+    resp = requests.post(f"{HOST}/agent/research/trigger", timeout=5)
+    resp.raise_for_status()
+    return "research queued"
+
+
+@Tool(name="trigger_strategy", description="Trigger the StrategyAgent")
+async def trigger_strategy() -> str:
+    resp = requests.post(f"{HOST}/agent/strategy/trigger", timeout=5)
+    resp.raise_for_status()
+    return "strategy queued"
+
+
+@Tool(name="trigger_market_analysis", description="Trigger the MarketAnalysisAgent")
+async def trigger_market_analysis() -> str:
+    resp = requests.post(f"{HOST}/agent/market_analysis/trigger", timeout=5)
+    resp.raise_for_status()
+    return "market_analysis queued"
+
+
+@Tool(name="trigger_memory", description="Trigger the MemoryAgent")
+async def trigger_memory() -> str:
+    resp = requests.post(f"{HOST}/agent/memory/trigger", timeout=5)
+    resp.raise_for_status()
+    return "memory queued"
+
+
+@Tool(name="trigger_safety", description="Trigger the SafetyAgent")
+async def trigger_safety() -> str:
+    resp = requests.post(f"{HOST}/agent/safety/trigger", timeout=5)
+    resp.raise_for_status()
+    return "safety queued"
+
+
 @Tool(name="check_health", description="Return orchestrator health status")
 async def check_health() -> str:
     """Check orchestrator /healthz endpoint."""
@@ -263,6 +305,12 @@ class BusinessAgent(Agent):
         trigger_risk,
         trigger_compliance,
         trigger_portfolio,
+        trigger_planning,
+        trigger_research,
+        trigger_strategy,
+        trigger_market_analysis,
+        trigger_memory,
+        trigger_safety,
         check_health,
         recent_alpha,
         search_memory,
@@ -283,6 +331,18 @@ async def policy(self, obs, ctx):  # type: ignore[override]
                 return await self.tools.trigger_compliance()
             elif obs.get("action") == "portfolio":
                 return await self.tools.trigger_portfolio()
+            elif obs.get("action") == "planning":
+                return await self.tools.trigger_planning()
+            elif obs.get("action") == "research":
+                return await self.tools.trigger_research()
+            elif obs.get("action") == "strategy":
+                return await self.tools.trigger_strategy()
+            elif obs.get("action") == "market_analysis":
+                return await self.tools.trigger_market_analysis()
+            elif obs.get("action") == "memory":
+                return await self.tools.trigger_memory()
+            elif obs.get("action") == "safety":
+                return await self.tools.trigger_safety()
             elif obs.get("action") == "health":
                 return await self.tools.check_health()
             elif obs.get("action") == "recent_alpha":

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The PR description accurately states that six agents (planning, research, strategy, market analysis, memory, and safety) are exposed via the bridge, and the code changes implement exactly these six trigger functions with corresponding policy handlers and documentation updates.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The implementation matches the description perfectly: all six trigger functions are added, registered in the BusinessAgent class, integrated into the policy method, and documented in the README as stated.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR description accurately reflects the code changes, with all six agents properly exposed through trigger functions, registered in the agent class, and documented in the README.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
