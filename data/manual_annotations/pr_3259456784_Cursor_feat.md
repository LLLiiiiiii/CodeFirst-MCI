# PR Annotation: 3259456784

## 📊 PR Metadata

- **PR ID:** 3259456784
- **PR Number:** #1849
- **Agent:** Cursor
- **Task Type:** Feature
- **GitHub URL:** https://github.com/imbhargav5/rooks/pull/1849

## 📈 Code Change Statistics

- **Files Changed:** 1
  - Source files: 1
  - Test files: 0
  - Doc files: 0
  - Config files: 0
- **Lines:** +197 / -2 (total churn: 199)
- **File types:** .mdc:1

---

## 📝 PR Title

```
Replace yolo rule with react hook creation rule
```

## 📄 PR Description (Body)

```
Create `react-hook-creation.mdc` rule to replace `yolo` rule, explicitly defining all files and steps for creating regular and experimental React hooks.

---

[Open in Web](https://www.cursor.com/agents?id=bc-7a8a4d9f-d1f9-4be9-af53-95891320e904) • [Open in Cursor](https://cursor.com/background-agent?bcId=bc-7a8a4d9f-d1f9-4be9-af53-95891320e904)
```

---

## 📁 Files Changed

.cursor/rules/react-hook-creation.mdc

---

## 🔧 Code Patches (Full Diffs)

@@ -0,0 +1,176 @@
+# React Hook Creation Rule
+
+All react hooks are created in the packages/rooks/src/hooks folder.
+A hook must be exported by name.
+It should then be reexported from the packages/rooks/src/index.ts file.
+
+## Files to Create
+
+When creating a new hook, you must create the following 3 files:
+
+### 1. Test File: `packages/rooks/src/__tests__/{hookName}.spec.ts`
+
+```typescript
+import React from "react";
+import { {hookName} } from "@/hooks/{hookName}";
+
+
+describe("{hookName}", () => {
+  it("should be defined", () => {
+    expect.hasAssertions();
+    expect({hookName}).toBeDefined();
+  });
+});
+```
+
+### 2. Hook File: `packages/rooks/src/hooks/{hookName}.ts`
+
+```typescript
+/**
+ * {hookName}
+ * @description {description}
+ * @see {@link https://rooks.vercel.app/docs/hooks/{hookName}}
+*/
+function {hookName}() {
+  return null;
+}
+
+export {{hookName}};
+```
+
+### 3. Documentation File: `apps/website/content/docs/hooks/({category})/{hookName}.mdx`
+
+```markdown
+---
+id: {hookName}
+title: {hookName}
+sidebar_label: {hookName}
+---
+
+## About
+
+{description}
+
+## Examples
+
+```tsx
+import {{hookName}} from "rooks"
+export default function App() {
+  {hookName}();
+  return null
+}
+```
+```
+
+### 4. Update hooks list: `data/hooks-list.json`
+
+Add the new hook to the hooks array in alphabetical order:
+
+```json
+{
+  "name": "{hookName}",
+  "description": "{description}",
+  "category": "{category}"
+}
+```
+
+### 5. Update exports: `packages/rooks/src/index.ts`
+
+Add the hook export:
+
+```typescript
+export { {hookName} } from "./hooks/{hookName}";
+```
+
+## Valid Categories
+
+The category must be one of:
+- animation
+- browser
+- dev
+- events
+- experimental
+- form
+- keyboard
+- lifecycle
+- mouse
+- performance
+- state
+- state-history
+- ui
+- utilities
+- viewport
+
+## Development Process
+
+Hooks must be created in a TDD approach. First step is to always create tests with expected behaviour. Then you must ask me to confirm that the test suite is good or if it should be improved. After tests are approved by me, then you can continue with editing the hook.
+
+Do not proceed further without asking me for clarifying questions regarding the test cases you wrote and implementation details. Ask me at least 1-2 clarification questions on implementation.
+
+First ensure that the hook has a comprehensive test suite. If there are no tests yet, first add test cases in the packages/rooks/src/**tests** directory.
+
+When ran in the terminal within the packages/rooks directory with pnpm test-hooks hookName eg `pnpm test-hooks useWillUnmount`, all the tests should pass.
+
+If tests don't pass, update the hook until all the tests pass.
+
+This project is a mono repo, with rooks being the main package. The hooks are present in the src/hooks folder of the package. The tests are present in src/**tests** folder of the rooks package. The rooks package is in the packages folder.
+
+## Code Style Guide
+
+Follow the code style guide in [code-style-guide.md](mdc:code-style-guide.md)
+
+### Key Style Points:
+
+- **Strict Type Safety:** We leverage TypeScript's strongest features. Use of `any` / `unknown` is not allowed except in test cases for mocking situations.
+- **Prefer `type` over `interface`** for defining object shapes and function signatures
+- **Use generics** when a hook needs to work with variety of value types
+- **Use `const`** for variables that are not reassigned, `let` only when reassigned
+- **Use function declarations** for top-level functions, arrow functions for callbacks
+- **Use `async/await`** for asynchronous operations with proper `try...catch` blocks
+
+### Hook Structure:
+
+1. **Type Definitions:** Define `type` aliases for the hook's return value and complex parameter types
+2. **JSDoc:** Detailed JSDoc comment with purpose, parameters, return value, and documentation link
+3. **Hook Function:** Main function starting with `use`
+4. **Export:** Named export of the hook
+
+### JSDoc Standards:
+
+Every exported hook must have JSDoc with:
+- Brief description of the hook
+- `@param` for each parameter
+- `@returns` for the return value  
+- `@see` with link to documentation page
+
+Example:
+```typescript
+/**
+ * useKey hook
+ *
+ * Fires a callback on keyboard events like keyDown, keyPress and keyUp
+ *
+ * @param {TrackedKeyEvents} keys List of keys to listen for. Eg: ["a", "b"]
+ * @param {Callback} callback  Callback to fire on keyboard events
+ * @param {Options} options Options
+ * @see https://rooks.vercel.app/docs/hooks/useKey
+ */
+```
+
+## Examples
+
+See [useCounter.ts](mdc:packages/rooks/src/hooks/useCounter.ts) to understand how we write hooks.
+See [useCountdown.spec.tsx](mdc:packages/rooks/src/__tests__/useCountdown.spec.tsx) for inspiration on how to write tests for a hook.
+
+## Testing Guidelines
+
+- Tests use `@testing-library/react` and are located in `packages/rooks/__tests__`
+- Test files named `useMyHook.spec.ts`
+- Each test file starts with `/** @jest-environment jsdom */`
+- Use `renderHook` to test hooks in isolation
+- Wrap state updates in `act`
+- Use `expect.hasAssertions()` at beginning of each test
+- Use Jest mocking (`jest.fn()`, `jest.spyOn()`) for dependencies
+- Use `jest.useFakeTimers()` for hooks with timeouts/intervals
+
+Write fully typesafe code. Writing any / unknown is not allowed. Only in test cases mocking situations, you can use any/unknown, but only if there is no better option.
\ No newline at end of file
---FILE---
@@ -74,14 +74,22 @@ Add the new hook to the hooks array in alphabetical order:
 }
 ```
 
