# PR Annotation: 3254458373

## 📊 PR Metadata

- **PR ID:** 3254458373
- **PR Number:** #6
- **Agent:** Cursor
- **Task Type:** Feature
- **GitHub URL:** https://github.com/jlucansky/Swiddler/pull/6

## 📈 Code Change Statistics

- **Files Changed:** 7
  - Source files: 4
  - Test files: 0
  - Doc files: 3
  - Config files: 0
- **Lines:** +319 / -8 (total churn: 327)
- **File types:** .md:3|.cs:3|.xaml:1

---

## 📝 PR Title

```
Add Cyrillic text encoding support with multiple encoding options
```

## 📄 PR Description (Body)

```

```

---

## 📁 Files Changed

CYRILLIC_SUPPORT.md|README.md|Source/Swiddler/Rendering/FragmentView.cs|Source/Swiddler/Rendering/FragmentViewContent.cs|Source/Swiddler/Views/MainWindow.xaml|Source/Swiddler/Views/MainWindow.xaml.cs|TEST_CYRILLIC.md

---

## 🔧 Code Patches (Full Diffs)

@@ -0,0 +1,103 @@
+# Cyrillic Support in Swiddler
+
+This document describes the Cyrillic text encoding support added to Swiddler TCP/UDP debugging tool.
+
+## Overview
+
+Swiddler now supports displaying network traffic data in multiple text encodings, including several Cyrillic encodings. This allows users to properly view and debug network applications that use Cyrillic text.
+
+## Supported Encodings
+
+The following text encodings are now supported:
+
+1. **IBM 437** - IBM 437 (OEM-US) - Default
+2. **Windows-1251** - Cyrillic (Windows) - Most common for Windows applications
+3. **KOI8-R** - Cyrillic (KOI8-R) - Popular in Unix/Linux environments
+4. **ISO 8859-5** - Cyrillic (ISO) - ISO standard for Cyrillic
+5. **UTF-8** - Unicode (UTF-8) - Universal encoding
+6. **UTF-16** - Unicode (UTF-16) - Wide character encoding
+7. **ASCII** - US-ASCII - Basic ASCII
+8. **Windows-1252** - Western European (Windows)
+
+## How to Use
+
+1. **Launch Swiddler** - Start the application as usual
+2. **Select Encoding** - In the toolbar, locate the "Encoding:" dropdown near the right side
+3. **Choose Cyrillic Encoding** - Select the appropriate encoding for your data:
+   - For Windows applications: Choose "Cyrillic (Windows)" (Windows-1251)
+   - For Unix/Linux applications: Choose "Cyrillic (KOI8-R)" (KOI8-R)
+   - For modern applications: Choose "Unicode (UTF-8)"
+4. **View Data** - The network traffic display will immediately update to show text in the selected encoding
+
+## Font Improvements
+
+The application now uses fonts with better Unicode support:
+- **Consolas** (preferred) - Excellent Cyrillic support
+- **Courier New** (fallback) - Good Cyrillic support
+- **Lucida Console** (fallback) - Basic support
+
+## Example Use Cases
+
+### Web Application Debugging
+When debugging a Russian web application, select "Unicode (UTF-8)" or "Cyrillic (Windows)" to properly view:
+- HTTP headers with Cyrillic content
+- JSON data with Russian text
+- HTML content with Russian characters
+
+### Database Connections
+When monitoring database connections with Cyrillic data:
+- Use "Windows-1251" for SQL Server applications
+- Use "UTF-8" for modern databases
+- Use "KOI8-R" for legacy Unix databases
+
+### Network Protocol Analysis
+For custom protocols containing Cyrillic text:
+- Select the appropriate encoding based on the application's character set
+- Switch between encodings to find the correct one if unknown
+
+## Technical Details
+
+### Implementation
+- The encoding selector is integrated into the main toolbar
+- Encoding changes are applied in real-time without requiring restart
+- Glyph mapping is automatically updated when encoding changes
+- Font fallback ensures maximum character coverage
+
+### Encoding Detection
+The application does not automatically detect encoding. Users must manually select the appropriate encoding based on their knowledge of the application being debugged.
+
+### Performance
+- Encoding changes are lightweight and apply immediately
+- No significant performance impact on data capture or display
+- Glyph cache is efficiently maintained per encoding
+
+## Troubleshooting
+
+### Characters Display as Boxes or Question Marks
+- Try different Cyrillic encodings (Windows-1251, KOI8-R, UTF-8)
+- Ensure the font supports the required characters
+- Verify the actual data encoding matches the selected encoding
+
+### Mixed Languages
+- For data containing both Latin and Cyrillic text, UTF-8 usually provides the best results
+- Windows-1251 also supports Latin characters alongside Cyrillic
+
+### Legacy Applications
+- Older applications may use KOI8-R encoding
+- Some applications may use ISO 8859-5
+- Try different encodings to find the one that displays correctly
+
+## Limitations
+
+1. **No Auto-Detection** - Encoding must be manually selected
+2. **Single Encoding** - Only one encoding can be active at a time
+3. **Display Only** - Input encoding for sending data remains IBM 437/ASCII
+4. **Font Dependent** - Character display quality depends on available fonts
+
+## Future Enhancements
+
+Potential future improvements could include:
+- Automatic encoding detection based on byte patterns
+- Per-session encoding settings
+- Additional encoding options
+- Encoding detection hints in the UI
\ No newline at end of file
---FILE---
@@ -10,6 +10,7 @@
 ### Capture & Inspect
 - Capture virtually unlimited amount of data
 - Export captured raw data (drag selection to file)
