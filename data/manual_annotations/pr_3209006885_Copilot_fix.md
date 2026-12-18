# PR Annotation: 3209006885

## 📊 PR Metadata

- **PR ID:** 3209006885
- **PR Number:** #2164
- **Agent:** GitHub Copilot
- **Task Type:** Bug Fix
- **GitHub URL:** https://github.com/faros-ai/airbyte-connectors/pull/2164

## 📈 Code Change Statistics

- **Files Changed:** 1
  - Source files: 0
  - Test files: 1
  - Doc files: 0
  - Config files: 0
- **Lines:** +92 / -71 (total churn: 163)
- **File types:** .ts:1

---

## 📝 PR Title

```
FAI-13111 Fix timer and mock cleanup race conditions in Jira source tests
```

## 📄 PR Description (Body)

```
Addresses flaky Jira source test failures by fixing timer management and mock cleanup race conditions.

## Problem
The Jira source tests were experiencing flakiness due to improper timer and mock cleanup sequencing. Tests using `jest.useFakeTimers()` were not properly cleaning up pending timers before switching back to real timers, causing race conditions with async operations.

## Root Cause
- **Timer race conditions**: Tests switched to real timers while fake timers still had pending operations
- **Async operation interference**: Mock promises and retry mechanisms using `Utils.sleep()` were affected by timer state changes
- **Incomplete cleanup**: `afterEach` hook reset mocks immediately without waiting for pending async operations
- **State leakage**: Singleton instances weren't properly isolated between tests

## Solution

### 1. Enhanced afterEach Hook
```typescript
afterEach(async () => {
  // Clear any pending timers before switching to real timers
  jest.clearAllTimers();
  jest.useRealTimers();
  
  // Wait for any pending promises to resolve
  await new Promise(resolve => process.nextTick(resolve));
  
  // Clear mocks after async operations complete
  jest.resetAllMocks();
  
  // Reset singleton instances
  (Jira as any).jira = undefined;
  (ProjectBoardFilter as any)._instance = undefined;
});
```

### 2. Explicit Timer Management
Added try/finally blocks to tests using fake timers:
```typescript
jest.useFakeTimers({now: new Date('2023-06-01')});
try {
  // Test execution
} finally {
  // Ensure timers are properly cleaned up
  jest.runOnlyPendingTimers();
  jest.useRealTimers();
}
```

### 3. Improved Cleanup Sequence
1. Clear all timers first to prevent interference
2. Switch to real timers before async operations complete
3. Wait for pending promises using `process.nextTick()`
4. Reset mocks after async operations finish
5. Clear singleton instances to prevent state leakage

## Impact
- Eliminates timer-related race conditions between tests
- Ensures complete cleanup of async operations before teardown
- Prevents state leakage through proper singleton management
- Maintains test isolation and deterministic behavior

## Testing
- Only the Jira source tests use fake timers in the repository, making this a targeted fix
- Created verification script confirming timer management approach works correctly
- Changes are minimal and focused on the specific flakiness issues

Fixes #2163.

> [!WARNING]
>
> <details>
> <summary>Firewall rules blocked me from connecting to one or more addresses</summary>
>
> #### I tried to connect to the following addresses, but was blocked by firewall rules:
>
> - `cdn.sheetjs.com`
>   - Triggering command: `npm install` (dns block)
>
> If you need me to access, download, or install something from one of these locations, you can either:
>
> - Configure [Actions setup steps](https://gh.io/copilot/actions-setup-steps) to set up my environment, which run before the firewall is enabled
> - Add the appropriate URLs or hosts to my [firewall allow list](https://gh.io/copilot/firewall-config)
>
> </details>



<!-- START COPILOT CODING AGENT TIPS -->
---

💡 You can make Copilot smarter by setting up custom instructions, customizing its development environment and configuring Model Context Protocol (MCP) servers. Learn more [Copilot coding agent tips](https://gh.io/copilot-coding-agent-tips) in the docs.
```

---

## 📁 Files Changed

sources/jira-source/test/index.test.ts

---

## 🔧 Code Patches (Full Diffs)

@@ -17,9 +17,18 @@ import {CustomStreamNames, RunMode} from '../src/streams/common';
 import {FarosIssuePullRequests} from '../src/streams/faros_issue_pull_requests';
 import {paginate, setupJiraInstance} from './utils/test-utils';
 
