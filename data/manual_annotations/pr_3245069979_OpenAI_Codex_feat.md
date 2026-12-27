# PR Annotation: 3245069979

## 📊 PR Metadata

- **PR ID:** 3245069979
- **PR Number:** #709
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/wieslawsoltes/Dock/pull/709

## 📈 Code Change Statistics

- **Files Changed:** 9
  - Source files: 5
  - Test files: 2
  - Doc files: 2
  - Config files: 0
- **Lines:** +54 / -8 (total churn: 62)
- **File types:** .cs:5|.md:2|.axaml:2

---

## 📝 PR Title

```
Add TitleBar tab layout
```

## 📄 PR Description (Body)

```
## Summary
- add `TitleBar` enum value for document tabs
- map `TitleBar` to horizontal orientation and top dock
- hide tab strip in `DocumentControl` when using `TitleBar`
- show tab strip in document dock title bar
- document new layout option
- test converter and property behaviour

## Testing
- `dotnet test`

------
https://chatgpt.com/codex/tasks/task_e_687b49b9b2388321ba01055207da5578
```

---

## 📁 Files Changed

docs/dock-enums.md|docs/dock-reference.md|src/Dock.Avalonia/Controls/DocumentControl.axaml|src/Dock.Avalonia/Controls/DocumentDockControl.axaml|src/Dock.Avalonia/Converters/DocumentTabDockConverter.cs|src/Dock.Avalonia/Converters/DocumentTabOrientationConverter.cs|src/Dock.Model/Core/DocumentTabLayout.cs|tests/Dock.Avalonia.HeadlessTests/ConvertersTests.cs|tests/Dock.Avalonia.HeadlessTests/DocumentDockPropertiesTests.cs

---

## 🔧 Code Patches (Full Diffs)

@@ -66,6 +66,7 @@ Controls where document tabs are placed around a document dock. Setting this aff
 | `Top` | Tabs are shown above the document content. |
 | `Left` | Tabs are arranged vertically to the left. |
 | `Right` | Tabs are arranged vertically to the right. |
+| `TitleBar` | Tabs appear horizontally inside the title bar. |
 
 ## GripMode
 
---FILE---
@@ -45,7 +45,7 @@ from a saved state.
 
 ## Document dock options
 
-`IDocumentDock` exposes two key properties for controlling its tab strip. `EnableWindowDrag` allows the entire window to be dragged via the tab area. `TabsLayout` chooses where the tabs appear using the `DocumentTabLayout` enum.
+`IDocumentDock` exposes two key properties for controlling its tab strip. `EnableWindowDrag` allows the entire window to be dragged via the tab area. `TabsLayout` chooses where the tabs appear using the `DocumentTabLayout` enum, including a `TitleBar` option that places the tabs horizontally in the window chrome.
 
 The factory provides helper methods `SetDocumentDockTabsLayoutLeft`, `SetDocumentDockTabsLayoutTop` and `SetDocumentDockTabsLayoutRight` to change the layout at runtime.
 
---FILE---
@@ -75,11 +75,19 @@
       <Setter Property="Height" Value="NaN" />
     </Style>
     
-    <Style Selector="^[TabsLayout=Right]/template/ Grid#PART_Grid">
-      <Setter Property="DockPanel.Dock" Value="Right" />
-      <Setter Property="Width" Value="2" />
-      <Setter Property="Height" Value="NaN" />
-    </Style>
+  <Style Selector="^[TabsLayout=Right]/template/ Grid#PART_Grid">
+    <Setter Property="DockPanel.Dock" Value="Right" />
+    <Setter Property="Width" Value="2" />
+    <Setter Property="Height" Value="NaN" />
+  </Style>
+
+  <Style Selector="^[TabsLayout=TitleBar]/template/ Grid#PART_Grid">
+    <Setter Property="IsVisible" Value="False" />
+  </Style>
+
+  <Style Selector="^[TabsLayout=TitleBar]/template/ DocumentTabStrip#PART_TabStrip">
+    <Setter Property="IsVisible" Value="False" />
+  </Style>
 
     <Style Selector="^/template/ Grid#PART_Grid">
       <Setter Property="Background" Value="{DynamicResource DockThemeBorderLowBrush}" />
---FILE---
@@ -15,11 +15,29 @@
     <Setter Property="Template">
       <ControlTemplate>
         <DockableControl TrackingMode="Visible">
-          <DocumentControl IsActive="{Binding IsActive}" />
+          <DockPanel>
+            <DocumentTabStrip x:Name="PART_TitleStrip"
+                               ItemsSource="{Binding VisibleDockables}"
+                               SelectedItem="{Binding ActiveDockable, Mode=TwoWay}"
+                               CanCreateItem="{Binding CanCreateDocument}"
+                               IsActive="{Binding IsActive}"
+                               Orientation="Horizontal"
+                               DockPanel.Dock="Top"
+                               IsVisible="False" />
+            <DocumentControl x:Name="PART_Document" IsActive="{Binding IsActive}" TabsLayout="{Binding TabsLayout}" />
+          </DockPanel>
         </DockableControl>
       </ControlTemplate>
     </Setter>
 
+    <Style Selector="^[TabsLayout=TitleBar]/template/ DocumentTabStrip#PART_TitleStrip">
+      <Setter Property="IsVisible" Value="True" />
+    </Style>
+
+    <Style Selector="^[TabsLayout=TitleBar]/template/ DocumentControl#PART_Document">
+      <Setter Property="TabsLayout" Value="TitleBar" />
+    </Style>
+
   </ControlTheme>
 
 </ResourceDictionary>
