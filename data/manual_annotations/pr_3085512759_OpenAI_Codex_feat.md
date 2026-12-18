# PR Annotation: 3085512759

## 📊 PR Metadata

- **PR ID:** 3085512759
- **PR Number:** #944
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/giselles-ai/giselle/pull/944

## 📈 Code Change Statistics

- **Files Changed:** 6
  - Source files: 5
  - Test files: 1
  - Doc files: 0
  - Config files: 0
- **Lines:** +189 / -6 (total churn: 195)
- **File types:** .ts:6

---

## 📝 PR Title

```
Improve GitHub flow feedback
```

## 📄 PR Description (Body)

```
## Summary
- add GitHub comment utilities for updating issue comments
- expose step callbacks in `runFlow`
- create and update progress comments when running flows
- wire new dependencies into webhook processing
- adjust tests for updated API

## Testing
- `turbo build --filter '@giselle-sdk/*' --filter giselle-sdk --cache=local:rw`
- `turbo check-types --cache=local:rw`
- `turbo test --cache=local:rw`

```

---

## 📁 Files Changed

packages/giselle-engine/src/core/flows/run-flow.ts|packages/giselle-engine/src/core/github/event-handlers.test.ts|packages/giselle-engine/src/core/github/event-handlers.ts|packages/giselle-engine/src/core/github/handle-webhook-v2.ts|packages/giselle-engine/src/core/index.ts|packages/github-tool/src/issues.ts

---

## 🔧 Code Patches (Full Diffs)

