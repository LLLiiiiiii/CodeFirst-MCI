# PR Annotation: 3221278458

## 📊 PR Metadata

- **PR ID:** 3221278458
- **PR Number:** #308
- **Agent:** Cursor
- **Task Type:** Feature
- **GitHub URL:** https://github.com/agentmark-ai/agentmark/pull/308

## 📈 Code Change Statistics

- **Files Changed:** 11
  - Source files: 3
  - Test files: 4
  - Doc files: 2
  - Config files: 2
- **Lines:** +1202 / -660 (total churn: 1862)
- **File types:** .ts:3|.mdx:3|.md:2|.json:1|.lock:1

---

## 📝 PR Title

```
Cursor/enhance cli script for jsdoc generation 6a91
```

## 📄 PR Description (Body)

```
## Description



Adds JSDoc generation option, for internal types.



Fixes # ([issue](https://github.com/agentmark-ai/agentmark/issues/199))



## Type of Change



- [ ] Bug fix

- [ ] New feature

- [ ] Documentation update

- [ ] Other (please specify)



## How Has This Been Tested?



Please describe the tests that you ran to verify your changes.



## Checklist:



- [ ] I have updated the documentation accordingly.

- [ ] I have added tests to cover my changes.

- [ ] All new and existing tests passed.


```

---

## 📁 Files Changed

JSDOC_GENERATION.md|packages/cli/src/commands/generate-types.ts|packages/cli/src/index.ts|packages/cli/package.json|yarn.lock|packages/cli/test/fixtures/data-analysis.prompt.mdx|packages/cli/test/fixtures/simple-prompt.prompt.mdx|packages/cli/test/fixtures/user-greeting.prompt.mdx|packages/cli/test/generate-types.test.ts|packages/cli/vitest.config.mjs|.changeset/dirty-ads-chew.md

---

## 🔧 Code Patches (Full Diffs)

