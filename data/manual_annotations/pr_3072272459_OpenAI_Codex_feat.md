# PR Annotation: 3072272459

## 📊 PR Metadata

- **PR ID:** 3072272459
- **PR Number:** #185
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/CitizensFoundation/your-priorities-app/pull/185

## 📈 Code Change Statistics

- **Files Changed:** 4
  - Source files: 3
  - Test files: 0
  - Doc files: 0
  - Config files: 1
- **Lines:** +141 / -16 (total churn: 157)
- **File types:** .ts:3|.json:1

---

## 📝 PR Title

```
Add theme background color override support
```

## 📄 PR Description (Body)

```
## Summary
- allow body/background overrides in theme configuration
- support new background color fields in theme manager
- expose new color fields in theme editor UI
- add English translations for new labels

## Testing
- `npm run lint`
- `npm run test:dev` *(fails: Did not find any tests to run)*
```

---

## 📁 Files Changed

webApps/client/locales/en/translation.json|webApps/client/src/types.d.ts|webApps/client/src/yp-app/YpThemeManager.ts|webApps/client/src/yp-theme/yp-theme-selector.ts

---

## 🔧 Code Patches (Full Diffs)

@@ -206,6 +206,11 @@
   "exampleFontStyles": "Example font styles",
   "fontImports": "Font imports (one URL per line)",
   "fontStyles": "Font styles",
+  "Background Overrides": "Background overrides",
+  "Body Background Light": "Body background (light mode)",
+  "Body Background Dark": "Body background (dark mode)",
+  "All Background Light": "All background (light mode)",
+  "All Background Dark": "All background (dark mode)",
   "firstAnswer": "First answer",
   "secondAnswer": "Second answer",
   "hereIsTheQuestion": "Here is the question",
