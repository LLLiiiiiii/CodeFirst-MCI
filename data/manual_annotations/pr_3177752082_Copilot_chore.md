# PR Annotation: 3177752082

## 📊 PR Metadata

- **PR ID:** 3177752082
- **PR Number:** #24853
- **Agent:** GitHub Copilot
- **Task Type:** Chore
- **GitHub URL:** https://github.com/Azure/azure-sdk-for-go/pull/24853

## 📈 Code Change Statistics

- **Files Changed:** 2
  - Source files: 0
  - Test files: 0
  - Doc files: 0
  - Config files: 2
- **Lines:** +28 / -16 (total churn: 44)
- **File types:** .json:2

---

## 📝 PR Title

```
Upgrade emitter and tsp version packages
```

## 📄 PR Description (Body)

```
This PR upgrades the TypeSpec emitter packages in `eng/emitter-package.json` to their latest versions as requested in the issue.

## Changes Made

- **@azure-tools/typespec-go**: `0.5.0` → `0.5.1`
- **@azure-tools/typespec-client-generator-core**: `0.57.1` → `0.57.2`

## Process Followed

1. Changed working directory to `eng` folder
2. Renamed `emitter-package.json` to `package.json`
3. Ran `ncu -u` to check and upgrade packages to latest versions
4. Verified all versions remain absolute (no `~` or `^` prefixes)
5. Renamed `package.json` back to `emitter-package.json`
6. Ran `tsp-client generate-lock-file` to update `emitter-package-lock.json`

All package versions are maintained as absolute versions without range specifiers, as required. The lock file has been regenerated to reflect the updated dependencies and their transitive dependencies.

Fixes #24780.

<!-- START COPILOT CODING AGENT TIPS -->
---

💬 Share your feedback on Copilot coding agent for the chance to win a $200 gift card! Click [here](https://survey.alchemer.com/s3/8343779/Copilot-Coding-agent) to start the survey.
```

---

## 📁 Files Changed

eng/emitter-package-lock.json|eng/emitter-package.json

---

## 🔧 Code Patches (Full Diffs)

@@ -5,14 +5,14 @@
   "packages": {
     "": {
       "dependencies": {
-        "@azure-tools/typespec-go": "0.5.0"
+        "@azure-tools/typespec-go": "0.5.1"
       },
       "devDependencies": {
         "@azure-tools/typespec-autorest": "0.57.0",
         "@azure-tools/typespec-azure-core": "0.57.0",
         "@azure-tools/typespec-azure-resource-manager": "0.57.0",
         "@azure-tools/typespec-azure-rulesets": "0.57.0",
-        "@azure-tools/typespec-client-generator-core": "0.57.1",
+        "@azure-tools/typespec-client-generator-core": "0.57.2",
         "@azure-tools/typespec-liftr-base": "0.8.0",
         "@typespec/compiler": "1.1.0",
         "@typespec/events": "0.71.0",
@@ -142,14 +142,14 @@
       }
     },
     "node_modules/@azure-tools/typespec-client-generator-core": {
-      "version": "0.57.1",
-      "resolved": "https://registry.npmjs.org/@azure-tools/typespec-client-generator-core/-/typespec-client-generator-core-0.57.1.tgz",
-      "integrity": "sha512-R91xwSVDQrAf7wk/u2aJDz/zthGjp+RpziVbFeg4+u4BdPP1+fY4WwXCb3wG4fF8GdlkvYZAE0q+HVPsu15gYg==",
+      "version": "0.57.2",
+      "resolved": "https://registry.npmjs.org/@azure-tools/typespec-client-generator-core/-/typespec-client-generator-core-0.57.2.tgz",
+      "integrity": "sha512-/HPdsWAO5aRolTf9pOa1ZFIDpKhi22oZmNj7ypHTjntSJh7bn3Q6tw9J/10n4eyvkUElLVqa691fODfeIZH/qA==",
       "license": "MIT",
       "dependencies": {
         "change-case": "~5.4.4",
         "pluralize": "^8.0.0",
-        "yaml": "~2.7.0"
+        "yaml": "~2.8.0"
       },
       "engines": {
         "node": ">=20.0.0"
@@ -168,9 +168,9 @@
       }
     },
     "node_modules/@azure-tools/typespec-go": {
-      "version": "0.5.0",
-      "resolved": "https://registry.npmjs.org/@azure-tools/typespec-go/-/typespec-go-0.5.0.tgz",
-      "integrity": "sha512-yLCfiUz+1tThzyAPESydKIapvu5evozn+JDwxrm2pQb+gjdybg5TJzh5hbI3V0bOYRzLXkAj0kCrK3rwzmb9EA==",
+      "version": "0.5.1",
+      "resolved": "https://registry.npmjs.org/@azure-tools/typespec-go/-/typespec-go-0.5.1.tgz",
+      "integrity": "sha512-S+OyzW0wn7HnlserIO9Vn/rBs13c909X6covrLxPJLAI+f+I3rvubWLZJZK+UNNmkxkrcusFtolIv4dmJov0kg==",
       "license": "MIT",
       "dependencies": {
         "@azure-tools/codegen": "^2.10.0",
@@ -181,7 +181,7 @@
         "node": ">=20.0.0"
       },
       "peerDependencies": {
-        "@azure-tools/typespec-client-generator-core": "0.57.1",
+        "@azure-tools/typespec-client-generator-core": "^0.57.2",
         "@typespec/compiler": "^1.1.0",
         "@typespec/http": "^1.1.0"
       }
@@ -610,6 +610,18 @@
         "node": ">=20.0.0"
       }
     },
