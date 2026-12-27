# PR Annotation: 3190521336

## 📊 PR Metadata

- **PR ID:** 3190521336
- **PR Number:** #2831
- **Agent:** OpenAI Codex
- **Task Type:** Documentation
- **GitHub URL:** https://github.com/MontrealAI/AGI-Alpha-Agent-v0/pull/2831

## 📈 Code Change Statistics

- **Files Changed:** 5
  - Source files: 1
  - Test files: 0
  - Doc files: 4
  - Config files: 0
- **Lines:** +13 / -22 (total churn: 35)
- **File types:** .html:4|.py:1

---

## 📝 PR Title

```
[alpha_factory] remove README from gallery
```

## 📄 PR Description (Body)

```
## Summary
- skip docs/demos/README.md when collecting gallery entries
- ignore disclaimer headings when parsing demo pages
- rebuild the gallery

## Testing
- `pre-commit run --files scripts/generate_gallery_html.py` *(fails: verify-requirements-lock)*
- `python scripts/check_python_deps.py`
- `python check_env.py --auto-install`
- `pytest -q` *(fails: 26 errors during collection)*
- `python scripts/generate_gallery_html.py`

------
https://chatgpt.com/codex/tasks/task_e_68634f0c2cf4833394c17e82628d3cab
```

---

## 📁 Files Changed

docs/alpha_factory_v1/demos/index.html|docs/demos/index.html|docs/gallery.html|docs/index.html|scripts/generate_gallery_html.py

---

## 🔧 Code Patches (Full Diffs)

@@ -20,11 +20,6 @@ <h1>Alpha‑Factory Demo Gallery</h1>
   <p class="subtitle">Select a demo to explore detailed instructions and watch it unfold in real time.</p>
   <input id="search-input" class="search-input" type="text" placeholder="Search demos...">
   <div class="demo-grid">