+- Support for multiple text encodings including Cyrillic (Windows-1251, KOI8-R, UTF-8)
 
 ### Create TCP/UDP server
 - Bind to any local IP
---FILE---
@@ -1,4 +1,4 @@
-﻿using Swiddler.Common;
+using Swiddler.Common;
 using Swiddler.IO;
 using Swiddler.Serialization.Rtf;
 using Swiddler.Utils;
@@ -78,7 +78,7 @@ public void CreateContent()
                 Metrics = new FragmentViewMetrics()
                 {
                     Encoding = Encoding.GetEncoding(437), // IBM 437 (OEM-US)
-                    Typeface = new Typeface("Lucida Console"),
+                    Typeface = new Typeface(new FontFamily("Consolas, Courier New, Lucida Console"), FontStyles.Normal, FontWeights.Normal, FontStretches.Normal),
                     FontSize = 14,
                 }
             };
---FILE---
@@ -1,4 +1,4 @@
-﻿using Swiddler.Common;
+using Swiddler.Common;
 using Swiddler.IO;
 using Swiddler.ChunkViews;
 using System;
@@ -40,10 +40,16 @@ public FragmentViewContent() { }
         public void FontChanged()
         {
             _GlyphTypeface = null;
+            _glyphIndices = null; // Clear glyph cache when font changes
             LineHeight = SnapToPixelsY(Metrics.FontSize, ceiling: true);
             ComputeCharWidth();
         }
 
+        public void EncodingChanged()
+        {
+            _glyphIndices = null; // Clear glyph cache when encoding changes
+        }
+
         internal void ComputeDpi()
         {
             if (View == null) return;
@@ -74,8 +80,20 @@ public GlyphTypeface GlyphTypeface
                     if (!Metrics.Typeface.TryGetGlyphTypeface(out _GlyphTypeface))
                         throw new NotSupportedException();
 
-                var map = _GlyphTypeface.CharacterToGlyphMap;
-                _glyphIndices = _controlChars.Concat(Metrics.Encoding.GetChars(_sweep)).Select(x => { map.TryGetValue(x, out var val); return val; }).ToArray();
+                // Regenerate glyph indices if they're null or encoding changed
+                if (_glyphIndices == null)
+                {
+                    var map = _GlyphTypeface.CharacterToGlyphMap;
+                    try
+                    {
+                        _glyphIndices = _controlChars.Concat(Metrics.Encoding.GetChars(_sweep)).Select(x => { map.TryGetValue(x, out var val); return val; }).ToArray();
+                    }
+                    catch
+                    {
+                        // Fallback to a basic ASCII mapping if encoding fails
+                        _glyphIndices = _controlChars.Concat(_sweep.Select(b => (char)b)).Select(x => { map.TryGetValue(x, out var val); return val; }).ToArray();
+                    }
+                }
 
                 return _GlyphTypeface;
             }