-afterEach(() => {
+afterEach(async () => {
+  // Clear any pending timers before switching to real timers
+  jest.clearAllTimers();
   jest.useRealTimers();
+  
+  // Wait for any pending promises to resolve
+  await new Promise(resolve => process.nextTick(resolve));
+  
+  // Clear mocks after async operations complete
   jest.resetAllMocks();
+  
+  // Reset singleton instances
   (Jira as any).jira = undefined;
   (ProjectBoardFilter as any)._instance = undefined;
 });
@@ -842,85 +851,97 @@ describe('index', () => {
 
   test('streams - project versions', async () => {
     jest.useFakeTimers({now: new Date('2023-06-01')});
-    await sourceReadTest({
-      source,
-      configOrPath: config,
-      catalogOrPath: 'project_versions/catalog.json',
-      onBeforeReadResultConsumer: (res) => {
-        setupJiraInstance(
-          {
-            v2: {
-              projectVersions: {
-                getProjectVersionsPaginated: paginate(
-                  readTestResourceAsJSON(
-                    'project_versions/project_versions.json'
-                  )
-                ),
-              },
-              projects: {
-                searchProjects: paginate(
-                  readTestResourceAsJSON('projects/projects.json'),
-                  'values',
-                  50
-                ),
+    try {
+      await sourceReadTest({
+        source,
+        configOrPath: config,
+        catalogOrPath: 'project_versions/catalog.json',
+        onBeforeReadResultConsumer: (res) => {
+          setupJiraInstance(
+            {
+              v2: {
+                projectVersions: {
+                  getProjectVersionsPaginated: paginate(
+                    readTestResourceAsJSON(
+                      'project_versions/project_versions.json'
+                    )
+                  ),
+                },
+                projects: {
+                  searchProjects: paginate(
+                    readTestResourceAsJSON('projects/projects.json'),
+                    'values',
+                    50
+                  ),
+                },
               },
             },
-          },
-          true,
-          res.config as JiraConfig,
-          logger
-        );
-      },
-      checkRecordsData: (records) => {
-        expect(records).toMatchSnapshot();
-      },
-    });
+            true,
+            res.config as JiraConfig,
+            logger
+          );
+        },
+        checkRecordsData: (records) => {
+          expect(records).toMatchSnapshot();
+        },
+      });
+    } finally {
+      // Ensure timers are properly cleaned up
+      jest.runOnlyPendingTimers();
+      jest.useRealTimers();
+    }
   });
 
   test('streams - project version issues', async () => {
     jest.useFakeTimers({now: new Date('2023-06-01')});
-    const version = readTestResourceAsJSON(
-      'project_versions/project_versions.json'
-    )[2];
-    await sourceReadTest({
-      source,
-      configOrPath: config,
-      catalogOrPath: 'project_version_issues/catalog.json',
-      onBeforeReadResultConsumer: (res) => {
-        setupJiraInstance(
-          {
-            v2: {
-              issueSearch: {
-                searchForIssuesUsingJqlEnhancedSearchPost: paginate(
-                  readTestResourceAsJSON(
-                    'project_version_issues/project_version_issues.json'
+    try {
+      const version = readTestResourceAsJSON(
+        'project_versions/project_versions.json'
+      )[2];
+      await sourceReadTest({
+        source,
+        configOrPath: config,
+        catalogOrPath: 'project_version_issues/catalog.json',
+        onBeforeReadResultConsumer: (res) => {
+          setupJiraInstance(
+            {
+              v2: {
+                issueSearch: {
+                  searchForIssuesUsingJqlEnhancedSearchPost: paginate(
+                    readTestResourceAsJSON(
+                      'project_version_issues/project_version_issues.json'
+                    ),
+                    'issues',
+                    1,
+                    true
                   ),
-                  'issues',
-                  1,
-                  true
-                ),
-              },
-              projects: {
-                searchProjects: paginate(
-                  readTestResourceAsJSON('projects/projects.json'),
-                  'values',
-                  50
-                ),
-              },
-              projectVersions: {
-                getProjectVersionsPaginated: paginate([version]),
+                },
+                projects: {
+                  searchProjects: paginate(
+                    readTestResourceAsJSON('projects/projects.json'),
+                    'values',
+                    50
+                  ),
+                },
+                projectVersions: {
+                  getProjectVersionsPaginated: paginate([version]),
+                },
               },
             },
-          },
-          true,
-          res.config as JiraConfig,
-          logger
-        );
-      },
-      checkRecordsData: (records) => {
-        expect(records).toMatchSnapshot();
-      },
-    });
+            true,
+            res.config as JiraConfig,
+            logger
+          );
+        },
+        checkRecordsData: (records) => {
+          expect(records).toMatchSnapshot();
+        },
+      });
+    } finally {
+      // Ensure timers are properly cleaned up
+      jest.runOnlyPendingTimers();
+      jest.useRealTimers();
+    }
   });
 
   test('streams - teams', async () => {

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR message accurately describes fixing Jest timer race conditions and the diff implements the described cleanup and try/finally timer management.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Changes are confined to Jira source tests and match the described improvements to afterEach cleanup and explicit fake timer handling.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both views agree the description and code focus on the same Jest timer and cleanup fixes in the Jira tests with no substantive mismatch.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
