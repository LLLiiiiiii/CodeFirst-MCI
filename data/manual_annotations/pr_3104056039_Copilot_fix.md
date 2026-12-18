# PR Annotation: 3104056039

## 📊 PR Metadata

- **PR ID:** 3104056039
- **PR Number:** #2218
- **Agent:** GitHub Copilot
- **Task Type:** Bug Fix
- **GitHub URL:** https://github.com/microsoft/perfview/pull/2218

## 📈 Code Change Statistics

- **Files Changed:** 1
  - Source files: 1
  - Test files: 0
  - Doc files: 0
  - Config files: 0
- **Lines:** +1 / -0 (total churn: 1)
- **File types:** .xaml:1

---

## 📝 PR Title

```
Fix TreeView auto-expansion when opening trace files
```

## 📄 PR Description (Body)

```
When a user double-clicks on a trace file in the main window, PerfView should automatically expand the first level of options for that trace file. However, the TreeView was not auto-expanding because the `IsExpanded` property binding was missing from the TreeView's ItemContainerStyle.

## Root Cause
The data model (`PerfViewTreeItem`) correctly sets `IsExpanded = true` when files are opened (in `PerfViewData.cs` lines 535 and 10689), but the TreeView's ItemContainerStyle in `MainWindow.xaml` was missing the binding to connect this property to the UI:

```xml
<TreeView.ItemContainerStyle>
    <Style TargetType="TreeViewItem">
        <Setter Property="AutomationProperties.Name" Value="{Binding Name}" />
        <!-- Missing: IsExpanded binding -->
    </Style>
</TreeView.ItemContainerStyle>
```

## Solution
Added the missing `IsExpanded` property binding to the TreeView's ItemContainerStyle:

```xml
<TreeView.ItemContainerStyle>
    <Style TargetType="TreeViewItem">
        <Setter Property="AutomationProperties.Name" Value="{Binding Name}" />
        <Setter Property="IsExpanded" Value="{Binding IsExpanded}" />
    </Style>
</TreeView.ItemContainerStyle>
```

This connects the data model's `IsExpanded` property to the TreeViewItem's `IsExpanded` property, enabling automatic expansion when trace files are opened.

## Change Impact
- **Minimal**: Only 1 line added, 0 lines removed
- **Non-breaking**: No existing functionality is affected
- **Standard pattern**: Uses standard WPF property binding approach

Fixes #2217.

---

💡 You can make Copilot smarter by setting up custom instructions, customizing its development environment and configuring Model Context Protocol (MCP) servers. Learn more [Copilot coding agent tips](https://gh.io/copilot-coding-agent-tips) in the docs.
```

---

## 📁 Files Changed

src/PerfView/MainWindow.xaml

---

## 🔧 Code Patches (Full Diffs)

@@ -198,6 +198,7 @@
                     <TreeView.ItemContainerStyle>
                         <Style TargetType="TreeViewItem">
                             <Setter Property="AutomationProperties.Name" Value="{Binding Name}" />
+                            <Setter Property="IsExpanded" Value="{Binding IsExpanded}" />
                         </Style>
                     </TreeView.ItemContainerStyle>
                     <TreeView.ItemTemplate>

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Description accurately explains the root cause (missing IsExpanded binding) and the code patch adds exactly the described fix.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR description matches the code change - adds the missing IsExpanded property binding as described.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the description precisely matches the code implementation.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
