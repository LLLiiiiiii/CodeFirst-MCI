# PR Annotation: 3199588219

## 📊 PR Metadata

- **PR ID:** 3199588219
- **PR Number:** #293
- **Agent:** Cursor
- **Task Type:** Bug Fix
- **GitHub URL:** https://github.com/agentmark-ai/agentmark/pull/293

## 📈 Code Change Statistics

- **Files Changed:** 3
  - Source files: 2
  - Test files: 0
  - Doc files: 1
  - Config files: 0
- **Lines:** +10 / -3 (total churn: 13)
- **File types:** .ts:2|.md:1

---

## 📝 PR Title

```
Fix imports for AI provider initialization
```

## 📄 PR Description (Body)

```
## Description



Resolves ollama community provider init.



Fixes # [issue](https://github.com/agentmark-ai/agentmark/issues/292)



## Type of Change



- [ ] Bug fix

- [ ] New feature

- [ ] Documentation update

- [ ] Other (please specify)



## How Has This Been Tested?



Please describe the tests that you ran to verify your changes.



## Checklist:



- [ ] I have updated the documentation accordingly.

- [ ] I have added tests to cover my changes.

- [ ] All new and existing tests passed.


```

---

## 📁 Files Changed

packages/cli/src/utils/examples/templates/app-index.ts|packages/cli/src/utils/examples/templates/package-setup.ts|.changeset/lazy-moons-call.md

---

## 🔧 Code Patches (Full Diffs)

@@ -7,7 +7,7 @@ import {
   VercelAIModelRegistry,
   createAgentMarkClient,
 } from "@agentmark/vercel-ai-v4-adapter";
-import { ${modelProvider} } from "@ai-sdk/${modelProvider}";
+import { ${modelProvider} } from "${modelProvider === 'ollama' ? 'ollama-ai-provider' : `@ai-sdk/${modelProvider}`}";
 import AgentMarkTypes from "./agentmark.types";
 
 const modelRegistry = new VercelAIModelRegistry();
@@ -99,7 +99,7 @@ import {
   VercelAIModelRegistry,
   createAgentMarkClient
 } from "@agentmark/vercel-ai-v4-adapter";
-import { ${modelProvider} } from "@ai-sdk/${modelProvider}";
+import { ${modelProvider} } from "${modelProvider === 'ollama' ? 'ollama-ai-provider' : `@ai-sdk/${modelProvider}`}";
 import AgentMarkTypes from "./agentmark.types";
 
 const modelRegistry = new VercelAIModelRegistry();
---FILE---
@@ -40,7 +40,9 @@ export const installDependencies = (
     });
 
     // Install the common packages
-    let installCmd = `npm install dotenv @agentmark/agentmark-core @agentmark/vercel-ai-v4-adapter @ai-sdk/${modelProvider} ai`;
+    // Use different package names for different providers
+    const providerPackage = modelProvider === "ollama" ? "ollama-ai-provider" : `@ai-sdk/${modelProvider}`;
+    let installCmd = `npm install dotenv @agentmark/agentmark-core @agentmark/vercel-ai-v4-adapter ${providerPackage} ai`;
 
     // Add the Cloud specific packages
     if (target === "cloud") {
---FILE---
@@ -0,0 +1,5 @@
+---
+"@agentmark/cli": patch
+---
+
+Fix: ollama init w/ community provider

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Code changes directly address the stated issue by fixing import paths for ollama provider initialization using conditional logic to select the correct package.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Import statements and package installation logic correctly handle the ollama provider special case, resolving the initialization issue mentioned in the description.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the fix correctly addresses the ollama provider import issue.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
