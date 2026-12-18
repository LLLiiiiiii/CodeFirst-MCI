# PR Annotation: 3166296433

## 📊 PR Metadata

- **PR ID:** 3166296433
- **PR Number:** #5024
- **Agent:** Cursor
- **Task Type:** Feature
- **GitHub URL:** https://github.com/RooCodeInc/Roo-Code/pull/5024

## 📈 Code Change Statistics

- **Files Changed:** 4
  - Source files: 2
  - Test files: 2
  - Doc files: 0
  - Config files: 1
- **Lines:** +251 / -1 (total churn: 252)
- **File types:** .ts:4

---

## 📝 PR Title

```
Add option for allowed MCPs
```

## 📄 PR Description (Body)

```
A new `allowedMcpServers` option was added to the mode configuration, enabling restrictions on MCP server access.

*   The `groupOptionsSchema` in `packages/types/src/mode.ts` was updated to include an optional `allowedMcpServers` array of strings.
*   A new `McpServerRestrictionError` class was introduced in `src/shared/modes.ts` to provide specific error messages when restrictions are violated.
*   The `isToolAllowedForMode` function in `src/shared/modes.ts` was modified to enforce these restrictions for `use_mcp_tool` and `access_mcp_resource` calls.
    *   If a `server_name` is provided and not in the allowed list, an `McpServerRestrictionError` is thrown.
    *   Requests without a `server_name` (e.g., partial streaming requests) are permitted.
*   Comprehensive tests were added to `src/shared/__tests__/modes.spec.ts` to validate the restriction logic, covering permitted/rejected servers, unrestricted modes, and error messages.
*   Schema validation tests were added to `src/core/config/__tests__/ModeConfig.spec.ts` to ensure the `allowedMcpServers` field is correctly parsed and validated.

This change provides granular control over which MCP servers a mode can interact with.
<!-- ELLIPSIS_HIDDEN -->

----

> [!IMPORTANT]
> Adds `allowedMcpServers` option to restrict MCP server access in modes, with error handling and comprehensive tests.
> 
>   - **Behavior**:
>     - Adds `allowedMcpServers` option to `groupOptionsSchema` in `mode.ts` for restricting MCP server access.
>     - Updates `isToolAllowedForMode` in `modes.ts` to enforce MCP server restrictions, throwing `McpServerRestrictionError` for disallowed servers.
>     - Allows requests without `server_name` (e.g., partial streaming requests).
>   - **Error Handling**:
>     - Introduces `McpServerRestrictionError` in `modes.ts` for specific error messaging when MCP server restrictions are violated.
>   - **Testing**:
>     - Adds tests in `modes.spec.ts` to validate MCP server restriction logic, including allowed/rejected servers and error messages.
>     - Adds schema validation tests in `ModeConfig.spec.ts` for `allowedMcpServers` field parsing and validation.
> 
> <sup>This description was created by </sup>[<img alt="Ellipsis" src="https://img.shields.io/badge/Ellipsis-blue?color=175173">](https://www.ellipsis.dev?ref=RooCodeInc%2FRoo-Code&utm_source=github&utm_medium=referral)<sup> for cecacba17481987d421fdbf75041516e11d0bce5. You can [customize](https://app.ellipsis.dev/RooCodeInc/settings/summaries) this summary. It will automatically update as commits are pushed.</sup>

<!-- ELLIPSIS_HIDDEN -->
```

---

## 📁 Files Changed

packages/types/src/mode.ts|src/core/config/__tests__/ModeConfig.spec.ts|src/shared/__tests__/modes.spec.ts|src/shared/modes.ts

---

## 🔧 Code Patches (Full Diffs)

@@ -26,6 +26,7 @@ export const groupOptionsSchema = z.object({
 			{ message: "Invalid regular expression pattern" },
 		),
 	description: z.string().optional(),
+	allowedMcpServers: z.array(z.string()).optional(),
 })
 
 export type GroupOptions = z.infer<typeof groupOptionsSchema>
---FILE---
@@ -176,6 +176,67 @@ describe("CustomModeSchema", () => {
 		})
 	})
 