---FILE---
@@ -28,6 +28,7 @@ public object Convert(object? value, Type targetType, object? parameter, Culture
             DocumentTabLayout.Left => AC.Dock.Left,
             DocumentTabLayout.Right => AC.Dock.Right,
             DocumentTabLayout.Top => AC.Dock.Top,
+            DocumentTabLayout.TitleBar => AC.Dock.Top,
             _ => AvaloniaProperty.UnsetValue
         };
     }
---FILE---
@@ -26,6 +26,7 @@ public object Convert(object? value, Type targetType, object? parameter, Culture
             DocumentTabLayout.Left => global::Avalonia.Layout.Orientation.Vertical,
             DocumentTabLayout.Right => global::Avalonia.Layout.Orientation.Vertical,
             DocumentTabLayout.Top => global::Avalonia.Layout.Orientation.Horizontal,
+            DocumentTabLayout.TitleBar => global::Avalonia.Layout.Orientation.Horizontal,
             _ => AvaloniaProperty.UnsetValue
         };
     }
---FILE---
@@ -16,5 +16,9 @@ public enum DocumentTabLayout
     /// <summary>
     /// Tabs placed on the right.
     /// </summary>
-    Right
+    Right,
+    /// <summary>
+    /// Tabs placed inside the title bar.
+    /// </summary>
+    TitleBar
 }
---FILE---
@@ -54,11 +54,13 @@ public void DocumentTabOrientationConverter_Converts()
         var resultLeft = DocumentTabOrientationConverter.Instance.Convert(DocumentTabLayout.Left, typeof(LayoutOrientation), null, CultureInfo.InvariantCulture);
         var resultRight = DocumentTabOrientationConverter.Instance.Convert(DocumentTabLayout.Right, typeof(LayoutOrientation), null, CultureInfo.InvariantCulture);
         var resultTop = DocumentTabOrientationConverter.Instance.Convert(DocumentTabLayout.Top, typeof(LayoutOrientation), null, CultureInfo.InvariantCulture);
+        var resultTitle = DocumentTabOrientationConverter.Instance.Convert(DocumentTabLayout.TitleBar, typeof(LayoutOrientation), null, CultureInfo.InvariantCulture);
         var resultInvalid = DocumentTabOrientationConverter.Instance.Convert((DocumentTabLayout)123, typeof(LayoutOrientation), null, CultureInfo.InvariantCulture);
 
         Assert.Equal(LayoutOrientation.Vertical, resultLeft);
         Assert.Equal(LayoutOrientation.Vertical, resultRight);
         Assert.Equal(LayoutOrientation.Horizontal, resultTop);
+        Assert.Equal(LayoutOrientation.Horizontal, resultTitle);
         Assert.Equal(AvaloniaProperty.UnsetValue, resultInvalid);
     }
 
@@ -68,11 +70,13 @@ public void DocumentTabDockConverter_Converts()
         var resultLeft = DocumentTabDockConverter.Instance.Convert(DocumentTabLayout.Left, typeof(AC.Dock), null, CultureInfo.InvariantCulture);
         var resultRight = DocumentTabDockConverter.Instance.Convert(DocumentTabLayout.Right, typeof(AC.Dock), null, CultureInfo.InvariantCulture);
         var resultTop = DocumentTabDockConverter.Instance.Convert(DocumentTabLayout.Top, typeof(AC.Dock), null, CultureInfo.InvariantCulture);
+        var resultTitle = DocumentTabDockConverter.Instance.Convert(DocumentTabLayout.TitleBar, typeof(AC.Dock), null, CultureInfo.InvariantCulture);
         var resultInvalid = DocumentTabDockConverter.Instance.Convert((DocumentTabLayout)123, typeof(AC.Dock), null, CultureInfo.InvariantCulture);
 
         Assert.Equal(AC.Dock.Left, resultLeft);
         Assert.Equal(AC.Dock.Right, resultRight);
         Assert.Equal(AC.Dock.Top, resultTop);
+        Assert.Equal(AC.Dock.Top, resultTitle);
         Assert.Equal(AvaloniaProperty.UnsetValue, resultInvalid);
     }
 
---FILE---
@@ -52,4 +52,13 @@ public void SetDocumentDockTabsLayoutTop_Changes_TabsLayout()
 
         Assert.Equal(DocumentTabLayout.Top, dock.TabsLayout);
     }
+
+    [AvaloniaFact]
+    public void Set_TabsLayout_TitleBar()
+    {
+        var dock = new DocumentDock();
+        dock.TabsLayout = DocumentTabLayout.TitleBar;
+
+        Assert.Equal(DocumentTabLayout.TitleBar, dock.TabsLayout);
+    }
 }

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The PR description states adding TitleBar enum value, mapping to horizontal/top dock, hiding tab strip in DocumentControl, showing it in title bar, documenting, and testing, which matches all code changes including enum addition, converter mappings, visibility logic, documentation updates, and test cases.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Code implements all described features: TitleBar enum value, converter mappings to horizontal orientation and top dock, conditional tab strip visibility in both controls, documentation updates, and comprehensive test coverage for converters and properties.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the implementation fully delivers the described TitleBar tab layout feature with proper enum support, converter mappings, UI visibility logic, documentation, and tests.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