+    "node_modules/@typespec/compiler/node_modules/yaml": {
+      "version": "2.7.1",
+      "resolved": "https://registry.npmjs.org/yaml/-/yaml-2.7.1.tgz",
+      "integrity": "sha512-10ULxpnOCQXxJvBgxsn9ptjq6uviG/htZKk9veJGhlqn3w/DxQ631zFF+nlQXLwmImeS5amR2dl2U8sg6U9jsQ==",
+      "license": "ISC",
+      "bin": {
+        "yaml": "bin.mjs"
+      },
+      "engines": {
+        "node": ">= 14"
+      }
+    },
     "node_modules/@typespec/events": {
       "version": "0.71.0",
       "resolved": "https://registry.npmjs.org/@typespec/events/-/events-0.71.0.tgz",
@@ -1594,15 +1606,15 @@
       }
     },
     "node_modules/yaml": {
-      "version": "2.7.1",
-      "resolved": "https://registry.npmjs.org/yaml/-/yaml-2.7.1.tgz",
-      "integrity": "sha512-10ULxpnOCQXxJvBgxsn9ptjq6uviG/htZKk9veJGhlqn3w/DxQ631zFF+nlQXLwmImeS5amR2dl2U8sg6U9jsQ==",
+      "version": "2.8.0",
+      "resolved": "https://registry.npmjs.org/yaml/-/yaml-2.8.0.tgz",
+      "integrity": "sha512-4lLa/EcQCB0cJkyts+FpIRx5G/llPxfP6VQU5KByHEhLxY3IJCH0f0Hy1MHI8sClTvsIb8qwRJ6R/ZdlDJ/leQ==",
       "license": "ISC",
       "bin": {
         "yaml": "bin.mjs"
       },
       "engines": {
-        "node": ">= 14"
+        "node": ">= 14.6"
       }
     },
     "node_modules/yargs": {
---FILE---
@@ -1,14 +1,14 @@
 {
   "main": "dist/src/index.js",
   "dependencies": {
-    "@azure-tools/typespec-go": "0.5.0"
+    "@azure-tools/typespec-go": "0.5.1"
   },
   "devDependencies": {
     "@azure-tools/typespec-autorest": "0.57.0",
     "@azure-tools/typespec-azure-core": "0.57.0",
     "@azure-tools/typespec-azure-resource-manager": "0.57.0",
     "@azure-tools/typespec-azure-rulesets": "0.57.0",
-    "@azure-tools/typespec-client-generator-core": "0.57.1",
+    "@azure-tools/typespec-client-generator-core": "0.57.2",
     "@azure-tools/typespec-liftr-base": "0.8.0",
     "@typespec/compiler": "1.1.0",
     "@typespec/events": "0.71.0",

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR description of upgrading TypeSpec emitter packages and regenerating the lockfile closely matches the dependency and lockfile changes.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Code diffs only bump the specified packages and related YAML dependency versions as described, with no unexpected edits.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both views agree that the PR message precisely reflects the dependency and lockfile updates.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
