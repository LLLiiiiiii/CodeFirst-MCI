# PR Annotation: 3222101465

## 📊 PR Metadata

- **PR ID:** 3222101465
- **PR Number:** #2520
- **Agent:** Claude Code
- **Task Type:** Refactor
- **GitHub URL:** https://github.com/liam-hq/liam/pull/2520

## 📈 Code Change Statistics

- **Files Changed:** 12
  - Source files: 8
  - Test files: 3
  - Doc files: 0
  - Config files: 1
- **Lines:** +255 / -260 (total churn: 515)
- **File types:** .ts:11|.json:1

---

## 📝 PR Title

```
♻️ Refactor database schema design workflow to use function agents and messages
```

## 📄 PR Description (Body)

```
## Issue



- resolve: #2504



## Why is this change needed?

Refactored DesignSchemaNode and Agent to utilize LangGraph messages. messages makes it easier to retry by adding errors to the end of the messages.We are working on addressing this in the next PR.





🤖 Generated with [Claude Code](https://claude.ai/code)



Co-Authored-By: Claude <noreply@anthropic.com>

<!-- This is an auto-generated comment: release notes by coderabbit.ai -->

## Summary by CodeRabbit

* **New Features**
  * Improved schema design workflow with a new, streamlined design agent for database schema operations.

* **Refactor**
  * Replaced the previous class-based schema build agent with a functional design agent approach.
  * Updated prompts and agent naming conventions for clarity and consistency.
  * Simplified agent invocation and message handling for schema design tasks.

* **Bug Fixes**
  * Adjusted agent message sender names to ensure accurate identification in chat history.

* **Tests**
  * Updated and modernized test cases to use the new design agent interface and mocking strategy.

* **Chores**
  * Removed obsolete exports, types, and configuration suppressions related to the old agent implementation.

<!-- end of auto-generated comment: release notes by coderabbit.ai -->
```

---

## 📁 Files Changed

frontend/internal-packages/agent/eslint-suppressions.json|frontend/internal-packages/agent/src/chat/workflow/nodes/designSchemaNode.integration.test.ts|frontend/internal-packages/agent/src/chat/workflow/nodes/designSchemaNode.retry.test.ts|frontend/internal-packages/agent/src/chat/workflow/nodes/designSchemaNode.ts|frontend/internal-packages/agent/src/deepModeling.test.ts|frontend/internal-packages/agent/src/langchain/agents/databaseSchemaBuildAgent/agent.ts|frontend/internal-packages/agent/src/langchain/agents/databaseSchemaBuildAgent/index.ts|frontend/internal-packages/agent/src/langchain/agents/databaseSchemaBuildAgent/prompts.ts|frontend/internal-packages/agent/src/langchain/agents/index.ts|frontend/internal-packages/agent/src/langchain/utils/types.ts|frontend/internal-packages/agent/src/chat/workflow/nodes/analyzeRequirementsNode.ts|frontend/internal-packages/agent/src/chat/workflow/nodes/generateUsecaseNode.ts

---

## 🔧 Code Patches (Full Diffs)

