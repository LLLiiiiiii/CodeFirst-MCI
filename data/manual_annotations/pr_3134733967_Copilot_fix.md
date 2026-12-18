# PR Annotation: 3134733967

## 📊 PR Metadata

- **PR ID:** 3134733967
- **PR Number:** #251138
- **Agent:** GitHub Copilot
- **Task Type:** Bug Fix
- **GitHub URL:** https://github.com/microsoft/vscode/pull/251138

## 📈 Code Change Statistics

- **Files Changed:** 1
  - Source files: 1
  - Test files: 0
  - Doc files: 0
  - Config files: 0
- **Lines:** +10 / -1 (total churn: 11)
- **File types:** .ts:1

---

## 📝 PR Title

```
Fix accessibility label for Copilot model picker dropdown
```

## 📄 PR Description (Body)

```
The Copilot model picker dropdown in inline chat (Ctrl+I) was not providing adequate accessibility labels for screen reader users. Previously, the dropdown only announced "Pick Model - {model_name}" which didn't clearly communicate the purpose of the control.

## Changes Made

1. **Updated tooltip text**: Changed from "Pick Model" to "Select Language Model" to provide clearer context
2. **Enhanced aria-label**: Added custom `setAriaLabelAttributes` method that provides a descriptive label: "Select language model, currently {model_name}"

## Before vs After

**Before**: Screen readers announced "Pick Model - GPT-4"
**After**: Screen readers announce "Select language model, currently GPT-4"

## Technical Details

- Overrides `setAriaLabelAttributes` in `ModelPickerActionItem` class
- Uses VS Code's `localize()` function for internationalization support
- Maintains all existing functionality while improving accessibility
- Automatically updates when the model selection changes

The fix ensures compliance with WCAG 4.1.2 (Name, Role, Value) by providing clear, descriptive labels that help screen reader users understand both the control's purpose and current state.

Fixes #250598.

> [!WARNING]
>
> <details>
> <summary>Firewall rules blocked me from connecting to one or more addresses</summary>
>
> #### I tried to connect to the following addresses, but was blocked by firewall rules:
>
> - `electronjs.org`
>   - Triggering command: `node-gyp                                                                           ` (dns block)
>
> If you need me to access, download, or install something from one of these locations, you can either:
>
> - Configure [Actions setup steps](https://gh.io/copilot/actions-setup-steps) to set up my environment, which run before the firewall is enabled
> - Add the appropriate URLs or hosts to my [firewall allow list](https://gh.io/copilot/firewall-config)
>
> </details>

```

---

## 📁 Files Changed

src/vs/workbench/contrib/chat/browser/modelPicker/modelPickerActionItem.ts

---

## 🔧 Code Patches (Full Diffs)

@@ -98,7 +98,7 @@ export class ModelPickerActionItem extends ActionWidgetDropdownActionViewItem {
 		const actionWithLabel: IAction = {
 			...action,
 			label: currentModel.metadata.name,
-			tooltip: localize('chat.modelPicker.label', "Pick Model"),
+			tooltip: localize('chat.modelPicker.tooltip', "Select Language Model"),
 			run: () => { }
 		};
 
@@ -124,6 +124,15 @@ export class ModelPickerActionItem extends ActionWidgetDropdownActionViewItem {
 		return null;
 	}
 
+	protected override setAriaLabelAttributes(element: HTMLElement): void {
+		element.setAttribute('role', 'button');
+		element.setAttribute('aria-haspopup', 'true');
+		element.setAttribute('aria-expanded', 'false');
+		// Provide a more descriptive aria-label for screen readers
+		const descriptiveLabel = localize('chat.modelPicker.ariaLabel', "Select language model, currently {0}", this.currentModel.metadata.name);
+		element.ariaLabel = descriptiveLabel;
+	}
+
 	override render(container: HTMLElement): void {
 		super.render(container);
 		container.classList.add('chat-modelPicker-item');

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The tooltip text and aria-label behavior for the model picker are updated exactly as described to improve screen reader clarity.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The new aria label method adds descriptive accessible text using localization in a way that matches the accessibility-focused PR narrative.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotations agree that the accessibility fix directly implements the intended labeling improvements with no notable mismatch.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