-    <a class="demo-card" href="../../demos/README/" target="_blank" rel="noopener noreferrer" data-summary="this directory contains auto-generated demo pages for each showcase under `alpha_factory_v1/demos/`. browse the full gallery at [https://montrealai.github.io/agi-alpha-agent-v0/](https://montrealai.github.io/agi-alpha-agent-v0/)." title="This directory contains auto-generated demo pages for each showcase under `alpha_factory_v1/demos/`. Browse the full gallery at [https://montrealai.github.io/AGI-Alpha-Agent-v0/](https://montrealai.github.io/AGI-Alpha-Agent-v0/).">
-      <img src="../../demos/assets/readme_preview.svg" alt="[See docs/DISCLAIMER_SNIPPET.md](../DISCLAIMER_SNIPPET.md)" loading="lazy" title="[See docs/DISCLAIMER_SNIPPET.md](../DISCLAIMER_SNIPPET.md)">
-      <h3>[See docs/DISCLAIMER_SNIPPET.md](../DISCLAIMER_SNIPPET.md)</h3>
-      <p class='demo-desc'>This directory contains auto-generated demo pages for each showcase under `alpha_factory_v1/demos/`. Browse the full gallery at [https://montrealai.github.io/AGI-Alpha-Agent-v0/](https://montrealai.github.io/AGI-Alpha-Agent-v0/).</p>
-    </a>
     <a class="demo-card" href="../../aiga_meta_evolution/" target="_blank" rel="noopener noreferrer" data-summary="ai‑ga meta‑evolution demo alpha‑factory v1 👁️✨ — multi‑agent **agentic α‑agi**" title="AI‑GA Meta‑Evolution Demo Alpha‑Factory v1 👁️✨ — Multi‑Agent **AGENTIC α‑AGI**">
       <img src="../../aiga_meta_evolution/assets/preview.svg" alt="🌌 Algorithms That Invent Algorithms — &lt;br&gt;**AI‑GA Meta‑Evolution Demo**" loading="lazy" title="🌌 Algorithms That Invent Algorithms — &lt;br&gt;**AI‑GA Meta‑Evolution Demo**">
       <h3>🌌 Algorithms That Invent Algorithms — &lt;br&gt;**AI‑GA Meta‑Evolution Demo**</h3>
---FILE---
@@ -20,11 +20,6 @@ <h1>Alpha‑Factory Demo Gallery</h1>
   <p class="subtitle">Select a demo to explore detailed instructions and watch it unfold in real time.</p>
   <input id="search-input" class="search-input" type="text" placeholder="Search demos...">
   <div class="demo-grid">
-    <a class="demo-card" href="../demos/README/" target="_blank" rel="noopener noreferrer" data-summary="this directory contains auto-generated demo pages for each showcase under `alpha_factory_v1/demos/`. browse the full gallery at [https://montrealai.github.io/agi-alpha-agent-v0/](https://montrealai.github.io/agi-alpha-agent-v0/)." title="This directory contains auto-generated demo pages for each showcase under `alpha_factory_v1/demos/`. Browse the full gallery at [https://montrealai.github.io/AGI-Alpha-Agent-v0/](https://montrealai.github.io/AGI-Alpha-Agent-v0/).">
-      <img src="../demos/assets/readme_preview.svg" alt="[See docs/DISCLAIMER_SNIPPET.md](../DISCLAIMER_SNIPPET.md)" loading="lazy" title="[See docs/DISCLAIMER_SNIPPET.md](../DISCLAIMER_SNIPPET.md)">
-      <h3>[See docs/DISCLAIMER_SNIPPET.md](../DISCLAIMER_SNIPPET.md)</h3>
-      <p class='demo-desc'>This directory contains auto-generated demo pages for each showcase under `alpha_factory_v1/demos/`. Browse the full gallery at [https://montrealai.github.io/AGI-Alpha-Agent-v0/](https://montrealai.github.io/AGI-Alpha-Agent-v0/).</p>
-    </a>
     <a class="demo-card" href="../aiga_meta_evolution/" target="_blank" rel="noopener noreferrer" data-summary="ai‑ga meta‑evolution demo alpha‑factory v1 👁️✨ — multi‑agent **agentic α‑agi**" title="AI‑GA Meta‑Evolution Demo Alpha‑Factory v1 👁️✨ — Multi‑Agent **AGENTIC α‑AGI**">
       <img src="../aiga_meta_evolution/assets/preview.svg" alt="🌌 Algorithms That Invent Algorithms — &lt;br&gt;**AI‑GA Meta‑Evolution Demo**" loading="lazy" title="🌌 Algorithms That Invent Algorithms — &lt;br&gt;**AI‑GA Meta‑Evolution Demo**">
       <h3>🌌 Algorithms That Invent Algorithms — &lt;br&gt;**AI‑GA Meta‑Evolution Demo**</h3>
---FILE---
@@ -20,11 +20,6 @@ <h1>Alpha‑Factory Demo Gallery</h1>
   <p class="subtitle">Select a demo to explore detailed instructions and watch it unfold in real time.</p>
   <input id="search-input" class="search-input" type="text" placeholder="Search demos...">
   <div class="demo-grid">
-    <a class="demo-card" href="demos/README/" target="_blank" rel="noopener noreferrer" data-summary="this directory contains auto-generated demo pages for each showcase under `alpha_factory_v1/demos/`. browse the full gallery at [https://montrealai.github.io/agi-alpha-agent-v0/](https://montrealai.github.io/agi-alpha-agent-v0/)." title="This directory contains auto-generated demo pages for each showcase under `alpha_factory_v1/demos/`. Browse the full gallery at [https://montrealai.github.io/AGI-Alpha-Agent-v0/](https://montrealai.github.io/AGI-Alpha-Agent-v0/).">
-      <img src="demos/assets/readme_preview.svg" alt="[See docs/DISCLAIMER_SNIPPET.md](../DISCLAIMER_SNIPPET.md)" loading="lazy" title="[See docs/DISCLAIMER_SNIPPET.md](../DISCLAIMER_SNIPPET.md)">
-      <h3>[See docs/DISCLAIMER_SNIPPET.md](../DISCLAIMER_SNIPPET.md)</h3>
-      <p class='demo-desc'>This directory contains auto-generated demo pages for each showcase under `alpha_factory_v1/demos/`. Browse the full gallery at [https://montrealai.github.io/AGI-Alpha-Agent-v0/](https://montrealai.github.io/AGI-Alpha-Agent-v0/).</p>
-    </a>
     <a class="demo-card" href="aiga_meta_evolution/" target="_blank" rel="noopener noreferrer" data-summary="ai‑ga meta‑evolution demo alpha‑factory v1 👁️✨ — multi‑agent **agentic α‑agi**" title="AI‑GA Meta‑Evolution Demo Alpha‑Factory v1 👁️✨ — Multi‑Agent **AGENTIC α‑AGI**">
       <img src="aiga_meta_evolution/assets/preview.svg" alt="🌌 Algorithms That Invent Algorithms — &lt;br&gt;**AI‑GA Meta‑Evolution Demo**" loading="lazy" title="🌌 Algorithms That Invent Algorithms — &lt;br&gt;**AI‑GA Meta‑Evolution Demo**">
       <h3>🌌 Algorithms That Invent Algorithms — &lt;br&gt;**AI‑GA Meta‑Evolution Demo**</h3>
---FILE---
@@ -20,11 +20,6 @@ <h1>Alpha‑Factory Demo Gallery</h1>
   <p class="subtitle">Select a demo to explore detailed instructions and watch it unfold in real time.</p>
   <input id="search-input" class="search-input" type="text" placeholder="Search demos...">
   <div class="demo-grid">
-    <a class="demo-card" href="demos/README/" target="_blank" rel="noopener noreferrer" data-summary="this directory contains auto-generated demo pages for each showcase under `alpha_factory_v1/demos/`. browse the full gallery at [https://montrealai.github.io/agi-alpha-agent-v0/](https://montrealai.github.io/agi-alpha-agent-v0/)." title="This directory contains auto-generated demo pages for each showcase under `alpha_factory_v1/demos/`. Browse the full gallery at [https://montrealai.github.io/AGI-Alpha-Agent-v0/](https://montrealai.github.io/AGI-Alpha-Agent-v0/).">
-      <img src="demos/assets/readme_preview.svg" alt="[See docs/DISCLAIMER_SNIPPET.md](../DISCLAIMER_SNIPPET.md)" loading="lazy" title="[See docs/DISCLAIMER_SNIPPET.md](../DISCLAIMER_SNIPPET.md)">
-      <h3>[See docs/DISCLAIMER_SNIPPET.md](../DISCLAIMER_SNIPPET.md)</h3>
-      <p class='demo-desc'>This directory contains auto-generated demo pages for each showcase under `alpha_factory_v1/demos/`. Browse the full gallery at [https://montrealai.github.io/AGI-Alpha-Agent-v0/](https://montrealai.github.io/AGI-Alpha-Agent-v0/).</p>
-    </a>
     <a class="demo-card" href="aiga_meta_evolution/" target="_blank" rel="noopener noreferrer" data-summary="ai‑ga meta‑evolution demo alpha‑factory v1 👁️✨ — multi‑agent **agentic α‑agi**" title="AI‑GA Meta‑Evolution Demo Alpha‑Factory v1 👁️✨ — Multi‑Agent **AGENTIC α‑AGI**">
       <img src="aiga_meta_evolution/assets/preview.svg" alt="🌌 Algorithms That Invent Algorithms — &lt;br&gt;**AI‑GA Meta‑Evolution Demo**" loading="lazy" title="🌌 Algorithms That Invent Algorithms — &lt;br&gt;**AI‑GA Meta‑Evolution Demo**">
       <h3>🌌 Algorithms That Invent Algorithms — &lt;br&gt;**AI‑GA Meta‑Evolution Demo**</h3>
---FILE---
@@ -17,6 +17,10 @@
 from typing import Iterable
 
 H1_RE = re.compile(r"^#\s+(.*)")
+DISCLAIMER_HEADING_RE = re.compile(
+    r"^#\s+\[See docs/DISCLAIMER_SNIPPET.md\]",
+    re.IGNORECASE,
+)
 PREVIEW_RE = re.compile(r"!\[preview\]\(([^)]+)\)")
 
 
@@ -71,10 +75,15 @@ def parse_page(md_file: Path) -> tuple[str, str, str, str]:
     preview: str | None = None
     lines = md_file.read_text(encoding="utf-8").splitlines()
     for line in lines:
+        stripped = line.strip()
         if title is None:
-            m = H1_RE.match(line.strip())
+            m = H1_RE.match(stripped)
             if m:
-                title = m.group(1).strip()
+                candidate = m.group(1).strip()
+                if DISCLAIMER_HEADING_RE.match(stripped):
+                    # Skip the disclaimer heading
+                    continue
+                title = candidate
         if preview is None:
             m = PREVIEW_RE.search(line)
             if m:
@@ -107,6 +116,8 @@ def parse_page(md_file: Path) -> tuple[str, str, str, str]:
 def collect_entries() -> list[tuple[str, str, str, str]]:
     entries: list[tuple[str, str, str, str]] = []
     for page in sorted(DEMOS_DIR.glob("*.md")):
+        if page.name.lower() == "readme.md":
+            continue
         entries.append(parse_page(page))
     return entries
 

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Diffs show the README entry removed from gallery HTML and gallery script updated to skip README and disclaimer headings exactly as described.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The script and regenerated docs implement the removal of README-based cards and ignore disclaimer headings with no extra unrelated changes.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both perspectives agree the documentation and script updates fully match the stated goal of removing README from the gallery.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
