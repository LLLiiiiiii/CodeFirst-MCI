# PR Annotation: 3088439212

## 📊 PR Metadata

- **PR ID:** 3088439212
- **PR Number:** #692
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/MontrealAI/AGI-Alpha-Agent-v0/pull/692

## 📈 Code Change Statistics

- **Files Changed:** 3
  - Source files: 2
  - Test files: 1
  - Doc files: 0
  - Config files: 0
- **Lines:** +89 / -45 (total churn: 134)
- **File types:** .py:3

---

## 📝 PR Title

```
[alpha_factory] handle embedding fallback
```

## 📄 PR Description (Body)

```
## Summary
- handle OpenAI embedding failures in `memory_fabric` and `llm_provider`
- warn and fall back to SBERT or hashing
- document automatic fallback behaviour
- test fallback behaviour when OpenAI errors

## Testing
- `python check_env.py --auto-install`
- `ruff check alpha_factory_v1/backend/llm_provider.py alpha_factory_v1/backend/memory_fabric.py tests/test_embedder_fallback.py --exit-zero`
- `mypy --config-file mypy.ini tests/test_embedder_fallback.py` *(fails: many errors in unrelated modules)*
- `pytest -q`

```

---

## 📁 Files Changed

alpha_factory_v1/backend/llm_provider.py|alpha_factory_v1/backend/memory_fabric.py|tests/test_embedder_fallback.py

---

## 🔧 Code Patches (Full Diffs)

@@ -11,7 +11,8 @@
 
 • Optional Model-Context-Protocol off-loading via MCP_ENDPOINT.
 
-• Streaming or blocking replies, plus provider-agnostic embeddings.
+• Streaming or blocking replies, plus provider-agnostic embeddings with
+  automatic SBERT/hashing fallback if OpenAI errors.
 
 Usage
 ~~~~~
@@ -91,32 +92,39 @@ def _note(model: str) -> None:
 @lru_cache(maxsize=128)
 def _sync_embed(text: str) -> List[float]:
     """
-    Synchronous embedding helper (cached).  
+    Synchronous embedding helper (cached).
     Delegates to the first provider that is both installed *and* keyed.
     """
+
+    def _local() -> List[float]:
+        from sentence_transformers import SentenceTransformer
+
+        _note("local-sbert")
+        model = SentenceTransformer("all-MiniLM-L6-v2")
+        return model.encode(text).tolist()  # type: ignore[return-value]
+
     if openai and _OPENAI_KEY:
         _note("text-embedding-3-small")
         openai.api_key = _OPENAI_KEY
-        res = openai.Embedding.create(
-            model="text-embedding-3-small",
-            input=text,
-            dimensions=1536,
-            timeout=_TIMEOUT,
-        )
-        return res["data"][0]["embedding"]  # type: ignore[index]
+        try:
+            res = openai.Embedding.create(
+                model="text-embedding-3-small",
+                input=text,
+                dimensions=1536,
+                timeout=_TIMEOUT,
+            )
+            return res["data"][0]["embedding"]  # type: ignore[index]
+        except (openai.OpenAIError, OSError) as exc:  # type: ignore[attr-defined]
+            _LOG.warning("OpenAI embedding failed: %s – using local fallback", exc)
+            return _local()
 
     if anthropic and _ANTHROPIC_KEY:
         _note("claude-embedding-1")
         client = anthropic.Anthropic(api_key=_ANTHROPIC_KEY, timeout=_TIMEOUT)
         res = client.embeddings.create(model="claude-embedding-1", input=text)
         return res.embedding  # type: ignore[attr-defined]
 
-    # -------- local fallback ------------------------------------------ #
-    from sentence_transformers import SentenceTransformer
-
-    _note("local-sbert")
-    model = SentenceTransformer("all-MiniLM-L6-v2")
-    return model.encode(text).tolist()  # type: ignore[return-value]
+    return _local()
 
 
 async def embed(text: str) -> List[float]:
