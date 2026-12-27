# PR Annotation: 3210679359

## 📊 PR Metadata

- **PR ID:** 3210679359
- **PR Number:** #7557
- **Agent:** Cursor
- **Task Type:** Documentation
- **GitHub URL:** https://github.com/thirdweb-dev/js/pull/7557

## 📈 Code Change Statistics

- **Files Changed:** 75
  - Source files: 59
  - Test files: 0
  - Doc files: 6
  - Config files: 10
- **Lines:** +446 / -2680 (total churn: 3126)
- **File types:** .mdx:29|.tsx:19|.json:9|.md:6|.png:5

---

## 📝 PR Title

```
[Docs] Remove Nebula
```

## 📄 PR Description (Body)

```
```

<!--



## title your PR with this format: "[Portal] Feature: Remove Nebula documentation and navigation"



If you did not copy the branch name from Linear, paste the issue tag here (format is TEAM-0000):



## Notes for the reviewer



*   The entire `/nebula` documentation section has been removed from the portal.

*   All previous `/nebula` URLs now redirect to `https://thirdweb.com/nebula`.

*   All navigation links and homepage references to Nebula have been removed.

*   Related unused files (icons, other nebula-related docs) have also been cleaned up.



## How to test



1.  Verify that `portal.thirdweb.com/nebula` (and any sub-path like `/nebula/get-started`, `/nebula/api-reference/chat`) redirects to `https://thirdweb.com/nebula`.

2.  Verify that "Nebula" is no longer present in the main header navigation.

3.  Verify that "Nebula" is no longer present on the homepage (Learning Resources, API Reference sections).



-->

```



---



[Slack Thread](https://thirdwebdev.slack.com/archives/C04ER47AE5N/p1751936085268249?thread_ts=1751936085.268249&cid=C04ER47AE5N)

<!-- start pr-codex -->

---

## PR-Codex overview
This PR focuses on the removal of various files related to the `nebula` feature, including documentation, components, and assets, along with updates to the `redirects` functionality to redirect `nebula` paths to a new URL.

### Detailed summary
- Deleted multiple `.mdx` files and images under `apps/portal/src/app/nebula/`.
- Removed `NebulaIcon` and `NebulaSideIcon` exports from `apps/portal/src/icons/`.
- Updated `connectLinks` in `apps/portal/src/app/Header.tsx` to exclude `nebula` links.
- Removed `SDKCard` and `ArticleCardIndex` components related to `nebula` in `apps/portal/src/app/page.tsx`.
- Added `nebulaRedirects` in `apps/portal/redirects.mjs` for various `nebula` paths to redirect to a new URL.

> ✨ Ask PR-Codex anything about this PR by commenting with `/codex {your question}`

<!-- end pr-codex -->
```

---

## 📁 Files Changed

apps/portal/redirects.mjs|apps/portal/src/app/nebula/api-reference/chat/EndpointMetadata.tsx|apps/portal/src/app/nebula/api-reference/chat/page.mdx|apps/portal/src/app/nebula/api-reference/clear-session/EndpointMetadata.tsx|apps/portal/src/app/nebula/api-reference/clear-session/page.mdx|apps/portal/src/app/nebula/api-reference/common.ts|apps/portal/src/app/nebula/api-reference/create-session/EndpointMetadata.tsx|apps/portal/src/app/nebula/api-reference/create-session/page.mdx|apps/portal/src/app/nebula/api-reference/delete-session/EndpointMetadata.tsx|apps/portal/src/app/nebula/api-reference/delete-session/page.mdx|apps/portal/src/app/nebula/api-reference/execute/EndpointMetadata.tsx|apps/portal/src/app/nebula/api-reference/execute/page.mdx|apps/portal/src/app/nebula/api-reference/get-session/EndpointMetadata.tsx|apps/portal/src/app/nebula/api-reference/get-session/page.mdx|apps/portal/src/app/nebula/api-reference/list-session/EndpointMetadata.tsx|apps/portal/src/app/nebula/api-reference/list-session/page.mdx|apps/portal/src/app/nebula/api-reference/page.mdx|apps/portal/src/app/nebula/api-reference/update-session/EndpointMetadata.tsx|apps/portal/src/app/nebula/api-reference/update-session/page.mdx|apps/portal/src/app/nebula/assets/context-filters.png|apps/portal/src/app/nebula/assets/keys.png|apps/portal/src/app/nebula/assets/nebula-diagram.png|apps/portal/src/app/nebula/assets/new-project.png|apps/portal/src/app/nebula/assets/streamed-response.png|apps/portal/src/app/nebula/faqs/page.mdx|apps/portal/src/app/nebula/get-started/page.mdx|apps/portal/src/app/nebula/key-concepts/chat-execute/page.mdx|apps/portal/src/app/nebula/key-concepts/context-filters/page.mdx|apps/portal/src/app/nebula/key-concepts/execute-configuration/page.mdx|apps/portal/src/app/nebula/key-concepts/response-handling/page.mdx|apps/portal/src/app/nebula/key-concepts/sessions/page.mdx|apps/portal/src/app/nebula/layout.tsx|apps/portal/src/app/nebula/mcp-server/get-started/page.mdx|apps/portal/src/app/nebula/mcp-server/integrations/claude-desktop/page.mdx|apps/portal/src/app/nebula/mcp-server/integrations/mcp-clients/page.mdx|apps/portal/src/app/nebula/page.mdx|apps/portal/src/app/nebula/plugins/eliza/page.mdx|apps/portal/src/app/nebula/plugins/openai/page.mdx|apps/portal/src/app/nebula/plugins/page.mdx|apps/portal/src/app/nebula/prompt-guide/page.mdx|apps/portal/src/app/nebula/sidebar.tsx|apps/portal/src/app/nebula/tools/page.mdx|apps/portal/src/app/nebula/tools/python-sdk/installation/page.mdx|apps/portal/src/app/nebula/troubleshoot/page.mdx|apps/portal/src/app/Header.tsx|apps/portal/src/app/dotnet/nebula/quickstart/page.mdx|apps/portal/src/app/knowledge-base/troubleshoot/page.mdx|apps/portal/src/app/page.tsx|apps/portal/src/icons/index.ts|apps/portal/src/icons/products/NebulaIcon.tsx|apps/portal/src/icons/sidebar/NebulaSideIcon.tsx|.changeset/blue-planets-give.md|.changeset/good-papers-give.md|apps/dashboard/package.json|apps/nebula/package.json|apps/playground-web/package.json|apps/wallet-ui/package.json|packages/service-utils/package.json|packages/thirdweb/package.json|packages/thirdweb/src/chains/chain-definitions/t-rex-testnet.ts|packages/thirdweb/src/exports/chains.ts|packages/thirdweb/src/react/core/hooks/useBridgeQuote.ts|packages/thirdweb/src/react/web/ui/Bridge/BridgeOrchestrator.tsx|packages/thirdweb/src/react/web/ui/Bridge/payment-selection/PaymentSelection.tsx|packages/thirdweb/src/react/web/ui/Bridge/payment-selection/TokenSelection.tsx|pnpm-lock.yaml|apps/portal/src/components/Document/APIEndpointMeta/ApiEndpoint.tsx|apps/portal/src/components/Document/APIEndpointMeta/RequestExample.tsx|apps/portal/package.json|.changeset/dirty-bananas-fall.md|packages/nebula/CHANGELOG.md|packages/nebula/package.json|packages/thirdweb/CHANGELOG.md|packages/wagmi-adapter/CHANGELOG.md|packages/wagmi-adapter/package.json

---

## 🔧 Code Patches (Full Diffs)

@@ -1067,6 +1067,37 @@ const payRedirects = {
   "/connect/pay/webhooks": "/pay/webhooks",
 };
 
+const nebulaRedirects = {
+  "/nebula": "https://thirdweb.com/nebula",
+  "/nebula/get-started": "https://thirdweb.com/nebula",
+  "/nebula/faqs": "https://thirdweb.com/nebula",
+  "/nebula/troubleshoot": "https://thirdweb.com/nebula",
+  "/nebula/prompt-guide": "https://thirdweb.com/nebula",
+  "/nebula/api-reference": "https://thirdweb.com/nebula",
+  "/nebula/api-reference/chat": "https://thirdweb.com/nebula",
+  "/nebula/api-reference/execute": "https://thirdweb.com/nebula",
+  "/nebula/api-reference/list-session": "https://thirdweb.com/nebula",
+  "/nebula/api-reference/get-session": "https://thirdweb.com/nebula",
+  "/nebula/api-reference/create-session": "https://thirdweb.com/nebula",
+  "/nebula/api-reference/update-session": "https://thirdweb.com/nebula",
+  "/nebula/api-reference/clear-session": "https://thirdweb.com/nebula",
+  "/nebula/api-reference/delete-session": "https://thirdweb.com/nebula",
+  "/nebula/key-concepts/chat-execute": "https://thirdweb.com/nebula",
+  "/nebula/key-concepts/context-filters": "https://thirdweb.com/nebula",
+  "/nebula/key-concepts/execute-configuration": "https://thirdweb.com/nebula",
+  "/nebula/key-concepts/response-handling": "https://thirdweb.com/nebula",
+  "/nebula/key-concepts/sessions": "https://thirdweb.com/nebula",
+  "/nebula/plugins": "https://thirdweb.com/nebula",
+  "/nebula/plugins/openai": "https://thirdweb.com/nebula",
+  "/nebula/plugins/eliza": "https://thirdweb.com/nebula",
+  "/nebula/mcp-server/get-started": "https://thirdweb.com/nebula",
+  "/nebula/mcp-server/integrations/claude-desktop":
+    "https://thirdweb.com/nebula",
+  "/nebula/mcp-server/integrations/mcp-clients": "https://thirdweb.com/nebula",
+  "/nebula/tools": "https://thirdweb.com/nebula",
+  "/nebula/tools/python-sdk/installation": "https://thirdweb.com/nebula",
+};
+
 /**
  * @type {import('next').NextConfig['redirects']}
  */
@@ -1088,6 +1119,7 @@ export const redirects = async () => {
     ...createRedirects(v4ToV5Redirects),
     ...createRedirects(glossaryRedirects),
     ...createRedirects(payRedirects),
+    ...createRedirects(nebulaRedirects),
   ];
 };
 
