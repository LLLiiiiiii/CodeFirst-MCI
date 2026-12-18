# PR Annotation: 2882576893

## 📊 PR Metadata

- **PR ID:** 2882576893
- **PR Number:** #158
- **Agent:** Claude Code
- **Task Type:** Documentation
- **GitHub URL:** https://github.com/modelcontextprotocol/inspector/pull/158

## 📈 Code Change Statistics

- **Files Changed:** 1
  - Source files: 0
  - Test files: 0
  - Doc files: 1
  - Config files: 0
- **Lines:** +33 / -0 (total churn: 33)
- **File types:** .md:1

---

## 📝 PR Title

```
docs: add CLAUDE.md for development guidance
```

## 📄 PR Description (Body)

```
Created a CLAUDE.md file containing build commands, code style guidelines, and project organization information for future development work.



🤖 Generated with [Claude Code](https://docs.anthropic.com/s/claude-code)

Co-Authored-By: Claude <noreply@anthropic.com>



<!-- Provide a brief summary of your changes -->



## Motivation and Context



This adds a CLAUDE.md file to help [Claude Code](https://docs.anthropic.com/en/docs/agents-and-tools/claude-code/overview) understand the project's build commands, code style guidelines, and organization. It helps maintain consistency across contributions and makes onboarding easier.



## How Has This Been Tested?

<!-- Have you tested this in a real application? Which scenarios were tested? -->



Confirmed `claude` picks it up



## Breaking Changes

<!-- Will users need to update their code or configurations? -->



None



## Types of changes

<!-- What types of changes does your code introduce? Put an `x` in all the boxes that apply: -->

- [ ] Bug fix (non-breaking change which fixes an issue)

- [ ] New feature (non-breaking change which adds functionality)

- [ ] Breaking change (fix or feature that would cause existing functionality to change)

- [x] Documentation update



## Checklist

<!-- Go over all the following points, and put an `x` in all the boxes that apply. -->

- [x] I have read the [MCP Documentation](https://modelcontextprotocol.io)

- [x] My code follows the repository's style guidelines

- [x] New and existing tests pass locally

- [x] I have added appropriate error handling

- [x] I have added or updated documentation as needed
```

---

## 📁 Files Changed

CLAUDE.md

---

## 🔧 Code Patches (Full Diffs)

@@ -0,0 +1,33 @@
+# MCP Inspector Development Guide
+
+## Build Commands
+
+- Build all: `npm run build`
+- Build client: `npm run build-client`
+- Build server: `npm run build-server`
+- Development mode: `npm run dev` (use `npm run dev:windows` on Windows)
+- Format code: `npm run prettier-fix`
+- Client lint: `cd client && npm run lint`
+
+## Code Style Guidelines
+
+- Use TypeScript with proper type annotations
+- Follow React functional component patterns with hooks
+- Use ES modules (import/export) not CommonJS
+- Use Prettier for formatting (auto-formatted on commit)
+- Follow existing naming conventions:
+  - camelCase for variables and functions
+  - PascalCase for component names and types
+  - kebab-case for file names
+- Use async/await for asynchronous operations
+- Implement proper error handling with try/catch blocks
+- Use Tailwind CSS for styling in the client
+- Keep components small and focused on a single responsibility
+
+## Project Organization
+
+The project is organized as a monorepo with workspaces:
+
+- `client/`: React frontend with Vite, TypeScript and Tailwind
+- `server/`: Express backend with TypeScript
+- `bin/`: CLI scripts

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The PR description accurately states that CLAUDE.md was created with build commands, code style guidelines, and project organization information, and the code changes show exactly these three sections implemented as described.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The implementation matches the description: a new CLAUDE.md file is created containing the specified sections for build commands, code style guidelines covering TypeScript, React, and formatting standards, and project organization describing the monorepo structure.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR message accurately reflects the documentation addition, with all described sections present in the created file.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
