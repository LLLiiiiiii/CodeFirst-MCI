# PR Annotation: 3150896736

## 📊 PR Metadata

- **PR ID:** 3150896736
- **PR Number:** #467
- **Agent:** Cursor
- **Task Type:** Documentation
- **GitHub URL:** https://github.com/WorkflowAI/WorkflowAI/pull/467

## 📈 Code Change Statistics

- **Files Changed:** 2
  - Source files: 1
  - Test files: 0
  - Doc files: 1
  - Config files: 0
- **Lines:** +88 / -30 (total churn: 118)
- **File types:** .mdx:1|.png:1

---

## 📝 PR Title

```
Add MCP server installation instructions
```

## 📄 PR Description (Body)

```
Documentation for connecting to the WorkflowAI MCP server was added to `docsv2/content/docs/ai-engineer/index.mdx`.



The file's placeholder content was replaced with a new "MCP Server Installation" section. This section includes:



*   Step-by-step instructions for navigating Cursor settings: `Settings...` → `Cursor settings` → `Tools & integrations`.

*   A JSON configuration snippet for `mcpServers`, specifically for `workflowai`, including its `url` and `headers` with an `Authorization` bearer token.

*   Guidance on where to obtain the API token.

*   Instructions to save settings and restart Cursor to apply the changes.



The additions provide a comprehensive guide for users to configure their Cursor environment for WorkflowAI MCP server integration.
```

---

## 📁 Files Changed

docsv2/content/docs/ai-engineer/index.mdx|docsv2/public/images/ai-engineer/cursor-setup-ok.png

---

## 🔧 Code Patches (Full Diffs)

@@ -2,4 +2,42 @@
 title: Setup
 ---
 
-## ...
\ No newline at end of file
+## MCP Server Installation
+
+To connect to the WorkflowAI MCP server, follow these steps:
+
+### 1. Access Cursor Settings
+
+1. Open Cursor
+2. Go to `Settings...`
+3. Navigate to `Cursor settings`
+4. Select `Tools & integrations`
+
+### 2. Configure MCP Server
+
+Add the following configuration to your MCP servers config:
+
+```json
+{
+  "mcpServers": {
+    "workflowai": {
+      "url": "https://api.workflowai.com/mcp/sse/",
+      "headers": {
+        "Authorization": "Bearer <your API token here>"
+      }
+    }
+  }
+}
+```
+
+### 3. Get Your API Token
+
+Replace `<your API token here>` with your actual WorkflowAI API token. You can obtain your API token from your WorkflowAI dashboard.
+
+### 4. Save and Restart
+
+After adding the configuration:
+1. Save the settings
+2. Restart Cursor to ensure the MCP server connection is established
+
+Once configured, you'll be able to use WorkflowAI's capabilities directly within Cursor through the MCP integration.
\ No newline at end of file
---FILE---
@@ -34,10 +34,9 @@ Add the following configuration to your MCP servers config:
 
 Replace `<your API token here>` with your actual WorkflowAI API token. You can obtain your API token from your WorkflowAI dashboard.
 
-### 4. Save and Restart
+### 4. Save
 
 After adding the configuration:
 1. Save the settings
-2. Restart Cursor to ensure the MCP server connection is established
 
 Once configured, you'll be able to use WorkflowAI's capabilities directly within Cursor through the MCP integration.
\ No newline at end of file
---FILE---
@@ -39,4 +39,6 @@ Replace `<your API token here>` with your actual WorkflowAI API token. You can o
 After adding the configuration:
 1. Save the settings
 