-### 5. Update exports: `packages/rooks/src/index.ts`
+### 5. Update exports
 
-Add the hook export:
+**For regular hooks** - Add to `packages/rooks/src/index.ts`:
 
 ```typescript
 export { {hookName} } from "./hooks/{hookName}";
 ```
 
+**For experimental hooks** - Add to `packages/rooks/src/experimental.ts`:
+
+```typescript
+export { {hookName} } from "./hooks/{hookName}";
+```
+
+**Note:** Experimental hooks are NOT exported from the main index.ts file. They are only available through the experimental.ts file and imported as `import { hookName } from 'rooks/experimental'`.
+
 ## Valid Categories
 
 The category must be one of:
@@ -101,6 +109,17 @@ The category must be one of:
 - utilities
 - viewport
 
+## Experimental Hooks
+
+Experimental hooks have special handling:
+
+- **Export location:** Only exported from `packages/rooks/src/experimental.ts`, NOT from main `index.ts`
+- **Import syntax:** `import { hookName } from 'rooks/experimental'`
+- **Documentation:** Include warning that experimental hooks may be removed or significantly changed in any release without notice
+- **Use case:** For hooks that are still being tested, may have breaking changes, or use experimental browser APIs
+
+⚠️ **Warning:** Experimental hooks may be removed or significantly changed in any release without notice. Use with caution in production applications.
+
 ## Development Process
 
 Hooks must be created in a TDD approach. First step is to always create tests with expected behaviour. Then you must ask me to confirm that the test suite is good or if it should be improved. After tests are approved by me, then you can continue with editing the hook.

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** medium

**Notes (brief reason):** The PR creates the new react-hook-creation.mdc rule file as described, but the description mentions "replacing" the yolo rule which isn't visible in the code diff.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The code creates a comprehensive rule file for React hook creation with explicit steps for regular and experimental hooks, matching the description's intent.

---

### Consensus (after discussion)

**Consensus Label:** partial

**Consensus Notes:** The new rule file is created as described, but the "replacing yolo rule" claim isn't substantiated by visible code changes, making this a partial alignment.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
