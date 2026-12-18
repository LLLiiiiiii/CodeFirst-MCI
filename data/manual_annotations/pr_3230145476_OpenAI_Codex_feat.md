# PR Annotation: 3230145476

## 📊 PR Metadata

- **PR ID:** 3230145476
- **PR Number:** #326
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/wieslawsoltes/Svg.Skia/pull/326

## 📈 Code Change Statistics

- **Files Changed:** 7
  - Source files: 7
  - Test files: 0
  - Doc files: 0
  - Config files: 0
- **Lines:** +78 / -0 (total churn: 78)
- **File types:** .cs:7

---

## 📝 PR Title

```
Add text path conversion
```

## 📄 PR Description (Body)

```
## Summary
- expose `GetTextPath` on `ISvgAssetLoader`
- implement text path generation for Skia loader
- stub method for Avalonia and generator asset loaders
- convert SkiaSharp paths back into shim paths
- store generated path in `TextDrawable`

## Testing
- `dotnet test ./tests/ShimSkiaSharp.UnitTests/ShimSkiaSharp.UnitTests.csproj -v minimal`

------
https://chatgpt.com/codex/tasks/task_e_687577fa9a3c83218d49d50d69d5fc87
```

---

## 📁 Files Changed

src/Svg.Controls.Avalonia/AvaloniaSvgAssetLoader.cs|src/Svg.Model/Drawables/Elements/TextDrawable.cs|src/Svg.Model/ISvgAssetLoader.cs|src/Svg.Skia/SkiaModel.cs|src/Svg.Skia/SkiaSvgAssetLoader.cs|src/Svg.SourceGenerator.Skia/SkiaGeneratorSvgAssetLoader.cs|samples/svgc/ImageSharpAssetLoader.cs

---

## 🔧 Code Patches (Full Diffs)

@@ -173,4 +173,10 @@ public float MeasureText(string? text, SKPaint paint, ref SKRect bounds)
         bounds = new SKRect(0, -ascent, width, descent);
         return width;
     }
+
+    /// <inheritdoc />
+    public SKPath? GetTextPath(string? text, SKPaint paint, float x, float y)
+    {
+        return null;
+    }
 }
---FILE---
@@ -18,6 +18,8 @@ public sealed class TextDrawable : DrawableBase
 
     public SKRect OwnerBounds { get; set; }
 
+    public SKPath? Path { get; private set; }
+
     private TextDrawable(ISvgAssetLoader assetLoader, HashSet<Uri>? references)
         : base(assetLoader, references)
     {
@@ -87,6 +89,7 @@ private void Initialize()
         var width = AssetLoader.MeasureText(text, paint, ref bounds);
 
         GeometryBounds = new SKRect(x, y + metricsAscent, x + width, y + metricsDescent);
+        Path = AssetLoader.GetTextPath(text, paint, x, y);
         Transform = TransformsService.ToMatrix(Text.Transforms);
     }
 
---FILE---
@@ -14,4 +14,5 @@ public interface ISvgAssetLoader
     List<TypefaceSpan> FindTypefaces(string? text, SKPaint paintPreferredTypeface);
     SKFontMetrics GetFontMetrics(SKPaint paint);
     float MeasureText(string? text, SKPaint paint, ref SKRect bounds);
+    SKPath? GetTextPath(string? text, SKPaint paint, float x, float y);
 }
---FILE---
@@ -994,6 +994,15 @@ public SkiaSharp.SKPathFillType ToSKPathFillType(SKPathFillType pathFillType)
         };
     }
 
+    public SKPathFillType FromSKPathFillType(SkiaSharp.SKPathFillType pathFillType)
+    {
+        return pathFillType switch
+        {
+            SkiaSharp.SKPathFillType.EvenOdd => SKPathFillType.EvenOdd,
+            _ => SKPathFillType.Winding
+        };
+    }
+
     public SkiaSharp.SKPathArcSize ToSKPathArcSize(SKPathArcSize pathArcSize)
     {
         return pathArcSize switch
@@ -1130,6 +1139,42 @@ public SkiaSharp.SKPath ToSKPath(SKPath path)
         return skPath;
     }
 