-Once configured, you'll be able to use WorkflowAI's capabilities directly within Cursor through the MCP integration.
\ No newline at end of file
+Once configured, you'll be able to use WorkflowAI's capabilities directly within Cursor through the MCP integration.
+
+<!-- TODO: Add a direct link to install the MCP using Cursor deeplinks (see https://docs.cursor.com/deeplinks#markdown) -->
\ No newline at end of file
---FILE---
@@ -41,4 +41,8 @@ After adding the configuration:
 
 Once configured, you'll be able to use WorkflowAI's capabilities directly within Cursor through the MCP integration.
 
-<!-- TODO: Add a direct link to install the MCP using Cursor deeplinks (see https://docs.cursor.com/deeplinks#markdown) -->
\ No newline at end of file
+<!-- TODO: Add a direct link to install the MCP using Cursor deeplinks (see https://docs.cursor.com/deeplinks#markdown) -->
+
+<Callout type="info">
+**TODO:** Add a direct link to install the MCP using Cursor deeplinks (see [Cursor deeplinks documentation](https://docs.cursor.com/deeplinks#markdown))
+</Callout>
\ No newline at end of file
---FILE---
@@ -41,6 +41,16 @@ After adding the configuration:
 
 Once configured, you'll be able to use WorkflowAI's capabilities directly within Cursor through the MCP integration.
 
+## Alternative Setup: Using Claude Code
+
+If you prefer to use Claude Code, you can set up the MCP server with a single command:
+
+```bash
+claude mcp add workflowai https://api.workflowai.com/mcp/sse/ -H "Authorization: Bearer <API_KEY_HERE>" --transport http
+```
+
+Replace `<API_KEY_HERE>` with your actual WorkflowAI API token.
+
 <!-- TODO: Add a direct link to install the MCP using Cursor deeplinks (see https://docs.cursor.com/deeplinks#markdown) -->
 
 <Callout type="info">
---FILE---
@@ -6,6 +6,12 @@ title: Setup
 
 To connect to the WorkflowAI MCP server, follow these steps:
 
+To connect to the WorkflowAI MCP server using Streamable HTTP transport, follow these steps:
+
+To connect to the WorkflowAI MCP server using Streamable HTTP transport, follow these steps:
+
+To connect to the WorkflowAI MCP server using Streamable HTTP transport, follow these steps:
+
 ### 1. Access Cursor Settings
 
 1. Open Cursor
@@ -51,6 +57,8 @@ claude mcp add workflowai https://api.workflowai.com/mcp/sse/ -H "Authorization:
 
 Replace `<API_KEY_HERE>` with your actual WorkflowAI API token.
 
+This command configures the MCP server to use Streamable HTTP transport for communication.
+
 <!-- TODO: Add a direct link to install the MCP using Cursor deeplinks (see https://docs.cursor.com/deeplinks#markdown) -->
 
 <Callout type="info">
---FILE---
@@ -2,65 +2,62 @@
 title: Setup
 ---
 
-## MCP Server Installation
+# MCP Server Installation
 
-To connect to the WorkflowAI MCP server, follow these steps:
+## Pre-requisite: Get Your API key
 
-To connect to the WorkflowAI MCP server using Streamable HTTP transport, follow these steps:
+You can browse [this page](https://workflowai.com/keys) to get your WorkflowAI API key
 
-To connect to the WorkflowAI MCP server using Streamable HTTP transport, follow these steps:
-
-To connect to the WorkflowAI MCP server using Streamable HTTP transport, follow these steps:
-
-### 1. Access Cursor Settings
+## Setup WorkflowAI MCP service for [Cursor](https://www.cursor.com/)
 
 1. Open Cursor
 2. Go to `Settings...`
 3. Navigate to `Cursor settings`
 4. Select `Tools & integrations`
-
-### 2. Configure MCP Server
+5. Press `New MCP Server`
 
 Add the following configuration to your MCP servers config:
 
 ```json
 {
   "mcpServers": {
     "workflowai": {
-      "url": "https://api.workflowai.com/mcp/sse/",
+      "url": "https://run.workflowai.com/mcp/sse/",
       "headers": {
-        "Authorization": "Bearer <your API token here>"
+        "Authorization": "Bearer <YOUR_API_KEY_HERE>"
       }
     }
   }
 }
 ```
 
-### 3. Get Your API Token
-
-Replace `<your API token here>` with your actual WorkflowAI API token. You can obtain your API token from your WorkflowAI dashboard.
-
-### 4. Save
+Replace `<YOUR_API_KEY_HERE>` with your actual WorkflowAI API token.
 
-After adding the configuration:
-1. Save the settings
+Cursor UI should now look like this (note the green indicator and the number of tools enabled displayed):
+![Cursor is now properly set up](/images/ai-engineer/cursor-setup-ok.png)
 
-Once configured, you'll be able to use WorkflowAI's capabilities directly within Cursor through the MCP integration.
+Once configured, you'll be able to use WorkflowAI's capabilities directly within Cursor through the MCP integration. Check the list of tools in the WorkflowAI part of `Tools & integrations` for more details about the available tools.
 
-## Alternative Setup: Using Claude Code
+## Alternative Setup: Using [Claude Code](https://docs.anthropic.com/en/docs/claude-code/overview)
 
 If you prefer to use Claude Code, you can set up the MCP server with a single command:
 
 ```bash
-claude mcp add workflowai https://api.workflowai.com/mcp/sse/ -H "Authorization: Bearer <API_KEY_HERE>" --transport http
+claude mcp add workflowai https://api.workflowai.com/mcp/sse/ -H "Authorization: Bearer <YOUR_API_KEY_HERE>" --transport http
 ```
 
-Replace `<API_KEY_HERE>` with your actual WorkflowAI API token.
+Replace `<YOUR_API_KEY_HERE>` with your actual WorkflowAI API token.
+
+To check that your MCP client is correctly initialized, you can do:
+
+```bash
+claude mcp list
+```
 
-This command configures the MCP server to use Streamable HTTP transport for communication.
+And check that `workflowai` is present.
 
 <!-- TODO: Add a direct link to install the MCP using Cursor deeplinks (see https://docs.cursor.com/deeplinks#markdown) -->
 
 <Callout type="info">
 **TODO:** Add a direct link to install the MCP using Cursor deeplinks (see [Cursor deeplinks documentation](https://docs.cursor.com/deeplinks#markdown))
-</Callout>
\ No newline at end of file
+</Callout>

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Documentation updates add and refine MCP installation instructions, examples, and screenshots exactly as outlined in the PR description.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Changes replace placeholder content with detailed WorkflowAI MCP setup steps and related guidance, fully consistent with the stated documentation goal.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both perspectives find the documentation edits closely match the stated goal of adding and refining MCP server installation instructions.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
