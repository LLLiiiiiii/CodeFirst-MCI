# PR Annotation: 3246704994

## 📊 PR Metadata

- **PR ID:** 3246704994
- **PR Number:** #764
- **Agent:** OpenAI Codex
- **Task Type:** Documentation
- **GitHub URL:** https://github.com/wieslawsoltes/Dock/pull/764

## 📈 Code Change Statistics

- **Files Changed:** 2
  - Source files: 0
  - Test files: 0
  - Doc files: 2
  - Config files: 0
- **Lines:** +17 / -0 (total churn: 17)
- **File types:** .md:2

---

## 📝 PR Title

```
Add docs for RootDockDebug extension
```

## 📄 PR Description (Body)

```
## Summary
- document `AttachDockDebug` in a new page
- reference the new page from the docs index

## Testing
- `dotnet format --no-restore`
- `./build.sh --target test --verbosity minimal` *(fails: Process 'dotnet' exited with code 1)*

------
https://chatgpt.com/codex/tasks/task_e_687d5a92671c8321a6567be39e716cc6
```

---

## 📁 Files Changed

docs/README.md|docs/dock-root-dock-debug.md

---

## 🔧 Code Patches (Full Diffs)

@@ -47,6 +47,7 @@ application created with the .NET SDK. For build instructions and an overview of
 - [Floating dock adorners](dock-floating-adorners.md) – Display drop indicators in a transparent window.
 - [Pinned dock window](dock-pinned-window.md) – Show auto-hidden tools in a floating window.
 - [Floating window owner](dock-window-owner.md) – Keep floating windows in front of the main window.
+- [RootDockDebug window](dock-root-dock-debug.md) – Toggle a runtime inspector for Dock layouts.
 - [Advanced guide](dock-advanced.md) – Custom factories and runtime features.
 - [Custom Dock.Model implementations](dock-custom-model.md) – Integrate Dock with other MVVM frameworks.
 
---FILE---
@@ -0,0 +1,16 @@
+# RootDockDebug window
+
+`RootDockDebug` is a visual helper that displays the hierarchy of docks and dockables at runtime. The `AttachDockDebug` extension method makes it easy to toggle this window from any `TopLevel`.
+
+## Usage
+
+Call `AttachDockDebug` on your main window during application startup. The window appears when the user presses <kbd>F11</kbd> by default.
+
+```csharp
+mainWindow.AttachDockDebug(
+    viewModel.Layout,
+    new KeyGesture(Key.F11));
+```
+
+Pass a custom `KeyGesture` to use another shortcut. The method returns an `IDisposable` that unregisters the hotkey and closes the window when disposed.
+

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** New documentation page for `AttachDockDebug` is created and referenced from the docs index as described in the PR summary.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Documentation page is added with usage examples and properly linked from the documentation index, matching the stated objectives.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the documentation addition matches the PR description, with the new page created and referenced as stated.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