@@ -216,8 +224,7 @@ async def _chat_anthropic(
 
     client = anthropic.AsyncAnthropic(api_key=_ANTHROPIC_KEY, timeout=_TIMEOUT)
 
-    system_prompt = "\n".join(m["content"] for m in messages if m["role"] == "system") \
-        or "You are a helpful assistant."
+    system_prompt = "\n".join(m["content"] for m in messages if m["role"] == "system") or "You are a helpful assistant."
     user_content = "\n".join(m["content"] for m in messages if m["role"] != "system")
 
     if not stream:
@@ -252,11 +259,7 @@ async def _chat_local(
 ) -> Union[str, AsyncGenerator[str, None]]:
     """Last-resort heuristic – keeps demos alive when no cloud key is present."""
     _note("local-sbert-heuristic")
-    answer = (
-        "⚠️ Offline mode heuristic reply:\n\n"
-        + messages[-1]["content"][:400]
-        + "\n\n[end of local answer]"
-    )
+    answer = "⚠️ Offline mode heuristic reply:\n\n" + messages[-1]["content"][:400] + "\n\n[end of local answer]"
 
     if not stream:
         return answer
---FILE---
@@ -13,7 +13,8 @@
 • **Graph Memory**    –  Neo4j ▸ NetworkX ▸ python-list fallback
 • **Sync & Async**    – one call signature, fabric switches under the hood
 • **Metrics & Tracing** – Prometheus + OpenTelemetry (graceful if libs absent)
-• **Graceful-Degrade** – never throws un-caught exceptions; always returns data
+• **Graceful-Degrade** – never throws un-caught exceptions; embeddings fall back
+  to SBERT or hashing and always return data
 • **Thread/Task safe** – re-entrant locks + asyncio.Lock for mixed usage
 • **No secrets in code** – all configuration via env-vars or pydantic settings
 • **Self-Provisioning** – creates tables, indices, constraints on first use
@@ -25,7 +26,7 @@
 PGHOST / PGPORT[5432] / PGUSER / PGPASSWORD / PGDATABASE[memdb]
 PGVECTOR_INDEX_IVFFLAT_LISTS[100]  – performance tuning
 NEO4J_URI[bolt://localhost:7687] / NEO4J_USER[neo4j] / NEO4J_PASS[neo4j]
-OPENAI_API_KEY (optional) – OpenAI embeddings used if present
+OPENAI_API_KEY (optional) – OpenAI embeddings with SBERT/hashing fallback
 VECTOR_DIM[768]           – embedding dimension for pgvector & FAISS
 MEM_TTL_SECONDS[0]        – 0 = keep forever, else soft-delete after TTL
 MEM_MAX_PER_AGENT[100000] – per-agent quota (oldest evicted on overflow)
@@ -170,26 +171,7 @@ def _get_metric(cls, name: str, desc: str):
 
 
 def _load_embedder():
-    if "openai" in globals() and os.getenv("OPENAI_API_KEY"):
-        logger.info("MemoryFabric: using OpenAI embeddings.")
-        model = "text-embedding-3-small"
-
-        def _openai(text: str):
-            resp = openai.Embedding.create(model=model, input=text)  # type: ignore[attr-defined]
-            return resp["data"][0]["embedding"]
-
-        return _openai
-
-    if np is not None and "SentenceTransformer" in globals():
-        logger.info("MemoryFabric: using local SBERT embeddings.")
-        _model = SentenceTransformer("all-MiniLM-L6-v2")
-
-        def _sbert(text: str):
-            return _model.encode(text, normalize_embeddings=True)
-
-        return _sbert
-
-    logger.warning("MemoryFabric: no embedding backend → hashing fallback.")
+    """Return an embedding function with automatic fallback."""
 
     def _hash(text: str, dim: int = CFG.VECTOR_DIM):
         h = hashlib.sha256(text.encode()).digest()
@@ -203,7 +185,33 @@ def _hash(text: str, dim: int = CFG.VECTOR_DIM):
         norm = math.sqrt(sum(x * x for x in vec)) or 1.0
         return [x / norm for x in vec]
 
-    return _hash
+    _fallback = _hash
+    if np is not None and "SentenceTransformer" in globals():
+        logger.info("MemoryFabric: using local SBERT embeddings.")
+        _model = SentenceTransformer("all-MiniLM-L6-v2")
+
+        def _sbert(text: str):
+            return _model.encode(text, normalize_embeddings=True)
+
+        _fallback = _sbert
+    else:
+        logger.warning("MemoryFabric: no embedding backend → hashing fallback.")
+
+    if "openai" in globals() and os.getenv("OPENAI_API_KEY"):
+        logger.info("MemoryFabric: using OpenAI embeddings with local fallback.")
+        model = "text-embedding-3-small"
+
+        def _openai(text: str):
+            try:
+                resp = openai.Embedding.create(model=model, input=text)  # type: ignore[attr-defined]
+                return resp["data"][0]["embedding"]
+            except (openai.OpenAIError, OSError) as exc:  # type: ignore[attr-defined]
+                logger.warning("OpenAI embedding failed: %s – falling back to local embedder", exc)
+                return _fallback(text)
+
+        return _openai
+
+    return _fallback
 
 
 _EMBED = _load_embedder()
---FILE---
@@ -0,0 +1,33 @@
+import os
+import sys
+import unittest
+from types import SimpleNamespace
+from unittest.mock import patch
+
+import alpha_factory_v1.backend.llm_provider as llm
+
+
+class TestEmbedderFallback(unittest.TestCase):
+    def test_openai_failure_falls_back(self) -> None:
+        os.environ["OPENAI_API_KEY"] = "sk-test"
+        llm._OPENAI_KEY = "sk-test"
+        llm._sync_embed.cache_clear()
+        with patch.object(llm.openai.Embedding, "create", side_effect=llm.openai.OpenAIError("boom")) as mock_create:
+
+            class _Vec(list):
+                def tolist(self):
+                    return list(self)
+
+            fake_mod = SimpleNamespace(
+                SentenceTransformer=lambda *_: SimpleNamespace(
+                    encode=lambda text, normalize_embeddings=True: _Vec([0.1, 0.2])
+                )
+            )
+            with patch.dict(sys.modules, {"sentence_transformers": fake_mod}):
+                vec = llm._sync_embed("hi")
+        mock_create.assert_called_once()
+        self.assertEqual(vec, [0.1, 0.2])
+
+
+if __name__ == "__main__":  # pragma: no cover
+    unittest.main()

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The PR description accurately states handling OpenAI failures with SBERT/hashing fallback in both modules, which is implemented with try-except blocks and proper fallback chains, plus documentation and test coverage.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Both llm_provider and memory_fabric implement the described fallback mechanism with error handling, warnings, and proper fallback ordering, matching the summary exactly.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the implementation fully matches the PR description with proper error handling, fallback chains, documentation updates, and test coverage.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
