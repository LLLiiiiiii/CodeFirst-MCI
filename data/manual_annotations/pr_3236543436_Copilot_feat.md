# PR Annotation: 3236543436

## 📊 PR Metadata

- **PR ID:** 3236543436
- **PR Number:** #11350
- **Agent:** GitHub Copilot
- **Task Type:** Feature
- **GitHub URL:** https://github.com/taiga-family/taiga-ui/pull/11350

## 📈 Code Change Statistics

- **Files Changed:** 2
  - Source files: 1
  - Test files: 0
  - Doc files: 0
  - Config files: 1
- **Lines:** +45 / -37 (total churn: 82)
- **File types:** .json:1|.ts:1

---

## 📝 PR Title

```
[WIP] 🚀 - `Preview` supports configuration of initial zoom coefficient
```

## 📄 PR Description (Body)

```
- [x] Analyze current Preview component implementation and identify the issue
- [x] Understand the problem: hardcoded INITIAL_SCALE_COEF limits initial zoom to minimum zoom
- [ ] Add initialZoom input property to TuiPreviewComponent  
- [ ] Modify refresh method to use custom initial zoom when provided
- [ ] Ensure initial zoom respects minZoom constraint (clamp to minZoom if below)
- [ ] Test the changes with existing functionality
- [ ] Verify zoom controls work properly with custom initial zoom
- [ ] Update any relevant tests if needed

The goal is to allow users to configure the initial zoom coefficient for Preview component while maintaining backward compatibility. Currently, the preview always opens with zoom set to the minimum possible zoom based on 80% height scaling. The enhancement will allow opening content with higher initial zoom (e.g., 69%) while keeping the same minimum zoom constraint (e.g., 55%).

Fixes #11132.

<!-- START COPILOT CODING AGENT TIPS -->
---

💡 You can make Copilot smarter by setting up custom instructions, customizing its development environment and configuring Model Context Protocol (MCP) servers. Learn more [Copilot coding agent tips](https://gh.io/copilot-coding-agent-tips) in the docs.
```

---

## 📁 Files Changed

package-lock.json|projects/kit/components/preview/preview.component.ts

---

## 🔧 Code Patches (Full Diffs)

@@ -39532,8 +39532,8 @@
                 "@angular/common": ">=16.0.0",
                 "@angular/core": ">=16.0.0",
                 "@ng-web-apis/common": "^4.12.0",
-                "@taiga-ui/cdk": "^4.44.0",
-                "@taiga-ui/core": "^4.44.0",
+                "@taiga-ui/cdk": "^4.45.0",
+                "@taiga-ui/core": "^4.45.0",
                 "@taiga-ui/polymorpheus": "^4.9.0",
                 "tslib": ">=2.8.1"
             }
@@ -39550,10 +39550,10 @@
                 "@maskito/core": "^3.10.0",
                 "@maskito/kit": "^3.10.0",
                 "@ng-web-apis/common": "^4.12.0",
-                "@taiga-ui/cdk": "^4.44.0",
-                "@taiga-ui/core": "^4.44.0",
-                "@taiga-ui/i18n": "^4.44.0",
-                "@taiga-ui/kit": "^4.44.0",
+                "@taiga-ui/cdk": "^4.45.0",
+                "@taiga-ui/core": "^4.45.0",
+                "@taiga-ui/i18n": "^4.45.0",
+                "@taiga-ui/kit": "^4.45.0",
                 "@taiga-ui/polymorpheus": "^4.9.0",
                 "rxjs": ">=7.0.0",
                 "tslib": ">=2.8.1"
@@ -39573,11 +39573,11 @@
                 "@angular/forms": ">=16.0.0",
                 "@angular/router": ">=16.0.0",
                 "@ng-web-apis/common": "^4.12.0",
