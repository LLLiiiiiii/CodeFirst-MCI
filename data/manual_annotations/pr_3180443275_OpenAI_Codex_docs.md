# PR Annotation: 3180443275

## 📊 PR Metadata

- **PR ID:** 3180443275
- **PR Number:** #459
- **Agent:** OpenAI Codex
- **Task Type:** Documentation
- **GitHub URL:** https://github.com/wieslawsoltes/Dock/pull/459

## 📈 Code Change Statistics

- **Files Changed:** 2
  - Source files: 0
  - Test files: 0
  - Doc files: 2
  - Config files: 0
- **Lines:** +38 / -0 (total churn: 38)
- **File types:** .md:2

---

## 📝 PR Title

```
Add serialization state doc
```

## 📄 PR Description (Body)

```
## Summary
- add docs describing DockState usage for serialization
- add link from docs index

## Testing
- `dotnet test --no-build` *(fails: invalid argument)*

------
https://chatgpt.com/codex/tasks/task_e_685db5acf8888321aaea3e10cc531d18
```

---

## 📁 Files Changed

docs/README.md|docs/dock-serialization-state.md

---

## 🔧 Code Patches (Full Diffs)

@@ -21,6 +21,7 @@ guides under *Getting started*.
 - [Events guide](dock-events.md) – Subscribe to dock and window events.
 - [API scenarios](dock-api-scenarios.md) – Common coding patterns.
 - [Serialization and persistence](dock-serialization.md) – Save and restore layouts.
+- [Serialization state](dock-serialization-state.md) – Capture focus information.
 - [Architecture overview](dock-architecture.md) – High level design of the docking system.
 - [Deep dive](dock-deep-dive.md) – Internals of `DockControl`.
 - [Complex layout tutorials](dock-complex-layouts.md) – Multi-window and plug-in walkthroughs.
---FILE---
@@ -0,0 +1,37 @@
+# Dock Serialization State Guide
+
+This guide explains how to persist and restore dock state using `DockState`. The [DockXamlSample](../samples/DockXamlSample) shows these steps in a working application.
+
+`DockState` stores the active and focused dockables so that documents and tools regain focus after a layout is loaded.
+
+## Saving the state
+
+Call `Save` with the root `IDock` before serializing the layout:
+
+```csharp
+var layout = dockControl.Layout;
+if (layout is { })
+{
+    _dockState.Save(layout);
+    await using var stream = File.Create("layout.json");
+    _serializer.Save(stream, layout);
+}
+```
+
+## Restoring the state
+
+After loading the layout, apply the recorded state:
+
+```csharp
+await using var stream = File.OpenRead("layout.json");
+var layout = _serializer.Load<IDock?>(stream);
+if (layout is { })
+{
+    dockControl.Layout = layout;
+    _dockState.Restore(layout);
+}
+```
+
+Reset the state with `DockState.Reset()` when starting a new layout or when you no longer need the saved information.
+
+For more details see the [XAML sample project](../samples/DockXamlSample).

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** New doc page and README link directly describe DockState serialization state usage as outlined in the PR description.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** All changes are documentation-only adjustments that align cleanly with the goal of explaining DockState-based serialization.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the documentation changes fully match the stated intent to add serialization state docs for DockState.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