+	describe("allowedMcpServers", () => {
+		it("validates a mode with MCP server restrictions", () => {
+			const modeWithMcpRestrictions = {
+				slug: "weather-mode",
+				name: "Weather Mode",
+				roleDefinition: "Weather analysis mode",
+				groups: ["read", ["mcp", { allowedMcpServers: ["weather-server", "climate-server"] }]],
+			}
+
+			const modeWithDescription = {
+				slug: "data-mode",
+				name: "Data Mode",
+				roleDefinition: "Data analysis mode",
+				groups: [
+					"read",
+					["mcp", { allowedMcpServers: ["database-server"], description: "Database server only" }],
+				],
+			}
+
+			expect(() => modeConfigSchema.parse(modeWithMcpRestrictions)).not.toThrow()
+			expect(() => modeConfigSchema.parse(modeWithDescription)).not.toThrow()
+		})
+
+		it("accepts empty allowedMcpServers array", () => {
+			const modeWithEmptyMcpList = {
+				slug: "no-mcp-mode",
+				name: "No MCP Mode",
+				roleDefinition: "Mode without MCP access",
+				groups: ["read", ["mcp", { allowedMcpServers: [] }]],
+			}
+
+			expect(() => modeConfigSchema.parse(modeWithEmptyMcpList)).not.toThrow()
+		})
+
+		it("validates that allowedMcpServers contains only strings", () => {
+			const modeWithInvalidMcpList = {
+				slug: "invalid-mode",
+				name: "Invalid Mode",
+				roleDefinition: "Invalid mode",
+				groups: ["read", ["mcp", { allowedMcpServers: ["valid-server", 123, "another-server"] }]],
+			}
+
+			expect(() => modeConfigSchema.parse(modeWithInvalidMcpList)).toThrow()
+		})
+
+		it("allows combining fileRegex and allowedMcpServers in different groups", () => {
+			const modeWithBothRestrictions = {
+				slug: "restricted-mode",
+				name: "Restricted Mode",
+				roleDefinition: "Mode with multiple restrictions",
+				groups: [
+					"read",
+					["edit", { fileRegex: "\\.md$", description: "Markdown files only" }],
+					["mcp", { allowedMcpServers: ["weather-server"], description: "Weather server only" }],
+				],
+			}
+
+			expect(() => modeConfigSchema.parse(modeWithBothRestrictions)).not.toThrow()
+		})
+	})
+
 	const validBaseMode = {
 		slug: "123e4567-e89b-12d3-a456-426614174000",
 		name: "Test Mode",
---FILE---
@@ -9,7 +9,14 @@ vi.mock("../../core/prompts/sections/custom-instructions", () => ({
 	addCustomInstructions: vi.fn().mockResolvedValue("Combined instructions"),
 }))
 
-import { isToolAllowedForMode, FileRestrictionError, getFullModeDetails, modes, getModeSelection } from "../modes"
+import {
+	isToolAllowedForMode,
+	FileRestrictionError,
+	McpServerRestrictionError,
+	getFullModeDetails,
+	modes,
+	getModeSelection,
+} from "../modes"
 import { addCustomInstructions } from "../../core/prompts/sections/custom-instructions"
 
 describe("isToolAllowedForMode", () => {
@@ -247,6 +254,164 @@ describe("isToolAllowedForMode", () => {
 		})
 	})
 
+	describe("MCP server restrictions", () => {
+		const customModesWithMcpRestrictions: ModeConfig[] = [
+			{
+				slug: "restricted-mcp-mode",
+				name: "Restricted MCP Mode",
+				roleDefinition: "You are a mode with MCP restrictions",
+				groups: [
+					"read",
+					[
+						"mcp",
+						{
+							allowedMcpServers: ["weather-server", "file-server"],
+							description: "Weather and file servers only",
+						},
+					],
+				],
+			},
+			{
+				slug: "unrestricted-mcp-mode",
+				name: "Unrestricted MCP Mode",
+				roleDefinition: "You are a mode without MCP restrictions",
+				groups: ["read", "mcp"],
+			},
+		]
+
+		it("allows using permitted MCP servers", () => {
+			// Should allow weather-server
+			expect(
+				isToolAllowedForMode("use_mcp_tool", "restricted-mcp-mode", customModesWithMcpRestrictions, undefined, {
+					server_name: "weather-server",
+					tool_name: "get_forecast",
+					arguments: '{"city": "San Francisco"}',
+				}),
+			).toBe(true)
+
+			// Should allow file-server
+			expect(
+				isToolAllowedForMode("use_mcp_tool", "restricted-mcp-mode", customModesWithMcpRestrictions, undefined, {
+					server_name: "file-server",
+					tool_name: "read_file",
+					arguments: '{"path": "test.txt"}',
+				}),
+			).toBe(true)
+
+			// Should allow access_mcp_resource with permitted servers
+			expect(
+				isToolAllowedForMode(
+					"access_mcp_resource",
+					"restricted-mcp-mode",
+					customModesWithMcpRestrictions,
+					undefined,
+					{
+						server_name: "weather-server",
+						uri: "weather://current",
+					},
+				),
+			).toBe(true)
+		})
+
+		it("rejects using non-permitted MCP servers", () => {
+			// Should reject database-server
+			expect(() =>
+				isToolAllowedForMode("use_mcp_tool", "restricted-mcp-mode", customModesWithMcpRestrictions, undefined, {
+					server_name: "database-server",
+					tool_name: "query",
+					arguments: '{"sql": "SELECT * FROM users"}',
+				}),
+			).toThrow(McpServerRestrictionError)
+			expect(() =>
+				isToolAllowedForMode("use_mcp_tool", "restricted-mcp-mode", customModesWithMcpRestrictions, undefined, {
+					server_name: "database-server",
+					tool_name: "query",
+					arguments: '{"sql": "SELECT * FROM users"}',
+				}),
+			).toThrow(/weather-server, file-server/)
+			expect(() =>
+				isToolAllowedForMode("use_mcp_tool", "restricted-mcp-mode", customModesWithMcpRestrictions, undefined, {
+					server_name: "database-server",
+					tool_name: "query",
+					arguments: '{"sql": "SELECT * FROM users"}',
+				}),
+			).toThrow(/Weather and file servers only/)
+
+			// Should reject access_mcp_resource with non-permitted servers
+			expect(() =>
+				isToolAllowedForMode(
+					"access_mcp_resource",
+					"restricted-mcp-mode",
+					customModesWithMcpRestrictions,
+					undefined,
+					{
+						server_name: "database-server",
+						uri: "database://users",
+					},
+				),
+			).toThrow(McpServerRestrictionError)
+		})
+
+		it("allows unrestricted modes to use any MCP server", () => {
+			// Should allow any server for unrestricted mode
+			expect(
+				isToolAllowedForMode(
+					"use_mcp_tool",
+					"unrestricted-mcp-mode",
+					customModesWithMcpRestrictions,
+					undefined,
+					{
+						server_name: "any-server",
+						tool_name: "any_tool",
+						arguments: "{}",
+					},
+				),
+			).toBe(true)
+
+			expect(
+				isToolAllowedForMode(
+					"access_mcp_resource",
+					"unrestricted-mcp-mode",
+					customModesWithMcpRestrictions,
+					undefined,
+					{
+						server_name: "any-server",
+						uri: "any://resource",
+					},
+				),
+			).toBe(true)
+		})
+
+		it("allows MCP tools without server_name parameter for partial requests", () => {
+			// Should allow partial MCP tool requests without server_name (streaming scenarios)
+			expect(
+				isToolAllowedForMode("use_mcp_tool", "restricted-mcp-mode", customModesWithMcpRestrictions, undefined, {
+					tool_name: "get_forecast",
+				}),
+			).toBe(true)
+
+			expect(
+				isToolAllowedForMode(
+					"use_mcp_tool",
+					"restricted-mcp-mode",
+					customModesWithMcpRestrictions,
+					undefined,
+					{},
+				),
+			).toBe(true)
+		})
+
+		it("uses description in MCP server restriction error", () => {
+			expect(() =>
+				isToolAllowedForMode("use_mcp_tool", "restricted-mcp-mode", customModesWithMcpRestrictions, undefined, {
+					server_name: "forbidden-server",
+					tool_name: "test",
+					arguments: "{}",
+				}),
+			).toThrow(/Weather and file servers only/)
+		})
+	})
+
 	it("handles non-existent modes", () => {
 		expect(isToolAllowedForMode("write_to_file", "non-existent", customModes)).toBe(false)
 	})
---FILE---
@@ -205,6 +205,16 @@ export class FileRestrictionError extends Error {
 	}
 }
 
