# PR Annotation: 3167530295

## 📊 PR Metadata

- **PR ID:** 3167530295
- **PR Number:** #28
- **Agent:** OpenAI Codex
- **Task Type:** Documentation
- **GitHub URL:** https://github.com/cuckoo-network/cuckoo/pull/28

## 📈 Code Change Statistics

- **Files Changed:** 3
  - Source files: 0
  - Test files: 0
  - Doc files: 3
  - Config files: 0
- **Lines:** +80 / -0 (total churn: 80)
- **File types:** .md:3

---

## 📝 PR Title

```
Improve documentation
```

## 📄 PR Description (Body)

```
## Summary
- expand root README with requirements and usage instructions
- document running the website and node
- add prerequisites and translation steps to the website README
- add a README for the Go node

## Testing
- `go test ./...` *(fails: Get "https://proxy.golang.org/...": Forbidden)*

------
https://chatgpt.com/codex/tasks/task_e_684e44e4f2dc832c920b3629c4aad0b5
```

---

## 📁 Files Changed

README.md|packages/home/README.md|packages/node/README.md

---

## 🔧 Code Patches (Full Diffs)

@@ -35,3 +35,31 @@ cp packages/node/.env.example packages/node/.env
 ```
 
 The node reads configuration from this `.env` file.
+
+## Requirements
+
+- **Node.js** `>=18` and **Yarn** `1.x` for the website in `packages/home`
+- **Go** `>=1.22` for the node in `packages/node`
+
+## Running the node
+
+```sh
+cd packages/node
+go run .
+```
+
+Run tests with:
+
+```sh
+go test ./...
+```
+
+## Running the website
+
+```sh
+cd packages/home
+yarn
+yarn start
+```
+
+Build the static site with `yarn build` and deploy it using `yarn deploy`.
---FILE---
@@ -2,6 +2,13 @@
 
 This website is built using [Docusaurus](https://docusaurus.io/), a modern static website generator.
 
+### Requirements
+
+- Node.js `>=18`
+- Yarn `1.x`
+  
+Translations rely on Google Gemini. Set `GEMINI_API_KEY` in your environment when using the translation script.
+
 ### Installation
 
 ```
@@ -24,6 +31,8 @@ $ yarn build
 
 This command generates static content into the `build` directory and can be served using any static contents hosting service.
 
+Run `yarn generate` after building to refresh blog snippets used on the homepage.
+
 ### Deployment
 
 Using SSH:
@@ -39,3 +48,11 @@ $ GIT_USER=<Your GitHub username> yarn deploy
 ```
 
 If you are using GitHub pages for hosting, this command is a convenient way to build the website and push to the `gh-pages` branch.
+
+### Translations
+
+Translate the interface using the included script. Example:
+
+```sh
+GEMINI_API_KEY=... yarn translate i18n/es/code.json es
+```
---FILE---
@@ -0,0 +1,35 @@
+# Cuckoo Node
+
+This Go service powers the Cuckoo AI network. It exposes a JSON-RPC API and interacts with the coordinator node.
+
+## Requirements
+
+- Go 1.22 or later
+
+## Setup
+
+Copy the example environment file and adjust values before running:
+
+```sh
+cp .env.example .env
+```
+
+## Development
+
+Run the node locally:
+
+```sh
+go run .
+```
+
+### Build
+
+```sh
+go build -tags netgo -ldflags '-s -w' -o app
+```
+
+### Testing
+
+```sh
+go test ./...
+```

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Description lists exactly the new docs for requirements, running node/website, and Go node README that match the diffs.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Documentation changes fully implement the summarized additions for requirements, commands, and node README without extra scope.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both views agree the title and summary precisely reflect the added documentation content.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
