# PR Annotation: 3229934750

## 📊 PR Metadata

- **PR ID:** 3229934750
- **PR Number:** #1792
- **Agent:** Cursor
- **Task Type:** Feature
- **GitHub URL:** https://github.com/callstack/react-native-testing-library/pull/1792

## 📈 Code Change Statistics

- **Files Changed:** 5
  - Source files: 3
  - Test files: 0
  - Doc files: 0
  - Config files: 2
- **Lines:** +15 / -43 (total churn: 58)
- **File types:** .gz:1|.json:1|.ts:1|.tsx:1|.lock:1

---

## 📝 PR Title

```
Update rspress theme callstack to latest
```

## 📄 PR Description (Body)

```
### Summary

Updates the rspress website to use the `@callstack/rspress-theme` package. This involves adding the theme dependency, configuring `rspress.config.ts` to use it, and removing the no-longer-needed custom theme override.

### Test plan

1.  Navigate to the `website` directory.
2.  Run `yarn install` to install new dependencies.
3.  Run `yarn dev` to start the development server.
4.  Open the local development server in your browser and verify that the new Callstack theme is applied correctly.
```

---

## 📁 Files Changed

website/.yarn/install-state.gz|website/package.json|website/rspress.config.ts|website/theme/index.tsx|website/yarn.lock

---

## 🔧 Code Patches (Full Diffs)

@@ -8,6 +8,7 @@
     "preview": "rspress preview"
   },
   "dependencies": {
+    "@callstack/rspress-theme": "^0.1.3",
     "rsbuild-plugin-open-graph": "^1.0.0",
     "rspress": "1.20.1",
     "rspress-plugin-font-open-sans": "^1.0.0",
---FILE---
@@ -3,6 +3,7 @@ import { defineConfig } from 'rspress/config';
 import { pluginFontOpenSans } from 'rspress-plugin-font-open-sans';
 import vercelAnalytics from 'rspress-plugin-vercel-analytics';
 import { pluginOpenGraph } from 'rsbuild-plugin-open-graph';
+import callstackTheme from '@callstack/rspress-theme';
 
 export default defineConfig({
   root: 'docs',
@@ -27,6 +28,7 @@ export default defineConfig({
   search: {
     versioned: true,
   },
+  theme: callstackTheme,
   themeConfig: {
     enableContentAnimation: true,
     enableScrollToTop: true,
---FILE---
@@ -1,43 +0,0 @@
-import Theme, {
-  Link,
-  PrevNextPage,
-  getCustomMDXComponent,
-} from 'rspress/theme';
-
-const Layout = () => <Theme.Layout />;
-
-export default {
-  ...Theme,
-  Layout,
-};
-
-const { code: Code, pre: Pre } = getCustomMDXComponent();
-
-/* expose internal CodeBlock component */
-export const CodeBlock = ({ children, language, title }) => {
-  return (
-    <Pre>
-      <Code
-        className={`language-${language}`}
-        meta={title ? `title="${title}"` : undefined}
-      >
-        {children}
-      </Code>
-    </Pre>
-  );
-};
-
-const CustomLink = (props) => (
-  <Link {...props} className={props.className + ' rspress-link'} />
-);
-
-/* omit rendering for edge cases */
-const CustomPrevNextPage = (props) => {
-  if (!props.text) return null;
-  return <PrevNextPage {...props} />;
-};
-
-export { CustomLink as Link };
-export { CustomPrevNextPage as PrevNextPage };
-
-export * from 'rspress/theme';
---FILE---
@@ -14,6 +14,17 @@ __metadata:
   languageName: node
   linkType: hard
 
+"@callstack/rspress-theme@npm:^0.1.3":
+  version: 0.1.3
+  resolution: "@callstack/rspress-theme@npm:0.1.3"
+  peerDependencies:
+    react: ^19.0.0
+  bin:
+    rspress-theme: cli.cjs
+  checksum: 10c0/9a726c51294635a674a8a22727f196646271c208237aca1f9292ef327eea2699fb93db4a8a4e1e58029b45e4fa130e86faa562dc9ed17b19ec36874179afa03c
+  languageName: node
+  linkType: hard
+
 "@isaacs/cliui@npm:^8.0.2":
   version: 8.0.2
   resolution: "@isaacs/cliui@npm:8.0.2"
@@ -5042,6 +5053,7 @@ __metadata:
   version: 0.0.0-use.local
   resolution: "website@workspace:."
   dependencies:
+    "@callstack/rspress-theme": "npm:^0.1.3"
     "@types/node": "npm:^18"
     "@types/react": "npm:^18.2.64"
     rsbuild-plugin-open-graph: "npm:^1.0.0"

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The changes update the docs site to use the new Callstack rspress theme and remove the custom override exactly as the PR title and description state.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Only the theme dependency, configuration, and lockfile are touched to switch to the official Callstack theme, with no unrelated behavior changes.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotations agree this is a narrowly scoped theme upgrade fully consistent with the PR message.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