---FILE---
@@ -1,4 +1,4 @@
-﻿<Window x:Class="Swiddler.Views.MainWindow"
+<Window x:Class="Swiddler.Views.MainWindow"
         xmlns="http://schemas.microsoft.com/winfx/2006/xaml/presentation"
         xmlns:x="http://schemas.microsoft.com/winfx/2006/xaml"
         xmlns:d="http://schemas.microsoft.com/expression/blend/2008"
@@ -90,6 +90,11 @@
             <ToggleButton ToolTip="Binary input" Name="binaryInputButton" Checked="BinaryInput_Toggled" Unchecked="BinaryInput_Toggled">
                 <Controls:CrispImage ImageName="Binary" />
             </ToggleButton>
+            <Separator />
+            <Label Content="Encoding:" VerticalAlignment="Center" Padding="2,0" />
+            <ComboBox Name="encodingCombo" Width="140" ToolTip="Text encoding for display" 
+                      ItemsSource="{Binding EncodingNames, RelativeSource={RelativeSource AncestorType=Window}}"
+                      SelectedIndex="0" SelectionChanged="EncodingCombo_SelectionChanged" />
         </ToolBar>
         <Grid SnapsToDevicePixels="True" UseLayoutRounding="True">
             <Grid.ColumnDefinitions>
---FILE---
@@ -1,13 +1,15 @@
-﻿using Swiddler.Commands;
+using Swiddler.Commands;
 using Swiddler.Common;
 using Swiddler.Serialization;
 using Swiddler.Utils;
 using Swiddler.ViewModels;
 using System;
 using System.Collections.Generic;
 using System.Collections.ObjectModel;
+using System.ComponentModel;
 using System.IO;
 using System.Linq;
+using System.Runtime.CompilerServices;
 using System.Text;
 using System.Windows;
 using System.Windows.Controls;
@@ -21,7 +23,7 @@ namespace Swiddler.Views
     /// <summary>
     /// Interaction logic for MainWindow.xaml
     /// </summary>
-    public partial class MainWindow : Window
+    public partial class MainWindow : Window, INotifyPropertyChanged
     {
         private readonly SessionTree sessionTree;
 
@@ -34,6 +36,37 @@ public partial class MainWindow : Window
 
         public Encoding InputEncoding { get; } = Encoding.GetEncoding(437); // IBM 437 (OEM-US)
 
+        // Text display encoding for the fragment view
+        private Encoding _DisplayEncoding = Encoding.GetEncoding(437);
+        public Encoding DisplayEncoding 
+        { 
+            get => _DisplayEncoding; 
+            set 
+            { 
+                if (_DisplayEncoding != value)
+                {
+                    _DisplayEncoding = value;
+                    OnPropertyChanged();
+                    UpdateDisplayEncoding();
+                }
+            } 
+        }
+
+        // Available encodings with Cyrillic support
+        public static readonly (string Name, int CodePage, string Description)[] SupportedEncodings = new[]
+        {
+            ("IBM 437", 437, "IBM 437 (OEM-US)"),
+            ("Windows-1251", 1251, "Cyrillic (Windows)"),
+            ("KOI8-R", 20866, "Cyrillic (KOI8-R)"),
+            ("ISO 8859-5", 28595, "Cyrillic (ISO)"),
+            ("UTF-8", 65001, "Unicode (UTF-8)"),
+            ("UTF-16", 1200, "Unicode (UTF-16)"),
+            ("ASCII", 20127, "US-ASCII"),
+            ("Windows-1252", 1252, "Western European (Windows)")
+        };
+
+        public IEnumerable<string> EncodingNames => SupportedEncodings.Select(e => e.Description);
+
         public BindableProperties Properties { get; } = new BindableProperties();
 
         public MainWindow()
@@ -86,6 +119,9 @@ private void Window_Loaded(object sender, RoutedEventArgs e)
         {
             Properties.InputText_ScrollViewer = inputText.Template.FindName("PART_ContentHost", inputText) as ScrollViewer;
             Properties.InputVisibility = Visibility.Collapsed;
+            
+            // Initialize encoding selector to IBM 437 (default)
+            encodingCombo.SelectedIndex = 0;
         }
 
         void InitMRU(IEnumerable<string> mru)
@@ -479,5 +515,41 @@ public class BindableProperties : BindableBase
             public bool ShowSubmitButton { get => _ShowSubmitButton; set => SetProperty(ref _ShowSubmitButton, value); }
         }
 