@@ -19,6 +19,11 @@ export async function runFlow(args: {
 	context: GiselleEngineContext;
 	triggerInputs?: GenerationInput[];
 	payload?: unknown;
+	onStep?: (args: {
+		step: number;
+		totalSteps: number;
+		nodeId: string;
+	}) => Promise<void> | void;
 }) {
 	const trigger = await getFlowTrigger({
 		storage: args.context.storage,
@@ -42,6 +47,11 @@ export async function runFlow(args: {
 	}
 
 	const runId = RunId.generate();
+	const totalSteps = flow.jobs.reduce(
+		(sum, job) => sum + job.operations.length,
+		0,
+	);
+	let step = 0;
 	for (const job of flow.jobs) {
 		await Promise.all(
 			job.operations.map(async (operation) => {
@@ -98,6 +108,12 @@ export async function runFlow(args: {
 						throw new Error(`Unhandled operation type: ${_exhaustiveCheck}`);
 					}
 				}
+				step++;
+				await args.onStep?.({
+					step,
+					totalSteps,
+					nodeId: operationNode.id,
+				});
 			}),
 		);
 	}
---FILE---
@@ -57,6 +57,8 @@ describe("GitHub Event Handlers", () => {
 			parseCommand: vi
 				.fn()
 				.mockReturnValue({ callsign: "giselle", content: "help me" }),
+			createIssueComment: vi.fn().mockResolvedValue({ id: 1 }),
+			updateIssueComment: vi.fn().mockResolvedValue(undefined),
 		};
 
 		// Setup base arguments
@@ -623,6 +625,7 @@ describe("GitHub Event Handlers", () => {
 				context: expect.anything(),
 				triggerId: mockFlowTriggerId,
 				payload: event,
+				onStep: expect.any(Function),
 			});
 			expect(testDeps.addReaction).toHaveBeenCalledWith({
 				id: "issue-node-id",
---FILE---
@@ -4,7 +4,9 @@ import type {
 	WebhookEvent,
 	WebhookEventName,
 	addReaction,
+	createIssueComment,
 	ensureWebhookEvent,
+	updateIssueComment,
 } from "@giselle-sdk/github-tool";
 import type { runFlow } from "../flows";
 import type { GiselleEngineContext } from "../types";
@@ -15,6 +17,8 @@ export interface EventHandlerDependencies {
 	ensureWebhookEvent: typeof ensureWebhookEvent;
 	runFlow: typeof runFlow;
 	parseCommand: typeof parseCommand;
+	createIssueComment: typeof createIssueComment;
+	updateIssueComment: typeof updateIssueComment;
 }
 
 export type EventHandlerArgs<TEventName extends WebhookEventName> = {
@@ -28,6 +32,10 @@ export type EventHandlerArgs<TEventName extends WebhookEventName> = {
 export type EventHandlerResult = {
 	shouldRun: boolean;
 	reactionNodeId?: string;
+	commentTarget?: {
+		repositoryNodeId: string;
+		issueNumber: number;
+	};
 };
 
 export async function handleIssueOpened<TEventName extends WebhookEventName>(
@@ -45,7 +53,19 @@ export async function handleIssueOpened<TEventName extends WebhookEventName>(
 		return { shouldRun: false };
 	}
 
-	return { shouldRun: true, reactionNodeId: issue.node_id };
+	const issueNumber = (issue as { number?: number }).number;
+	const commentTarget =
+		issueNumber !== undefined
+			? {
+					repositoryNodeId: args.event.data.payload.repository.node_id,
+					issueNumber,
+				}
+			: undefined;
+	return {
+		shouldRun: true,
+		reactionNodeId: issue.node_id,
+		commentTarget,
+	};
 }
 
 export async function handleIssueClosed<TEventName extends WebhookEventName>(
@@ -63,7 +83,20 @@ export async function handleIssueClosed<TEventName extends WebhookEventName>(
 		return { shouldRun: false };
 	}
 
-	return { shouldRun: true, reactionNodeId: issue.node_id };
+	const issueNumber = (issue as { number?: number }).number;
+	const commentTarget =
+		issueNumber !== undefined
+			? {
+					repositoryNodeId: args.event.data.payload.repository.node_id,
+					issueNumber,
+				}
+			: undefined;
+
+	return {
+		shouldRun: true,
+		reactionNodeId: issue.node_id,
+		commentTarget,
+	};
 }
 
 export async function handleIssueCommentCreated<
@@ -91,7 +124,21 @@ export async function handleIssueCommentCreated<
 		return { shouldRun: false };
 	}
 
-	return { shouldRun: true, reactionNodeId: comment.node_id };
+	const issueNumber = (args.event.data.payload.issue as { number?: number })
+		?.number;
+	const commentTarget =
+		issueNumber !== undefined
+			? {
+					repositoryNodeId: args.event.data.payload.repository.node_id,
+					issueNumber,
+				}
+			: undefined;
+
+	return {
+		shouldRun: true,
+		reactionNodeId: comment.node_id,
+		commentTarget,
+	};
 }
 
 export async function handlePullRequestCommentCreated<
@@ -119,9 +166,20 @@ export async function handlePullRequestCommentCreated<
 		return { shouldRun: false };
 	}
 
+	const issueNumber = (args.event.data.payload.issue as { number?: number })
+		?.number;
+	const commentTarget =
+		issueNumber !== undefined
+			? {
+					repositoryNodeId: args.event.data.payload.repository.node_id,
+					issueNumber,
+				}
+			: undefined;
+
 	return {
 		shouldRun: true,
 		reactionNodeId: args.event.data.payload.comment.node_id,
+		commentTarget,
 	};
 }
 
@@ -140,7 +198,20 @@ export async function handlePullRequestOpened<
 		return { shouldRun: false };
 	}
 
-	return { shouldRun: true, reactionNodeId: pullRequest.node_id };
+	const pullNumber = (pullRequest as { number?: number }).number;
+	const commentTarget =
+		pullNumber !== undefined
+			? {
+					repositoryNodeId: args.event.data.payload.repository.node_id,
+					issueNumber: pullNumber,
+				}
+			: undefined;
+
+	return {
+		shouldRun: true,
+		reactionNodeId: pullRequest.node_id,
+		commentTarget,
+	};
 }
 
 export async function handlePullRequestReadyForReview<
@@ -162,7 +233,20 @@ export async function handlePullRequestReadyForReview<
 		return { shouldRun: false };
 	}
 
-	return { shouldRun: true, reactionNodeId: pullRequest.node_id };
+	const pullNumber = (pullRequest as { number?: number }).number;
+	const commentTarget =
+		pullNumber !== undefined
+			? {
+					repositoryNodeId: args.event.data.payload.repository.node_id,
+					issueNumber: pullNumber,
+				}
+			: undefined;
+
+	return {
+		shouldRun: true,
+		reactionNodeId: pullRequest.node_id,
+		commentTarget,
+	};
 }
 
 export async function handlePullRequestClosed<
@@ -180,7 +264,20 @@ export async function handlePullRequestClosed<
 		return { shouldRun: false };
 	}
 