+    public SKPath FromSKPath(SkiaSharp.SKPath skPath)
+    {
+        var path = new SKPath
+        {
+            FillType = FromSKPathFillType(skPath.FillType)
+        };
+
+        using var iter = skPath.CreateRawIterator();
+        var pts = new SkiaSharp.SKPoint[4];
+        while (true)
+        {
+            var verb = iter.Next(pts);
+            switch (verb)
+            {
+                case SkiaSharp.SKPathVerb.Move:
+                    path.Commands?.Add(new MoveToPathCommand(pts[0].X, pts[0].Y));
+                    break;
+                case SkiaSharp.SKPathVerb.Line:
+                    path.Commands?.Add(new LineToPathCommand(pts[1].X, pts[1].Y));
+                    break;
+                case SkiaSharp.SKPathVerb.Quad:
+                case SkiaSharp.SKPathVerb.Conic:
+                    path.Commands?.Add(new QuadToPathCommand(pts[1].X, pts[1].Y, pts[2].X, pts[2].Y));
+                    break;
+                case SkiaSharp.SKPathVerb.Cubic:
+                    path.Commands?.Add(new CubicToPathCommand(pts[1].X, pts[1].Y, pts[2].X, pts[2].Y, pts[3].X, pts[3].Y));
+                    break;
+                case SkiaSharp.SKPathVerb.Close:
+                    path.Commands?.Add(new ClosePathCommand());
+                    break;
+                case SkiaSharp.SKPathVerb.Done:
+                    return path;
+            }
+        }
+    }
+
     public SkiaSharp.SKPath? ToSKPath(ClipPath? clipPath)
     {
         if (clipPath?.Clips is null)
---FILE---
@@ -151,4 +151,17 @@ public float MeasureText(string? text, ShimSkiaSharp.SKPaint paint, ref ShimSkia
         bounds = new ShimSkiaSharp.SKRect(skBounds.Left, skBounds.Top, skBounds.Right, skBounds.Bottom);
         return width;
     }
+
+    /// <inheritdoc />
+    public ShimSkiaSharp.SKPath? GetTextPath(string? text, ShimSkiaSharp.SKPaint paint, float x, float y)
+    {
+        using var skPaint = _skiaModel.ToSKPaint(paint);
+        if (skPaint is null || text is null)
+        {
+            return null;
+        }
+
+        using var skPath = skPaint.GetTextPath(text, x, y);
+        return _skiaModel.FromSKPath(skPath);
+    }
 }
---FILE---
@@ -57,4 +57,9 @@ public float MeasureText(string? text, ShimSkiaSharp.SKPaint paint, ref ShimSkia
         bounds = new ShimSkiaSharp.SKRect(0, -size * 0.8f, width, size * 0.2f);
         return width;
     }
+
+    public ShimSkiaSharp.SKPath? GetTextPath(string? text, ShimSkiaSharp.SKPaint paint, float x, float y)
+    {
+        return null;
+    }
 }
---FILE---
@@ -56,4 +56,9 @@ public float MeasureText(string? text, ShimSkiaSharp.SKPaint paint, ref ShimSkia
         bounds = new ShimSkiaSharp.SKRect(0, -size * 0.8f, width, size * 0.2f);
         return width;
     }
+
+    public ShimSkiaSharp.SKPath? GetTextPath(string? text, ShimSkiaSharp.SKPaint paint, float x, float y)
+    {
+        return null;
+    }
 }

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The implementation exposes GetTextPath on the asset loader, wires it into TextDrawable, and converts Skia paths back to shim paths exactly as the PR summary describes.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** All touched files support text path generation and storage without introducing unrelated behavior beyond what the PR message outlines.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotations agree the code changes are tightly scoped to text path conversion and fully match the stated intent.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