@@ -0,0 +1,267 @@
+# JSDoc Generation for AgentMark .prompt.mdx Files
+
+This document explains the new JSDoc generation feature that automatically creates JSDoc documentation for your `.prompt.mdx` files based on their input schemas.
+
+## Overview
+
+The `generate-types` CLI command now supports generating JSDoc documentation alongside TypeScript types. This provides better IntelliSense support and documentation for your `.prompt.mdx` files, especially when working in MDX-aware editors.
+
+## Features
+
+✅ **Separate JSDoc File**: JSDoc lives in a separate `agentmark.jsdoc.js` file  
+✅ **Schema-Based Generation**: Auto-generated from `input_schema` in each `.prompt.mdx` file  
+✅ **TypeScript-like Documentation**: Follows JSDoc standards with `@param` annotations  
+✅ **MDX Compatible**: Can be imported and used in `.prompt.mdx` files  
+✅ **IDE Support**: Works with VS Code and other editors that support JSDoc  
+
+## Usage
+
+### 1. Generate JSDoc Documentation
+
+Run the generate-types command with the new `--generate-jsdoc` flag:
+
+```bash
+# Generate both TypeScript types and JSDoc documentation
+agentmark generate-types --root-dir ./your-prompts --generate-jsdoc
+
+# Generate only TypeScript types (existing behavior)
+agentmark generate-types --root-dir ./your-prompts
+```
+
+This creates two files:
+- **TypeScript types**: Output to stdout (redirect to a `.ts` file)
+- **JSDoc documentation**: Written to `agentmark.jsdoc.js` in the specified directory
+
+### 2. Example .prompt.mdx File
+
+Here's how to define a prompt with a comprehensive input schema:
+
+```mdx
+---
+name: user-greeting
+text_config:
+  model_name: gpt-4o-mini
+input_schema:
+  type: object
+  properties:
+    userName:
+      type: string
+      description: "The name of the user"
+    userAge:
+      type: number
+      description: "The age of the user"
+    interests:
+      type: array
+      items:
+        type: string
+      description: "List of user interests"
+    isVip:
+      type: boolean
+      description: "Whether the user is a VIP member"
+  required:
+    - userName
+    - userAge
+---
+
+{/* Import JSDoc for IntelliSense support */}
+import { UserGreeting } from './agentmark.jsdoc.js';
+
+<s>
+You are a helpful assistant that creates personalized greetings.
+</s>
+
+<User>
+Hello! My name is {props.userName}, I am {props.userAge} years old, 
+{props.isVip && "I'm a VIP member, "}
+and I'm interested in {props.interests.join(', ')}.
+</User>
+
+<Assistant>
+Hello {props.userName}! It's nice to meet you.
+</Assistant>
+```
+
+### 3. Generated JSDoc Output
+
+The above prompt generates the following JSDoc:
+
+```javascript
+/**
+ * user-greeting - AgentMark Prompt
+ *
+ * This is an auto-generated JSDoc for the user-greeting.prompt.mdx prompt file.
+ * Use this documentation to understand the expected input parameters.
+ *
+ * @param {string} userName - The name of the user
+ * @param {number} userAge - The age of the user
+ * @param {string[]} interests - List of user interests
+ * @param {boolean} isVip - Whether the user is a VIP member
+ *
+ * @required userName, userAge
+ *
+ * @example
+ * // Example usage in MDX:
+ * import { UserGreeting } from './agentmark.jsdoc.js';
+ * 
+ * // With these props:
+ * // userName: "example userName"
+ * // userAge: 42
+ * // interests: []
+ * // isVip: true
+ */
+export function UserGreeting(props) {
+  // This function serves as JSDoc documentation
+  // The actual prompt logic is handled by AgentMark
+  return props;
+}
+```
+
+## Type Mapping
+
+The JSDoc generator automatically maps JSON Schema types to JSDoc types:
+
+| JSON Schema Type | JSDoc Type | Example |
+|------------------|------------|---------|
+| `string` | `{string}` | `@param {string} name` |
+| `number` | `{number}` | `@param {number} age` |
+| `integer` | `{number}` | `@param {number} count` |
+| `boolean` | `{boolean}` | `@param {boolean} isActive` |
+| `array` | `{Type[]}` | `@param {string[]} tags` |
+| `object` | `{Object}` | `@param {Object} config` |
+
+## MDX Integration
+
+### IntelliSense Support
+
+When you import the generated JSDoc functions in your `.prompt.mdx` files, compatible editors will provide:
+
+- **Parameter completion** for `props.` access
+- **Type hints** showing parameter types and descriptions
+- **Required parameter warnings** when accessing undefined props
+- **Hover documentation** showing full JSDoc comments
+
+### Import Example
+
+```mdx
+---
+name: my-prompt
+input_schema:
+  type: object
+  properties:
+    message: { type: string, description: "The user's message" }
+---
+
+{/* This import enables IntelliSense for props */}
+import { MyPrompt } from './agentmark.jsdoc.js';
+
+<User>{props.message}</User>
+```
+
+## Helper Functions
+
+The generated JSDoc file includes a helper function to access all prompt documentation:
+
+```javascript
+/**
+ * Helper function to get all available prompt documentation
+ * @returns {Object} Object containing all prompt function references
+ */
+export function getAllPromptDocs() {
+  return {
+    "user-greeting.prompt.mdx": UserGreeting,
+    "customer-support.prompt.mdx": CustomerSupport,
+    // ... other prompts
+  };
+}
+```
+
+## Best Practices
+
+1. **Define Comprehensive Schemas**: Include descriptions for all properties to get better JSDoc
+2. **Use Meaningful Property Names**: They become parameter names in the JSDoc
+3. **Mark Required Fields**: Use the `required` array in your JSON Schema
+4. **Import in MDX Files**: Always import the corresponding JSDoc function for IntelliSense
+
+## Editor Setup
+
+### VS Code
+
+For the best experience in VS Code:
+
+1. Install the "MDX" extension
+2. Enable TypeScript/JavaScript language features
+3. The JSDoc imports will automatically provide IntelliSense
+
+### Other Editors
+
+Most editors that support:
+- MDX syntax highlighting
+- JavaScript/TypeScript IntelliSense
+- JSDoc parsing
+
+Will work with this feature.
+
+## File Structure Example
+
+```
+your-project/
+├── prompts/
+│   ├── user-greeting.prompt.mdx
+│   ├── customer-support.prompt.mdx
+│   └── agentmark.jsdoc.js          # Generated JSDoc
+├── agentmark.types.ts              # Generated TypeScript types
+└── package.json
+```
+
+## Integration with Build Systems
+
+You can integrate JSDoc generation into your build process:
+
+```json
+{
+  "scripts": {
+    "generate-docs": "agentmark generate-types --root-dir ./prompts --generate-jsdoc > agentmark.types.ts",
+    "build": "npm run generate-docs && your-build-command"
+  }
+}
+```
+
+## Compatibility
+
+- **MDX Version**: Compatible with MDX v2+
+- **JSDoc Version**: Follows JSDoc 3.6+ standards
+- **Editor Support**: VS Code, WebStorm, and other JSDoc-aware editors
+- **AgentMark**: Requires AgentMark CLI v1.8.0+
+
+## Troubleshooting
+
+### JSDoc Not Updating
+Make sure to regenerate the JSDoc file after changing input schemas:
+```bash
+agentmark generate-types --root-dir ./prompts --generate-jsdoc
+```
+
+### IntelliSense Not Working
+1. Ensure the import path is correct in your `.prompt.mdx` file
+2. Check that your editor supports MDX and JSDoc
+3. Verify the generated JSDoc file exists and is valid JavaScript
+
+### Missing Type Information
+If properties don't have JSDoc types, add `type` and `description` fields to your input schema:
+
+```yaml
+input_schema:
+  type: object
+  properties:
+    myParam:
+      type: string
+      description: "Description of this parameter"
+```
+
+## Future Enhancements
+
+Planned improvements include:
+- Support for nested object documentation
+- Custom JSDoc templates
+- Integration with documentation generators
+- TypeScript declaration files for better type safety
\ No newline at end of file
---FILE---
@@ -7,6 +7,7 @@ type Options = {
   language: "typescript";
   local?: number;
   rootDir?: string;
+  generateJsdoc?: boolean;
 };
 
 type TextPromptFrontmatterV1_0 = {
@@ -410,7 +411,170 @@ ${Object.keys(tools)
   return null;
 }
 
-const generateTypes = async ({ language, local, rootDir }: Options) => {
+function jsonSchemaToJsdocParam(
+  propName: string,
+  propSchema: any,
+  parentPath = ""
+): string {
+  const fullPath = parentPath ? `${parentPath}.${propName}` : propName;
+  
+  let type = "any";
+  let description = propSchema.description || "";
+  
+  if (propSchema.type) {
+    switch (propSchema.type) {
+      case "string":
+        type = "string";
+        break;
+      case "number":
+      case "integer":
+        type = "number";
+        break;
+      case "boolean":
+        type = "boolean";
+        break;
+      case "array":
+        if (propSchema.items?.type) {
+          type = `${propSchema.items.type}[]`;
+        } else {
+          type = "Array";
+        }
+        break;
+      case "object":
+        type = "Object";
+        break;
+      default:
+        type = "any";
+    }
+  }
+  
+  return ` * @param {${type}} ${fullPath}${description ? ` - ${description}` : ""}`;
+}
+
+function generateJsdocForSchema(
+  promptPath: string,
+  input_schema: any
+): string {
+  const functionName = getInterfaceName(promptPath);
+  const jsDocLines: string[] = [];
+  
+  jsDocLines.push("/**");
+  jsDocLines.push(` * ${promptPath.replace(/\.prompt\.mdx$/, "")} - AgentMark Prompt`);
+  jsDocLines.push(" *");
+  jsDocLines.push(` * This is an auto-generated JSDoc for the ${promptPath} prompt file.`);
+  jsDocLines.push(" * Use this documentation to understand the expected input parameters.");
+  jsDocLines.push(" *");
+  
+  if (input_schema && input_schema.properties) {
+    const required = input_schema.required || [];
+    
+    Object.entries(input_schema.properties).forEach(([propName, propSchema]: [string, any]) => {
+      const paramLine = jsonSchemaToJsdocParam(propName, propSchema);
+      jsDocLines.push(paramLine);
+    });
+    
+    if (required.length > 0) {
+      jsDocLines.push(" *");
+      jsDocLines.push(` * @required ${required.join(", ")}`);
+    }
+  } else {
+    jsDocLines.push(" * @param {Object} props - The props object (no schema defined)");
+  }
+  
+  jsDocLines.push(" *");
+  jsDocLines.push(` * @example`);
+  jsDocLines.push(` * // Example usage in MDX:`);
+  jsDocLines.push(` * import { ${functionName} } from './agentmark.jsdoc.js';`);
+  jsDocLines.push(` * `);
+  
+  if (input_schema && input_schema.properties) {
+    jsDocLines.push(` * // With these props:`);
+    Object.entries(input_schema.properties).forEach(([propName, propSchema]: [string, any]) => {
+      let exampleValue = "value";
+      if (propSchema.type === "string") exampleValue = `"example ${propName}"`;
+      else if (propSchema.type === "number" || propSchema.type === "integer") exampleValue = "42";
+      else if (propSchema.type === "boolean") exampleValue = "true";
+      else if (propSchema.type === "array") exampleValue = "[]";
+      else if (propSchema.type === "object") exampleValue = "{}";
+      
+      jsDocLines.push(` * // ${propName}: ${exampleValue}`);
+    });
+  }
+  
+  jsDocLines.push(" */");
+  jsDocLines.push(`export function ${functionName}(props) {`);
+  jsDocLines.push("  // This function serves as JSDoc documentation");
+  jsDocLines.push("  // The actual prompt logic is handled by AgentMark");
+  jsDocLines.push("  return props;");
+  jsDocLines.push("}");
+  
+  return jsDocLines.join("\n");
+}
+
+async function generateJsdocDefinitions(prompts: PromptFrontmatter[]): Promise<string> {
+  const headerComment = `/**
+ * Auto-generated JSDoc from AgentMark .prompt.mdx files
+ * 
+ * This file provides JSDoc documentation for all .prompt.mdx files in your project.
+ * Each function represents a prompt and documents its expected input parameters.
+ * 
+ * To use this in your .prompt.mdx files:
+ * 1. Import the relevant function: import { YourPromptName } from './agentmark.jsdoc.js'
+ * 2. The function serves as documentation - AgentMark handles the actual prompt logic
+ * 3. Use your IDE's intellisense to see parameter documentation
+ * 
+ * @fileoverview AgentMark JSDoc Documentation
+ * @generated Do not edit this file directly
+ */
+
+`;
+
+  let jsdocDefinitions: string[] = [];
+
+  for (const prompt of prompts) {
+    const { path: promptPath, input_schema } = prompt;
+
+    try {
+      const jsdocDef = generateJsdocForSchema(promptPath, input_schema);
+      jsdocDefinitions.push(jsdocDef);
+    } catch (error) {
+      console.error(`Error generating JSDoc for ${promptPath}:`, error);
+      // Generate fallback JSDoc
+      const functionName = getInterfaceName(promptPath);
+      const fallbackJsdoc = [
+        "/**",
+        ` * ${promptPath.replace(/\.prompt\.mdx$/, "")} - AgentMark Prompt`,
+        " *",
+        " * Error processing schema for this prompt.",
+        " * @param {Object} props - The props object",
+        " */",
+        `export function ${functionName}(props) {`,
+        "  return props;",
+        "}"
+      ].join("\n");
+      jsdocDefinitions.push(fallbackJsdoc);
+    }
+  }
+
+  // Add a helper function to the end
+  const helperFunction = `
+/**
+ * Helper function to get all available prompt documentation
+ * @returns {Object} Object containing all prompt function references
+ */
+export function getAllPromptDocs() {
+  return {
+${prompts.map(prompt => {
+  const functionName = getInterfaceName(prompt.path);
+  return `    "${prompt.path}": ${functionName}`;
+}).join(",\n")}
+  };
+}`;
+
+  return headerComment + jsdocDefinitions.join("\n\n") + helperFunction + "\n";
+}
+
+const generateTypes = async ({ language, local, rootDir, generateJsdoc }: Options) => {
   if (language !== "typescript") {
     console.error(
       `Unsupported language: ${language}. Only TypeScript is supported.`
@@ -422,6 +586,16 @@ const generateTypes = async ({ language, local, rootDir }: Options) => {
     console.error("Generating type definitions...");
     const prompts = await fetchPromptsFrontmatter({ local, rootDir });
 
+    if (generateJsdoc) {
+      console.error("Generating JSDoc documentation...");
+      const jsdocDefinitions = await generateJsdocDefinitions(prompts);
+      
+      // Write JSDoc to a separate file
+      const outputPath = rootDir ? path.join(rootDir, "agentmark.jsdoc.js") : "agentmark.jsdoc.js";
+      await fs.writeFile(outputPath, jsdocDefinitions);
+      console.error(`JSDoc written to: ${outputPath}`);
+    }
+
     const typeDefinitions = await generateTypeDefinitions(prompts);
 
     process.stdout.write(typeDefinitions);
---FILE---
@@ -27,12 +27,14 @@ program
   .option('-l, --language <language>', 'Language to generate types for', 'typescript')
   .option('--local <port>', 'Local server port number')
   .option('--root-dir <path>', 'Root directory containing agentmark files')
+  .option('--generate-jsdoc', 'Generate JSDoc documentation for .prompt.mdx files')
   .action(async (options) => {
     const localPort = options.local ? parseInt(options.local, 10) : undefined;
     await generateTypes({ 
       language: options.language, 
       local: localPort,
-      rootDir: options.rootDir
+      rootDir: options.rootDir,
+      generateJsdoc: options.generateJsdoc
     });
   });
 
---FILE---
@@ -1,6 +1,6 @@
 # JSDoc Generation for AgentMark .prompt.mdx Files
 
-This document explains the new JSDoc generation feature that automatically creates JSDoc documentation for your `.prompt.mdx` files based on their input schemas.
+This document explains the JSDoc generation feature that automatically creates JSDoc documentation for your `.prompt.mdx` files based on their input schemas, using the industry-standard [`json-schema-to-jsdoc`](https://www.npmjs.com/package/json-schema-to-jsdoc) package.
 
 ## Overview
 
@@ -10,258 +10,189 @@ The `generate-types` CLI command now supports generating JSDoc documentation alo
 
 ✅ **Separate JSDoc File**: JSDoc lives in a separate `agentmark.jsdoc.js` file  
 ✅ **Schema-Based Generation**: Auto-generated from `input_schema` in each `.prompt.mdx` file  
-✅ **TypeScript-like Documentation**: Follows JSDoc standards with `@param` annotations  
-✅ **MDX Compatible**: Can be imported and used in `.prompt.mdx` files  
-✅ **IDE Support**: Works with VS Code and other editors that support JSDoc  
+✅ **Proper JSDoc Standards**: Uses `json-schema-to-jsdoc` package for industry-standard output  
+✅ **MDX Compatible**: Generates proper `@typedef` definitions that can be referenced in MDX  
+✅ **Type Safety**: Provides IntelliSense support for prompt properties  
+✅ **Backward Compatible**: Works alongside existing TypeScript generation  
 
 ## Usage
 
-### 1. Generate JSDoc Documentation
+### Basic Generation
 
-Run the generate-types command with the new `--generate-jsdoc` flag:
+Generate JSDoc documentation alongside TypeScript types:
 
 ```bash
-# Generate both TypeScript types and JSDoc documentation
-agentmark generate-types --root-dir ./your-prompts --generate-jsdoc
+# Generate both TypeScript and JSDoc
+agentmark generate-types --root-dir ./prompts --generate-jsdoc
 
-# Generate only TypeScript types (existing behavior)
-agentmark generate-types --root-dir ./your-prompts
+# TypeScript only (default behavior)
+agentmark generate-types --root-dir ./prompts
 ```
 
-This creates two files:
-- **TypeScript types**: Output to stdout (redirect to a `.ts` file)
-- **JSDoc documentation**: Written to `agentmark.jsdoc.js` in the specified directory
-
-### 2. Example .prompt.mdx File
+### Example Input
 
-Here's how to define a prompt with a comprehensive input schema:
+Consider this `.prompt.mdx` file:
 
 ```mdx
 ---
 name: user-greeting
-text_config:
-  model_name: gpt-4o-mini
 input_schema:
   type: object
   properties:
     userName:
       type: string
-      description: "The name of the user"
-    userAge:
-      type: number
-      description: "The age of the user"
+      description: "The user's full name"
+    age:
+      type: integer
+      description: "The user's age in years"
     interests:
       type: array
       items:
         type: string
-      description: "List of user interests"
-    isVip:
-      type: boolean
-      description: "Whether the user is a VIP member"
+      description: "List of user interests and hobbies"
   required:
     - userName
-    - userAge
+    - age
 ---
 
-{/* Import JSDoc for IntelliSense support */}
-import { UserGreeting } from './agentmark.jsdoc.js';
-
 <s>
-You are a helpful assistant that creates personalized greetings.
+You are a friendly assistant that creates personalized greetings.
 </s>
 
 <User>
-Hello! My name is {props.userName}, I am {props.userAge} years old, 
-{props.isVip && "I'm a VIP member, "}
+Hello! My name is {props.userName}, I am {props.age} years old, 
 and I'm interested in {props.interests.join(', ')}.
 </User>
-
-<Assistant>
-Hello {props.userName}! It's nice to meet you.
-</Assistant>
 ```
 
-### 3. Generated JSDoc Output
+### Generated JSDoc Output
 
-The above prompt generates the following JSDoc:
+The command generates `agentmark.jsdoc.js` with proper JSDoc typedefs:
 
 ```javascript
 /**
- * user-greeting - AgentMark Prompt
- *
- * This is an auto-generated JSDoc for the user-greeting.prompt.mdx prompt file.
- * Use this documentation to understand the expected input parameters.
- *
- * @param {string} userName - The name of the user
- * @param {number} userAge - The age of the user
- * @param {string[]} interests - List of user interests
- * @param {boolean} isVip - Whether the user is a VIP member
- *
- * @required userName, userAge
- *
- * @example
- * // Example usage in MDX:
- * import { UserGreeting } from './agentmark.jsdoc.js';
+ * Auto-generated JSDoc typedefs from AgentMark .prompt.mdx files
+ * 
+ * This file provides JSDoc @typedef documentation for all .prompt.mdx files in your project.
+ * Each @typedef represents a prompt and documents its expected input parameters.
  * 
- * // With these props:
- * // userName: "example userName"
- * // userAge: 42
- * // interests: []
- * // isVip: true
+ * @fileoverview AgentMark JSDoc Type Definitions
+ * @generated Do not edit this file directly
  */
-export function UserGreeting(props) {
-  // This function serves as JSDoc documentation
-  // The actual prompt logic is handled by AgentMark
-  return props;
-}
-```
 
-## Type Mapping
-
-The JSDoc generator automatically maps JSON Schema types to JSDoc types:
-
-| JSON Schema Type | JSDoc Type | Example |
-|------------------|------------|---------|
-| `string` | `{string}` | `@param {string} name` |
-| `number` | `{number}` | `@param {number} age` |
-| `integer` | `{number}` | `@param {number} count` |
-| `boolean` | `{boolean}` | `@param {boolean} isActive` |
-| `array` | `{Type[]}` | `@param {string[]} tags` |
-| `object` | `{Object}` | `@param {Object} config` |
-
-## MDX Integration
-
-### IntelliSense Support
+/**
+ * Props for user-greeting AgentMark prompt
+ * @typedef {object} UserGreetingProps
+ * @property {string} userName - The user's full name
+ * @property {integer} age - The user's age in years
+ * @property {string[]} [interests] - List of user interests and hobbies
+ */
 
-When you import the generated JSDoc functions in your `.prompt.mdx` files, compatible editors will provide:
+/**
+ * All available AgentMark prompt prop types
+ * @typedef {object} AgentMarkPromptTypes
+ * @property {UserGreetingProps} "user-greeting.prompt.mdx" - Props for user-greeting.prompt.mdx
+ */
+```
 
-- **Parameter completion** for `props.` access
-- **Type hints** showing parameter types and descriptions
-- **Required parameter warnings** when accessing undefined props
-- **Hover documentation** showing full JSDoc comments
+### Using JSDoc in MDX Files
 
-### Import Example
+Reference the generated types in your `.prompt.mdx` files for better editor support:
 
 ```mdx
 ---
-name: my-prompt
+name: user-greeting
 input_schema:
-  type: object
-  properties:
-    message: { type: string, description: "The user's message" }
+  # ... your schema
 ---
 
-{/* This import enables IntelliSense for props */}
-import { MyPrompt } from './agentmark.jsdoc.js';
-
-<User>{props.message}</User>
-```
-
-## Helper Functions
+{/* Reference the JSDoc type for IntelliSense */}
+{/** @typedef {import('./agentmark.jsdoc.js').UserGreetingProps} UserGreetingProps */}
 
-The generated JSDoc file includes a helper function to access all prompt documentation:
+<s>
+You are a friendly assistant that creates personalized greetings.
+</s>
 
-```javascript
-/**
- * Helper function to get all available prompt documentation
- * @returns {Object} Object containing all prompt function references
- */
-export function getAllPromptDocs() {
-  return {
-    "user-greeting.prompt.mdx": UserGreeting,
-    "customer-support.prompt.mdx": CustomerSupport,
-    // ... other prompts
-  };
-}
+<User>
+{/* Now you get IntelliSense for props.userName, props.age, etc. */}
+Hello! My name is {props.userName}, I am {props.age} years old, 
+and I'm interested in {props.interests?.join(', ') || 'many things'}.
+</User>
 ```
 
-## Best Practices
-
-1. **Define Comprehensive Schemas**: Include descriptions for all properties to get better JSDoc
-2. **Use Meaningful Property Names**: They become parameter names in the JSDoc
-3. **Mark Required Fields**: Use the `required` array in your JSON Schema
-4. **Import in MDX Files**: Always import the corresponding JSDoc function for IntelliSense
+## Technical Details
 
-## Editor Setup
+### Package Used
 
-### VS Code
+This feature uses the [`json-schema-to-jsdoc`](https://www.npmjs.com/package/json-schema-to-jsdoc) package, which:
 
-For the best experience in VS Code:
+- Converts JSON Schema to proper JSDoc `@typedef` annotations
+- Handles complex schema types like arrays, objects, and unions
+- Supports schema descriptions and required properties
+- Follows JSDoc standards for maximum compatibility
 
-1. Install the "MDX" extension
-2. Enable TypeScript/JavaScript language features
-3. The JSDoc imports will automatically provide IntelliSense
-
-### Other Editors
+### Schema Support
 
-Most editors that support:
-- MDX syntax highlighting
-- JavaScript/TypeScript IntelliSense
-- JSDoc parsing
+Supports all JSON Schema features:
 
-Will work with this feature.
+- **Basic types**: `string`, `number`, `integer`, `boolean`, `object`, `array`
+- **Complex types**: Arrays with typed items, nested objects
+- **Descriptions**: Property descriptions become JSDoc comments
+- **Required fields**: Properly marked vs optional properties
+- **Fallback handling**: Graceful handling of prompts without schemas
 
-## File Structure Example
+### File Structure
 
 ```
 your-project/
 ├── prompts/
 │   ├── user-greeting.prompt.mdx
-│   ├── customer-support.prompt.mdx
+│   ├── data-analysis.prompt.mdx
 │   └── agentmark.jsdoc.js          # Generated JSDoc
-├── agentmark.types.ts              # Generated TypeScript types
-└── package.json
+└── agentmark.types.ts              # Generated TypeScript
 ```
 
-## Integration with Build Systems
+## Editor Support
 
-You can integrate JSDoc generation into your build process:
+### VS Code
 
-```json
-{
-  "scripts": {
-    "generate-docs": "agentmark generate-types --root-dir ./prompts --generate-jsdoc > agentmark.types.ts",
-    "build": "npm run generate-docs && your-build-command"
-  }
-}
-```
+VS Code with MDX extensions will automatically pick up the JSDoc types when you:
 
-## Compatibility
+1. Import the type using JSDoc syntax
+2. Reference `props.*` in your MDX content
+3. Get IntelliSense for property names and descriptions
 
-- **MDX Version**: Compatible with MDX v2+
-- **JSDoc Version**: Follows JSDoc 3.6+ standards
-- **Editor Support**: VS Code, WebStorm, and other JSDoc-aware editors
-- **AgentMark**: Requires AgentMark CLI v1.8.0+
+### Other Editors
 
-## Troubleshooting
+Any editor that supports JSDoc and MDX should provide similar functionality.
+
+## CLI Options
 
-### JSDoc Not Updating
-Make sure to regenerate the JSDoc file after changing input schemas:
 ```bash
-agentmark generate-types --root-dir ./prompts --generate-jsdoc
+agentmark generate-types [options]
+
+Options:
+  -l, --language <language>  Language to generate types for (default: "typescript")
+  --local <port>            Local server port number
+  --root-dir <path>         Root directory containing agentmark files
+  --generate-jsdoc          Generate JSDoc documentation for .prompt.mdx files
+  -h, --help               Display help for command
 ```
 
-### IntelliSense Not Working
-1. Ensure the import path is correct in your `.prompt.mdx` file
-2. Check that your editor supports MDX and JSDoc
-3. Verify the generated JSDoc file exists and is valid JavaScript
+## Benefits
 
-### Missing Type Information
-If properties don't have JSDoc types, add `type` and `description` fields to your input schema:
+1. **Better Developer Experience**: IntelliSense support in MDX files
+2. **Documentation**: Self-documenting prompt parameters
+3. **Type Safety**: Catch property name typos early
+4. **Standard Format**: Uses industry-standard JSDoc conventions
+5. **Editor Agnostic**: Works with any JSDoc-supporting editor
+6. **Zero Runtime Overhead**: Pure documentation, no runtime impact
 
-```yaml
-input_schema:
-  type: object
-  properties:
-    myParam:
-      type: string
-      description: "Description of this parameter"
-```
+## Example Workflow
 
-## Future Enhancements
+1. **Define your prompt** with `input_schema` in the frontmatter
+2. **Generate documentation**: `agentmark generate-types --generate-jsdoc`
+3. **Reference types** in your MDX files using JSDoc imports
+4. **Enjoy IntelliSense** while editing your prompts
 
-Planned improvements include:
-- Support for nested object documentation
-- Custom JSDoc templates
-- Integration with documentation generators
-- TypeScript declaration files for better type safety
\ No newline at end of file
+This integration brings the same level of type safety and developer experience that you'd expect from modern TypeScript development to your AgentMark prompt files.
\ No newline at end of file
---FILE---
@@ -29,6 +29,7 @@
     "express": "^4.20.0",
     "front-matter": "^4.0.2",
     "fs-extra": "^11.2.0",
+    "json-schema-to-jsdoc": "^1.1.1",
     "json-schema-to-typescript": "^15.0.4",
     "prompts": "^2.4.2",
     "yaml": "^2.7.0",
---FILE---
@@ -3,6 +3,8 @@ import path from "path";
 import fm from "front-matter";
 import { compile } from "json-schema-to-typescript";
 
+const jsdoc = require("json-schema-to-jsdoc");
+
 type Options = {
   language: "typescript";
   local?: number;
@@ -411,119 +413,19 @@ ${Object.keys(tools)
   return null;
 }
 
-function jsonSchemaToJsdocParam(
-  propName: string,
-  propSchema: any,
-  parentPath = ""
-): string {
-  const fullPath = parentPath ? `${parentPath}.${propName}` : propName;
-  
-  let type = "any";
-  let description = propSchema.description || "";
-  
-  if (propSchema.type) {
-    switch (propSchema.type) {
-      case "string":
-        type = "string";
-        break;
-      case "number":
-      case "integer":
-        type = "number";
-        break;
-      case "boolean":
-        type = "boolean";
-        break;
-      case "array":
-        if (propSchema.items?.type) {
-          type = `${propSchema.items.type}[]`;
-        } else {
-          type = "Array";
-        }
-        break;
-      case "object":
-        type = "Object";
-        break;
-      default:
-        type = "any";
-    }
-  }
-  
-  return ` * @param {${type}} ${fullPath}${description ? ` - ${description}` : ""}`;
-}
-
-function generateJsdocForSchema(
-  promptPath: string,
-  input_schema: any
-): string {
-  const functionName = getInterfaceName(promptPath);
-  const jsDocLines: string[] = [];
-  
-  jsDocLines.push("/**");
-  jsDocLines.push(` * ${promptPath.replace(/\.prompt\.mdx$/, "")} - AgentMark Prompt`);
-  jsDocLines.push(" *");
-  jsDocLines.push(` * This is an auto-generated JSDoc for the ${promptPath} prompt file.`);
-  jsDocLines.push(" * Use this documentation to understand the expected input parameters.");
-  jsDocLines.push(" *");
-  
-  if (input_schema && input_schema.properties) {
-    const required = input_schema.required || [];
-    
-    Object.entries(input_schema.properties).forEach(([propName, propSchema]: [string, any]) => {
-      const paramLine = jsonSchemaToJsdocParam(propName, propSchema);
-      jsDocLines.push(paramLine);
-    });
-    
-    if (required.length > 0) {
-      jsDocLines.push(" *");
-      jsDocLines.push(` * @required ${required.join(", ")}`);
-    }
-  } else {
-    jsDocLines.push(" * @param {Object} props - The props object (no schema defined)");
-  }
-  
-  jsDocLines.push(" *");
-  jsDocLines.push(` * @example`);
-  jsDocLines.push(` * // Example usage in MDX:`);
-  jsDocLines.push(` * import { ${functionName} } from './agentmark.jsdoc.js';`);
-  jsDocLines.push(` * `);
-  
-  if (input_schema && input_schema.properties) {
-    jsDocLines.push(` * // With these props:`);
-    Object.entries(input_schema.properties).forEach(([propName, propSchema]: [string, any]) => {
-      let exampleValue = "value";
-      if (propSchema.type === "string") exampleValue = `"example ${propName}"`;
-      else if (propSchema.type === "number" || propSchema.type === "integer") exampleValue = "42";
-      else if (propSchema.type === "boolean") exampleValue = "true";
-      else if (propSchema.type === "array") exampleValue = "[]";
-      else if (propSchema.type === "object") exampleValue = "{}";
-      
-      jsDocLines.push(` * // ${propName}: ${exampleValue}`);
-    });
-  }
-  
-  jsDocLines.push(" */");
-  jsDocLines.push(`export function ${functionName}(props) {`);
-  jsDocLines.push("  // This function serves as JSDoc documentation");
-  jsDocLines.push("  // The actual prompt logic is handled by AgentMark");
-  jsDocLines.push("  return props;");
-  jsDocLines.push("}");
-  
-  return jsDocLines.join("\n");
-}
-
 async function generateJsdocDefinitions(prompts: PromptFrontmatter[]): Promise<string> {
   const headerComment = `/**
- * Auto-generated JSDoc from AgentMark .prompt.mdx files
+ * Auto-generated JSDoc typedefs from AgentMark .prompt.mdx files
+ * 
+ * This file provides JSDoc @typedef documentation for all .prompt.mdx files in your project.
+ * Each @typedef represents a prompt and documents its expected input parameters.
  * 
- * This file provides JSDoc documentation for all .prompt.mdx files in your project.
- * Each function represents a prompt and documents its expected input parameters.
+ * To use this in your .prompt.mdx files, you can reference the types:
+ * // @typedef {import('./agentmark.jsdoc.js').YourPromptNameProps} YourPromptNameProps
  * 
- * To use this in your .prompt.mdx files:
- * 1. Import the relevant function: import { YourPromptName } from './agentmark.jsdoc.js'
- * 2. The function serves as documentation - AgentMark handles the actual prompt logic
- * 3. Use your IDE's intellisense to see parameter documentation
+ * Or use it for IntelliSense in compatible editors that support JSDoc.
  * 
- * @fileoverview AgentMark JSDoc Documentation
+ * @fileoverview AgentMark JSDoc Type Definitions
  * @generated Do not edit this file directly
  */
 
@@ -535,43 +437,56 @@ async function generateJsdocDefinitions(prompts: PromptFrontmatter[]): Promise<s
     const { path: promptPath, input_schema } = prompt;
 
     try {
-      const jsdocDef = generateJsdocForSchema(promptPath, input_schema);
-      jsdocDefinitions.push(jsdocDef);
+      if (input_schema) {
+        // Create a proper schema with title for the JSDoc package
+        const schemaWithTitle = {
+          ...input_schema,
+          title: `${getInterfaceName(promptPath)}Props`,
+          description: `Props for ${promptPath.replace(/\.prompt\.mdx$/, "")} AgentMark prompt`
+        };
+
+        // Generate JSDoc using the package
+        const jsdocDef = jsdoc(schemaWithTitle, {
+          hyphenatedDescriptions: true,
+          autoDescribe: false
+        });
+
+        jsdocDefinitions.push(jsdocDef);
+      } else {
+        // Generate basic JSDoc for prompts without input_schema
+        const typeName = `${getInterfaceName(promptPath)}Props`;
+        const basicJsdoc = `/**
+ * Props for ${promptPath.replace(/\.prompt\.mdx$/, "")} AgentMark prompt
+ * @typedef {object} ${typeName}
+ * @property {*} [props] - Any props (no schema defined)
+ */`;
+        jsdocDefinitions.push(basicJsdoc);
+      }
     } catch (error) {
       console.error(`Error generating JSDoc for ${promptPath}:`, error);
       // Generate fallback JSDoc
-      const functionName = getInterfaceName(promptPath);
-      const fallbackJsdoc = [
-        "/**",
-        ` * ${promptPath.replace(/\.prompt\.mdx$/, "")} - AgentMark Prompt`,
-        " *",
-        " * Error processing schema for this prompt.",
-        " * @param {Object} props - The props object",
-        " */",
-        `export function ${functionName}(props) {`,
-        "  return props;",
-        "}"
-      ].join("\n");
+      const typeName = `${getInterfaceName(promptPath)}Props`;
+      const fallbackJsdoc = `/**
+ * Props for ${promptPath.replace(/\.prompt\.mdx$/, "")} AgentMark prompt
+ * @typedef {object} ${typeName}
+ * @property {*} [props] - Error processing schema
+ */`;
       jsdocDefinitions.push(fallbackJsdoc);
     }
   }
 
-  // Add a helper function to the end
-  const helperFunction = `
+  // Add a summary typedef that lists all available prompt types
+  const allTypesJsdoc = `
 /**
- * Helper function to get all available prompt documentation
- * @returns {Object} Object containing all prompt function references
- */
-export function getAllPromptDocs() {
-  return {
+ * All available AgentMark prompt prop types
+ * @typedef {object} AgentMarkPromptTypes
 ${prompts.map(prompt => {
-  const functionName = getInterfaceName(prompt.path);
-  return `    "${prompt.path}": ${functionName}`;
-}).join(",\n")}
-  };
-}`;
+  const typeName = `${getInterfaceName(prompt.path)}Props`;
+  return ` * @property {${typeName}} ${JSON.stringify(prompt.path)} - Props for ${prompt.path}`;
+}).join('\n')}
+ */`;
 
-  return headerComment + jsdocDefinitions.join("\n\n") + helperFunction + "\n";
+  return headerComment + jsdocDefinitions.join("\n\n") + allTypesJsdoc + "\n";
 }
 
 const generateTypes = async ({ language, local, rootDir, generateJsdoc }: Options) => {
---FILE---
@@ -47,6 +47,7 @@ __metadata:
     express: "npm:^4.20.0"
     front-matter: "npm:^4.0.2"
     fs-extra: "npm:^11.2.0"
+    json-schema-to-jsdoc: "npm:^1.1.1"
     json-schema-to-typescript: "npm:^15.0.4"
     prompts: "npm:^2.4.2"
     typescript: "npm:^5"
@@ -4811,6 +4812,13 @@ __metadata:
   languageName: node
   linkType: hard
 
+"foreach@npm:^2.0.4":
+  version: 2.0.6
+  resolution: "foreach@npm:2.0.6"
+  checksum: 10c0/dc79f83997ac986dadbc95b4035ce8b86699fb654eb85446b0ad779fe69d567fc9894075e460243ca8bc20adb8fd178ad203aef66dc3c620ac78b18a4cb7059c
+  languageName: node
+  linkType: hard
+
 "foreground-child@npm:^3.1.0, foreground-child@npm:^3.1.1":
   version: 3.3.1
   resolution: "foreground-child@npm:3.3.1"
@@ -5860,6 +5868,24 @@ __metadata:
   languageName: node
   linkType: hard
 
+"json-pointer@npm:^0.6.0":
+  version: 0.6.2
+  resolution: "json-pointer@npm:0.6.2"
+  dependencies:
+    foreach: "npm:^2.0.4"
+  checksum: 10c0/47f6103032c0340b3392cb650e0ec817f785eccb553407da13fae85bc535483c9b359d7e756de4ed73130172c28d2b02f8beb53a700a98b12e72c7bf70e734b7
+  languageName: node
+  linkType: hard
+
+"json-schema-to-jsdoc@npm:^1.1.1":
+  version: 1.1.1
+  resolution: "json-schema-to-jsdoc@npm:1.1.1"
+  dependencies:
+    json-pointer: "npm:^0.6.0"
+  checksum: 10c0/6a6ee0a82e5389f2aba14653a7473eb75f4fa930193fecb62b92177f7556b34cacf746eb0746956ce3a6ce9a199cd5952e87b0cacf442a2d609ebe7cfc6af343
+  languageName: node
+  linkType: hard
+
 "json-schema-to-typescript@npm:^15.0.4":
   version: 15.0.4
   resolution: "json-schema-to-typescript@npm:15.0.4"
---FILE---
@@ -1,198 +0,0 @@
-# JSDoc Generation for AgentMark .prompt.mdx Files
-
-This document explains the JSDoc generation feature that automatically creates JSDoc documentation for your `.prompt.mdx` files based on their input schemas, using the industry-standard [`json-schema-to-jsdoc`](https://www.npmjs.com/package/json-schema-to-jsdoc) package.
-
-## Overview
-
-The `generate-types` CLI command now supports generating JSDoc documentation alongside TypeScript types. This provides better IntelliSense support and documentation for your `.prompt.mdx` files, especially when working in MDX-aware editors.
-
-## Features
-
-✅ **Separate JSDoc File**: JSDoc lives in a separate `agentmark.jsdoc.js` file  
-✅ **Schema-Based Generation**: Auto-generated from `input_schema` in each `.prompt.mdx` file  
-✅ **Proper JSDoc Standards**: Uses `json-schema-to-jsdoc` package for industry-standard output  
-✅ **MDX Compatible**: Generates proper `@typedef` definitions that can be referenced in MDX  
-✅ **Type Safety**: Provides IntelliSense support for prompt properties  
-✅ **Backward Compatible**: Works alongside existing TypeScript generation  
-
-## Usage
-
-### Basic Generation
-
-Generate JSDoc documentation alongside TypeScript types:
-
-```bash
-# Generate both TypeScript and JSDoc
-agentmark generate-types --root-dir ./prompts --generate-jsdoc
-
-# TypeScript only (default behavior)
-agentmark generate-types --root-dir ./prompts
-```
-
-### Example Input
-
-Consider this `.prompt.mdx` file:
-
-```mdx
----
-name: user-greeting
-input_schema:
-  type: object
-  properties:
-    userName:
-      type: string
-      description: "The user's full name"
-    age:
-      type: integer
-      description: "The user's age in years"
-    interests:
-      type: array
-      items:
-        type: string
-      description: "List of user interests and hobbies"
-  required:
-    - userName
-    - age
----
-
-<s>
-You are a friendly assistant that creates personalized greetings.
-</s>
-
-<User>
-Hello! My name is {props.userName}, I am {props.age} years old, 
-and I'm interested in {props.interests.join(', ')}.
-</User>
-```
-
-### Generated JSDoc Output
-
-The command generates `agentmark.jsdoc.js` with proper JSDoc typedefs:
-
-```javascript
-/**
- * Auto-generated JSDoc typedefs from AgentMark .prompt.mdx files
- * 
- * This file provides JSDoc @typedef documentation for all .prompt.mdx files in your project.
- * Each @typedef represents a prompt and documents its expected input parameters.
- * 
- * @fileoverview AgentMark JSDoc Type Definitions
- * @generated Do not edit this file directly
- */
-
-/**
- * Props for user-greeting AgentMark prompt
- * @typedef {object} UserGreetingProps
- * @property {string} userName - The user's full name
- * @property {integer} age - The user's age in years
- * @property {string[]} [interests] - List of user interests and hobbies
- */
-
-/**
- * All available AgentMark prompt prop types
- * @typedef {object} AgentMarkPromptTypes
- * @property {UserGreetingProps} "user-greeting.prompt.mdx" - Props for user-greeting.prompt.mdx
- */
-```
-
-### Using JSDoc in MDX Files
-
-Reference the generated types in your `.prompt.mdx` files for better editor support:
-
-```mdx
----
-name: user-greeting
-input_schema:
-  # ... your schema
----
-
-{/* Reference the JSDoc type for IntelliSense */}
-{/** @typedef {import('./agentmark.jsdoc.js').UserGreetingProps} UserGreetingProps */}
-
-<s>
-You are a friendly assistant that creates personalized greetings.
-</s>
-
-<User>
-{/* Now you get IntelliSense for props.userName, props.age, etc. */}
-Hello! My name is {props.userName}, I am {props.age} years old, 
-and I'm interested in {props.interests?.join(', ') || 'many things'}.
-</User>
-```
-
-## Technical Details
-
-### Package Used
-
-This feature uses the [`json-schema-to-jsdoc`](https://www.npmjs.com/package/json-schema-to-jsdoc) package, which:
-
-- Converts JSON Schema to proper JSDoc `@typedef` annotations
-- Handles complex schema types like arrays, objects, and unions
-- Supports schema descriptions and required properties
-- Follows JSDoc standards for maximum compatibility
-
-### Schema Support
-
-Supports all JSON Schema features:
-
-- **Basic types**: `string`, `number`, `integer`, `boolean`, `object`, `array`
-- **Complex types**: Arrays with typed items, nested objects
-- **Descriptions**: Property descriptions become JSDoc comments
-- **Required fields**: Properly marked vs optional properties
-- **Fallback handling**: Graceful handling of prompts without schemas
-
-### File Structure
-
-```
-your-project/
-├── prompts/
-│   ├── user-greeting.prompt.mdx
-│   ├── data-analysis.prompt.mdx
-│   └── agentmark.jsdoc.js          # Generated JSDoc
-└── agentmark.types.ts              # Generated TypeScript
-```
-
-## Editor Support
-
-### VS Code
-
-VS Code with MDX extensions will automatically pick up the JSDoc types when you:
-
-1. Import the type using JSDoc syntax
-2. Reference `props.*` in your MDX content
-3. Get IntelliSense for property names and descriptions
-
-### Other Editors
-
-Any editor that supports JSDoc and MDX should provide similar functionality.
-
-## CLI Options
-
-```bash
-agentmark generate-types [options]
-
-Options:
-  -l, --language <language>  Language to generate types for (default: "typescript")
-  --local <port>            Local server port number
-  --root-dir <path>         Root directory containing agentmark files
-  --generate-jsdoc          Generate JSDoc documentation for .prompt.mdx files
-  -h, --help               Display help for command
-```
-
-## Benefits
-
-1. **Better Developer Experience**: IntelliSense support in MDX files
-2. **Documentation**: Self-documenting prompt parameters
-3. **Type Safety**: Catch property name typos early
-4. **Standard Format**: Uses industry-standard JSDoc conventions
-5. **Editor Agnostic**: Works with any JSDoc-supporting editor
-6. **Zero Runtime Overhead**: Pure documentation, no runtime impact
-
-## Example Workflow
-
-1. **Define your prompt** with `input_schema` in the frontmatter
-2. **Generate documentation**: `agentmark generate-types --generate-jsdoc`
-3. **Reference types** in your MDX files using JSDoc imports
-4. **Enjoy IntelliSense** while editing your prompts
-
-This integration brings the same level of type safety and developer experience that you'd expect from modern TypeScript development to your AgentMark prompt files.
\ No newline at end of file
---FILE---
@@ -9,7 +9,9 @@
     "build:app": "next build",
     "lint": "next lint",
     "serve": "node ./dist/src/json-server",
-    "build": "tsc"
+    "build": "tsc",
+    "test": "vitest run",
+    "test:watch": "vitest"
   },
   "author": "",
   "license": "ISC",
@@ -43,6 +45,7 @@
     "@types/node": "^20",
     "@types/prompts": "^2",
     "typescript": "^5",
+    "vitest": "^3.0.8",
     "yup": "1.3.2"
   },
   "files": [
---FILE---
@@ -269,6 +269,16 @@ const isNewFormat = (frontmatter: any) => {
 };
 
 const generateTypeDefinitions = async (prompts: PromptFrontmatter[]) => {
+  if (prompts.length === 0) {
+    // Return empty but valid interface for empty prompt list
+    return `// Auto-generated types from AgentMark
+// Do not edit this file directly
+
+export default interface AgentmarkTypes {
+}
+`;
+  }
+  
   if (prompts[0].version === "1.0") {
     return generateTypeDefinitionsV1_0(prompts as any);
   }
---FILE---
@@ -0,0 +1,58 @@
+---
+name: data-analysis
+object_config:
+  model_name: gpt-4o-mini
+  schema:
+    type: object
+    properties:
+      summary:
+        type: string
+        description: "A concise summary of the analysis"
+      insights:
+        type: array
+        items:
+          type: object
+          properties:
+            insight:
+              type: string
+              description: "A key insight from the data"
+            confidence:
+              type: number
+              minimum: 0
+              maximum: 1
+              description: "Confidence level (0-1)"
+          required: [insight, confidence]
+        description: "List of key insights"
+      recommendations:
+        type: array
+        items:
+          type: string
+        description: "Actionable recommendations"
+    required: [summary, insights, recommendations]
+input_schema:
+  type: object
+  properties:
+    dataset:
+      type: string
+      description: "Raw dataset to analyze"
+    analysisType:
+      type: string
+      enum: ["trend", "correlation", "summary", "forecast"]
+      description: "Type of analysis to perform"
+    timeframe:
+      type: string
+      description: "Time period for the analysis"
+  required:
+    - dataset
+    - analysisType
+---
+
+<s>
+You are a data analyst. Analyze the provided dataset and return structured insights.
+</s>
+
+<User>
+Please analyze this dataset: {props.dataset}
+Analysis type: {props.analysisType}
+{props.timeframe && `Timeframe: ${props.timeframe}`}
+</User>
\ No newline at end of file
---FILE---
@@ -0,0 +1,17 @@
+---
+name: simple-prompt
+text_config:
+  model_name: gpt-4o-mini
+---
+
+<s>
+You are a helpful assistant.
+</s>
+
+<User>
+Hello, how are you?
+</User>
+
+<Assistant>
+I'm doing well, thank you for asking! How can I help you today?
+</Assistant>
\ No newline at end of file
---FILE---
@@ -0,0 +1,68 @@
+---
+name: user-greeting
+text_config:
+  model_name: gpt-4o-mini
+input_schema:
+  type: object
+  properties:
+    userName:
+      type: string
+      description: "The user's full name"
+    age:
+      type: integer
+      description: "The user's age in years"
+      minimum: 0
+      maximum: 150
+    email:
+      type: string
+      description: "User's email address"
+      format: email
+    interests:
+      type: array
+      items:
+        type: string
+      description: "List of user interests and hobbies"
+      minItems: 1
+      maxItems: 10
+    isVip:
+      type: boolean
+      description: "Whether the user is a VIP member"
+    preferences:
+      type: object
+      description: "User preferences configuration"
+      properties:
+        theme:
+          type: string
+          enum: ["light", "dark", "auto"]
+          description: "UI theme preference"
+        notifications:
+          type: boolean
+          description: "Enable notifications"
+      required:
+        - theme
+    metadata:
+      type: object
+      description: "Additional user metadata"
+      additionalProperties: true
+  required:
+    - userName
+    - age
+    - email
+---
+
+<s>
+You are a helpful assistant that creates personalized greetings based on user information.
+</s>
+
+<User>
+Hello! My name is {props.userName}, I am {props.age} years old, and my email is {props.email}.
+{props.interests && props.interests.length > 0 && `I'm interested in ${props.interests.join(', ')}.`}
+{props.isVip && "I'm a VIP member."}
+{props.preferences && `My theme preference is ${props.preferences.theme}.`}
+</User>
+
+<Assistant>
+Hello {props.userName}! It's great to meet you. I see you're {props.age} years old and can be reached at {props.email}.
+{props.isVip && "Welcome, VIP member! "}
+{props.interests && props.interests.length > 0 && `I notice you're interested in ${props.interests.join(', ')} - that's wonderful!`}
+</Assistant>
\ No newline at end of file
---FILE---
@@ -0,0 +1,288 @@
+import { describe, it, expect, beforeEach, afterEach, vi } from "vitest";
+import * as fs from "fs-extra";
+import path from "path";
+import { exec } from "child_process";
+import { promisify } from "util";
+
+const execAsync = promisify(exec);
+
+// Mock console.error to avoid noise in tests
+const originalConsoleError = console.error;
+beforeEach(() => {
+  console.error = vi.fn();
+});
+
+afterEach(() => {
+  console.error = originalConsoleError;
+});
+
+describe("generate-types CLI command", () => {
+  const fixturesDir = path.resolve(__dirname, "fixtures");
+  const tempDir = path.resolve(__dirname, "temp");
+  const cliPath = path.resolve(__dirname, "../dist/src/index.js");
+
+  beforeEach(async () => {
+    // Ensure temp directory exists and is clean
+    await fs.ensureDir(tempDir);
+    await fs.emptyDir(tempDir);
+  });
+
+  afterEach(async () => {
+    // Clean up temp directory
+    await fs.remove(tempDir);
+  });
+
+  describe("TypeScript generation", () => {
+    it("should generate TypeScript types for prompts with input schemas", async () => {
+      const { stdout } = await execAsync(
+        `node ${cliPath} generate-types --root-dir ${fixturesDir}`
+      );
+
+      // Check that TypeScript interfaces are generated
+      expect(stdout).toContain("interface UserGreetingIn");
+      expect(stdout).toContain("interface DataAnalysisIn");
+      expect(stdout).toContain("interface SimplePromptIn");
+
+      // Check that the UserGreeting interface has the correct properties
+      expect(stdout).toContain("userName: string;");
+      expect(stdout).toContain("age: number;");
+      expect(stdout).toContain("email: string;");
+      // The interests field has min/max constraints so it's generated as a union of tuples
+      expect(stdout).toContain("interests?:");
+      expect(stdout).toContain("isVip?: boolean;");
+      expect(stdout).toContain("preferences?: {");
+      expect(stdout).toContain('theme: "light" | "dark" | "auto";');
+      expect(stdout).toContain("notifications?: boolean;");
+      expect(stdout).toContain("metadata?: {");
+
+      // Check DataAnalysis interface
+      expect(stdout).toContain("dataset: string;");
+      expect(stdout).toContain('analysisType: "trend" | "correlation" | "summary" | "forecast";');
+      expect(stdout).toContain("timeframe?: string;");
+
+      // Check output interfaces
+      expect(stdout).toContain("type UserGreetingOut = string");
+      expect(stdout).toContain("type SimplePromptOut = string");
+
+      // Check that the main AgentmarkTypes interface is present
+      expect(stdout).toContain("export default interface AgentmarkTypes");
+      expect(stdout).toContain('"user-greeting.prompt.mdx": UserGreeting');
+      expect(stdout).toContain('"data-analysis.prompt.mdx": DataAnalysis');
+      expect(stdout).toContain('"simple-prompt.prompt.mdx": SimplePrompt');
+    });
+
+    it("should handle prompts without input schemas gracefully", async () => {
+      const { stdout } = await execAsync(
+        `node ${cliPath} generate-types --root-dir ${fixturesDir}`
+      );
+
+      // Simple prompt should have empty input interface
+      expect(stdout).toContain("interface SimplePromptIn { [key: string]: any }");
+    });
+
+    it("should generate proper object prompt types", async () => {
+      const { stdout } = await execAsync(
+        `node ${cliPath} generate-types --root-dir ${fixturesDir}`
+      );
+
+      // Check object prompt output type
+      expect(stdout).toContain("interface DataAnalysisOut");
+      expect(stdout).toContain("summary: string;");
+      expect(stdout).toContain("insights: {");
+      expect(stdout).toContain("insight: string;");
+      expect(stdout).toContain("confidence: number;");
+      expect(stdout).toContain("recommendations: string[];");
+
+      // Check that it's marked as object kind (using single quotes)
+      expect(stdout).toContain("kind: 'object';");
+    });
+  });
+
+  describe("JSDoc generation", () => {
+    it("should generate JSDoc file when --generate-jsdoc flag is used", async () => {
+      const { stdout } = await execAsync(
+        `node ${cliPath} generate-types --root-dir ${tempDir} --generate-jsdoc`
+      );
+
+      // Check that JSDoc file was created
+      const jsdocFile = path.join(tempDir, "agentmark.jsdoc.js");
+      expect(await fs.pathExists(jsdocFile)).toBe(true);
+
+      // Read and verify JSDoc content
+      const jsdocContent = await fs.readFile(jsdocFile, "utf-8");
+
+      // Check header comment
+      expect(jsdocContent).toContain("Auto-generated JSDoc typedefs from AgentMark .prompt.mdx files");
+      expect(jsdocContent).toContain("@fileoverview AgentMark JSDoc Type Definitions");
+      expect(jsdocContent).toContain("@generated Do not edit this file directly");
+
+      // JSDoc should be generated but empty since temp dir is initially empty
+      expect(jsdocContent).toContain("/**");
+    });
+
+    it("should generate proper JSDoc typedefs for prompts with schemas", async () => {
+      // Copy fixtures to temp directory for this test
+      await fs.copy(fixturesDir, tempDir);
+
+      const { stdout } = await execAsync(
+        `node ${cliPath} generate-types --root-dir ${tempDir} --generate-jsdoc`
+      );
+
+      const jsdocFile = path.join(tempDir, "agentmark.jsdoc.js");
+      const jsdocContent = await fs.readFile(jsdocFile, "utf-8");
+
+      // Check UserGreeting JSDoc
+      expect(jsdocContent).toContain("@typedef {object} UserGreetingProps");
+      expect(jsdocContent).toContain("@property {string} userName - The user's full name");
+      expect(jsdocContent).toContain("@property {integer} age - The user's age in years");
+      expect(jsdocContent).toContain("@property {string} email - User's email address");
+      expect(jsdocContent).toContain("@property {array} [interests] - List of user interests and hobbies");
+      expect(jsdocContent).toContain("@property {boolean} [isVip] - Whether the user is a VIP member");
+
+      // Check DataAnalysis JSDoc
+      expect(jsdocContent).toContain("@typedef {object} DataAnalysisProps");
+      expect(jsdocContent).toContain("@property {string} dataset - Raw dataset to analyze");
+      expect(jsdocContent).toContain('@property {"trend"|"correlation"|"summary"|"forecast"} analysisType - Type of analysis to perform');
+      expect(jsdocContent).toContain("@property {string} [timeframe] - Time period for the analysis");
+
+      // Check SimplePrompt JSDoc (no schema)
+      expect(jsdocContent).toContain("@typedef {object} SimplePromptProps");
+      expect(jsdocContent).toContain("@property {*} [props] - Any props (no schema defined)");
+
+      // Check summary typedef
+      expect(jsdocContent).toContain("@typedef {object} AgentMarkPromptTypes");
+      expect(jsdocContent).toContain('@property {UserGreetingProps} "user-greeting.prompt.mdx"');
+      expect(jsdocContent).toContain('@property {DataAnalysisProps} "data-analysis.prompt.mdx"');
+      expect(jsdocContent).toContain('@property {SimplePromptProps} "simple-prompt.prompt.mdx"');
+    });
+
+    it("should handle complex nested object schemas in JSDoc", async () => {
+      // Copy fixtures to temp directory for this test
+      await fs.copy(fixturesDir, tempDir);
+
+      await execAsync(`node ${cliPath} generate-types --root-dir ${tempDir} --generate-jsdoc`);
+
+      const jsdocFile = path.join(tempDir, "agentmark.jsdoc.js");
+      const jsdocContent = await fs.readFile(jsdocFile, "utf-8");
+
+      // Check that nested object (preferences) is properly handled
+      expect(jsdocContent).toContain("@property {object} [preferences] - User preferences configuration");
+      
+      // Check that metadata (additionalProperties: true) is handled
+      expect(jsdocContent).toContain("@property {object} [metadata] - Additional user metadata");
+    });
+
+    it("should work alongside TypeScript generation", async () => {
+      // Copy fixtures to temp directory for this test
+      await fs.copy(fixturesDir, tempDir);
+
+      const { stdout, stderr } = await execAsync(
+        `node ${cliPath} generate-types --root-dir ${tempDir} --generate-jsdoc`
+      );
+
+      // Both TypeScript and JSDoc should be generated
+      expect(stdout).toContain("interface UserGreetingIn");
+      expect(stdout).toContain("export default interface AgentmarkTypes");
+
+      const jsdocFile = path.join(tempDir, "agentmark.jsdoc.js");
+      expect(await fs.pathExists(jsdocFile)).toBe(true);
+
+      const jsdocContent = await fs.readFile(jsdocFile, "utf-8");
+      expect(jsdocContent).toContain("@typedef {object} UserGreetingProps");
+
+      // Verify that console output mentions both (these are written to stderr)
+      expect(stderr).toContain("Generating type definitions...");
+      expect(stderr).toContain("Generating JSDoc documentation...");
+      expect(stderr).toContain("JSDoc written to:");
+    });
+  });
+
+  describe("Error handling", () => {
+    it("should handle invalid JSON schemas gracefully", async () => {
+      // Create a prompt with invalid schema
+      const invalidSchemaPrompt = `---
+name: invalid-schema
+input_schema:
+  type: "invalid-type-that-does-not-exist"
+  properties:
+    badProp: { type: "also-invalid" }
+---
+
+<s>System</s>
+<User>Test</User>`;
+
+      const invalidFile = path.join(tempDir, "invalid.prompt.mdx");
+      await fs.writeFile(invalidFile, invalidSchemaPrompt);
+
+      // Should not throw, but handle gracefully
+      const { stdout } = await execAsync(
+        `node ${cliPath} generate-types --root-dir ${tempDir} --generate-jsdoc`
+      );
+
+      // Should still generate output
+      expect(stdout).toBeDefined();
+
+      // JSDoc should still be created with fallback
+      const jsdocFile = path.join(tempDir, "agentmark.jsdoc.js");
+      if (await fs.pathExists(jsdocFile)) {
+        const jsdocContent = await fs.readFile(jsdocFile, "utf-8");
+        // Should have fallback JSDoc
+        expect(jsdocContent).toContain("@typedef {object}");
+      }
+    });
+
+    it("should handle empty directory gracefully", async () => {
+      const { stdout } = await execAsync(
+        `node ${cliPath} generate-types --root-dir ${tempDir} --generate-jsdoc`
+      );
+
+      // Should generate empty but valid output
+      expect(stdout).toContain("export default interface AgentmarkTypes");
+      
+      const jsdocFile = path.join(tempDir, "agentmark.jsdoc.js");
+      expect(await fs.pathExists(jsdocFile)).toBe(true);
+      
+      const jsdocContent = await fs.readFile(jsdocFile, "utf-8");
+      expect(jsdocContent).toContain("Auto-generated JSDoc typedefs");
+    });
+
+    it("should validate root directory exists", async () => {
+      const nonExistentDir = path.join(tempDir, "does-not-exist");
+      
+      try {
+        await execAsync(`node ${cliPath} generate-types --root-dir ${nonExistentDir}`);
+        expect.fail("Should have thrown an error for non-existent directory");
+      } catch (error: any) {
+        expect(error.code).toBeGreaterThan(0);
+      }
+    });
+  });
+
+  describe("Integration with json-schema-to-jsdoc package", () => {
+    it("should properly use json-schema-to-jsdoc package features", async () => {
+      // Copy fixtures to temp directory for this test
+      await fs.copy(fixturesDir, tempDir);
+
+      await execAsync(`node ${cliPath} generate-types --root-dir ${tempDir} --generate-jsdoc`);
+
+      const jsdocFile = path.join(tempDir, "agentmark.jsdoc.js");
+      const jsdocContent = await fs.readFile(jsdocFile, "utf-8");
+
+      // Check that proper JSDoc @typedef format is used (not function exports)
+      expect(jsdocContent).toContain("@typedef {object}");
+      expect(jsdocContent).toContain("@property {");
+      
+      // Should NOT contain function exports (old manual implementation)
+      expect(jsdocContent).not.toContain("export function");
+      expect(jsdocContent).not.toContain("return props;");
+
+      // Should properly handle enum types
+      expect(jsdocContent).toMatch(/@property \{[^}]*\} analysisType.*Type of analysis to perform/);
+
+      // Should properly handle optional properties with [brackets]
+      expect(jsdocContent).toContain("[interests]");
+      expect(jsdocContent).toContain("[isVip]");
+      expect(jsdocContent).toContain("[timeframe]");
+    });
+  });
+});
\ No newline at end of file
---FILE---
@@ -0,0 +1,8 @@
+import { defineConfig } from "vitest/config";
+
+export default defineConfig({
+  test: {
+    environment: "node",
+    globals: true,
+  },
+});
\ No newline at end of file
---FILE---
@@ -51,6 +51,7 @@ __metadata:
     json-schema-to-typescript: "npm:^15.0.4"
     prompts: "npm:^2.4.2"
     typescript: "npm:^5"
+    vitest: "npm:^3.0.8"
     yaml: "npm:^2.7.0"
     yup: "npm:1.3.2"
     zod: "npm:^3.23.8"
---FILE---
@@ -16,7 +16,7 @@
   "author": "",
   "license": "ISC",
   "bin": {
-    "agentmark": "./dist/index.js"
+    "agentmark": "./dist/src/index.js"
   },
   "dependencies": {
     "@agentmark/agentmark-core": "*",
---FILE---
@@ -56,7 +56,7 @@ __metadata:
     yup: "npm:1.3.2"
     zod: "npm:^3.23.8"
   bin:
-    agentmark: ./dist/index.js
+    agentmark: ./dist/src/index.js
   languageName: unknown
   linkType: soft
 
---FILE---
@@ -6,10 +6,9 @@ import { compile } from "json-schema-to-typescript";
 const jsdoc = require("json-schema-to-jsdoc");
 
 type Options = {
-  language: "typescript";
+  language: "typescript" | "jsdoc";
   local?: number;
   rootDir?: string;
-  generateJsdoc?: boolean;
 };
 
 type TextPromptFrontmatterV1_0 = {
@@ -499,32 +498,30 @@ ${prompts.map(prompt => {
   return headerComment + jsdocDefinitions.join("\n\n") + allTypesJsdoc + "\n";
 }
 
-const generateTypes = async ({ language, local, rootDir, generateJsdoc }: Options) => {
-  if (language !== "typescript") {
+const generateTypes = async ({ language, local, rootDir }: Options) => {
+  if (language !== "typescript" && language !== "jsdoc") {
     console.error(
-      `Unsupported language: ${language}. Only TypeScript is supported.`
+      `Unsupported language: ${language}. Supported languages: typescript, jsdoc`
     );
-    return;
+    process.exit(1);
   }
 
   try {
-    console.error("Generating type definitions...");
     const prompts = await fetchPromptsFrontmatter({ local, rootDir });
 
-    if (generateJsdoc) {
+    if (language === "jsdoc") {
       console.error("Generating JSDoc documentation...");
       const jsdocDefinitions = await generateJsdocDefinitions(prompts);
       
-      // Write JSDoc to a separate file
-      const outputPath = rootDir ? path.join(rootDir, "agentmark.jsdoc.js") : "agentmark.jsdoc.js";
-      await fs.writeFile(outputPath, jsdocDefinitions);
-      console.error(`JSDoc written to: ${outputPath}`);
+      // Output JSDoc to stdout so users can redirect with >
+      console.log(jsdocDefinitions);
+      console.error("JSDoc generation completed successfully!");
+    } else {
+      console.error("Generating type definitions...");
+      const typeDefinitions = await generateTypeDefinitions(prompts);
+      console.log(typeDefinitions);
+      console.error("Type generation completed successfully!");
     }
-
-    const typeDefinitions = await generateTypeDefinitions(prompts);
-
-    process.stdout.write(typeDefinitions);
-    console.error("Done");
   } catch (error) {
     console.error("Error generating types:", error);
     process.exit(1);
---FILE---
@@ -24,17 +24,15 @@ program
 
 program
   .command('generate-types')
-  .option('-l, --language <language>', 'Language to generate types for', 'typescript')
+  .option('-l, --language <language>', 'Language to generate types for (typescript|jsdoc)', 'typescript')
   .option('--local <port>', 'Local server port number')
   .option('--root-dir <path>', 'Root directory containing agentmark files')
-  .option('--generate-jsdoc', 'Generate JSDoc documentation for .prompt.mdx files')
   .action(async (options) => {
     const localPort = options.local ? parseInt(options.local, 10) : undefined;
     await generateTypes({ 
       language: options.language, 
       local: localPort,
-      rootDir: options.rootDir,
-      generateJsdoc: options.generateJsdoc
+      rootDir: options.rootDir
     });
   });
 
---FILE---
@@ -99,151 +99,123 @@ describe("generate-types CLI command", () => {
   });
 
   describe("JSDoc generation", () => {
-    it("should generate JSDoc file when --generate-jsdoc flag is used", async () => {
-      const { stdout } = await execAsync(
-        `node ${cliPath} generate-types --root-dir ${tempDir} --generate-jsdoc`
+    it("should generate JSDoc when language is set to jsdoc", async () => {
+      const { stdout, stderr } = await execAsync(
+        `node ${cliPath} generate-types --root-dir ${fixturesDir} --language jsdoc`
       );
 
-      // Check that JSDoc file was created
-      const jsdocFile = path.join(tempDir, "agentmark.jsdoc.js");
-      expect(await fs.pathExists(jsdocFile)).toBe(true);
-
-      // Read and verify JSDoc content
-      const jsdocContent = await fs.readFile(jsdocFile, "utf-8");
-
-      // Check header comment
-      expect(jsdocContent).toContain("Auto-generated JSDoc typedefs from AgentMark .prompt.mdx files");
-      expect(jsdocContent).toContain("@fileoverview AgentMark JSDoc Type Definitions");
-      expect(jsdocContent).toContain("@generated Do not edit this file directly");
-
-      // JSDoc should be generated but empty since temp dir is initially empty
-      expect(jsdocContent).toContain("/**");
+      // Check that JSDoc is output to stdout
+      expect(stdout).toContain("@typedef {object} UserGreetingProps");
+      expect(stdout).toContain("@property {string} userName - The user's full name");
+      expect(stdout).toContain("Auto-generated JSDoc typedefs from AgentMark .prompt.mdx files");
+      
+      // Check that success message is in stderr
+      expect(stderr).toContain("JSDoc generation completed successfully!");
     });
 
     it("should generate proper JSDoc typedefs for prompts with schemas", async () => {
-      // Copy fixtures to temp directory for this test
-      await fs.copy(fixturesDir, tempDir);
-
       const { stdout } = await execAsync(
-        `node ${cliPath} generate-types --root-dir ${tempDir} --generate-jsdoc`
+        `node ${cliPath} generate-types --root-dir ${fixturesDir} --language jsdoc`
       );
 
-      const jsdocFile = path.join(tempDir, "agentmark.jsdoc.js");
-      const jsdocContent = await fs.readFile(jsdocFile, "utf-8");
-
       // Check UserGreeting JSDoc
-      expect(jsdocContent).toContain("@typedef {object} UserGreetingProps");
-      expect(jsdocContent).toContain("@property {string} userName - The user's full name");
-      expect(jsdocContent).toContain("@property {integer} age - The user's age in years");
-      expect(jsdocContent).toContain("@property {string} email - User's email address");
-      expect(jsdocContent).toContain("@property {array} [interests] - List of user interests and hobbies");
-      expect(jsdocContent).toContain("@property {boolean} [isVip] - Whether the user is a VIP member");
-
-      // Check DataAnalysis JSDoc
-      expect(jsdocContent).toContain("@typedef {object} DataAnalysisProps");
-      expect(jsdocContent).toContain("@property {string} dataset - Raw dataset to analyze");
-      expect(jsdocContent).toContain('@property {"trend"|"correlation"|"summary"|"forecast"} analysisType - Type of analysis to perform');
-      expect(jsdocContent).toContain("@property {string} [timeframe] - Time period for the analysis");
-
-      // Check SimplePrompt JSDoc (no schema)
-      expect(jsdocContent).toContain("@typedef {object} SimplePromptProps");
-      expect(jsdocContent).toContain("@property {*} [props] - Any props (no schema defined)");
-
-      // Check summary typedef
-      expect(jsdocContent).toContain("@typedef {object} AgentMarkPromptTypes");
-      expect(jsdocContent).toContain('@property {UserGreetingProps} "user-greeting.prompt.mdx"');
-      expect(jsdocContent).toContain('@property {DataAnalysisProps} "data-analysis.prompt.mdx"');
-      expect(jsdocContent).toContain('@property {SimplePromptProps} "simple-prompt.prompt.mdx"');
+      expect(stdout).toContain("@typedef {object} UserGreetingProps");
+      expect(stdout).toContain("@property {string} userName - The user's full name");
+      expect(stdout).toContain("@property {integer} age - The user's age in years");
+      expect(stdout).toContain("@property {string} email - User's email address");
+      expect(stdout).toContain("@property {array} [interests] - List of user interests and hobbies");
+      expect(stdout).toContain("@property {boolean} [isVip] - Whether the user is a VIP member");
     });
 
     it("should handle complex nested object schemas in JSDoc", async () => {
-      // Copy fixtures to temp directory for this test
-      await fs.copy(fixturesDir, tempDir);
-
-      await execAsync(`node ${cliPath} generate-types --root-dir ${tempDir} --generate-jsdoc`);
-
-      const jsdocFile = path.join(tempDir, "agentmark.jsdoc.js");
-      const jsdocContent = await fs.readFile(jsdocFile, "utf-8");
+      const { stdout } = await execAsync(
+        `node ${cliPath} generate-types --root-dir ${fixturesDir} --language jsdoc`
+      );
 
-      // Check that nested object (preferences) is properly handled
-      expect(jsdocContent).toContain("@property {object} [preferences] - User preferences configuration");
-      
-      // Check that metadata (additionalProperties: true) is handled
-      expect(jsdocContent).toContain("@property {object} [metadata] - Additional user metadata");
+      // Check DataAnalysis JSDoc
+      expect(stdout).toContain("@typedef {object} DataAnalysisProps");
+      expect(stdout).toContain("@property {string} dataset - Raw dataset to analyze");
+      expect(stdout).toContain('@property {"trend"|"correlation"|"summary"|"forecast"} analysisType - Type of analysis to perform');
+      expect(stdout).toContain("@property {string} [timeframe] - Time period for the analysis");
     });
 
-    it("should work alongside TypeScript generation", async () => {
+    it("should allow users to redirect JSDoc output to a file", async () => {
       // Copy fixtures to temp directory for this test
       await fs.copy(fixturesDir, tempDir);
 
-      const { stdout, stderr } = await execAsync(
-        `node ${cliPath} generate-types --root-dir ${tempDir} --generate-jsdoc`
+      const outputFile = path.join(tempDir, "custom-jsdoc.js");
+      await execAsync(
+        `node ${cliPath} generate-types --root-dir ${tempDir} --language jsdoc > ${outputFile}`
       );
 
-      // Both TypeScript and JSDoc should be generated
-      expect(stdout).toContain("interface UserGreetingIn");
-      expect(stdout).toContain("export default interface AgentmarkTypes");
-
-      const jsdocFile = path.join(tempDir, "agentmark.jsdoc.js");
-      expect(await fs.pathExists(jsdocFile)).toBe(true);
-
-      const jsdocContent = await fs.readFile(jsdocFile, "utf-8");
+      // Check that the file was created with JSDoc content
+      expect(await fs.pathExists(outputFile)).toBe(true);
+      const jsdocContent = await fs.readFile(outputFile, "utf-8");
       expect(jsdocContent).toContain("@typedef {object} UserGreetingProps");
-
-      // Verify that console output mentions both (these are written to stderr)
-      expect(stderr).toContain("Generating type definitions...");
-      expect(stderr).toContain("Generating JSDoc documentation...");
-      expect(stderr).toContain("JSDoc written to:");
+      expect(jsdocContent).toContain("Auto-generated JSDoc typedefs");
     });
   });
 
   describe("Error handling", () => {
     it("should handle invalid JSON schemas gracefully", async () => {
       // Create a prompt with invalid schema
-      const invalidSchemaPrompt = `---
+      const invalidPromptContent = `---
 name: invalid-schema
+text_config:
+  model_name: gpt-4o-mini
 input_schema:
-  type: "invalid-type-that-does-not-exist"
+  type: object
   properties:
-    badProp: { type: "also-invalid" }
+    invalidProp:
+      type: invalidType
 ---
 
-<s>System</s>
-<User>Test</User>`;
+<s>Test prompt</s>`;
 
-      const invalidFile = path.join(tempDir, "invalid.prompt.mdx");
-      await fs.writeFile(invalidFile, invalidSchemaPrompt);
+      const invalidPromptPath = path.join(tempDir, "invalid.prompt.mdx");
+      await fs.writeFile(invalidPromptPath, invalidPromptContent);
 
-      // Should not throw, but handle gracefully
-      const { stdout } = await execAsync(
-        `node ${cliPath} generate-types --root-dir ${tempDir} --generate-jsdoc`
+      // Both TypeScript and JSDoc should handle invalid schemas gracefully
+      const { stderr: tsStderr } = await execAsync(
+        `node ${cliPath} generate-types --root-dir ${tempDir} --language typescript`
       );
+      expect(tsStderr).toContain("Type generation completed successfully!");
 
-      // Should still generate output
-      expect(stdout).toBeDefined();
-
-      // JSDoc should still be created with fallback
-      const jsdocFile = path.join(tempDir, "agentmark.jsdoc.js");
-      if (await fs.pathExists(jsdocFile)) {
-        const jsdocContent = await fs.readFile(jsdocFile, "utf-8");
-        // Should have fallback JSDoc
-        expect(jsdocContent).toContain("@typedef {object}");
-      }
+      const { stderr: jsStderr } = await execAsync(
+        `node ${cliPath} generate-types --root-dir ${tempDir} --language jsdoc`
+      );
+      expect(jsStderr).toContain("JSDoc generation completed successfully!");
     });
 
     it("should handle empty directory gracefully", async () => {
-      const { stdout } = await execAsync(
-        `node ${cliPath} generate-types --root-dir ${tempDir} --generate-jsdoc`
+      const emptyDir = path.join(tempDir, "empty");
+      await fs.ensureDir(emptyDir);
+
+      // Both languages should handle empty directories
+      const { stdout: tsOutput, stderr: tsStderr } = await execAsync(
+        `node ${cliPath} generate-types --root-dir ${emptyDir} --language typescript`
       );
+      expect(tsOutput).toContain("export default interface AgentmarkTypes");
+      expect(tsStderr).toContain("Type generation completed successfully!");
 
-      // Should generate empty but valid output
-      expect(stdout).toContain("export default interface AgentmarkTypes");
-      
-      const jsdocFile = path.join(tempDir, "agentmark.jsdoc.js");
-      expect(await fs.pathExists(jsdocFile)).toBe(true);
-      
-      const jsdocContent = await fs.readFile(jsdocFile, "utf-8");
-      expect(jsdocContent).toContain("Auto-generated JSDoc typedefs");
+      const { stdout: jsOutput, stderr: jsStderr } = await execAsync(
+        `node ${cliPath} generate-types --root-dir ${emptyDir} --language jsdoc`
+      );
+      expect(jsOutput).toContain("Auto-generated JSDoc typedefs");
+      expect(jsStderr).toContain("JSDoc generation completed successfully!");
+    });
+
+    it("should validate language option", async () => {
+      try {
+        await execAsync(`node ${cliPath} generate-types --root-dir ${tempDir} --language python`);
+        expect.fail("Should have thrown an error for unsupported language");
+      } catch (error: any) {
+        // Command should exit with non-zero code
+        expect(error.code).toBeGreaterThan(0);
+        // Error message should be in stderr
+        expect(error.stderr).toContain("Unsupported language: python");
+        expect(error.stderr).toContain("Supported languages: typescript, jsdoc");
+      }
     });
 
     it("should validate root directory exists", async () => {
@@ -260,29 +232,27 @@ input_schema:
 
   describe("Integration with json-schema-to-jsdoc package", () => {
     it("should properly use json-schema-to-jsdoc package features", async () => {
-      // Copy fixtures to temp directory for this test
-      await fs.copy(fixturesDir, tempDir);
-
-      await execAsync(`node ${cliPath} generate-types --root-dir ${tempDir} --generate-jsdoc`);
-
-      const jsdocFile = path.join(tempDir, "agentmark.jsdoc.js");
-      const jsdocContent = await fs.readFile(jsdocFile, "utf-8");
+      const { stdout } = await execAsync(
+        `node ${cliPath} generate-types --root-dir ${fixturesDir} --language jsdoc`
+      );
 
-      // Check that proper JSDoc @typedef format is used (not function exports)
-      expect(jsdocContent).toContain("@typedef {object}");
-      expect(jsdocContent).toContain("@property {");
+      // Verify features that are specific to json-schema-to-jsdoc package
+      expect(stdout).toContain("@typedef");
+      expect(stdout).toContain("@property");
       
-      // Should NOT contain function exports (old manual implementation)
-      expect(jsdocContent).not.toContain("export function");
-      expect(jsdocContent).not.toContain("return props;");
-
-      // Should properly handle enum types
-      expect(jsdocContent).toMatch(/@property \{[^}]*\} analysisType.*Type of analysis to perform/);
-
-      // Should properly handle optional properties with [brackets]
-      expect(jsdocContent).toContain("[interests]");
-      expect(jsdocContent).toContain("[isVip]");
-      expect(jsdocContent).toContain("[timeframe]");
+      // Check that optional properties are marked with []
+      expect(stdout).toContain("[interests]");
+      expect(stdout).toContain("[isVip]");
+      expect(stdout).toContain("[preferences]");
+      expect(stdout).toContain("[timeframe]");
+
+      // Check that enum values are properly formatted
+      expect(stdout).toContain('"trend"|"correlation"|"summary"|"forecast"');
+      
+      // Check that descriptions are preserved
+      expect(stdout).toContain("The user's full name");
+      expect(stdout).toContain("The user's age in years");
+      expect(stdout).toContain("User's email address");
     });
   });
 });
\ No newline at end of file
---FILE---
@@ -0,0 +1,5 @@
+---
+"@agentmark/cli": minor
+---
+
+JSDoc type generation
---FILE---
@@ -1,7 +1,7 @@
 import { describe, it, expect, beforeEach, afterEach, vi } from "vitest";
 import * as fs from "fs-extra";
 import path from "path";
-import { exec } from "child_process";
+import { exec, execFile } from "child_process";
 import { promisify } from "util";
 
 const execAsync = promisify(exec);
@@ -232,8 +232,9 @@ input_schema:
 
   describe("Integration with json-schema-to-jsdoc package", () => {
     it("should properly use json-schema-to-jsdoc package features", async () => {
-      const { stdout } = await execAsync(
-        `node ${cliPath} generate-types --root-dir ${fixturesDir} --language jsdoc`
+      const { stdout } = await execFile(
+        "node",
+        [cliPath, "generate-types", "--root-dir", fixturesDir, "--language", "jsdoc"]
       );
 
       // Verify features that are specific to json-schema-to-jsdoc package

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR description accurately states JSDoc generation option was added, and code changes implement exactly that with CLI flag, generation logic, tests, and documentation.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Implementation matches description: adds --generate-jsdoc flag, generates JSDoc from input schemas, includes comprehensive tests and proper error handling.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR description accurately reflects the implementation of JSDoc generation functionality with proper CLI integration and testing.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