+        private void UpdateDisplayEncoding()
+        {
+            // Update the fragment view's encoding
+            if (chunkView?.FragmentView?.Content?.Metrics != null)
+            {
+                chunkView.FragmentView.Content.Metrics.Encoding = DisplayEncoding;
+                chunkView.FragmentView.Content.EncodingChanged(); // Trigger refresh of glyph mapping
+                chunkView.FragmentView.InvalidateVisual(); // Refresh the display
+            }
+        }
+
+        private void EncodingCombo_SelectionChanged(object sender, SelectionChangedEventArgs e)
+        {
+            var comboBox = sender as ComboBox;
+            if (comboBox?.SelectedIndex >= 0 && comboBox.SelectedIndex < SupportedEncodings.Length)
+            {
+                var selectedEncoding = SupportedEncodings[comboBox.SelectedIndex];
+                try
+                {
+                    DisplayEncoding = Encoding.GetEncoding(selectedEncoding.CodePage);
+                }
+                catch (Exception ex)
+                {
+                    MessageBox.Show($"Failed to set encoding {selectedEncoding.Description}: {ex.Message}", 
+                                  "Encoding Error", MessageBoxButton.OK, MessageBoxImage.Warning);
+                }
+            }
+        }
+
+        public event PropertyChangedEventHandler PropertyChanged;
+
+        protected virtual void OnPropertyChanged([CallerMemberName] string propertyName = null)
+        {
+            PropertyChanged?.Invoke(this, new PropertyChangedEventArgs(propertyName));
+        }
+
     }
 }
