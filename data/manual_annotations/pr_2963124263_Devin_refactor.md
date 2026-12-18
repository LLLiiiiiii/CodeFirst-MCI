# PR Annotation: 2963124263

## 📊 PR Metadata

- **PR ID:** 2963124263
- **PR Number:** #1071
- **Agent:** Devin
- **Task Type:** Refactor
- **GitHub URL:** https://github.com/liam-hq/liam/pull/1071

## 📈 Code Change Statistics

- **Files Changed:** 3
  - Source files: 3
  - Test files: 0
  - Doc files: 0
  - Config files: 0
- **Lines:** +23 / -7 (total churn: 30)
- **File types:** .ts:3

---

## 📝 PR Title

```
Refactor SavePullRequestWithProjectPayload to remove redundant repository information
```

## 📄 PR Description (Body)

```
## Description
This PR addresses issue #1070 by refactoring `SavePullRequestWithProjectPayload` to remove redundant repository information (owner, name, repositoryId) that can be derived from the projectId through database relationships.

## Changes
- Modified `SavePullRequestWithProjectPayload` to remove redundant repository fields
- Updated the `savePullRequest` function to fetch repository info from projectId using the database relationship

## Testing
- Verified code changes with linting

## Link to Devin run
https://app.devin.ai/sessions/16e9451c7abe42faade57de1e859004d

## Requested by
hirotaka.miyagi@route06.co.jp
```

---

## 📁 Files Changed

frontend/packages/jobs/src/trigger/jobs.ts|frontend/packages/jobs/src/types/index.ts|frontend/apps/app/app/api/webhook/github/route.ts

---

## 🔧 Code Patches (Full Diffs)

@@ -1,3 +1,4 @@
+import { prisma } from '@liam-hq/db'
 import { logger, task } from '@trigger.dev/sdk/v3'
 import { getInstallationIdFromRepositoryId } from '../functions/getInstallationIdFromRepositoryId'
 import { postComment } from '../functions/postComment'
@@ -208,13 +209,28 @@ export const createKnowledgeSuggestionTask = task({
 export const savePullRequest = async (
   payload: SavePullRequestWithProjectPayload,
 ) => {
+  const projectMapping = await prisma.projectRepositoryMapping.findFirst({
+    where: {
+      projectId: payload.projectId,
+    },
+    include: {
+      repository: true,
+    },
+  })
+
+  if (!projectMapping) {
+    throw new Error(`No repository found for project ID: ${payload.projectId}`)
+  }
+
+  const { repository } = projectMapping
+
   await savePullRequestTask.trigger({
     pullRequestNumber: payload.prNumber,
     pullRequestTitle: payload.pullRequestTitle,
     projectId: payload.projectId,
-    owner: payload.owner,
-    name: payload.name,
-    repositoryId: payload.repositoryId,
+    owner: repository.owner,
+    name: repository.name,
+    repositoryId: repository.id,
     branchName: payload.branchName,
   })
 }
---FILE---
@@ -7,8 +7,11 @@ export type SavePullRequestPayload = {
   branchName: string
 }
 
-export type SavePullRequestWithProjectPayload = SavePullRequestPayload & {
+export type SavePullRequestWithProjectPayload = {
+  prNumber: number
+  pullRequestTitle: string
   projectId: number
+  branchName: string
 }
 
 export type GenerateReviewPayload = {
---FILE---
@@ -105,9 +105,6 @@ export const POST = async (request: NextRequest): Promise<NextResponse> => {
               prNumber: pullRequest.number,
               pullRequestTitle: pullRequest.title,
               projectId,
-              owner: data.repository.owner.login,
-              name: data.repository.name,
-              repositoryId: repository.id,
               branchName: pullRequest.head.ref,
             })
 

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR description accurately reflects the refactoring: redundant repository fields (owner, name, repositoryId) are removed from SavePullRequestWithProjectPayload type, and savePullRequest function now fetches repository information from projectId via database relationship using prisma.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Code changes match the description: type definition removes redundant fields, function implementation queries database for repository info using projectId, and call site no longer passes redundant repository data.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR description correctly describes the refactoring to remove redundant repository fields and fetch them from the database relationship instead.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