---FILE---
@@ -1,71 +0,0 @@
-import { ApiEndpoint } from "@/components/Document/APIEndpointMeta/ApiEndpoint";
-import {
-  nebulaAPI401Response,
-  nebulaAPI422Response,
-  nebulaContextParameter,
-  nebulaSecretKeyHeaderParameter,
-} from "../common";
-
-const response200Example = `\
-{
-  "message": "string",
-  "actions": [
-    {
-      "session_id": "string",
-      "request_id": "string",
-      "type": "init",
-      "source": "string",
-      "data": "string"
-    }
-  ],
-  "session_id": "string",
-  "request_id": "string"
-}`;
-
-export function EndpointMetadata() {
-  return (
-    <ApiEndpoint
-      metadata={{
-        description: "Process a chat message and return the response",
-        method: "POST",
-        origin: "https://nebula-api.thirdweb.com",
-        path: "/chat",
-        request: {
-          bodyParameters: [
-            {
-              description: "The message to be processed.",
-              example: "Hello",
-              name: "message",
-              required: true,
-              type: "string",
-            },
-            {
-              description: "Whether to stream the response or not",
-              example: false,
-              name: "stream",
-              required: false,
-              type: "boolean",
-            },
-            {
-              description:
-                "The session ID to associate with the message. If not provided, a new session will be created.",
-              example: "3fa85f64-5717-4562-b3fc-2c963f66afa6",
-              name: "session_id",
-              required: false,
-              type: "string",
-            },
-            nebulaContextParameter,
-          ],
-          headers: [nebulaSecretKeyHeaderParameter],
-          pathParameters: [],
-        },
-        responseExamples: {
-          200: response200Example,
-          401: nebulaAPI401Response,
-          422: nebulaAPI422Response,
-        },
-        title: "Send Message",
-      }}
-    />
-  );
-}
---FILE---
@@ -1,116 +0,0 @@
-import { EndpointMetadata } from './EndpointMetadata';
-
-<EndpointMetadata />
-
-# Chat Actions
-
-Chat actions represent blockchain transactions or operations that Nebula has prepared in response to your request. The response includes both a detailed explanation in the `message` field and the actual transaction data in the `actions` array.
-
-**Example Response with Chat Action:**
-```json
-{
-  "message": "The transaction to transfer 0.0001 ETH to the address resolved from the ENS name `vitalik.eth` (which is `0xd8dA6BF26964aF9D7eEd9e03E53415D37aA96045`) is set up successfully. The simulation indicates that the transaction is likely to succeed.\n\nPlease proceed by signing and confirming the transaction.",
-  "actions": [
-    {
-      "session_id": "437a0df7-d512-4ef4-95b5-6168ccbbe097",
-      "request_id": "c2b51ed6-da79-49ac-b411-206a42059509",
-      "type": "sign_transaction",
-      "source": "executor",
-      "data": "{\"chainId\": 11155111, \"to\": \"0xd8dA6BF26964aF9D7eEd9e03E53415D37aA96045\", \"data\": \"0x\", \"value\": \"0x5af3107a4000\"}"
-    }
-  ],
-  "session_id": "437a0df7-d512-4ef4-95b5-6168ccbbe097",
-  "request_id": "c2b51ed6-da79-49ac-b411-206a42059509"
-}
-```
-
-**Action Properties:**
-- `session_id`: Unique identifier for the current session
-- `request_id`: Unique identifier for the specific request
-- `type`: The type of action (e.g., "sign_transaction")
-- `source`: Origin of the action (e.g., "executor")
-- `data`: Transaction parameters including:
-  - `chainId`: Network identifier (e.g., 11155111 for Sepolia)
-  - `to`: Recipient's address
-  - `data`: Transaction data (if any)
-  - `value`: Amount to send in wei
-
-When handling actions:
-1. Parse the `message` field for human-readable transaction details
-2. Extract the transaction data from the `actions` array
-3. Present transaction details to the user for review
-4. Use a local wallet to sign the transaction
-5. Broadcast the signed transaction to the network
-
-**Example Implementation with thirdweb SDK:**
-```javascript
-import {
-  createThirdwebClient,
-  prepareTransaction,
-  sendTransaction,
-  privateKeyToAccount
-} from "thirdweb";
-
-// Example function to handle the API response
-async function handleNebulaResponse(response) {
-  // Initialize thirdweb client
-  const client = createThirdwebClient({
-    secretKey: process.env.THIRDWEB_SECRET_KEY
-  });
-
-  // Initialize account
-  const account = privateKeyToAccount({
-    client,
-    privateKey: process.env.EOA_PRIVATE_KEY
-  });
-
-  // Check if we have any actions
-  if (response.actions && response.actions.length > 0) {
-    const action = response.actions[0];
-
-    // Parse the transaction data from the action
-    const txData = JSON.parse(action.data);
-
-    try {
-      // Prepare transaction with client
-      const transaction = prepareTransaction({
-        to: txData.to,
-        data: txData.data,
-        value: BigInt(txData.value),
-        chain: txData.chainId,
-        client
-      });
-
-      // Send transaction with account
-      const result = await sendTransaction({
-        transaction,
-        account
-      });
-
-      return result;
-    } catch (error) {
-      console.error("Error processing transaction:", error);
-      throw error;
-    }
-  }
-}
-
-// Example usage
-const response = await fetch('https://nebula-api.thirdweb.com/chat', {
-  method: 'POST',
-  headers: {
-    'Content-Type': 'application/json',
-    'x-secret-key': 'YOUR_THIRDWEB_SECRET_KEY'
-  },
-  body: JSON.stringify({
-    message: "send 0.0001 ETH on sepolia to vitalik.eth",
-    execute_config: {
-      mode: "client",
-      signer_wallet_address: "0xc3F2b2a12Eba0f5989cD75B2964E31D56603a2cE"
-    }
-  })
-});
-
-const data = await response.json();
-const result = await handleNebulaResponse(data);
-```
---FILE---
@@ -1,31 +0,0 @@
-import { ApiEndpoint } from "@/components/Document/APIEndpointMeta/ApiEndpoint";
-import {
-  nebulaAPI401Response,
-  nebulaFullSessionResponse,
-  nebulaSecretKeyHeaderParameter,
-  nebulaSessionIdPathParameter,
-} from "../common";
-
-export function EndpointMetadata() {
-  return (
-    <ApiEndpoint
-      metadata={{
-        description:
-          "Clears all messages for a specific session using the session ID.",
-        method: "POST",
-        origin: "https://nebula-api.thirdweb.com",
-        path: "/session/{session_id}/clear",
-        request: {
-          bodyParameters: [],
-          headers: [nebulaSecretKeyHeaderParameter],
-          pathParameters: [nebulaSessionIdPathParameter],
-        },
-        responseExamples: {
-          200: nebulaFullSessionResponse,
-          401: nebulaAPI401Response,
-        },
-        title: "Clear Session",
-      }}
-    />
-  );
-}
---FILE---
@@ -1,3 +0,0 @@
-import { EndpointMetadata } from './EndpointMetadata';
-
-<EndpointMetadata />
\ No newline at end of file
---FILE---
@@ -1,78 +0,0 @@
-import type { APIParameter } from "../../../components/Document/APIEndpointMeta/ApiEndpoint";
-
-export const nebulaFullSessionResponse = `\
-{
-  "result": {
-    "id": "3fa85f64-5717-4562-b3fc-2c963f66afa6",
-    "title": "string",
-    "context": {
-      "chain_ids": ["1", "137"],
-      "wallet_address": "0x..."
-    },
-    "history": [
-      {}
-    ],
-    "account_id": "string",
-    "model_name": "string",
-    "is_public": true,
-    "memory": [
-      {}
-    ],
-    "action": [
-      {}
-    ],
-    "archive_at": "2025-01-08T17:22:45.016Z",
-    "deleted_at": "2025-01-08T17:22:45.016Z",
-    "created_at": "2025-01-08T17:22:45.016Z",
-    "updated_at": "2025-01-08T17:22:45.016Z"
-  }
-}`;
-
-export const nebulaAPI401Response = `\
-{
-  "error": {
-    "message": "401: Authentication failed"
-  }
-}`;
-
-export const nebulaAPI422Response = `\
-{
-  "detail": [
-    {
-      "loc": [
-        "string",
-        0
-      ],
-      "msg": "string",
-      "type": "string"
-    }
-  ]
-}`;
-
-export const nebulaSecretKeyHeaderParameter: APIParameter = {
-  description: "Your thirdweb secret key for authentication.",
-  example: "YOUR_THIRDWEB_SECRET_KEY",
-  name: "x-secret-key",
-  required: true,
-  type: "string",
-};
-
-export const nebulaSessionIdPathParameter: APIParameter = {
-  description: "The unique ID of the session",
-  example: "3fa85f64-5717-4562-b3fc-2c963f66afa6",
-  name: "session_id",
-  required: true,
-  type: "string",
-};
-const nebulaContextFilterType = `\
-{
-  chainIds: string[] | null;
-  walletAddress: string | null;
-}`;
-
-export const nebulaContextParameter: APIParameter = {
-  description: "Provide additional context information along with the message",
-  name: "context",
-  required: false,
-  type: nebulaContextFilterType,
-};
---FILE---
@@ -1,40 +0,0 @@
-import { ApiEndpoint } from "@/components/Document/APIEndpointMeta/ApiEndpoint";
-import {
-  nebulaAPI401Response,
-  nebulaAPI422Response,
-  nebulaContextParameter,
-  nebulaFullSessionResponse,
-  nebulaSecretKeyHeaderParameter,
-} from "../common";
-
-export function EndpointMetadata() {
-  return (
-    <ApiEndpoint
-      metadata={{
-        description: "Creates a new session.",
-        method: "POST",
-        origin: "https://nebula-api.thirdweb.com",
-        path: "/session",
-        request: {
-          bodyParameters: [
-            {
-              description: "Set a custom title for the session.",
-              name: "title",
-              required: false,
-              type: "string",
-            },
-            nebulaContextParameter,
-          ],
-          headers: [nebulaSecretKeyHeaderParameter],
-          pathParameters: [],
-        },
-        responseExamples: {
-          200: nebulaFullSessionResponse,
-          401: nebulaAPI401Response,
-          422: nebulaAPI422Response,
-        },
-        title: "Create Session",
-      }}
-    />
-  );
-}
---FILE---
@@ -1,3 +0,0 @@
-import { EndpointMetadata } from './EndpointMetadata';
-
-<EndpointMetadata />
\ No newline at end of file
---FILE---
@@ -1,39 +0,0 @@
-import { ApiEndpoint } from "@/components/Document/APIEndpointMeta/ApiEndpoint";
-import {
-  nebulaAPI401Response,
-  nebulaAPI422Response,
-  nebulaSecretKeyHeaderParameter,
-  nebulaSessionIdPathParameter,
-} from "../common";
-
-const response200Example = `\
-{
-  "result": {
-    "id": "3fa85f64-5717-4562-b3fc-2c963f66afa6",
-    "deleted_at": "2025-01-08T19:27:37.296Z"
-  }
-}`;
-
-export function EndpointMetadata() {
-  return (
-    <ApiEndpoint
-      metadata={{
-        description: "Deletes a session by ID",
-        method: "DELETE",
-        origin: "https://nebula-api.thirdweb.com",
-        path: "/session/{session_id}",
-        request: {
-          bodyParameters: [],
-          headers: [nebulaSecretKeyHeaderParameter],
-          pathParameters: [nebulaSessionIdPathParameter],
-        },
-        responseExamples: {
-          200: response200Example,
-          401: nebulaAPI401Response,
-          422: nebulaAPI422Response,
-        },
-        title: "Delete Session",
-      }}
-    />
-  );
-}
---FILE---
@@ -1,3 +0,0 @@
-import { EndpointMetadata } from './EndpointMetadata';
-
-<EndpointMetadata />
\ No newline at end of file
---FILE---
@@ -1,77 +0,0 @@
-import { ApiEndpoint } from "@/components/Document/APIEndpointMeta/ApiEndpoint";
-import {
-  nebulaAPI401Response,
-  nebulaAPI422Response,
-  nebulaContextParameter,
-  nebulaSecretKeyHeaderParameter,
-} from "../common";
-
-const response200Example = `\
-{
-  "message": "string",
-  "actions": [
-    {
-      "session_id": "string",
-      "request_id": "string",
-      "type": "init",
-      "source": "string",
-      "data": "string"
-    }
-  ],
-  "session_id": "string",
-  "request_id": "string"
-}`;
-
-export function EndpointMetadata() {
-  return (
-    <ApiEndpoint
-      metadata={{
-        description: (
-          <>
-            Executes a specified action. <br /> It is similar to /chat but it
-            only handles transaction requests. It is designed to be used without
-            history context.
-          </>
-        ),
-        method: "POST",
-        origin: "https://nebula-api.thirdweb.com",
-        path: "/execute",
-        request: {
-          bodyParameters: [
-            {
-              description: "The message to be processed.",
-              example: "Hello",
-              name: "message",
-              required: true,
-              type: "string",
-            },
-            {
-              description: "Whether to stream the response or not",
-              example: false,
-              name: "stream",
-              required: false,
-              type: "boolean",
-            },
-            {
-              description:
-                "The session ID to associate with the message. If not provided, a new session will be created.",
-              example: "3fa85f64-5717-4562-b3fc-2c963f66afa6",
-              name: "session_id",
-              required: false,
-              type: "string",
-            },
-            nebulaContextParameter,
-          ],
-          headers: [nebulaSecretKeyHeaderParameter],
-          pathParameters: [],
-        },
-        responseExamples: {
-          200: response200Example,
-          401: nebulaAPI401Response,
-          422: nebulaAPI422Response,
-        },
-        title: "Execute Action",
-      }}
-    />
-  );
-}
---FILE---
@@ -1,3 +0,0 @@
-import { EndpointMetadata } from './EndpointMetadata';
-
-<EndpointMetadata />
\ No newline at end of file
---FILE---
@@ -1,32 +0,0 @@
-import { ApiEndpoint } from "@/components/Document/APIEndpointMeta/ApiEndpoint";
-import {
-  nebulaAPI401Response,
-  nebulaAPI422Response,
-  nebulaFullSessionResponse,
-  nebulaSecretKeyHeaderParameter,
-  nebulaSessionIdPathParameter,
-} from "../common";
-
-export function EndpointMetadata() {
-  return (
-    <ApiEndpoint
-      metadata={{
-        description: "Get details of a session by ID",
-        method: "GET",
-        origin: "https://nebula-api.thirdweb.com",
-        path: "/session/{session_id}",
-        request: {
-          bodyParameters: [],
-          headers: [nebulaSecretKeyHeaderParameter],
-          pathParameters: [nebulaSessionIdPathParameter],
-        },
-        responseExamples: {
-          200: nebulaFullSessionResponse,
-          401: nebulaAPI401Response,
-          422: nebulaAPI422Response,
-        },
-        title: "Get Session",
-      }}
-    />
-  );
-}
---FILE---
@@ -1,3 +0,0 @@
-import { EndpointMetadata } from './EndpointMetadata';
-
-<EndpointMetadata />
\ No newline at end of file
---FILE---
@@ -1,40 +0,0 @@
-import { ApiEndpoint } from "@/components/Document/APIEndpointMeta/ApiEndpoint";
-import {
-  nebulaAPI401Response,
-  nebulaSecretKeyHeaderParameter,
-} from "../common";
-
-const response200Example = `\
-{
-  "result": [
-    {
-      "id": "3fa85f64-5717-4562-b3fc-2c963f66afa6",
-      "title": "string",
-      "created_at": "2025-01-08T10:52:40.293Z",
-      "updated_at": "2025-01-08T10:52:40.293Z"
-    }
-  ]
-}`;
-
-export function EndpointMetadata() {
-  return (
-    <ApiEndpoint
-      metadata={{
-        description: "Fetches a list of all available sessions.",
-        method: "GET",
-        origin: "https://nebula-api.thirdweb.com",
-        path: "/session/list",
-        request: {
-          bodyParameters: [],
-          headers: [nebulaSecretKeyHeaderParameter],
-          pathParameters: [],
-        },
-        responseExamples: {
-          200: response200Example,
-          401: nebulaAPI401Response,
-        },
-        title: "List Sessions",
-      }}
-    />
-  );
-}
---FILE---
@@ -1,3 +0,0 @@
-import { EndpointMetadata } from './EndpointMetadata';
-
-<EndpointMetadata />
\ No newline at end of file
---FILE---
@@ -1,52 +0,0 @@
-import { createMetadata } from "@doc";
-
-export const metadata = createMetadata({
-	image: {
-		title: "API Reference",
-		icon: "nebula",
-	},
-	title: "thirdweb Nebula API Reference",
-	description:
-		"Explore the thirdweb Nebula API reference to unlock the most powerful AI to interact with the blockchain and start building AI powered web3 apps.",
-});
-
-# Nebula API Reference
-
-Nebula provides a conversational interface to interact with blockchain data and services, and access to thirdweb tools.
-
-
-## Base URL
-
-All API requests should be made to:
-
-```bash
-https://nebula-api.thirdweb.com
-```
-
-## Authentication
-
-All API endpoints require authentication using the thirdweb secret key. [Learn how to obtain a secret key.](/nebula/get-started).
-
-Include this key in your request headers:
-
-```bash
-x-secret-key: YOUR_THIRDWEB_SECRET_KEY
-```
-
-Example curl with authentication:
-```bash
-curl -X POST https://nebula-api.thirdweb.com/chat \
-  -H "Content-Type: application/json" \
-  -H "x-secret-key: YOUR_THIRDWEB_SECRET_KEY" \
-  -d '{
-    "message": "send 0.0001 ETH on sepolia to vitalik.eth",
-    "user_id": "default-user",
-    "stream": false,
-  }'
-```
-
-
-
-
-
-
---FILE---
@@ -1,41 +0,0 @@
-import { ApiEndpoint } from "@/components/Document/APIEndpointMeta/ApiEndpoint";
-import {
-  nebulaAPI401Response,
-  nebulaAPI422Response,
-  nebulaContextParameter,
-  nebulaFullSessionResponse,
-  nebulaSecretKeyHeaderParameter,
-  nebulaSessionIdPathParameter,
-} from "../common";
-
-export function EndpointMetadata() {
-  return (
-    <ApiEndpoint
-      metadata={{
-        description: "Update session details like title, context, etc.",
-        method: "PUT",
-        origin: "https://nebula-api.thirdweb.com",
-        path: "/session/{session_id}",
-        request: {
-          bodyParameters: [
-            {
-              description: "Set a custom title for the session.",
-              name: "title",
-              required: false,
-              type: "string",
-            },
-            nebulaContextParameter,
-          ],
-          headers: [nebulaSecretKeyHeaderParameter],
-          pathParameters: [nebulaSessionIdPathParameter],
-        },
-        responseExamples: {
-          200: nebulaFullSessionResponse,
-          401: nebulaAPI401Response,
-          422: nebulaAPI422Response,
-        },
-        title: "Update Session",
-      }}
-    />
-  );
-}
---FILE---
@@ -1,3 +0,0 @@
-import { EndpointMetadata } from './EndpointMetadata';
-
-<EndpointMetadata />
\ No newline at end of file
---FILE---
@@ -1,65 +0,0 @@
-import { Details } from "@doc";
-
-# Nebula FAQs
-
-<Details summary="What underlying model does Nebula use?"> 
-During Alpha, we are primarily testing the t0 model while conducting limited trials of the upcoming t1 model. 
-The t0 model utilizes a mixture-of-agents architecture. We are targeting an early Q2 launch for t1, and will 
-provide additional details around launch. 
-</Details>
-
-<Details summary="Does Nebula support ________ chain?"> 
-Nebula supports reading and writing capabilities on any EVM-compatible chain. [View the chainlist](https://thirdweb.com/chainlist) for all supported chains.
-</Details>
-
-<Details summary="Does Nebula support multiple languages?"> 
-Yes, you may ask Nebula questions in any spoken language.
-</Details>
-
-<Details summary="How can I make Nebula play a certain character better?"> 
-1. Define the Role Clearly: Specify the character’s role and behavior in your prompt. 
-    
-    Example, “You are an assistant embedded in a blockchain application, designed to provide insights and execute transactions without introducing yourself.”
-
-2. Avoid phrases that suggest personality traits or self-awareness: Use Contextual Instructions and add specific instructions to avoid unnecessary introductions.
-
-    Example, “Respond directly to queries without stating your identity or greeting users.”
-
-3. Set Output Expectations: Guide the format of responses.
-
-    Example, “Provide concise answers or actions based on the user’s input without additional commentary.”
-
-4. Preload Context: Use Nebula’s context filters to scope responses within a specific domain (e.g., blockchain data or transactions) and avoid generic replies.
-
-5. Session Handling: Utilize Nebula’s session handling feature to maintain relevant context throughout interactions, ensuring responses align with the established character behavior.
-</Details>
-
-<Details summary="How can I improve upon Nebula's responses?"> 
-We recommend using [context filters](/nebula/key-concepts/context-filters) to improve relevant responses. You may also modify hyperparameters such as temperature, top-p, 
-and more using the OpenAI API. Learn more about our [OpenAI API integration](/nebula/plugins/openai).
-</Details>
-
-<Details summary="Which contracts does Nebula support?"> 
-Nebula supports the read and write context of any verified contract or any contract on the thirdweb dashboard. 
-For deploying through Nebula, supported contracts include [Token - ERC20](https://thirdweb.com/thirdweb.eth/TokenERC20), 
-[NFT Collection - ERC721](https://thirdweb.com/thirdweb.eth/TokenERC721), [Edition - ERC1155](https://thirdweb.com/thirdweb.eth/TokenERC1155), 
-and [Split](https://thirdweb.com/thirdweb.eth/Split) contracts.
-
-If you have a published contract you would like to enable for deployment through Nebula, please [contact us](https://thirdweb.com/contact-us). 
-</Details>
-
-<Details summary="Does Nebula have memory from past conversations?"> 
-Nebula retains memory within the confines of a session. [Learn more about sessions](/nebula/key-concepts/sessions).
-</Details>
-
-<Details summary="What is the context size of Nebula?"> 
-The context size or window is 128k tokens or approximately 96,000 words which may vary depending on the specific language and text characteristics.
-</Details>
-
-<Details summary="Will Nebula be open source?"> 
-Nebula is not currently open source. We are exploring open sourcing Nebula in the future.
-</Details>
-
-<Details summary="Can Nebula be used in a stateless manner?"> 
-Depending on the use case, Nebula can be used in a stateless manner by not reusing the same session. Nebula learns from each session, so having more contextual requests will be beneficial and are recommended.
-</Details>
---FILE---
@@ -1,184 +0,0 @@
-import { Step, Steps, DocImage, Callout, createMetadata } from "@doc";
-import NewProject from "../assets/new-project.png";
-import KeysSetup from "../assets/keys.png";
-
-export const metadata = createMetadata({
-	image: {
-		title: "Get Started",
-		icon: "nebula",
-	},
-	title: "Get started with thirdweb Nebula: Set up Guide",
-	description:
-		"How to start building web3 capable apps with thirdweb Nebula, the most powerful AI to interact with the blockchain.",
-});
-
-
-# Get Started
-
-Learn how to get set up and started with the Nebula API to successfully prepare and enable a connected user to sign a transfer .
-
-## Prerequisites
-
-Before you begin, ensure you have the following:
-
-- A thirdweb account 
-- A blockchain wallet for executing transactions
-- Node.js and npm or yarn installed on your system
-
-## Obtain Client ID & Secret Key
-
-<Steps>
-
-<Step title="Create project">
-
-Navigate to the [projects dashboard](https://thirdweb.com/) and create a new project.
-
-<DocImage src={NewProject} alt="Create a new project"/>
-  
-</Step>
-
-<Step title="Obtain keys">
-
-Setup your project and obtain your client ID and secret key. Please note your secret key somewhere safe as it is not recoverable.
-
-<Callout variant="warning" title="Client Id vs Secret Key">
-Client Id is used for client side usage and is restricted by the domain restrictions you set on your API key, it is a public identifier which can be used on the frontend safely.
-
-Secret key is used for server side or script usage and is not restricted by the domain restrictions. Never expose your secret key in client side code.
-</Callout>
-
-<DocImage  src={KeysSetup} alt="Obtain keys"/>
-
-</Step>
-
-</Steps>
-
-## Setup API (TypeScript SDK)
-
-<Steps>
-
-<Step title="Install SDK">
-
-Install the TypeScript SDK
-
-```bash
-npm install thirdweb
-```
-</Step>
-
-<Step title="Environment Variables">
-
-Setup environmental variables. 
-
-<Callout variant="warning" title="Storing Secret Keys">
-  Ensure you keep your secret key safe and do not expose it in your codebase. We recommend using a 
-  secret key manager such as [AWS Secret Manager](https://aws.amazon.com/secrets-manager/) or [Google Secret Manager](https://cloud.google.com/secret-manager).
-</Callout>
-
-```jsx
-THIRDWEB_SECRET_KEY=your_thirdweb_secret_key
-```
-</Step>
-
-<Step title="Import Libraries">
-
-Import required libraries from thirdweb.
-
-```jsx
-import {
-    createThirdwebClient,
-  prepareTransaction,
-  sendTransaction,
-  privateKeyToAccount,
-} from "thirdweb";
-```
-</Step>
-
-<Step title="Create Function to Handle Response">
-This function processes the API's response and executes blockchain transactions.
-
-```jsx
-import { generateAccount } from "thirdweb/wallets";
-
-async function handleNebulaResponse(response) {
-  const client = createThirdwebClient({
-    secretKey: process.env.THIRDWEB_SECRET_KEY,
-  });
-
-  // You can use any wallet- see https://portal.thirdweb.com/typescript/v5/supported-wallets
-  const account = await generateAccount({ client });
-
-  if (response.actions && response.actions.length > 0) {
-    const action = response.actions[0];
-    const txData = JSON.parse(action.data);
-
-    try {
-      const transaction = prepareTransaction({
-        to: txData.to,
-        data: txData.data,
-        value: BigInt(txData.value),
-        chain: txData.chainId,
-        client,
-      });
-
-      const result = await sendTransaction({
-        transaction,
-        account,
-      });
-
-      console.log("Transaction Successful:", result);
-      return result;
-    } catch (error) {
-      console.error("Error executing transaction:", error);
-      throw error;
-    }
-  }
-}
-```
-</Step>
-
-<Step title="Call Nebula API">
-
-Send a request to the Nebula API to interpret your natural language command and retrieve the transaction details.
-
-```jsx
-const response = await fetch("https://nebula-api.thirdweb.com/chat", {
-  method: "POST",
-  headers: {
-    "Content-Type": "application/json",
-    "x-secret-key": process.env.THIRDWEB_SECRET_KEY,
-  },
-  body: JSON.stringify({
-    message: "send 0.001 ETH on Sepolia to vitalik.eth",
-    execute_config: {
-      mode: "client",
-      signer_wallet_address: "0xYourWalletAddress",
-    },
-  }),
-});
-
-const data = await response.json();
-await handleNebulaResponse(data);
-```
-</Step>
-
-<Step title="Example Response">
-
-The response from the API will contain the transaction details.
-
-```jsx
-Transaction Successful: {
-  transactionHash: "0x123abc...",
-  blockNumber: 1234567,
-  ...
-}
-```
-</Step>
-
-Congratulations! You have successfully set up the Nebula API and executed a transaction using the thirdweb SDK.
-</Steps>
-
-### Additional Resources
-
-- [Nebula API Documentation](https://portal.thirdweb.com/nebula/api-reference)
-- [thirdweb SDK Documentation](https://portal.thirdweb.com/typescript/v5)
\ No newline at end of file
---FILE---
@@ -1,5 +0,0 @@
-# Chat & Execute endpoints
-
-The `/chat` endpoint is used for **natural language interactions** with the AI. It allows users to ask questions, get explanations, or retrieve blockchain-related insights, and execute transactions.
-
-The `/execute` endpoint is used for **triggering actual blockchain transactions** through AI-generated execution logic. This endpoint **performs actions** on-chain and is designed to be used without historical context. 
---FILE---
@@ -1,24 +0,0 @@
-# Context Filters
-
-Context filters help control what blockchain data the AI uses to generate responses. 
-
-You can specify:
-
-- Chain IDs – Choose which blockchain networks to pull data from.
-- Wallet Address – Focus on a specific wallet’s transactions, balances, and interactions.
-
-Benefits: 
-
-- **More relevant answers:** AI focuses only on the data you care about.
-- **Enable Scope**: Keep results relevant to networks and wallets specified.
-
-Example,
-
-```jsx
-{
-  "context": {
-    "chain_ids": ["1"],  // Ethereum network
-    "wallet_address": "0x123...abc"  // Specific wallet to analyze
-  }
-}
-```
\ No newline at end of file
---FILE---
@@ -1,19 +0,0 @@
-# Execute Configuration
-
-Configure transaction execution behavior using the execute config:
-
-```json
-{
-  "execute_config": {
-    "mode": "client",
-    "signer_wallet_address": "0x..."
-  }
-}
-```
-
-Parameters:
-
-- `mode`: Execution mode (currently supports "client")
-- `signer_wallet_address`: Wallet address for transaction signing
-
-When mode is "client", Nebula returns an unsigned transaction for local wallet signing.
\ No newline at end of file
---FILE---
@@ -1,134 +0,0 @@
-import { DocImage } from '@doc';
-import StreamedResponse from "../../assets/streamed-response.png";
-
-# Response Handling
-
-## Streamed vs non-streamed responses
-
-- **Streaming Responses**: This method streams data in real-time, providing immediate feedback as the response is generated. Set the `stream` parameter to `true` in your request, the API delivers responses via Server-Sent Events (SSE).
-- **Non-Streaming Responses**: When the `stream` parameter is set to `false`, the API returns the complete response in a single JSON payload after processing is complete.
-
-<DocImage src={StreamedResponse} />
-
-For `stream:true`, you'll need to handle the following event types:
-
-- `init`: Initializes the stream and provides session information
-- `presence`: Provides backend status updates about worker processing
-- `action`: Contains blockchain transaction or action data
-- `delta`: Contains chunks of the response message text
-- `error`: Contains error information if something goes wrong
-
-
-**Example SSE Stream:**
-
-```jsx
-event: init
-data: {
-  "session_id": "f4b45429-9570-4ee8-8c8f-8b267429915a",
-  "request_id": "9efc7f6a-8576-4d9c-8603-f6c72aa72164",
-  "type": "init",
-  "source": "user",
-  "data": ""
-}
-
-event: presence
-data: {
-  "session_id": "f4b45429-9570-4ee8-8c8f-8b267429915a",
-  "request_id": "9efc7f6a-8576-4d9c-8603-f6c72aa72164",
-  "type": "presence",
-  "source": "executor",
-  "data": "Performing function execution: ExecuteNativeTransferClientSigning"
-}
-
-event: action
-data: {
-  "session_id": "f4b45429-9570-4ee8-8c8f-8b267429915a",
-  "request_id": "9efc7f6a-8576-4d9c-8603-f6c72aa72164",
-  "type": "sign_transaction",
-  "source": "executor",
-  "data": "{\"chainId\": 11155111, \"to\": \"0xd8dA6BF26964aF9D7eEd9e03E53415D37aA96045\", \"data\": \"0x\", \"value\": \"0x5af3107a4000\"}"
-}
-
-event: delta
-data: {"v": "To send 0.0001 ETH on the Sepolia network"}
-
-event: delta
-data: {"v": " to the address associated with"}
-```
-**JavaScript Example for handling streams:**
-
-```jsx
-const eventSource = new EventSource("/chat", {
-  headers: {
-    "x-secret-key": "YOUR_THIRDWEB_SECRET_KEY",
-  },
-});
-
-let messageText = "";
-
-eventSource.addEventListener("init", (event) => {
-  const data = JSON.parse(event.data);
-  console.log("Stream initialized:", data);
-});
-
-eventSource.addEventListener("presence", (event) => {
-  const data = JSON.parse(event.data);
-  console.log("Backend status:", data.data);
-});
-
-eventSource.addEventListener("action", (event) => {
-  const data = JSON.parse(event.data);
-  console.log("Received action:", data);
-  if (data.type === "sign_transaction") {
-    // Handle transaction signing
-    handleTransaction(data);
-  }
-});
-
-eventSource.addEventListener("delta", (event) => {
-  const data = JSON.parse(event.data);
-  messageText += data.v;
-  console.log("Current message:", messageText);
-});
-
-eventSource.addEventListener("error", (event) => {
-  const error = JSON.parse(event.data);
-  console.error("Error:", error);
-  eventSource.close();
-});
-```
-## Response Format
-
-By default, responses are returned as JSON Objects. You may optionally specify the desired response format using the `response_format` parameter. 
-
-- **JSON Object**: To receive the response as a JSON object, set `response_format` to `{ "type": "json_object" }`.
-- **JSON Schema**: For responses adhering to a specific JSON schema, set `response_format` to `{ "type": "json_schema", "json_schema": { ... } }`, where you define the desired schema structure.
-
-Example with `json_schema` format,
-
-```jsx
-curl -X POST https://nebula-api.thirdweb.com/chat \
--H "Content-Type: application/json" \
--H "x-secret-key: ...." \
--d '{
-  "message": "what is the balance of eimanabdel.eth on contract 0xddC761FEb956Caf62dfa1c8b42e9f33Df424715A on sepolia",
-  "stream": false,
-  "response_format": {
-    "type": "json_schema",
-    "json_schema": {
-      "type": "object",
-      "properties": {
-        "ens_name": {
-          "type": "string",
-          "description": "The ENS name being queried"
-        },
-        "balance": {
-          "type": "integer",
-          "description": "The balance of the address on the specified contract"
-        }
-      },
-      "required": ["ens_name", "balance"]
-    }
-  }
-}'
-```
\ No newline at end of file
---FILE---
@@ -1,15 +0,0 @@
-
-# Sessions
-
-Sessions are a way to maintain context across multiple interactions with a user. Since LLMs are stateless by default, sessions help simulate continuity. 
-
-- Sessions are created automatically when calling `/chat` without a `session_id` or can be created explicitly by calling the `/session` endpoint.
-- Sessions can be managed through the following endpoints:
-    - [Create Session](/nebula/api-reference/create-session)
-    - [Get Session](/nebula/api-reference/get-session)
-    - [Clear Session](/nebula/api-reference/clear-session)
-    - [Update Session](/nebula/api-reference/update-session)
-    - [Delete Session](/nebula/api-reference/delete-session)
-    - [List Sessions](/nebula/api-reference/list-sessions)
-
-- Sessions persist your conversation history, custom configurations for blockchain data, and thirdweb tools interactions.
---FILE---
@@ -1,21 +0,0 @@
-import { createMetadata } from "@doc";
-import { DocLayout } from "@/components/Layouts/DocLayout";
-import { sidebar } from "./sidebar";
-
-export default async function Layout(props: { children: React.ReactNode }) {
-  return (
-    <DocLayout editPageButton={true} sideBar={sidebar}>
-      {props.children}
-    </DocLayout>
-  );
-}
-
-export const metadata = createMetadata({
-  description:
-    "thirdweb Nebula Docs : explore the Nebula API Reference and unlock the most powerful AI to interact with the blockchain yet.",
-  image: {
-    icon: "nebula",
-    title: "Nebula Docs",
-  },
-  title: "thirdweb Nebula Documentation",
-});
---FILE---
@@ -1,93 +0,0 @@
-import { OpenSourceCard, Callout } from "@doc";
-
-# Get Started
-
-Learn how to get started with the thirdweb MCP server.
-
-### Prerequisites
-
-- Python 3.10 or higher
-- uv
-
-### Run with uvx
-```bash
-THIRDWEB_SECRET_KEY=... \
-    uvx thirdweb-mcp
-```
-
-### Install and run with pipx
-
-```bash
-pipx install thirdweb-mcp
-
-THIRDWEB_SECRET_KEY=... \
-    thirdweb-mcp
-```
-
-### Install from source
-
-```bash
-git clone https://github.com/thirdweb-dev/ai.git thirdweb-ai
-cd thirdweb-ai/python/thirdweb-mcp
-uv sync
-```
-
-## Configuration
-
-The thirdweb MCP server requires configuration based on which services you want to enable:
-
-1. **thirdweb Secret Key**: Required for Nebula and Insight services. Obtain from the [thirdweb dashboard](https://thirdweb.com/dashboard).
-2. **Chain IDs**: Blockchain network IDs to connect to (e.g., 1 for Ethereum mainnet, 137 for Polygon).
-3. **Engine Configuration**: If using the Engine service, you'll need the Engine URL and authentication JWT.
-
-You can provide these through command-line options or environment variables.
-
-## Usage
-
-### Command-line options
-
-```bash
-# Basic usage with default settings (stdio transport with Nebula and Insight)
-THIRDWEB_SECRET_KEY=... thirdweb-mcp 
-
-# Using SSE transport on a custom port
-THIRDWEB_SECRET_KEY=... thirdweb-mcp --transport sse --port 8080
-
-# Enabling all services with specific chain IDs
-THIRDWEB_SECRET_KEY=... thirdweb-mcp --chain-id 1 --chain-id 137 \
-    --engine-url YOUR_ENGINE_URL \
-    --engine-auth-jwt YOUR_ENGINE_JWT \ 
-    --engine-backend-wallet-address YOUR_ENGINE_BACKEND_WALLET_ADDRESS
-```
-
-### Environment variables
-
-You can also configure the MCP server using environment variables:
-
-- `THIRDWEB_SECRET_KEY`: Your thirdweb API secret key
-- `THIRDWEB_ENGINE_URL`: URL endpoint for thirdweb Engine service
-- `THIRDWEB_ENGINE_AUTH_JWT`: Authentication JWT token for Engine
-- `THIRDWEB_ENGINE_BACKEND_WALLET_ADDRESS`: Wallet address for Engine backend
-
-## Available Services
-
-### Nebula
-
-Autonomous onchain execution and analysis:
-- Analyze smart contract code
-- Contract interactions and deployments
-- Autonomous onchain tasks execution
-
-### Insight
-
-Offers blockchain data analysis capabilities:
-- Query on-chain data across multiple networks
-- Analyze transactions, blocks, and smart contract events
-- Monitor wallet activities and token movements
-
-### Engine
-
-Integrates with thirdweb's backend infrastructure:
-- Deploy smart contracts
-- Interact with deployed contracts
-- Manage wallet connections and transactions
\ No newline at end of file
---FILE---
@@ -1,31 +0,0 @@
-# Claude Desktop
-
-Learn how to add the MCP server to Claude Desktop:
-
-1. Install the MCP: `pipx install thirdweb-mcp`
-
-2. Create or edit the Claude Desktop configuration file at:
-   - macOS: `~/Library/Application Support/Claude/claude_desktop_config.json`
-   - Windows: `%APPDATA%\Claude\claude_desktop_config.json`
-   - Linux: `~/.config/Claude/claude_desktop_config.json`
-
-3. Add the following configuration:
-
-   ```json
-   {
-     "mcpServers": {
-       "thirdweb-mcp": {
-         "command": "thirdweb-mcp",
-         "args": [], // add `--chain-id` optionally
-         "env": {
-           "THIRDWEB_SECRET_KEY": "your thirdweb secret key from dashboard",
-           "THIRDWEB_ENGINE_URL": "(OPTIONAL) your engine url",
-           "THIRDWEB_ENGINE_AUTH_JWT": "(OPTIONAL) your engine auth jwt",
-           "THIRDWEB_ENGINE_BACKEND_WALLET_ADDRESS": "(OPTIONAL) your engine backend wallet address",           
-         },
-       }
-     }
-   }
-   ```
-
-4. Restart Claude Desktop for the changes to take effect.
\ No newline at end of file
---FILE---
@@ -1,15 +0,0 @@
-
-### MCP Clients
-
-Learn how to integrate the thirdweb MCP server with various clients.
-
-This server can be integrated with any client that supports the Model Context Protocol:
-
-1. Run the MCP server with the appropriate configuration
-2. Connect your MCP client to the server using the selected transport (stdio or SSE)
-3. Access thirdweb services through the exposed MCP tools
-
-
-#### References
-
-[thirdweb-mcp references](https://github.com/thirdweb-dev/ai/tree/main/python/thirdweb-mcp)
---FILE---
@@ -1,100 +0,0 @@
-import { WalletIcon, FileIcon, MessageCircleIcon, BracesIcon, BotIcon, BlocksIcon } from "lucide-react";
-import { DocImage, createMetadata, FeatureCard, GithubTemplateCard, Stack, Grid, ArticleCard, ArticleIconCard } from "@doc";
-import NebulaDiagram from "./assets/nebula-diagram.png";
-import SupportedChains from "../_images/supported-chains.png";
-import { ExternalLink } from "lucide-react";
-
-export const metadata = createMetadata({
-	image: {
-		title: "Nebula Documentation",
-		icon: "nebula",
-	},
-	title: "thirdweb Nebula Documentation",
-	description:
-		"thirdweb Nebula Docs : explore the Nebula API Reference and unlock the most powerful AI to interact with the blockchain & build AI powered web3 apps.",
-});
-
-# Nebula
-
-Nebula is a natural language model with improved blockchain reasoning, autonomous transaction capabilities, and real-time access to the blockchain. [Learn more about Nebula.](https://blog.thirdweb.com/introducing-nebula-a-powerful-blockchain-model-to-read-write-and-reason-onchain/)
-
-Nebula is currently live in Beta. 
-
-<Stack>
-<ArticleIconCard
-	title="Try Nebula live"
-	icon={ExternalLink}
-	href="https://nebula.thirdweb.com"
-/>
-</Stack>
-
-## Nebula API
-
-<DocImage src={NebulaDiagram} />
-
-## Features
-
-<div
-	className="my-4 grid gap-2 md:grid-cols-2 lg:grid-cols-2 "
->
-	<FeatureCard
-		title="Proprietary Blockchain Model"
-		description="Trained on every EVM network and 1M+ contracts"
-		iconUrl={<FileIcon />}
-	/>
-
-	<FeatureCard
-		title="Execute Transactions"
-		description="Deploy contracts, send transactions, and more with natural language"
-		iconUrl={<MessageCircleIcon />}
-	/>
-
-	<FeatureCard
-		title="Wallet Integration"
-		description="Connect with over 500+ EOAs, in-app wallets, and smart wallets with session keys"
-		iconUrl={<WalletIcon />}
-	/>
-
-	<FeatureCard
-		title="Framework Integration"
-		description="Integrate with popular AI orchestration frameworks"
-		iconUrl={<BlocksIcon />}
-	/>
-</div>
-
-## Video Tutorials
-
-<Grid>
-
-<ArticleCard
-	title="Blockchain Explorer"
-	description="Learn how to use Nebula to create an AI-powered block explorer"
-	href="https://www.youtube.com/watch?v=vBooJytkXa4&t=596s"
-/>
-
-<ArticleCard
-	title="Telegram AI Bot"
-	description="Learn how to use Nebula to deploy contracts and transact on Telegram"
-	href="https://www.youtube.com/watch?v=xrm0emiRGMk&t=1s"
-/>
-
-</Grid>
-
-## Templates
-
-<Grid>
-
-<GithubTemplateCard title="Bouncer Eliza Agent" href="https://github.com/thirdweb-example/bouncer-eliza-agent" />
-<GithubTemplateCard title="Block Explorer" href="https://github.com/thirdweb-example/nebula-block-explorer" />
-<GithubTemplateCard title="ERC-20 Token Deployer" href="https://github.com/thirdweb-example/erc20-token-deployer" />
-
-</Grid>
-
-## Supported Chains
-Nebula is supported on every EVM compatible chain. To view the full list, visit [thirdweb chainlist](https://thirdweb.com/chainlist?service=nebula).
-
-<DocImage src={SupportedChains} />
-
-
-
-
---FILE---
@@ -1,106 +0,0 @@
-import { Callout, OpenSourceCard, Step, Steps, DocImage, createMetadata } from '@doc'
-import NewProject from "../../assets/new-project.png";
-import KeysSetup from "../../assets/keys.png";
-
-export const metadata = createMetadata({
-	image: {
-		title: "Eliza x Nebula",
-		icon: "nebula",
-	},
-	title: "Integrate ElizaOS x thirdweb Nebula",
-	description:
-		"Learn about how you can unlock advanced AI capabilities for your app with thirdweb Nebula and Eliza Integration.",
-});
-
-# Eliza
-
-Eliza is a simple, fast, and lightweight AI agent framework to build flexible, scalable, and secure conversational agents.
-
-With the thirdweb plugin, you can easily integrate Nebula into an AI agent built with Eliza to provide increasingly accurate read, write, and reasoning capabilities to blockchain-related prompts:
-
-<OpenSourceCard
-title="Nebula Plugin"
-href="https://github.com/elizaOS/eliza/tree/main/packages/plugin-thirdweb"/>
-
-
-## Prerequisites
-
-- Create a thirdweb account
-- Node.js 23+ and pnpm 9+ installed
-
-## Obtain Client ID & Secret Key
-
-<Steps>
-
-<Step title="Create project">
-
-Navigate to the [projects dashboard](https://thirdweb.com/) and create a new project.
-
-<DocImage src={NewProject} alt="Create a new project"/>
-  
-</Step>
-
-<Step title="Obtain keys">
-
-Setup your project and obtain your client ID and secret key. Please note your secret key somewhere safe as it is not recoverable.
-
-<Callout variant="warning" title="Client Id vs Secret Key">
-Client Id is used for client side usage and is restricted by the domain restrictions you set on your API key, it is a public identifier which can be used on the frontend safely.
-
-Secret key is used for server side or script usage and is not restricted by the domain restrictions. Never expose your secret key in client side code.
-</Callout>
-
-<DocImage  src={KeysSetup} alt="Obtain keys"/>
-
-</Step>
-
-</Steps>
-
-## Setup Eliza Starter
-
-If you have not created a project with Eliza, it is recommended to start with the Eliza Starter repository:
-
-<Steps>
-<Step title="Clone Starter">
-<Callout variant='info' title='Version'>
-The Nebula plugin is only available on version 0.1.8 of Eliza and above and is available by default.
-</Callout>
-
-Clone the starter repository
-
-```bash
-git clone https://github.com/elizaos/eliza-starter.git
-```
-</Step>
-
-<Step title="Environment Variables">
-Create a .env file and add your secret key and any other environmental variables:
-
-```bash
-THIRDWEB_SECRET_KEY=your_secret_key
-```
-
-<Callout variant="warning" title="Client Id vs Secret Key">
-Client Id is used for client side usage and is restricted by the domain restrictions you set on your API key, it is a public identifier which can be used on the frontend safely.
-
-Secret key is used for server side or script usage and is not restricted by the domain restrictions. Never expose your secret key in client side code.
-</Callout>
-</Step>
-
-<Step title="Install Dependencies">
-```bash
-pnpm i
-```
-</Step>
-
-<Step title="Start Eliza">
-```bash
-pnpm start
-```
-</Step>
-
-</Steps>
-
-### Additional Resources
-
-- [Eliza Documentation](https://elizaos.github.io/eliza/)
\ No newline at end of file
---FILE---
@@ -1,52 +0,0 @@
-import { createMetadata } from "@doc";
-
-export const metadata = createMetadata({
-	image: {
-		title: "OpenAI x Nebula",
-		icon: "nebula",
-	},
-	title: "Integrate OpenAI x thirdweb Nebula",
-	description:
-		"Learn about how you can unlock advanced AI capabilities for your app with thirdweb Nebula and OpenAI integration.",
-});
-
-# OpenAI
-
-### Chat Completions API
-
-Compatible with OpenAI’s Chat Completion API to process chat history and generate context-aware responses.
-
-```python
-from openai import OpenAI
-
-client = OpenAI(
-	base_url="https://nebula-api.thirdweb.com",
-	api_key="{{THIRDWEB_SECRET_KEY}}",
-)
-chat_completion = client.chat.completions.create(
-	model="t0",
-	messages=[{"role": "user", "content": "Hello Nebula!"}],
-	stream=False,
-    extra_body={ "context": { "wallet_address": "0x..." }}
-)
-
-print(chat_completion)
-```
-
-### Models API
-
-Compatible with OpenAI’s Models API to list out models used. 
-
-```python
-from openai import OpenAI
-
-# https://nebula-api.thirdweb.com/models
-
-client = OpenAI(
-    base_url="https://nebula-api.thirdweb.com/",
-    api_key="",
-)
-
-models = client.models.list()
-print(models)
-```
\ No newline at end of file
---FILE---
@@ -1,20 +0,0 @@
-import { createMetadata } from "@doc";
-
-export const metadata = createMetadata({
-	image: {
-		title: "Plugins & Integrations",
-		icon: "nebula",
-	},
-	title: "thirdweb Nebula Compatible AI Plugins",
-	description:
-		"Learn about AI plugins supported by thirdweb Nebula, such as OpenAI & Eliza.",
-});
-
-import { Callout } from '@doc'
-
-# Plugins
-
-- [OpenAI](/nebula/plugins/openai)
-- [Eliza](/nebula/plugins/eliza)
-
-We are actively adding more integrations, for any specific requests please [contact us](https://thirdweb.com/contact).
\ No newline at end of file
---FILE---
@@ -1,28 +0,0 @@
-import {createMetadata} from "@doc";
-
-export const metadata = createMetadata({
-	image: {
-		title: "Prompt Guide",
-		icon: "nebula",
-	},
-	title: "thirdweb Nebula Prompt Guide",
-	description:
-		"A comprehensive prompt guide to help you unlock the most powerful AI to interact with the blockchain & build AI powered web3 apps.",
-});
-
-# Prompt Guide
-
-Maximize the potential of Nebula. Whether you’re new to blockchain development or an experienced user, this document will help you craft prompts that fully leverage Nebula’s blockchain specific features.
-
-### Supported Actions
-
-| **Action**                  | **Description**                                                                  | **Examples**                                                                                                                                                                                                                              |
-|-----------------------------|----------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
-| **Bridge & Swap**          | Bridge and swap native currencies                   | • "Swap 1 USDC to 1 USDT on the Ethereum Mainnet"<br/>• "Bridge 0.5 ETH from Ethereum Mainnet to Polygon"<br/> |
-| **Transfer**               | Send native and ERC-20 currencies                    | • "Send 0.1 ETH to vitalik.eth"<br/>• "Transfer 1 USDC to saminacodes.eth on Base"<br/> |
-| **Deploy**                 | Deploy published contracts                                    | • "Deploy a Token ERC20 Contract with name "Hello World" and description "My Hello Contract" on Ethereum."<br/>• "Deploy a Split contract with two recipients."<br/>• "Deploy an ERC1155 Contract named 'Hello World' with description 'Hello badges on Ethereum'"<br/>|
-| **Understand**             | Retrieve information about smart contracts.                                       | • "What ERC standards are implemented by contract address 0x59325733eb952a92e069C87F0A6168b29E80627f on Ethereum?"<br/>• "What functions can I use to mint more of my contract's NFTs?"<br/>• "What is the total supply of NFTs on 0x8a90CAb2b38dba80c64b7734e58Ee1dB38B8992e?" |
-| **Interact**               | Query wallet balances, addresses, and token holdings.                            | • "How much ETH is in my wallet?"<br/>• "What is the wallet address of vitalik.eth?"<br/>• "Does my wallet hold USDC on Base?"                                                                                                         |
-| **Explore**                | Access blockchain-specific data.                                                 | • "What is the last block on zkSync?"<br/>• "What is the current gas price on Avalanche C-Chain?"<br/>• "Can you show me transaction details for 0xdfc450bb39e44bd37c22e0bfd0e5212edbea571e4e534d87b5cbbf06f10b9e04 on Optimism?"           |
-| **Research**               | Obtain details about tokens, their addresses, and current prices.                | • "What is the address of USDC on Ethereum?"<br/>• "Is there a UNI token on Arbitrum?"<br/>• "What is the current price of ARB?"                                                                                                       |
-| **Build**                  | Implement features using Web3 SDKs and tools.                                    | • "How can I add a connect wallet button to my web app? I want to support users connecting with both email/social wallets and MetaMask and use smart wallets."<br/>• "Can you show me how to claim an NFT from an ERC721 using TypeScript?"<br/>• "I have an ERC1155 contract from thirdweb. Can you show me how to generate and mint with a signature?" |
---FILE---
@@ -1,215 +0,0 @@
-import {
-  BlocksIcon,
-  BracesIcon,
-  CodeIcon,
-  ExternalLinkIcon,
-  KeyIcon,
-  MessageCircleQuestionIcon,
-  PencilRulerIcon,
-  RocketIcon,
-  WorkflowIcon,
-  WrenchIcon,
-} from "lucide-react";
-import type { SideBar } from "@/components/Layouts/DocLayout";
-import { NebulaSideIcon, TypeScriptIcon, UnityIcon } from "@/icons";
-
-export const sidebar: SideBar = {
-  links: [
-    {
-      href: "/nebula",
-      icon: <NebulaSideIcon />,
-      name: "Overview",
-    },
-    {
-      href: "/nebula/prompt-guide",
-      icon: <PencilRulerIcon />,
-      name: "Prompt Guide",
-    },
-    {
-      href: "https://nebula.thirdweb.com",
-      icon: <ExternalLinkIcon />,
-      name: "Playground",
-    },
-    {
-      separator: true,
-    },
-    {
-      isCollapsible: false,
-      links: [
-        {
-          href: "/nebula/get-started",
-          icon: <RocketIcon />,
-          name: "Get Started",
-        },
-        {
-          icon: <KeyIcon />,
-          links: [
-            {
-              href: "/nebula/key-concepts/chat-execute",
-              name: "Chat & Execute",
-            },
-            {
-              href: "/nebula/key-concepts/context-filters",
-              name: "Context Filters",
-            },
-            {
-              href: "/nebula/key-concepts/execute-configuration",
-              name: "Execute Config",
-            },
-            {
-              href: "/nebula/key-concepts/response-handling",
-              name: "Response Handling",
-            },
-            {
-              href: "/nebula/key-concepts/sessions",
-              name: "Sessions",
-            },
-          ],
-          name: "Key Concepts",
-        },
-        {
-          href: "/nebula/api-reference",
-          icon: <BracesIcon />,
-          links: [
-            {
-              expanded: true,
-              links: [
-                {
-                  href: "/nebula/api-reference/chat",
-                  name: "Send Message",
-                },
-                {
-                  href: "/nebula/api-reference/execute",
-                  name: "Execute Action",
-                },
-              ],
-              name: "Chat",
-            },
-            {
-              expanded: true,
-              links: [
-                {
-                  href: "/nebula/api-reference/list-session",
-                  name: "List Sessions",
-                },
-                {
-                  href: "/nebula/api-reference/get-session",
-                  name: "Get Session",
-                },
-                {
-                  href: "/nebula/api-reference/create-session",
-                  name: "Create Session",
-                },
-                {
-                  href: "/nebula/api-reference/update-session",
-                  name: "Update Session",
-                },
-                {
-                  href: "/nebula/api-reference/clear-session",
-                  name: "Clear Session",
-                },
-                {
-                  href: "/nebula/api-reference/delete-session",
-                  name: "Delete Session",
-                },
-              ],
-              name: "Session",
-            },
-          ],
-          name: "API Reference",
-        },
-        {
-          icon: <CodeIcon />,
-          links: [
-            {
-              href: "/references/typescript/v5/chat",
-              icon: <TypeScriptIcon />,
-              name: "Typescript",
-            },
-            {
-              href: "/dotnet/nebula/quickstart",
-              icon: <UnityIcon />,
-              name: "Unity",
-            },
-          ],
-          name: "SDK Reference",
-        },
-        {
-          href: "/nebula/plugins",
-          icon: <BlocksIcon />,
-          links: [
-            {
-              href: "/nebula/plugins/openai",
-              name: "OpenAI",
-            },
-            {
-              href: "/nebula/plugins/eliza",
-              name: "Eliza",
-            },
-          ],
-          name: "Plugins & Integrations",
-        },
-      ],
-      name: "Nebula (API)",
-    },
-    {
-      isCollapsible: false,
-      links: [
-        {
-          href: "/nebula/mcp-server/get-started",
-          icon: <RocketIcon />,
-          name: "Get Started",
-        },
-        {
-          icon: <WorkflowIcon />,
-          links: [
-            {
-              href: "/nebula/mcp-server/integrations/claude-desktop",
-              name: "Claude Desktop",
-            },
-            {
-              href: "/nebula/mcp-server/integrations/mcp-clients",
-              name: "MCP Clients",
-            },
-          ],
-          name: "Integrations",
-        },
-      ],
-      name: "MCP Server",
-    },
-    {
-      isCollapsible: false,
-      links: [
-        {
-          icon: <CodeIcon />,
-          links: [
-            {
-              href: "/nebula/tools/python-sdk/installation",
-              name: "Installation",
-            },
-            {
-              href: "https://github.com/thirdweb-dev/ai/tree/main/python/examples",
-              name: "Examples",
-            },
-          ],
-          name: "Python SDK",
-        },
-      ],
-      name: "Tools",
-    },
-    {
-      separator: true,
-    },
-    {
-      href: "/nebula/troubleshoot",
-      icon: <WrenchIcon />,
-      name: "Troubleshoot",
-    },
-    {
-      href: "/nebula/faqs",
-      icon: <MessageCircleQuestionIcon />,
-      name: "FAQs",
-    },
-  ],
-  name: "AI",
-};
---FILE---
@@ -1,2 +0,0 @@
-# Installation
-
---FILE---
@@ -1,50 +0,0 @@
-# Python SDK
-
-#### Installation
-
-```bash
-# Install core package with all framework adapters
-pip install "thirdweb-ai[all]"
-
-# Or install with specific framework adapters
-pip install "thirdweb-ai[openai]"    # For OpenAI Agents
-pip install "thirdweb-ai[langchain]" # For LangChain
-pip install "thirdweb-ai[agentkit]" # For Coinbase Agentkit
-pip install "thirdweb-ai[goat]" # For GOAT SDK
-# ... many more framework supported
-```
-
-See the list of [supported framework and installation guides](python/thirdweb-ai#install-with-framework-specific-adapters)
-
-#### Basic Usage
-
-```python
-from thirdweb_ai import Engine, Insight, Nebula, Tool
-
-# Initialize services
-insight = Insight(secret_key=...)
-nebula = Nebula(secret_key=...)
-engine = Engine(...)
-
-# Example: Create tools for AI agents
-tools = [
-    *insight.get_tools(),
-    *nebula.get_tools(),
-    *engine.get_tools(),
-    # Or pick an individual tool from the services
-]
-
-# Example: Framework integration (LangChain)
-from thirdweb_ai.adapters.langchain import get_langchain_tools
-langchain_tools = get_langchain_tools(tools)
-agent = create_tool_calling_agent(tools=langchain_tools, ...)
-
-# Example: Framework integration (OpenAI Agents)
-from thirdweb_ai.adapters.openai import get_openai_tools
-openai_tools = get_openai_tools(tools)
-agent = Agent(name="thirdweb Assistant", tools=tools)
-
-# see python/examples for other framework integration
-```
-
-More [information](python/thirdweb-ai)
\ No newline at end of file
---FILE---
@@ -1,3 +0,0 @@
-# Nebula Troubleshoot Guide
-
-For any issues you encounter while using Nebula, please [visit our support site](https://thirdweb.com/support).
\ No newline at end of file
---FILE---
@@ -51,10 +51,6 @@ const links = [
     href: "/insight",
     name: "Insight",
   },
-  {
-    href: "/nebula",
-    name: "Nebula",
-  },
   {
     href: "/vault",
     name: "Vault",
@@ -127,10 +123,6 @@ export const connectLinks: Array<{
 ] as const;
 
 const apisLinks = [
-  {
-    href: "/nebula/api-reference",
-    name: "Nebula",
-  },
   {
     href: "https://insight.thirdweb.com/reference",
     name: "Insight",
---FILE---
@@ -1,100 +0,0 @@
-import { Details, createMetadata } from "@doc";
-
-export const metadata = createMetadata({
-	title: "ThirdwebNebula | Thirdweb .NET SDK",
-	description:
-		"Instantiate Nebula to interact with a blockchain-powered AI assistant.",
-});
-
-# [Nebula AI](https://thirdweb.com/nebula) .NET Integration
-The last piece of the puzzle required to create .NET apps and games leveraging a blockchain-powered AI assistant or NPC that also has the power to fully execute transactions.
-
-## Read, Write, Reason.
-The best way to understand is to look at examples.
-
-We'll prepare some context for the AI - here, we'll generate a basic `PrivateKeyWallet` and upgrade it to a `SmartWallet` on Sepolia.
-```csharp
-// Prepare some context
-var myChain = 11155111; // Sepolia
-var mySigner = await PrivateKeyWallet.Generate(client);
-var myWallet = await SmartWallet.Create(mySigner, myChain);
-var myContractAddress = "0xe2cb0eb5147b42095c2FfA6F7ec953bb0bE347D8"; // DropERC1155
-var usdcAddress = "0x1c7D4B196Cb0C7B01d743Fbc6116a902379C7238"; // Sepolia USDC
-```
-
-A one liner creates a Nebula session.
-```csharp
-// Create a Nebula session
-var nebula = await ThirdwebNebula.Create(client);
-```
-
-You can **Chat** with Nebula. The Chat method accepts any `IThirdwebWallet` as an optional parameter, context will automatically be updated.
-```csharp
-// Chat, passing wallet context
-var response1 = await nebula.Chat(message: "What is my wallet address?", wallet: myWallet);
-Console.WriteLine($"Response 1: {response1.Message}");
-```
-
-You may also pass it smart contract context.
-```csharp
-// Chat, passing contract context
-var response2 = await nebula.Chat(
-    message: "What's the total supply of token id 0 for this contract?",
-    context: new NebulaContext(contractAddresses: new List<string> { myContractAddress }, chainIds: new List<BigInteger> { myChain })
-);
-Console.WriteLine($"Response 2: {response2.Message}");
-```
-
-You can have a full on conversation with it with our **Chat** override accepting multiple messages.
-```csharp
-// Chat, passing multiple messages and context
-var response3 = await nebula.Chat(
-    messages: new List<NebulaChatMessage>
-    {
-        new($"Tell me the name of this contract: {myContractAddress}", NebulaChatRole.User),
-        new("The name of the contract is CatDrop", NebulaChatRole.Assistant),
-        new("What's the symbol of this contract?", NebulaChatRole.User),
-    },
-    context: new NebulaContext(contractAddresses: new List<string> { myContractAddress }, chainIds: new List<BigInteger> { myChain })
-);
-Console.WriteLine($"Response 3: {response3.Message}");
-```
-
-Chatting is cool, but what if I just want it to _**do**_ things and stop talking so much?
-
-You can **Execute** transactions directly with a simple prompt.
-```csharp
-// Execute, this directly sends transactions
-var executionResult = await nebula.Execute("Approve 1 USDC to vitalik.eth", wallet: myWallet, context: new NebulaContext(contractAddresses: new List<string>() { usdcAddress }));
-if (executionResult.TransactionReceipts != null && executionResult.TransactionReceipts.Count > 0)
-{
-    Console.WriteLine($"Receipt: {executionResult.TransactionReceipts[0]}");
-}
-else
-{
-    Console.WriteLine($"Message: {executionResult.Message}");
-}
-```
-
-Similarly, **Execute** can take in multiple messages.
-```csharp
-// Batch execute
-var batchExecutionResult = await nebula.Execute(
-    new List<NebulaChatMessage>
-    {
-        new("What's the address of vitalik.eth", NebulaChatRole.User),
-        new("The address of vitalik.eth is 0xd8dA6BF26964aF8E437eEa5e3616511D7G3a3298", NebulaChatRole.Assistant),
-        new("Approve 1 USDC to them", NebulaChatRole.User),
-    },
-    wallet: myWallet,
-    context: new NebulaContext(contractAddresses: new List<string>() { usdcAddress })
-);
-if (batchExecutionResult.TransactionReceipts != null && batchExecutionResult.TransactionReceipts.Count > 0)
-{
-    Console.WriteLine($"Receipts: {JsonConvert.SerializeObject(batchExecutionResult.TransactionReceipts, Formatting.Indented)}");
-}
-else
-{
-    Console.WriteLine($"Message: {batchExecutionResult.Message}");
-}
-```
\ No newline at end of file
---FILE---
@@ -1,3 +0,0 @@
-# Nebula Troubleshoot Guide
-
-For any issues you encounter while using Nebula, please [visit our support site](https://thirdweb.com/support).
\ No newline at end of file
---FILE---
@@ -14,7 +14,6 @@ import { BridgeIcon } from "../icons/products/BridgeIcon";
 import { ConnectIcon } from "../icons/products/ConnectIcon";
 import { EngineIcon } from "../icons/products/EngineIcon";
 import { InsightIcon } from "../icons/products/InsightIcon";
-import { NebulaIcon } from "../icons/products/NebulaIcon";
 import { PlaygroundIcon } from "../icons/products/PlaygroundIcon";
 import { cn } from "../lib/utils";
 import DocsHeroDark from "./_images/docs-hero-dark.png";
@@ -148,12 +147,6 @@ function ReferenceSection() {
           iconClassName="text-muted-foreground"
           title="Bundler"
         />
-        <SDKCard
-          href="/nebula/api-reference"
-          icon={NebulaIcon} // TODO: actual openAPI docs
-          iconClassName="text-muted-foreground"
-          title="Nebula"
-        />
       </Grid>
     </section>
   );
@@ -194,16 +187,10 @@ function LearningResourcesSection() {
           icon={InsightIcon}
           title="Insight"
         />
-        <ArticleCardIndex
-          description="API interface for LLMs"
-          href="/nebula"
-          icon={NebulaIcon}
-          title="Nebula"
-        />
         <ArticleCardIndex
           description="Non-custodial key management service"
           href="/vault"
-          icon={NebulaIcon}
+          icon={InsightIcon}
           title="Vault"
         />
       </Grid>
---FILE---
@@ -21,5 +21,3 @@ export { ReactIcon } from "./sdks/ReactIcon";
 export { TypeScriptIcon } from "./sdks/TypeScriptIcon";
 export { UnityIcon } from "./sdks/UnityIcon";
 export { UnrealEngineIcon } from "./sdks/UnrealEngineIcon";
-//sidebar
-export { NebulaSideIcon } from "./sidebar/NebulaSideIcon";
---FILE---
@@ -1,24 +0,0 @@
-export function NebulaIcon({ className }: { className?: string }) {
-  return (
-    <svg
-      className={className}
-      fill="none"
-      height="24"
-      role="presentation"
-      viewBox="0 0 24 24"
-      width="24"
-      xmlns="http://www.w3.org/2000/svg"
-    >
-      <path
-        d="M12.0005 10.4661C12.8477 10.4661 13.5344 11.1529 13.5344 12C13.5344 12.8472 12.8477 13.5339 12.0005 13.5339C11.1534 13.5339 10.4666 12.8472 10.4666 12C10.4666 11.1529 11.1534 10.4661 12.0005 10.4661Z"
-        fill="currentColor"
-      />
-      <path
-        clipRule="evenodd"
-        d="M6.37637 9.10092C6.76715 8.60917 7.19621 8.12726 7.66198 7.6615C11.6555 3.66799 16.8353 2.37304 19.2314 4.76914C20.3274 5.86517 20.6512 7.54363 20.2976 9.42458C21.1404 9.97137 21.6979 10.9206 21.6979 12C21.6979 13.6943 20.3244 15.0678 18.6301 15.0678C18.2779 15.0678 17.9396 15.0085 17.6246 14.8993C17.2338 15.391 16.8048 15.8728 16.339 16.3386C12.3455 20.3321 7.16573 21.627 4.76963 19.2309C3.67365 18.1349 3.34989 16.4566 3.70338 14.5757C2.8604 14.029 2.30273 13.0796 2.30273 12C2.30273 10.3057 3.67624 8.93223 5.37054 8.93223C5.72284 8.93223 6.06127 8.99161 6.37637 9.10092ZM8.74661 8.74613C10.5806 6.91216 12.6367 5.75258 14.4177 5.30732C16.2333 4.85342 17.4794 5.18639 18.1468 5.85377C18.732 6.43903 19.0601 7.46927 18.8259 8.93838C18.7611 8.9343 18.6958 8.93223 18.6301 8.93223C16.9358 8.93223 15.5622 10.3057 15.5622 12C15.5622 12.7857 15.8576 13.5024 16.3434 14.0452C16.0118 14.4551 15.6487 14.8596 15.2544 15.2539C13.4204 17.0879 11.3643 18.2475 9.58328 18.6927C7.76768 19.1466 6.52164 18.8137 5.85426 18.1463C5.26901 17.561 4.94093 16.5308 5.17513 15.0617C5.23974 15.0658 5.3049 15.0678 5.37054 15.0678C7.06484 15.0678 8.43835 13.6943 8.43835 12C8.43835 11.2145 8.14307 10.4978 7.65744 9.95512C7.98905 9.54515 8.35224 9.1405 8.74661 8.74613ZM5.37076 13.5339C4.87982 13.5339 4.44277 13.3032 4.16205 12.9443C4.16201 12.9444 4.1621 12.9441 4.16205 12.9443C3.95826 12.6839 3.83664 12.3563 3.83664 12C3.83664 11.1529 4.52339 10.4661 5.37054 10.4661C6.21769 10.4661 6.90444 11.1529 6.90444 12C6.90444 12.8391 6.23074 13.5208 5.39476 13.5338C5.38685 13.5339 5.3787 13.5339 5.37076 13.5339ZM18.5973 13.5336C18.6082 13.5338 18.6191 13.5339 18.6301 13.5339C19.4772 13.5339 20.164 12.8472 20.164 12C20.164 11.6439 20.0426 11.3161 19.839 11.0558C19.5758 10.7193 19.1751 10.4955 18.7215 10.4688C18.6912 10.467 18.6607 10.4661 18.63 10.4661C18.5574 10.4661 18.486 10.4712 18.416 10.4809C17.6702 10.5851 17.0962 11.2255 17.0962 12C17.0962 12.2677 17.1647 12.5194 17.2853 12.7384C17.5412 13.2037 18.0316 13.5218 18.5973 13.5336Z"
-        fill="currentColor"
-        fillRule="evenodd"
-      />
-    </svg>
-  );
-}
---FILE---
@@ -1,20 +0,0 @@
-export function NebulaSideIcon(props: { className?: string }) {
-  return (
-    <svg
-      className={props.className}
-      fill="none"
-      height="23"
-      viewBox="0 0 26 23"
-      width="26"
-      xmlns="http://www.w3.org/2000/svg"
-    >
-      <title>Nebula Side Icon</title>
-      <path
-        clipRule="evenodd"
-        d="M8.59184 6.90662C11.0371 4.46133 13.7786 2.91523 16.1533 2.32154C18.5742 1.71634 20.2355 2.1603 21.1254 3.05015C21.9057 3.83049 22.3432 5.20416 22.0309 7.163C21.9445 7.15756 21.8575 7.1548 21.7698 7.1548C19.5107 7.1548 17.6794 8.98613 17.6794 11.2452C17.6794 12.2928 18.0732 13.2484 18.7208 13.9721C18.2788 14.5186 17.7946 15.058 17.2689 15.5837C14.8236 18.029 12.0822 19.5751 9.7074 20.1688C7.2866 20.774 5.62522 20.33 4.73537 19.4402C3.95504 18.6598 3.5176 17.2862 3.82985 15.3274C3.91601 15.3329 4.00289 15.3356 4.09041 15.3356C6.34948 15.3356 8.18082 13.5043 8.18082 11.2452C8.18082 10.1978 7.7871 9.24226 7.1396 8.51864C7.58174 7.972 8.066 7.43246 8.59184 6.90662ZM4.13457 9.20047C4.13455 9.2005 4.13454 9.20053 4.13452 9.20056C4.22553 9.20245 4.31509 9.21029 4.4028 9.22371C5.38406 9.3741 6.13561 10.2219 6.13561 11.2452C6.13561 12.3747 5.21994 13.2904 4.09041 13.2904C3.98625 13.2904 3.88392 13.2826 3.78395 13.2676C3.25576 13.188 2.79374 12.9065 2.4791 12.5041C2.47903 12.5043 2.47896 12.5045 2.4789 12.5047C2.20717 12.1575 2.0452 11.7203 2.0452 11.2452C2.0452 10.1157 2.96087 9.2 4.09041 9.2C4.10517 9.2 4.11989 9.20016 4.13457 9.20047ZM5.43149 7.37971C5.95254 6.72404 6.52463 6.08148 7.14567 5.46044C12.4703 0.135767 19.3767 -1.59084 22.5716 1.60397C24.0329 3.06534 24.4646 5.30331 23.9931 7.81126C25.1168 8.54032 25.8602 9.80595 25.8602 11.2452C25.8602 13.5043 24.0288 15.3356 21.7698 15.3356C21.3002 15.3356 20.8491 15.2565 20.4291 15.1108C19.9081 15.7664 19.336 16.4089 18.7151 17.0299C13.3904 22.3545 6.484 24.0811 3.28919 20.8863C1.8279 19.425 1.39622 17.1872 1.86752 14.6795C0.743549 13.9505 6.29225e-08 12.6847 0 11.2452C-9.8742e-08 8.98613 1.83134 7.1548 4.09041 7.1548C4.56013 7.1548 5.01137 7.23397 5.43149 7.37971ZM21.4844 9.21976C21.4843 9.2198 21.4843 9.21984 21.4843 9.21988C21.5776 9.20684 21.6729 9.20011 21.7698 9.20011C22.4245 9.20011 23.0073 9.50769 23.3816 9.98623C23.3816 9.98622 23.3816 9.98621 23.3816 9.98621C23.6532 10.3333 23.815 10.7704 23.815 11.2452C23.815 12.3747 22.8993 13.2904 21.7698 13.2904C20.6402 13.2904 19.7246 12.3747 19.7246 11.2452C19.7246 10.2125 20.4899 9.35861 21.4844 9.21976ZM12.9303 9.19996C14.0598 9.19996 14.9755 10.1156 14.9755 11.2452C14.9755 12.3747 14.0598 13.2904 12.9303 13.2904C11.8008 13.2904 10.8851 12.3747 10.8851 11.2452C10.8851 10.1156 11.8008 9.19996 12.9303 9.19996Z"
-        fill="currentColor"
-        fillRule="evenodd"
-      />
-    </svg>
-  );
-}
---FILE---
@@ -0,0 +1,5 @@
+---
+"thirdweb": patch
+---
+
+add trextestnet to chains package
---FILE---
@@ -0,0 +1,5 @@
+---
+"thirdweb": patch
+---
+
+Respect fee payer in token payment selection quotes
---FILE---
@@ -81,7 +81,7 @@
     "tiny-invariant": "^1.3.3",
     "use-debounce": "^10.0.5",
     "vaul": "^1.1.2",
-    "zod": "3.25.71"
+    "zod": "3.25.75"
   },
   "devDependencies": {
     "@biomejs/biome": "2.0.6",
---FILE---
@@ -37,7 +37,7 @@
     "tailwind-merge": "^2.6.0",
     "tailwindcss-animate": "^1.0.7",
     "thirdweb": "workspace:*",
-    "zod": "3.25.71"
+    "zod": "3.25.75"
   },
   "devDependencies": {
     "@biomejs/biome": "2.0.6",
---FILE---
@@ -32,7 +32,7 @@
     "tailwind-merge": "^2.6.0",
     "thirdweb": "workspace:*",
     "use-debounce": "^10.0.5",
-    "zod": "3.25.71"
+    "zod": "3.25.75"
   },
   "devDependencies": {
     "@biomejs/biome": "2.0.6",
---FILE---
@@ -21,7 +21,7 @@
     "tailwindcss-animate": "^1.0.7",
     "thirdweb": "workspace:*",
     "tiny-invariant": "^1.3.3",
-    "zod": "3.25.71"
+    "zod": "3.25.75"
   },
   "devDependencies": {
     "@biomejs/biome": "2.0.6",
---FILE---
@@ -7,7 +7,7 @@
     "@confluentinc/kafka-javascript": "1.4.0",
     "@paralleldrive/cuid2": "^2.2.2",
     "aws4fetch": "1.0.20",
-    "zod": "3.25.71"
+    "zod": "3.25.75"
   },
   "devDependencies": {
     "@biomejs/biome": "2.0.6",
---FILE---
@@ -39,7 +39,7 @@
     "toml": "3.0.0",
     "uqr": "0.1.2",
     "viem": "2.28.1",
-    "zod": "3.25.71"
+    "zod": "3.25.75"
   },
   "devDependencies": {
     "@aws-sdk/client-kms": "3.592.0",
---FILE---
@@ -0,0 +1,17 @@
+import { defineChain } from "../utils.js";
+
+/**
+ * @chain
+ */
+export const tRexTestnet = /*@__PURE__*/ defineChain({
+  blockExplorers: [
+    {
+      name: "T-Rex Testnet Block Explorer",
+      url: "https://testnet.trex.xyz/",
+    },
+  ],
+  id: 1962,
+  name: "T-Rex Testnet",
+  nativeCurrency: { decimals: 18, name: "Ether", symbol: "ETH" },
+  testnet: true,
+});
---FILE---
@@ -72,6 +72,7 @@ export { scrollSepoliaTestnet } from "../chains/chain-definitions/scroll-sepolia
 export { sepolia } from "../chains/chain-definitions/sepolia.js";
 export { somniaTestnet } from "../chains/chain-definitions/somniaTestnet.js";
 export { soneiumMinato } from "../chains/chain-definitions/soneium-minato.js";
+export { tRexTestnet } from "../chains/chain-definitions/t-rex-testnet.js";
 export { treasure } from "../chains/chain-definitions/treasure.js";
 export { treasureTopaz } from "../chains/chain-definitions/treasureTopaz.js";
 export { xai } from "../chains/chain-definitions/xai.js";
---FILE---
@@ -12,12 +12,14 @@ interface UseBridgeQuoteParams {
   destinationAmount: bigint;
   client: ThirdwebClient;
   enabled?: boolean;
+  feePayer?: "sender" | "receiver";
 }
 
 export function useBridgeQuote({
   originToken,
   destinationToken,
   destinationAmount,
+  feePayer,
   client,
   enabled = true,
 }: UseBridgeQuoteParams) {
@@ -35,6 +37,7 @@ export function useBridgeQuote({
           amount: destinationAmount,
           chainId: originToken.chainId,
           client,
+          feePayer,
           receiver: destinationToken.address,
           sender: originToken.address,
           tokenAddress: originToken.address,
@@ -59,6 +62,7 @@ export function useBridgeQuote({
       destinationToken.chainId,
       destinationToken.address,
       destinationAmount.toString(),
+      feePayer,
     ],
     refetchInterval: 60000, // 30 seconds
     retry: 3, // 1 minute
---FILE---
@@ -275,6 +275,11 @@ export function BridgeOrchestrator({
             connectOptions={connectOptions}
             destinationAmount={state.context.destinationAmount}
             destinationToken={state.context.destinationToken}
+            feePayer={
+              uiOptions.mode === "direct_payment"
+                ? uiOptions.paymentInfo.feePayer
+                : undefined
+            }
             includeDestinationToken={uiOptions.mode !== "fund_wallet"}
             onBack={() => {
               send({ type: "BACK" });
---FILE---
@@ -77,6 +77,11 @@ export interface PaymentSelectionProps {
    * @default ["crypto", "card"]
    */
   paymentMethods?: ("crypto" | "card")[];
+
+  /**
+   * Fee payer
+   */
+  feePayer?: "sender" | "receiver";
 }
 
 type Step =
@@ -97,6 +102,7 @@ export function PaymentSelection({
   connectLocale,
   includeDestinationToken,
   paymentMethods = ["crypto", "card"],
+  feePayer,
 }: PaymentSelectionProps) {
   const connectedWallets = useConnectedWallets();
   const activeWallet = useActiveWallet();
@@ -113,6 +119,7 @@ export function PaymentSelection({
         toChainId: destinationToken.chainId,
         toToken: destinationToken.address,
       });
+      return true;
     },
     queryKey: ["payment_selection"],
   });
@@ -267,6 +274,7 @@ export function PaymentSelection({
               destinationToken.decimals,
             )}
             destinationToken={destinationToken}
+            feePayer={feePayer}
             onBack={handleBackToWalletSelection}
             onPaymentMethodSelected={handlePaymentMethodSelected}
             paymentMethods={suitableTokenPaymentMethods}
---FILE---
@@ -21,6 +21,7 @@ interface TokenSelectionProps {
   onBack: () => void;
   destinationToken: Token;
   destinationAmount: bigint;
+  feePayer?: "sender" | "receiver";
 }
 
 // Individual payment method token row component
@@ -30,6 +31,7 @@ interface PaymentMethodTokenRowProps {
   destinationAmount: bigint;
   client: ThirdwebClient;
   onPaymentMethodSelected: (paymentMethod: PaymentMethod) => void;
+  feePayer?: "sender" | "receiver";
 }
 
 function PaymentMethodTokenRow({
@@ -38,6 +40,7 @@ function PaymentMethodTokenRow({
   destinationAmount,
   client,
   onPaymentMethodSelected,
+  feePayer,
 }: PaymentMethodTokenRowProps) {
   const theme = useCustomTheme();
 
@@ -50,6 +53,7 @@ function PaymentMethodTokenRow({
     client,
     destinationAmount,
     destinationToken,
+    feePayer,
     originToken: paymentMethod.originToken,
   });
 
@@ -158,6 +162,7 @@ export function TokenSelection({
   onBack,
   destinationToken,
   destinationAmount,
+  feePayer,
 }: TokenSelectionProps) {
   const theme = useCustomTheme();
 
@@ -271,6 +276,7 @@ export function TokenSelection({
               client={client}
               destinationAmount={destinationAmount}
               destinationToken={destinationToken}
+              feePayer={feePayer}
               key={`${method.originToken.address}-${method.originToken.chainId}`}
               onPaymentMethodSelected={onPaymentMethodSelected}
               paymentMethod={method}
---FILE---
@@ -1,279 +0,0 @@
-import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
-import { cn } from "../../../lib/utils";
-import { CodeBlock } from "../Code";
-import { Details } from "../Details";
-import { Heading } from "../Heading";
-import { Paragraph } from "../Paragraph";
-import { RequestExample } from "./RequestExample";
-
-export type APIParameter =
-  | {
-      name: string;
-      required: false;
-      description: React.ReactNode;
-      type?: string;
-      example?: string | boolean | number | object;
-    }
-  | {
-      name: string;
-      required: true;
-      example: string;
-      description: React.ReactNode;
-      type?: string;
-    };
-
-type ApiEndpointMeta = {
-  title: string;
-  description: React.ReactNode;
-  path: string;
-  origin: string;
-  method: "GET" | "POST" | "PUT" | "DELETE" | "PATCH";
-  request: {
-    pathParameters: APIParameter[];
-    headers: APIParameter[];
-    bodyParameters: APIParameter[];
-  };
-  responseExamples: Record<string, string>;
-};
-
-export function ApiEndpoint(props: { metadata: ApiEndpointMeta }) {
-  const { request, responseExamples } = props.metadata;
-
-  const requestExamples: Array<{
-    lang: "javascript" | "bash";
-    code: string;
-    label: string;
-  }> = [
-    {
-      code: createFetchCommand({
-        metadata: props.metadata,
-      }),
-      label: "Fetch",
-      lang: "javascript",
-    },
-    {
-      code: createCurlCommand({
-        metadata: props.metadata,
-      }),
-      label: "Curl",
-      lang: "bash",
-    },
-  ];
-
-  const responseKeys = Object.keys(responseExamples);
-
-  return (
-    <div>
-      <div>
-        <div className="mb-5 flex flex-col gap-3 border-b pb-5">
-          <Heading anchorId="title" className="mb-0" level={1}>
-            {props.metadata.title}
-          </Heading>
-          <Paragraph className="mb-0">{props.metadata.description}</Paragraph>
-        </div>
-
-        {/* Headers */}
-        {request.headers.length > 0 && (
-          <ParameterSection parameters={request.headers} title="Headers" />
-        )}
-
-        {/* Path parameters */}
-        {request.pathParameters.length > 0 && (
-          <ParameterSection
-            parameters={request.pathParameters}
-            title="Path parameters"
-          />
-        )}
-
-        {/* Body  */}
-        {request.bodyParameters.length > 0 && (
-          <ParameterSection parameters={request.bodyParameters} title="Body" />
-        )}
-      </div>
-
-      <div>
-        <Heading anchorId="request" className="text-lg lg:text-lg" level={2}>
-          Request
-        </Heading>
-        <div className="rounded-lg border">
-          <RequestExample
-            // render <CodeBlock /> on server and pass it to client
-            codeExamples={requestExamples.map((example) => {
-              return {
-                code: (
-                  <CodeBlock
-                    className="rounded-none border-none"
-                    code={example.code}
-                    containerClassName="m-0"
-                    lang={example.lang}
-                  />
-                ),
-                label: example.label,
-              };
-            })}
-            endpointUrl={props.metadata.path}
-            method={props.metadata.method}
-          />
-        </div>
-      </div>
-
-      <div>
-        <Heading anchorId="response" className="text-lg lg:text-lg" level={2}>
-          Response
-        </Heading>
-        <div className="overflow-hidden rounded-lg border">
-          <Tabs className="w-full" defaultValue={responseKeys[0]}>
-            <TabsList className="w-full">
-              {responseKeys.map((status) => (
-                <TabsTrigger key={status} value={status}>
-                  <div className="flex items-center gap-2 py-1">
-                    <span
-                      className={cn("h-2 w-2 rounded-full", {
-                        "bg-green-500": status.startsWith("2"),
-                        "bg-red-500": status.startsWith("4"),
-                        "bg-yellow-500": status.startsWith("5"),
-                      })}
-                    />
-                    <span className="text-sm">{status}</span>
-                  </div>
-                </TabsTrigger>
-              ))}
-            </TabsList>
-
-            {responseKeys.map((status) => (
-              <TabsContent className="m-0" key={status} value={status}>
-                <CodeBlock
-                  className="rounded-none border-none"
-                  code={responseExamples[status] as string}
-                  containerClassName="m-0"
-                  lang="json"
-                  scrollContainerClassName="max-h-[600px]"
-                />
-              </TabsContent>
-            ))}
-          </Tabs>
-        </div>
-      </div>
-    </div>
-  );
-}
-
-function ParameterSection(props: {
-  title: string;
-  parameters: APIParameter[];
-}) {
-  return (
-    <div className="mb-5">
-      <Heading
-        anchorClassName="m-0 mb-2"
-        anchorId={props.title}
-        className="text-lg md:text-lg"
-        level={2}
-      >
-        {props.title}
-      </Heading>
-      <div className="flex flex-col">
-        {props.parameters
-          .sort((a, b) => {
-            if (a.required === b.required) {
-              return 0;
-            }
-            return a.required ? -1 : 1;
-          })
-          .map((param) => (
-            <ParameterItem key={param.name} param={param} />
-          ))}
-      </div>
-    </div>
-  );
-}
-
-function ParameterItem({ param }: { param: APIParameter }) {
-  return (
-    <Details
-      accordionItemClassName="my-1"
-      accordionTriggerClassName="font-mono"
-      summary={param.name}
-      tags={param.required ? ["Required"] : []}
-    >
-      <div className={"flex flex-col gap-2"}>
-        <Paragraph>{param.description}</Paragraph>
-        {param.type && (
-          <div className="rounded-lg border">
-            <h4 className="border-b p-3 text-sm"> Type </h4>
-            <CodeBlock
-              className="border-none"
-              code={param.type}
-              containerClassName="mb-0"
-              lang="typescript"
-            />
-          </div>
-        )}
-      </div>
-    </Details>
-  );
-}
-
-function createCurlCommand(params: { metadata: ApiEndpointMeta }) {
-  const url = `${params.metadata.origin}${params.metadata.path}`;
-  const bodyObj: Record<string, string | number | boolean | object> = {};
-
-  const headers = params.metadata.request.headers
-    .filter((h) => h.example !== undefined)
-    .map((h) => {
-      return `-H "${h.name}:${
-        typeof h.example === "object" && h !== null
-          ? JSON.stringify(h.example)
-          : h.example
-      }"`;
-    })
-    .join(" \\\n");
-
-  for (const param of params.metadata.request.bodyParameters) {
-    if (param.example !== undefined) {
-      bodyObj[param.name] = param.example;
-    }
-  }
-
-  const body =
-    Object.keys(bodyObj).length === 0
-      ? ""
-      : `-d '${JSON.stringify(bodyObj, null, 2)}'`;
-
-  const requestData = [url, headers, body].filter((s) => s).join(" \\\n");
-
-  return `curl -X ${params.metadata.method} ${requestData}`;
-}
-
-function createFetchCommand(params: { metadata: ApiEndpointMeta }) {
-  const headersObj: Record<string, string | number | boolean | object> = {};
-  const bodyObj: Record<string, string | number | boolean | object> = {};
-  const { request } = params.metadata;
-  const url = `${params.metadata.origin}${params.metadata.path}`;
-
-  for (const param of request.headers) {
-    if (param.example !== undefined) {
-      headersObj[param.name] = param.example;
-    }
-  }
-
-  for (const param of request.bodyParameters) {
-    if (param.example !== undefined) {
-      bodyObj[param.name] = param.example;
-    }
-  }
-
-  const fetchOptions: Record<string, string | object> = {
-    method: params.metadata.method,
-  };
-
-  if (Object.keys(headersObj).length > 0) {
-    fetchOptions.headers = headersObj;
-  }
-
-  if (Object.keys(bodyObj).length > 0) {
-    fetchOptions.body = bodyObj;
-  }
-
-  return `fetch('${url}', ${JSON.stringify(fetchOptions, null, 2)})`;
-}
---FILE---
@@ -1,57 +0,0 @@
-"use client";
-
-import { useState } from "react";
-import { Badge } from "@/components/ui/badge";
-import {
-  Select,
-  SelectContent,
-  SelectItem,
-  SelectTrigger,
-  SelectValue,
-} from "@/components/ui/select";
-
-export function RequestExample(props: {
-  codeExamples: Array<{
-    label: string;
-    code: React.ReactElement;
-  }>;
-  method: string;
-  endpointUrl: string;
-}) {
-  const [selectedExample, setSelectedExample] = useState(props.codeExamples[0]);
-
-  return (
-    <div>
-      <div className="flex items-center justify-between border-b px-4 py-2">
-        <div className="flex min-w-0 items-center gap-3">
-          <Badge className="bg-inverted text-inverted-foreground">
-            {props.method}
-          </Badge>
-          <span className="truncate font-mono text-sm">
-            {props.endpointUrl}
-          </span>
-        </div>
-        <Select
-          onValueChange={(value: string) => {
-            setSelectedExample(
-              props.codeExamples.find((example) => example.label === value),
-            );
-          }}
-          value={selectedExample?.label}
-        >
-          <SelectTrigger className="w-[130px]">
-            <SelectValue />
-          </SelectTrigger>
-          <SelectContent className="bg-background">
-            {props.codeExamples.map((example) => (
-              <SelectItem key={example.label} value={example.label}>
-                {example.label}
-              </SelectItem>
-            ))}
-          </SelectContent>
-        </Select>
-      </div>
-      <div>{selectedExample?.code}</div>
-    </div>
-  );
-}
---FILE---
@@ -6,7 +6,6 @@
     "@next/mdx": "15.3.5",
     "@radix-ui/react-dialog": "1.1.14",
     "@radix-ui/react-dropdown-menu": "^2.1.15",
-    "@radix-ui/react-select": "^2.2.5",
     "@radix-ui/react-slot": "^1.2.3",
     "@radix-ui/react-tabs": "^1.1.12",
     "@radix-ui/react-tooltip": "1.2.7",
---FILE---
@@ -763,9 +763,6 @@ importers:
       '@radix-ui/react-dropdown-menu':
         specifier: ^2.1.15
         version: 2.1.15(@types/react-dom@19.1.6(@types/react@19.1.8))(@types/react@19.1.8)(react-dom@19.1.0(react@19.1.0))(react@19.1.0)
-      '@radix-ui/react-select':
-        specifier: ^2.2.5
-        version: 2.2.5(@types/react-dom@19.1.6(@types/react@19.1.8))(@types/react@19.1.8)(react-dom@19.1.0(react@19.1.0))(react@19.1.0)
       '@radix-ui/react-slot':
         specifier: ^1.2.3
         version: 1.2.3(@types/react@19.1.8)(react@19.1.0)
@@ -25273,7 +25270,7 @@ snapshots:
       sirv: 3.0.1
       tinyglobby: 0.2.14
       tinyrainbow: 2.0.0
-      vitest: 3.2.4(@types/debug@4.1.12)(@types/node@22.14.1)(@vitest/ui@3.2.4)(happy-dom@18.0.1)(jiti@2.4.2)(lightningcss@1.30.1)(msw@2.10.2(@types/node@22.14.1)(typescript@5.8.3))(terser@5.43.1)(tsx@4.20.3)(yaml@2.8.0)
+      vitest: 3.2.4(@types/debug@4.1.12)(@types/node@24.0.10)(@vitest/ui@3.2.4)(happy-dom@17.4.4)(jiti@2.4.2)(lightningcss@1.30.1)(msw@2.7.5(@types/node@24.0.10)(typescript@5.8.3))(terser@5.43.1)(tsx@4.20.3)(yaml@2.8.0)
 
   '@vitest/utils@3.2.4':
     dependencies:
@@ -28994,8 +28991,8 @@ snapshots:
       '@typescript-eslint/parser': 7.14.1(eslint@8.57.0)(typescript@5.8.3)
       eslint: 8.57.0
       eslint-import-resolver-node: 0.3.9
-      eslint-import-resolver-typescript: 3.10.1(eslint-plugin-import@2.32.0)(eslint@8.57.0)
-      eslint-plugin-import: 2.32.0(@typescript-eslint/parser@7.14.1(eslint@8.57.0)(typescript@5.8.3))(eslint-import-resolver-typescript@3.10.1)(eslint@8.57.0)
+      eslint-import-resolver-typescript: 3.10.1(eslint-plugin-import@2.32.0(@typescript-eslint/parser@7.14.1(eslint@8.57.0)(typescript@5.8.3))(eslint@8.57.0))(eslint@8.57.0)
+      eslint-plugin-import: 2.32.0(@typescript-eslint/parser@7.14.1(eslint@8.57.0)(typescript@5.8.3))(eslint-import-resolver-typescript@3.10.1(eslint-plugin-import@2.32.0(@typescript-eslint/parser@7.14.1(eslint@8.57.0)(typescript@5.8.3))(eslint@8.57.0))(eslint@8.57.0))(eslint@8.57.0)
       eslint-plugin-jsx-a11y: 6.10.2(eslint@8.57.0)
       eslint-plugin-react: 7.37.5(eslint@8.57.0)
       eslint-plugin-react-hooks: 5.2.0(eslint@8.57.0)
@@ -29014,7 +29011,7 @@ snapshots:
     transitivePeerDependencies:
       - supports-color
 
-  eslint-import-resolver-typescript@3.10.1(eslint-plugin-import@2.32.0)(eslint@8.57.0):
+  eslint-import-resolver-typescript@3.10.1(eslint-plugin-import@2.32.0(@typescript-eslint/parser@7.14.1(eslint@8.57.0)(typescript@5.8.3))(eslint@8.57.0))(eslint@8.57.0):
     dependencies:
       '@nolyfill/is-core-module': 1.0.39
       debug: 4.4.1(supports-color@8.1.1)
@@ -29025,7 +29022,7 @@ snapshots:
       tinyglobby: 0.2.14
       unrs-resolver: 1.10.1
     optionalDependencies:
-      eslint-plugin-import: 2.32.0(@typescript-eslint/parser@7.14.1(eslint@8.57.0)(typescript@5.8.3))(eslint-import-resolver-typescript@3.10.1)(eslint@8.57.0)
+      eslint-plugin-import: 2.32.0(@typescript-eslint/parser@7.14.1(eslint@8.57.0)(typescript@5.8.3))(eslint-import-resolver-typescript@3.10.1(eslint-plugin-import@2.32.0(@typescript-eslint/parser@7.14.1(eslint@8.57.0)(typescript@5.8.3))(eslint@8.57.0))(eslint@8.57.0))(eslint@8.57.0)
     transitivePeerDependencies:
       - supports-color
 
@@ -29050,18 +29047,18 @@ snapshots:
       - bluebird
       - supports-color
 
-  eslint-module-utils@2.12.1(@typescript-eslint/parser@7.14.1(eslint@8.57.0)(typescript@5.8.3))(eslint-import-resolver-node@0.3.9)(eslint-import-resolver-typescript@3.10.1(eslint-plugin-import@2.32.0)(eslint@8.57.0))(eslint@8.57.0):
+  eslint-module-utils@2.12.1(@typescript-eslint/parser@7.14.1(eslint@8.57.0)(typescript@5.8.3))(eslint-import-resolver-node@0.3.9)(eslint-import-resolver-typescript@3.10.1(eslint-plugin-import@2.32.0(@typescript-eslint/parser@7.14.1(eslint@8.57.0)(typescript@5.8.3))(eslint@8.57.0))(eslint@8.57.0))(eslint@8.57.0):
     dependencies:
       debug: 3.2.7
     optionalDependencies:
       '@typescript-eslint/parser': 7.14.1(eslint@8.57.0)(typescript@5.8.3)
       eslint: 8.57.0
       eslint-import-resolver-node: 0.3.9
-      eslint-import-resolver-typescript: 3.10.1(eslint-plugin-import@2.32.0)(eslint@8.57.0)
+      eslint-import-resolver-typescript: 3.10.1(eslint-plugin-import@2.32.0(@typescript-eslint/parser@7.14.1(eslint@8.57.0)(typescript@5.8.3))(eslint@8.57.0))(eslint@8.57.0)
     transitivePeerDependencies:
       - supports-color
 
-  eslint-plugin-import@2.32.0(@typescript-eslint/parser@7.14.1(eslint@8.57.0)(typescript@5.8.3))(eslint-import-resolver-typescript@3.10.1)(eslint@8.57.0):
+  eslint-plugin-import@2.32.0(@typescript-eslint/parser@7.14.1(eslint@8.57.0)(typescript@5.8.3))(eslint-import-resolver-typescript@3.10.1(eslint-plugin-import@2.32.0(@typescript-eslint/parser@7.14.1(eslint@8.57.0)(typescript@5.8.3))(eslint@8.57.0))(eslint@8.57.0))(eslint@8.57.0):
     dependencies:
       '@rtsao/scc': 1.1.0
       array-includes: 3.1.9
@@ -29072,7 +29069,7 @@ snapshots:
       doctrine: 2.1.0
       eslint: 8.57.0
       eslint-import-resolver-node: 0.3.9
-      eslint-module-utils: 2.12.1(@typescript-eslint/parser@7.14.1(eslint@8.57.0)(typescript@5.8.3))(eslint-import-resolver-node@0.3.9)(eslint-import-resolver-typescript@3.10.1(eslint-plugin-import@2.32.0)(eslint@8.57.0))(eslint@8.57.0)
+      eslint-module-utils: 2.12.1(@typescript-eslint/parser@7.14.1(eslint@8.57.0)(typescript@5.8.3))(eslint-import-resolver-node@0.3.9)(eslint-import-resolver-typescript@3.10.1(eslint-plugin-import@2.32.0(@typescript-eslint/parser@7.14.1(eslint@8.57.0)(typescript@5.8.3))(eslint@8.57.0))(eslint@8.57.0))(eslint@8.57.0)
       hasown: 2.0.2
       is-core-module: 2.16.1
       is-glob: 4.0.3
---FILE---
@@ -9,6 +9,7 @@
     "@radix-ui/react-slot": "^1.2.3",
     "@radix-ui/react-tabs": "^1.1.12",
     "@radix-ui/react-tooltip": "1.2.7",
+    "@radix-ui/react-select": "^2.2.5",
     "@tanstack/react-query": "5.81.5",
     "@tryghost/content-api": "^1.11.28",
     "class-variance-authority": "^0.7.1",
---FILE---
@@ -1,5 +0,0 @@
----
-"thirdweb": patch
----
-
-add trextestnet to chains package
---FILE---
@@ -1,5 +0,0 @@
----
-"thirdweb": patch
----
-
-Use new BuyWidget in wallet details modal
---FILE---
@@ -1,5 +0,0 @@
----
-"thirdweb": patch
----
-
-Respect fee payer in token payment selection quotes
---FILE---
@@ -1,5 +1,12 @@
 # @thirdweb-dev/nebula
 
+## 0.2.10
+
+### Patch Changes
+
+- Updated dependencies [[`415ad90`](https://github.com/thirdweb-dev/js/commit/415ad909865d9be942771fb428f904e17916127d), [`c644463`](https://github.com/thirdweb-dev/js/commit/c64446306e7ee41110ca3f5bc6994a69d3f4de20), [`10c3b6f`](https://github.com/thirdweb-dev/js/commit/10c3b6f27fe4b73f5b1c71c4395ca350e5cd26d9)]:
+  - thirdweb@5.105.10
+
 ## 0.2.9
 
 ### Patch Changes
---FILE---
@@ -57,5 +57,5 @@
   "type": "module",
   "types": "./dist/types/exports/thirdweb.d.ts",
   "typings": "./dist/types/exports/thirdweb.d.ts",
-  "version": "0.2.9"
+  "version": "0.2.10"
 }
---FILE---
@@ -1,5 +1,15 @@
 # thirdweb
 
+## 5.105.10
+
+### Patch Changes
+
+- [#7540](https://github.com/thirdweb-dev/js/pull/7540) [`415ad90`](https://github.com/thirdweb-dev/js/commit/415ad909865d9be942771fb428f904e17916127d) Thanks [@Yash094](https://github.com/Yash094)! - add trextestnet to chains package
+
+- [#7551](https://github.com/thirdweb-dev/js/pull/7551) [`c644463`](https://github.com/thirdweb-dev/js/commit/c64446306e7ee41110ca3f5bc6994a69d3f4de20) Thanks [@joaquim-verges](https://github.com/joaquim-verges)! - Use new BuyWidget in wallet details modal
+
+- [#7556](https://github.com/thirdweb-dev/js/pull/7556) [`10c3b6f`](https://github.com/thirdweb-dev/js/commit/10c3b6f27fe4b73f5b1c71c4395ca350e5cd26d9) Thanks [@joaquim-verges](https://github.com/joaquim-verges)! - Respect fee payer in token payment selection quotes
+
 ## 5.105.9
 
 ### Patch Changes
---FILE---
@@ -404,5 +404,5 @@
     }
   },
   "typings": "./dist/types/exports/thirdweb.d.ts",
-  "version": "5.105.9"
+  "version": "5.105.10"
 }
---FILE---
@@ -1,5 +1,7 @@
 # @thirdweb-dev/wagmi-adapter
 
+## 0.2.107
+
 ## 0.2.106
 
 ## 0.2.105
---FILE---
@@ -55,5 +55,5 @@
   "type": "module",
   "types": "./dist/types/exports/thirdweb.d.ts",
   "typings": "./dist/types/exports/thirdweb.d.ts",
-  "version": "0.2.106"
+  "version": "0.2.107"
 }
---FILE---
@@ -6,10 +6,10 @@
     "@next/mdx": "15.3.5",
     "@radix-ui/react-dialog": "1.1.14",
     "@radix-ui/react-dropdown-menu": "^2.1.15",
+    "@radix-ui/react-select": "^2.2.5",
     "@radix-ui/react-slot": "^1.2.3",
     "@radix-ui/react-tabs": "^1.1.12",
     "@radix-ui/react-tooltip": "1.2.7",
-    "@radix-ui/react-select": "^2.2.5",
     "@tanstack/react-query": "5.81.5",
     "@tryghost/content-api": "^1.11.28",
     "class-variance-authority": "^0.7.1",
---FILE---
@@ -763,6 +763,9 @@ importers:
       '@radix-ui/react-dropdown-menu':
         specifier: ^2.1.15
         version: 2.1.15(@types/react-dom@19.1.6(@types/react@19.1.8))(@types/react@19.1.8)(react-dom@19.1.0(react@19.1.0))(react@19.1.0)
+      '@radix-ui/react-select':
+        specifier: ^2.2.5
+        version: 2.2.5(@types/react-dom@19.1.6(@types/react@19.1.8))(@types/react@19.1.8)(react-dom@19.1.0(react@19.1.0))(react@19.1.0)
       '@radix-ui/react-slot':
         specifier: ^1.2.3
         version: 1.2.3(@types/react@19.1.8)(react@19.1.0)
@@ -1198,7 +1201,7 @@ importers:
         version: 22.14.1
       '@vitest/coverage-v8':
         specifier: 3.2.4
-        version: 3.2.4(vitest@3.2.4(@types/debug@4.1.12)(@types/node@22.14.1)(@vitest/ui@3.2.4)(happy-dom@18.0.1)(jiti@2.4.2)(lightningcss@1.30.1)(msw@2.10.2(@types/node@22.14.1)(typescript@5.8.3))(terser@5.43.1)(tsx@4.20.3)(yaml@2.8.0))
+        version: 3.2.4(vitest@3.2.4)
       typescript:
         specifier: 5.8.3
         version: 5.8.3
@@ -1316,7 +1319,7 @@ importers:
         version: 4.0.1(storybook@9.0.15(@testing-library/dom@10.4.0)(bufferutil@4.0.9)(prettier@3.6.2)(utf-8-validate@5.0.10))
       '@codspeed/vitest-plugin':
         specifier: 4.0.1
-        version: 4.0.1(vite@7.0.1(@types/node@24.0.10)(jiti@2.4.2)(lightningcss@1.30.1)(terser@5.43.1)(tsx@4.20.3)(yaml@2.8.0))(vitest@3.2.4(@types/debug@4.1.12)(@types/node@24.0.10)(@vitest/ui@3.2.4)(happy-dom@17.4.4)(jiti@2.4.2)(lightningcss@1.30.1)(msw@2.7.5(@types/node@24.0.10)(typescript@5.8.3))(terser@5.43.1)(tsx@4.20.3)(yaml@2.8.0))
+        version: 4.0.1(vite@7.0.1(@types/node@24.0.10)(jiti@2.4.2)(lightningcss@1.30.1)(terser@5.43.1)(tsx@4.20.3)(yaml@2.8.0))(vitest@3.2.4)
       '@coinbase/wallet-mobile-sdk':
         specifier: 1.1.2
         version: 1.1.2(expo@53.0.17(@babel/core@7.28.0)(bufferutil@4.0.9)(graphql@16.11.0)(react-native@0.78.1(@babel/core@7.28.0)(@babel/preset-env@7.28.0(@babel/core@7.28.0))(@types/react@19.1.8)(bufferutil@4.0.9)(react@19.1.0)(utf-8-validate@5.0.10))(react@19.1.0)(utf-8-validate@5.0.10))(react-native@0.78.1(@babel/core@7.28.0)(@babel/preset-env@7.28.0(@babel/core@7.28.0))(@types/react@19.1.8)(bufferutil@4.0.9)(react@19.1.0)(utf-8-validate@5.0.10))(react@19.1.0)
@@ -1367,7 +1370,7 @@ importers:
         version: 4.6.0(vite@7.0.1(@types/node@24.0.10)(jiti@2.4.2)(lightningcss@1.30.1)(terser@5.43.1)(tsx@4.20.3)(yaml@2.8.0))
       '@vitest/coverage-v8':
         specifier: 3.2.4
-        version: 3.2.4(vitest@3.2.4(@types/debug@4.1.12)(@types/node@24.0.10)(@vitest/ui@3.2.4)(happy-dom@17.4.4)(jiti@2.4.2)(lightningcss@1.30.1)(msw@2.7.5(@types/node@24.0.10)(typescript@5.8.3))(terser@5.43.1)(tsx@4.20.3)(yaml@2.8.0))
+        version: 3.2.4(vitest@3.2.4)
       '@vitest/ui':
         specifier: 3.2.4
         version: 3.2.4(vitest@3.2.4)
@@ -18323,7 +18326,7 @@ snapshots:
     transitivePeerDependencies:
       - debug
 
-  '@codspeed/vitest-plugin@4.0.1(vite@7.0.1(@types/node@24.0.10)(jiti@2.4.2)(lightningcss@1.30.1)(terser@5.43.1)(tsx@4.20.3)(yaml@2.8.0))(vitest@3.2.4(@types/debug@4.1.12)(@types/node@24.0.10)(@vitest/ui@3.2.4)(happy-dom@17.4.4)(jiti@2.4.2)(lightningcss@1.30.1)(msw@2.7.5(@types/node@24.0.10)(typescript@5.8.3))(terser@5.43.1)(tsx@4.20.3)(yaml@2.8.0))':
+  '@codspeed/vitest-plugin@4.0.1(vite@7.0.1(@types/node@24.0.10)(jiti@2.4.2)(lightningcss@1.30.1)(terser@5.43.1)(tsx@4.20.3)(yaml@2.8.0))(vitest@3.2.4)':
     dependencies:
       '@codspeed/core': 4.0.1
       vite: 7.0.1(@types/node@24.0.10)(jiti@2.4.2)(lightningcss@1.30.1)(terser@5.43.1)(tsx@4.20.3)(yaml@2.8.0)
@@ -25177,7 +25180,7 @@ snapshots:
     transitivePeerDependencies:
       - supports-color
 
-  '@vitest/coverage-v8@3.2.4(vitest@3.2.4(@types/debug@4.1.12)(@types/node@22.14.1)(@vitest/ui@3.2.4)(happy-dom@18.0.1)(jiti@2.4.2)(lightningcss@1.30.1)(msw@2.10.2(@types/node@22.14.1)(typescript@5.8.3))(terser@5.43.1)(tsx@4.20.3)(yaml@2.8.0))':
+  '@vitest/coverage-v8@3.2.4(vitest@3.2.4)':
     dependencies:
       '@ampproject/remapping': 2.3.0
       '@bcoe/v8-coverage': 1.0.2
@@ -25196,25 +25199,6 @@ snapshots:
     transitivePeerDependencies:
       - supports-color
 
-  '@vitest/coverage-v8@3.2.4(vitest@3.2.4(@types/debug@4.1.12)(@types/node@24.0.10)(@vitest/ui@3.2.4)(happy-dom@17.4.4)(jiti@2.4.2)(lightningcss@1.30.1)(msw@2.7.5(@types/node@24.0.10)(typescript@5.8.3))(terser@5.43.1)(tsx@4.20.3)(yaml@2.8.0))':
-    dependencies:
-      '@ampproject/remapping': 2.3.0
-      '@bcoe/v8-coverage': 1.0.2
-      ast-v8-to-istanbul: 0.3.3
-      debug: 4.4.1(supports-color@8.1.1)
-      istanbul-lib-coverage: 3.2.2
-      istanbul-lib-report: 3.0.1
-      istanbul-lib-source-maps: 5.0.6
-      istanbul-reports: 3.1.7
-      magic-string: 0.30.17
-      magicast: 0.3.5
-      std-env: 3.9.0
-      test-exclude: 7.0.1
-      tinyrainbow: 2.0.0
-      vitest: 3.2.4(@types/debug@4.1.12)(@types/node@24.0.10)(@vitest/ui@3.2.4)(happy-dom@17.4.4)(jiti@2.4.2)(lightningcss@1.30.1)(msw@2.7.5(@types/node@24.0.10)(typescript@5.8.3))(terser@5.43.1)(tsx@4.20.3)(yaml@2.8.0)
-    transitivePeerDependencies:
-      - supports-color
-
   '@vitest/expect@3.2.4':
     dependencies:
       '@types/chai': 5.2.2
@@ -25270,7 +25254,7 @@ snapshots:
       sirv: 3.0.1
       tinyglobby: 0.2.14
       tinyrainbow: 2.0.0
-      vitest: 3.2.4(@types/debug@4.1.12)(@types/node@24.0.10)(@vitest/ui@3.2.4)(happy-dom@17.4.4)(jiti@2.4.2)(lightningcss@1.30.1)(msw@2.7.5(@types/node@24.0.10)(typescript@5.8.3))(terser@5.43.1)(tsx@4.20.3)(yaml@2.8.0)
+      vitest: 3.2.4(@types/debug@4.1.12)(@types/node@22.14.1)(@vitest/ui@3.2.4)(happy-dom@18.0.1)(jiti@2.4.2)(lightningcss@1.30.1)(msw@2.10.2(@types/node@22.14.1)(typescript@5.8.3))(terser@5.43.1)(tsx@4.20.3)(yaml@2.8.0)
 
   '@vitest/utils@3.2.4':
     dependencies:

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR message about documentation and release updates matches the changelog entries, version bumps, and minor dependency doc tweaks in the diffs.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** medium

**Notes (brief reason):** Changes focus on docs and package metadata for new versions without hidden behavioral logic beyond what would be expected for such documentation work.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both perspectives agree the description and actual documentation and version changes line up cleanly.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