-	return { shouldRun: true, reactionNodeId: pullRequest.node_id };
+	const pullNumber = (pullRequest as { number?: number }).number;
+	const commentTarget =
+		pullNumber !== undefined
+			? {
+					repositoryNodeId: args.event.data.payload.repository.node_id,
+					issueNumber: pullNumber,
+				}
+			: undefined;
+
+	return {
+		shouldRun: true,
+		reactionNodeId: pullRequest.node_id,
+		commentTarget,
+	};
 }
 
 export const eventHandlers = [
@@ -232,11 +329,42 @@ export async function processEvent<TEventName extends WebhookEventName>(
 		}
 
 		if (result.shouldRun) {
+			let commentId: number | undefined;
+			if (result.commentTarget) {
+				const comment = await deps.createIssueComment({
+					repositoryNodeId: result.commentTarget.repositoryNodeId,
+					issueNumber: result.commentTarget.issueNumber,
+					body: "Running flow...",
+					authConfig,
+				});
+				commentId = (comment as { id?: number }).id;
+			}
+
 			await deps.runFlow({
 				context: args.context,
 				triggerId: args.trigger.id,
 				payload: args.event,
+				onStep: async ({ step, totalSteps }) => {
+					if (commentId !== undefined && result.commentTarget) {
+						await deps.updateIssueComment({
+							repositoryNodeId: result.commentTarget.repositoryNodeId,
+							commentId,
+							body: `Running flow... (${step}/${totalSteps})`,
+							authConfig,
+						});
+					}
+				},
 			});
+
+			if (commentId !== undefined && result.commentTarget) {
+				await deps.updateIssueComment({
+					repositoryNodeId: result.commentTarget.repositoryNodeId,
+					commentId,
+					body: "Flow completed",
+					authConfig,
+				});
+			}
+
 			return true;
 		}
 	}
---FILE---
@@ -3,8 +3,10 @@ import {
 	type WebhookEvent,
 	type WebhookEventName,
 	addReaction,
+	createIssueComment,
 	ensureWebhookEvent,
 	handleWebhook,
+	updateIssueComment,
 } from "@giselle-sdk/github-tool";
 import { runFlow } from "../flows";
 import { getFlowTrigger } from "../flows/utils";
@@ -44,6 +46,8 @@ export async function handleGitHubWebhookV2(args: {
 				ensureWebhookEvent,
 				runFlow,
 				parseCommand,
+				createIssueComment,
+				updateIssueComment,
 			},
 		});
 
@@ -143,6 +147,8 @@ async function process<TEventName extends WebhookEventName>(args: {
 					ensureWebhookEvent: args.deps.ensureWebhookEvent,
 					runFlow: args.deps.runFlow,
 					parseCommand: args.deps.parseCommand,
+					createIssueComment: args.deps.createIssueComment,
+					updateIssueComment: args.deps.updateIssueComment,
 				},
 			});
 		}),
---FILE---
@@ -227,6 +227,7 @@ export function GiselleEngine(config: GiselleEngineConfig) {
 			triggerId: FlowTriggerId;
 			triggerInputs?: GenerationInput[];
 			payload?: unknown;
+			onStep?: Parameters<typeof runFlow>[0]["onStep"];
 		}) => runFlow({ ...args, context }),
 		handleGitHubWebhookV2: async (args: { request: Request }) =>
 			handleGitHubWebhookV2({ ...args, context }),
---FILE---
@@ -85,3 +85,32 @@ export async function createPullRequestComment(args: {
 	);
 	return response.data;
 }
+
+export async function updateIssueComment(args: {
+	repositoryNodeId: string;
+	commentId: number;
+	body: string;
+	authConfig: GitHubAuthConfig;
+}) {
+	const client = octokit(args.authConfig);
+	const repo = await getRepositoryFullname(
+		args.repositoryNodeId,
+		args.authConfig,
+	);
+	if (repo.error || repo.data === undefined) {
+		throw new Error(`Failed to get repository information: ${repo.error}`);
+	}
+	if (repo.data.node?.__typename !== "Repository") {
+		throw new Error(`Invalid repository type: ${repo.data.node?.__typename}`);
+	}
+	const response = await client.request(
+		"PATCH /repos/{owner}/{repo}/issues/comments/{comment_id}",
+		{
+			owner: repo.data.node.owner.login,
+			repo: repo.data.node.name,
+			comment_id: args.commentId,
+			body: args.body,
+		},
+	);
+	return response.data;
+}

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The PR description accurately lists all five implementation components, and each code change directly corresponds to the stated functionality.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The code implements exactly what the PR describes: comment utilities are added, step callbacks are exposed, progress comments are created and updated during flow execution, and dependencies are properly wired.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR message accurately describes the implementation, with all described features present in the code changes.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