-                "@taiga-ui/addon-mobile": "^4.44.0",
-                "@taiga-ui/cdk": "^4.44.0",
-                "@taiga-ui/core": "^4.44.0",
-                "@taiga-ui/kit": "^4.44.0",
-                "@taiga-ui/legacy": "^4.44.0",
+                "@taiga-ui/addon-mobile": "^4.45.0",
+                "@taiga-ui/cdk": "^4.45.0",
+                "@taiga-ui/core": "^4.45.0",
+                "@taiga-ui/kit": "^4.45.0",
+                "@taiga-ui/legacy": "^4.45.0",
                 "@taiga-ui/polymorpheus": "^4.9.0",
                 "markdown-it": "^14.1.0",
                 "ngx-highlightjs": "^10.0.0",
@@ -39593,10 +39593,10 @@
                 "@angular/common": ">=16.0.0",
                 "@angular/core": ">=16.0.0",
                 "@ng-web-apis/common": "^4.12.0",
-                "@taiga-ui/cdk": "^4.44.0",
-                "@taiga-ui/core": "^4.44.0",
-                "@taiga-ui/kit": "^4.44.0",
-                "@taiga-ui/layout": "^4.44.0",
+                "@taiga-ui/cdk": "^4.45.0",
+                "@taiga-ui/core": "^4.45.0",
+                "@taiga-ui/kit": "^4.45.0",
+                "@taiga-ui/layout": "^4.45.0",
                 "@taiga-ui/polymorpheus": "^4.9.0",
                 "rxjs": ">=7.0.0",
                 "tslib": ">=2.8.1"
@@ -39610,10 +39610,10 @@
                 "@angular/common": ">=16.0.0",
                 "@angular/core": ">=16.0.0",
                 "@ng-web-apis/intersection-observer": "^4.12.0",
-                "@taiga-ui/cdk": "^4.44.0",
-                "@taiga-ui/core": "^4.44.0",
-                "@taiga-ui/i18n": "^4.44.0",
-                "@taiga-ui/kit": "^4.44.0",
+                "@taiga-ui/cdk": "^4.45.0",
+                "@taiga-ui/core": "^4.45.0",
+                "@taiga-ui/i18n": "^4.45.0",
+                "@taiga-ui/kit": "^4.45.0",
                 "@taiga-ui/polymorpheus": "^4.9.0",
                 "rxjs": ">=7.0.0",
                 "tslib": ">=2.8.1"
@@ -39668,9 +39668,9 @@
                 "@angular/router": ">=16.0.0",
                 "@ng-web-apis/common": "^4.12.0",
                 "@ng-web-apis/mutation-observer": "^4.12.0",
-                "@taiga-ui/cdk": "^4.44.0",
+                "@taiga-ui/cdk": "^4.45.0",
                 "@taiga-ui/event-plugins": "^4.6.0",
-                "@taiga-ui/i18n": "^4.44.0",
+                "@taiga-ui/i18n": "^4.45.0",
                 "@taiga-ui/polymorpheus": "^4.9.0",
                 "rxjs": ">=7.0.0",
                 "tslib": ">=2.8.1"