---FILE---
@@ -58,6 +58,10 @@ interface YpThemeConfiguration {
   iconPrompt?: string;
   fontStyles?: string;
   fontImports?: string;
+  bodyBackgroundColorLight?: string;
+  bodyBackgroundColorDark?: string;
+  allBackgroundColorLight?: string;
+  allBackgroundColorDark?: string;
 }
 
 interface YpCollectionConfiguration {
---FILE---
@@ -27,6 +27,10 @@ export class YpThemeManager {
   themeNeutralColor: string | undefined;
   themeNeutralVariantColor: string | undefined;
   themeVariant: MaterialDynamicVariants | undefined;
+  bodyBackgroundColorLight: string | undefined;
+  bodyBackgroundColorDark: string | undefined;
+  allBackgroundColorLight: string | undefined;
+  allBackgroundColorDark: string | undefined;
   useLowestContainerSurface = false;
   hasStaticTheme = false;
 
@@ -553,21 +557,25 @@ export class YpThemeManager {
   }
 
   updateLiveFromConfiguration(theme: YpThemeConfiguration) {
-    if (theme) {
-      if (theme.oneDynamicColor) {
-        this.themeColor = theme.oneDynamicColor;
-        this.themeScheme = theme.oneColorScheme!;
-      } else {
-        this.themeColor = undefined;
-        this.themePrimaryColor = theme.primaryColor;
-        this.themeSecondaryColor = theme.secondaryColor;
-        this.themeTertiaryColor = theme.tertiaryColor;
-        this.themeNeutralColor = theme.neutralColor;
-        this.themeNeutralVariantColor = theme.neutralVariantColor;
-        this.themeVariant = "fidelity"; //TODO: Look into those how those work, theme.variant || "fidelity";
+      if (theme) {
+        if (theme.oneDynamicColor) {
+          this.themeColor = theme.oneDynamicColor;
+          this.themeScheme = theme.oneColorScheme!;
+        } else {
+          this.themeColor = undefined;
+          this.themePrimaryColor = theme.primaryColor;
+          this.themeSecondaryColor = theme.secondaryColor;
+          this.themeTertiaryColor = theme.tertiaryColor;
+          this.themeNeutralColor = theme.neutralColor;
+          this.themeNeutralVariantColor = theme.neutralVariantColor;
+          this.themeVariant = "fidelity"; //TODO: Look into those how those work, theme.variant || "fidelity";
+        }
+        this.bodyBackgroundColorLight = theme.bodyBackgroundColorLight;
+        this.bodyBackgroundColorDark = theme.bodyBackgroundColorDark;
+        this.allBackgroundColorLight = theme.allBackgroundColorLight;
+        this.allBackgroundColorDark = theme.allBackgroundColorDark;
+        this.themeChanged();
       }
-      this.themeChanged();
-    }
   }
 
   themeChanged(target: HTMLElement | undefined = undefined) {
@@ -578,6 +586,30 @@ export class YpThemeManager {
         ? window.matchMedia("(prefers-color-scheme: dark)").matches
         : this.themeDarkMode;
 
+    if (isDark) {
+      if (this.bodyBackgroundColorDark) {
+        document.body.style.backgroundColor = this.getHexColor(
+          this.bodyBackgroundColorDark
+        );
+      } else {
+        document.body.style.backgroundColor = "";
+      }
+      if (this.allBackgroundColorDark) {
+        this.applyBackgroundOverride(themeCss, this.allBackgroundColorDark);
+      }
+    } else {
+      if (this.bodyBackgroundColorLight) {
+        document.body.style.backgroundColor = this.getHexColor(
+          this.bodyBackgroundColorLight
+        );
+      } else {
+        document.body.style.backgroundColor = "";
+      }
+      if (this.allBackgroundColorLight) {
+        this.applyBackgroundOverride(themeCss, this.allBackgroundColorLight);
+      }
+    }
+
     if (false && this.isAppleDevice) {
       const theme = themeFromSourceColor(
         argbFromHex(this.themeColor || "#000000"),
@@ -798,6 +830,24 @@ export class YpThemeManager {
     return `#${red}${green}${blue}`;
   }
 
+  applyBackgroundOverride(themeCss: any, color: string) {
+    const hex = this.getHexColor(color);
+    const keys = [
+      "background",
+      "surface",
+      "surface-dim",
+      "surface-bright",
+      "surface-container-lowest",
+      "surface-container-low",
+      "surface-container",
+      "surface-container-high",
+      "surface-container-highest",
+    ];
+    keys.forEach((k) => {
+      themeCss[k] = hex;
+    });
+  }
+
   getHexColor(color: string | undefined): string {
     if (color) {
       // Replace all # with nothing
---FILE---
@@ -42,6 +42,18 @@ export class YpThemeSelector extends YpBaseElement {
   @property({ type: String })
   fontImports: string | undefined;
 
+  @property({ type: String })
+  bodyBackgroundColorLight: string | undefined;
+
+  @property({ type: String })
+  bodyBackgroundColorDark: string | undefined;
+
+  @property({ type: String })
+  allBackgroundColorLight: string | undefined;
+
+  @property({ type: String })
+  allBackgroundColorDark: string | undefined;
+
   @property({ type: String })
   selectedThemeScheme: string = "tonal";
 
@@ -172,6 +184,15 @@ export class YpThemeSelector extends YpBaseElement {
       this.useLowestContainerSurface =
         this.themeConfiguration.useLowestContainerSurface || false;
 
+      this.bodyBackgroundColorLight =
+        this.themeConfiguration.bodyBackgroundColorLight;
+      this.bodyBackgroundColorDark =
+        this.themeConfiguration.bodyBackgroundColorDark;
+      this.allBackgroundColorLight =
+        this.themeConfiguration.allBackgroundColorLight;
+      this.allBackgroundColorDark =
+        this.themeConfiguration.allBackgroundColorDark;
+
       this.fontStyles = this.themeConfiguration.fontStyles;
       this.fontImports = this.themeConfiguration.fontImports;
     }
@@ -211,6 +232,10 @@ export class YpThemeSelector extends YpBaseElement {
       "useLowestContainerSurface",
       "fontStyles",
       "fontImports",
+      "bodyBackgroundColorLight",
+      "bodyBackgroundColorDark",
+      "allBackgroundColorLight",
+      "allBackgroundColorDark",
     ].forEach((prop) => {
       if (changedProperties.has(prop)) {
         shouldUpdateConfiguration = true;
@@ -236,6 +261,10 @@ export class YpThemeSelector extends YpBaseElement {
         useLowestContainerSurface: this.useLowestContainerSurface,
         fontStyles: this.fontStyles,
         fontImports: this.fontImports,
+        bodyBackgroundColorLight: this.bodyBackgroundColorLight,
+        bodyBackgroundColorDark: this.bodyBackgroundColorDark,
+        allBackgroundColorLight: this.allBackgroundColorLight,
+        allBackgroundColorDark: this.allBackgroundColorDark,
       };
 
       if (this.themeConfiguration.oneDynamicColor) {
@@ -497,10 +526,47 @@ export class YpThemeSelector extends YpBaseElement {
     --md-sys-typescale-headline-font: "Roboto";
     --md-sys-typescale-title-font: "Roboto";
   }
-</code>
-${this.t("exampleFontStyles")}:
+  </code>
+  ${this.t("exampleFontStyles")}:
             </pre>
           </div>
+          <div class="customColors">
+            <div class="colorTypeTitle">
+              ${this.t("Background Overrides")}
+            </div>
+            <yp-theme-color-input
+              class="mainInput"
+              .label="${this.t("Body Background Light")}"
+              .color="${this.bodyBackgroundColorLight}"
+              @input="${(e: any) => {
+                this.bodyBackgroundColorLight = e.detail.color;
+              }}"
+            ></yp-theme-color-input>
+            <yp-theme-color-input
+              class="mainInput"
+              .label="${this.t("Body Background Dark")}"
+              .color="${this.bodyBackgroundColorDark}"
+              @input="${(e: any) => {
+                this.bodyBackgroundColorDark = e.detail.color;
+              }}"
+            ></yp-theme-color-input>
+            <yp-theme-color-input
+              class="mainInput"
+              .label="${this.t("All Background Light")}"
+              .color="${this.allBackgroundColorLight}"
+              @input="${(e: any) => {
+                this.allBackgroundColorLight = e.detail.color;
+              }}"
+            ></yp-theme-color-input>
+            <yp-theme-color-input
+              class="mainInput"
+              .label="${this.t("All Background Dark")}"
+              .color="${this.allBackgroundColorDark}"
+              @input="${(e: any) => {
+                this.allBackgroundColorDark = e.detail.color;
+              }}"
+            ></yp-theme-color-input>
+          </div>
         </div>
         <div class="layout vertical">
           <div class="layout horizontal center-center">

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR description accurately captures all four implementation aspects: configuration interface updates, theme manager support, UI exposure, and translation additions, with code changes matching each claim.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Code implements exactly what the description states across all layers: type definitions, manager logic, UI components, and translations are all present and functional.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR is aligned with high confidence; the description comprehensively matches the implementation across configuration, manager, UI, and translation layers.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