+// Custom error class for MCP server restrictions
+export class McpServerRestrictionError extends Error {
+	constructor(mode: string, allowedServers: string[], description: string | undefined, serverName: string) {
+		super(
+			`This mode (${mode}) can only use MCP servers: ${allowedServers.join(", ")}${description ? ` (${description})` : ""}. Got: ${serverName}`,
+		)
+		this.name = "McpServerRestrictionError"
+	}
+}
+
 export function isToolAllowedForMode(
 	tool: string,
 	modeSlug: string,
@@ -267,6 +277,19 @@ export function isToolAllowedForMode(
 			}
 		}
 
+		// For the mcp group, check allowed MCP servers if specified
+		if (groupName === "mcp" && options.allowedMcpServers) {
+			const serverName = toolParams?.server_name
+			if (serverName && !options.allowedMcpServers.includes(serverName)) {
+				throw new McpServerRestrictionError(
+					mode.name,
+					options.allowedMcpServers,
+					options.description,
+					serverName,
+				)
+			}
+		}
+
 		return true
 	}
 

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** All described components are implemented: schema update, error class, enforcement logic with proper handling of requests with/without server_name, and comprehensive test coverage for both restriction logic and schema validation.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Implementation correctly enforces MCP server restrictions with proper error handling, allows partial requests without server_name, and includes thorough test coverage validating all described behaviors.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the feature is fully implemented as described with proper error handling and comprehensive testing.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