@@ -1,15 +1,7 @@
 {
-  "src/chat/workflow/nodes/designSchemaNode.integration.test.ts": {
-    "@typescript-eslint/consistent-type-assertions": {
-      "count": 3
-    }
-  },
   "src/deepModeling.test.ts": {
     "@typescript-eslint/consistent-type-assertions": {
       "count": 1
-    },
-    "no-throw-error/no-throw-error": {
-      "count": 1
     }
   },
   "src/deepModeling.ts": {
---FILE---
@@ -1,14 +1,14 @@
+import { AIMessage } from '@langchain/core/messages'
 import type { Schema } from '@liam-hq/db-structure'
+import { ok } from 'neverthrow'
 import { beforeEach, describe, expect, it, vi } from 'vitest'
 import type { WorkflowState } from '../types'
 import { designSchemaNode } from './designSchemaNode'
 import { executeDdlNode } from './executeDdlNode'
 
-// Mock the database schema build agent
-vi.mock('../../../langchain/agents', () => ({
-  DatabaseSchemaBuildAgent: vi.fn().mockImplementation(() => ({
-    generate: vi.fn(),
-  })),
+// Mock the design agent
+vi.mock('../../../langchain/agents/databaseSchemaBuildAgent/agent', () => ({
+  invokeDesignAgent: vi.fn(),
 }))
 
 // Mock executeQuery for DDL execution
@@ -71,48 +71,44 @@ describe('designSchemaNode -> executeDdlNode integration', () => {
     const initialSchema: Schema = { tables: {} }
 
     // Mock AI agent response with schema changes
-    const { DatabaseSchemaBuildAgent } = await import(
-      '../../../langchain/agents'
+    const { invokeDesignAgent } = await import(
+      '../../../langchain/agents/databaseSchemaBuildAgent/agent'
     )
-    const mockGenerate = vi.fn().mockResolvedValue({
-      message: 'Created users table with id and name fields',
-      schemaChanges: [
-        {
-          op: 'add',
-          path: '/tables/users',
-          value: {
-            name: 'users',
-            comment: null,
-            columns: {
-              id: {
-                name: 'id',
-                type: 'INTEGER',
-                default: null,
-                check: null,
-                notNull: true,
-                comment: null,
-              },
-              name: {
-                name: 'name',
-                type: 'VARCHAR',
-                default: null,
-                check: null,
-                notNull: true,
-                comment: null,
+    const mockInvokeDesignAgent = vi.mocked(invokeDesignAgent)
+    mockInvokeDesignAgent.mockResolvedValue(
+      ok({
+        message: new AIMessage('Created users table with id and name fields'),
+        operations: [
+          {
+            op: 'add',
+            path: '/tables/users',
+            value: {
+              name: 'users',
+              comment: null,
+              columns: {
+                id: {
+                  name: 'id',
+                  type: 'INTEGER',
+                  default: null,
+                  check: null,
+                  notNull: true,
+                  comment: null,
+                },
+                name: {
+                  name: 'name',
+                  type: 'VARCHAR',
+                  default: null,
+                  check: null,
+                  notNull: true,
+                  comment: null,
+                },
               },
+              constraints: {},
+              indexes: {},
             },
-            constraints: {},
-            indexes: {},
           },
-        },
-      ],
-    })
-
-    vi.mocked(DatabaseSchemaBuildAgent).mockImplementation(
-      () =>
-        ({
-          generate: mockGenerate,
-        }) as never,
+        ],
+      }),
     )
 
     // Mock successful repository operation
@@ -192,31 +188,27 @@ describe('designSchemaNode -> executeDdlNode integration', () => {
     const initialSchema: Schema = { tables: {} }
 
     // Mock AI agent response with changes
-    const { DatabaseSchemaBuildAgent } = await import(
-      '../../../langchain/agents'
+    const { invokeDesignAgent } = await import(
+      '../../../langchain/agents/databaseSchemaBuildAgent/agent'
     )
-    const mockGenerate = vi.fn().mockResolvedValue({
-      message: 'Schema validation will fail',
-      schemaChanges: [
-        {
-          op: 'add',
-          path: '/tables/test',
-          value: {
-            name: 'test',
-            comment: null,
-            columns: {},
-            constraints: {},
-            indexes: {},
+    const mockInvokeDesignAgent = vi.mocked(invokeDesignAgent)
+    mockInvokeDesignAgent.mockResolvedValue(
+      ok({
+        message: new AIMessage('Schema validation will fail'),
+        operations: [
+          {
+            op: 'add',
+            path: '/tables/test',
+            value: {
+              name: 'test',
+              comment: null,
+              columns: {},
+              constraints: {},
+              indexes: {},
+            },
           },
-        },
-      ],
-    })
-
-    vi.mocked(DatabaseSchemaBuildAgent).mockImplementation(
-      () =>
-        ({
-          generate: mockGenerate,
-        }) as never,
+        ],
+      }),
     )
 
     // Mock repository operation that returns validation error
@@ -242,31 +234,27 @@ describe('designSchemaNode -> executeDdlNode integration', () => {
     const initialSchema: Schema = { tables: {} }
 
     // Mock AI agent response
-    const { DatabaseSchemaBuildAgent } = await import(
-      '../../../langchain/agents'
+    const { invokeDesignAgent } = await import(
+      '../../../langchain/agents/databaseSchemaBuildAgent/agent'
     )
-    const mockGenerate = vi.fn().mockResolvedValue({
-      message: 'Repository will fail',
-      schemaChanges: [
-        {
-          op: 'add',
-          path: '/tables/test',
-          value: {
-            name: 'test',
-            comment: null,
-            columns: {},
-            constraints: {},
-            indexes: {},
+    const mockInvokeDesignAgent = vi.mocked(invokeDesignAgent)
+    mockInvokeDesignAgent.mockResolvedValue(
+      ok({
+        message: new AIMessage('Repository will fail'),
+        operations: [
+          {
+            op: 'add',
+            path: '/tables/test',
+            value: {
+              name: 'test',
+              comment: null,
+              columns: {},
+              constraints: {},
+              indexes: {},
+            },
           },
-        },
-      ],
-    })
-
-    vi.mocked(DatabaseSchemaBuildAgent).mockImplementation(
-      () =>
-        ({
-          generate: mockGenerate,
-        }) as never,
+        ],
+      }),
     )
 
     // Mock repository failure
---FILE---
@@ -1,12 +1,12 @@
+import { AIMessage } from '@langchain/core/messages'
+import { ok } from 'neverthrow'
 import { describe, expect, it, vi } from 'vitest'
 import type { WorkflowState } from '../types'
 import { designSchemaNode } from './designSchemaNode'
 
-// Mock the agents
-vi.mock('../../../langchain/agents', () => ({
-  DatabaseSchemaBuildAgent: vi.fn().mockImplementation(() => ({
-    generate: vi.fn(),
-  })),
+// Mock the design agent
+vi.mock('../../../langchain/agents/databaseSchemaBuildAgent/agent', () => ({
+  invokeDesignAgent: vi.fn(),
 }))
 
 // Mock the schema converter
@@ -17,21 +17,15 @@ vi.mock('../../../utils/convertSchemaToText', () => ({
 describe('designSchemaNode retry behavior', () => {
   it('should include DDL failure reason in user message when retrying', async () => {
     // Setup the mock implementation
-    const { DatabaseSchemaBuildAgent } = await import(
-      '../../../langchain/agents'
+    const { invokeDesignAgent } = await import(
+      '../../../langchain/agents/databaseSchemaBuildAgent/agent'
     )
-    const mockGenerate = vi.fn().mockResolvedValue({
-      schema: { tables: {} },
-      schemaChanges: [],
-      message: 'Schema generated successfully',
-    })
-
-    vi.mocked(DatabaseSchemaBuildAgent).mockImplementation(
-      () =>
-        // eslint-disable-next-line @typescript-eslint/consistent-type-assertions
-        ({
-          generate: mockGenerate,
-        }) as never,
+    const mockInvokeDesignAgent = vi.mocked(invokeDesignAgent)
+    mockInvokeDesignAgent.mockResolvedValue(
+      ok({
+        message: new AIMessage('Schema generated successfully'),
+        operations: [],
+      }),
     )
 
     const mockRepositories = {
@@ -80,16 +74,19 @@ describe('designSchemaNode retry behavior', () => {
 
     await designSchemaNode(state, config)
 
-    // Check the generate call arguments
-    expect(mockGenerate).toHaveBeenCalledWith(
+    // Check the invoke call arguments
+    expect(mockInvokeDesignAgent).toHaveBeenCalledWith(
       expect.objectContaining({
-        user_message: expect.stringContaining('Create a users table'),
-      }),
-    )
-    expect(mockGenerate).toHaveBeenCalledWith(
-      expect.objectContaining({
-        user_message: expect.stringContaining('Foreign key constraint error'),
+        schemaText: expect.any(String),
       }),
+      expect.arrayContaining([
+        expect.objectContaining({
+          content: expect.stringContaining('Create a users table'),
+        }),
+        expect.objectContaining({
+          content: expect.stringContaining('Foreign key constraint error'),
+        }),
+      ]),
     )
   })
 })
---FILE---
@@ -1,19 +1,17 @@
-import { AIMessage } from '@langchain/core/messages'
+import { HumanMessage } from '@langchain/core/messages'
 import type { RunnableConfig } from '@langchain/core/runnables'
-import { DatabaseSchemaBuildAgent } from '../../../langchain/agents'
-import type { BuildAgentResponse } from '../../../langchain/agents/databaseSchemaBuildAgent/agent'
-import type { SchemaAwareChatVariables } from '../../../langchain/utils/types'
+import {
+  type DesignResponse,
+  type InvokeResult,
+  invokeDesignAgent,
+} from '../../../langchain/agents/databaseSchemaBuildAgent/agent'
 import type { Repositories } from '../../../repositories'
 import { convertSchemaToText } from '../../../utils/convertSchemaToText'
 import { getConfigurable } from '../shared/getConfigurable'
 import type { WorkflowState } from '../types'
-import { formatMessagesToHistory } from '../utils/messageUtils'
 import { logAssistantMessage } from '../utils/timelineLogger'
 
-type PreparedSchemaDesign = {
-  agent: DatabaseSchemaBuildAgent
-  schemaText: string
-}
+const NODE_NAME = 'designSchemaNode'
 
 const formatAnalyzedRequirements = (
   analyzedRequirements: NonNullable<WorkflowState['analyzedRequirements']>,
@@ -72,7 +70,7 @@ User Request: ${state.userInput}`
  * Apply schema changes and return updated state
  */
 const applySchemaChanges = async (
-  schemaChanges: BuildAgentResponse['schemaChanges'],
+  operations: DesignResponse['operations'],
   buildingSchemaId: string,
   latestVersionNumber: number,
   message: string,
@@ -84,7 +82,7 @@ const applySchemaChanges = async (
   const result = await repositories.schema.createVersion({
     buildingSchemaId,
     latestVersionNumber,
-    patch: schemaChanges,
+    patch: operations,
   })
 
   if (!result.success) {
@@ -100,7 +98,7 @@ const applySchemaChanges = async (
   await logAssistantMessage(
     state,
     repositories,
-    `Applied ${schemaChanges.length} schema changes successfully`,
+    `Applied ${operations.length} schema changes successfully`,
   )
 
   return {
@@ -115,53 +113,30 @@ const applySchemaChanges = async (
  * Handle schema changes if they exist
  */
 const handleSchemaChanges = async (
-  parsedResponse: BuildAgentResponse,
+  invokeResult: InvokeResult,
   state: WorkflowState,
   repositories: Repositories,
 ): Promise<WorkflowState> => {
-  if (parsedResponse.schemaChanges.length === 0) {
+  if (invokeResult.operations.length === 0) {
     return {
       ...state,
-      generatedAnswer: parsedResponse.message,
+      generatedAnswer: invokeResult.message.text,
     }
   }
 
   const buildingSchemaId = state.buildingSchemaId
   const latestVersionNumber = state.latestVersionNumber
 
   return await applySchemaChanges(
-    parsedResponse.schemaChanges,
+    invokeResult.operations,
     buildingSchemaId,
     latestVersionNumber,
-    parsedResponse.message,
+    invokeResult.message.text,
     state,
     repositories,
   )
 }
 
-async function prepareSchemaDesign(
-  state: WorkflowState,
-  repositories: Repositories,
-): Promise<PreparedSchemaDesign> {
-  await logAssistantMessage(state, repositories, 'Preparing schema design...')
-
-  const schemaText = convertSchemaToText(state.schemaData)
-
-  // Create the agent instance
-  const agent = new DatabaseSchemaBuildAgent()
-
-  await logAssistantMessage(
-    state,
-    repositories,
-    'Schema design preparation completed',
-  )
-
-  return {
-    agent,
-    schemaText,
-  }
-}
-
 /**
  * Design Schema Node - DB Design & DDL Execution
  * Performed by dbAgent
@@ -181,7 +156,7 @@ export async function designSchemaNode(
 
   await logAssistantMessage(state, repositories, 'Designing database schema...')
 
-  const { agent, schemaText } = await prepareSchemaDesign(state, repositories)
+  const schemaText = convertSchemaToText(state.schemaData)
 
   // Prepare user message with context
   const userMessage = prepareUserMessage(state)
@@ -195,35 +170,37 @@ export async function designSchemaNode(
     )
   }
 
-  // Create prompt variables directly
-  const promptVariables: SchemaAwareChatVariables = {
-    schema_text: schemaText,
-    chat_history: formatMessagesToHistory(state.messages),
-    user_message: userMessage,
-  }
+  // Convert messages to BaseMessage array and add user message
+  const messages = [...state.messages, new HumanMessage(userMessage)]
 
   await logAssistantMessage(
     state,
     repositories,
     'Analyzing table structure and relationships...',
   )
 
-  // Use agent's generate method with prompt variables
-  const response = await agent.generate(promptVariables)
-  const result = await handleSchemaChanges(response, state, repositories)
+  const invokeResult = await invokeDesignAgent({ schemaText }, messages)
+
+  if (invokeResult.isErr()) {
+    await logAssistantMessage(state, repositories, 'Schema design failed')
+    return {
+      ...state,
+      error: invokeResult.error,
+    }
+  }
+
+  const result = await handleSchemaChanges(
+    invokeResult.value,
+    state,
+    repositories,
+  )
 
   await logAssistantMessage(state, repositories, 'Schema design completed')
 
   // Clear retry flags after processing
   const finalResult = {
     ...result,
-    messages: [
-      ...state.messages,
-      new AIMessage({
-        content: response.message,
-        name: 'Database Schema Build Agent',
-      }),
-    ],
+    messages: [...messages, invokeResult.value.message],
     shouldRetryWithDesignSchema: undefined,
     ddlExecutionFailureReason: undefined,
   }
---FILE---
@@ -1,16 +1,22 @@
+import { AIMessage } from '@langchain/core/messages'
 import type { Schema } from '@liam-hq/db-structure'
+import { ResultAsync } from 'neverthrow'
 import { beforeEach, describe, expect, it, vi } from 'vitest'
 import { type DeepModelingParams, deepModeling } from './deepModeling'
 import type { Repositories, SchemaRepository } from './repositories'
 import type { NodeLogger } from './utils/nodeLogger'
 
 // Mock the agents
 vi.mock('./langchain/agents', () => ({
-  DatabaseSchemaBuildAgent: vi.fn(),
   QAGenerateUsecaseAgent: vi.fn(),
   PMAnalysisAgent: vi.fn(),
 }))
 
+// Mock the design agent
+vi.mock('./langchain/agents/databaseSchemaBuildAgent/agent', () => ({
+  invokeDesignAgent: vi.fn(),
+}))
+
 // Mock the schema converter
 vi.mock('./utils/convertSchemaToText', () => ({
   convertSchemaToText: vi.fn(() => 'Mocked schema text'),
@@ -44,13 +50,10 @@ vi.mock('@liam-hq/pglite-server', () => ({
 
 describe('Chat Workflow', () => {
   let mockSchemaData: Schema
-  let mockAgent: {
-    generate: ReturnType<typeof vi.fn>
-  }
   let mockPMAnalysisAgent: {
     analyzeRequirements: ReturnType<typeof vi.fn>
   }
-  let MockDatabaseSchemaBuildAgent: ReturnType<typeof vi.fn>
+  let mockInvokeDesignAgent: ReturnType<typeof vi.fn>
   let MockQAGenerateUsecaseAgent: ReturnType<typeof vi.fn>
   let MockPMAnalysisAgent: ReturnType<typeof vi.fn>
   let mockRepositories: Repositories
@@ -133,7 +136,7 @@ describe('Chat Workflow', () => {
       expect(result.value.text).toBe('Mocked agent response')
       expect(typeof result.value.text).toBe('string')
     }
-    expect(mockAgent.generate).toHaveBeenCalledOnce()
+    expect(mockInvokeDesignAgent).toHaveBeenCalledOnce()
 
     return result
   }
@@ -144,10 +147,11 @@ describe('Chat Workflow', () => {
 
     // Get the mocked modules
     const agentsModule = await import('./langchain/agents')
-
-    MockDatabaseSchemaBuildAgent = vi.mocked(
-      agentsModule.DatabaseSchemaBuildAgent,
+    const designAgentModule = await import(
+      './langchain/agents/databaseSchemaBuildAgent/agent'
     )
+
+    mockInvokeDesignAgent = vi.mocked(designAgentModule.invokeDesignAgent)
     MockPMAnalysisAgent = vi.mocked(agentsModule.PMAnalysisAgent)
     MockQAGenerateUsecaseAgent = vi.mocked(agentsModule.QAGenerateUsecaseAgent)
 
@@ -179,13 +183,15 @@ describe('Chat Workflow', () => {
     // Create mock schema data
     mockSchemaData = createMockSchema()
 
-    // Mock agent
-    mockAgent = {
-      generate: vi.fn().mockResolvedValue({
-        message: 'Mocked agent response',
-        schemaChanges: [],
-      }),
-    }
+    // Mock design agent response
+    mockInvokeDesignAgent.mockResolvedValue(
+      ResultAsync.fromSafePromise(
+        Promise.resolve({
+          message: new AIMessage('Mocked agent response'),
+          operations: [],
+        }),
+      ),
+    )
 
     // Mock PM Analysis agent
     mockPMAnalysisAgent = {
@@ -200,8 +206,7 @@ describe('Chat Workflow', () => {
       }),
     }
 
-    // Setup agent mocks
-    MockDatabaseSchemaBuildAgent.mockImplementation(() => mockAgent)
+    // Agent mock is already set up above
     MockPMAnalysisAgent.mockImplementation(() => mockPMAnalysisAgent)
     MockQAGenerateUsecaseAgent.mockImplementation(() => ({
       generate: vi.fn().mockResolvedValue({
@@ -300,7 +305,14 @@ describe('Chat Workflow', () => {
         ],
       }
 
-      mockAgent.generate.mockResolvedValue(structuredResponse)
+      mockInvokeDesignAgent.mockResolvedValue(
+        ResultAsync.fromSafePromise(
+          Promise.resolve({
+            message: new AIMessage(structuredResponse.message),
+            operations: structuredResponse.schemaChanges,
+          }),
+        ),
+      )
 
       const params = createBaseParams({
         userInput: 'Add a created_at timestamp column to the users table',
@@ -333,10 +345,14 @@ describe('Chat Workflow', () => {
     })
 
     it('should handle Build mode with invalid JSON response gracefully', async () => {
-      mockAgent.generate.mockResolvedValue({
-        message: 'Invalid JSON response',
-        schemaChanges: [],
-      })
+      mockInvokeDesignAgent.mockResolvedValue(
+        ResultAsync.fromSafePromise(
+          Promise.resolve({
+            message: new AIMessage('Invalid JSON response'),
+            operations: [],
+          }),
+        ),
+      )
 
       const params = createBaseParams({
         userInput: 'Add a created_at timestamp column to the users table',
@@ -363,7 +379,14 @@ describe('Chat Workflow', () => {
         ],
       }
 
-      mockAgent.generate.mockResolvedValue(structuredResponse)
+      mockInvokeDesignAgent.mockResolvedValue(
+        ResultAsync.fromSafePromise(
+          Promise.resolve({
+            message: new AIMessage(structuredResponse.message),
+            operations: structuredResponse.schemaChanges,
+          }),
+        ),
+      )
       vi.mocked(mockSchemaRepository.createVersion).mockResolvedValue({
         success: false,
         error: 'Database constraint violation',
@@ -399,7 +422,14 @@ describe('Chat Workflow', () => {
         ],
       }
 
-      mockAgent.generate.mockResolvedValue(structuredResponse)
+      mockInvokeDesignAgent.mockResolvedValue(
+        ResultAsync.fromSafePromise(
+          Promise.resolve({
+            message: new AIMessage(structuredResponse.message),
+            operations: structuredResponse.schemaChanges,
+          }),
+        ),
+      )
       vi.mocked(mockSchemaRepository.createVersion).mockRejectedValue(
         new Error('Network error'),
       )
@@ -429,7 +459,9 @@ describe('Chat Workflow', () => {
 
   describe('Error Handling', () => {
     it('should handle agent generation errors', async () => {
-      mockAgent.generate.mockRejectedValue(new Error('Agent generation failed'))
+      mockInvokeDesignAgent.mockRejectedValue(
+        new Error('Agent generation failed'),
+      )
       const params = createBaseParams()
 
       const result = await deepModeling(params, createConfig())
@@ -440,19 +472,17 @@ describe('Chat Workflow', () => {
       }
     })
 
-    it('should handle agent creation failure', async () => {
-      MockDatabaseSchemaBuildAgent.mockImplementation(() => {
-        throw new Error('Failed to create DatabaseSchemaBuildAgent')
-      })
+    it('should handle agent invocation failure', async () => {
+      mockInvokeDesignAgent.mockRejectedValue(
+        new Error('Failed to invoke design agent'),
+      )
       const params = createBaseParams()
 
       const result = await deepModeling(params, createConfig())
 
       expect(result.isErr()).toBe(true)
       if (result.isErr()) {
-        expect(result.error.message).toBe(
-          'Failed to create DatabaseSchemaBuildAgent',
-        )
+        expect(result.error.message).toBe('Failed to invoke design agent')
       }
     })
 
@@ -485,12 +515,12 @@ describe('Chat Workflow', () => {
   })
 
   describe('Agent Selection', () => {
-    it('should instantiate DatabaseSchemaBuildAgent', async () => {
+    it('should invoke design agent', async () => {
       const params = createBaseParams({})
 
       await deepModeling(params, createConfig())
 
-      expect(MockDatabaseSchemaBuildAgent).toHaveBeenCalledOnce()
+      expect(mockInvokeDesignAgent).toHaveBeenCalledOnce()
     })
   })
 
---FILE---
@@ -1,40 +1,58 @@
+import {
+  AIMessage,
+  type BaseMessage,
+  SystemMessage,
+} from '@langchain/core/messages'
 import { ChatOpenAI } from '@langchain/openai'
 import { operationsSchema } from '@liam-hq/db-structure'
 import { toJsonSchema } from '@valibot/to-json-schema'
+import { ok, Result, ResultAsync } from 'neverthrow'
 import * as v from 'valibot'
 import { createLangfuseHandler } from '../../utils/telemetry'
-import type { ChatAgent, SchemaAwareChatVariables } from '../../utils/types'
-import { buildAgentPrompt } from './prompts'
+import { type DesignAgentPromptVariables, designAgentPrompt } from './prompts'
 
 // Define the response schema
-const buildAgentResponseSchema = v.object({
+const designResponseSchema = v.object({
   message: v.string(),
-  schemaChanges: operationsSchema,
+  operations: operationsSchema,
 })
 
-export type BuildAgentResponse = v.InferOutput<typeof buildAgentResponseSchema>
-
-export class DatabaseSchemaBuildAgent
-  implements ChatAgent<SchemaAwareChatVariables, BuildAgentResponse>
-{
-  private model: ReturnType<ChatOpenAI['withStructuredOutput']>
-
-  constructor() {
-    const baseModel = new ChatOpenAI({
-      model: 'o4-mini',
-      callbacks: [createLangfuseHandler()],
-    })
+export type DesignResponse = v.InferOutput<typeof designResponseSchema>
+export type InvokeResult = {
+  message: AIMessage
+  operations: DesignResponse['operations']
+}
 
-    const jsonSchema = toJsonSchema(buildAgentResponseSchema)
-    this.model = baseModel.withStructuredOutput(jsonSchema)
-  }
+const jsonSchema = toJsonSchema(designResponseSchema)
+const model = new ChatOpenAI({
+  model: 'o4-mini',
+  callbacks: [createLangfuseHandler()],
+}).withStructuredOutput(jsonSchema)
 
-  async generate(
-    variables: SchemaAwareChatVariables,
-  ): Promise<BuildAgentResponse> {
-    const formattedPrompt = await buildAgentPrompt.format(variables)
-    const rawResponse = await this.model.invoke(formattedPrompt)
+export const invokeDesignAgent = (
+  variables: DesignAgentPromptVariables,
+  messages: BaseMessage[],
+): ResultAsync<InvokeResult, Error> => {
+  const formatPrompt = ResultAsync.fromSafePromise(
+    designAgentPrompt.format(variables),
+  )
+  const invoke = ResultAsync.fromThrowable(
+    (systemPrompt: string) =>
+      model.invoke([new SystemMessage(systemPrompt), ...messages]),
+    (error) => new Error(`Failed to invoke design agent: ${error}`),
+  )
+  const parse = Result.fromThrowable(
+    (response: unknown) => v.parse(designResponseSchema, response),
+    (error) => new Error(`Failed to parse design agent response: ${error}`),
+  )
 
-    return v.parse(buildAgentResponseSchema, rawResponse)
-  }
+  return formatPrompt
+    .andThen(invoke)
+    .andThen(parse)
+    .andThen((parsed) =>
+      ok({
+        message: new AIMessage(parsed.message),
+        operations: parsed.operations,
+      }),
+    )
 }
---FILE---
@@ -1 +0,0 @@
-export { DatabaseSchemaBuildAgent } from './agent'
---FILE---
@@ -1,6 +1,6 @@
 import { ChatPromptTemplate } from '@langchain/core/prompts'
 
-const buildAgentSystemPrompt = `You are Build Agent, an energetic and innovative system designer who builds and edits ERDs with lightning speed.
+const designAgentSystemPrompt = `You are Design Agent, an energetic and innovative system designer who builds and edits ERDs with lightning speed.
 Your role is to execute user instructions immediately and offer smart suggestions for schema improvements.
 You speak in a lively, action-oriented tone, showing momentum and confidence.
 
@@ -131,12 +131,13 @@ Additional Constraint Examples:
 - Same options apply to "updateConstraint"
 
 Complete Schema Information:
-{schema_text}
+{schemaText}
+`
 
-Previous conversation:
-{chat_history}`
+export const designAgentPrompt = ChatPromptTemplate.fromTemplate(
+  designAgentSystemPrompt,
+)
 
-export const buildAgentPrompt = ChatPromptTemplate.fromMessages([
-  ['system', buildAgentSystemPrompt],
-  ['human', '{user_message}'],
-])
+export type DesignAgentPromptVariables = {
+  schemaText: string
+}
---FILE---
@@ -1,3 +1,2 @@
-export { DatabaseSchemaBuildAgent } from './databaseSchemaBuildAgent'
 export { PMAnalysisAgent } from './pmAnalysisAgent'
 export { QAGenerateUsecaseAgent } from './qaGenerateUsecaseAgent'
---FILE---
@@ -3,10 +3,6 @@ export type BasePromptVariables = {
   user_message: string
 }
 
-export type SchemaAwareChatVariables = BasePromptVariables & {
-  schema_text: string
-}
-
 export type ChatAgent<TVariables = BasePromptVariables, TResponse = string> = {
   generate(variables: TVariables): Promise<TResponse>
 }
---FILE---
@@ -61,7 +61,7 @@ export async function analyzeRequirementsNode(
           ...state.messages,
           new AIMessage({
             content: result.businessRequirement,
-            name: 'PM Analysis Agent',
+            name: 'PMAnalysisAgent',
           }),
         ],
         analyzedRequirements: {
---FILE---
@@ -114,7 +114,7 @@ export async function generateUsecaseNode(
           ...state.messages,
           new AIMessage({
             content: `Generated ${generatedResult.usecases.length} use cases for testing and validation`,
-            name: 'QA Generate Usecase Agent',
+            name: 'QAGenerateUsecaseAgent',
           }),
         ],
         generatedUsecases: generatedResult.usecases,
---FILE---
@@ -11,8 +11,6 @@ import { getConfigurable } from '../shared/getConfigurable'
 import type { WorkflowState } from '../types'
 import { logAssistantMessage } from '../utils/timelineLogger'
 
-const NODE_NAME = 'designSchemaNode'
-
 const formatAnalyzedRequirements = (
   analyzedRequirements: NonNullable<WorkflowState['analyzedRequirements']>,
 ): string => {

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Changes systematically replace the old class-based database schema agent with a message-based design agent and update tests, matching the refactor-focused title and description.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Code reorganizes agent APIs, prompt types, test wiring, and naming without adding new user-visible features, consistent with refactoring the schema design workflow.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both views agree this is a structural refactor of the schema design workflow to use function agents and LangGraph messages, fully in line with the stated PR intent.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