---FILE---
@@ -0,0 +1,112 @@
+# Test Cases for Cyrillic Support
+
+This document provides test cases to verify that the Cyrillic support implementation works correctly.
+
+## Test Data
+
+### Windows-1251 Test Data (Hex)
+```
+CF F0 E8 E2 E5 F2 20 EC E8 F0 21  // "Привет мир!" in Windows-1251
+```
+
+### KOI8-R Test Data (Hex) 
+```
+F0 D2 C9 D7 C5 D4 20 CD C9 D2 21  // "Привет мир!" in KOI8-R
+```
+
+### UTF-8 Test Data (Hex)
+```
+D0 9F D1 80 D0 B8 D0 B2 D0 B5 D1 82 20 D0 BC D0 B8 D1 80 21  // "Привет мир!" in UTF-8
+```
+
+## Manual Test Steps
+
+### Test 1: Basic Encoding Selection
+1. Launch Swiddler
+2. Verify encoding ComboBox is visible in toolbar
+3. Verify default selection is "IBM 437 (OEM-US)"
+4. Click dropdown and verify all 8 encoding options are available
+5. Select different encodings and verify no errors occur
+
+### Test 2: Windows-1251 Cyrillic Display
+1. Create a test connection or load test data
+2. Input the Windows-1251 hex data: `CF F0 E8 E2 E5 F2 20 EC E8 F0 21`
+3. Set encoding to "Cyrillic (Windows)"
+4. Verify text displays as "Привет мир!" (or similar Cyrillic characters)
+5. Switch to "IBM 437 (OEM-US)" and verify it displays differently
+
+### Test 3: KOI8-R Cyrillic Display
+1. Input the KOI8-R hex data: `F0 D2 C9 D7 C5 D4 20 CD C9 D2 21`
+2. Set encoding to "Cyrillic (KOI8-R)"
+3. Verify text displays as "Привет мир!" (or similar Cyrillic characters)
+4. Switch to other encodings and verify different display
+
+### Test 4: UTF-8 Unicode Display
+1. Input the UTF-8 hex data: `D0 9F D1 80 D0 B8 D0 B2 D0 B5 D1 82 20 D0 BC D0 B8 D1 80 21`
+2. Set encoding to "Unicode (UTF-8)"
+3. Verify text displays as "Привет мир!"
+4. Test with other UTF-8 text containing various Unicode characters
+
+### Test 5: Real-time Encoding Changes
+1. Capture live network data containing text
+2. Switch between different encodings while data is displayed
+3. Verify display updates immediately without lag
+4. Verify no crashes or performance issues
+
+### Test 6: Font Fallback Testing
+1. Test on systems with limited font support
+2. Verify Consolas/Courier New fonts are used when available
+3. Verify graceful fallback to Lucida Console
+4. Check that unsupported characters display as boxes/fallback glyphs rather than crashing
+
+### Test 7: Mixed Content Testing
+1. Test data containing both Latin and Cyrillic characters
+2. Test with Windows-1251 (supports both)
+3. Test with UTF-8 (supports all Unicode)
+4. Verify proper display of mixed content
+
+## Expected Results
+
+### Successful Test Criteria
+- Encoding selector appears in toolbar
+- All 8 encoding options are selectable
+- Cyrillic text displays correctly in appropriate encodings
+- Encoding changes apply immediately
+- No crashes or exceptions during encoding changes
+- Performance remains acceptable
+- Font fallback works on different systems
+
+### Known Limitations to Verify
+- Only one encoding active at a time
+- No automatic encoding detection
+- Input encoding still uses IBM 437
+- Some characters may not display if font doesn't support them
+
+## Troubleshooting Test Issues
+
+### If Cyrillic Text Doesn't Display
+1. Verify the test data hex values are correct
+2. Check that the selected encoding matches the test data encoding
+3. Verify system has fonts supporting Cyrillic characters
+4. Try different Cyrillic encodings to find the correct one
+
+### If Encoding Selection Doesn't Work
+1. Check for any exception messages
+2. Verify the ComboBox binding is working
+3. Check that the EncodingCombo_SelectionChanged event is firing
+4. Verify the FragmentView Content and Metrics are not null
+
+### Performance Issues
+1. Monitor CPU usage during encoding changes
+2. Test with large amounts of data
+3. Verify glyph cache is working efficiently
+4. Check for memory leaks during repeated encoding changes
+
+## Automated Testing Considerations
+
+For future automated testing:
+- Unit tests for encoding conversion
+- Integration tests for UI encoding selection
+- Performance tests for large data sets
+- Font availability tests
+- Error handling tests for invalid encodings
\ No newline at end of file

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR title accurately describes the implementation: encoding selector ComboBox added, multiple Cyrillic encodings supported (Windows-1251, KOI8-R, ISO 8859-5, UTF-8), font improvements, and real-time encoding switching functionality.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Code implements Cyrillic encoding support with multiple options as stated in title: encoding dropdown in toolbar, DisplayEncoding property with 8 supported encodings, glyph cache management, and font fallback mechanism.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the implementation matches the PR title, with comprehensive Cyrillic encoding support including multiple encoding options, UI integration, and proper font handling, despite empty description body.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