@@ -39860,10 +39860,10 @@
             "peerDependencies": {
                 "@angular/common": ">=16.0.0",
                 "@angular/core": ">=16.0.0",
-                "@taiga-ui/addon-commerce": "^4.44.0",
-                "@taiga-ui/cdk": "^4.44.0",
-                "@taiga-ui/core": "^4.44.0",
-                "@taiga-ui/kit": "^4.44.0",
+                "@taiga-ui/addon-commerce": "^4.45.0",
+                "@taiga-ui/cdk": "^4.45.0",
+                "@taiga-ui/core": "^4.45.0",
+                "@taiga-ui/kit": "^4.45.0",
                 "@taiga-ui/polymorpheus": "^4.9.0",
                 "rxjs": ">=7.0.0",
                 "tslib": ">=2.8.1"
@@ -39921,9 +39921,9 @@
                 "@ng-web-apis/intersection-observer": "^4.12.0",
                 "@ng-web-apis/mutation-observer": "^4.12.0",
                 "@ng-web-apis/resize-observer": "^4.12.0",
-                "@taiga-ui/cdk": "^4.44.0",
-                "@taiga-ui/core": "^4.44.0",
-                "@taiga-ui/i18n": "^4.44.0",
+                "@taiga-ui/cdk": "^4.45.0",
+                "@taiga-ui/core": "^4.45.0",
+                "@taiga-ui/i18n": "^4.45.0",
                 "@taiga-ui/polymorpheus": "^4.9.0",
                 "rxjs": ">=7.0.0",
                 "tslib": ">=2.8.1"
@@ -39936,9 +39936,9 @@
             "peerDependencies": {
                 "@angular/common": ">=16.0.0",
                 "@angular/core": ">=16.0.0",
-                "@taiga-ui/cdk": "^4.44.0",
-                "@taiga-ui/core": "^4.44.0",
-                "@taiga-ui/kit": "^4.44.0",
+                "@taiga-ui/cdk": "^4.45.0",
+                "@taiga-ui/core": "^4.45.0",
+                "@taiga-ui/kit": "^4.45.0",
                 "@taiga-ui/polymorpheus": "^4.9.0",
                 "rxjs": ">=7.0.0",
                 "tslib": ">=2.8.1"
@@ -39957,8 +39957,8 @@
             "name": "@taiga-ui/styles",
             "version": "4.45.0",
             "peerDependencies": {
-                "@taiga-ui/cdk": "^4.44.0",
-                "@taiga-ui/core": "^4.44.0",
+                "@taiga-ui/cdk": "^4.45.0",
+                "@taiga-ui/core": "^4.45.0",
                 "tslib": ">=2.8.1"
             }
         },
@@ -39970,7 +39970,7 @@
                 "@taiga-ui/cdk": "^4.45.0"
             },
             "peerDependencies": {
-                "@taiga-ui/cdk": "^4.44.0",
+                "@taiga-ui/cdk": "^4.45.0",
                 "tslib": ">=2.8.1"
             }
         },
@@ -39984,7 +39984,7 @@
                 "ts-jest": "29.4.0"
             },
             "peerDependencies": {
-                "@taiga-ui/cdk": "^4.44.0",
+                "@taiga-ui/cdk": "^4.45.0",
                 "resize-observer-polyfill": ">=1.5.1",
                 "tslib": ">=2.8.1"
             }
---FILE---
@@ -92,6 +92,9 @@ export class TuiPreviewComponent {
     @Input()
     public rotatable = false;
 
+    @Input()
+    public initialZoom?: number;
+
     protected rotate(): void {
         this.rotation$.next(this.rotation$.value - ROTATION_ANGLE);
     }
@@ -174,7 +177,11 @@ export class TuiPreviewComponent {
             this.el.clientHeight,
             this.el.clientWidth,
         );
-        this.zoom$.next(this.minZoom);
+        // Use initialZoom if provided, but ensure it's not below minZoom
+        const initialZoom = this.initialZoom 
+            ? Math.max(this.initialZoom, this.minZoom)
+            : this.minZoom;
+        this.zoom$.next(tuiClamp(initialZoom, this.minZoom, 2));
         this.coordinates$.next(EMPTY_COORDINATES);
         this.rotation$.next(0);
     }
---FILE---
@@ -178,9 +178,10 @@ export class TuiPreviewComponent {
             this.el.clientWidth,
         );
         // Use initialZoom if provided, but ensure it's not below minZoom
-        const initialZoom = this.initialZoom 
+        const initialZoom = this.initialZoom
             ? Math.max(this.initialZoom, this.minZoom)
             : this.minZoom;
+
         this.zoom$.next(tuiClamp(initialZoom, this.minZoom, 2));
         this.coordinates$.next(EMPTY_COORDINATES);
         this.rotation$.next(0);

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** The PR description accurately describes the core feature implementation (adding initialZoom property and modifying refresh method), but omits the extensive package-lock.json dependency version updates from 4.44.0 to 4.45.0 that constitute a significant portion of the changes.

---

### Annotator 2

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** The functional code changes perfectly match the PR description's stated goals, but the package-lock.json updates are substantial changes not mentioned in the description, which is a common oversight when dependency updates occur alongside feature work.

---

### Consensus (after discussion)

**Consensus Label:** partial

**Consensus Notes:** Both annotators agree the core feature implementation aligns with the PR description, but the unmentioned package-lock.json dependency updates represent a partial mismatch between described and actual changes.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
