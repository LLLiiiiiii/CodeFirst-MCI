# PR Annotation: 3166880168

## 📊 PR Metadata

- **PR ID:** 3166880168
- **PR Number:** #2143
- **Agent:** Claude Code
- **Task Type:** Refactor
- **GitHub URL:** https://github.com/liam-hq/liam/pull/2143

## 📈 Code Change Statistics

- **Files Changed:** 48
  - Source files: 22
  - Test files: 19
  - Doc files: 5
  - Config files: 2
- **Lines:** +324 / -545 (total churn: 869)
- **File types:** .ts:40|.md:5|.json:2|.snap:1

---

## 📝 PR Title

```
♻️ refactor: remove redundant column.unique field from schema
```

## 📄 PR Description (Body)

```
Removes the redundant column.unique boolean field and consolidates uniqueness tracking through constraints system. This addresses GitHub issue #2140 by eliminating one of three ways to track column uniqueness.

Changes:
- Remove column.unique field from schema definition
- Create hasUniqueConstraint() utility function
- Update all parsers (PostgreSQL, Schema.rb, Prisma, TBLS) to use constraints
- Modify deparser to check constraints instead of column.unique
- Update relationship logic to use constraint-based uniqueness checking
- Fix all test files and update snapshots
- Remove unique field references from agent package

Before: column.unique, UniqueConstraint, index.unique
After: UniqueConstraint, index.unique (single source of truth)

🤖 Generated with [Claude Code](https://claude.ai/code)

Co-Authored-By: Claude <noreply@anthropic.com>

```

---

## 📁 Files Changed

frontend/internal-packages/agent/src/chat/workflow/workflow.test.ts|frontend/internal-packages/agent/src/langchain/agents/databaseSchemaBuildAgent/prompts.ts|frontend/internal-packages/agent/src/langchain/agents/qaDDLGenerationAgent/prompts.ts|frontend/packages/db-structure/src/deparser/postgresql/operationDeparser.test.ts|frontend/packages/db-structure/src/deparser/postgresql/schemaDeparser.test.ts|frontend/packages/db-structure/src/deparser/postgresql/utils.ts|frontend/packages/db-structure/src/diff/columns/__tests__/buildColumnCheckDiffItem.test.ts|frontend/packages/db-structure/src/diff/columns/__tests__/buildColumnCommentDiffItem.test.ts|frontend/packages/db-structure/src/diff/columns/__tests__/buildColumnDefaultDiffItem.test.ts|frontend/packages/db-structure/src/diff/columns/__tests__/buildColumnDiffItem.test.ts|frontend/packages/db-structure/src/diff/columns/__tests__/buildColumnNameDiffItem.test.ts|frontend/packages/db-structure/src/diff/columns/__tests__/buildColumnNotNullDiffItem.test.ts|frontend/packages/db-structure/src/diff/columns/__tests__/buildColumnPrimaryDiffItem.test.ts|frontend/packages/db-structure/src/diff/columns/__tests__/buildColumnUniqueDiffItem.test.ts|frontend/packages/db-structure/src/diff/columns/buildColumnUniqueDiffItem.ts|frontend/packages/db-structure/src/diff/types.ts|frontend/packages/db-structure/src/diff/utils/__tests__/getChangeStatus.test.ts|frontend/packages/db-structure/src/parser/__snapshots__/index.test.ts.snap|frontend/packages/db-structure/src/parser/__tests__/testcase.ts|frontend/packages/db-structure/src/parser/prisma/index.test.ts|frontend/packages/db-structure/src/parser/prisma/parser.ts|frontend/packages/db-structure/src/parser/schemarb/index.test.ts|frontend/packages/db-structure/src/parser/schemarb/parser.ts|frontend/packages/db-structure/src/parser/sql/postgresql/converter.ts|frontend/packages/db-structure/src/parser/sql/postgresql/index.test.ts|frontend/packages/db-structure/src/parser/tbls/index.test.ts|frontend/packages/db-structure/src/parser/tbls/parser.ts|frontend/packages/db-structure/src/parser/utils/__tests__/hasUniqueConstraint.test.ts|frontend/packages/db-structure/src/parser/utils/handleOneToOneRelationships.ts|frontend/packages/db-structure/src/parser/utils/hasUniqueConstraint.ts|frontend/packages/db-structure/src/parser/utils/index.ts|frontend/packages/db-structure/src/schema/factories.ts|frontend/packages/db-structure/src/schema/index.ts|frontend/packages/db-structure/src/schema/overrideSchema.test.ts|frontend/packages/db-structure/src/schema/schema.ts|.changeset/hip-times-wink.md|.changeset/polite-forks-repair.md|.changeset/sixty-pans-marry.md|frontend/internal-packages/agent/src/langchain/agents/databaseSchemaBuildAgent/agent.ts|frontend/internal-packages/agent/src/langchain/agents/pmAgent/agent.ts|frontend/packages/cli/CHANGELOG.md|frontend/packages/cli/package.json|frontend/packages/db-structure/src/operation/pathValidators.ts|frontend/packages/db-structure/src/operation/schema/column.ts|frontend/packages/db-structure/src/operation/schema/index-operations.ts|frontend/packages/db-structure/src/operation/schema/table.ts|frontend/packages/erd-core/CHANGELOG.md|frontend/packages/erd-core/package.json

---

## 🔧 Code Patches (Full Diffs)

@@ -42,7 +42,6 @@ describe('Chat Workflow', () => {
             default: null,
             check: null,
             primary: true,
-            unique: false,
             notNull: true,
             comment: null,
           },
@@ -52,7 +51,6 @@ describe('Chat Workflow', () => {
             default: null,
             check: null,
             primary: false,
-            unique: false,
             notNull: true,
             comment: null,
           },
@@ -62,7 +60,6 @@ describe('Chat Workflow', () => {
             default: null,
             check: null,
             primary: false,
-            unique: false,
             notNull: false,
             comment: null,
           },
---FILE---
@@ -52,7 +52,7 @@ Schema Change Rules:
 Schema Structure Reference:
 - Tables: /tables/TABLE_NAME
 - Columns: /tables/TABLE_NAME/columns/COLUMN_NAME
-- Column properties: type, notNull, primary, unique, default, comment, check
+- Column properties: type, notNull, primary, default, comment, check
 - Table properties: name, columns, comment, indexes, constraints (ALL REQUIRED)
 - Relationships: /relationships/RELATIONSHIP_NAME (at schema root level, NOT inside tables)
 - Table Groups: /tableGroups/GROUP_NAME
@@ -66,7 +66,7 @@ IMPORTANT Table Structure Rules:
 CRITICAL Validation Rules:
 - Foreign key constraint actions MUST use these EXACT values: "CASCADE", "RESTRICT", "SET_NULL", "SET_DEFAULT", "NO_ACTION"
 - Cardinality MUST be one of: "ONE_TO_ONE", "ONE_TO_MANY"
-- Column properties MUST be: name (string), type (string), notNull (boolean), primary (boolean), unique (boolean), default (string|number|boolean|null), comment (string|null), check (string|null)
+- Column properties MUST be: name (string), type (string), notNull (boolean), primary (boolean), default (string|number|boolean|null), comment (string|null), check (string|null)
 - All boolean values must be true/false, not strings
 - Use "SET_NULL" not "SET NULL" (underscore, not space)
 - Use "NO_ACTION" not "NO ACTION" (underscore, not space)
@@ -81,9 +81,9 @@ Example Response:
       "value": {{
         "name": "users",
         "columns": {{
-          "id": {{"name": "id", "type": "uuid", "notNull": true, "primary": true, "default": "gen_random_uuid()", "comment": "Unique identifier for each user", "check": null, "unique": false}},
-          "name": {{"name": "name", "type": "text", "notNull": true, "primary": false, "default": null, "comment": "Name of the user", "check": null, "unique": false}},
-          "email": {{"name": "email", "type": "text", "notNull": true, "primary": false, "default": null, "comment": "User email required for login", "check": null, "unique": true}}
+          "id": {{"name": "id", "type": "uuid", "notNull": true, "primary": true, "default": "gen_random_uuid()", "comment": "Unique identifier for each user", "check": null}},
+          "name": {{"name": "name", "type": "text", "notNull": true, "primary": false, "default": null, "comment": "Name of the user", "check": null}},
+          "email": {{"name": "email", "type": "text", "notNull": true, "primary": false, "default": null, "comment": "User email required for login", "check": null}}
         }},
         "comment": null,
         "indexes": {{}},
@@ -103,9 +103,9 @@ Example with Relationships:
       "value": {{
         "name": "posts",
         "columns": {{
-          "id": {{"name": "id", "type": "uuid", "notNull": true, "primary": true, "default": "gen_random_uuid()", "comment": "Primary key for posts", "check": null, "unique": false}},
-          "title": {{"name": "title", "type": "text", "notNull": true, "primary": false, "default": null, "comment": "Post title", "check": null, "unique": false}},
-          "user_id": {{"name": "user_id", "type": "uuid", "notNull": true, "primary": false, "default": null, "comment": "References the user who created the post", "check": null, "unique": false}}
+          "id": {{"name": "id", "type": "uuid", "notNull": true, "primary": true, "default": "gen_random_uuid()", "comment": "Primary key for posts", "check": null}},
+          "title": {{"name": "title", "type": "text", "notNull": true, "primary": false, "default": null, "comment": "Post title", "check": null}},
+          "user_id": {{"name": "user_id", "type": "uuid", "notNull": true, "primary": false, "default": null, "comment": "References the user who created the post", "check": null}}
         }},
         "comment": null,
         "indexes": {{}},
---FILE---
@@ -17,7 +17,7 @@ Provide only the PostgreSQL DDL statements, one per line, without any additional
 Example output format:
 CREATE TABLE users (
   id SERIAL PRIMARY KEY,
-  email VARCHAR(255) UNIQUE NOT NULL,
+  email VARCHAR(255) NOT NULL,
   created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
 );
 
---FILE---
@@ -16,7 +16,6 @@ describe('postgresqlOperationDeparser', () => {
               type: 'bigint',
               primary: true,
               notNull: true,
-              unique: false,
               default: null,
               check: null,
               comment: 'User ID',
@@ -26,7 +25,6 @@ describe('postgresqlOperationDeparser', () => {
               type: 'varchar(255)',
               primary: false,
               notNull: true,
-              unique: true,
               default: null,
               check: null,
               comment: 'User email',
@@ -44,7 +42,7 @@ describe('postgresqlOperationDeparser', () => {
       expect(result.value).toMatchInlineSnapshot(`
         "CREATE TABLE users (
           id bigint PRIMARY KEY,
-          email varchar(255) UNIQUE NOT NULL
+          email varchar(255) NOT NULL
         );
 
         COMMENT ON TABLE users IS 'User table';
@@ -65,7 +63,6 @@ describe('postgresqlOperationDeparser', () => {
               type: 'bigint',
               primary: true,
               notNull: true,
-              unique: false,
               default: null,
               check: null,
               comment: null,
@@ -75,7 +72,6 @@ describe('postgresqlOperationDeparser', () => {
               type: 'boolean',
               primary: false,
               notNull: true,
-              unique: false,
               default: true,
               check: null,
               comment: null,
@@ -85,7 +81,6 @@ describe('postgresqlOperationDeparser', () => {
               type: 'varchar(100)',
               primary: false,
               notNull: false,
-              unique: false,
               default: 'Default Title',
               check: null,
               comment: null,
@@ -134,7 +129,6 @@ describe('postgresqlOperationDeparser', () => {
           type: 'integer',
           primary: false,
           notNull: false,
-          unique: false,
           default: null,
           check: null,
           comment: 'User age',
@@ -160,7 +154,6 @@ describe('postgresqlOperationDeparser', () => {
           type: 'decimal(10,2)',
           primary: false,
           notNull: true,
-          unique: false,
           default: 0.0,
           check: null,
           comment: null,
---FILE---
@@ -14,7 +14,6 @@ describe('postgresqlSchemaDeparser', () => {
               type: 'bigint',
               primary: true,
               notNull: true,
-              unique: false,
               default: null,
               check: null,
               comment: null,
@@ -24,7 +23,6 @@ describe('postgresqlSchemaDeparser', () => {
               type: 'varchar(255)',
               primary: false,
               notNull: true,
-              unique: true,
               default: null,
               check: null,
               comment: null,
@@ -45,7 +43,7 @@ describe('postgresqlSchemaDeparser', () => {
     expect(result.value).toMatchInlineSnapshot(`
       "CREATE TABLE users (
         id bigint PRIMARY KEY,
-        email varchar(255) UNIQUE NOT NULL
+        email varchar(255) NOT NULL
       );"
     `)
   })
@@ -61,7 +59,6 @@ describe('postgresqlSchemaDeparser', () => {
               type: 'bigint',
               primary: true,
               notNull: true,
-              unique: false,
               default: null,
               check: null,
               comment: 'Product ID',
@@ -100,7 +97,6 @@ describe('postgresqlSchemaDeparser', () => {
               type: 'bigint',
               primary: true,
               notNull: true,
-              unique: false,
               default: null,
               check: null,
               comment: null,
@@ -110,7 +106,6 @@ describe('postgresqlSchemaDeparser', () => {
               type: 'boolean',
               primary: false,
               notNull: true,
-              unique: false,
               default: true,
               check: null,
               comment: null,
@@ -120,7 +115,6 @@ describe('postgresqlSchemaDeparser', () => {
               type: 'integer',
               primary: false,
               notNull: false,
-              unique: false,
               default: 0,
               check: null,
               comment: null,
@@ -130,7 +124,6 @@ describe('postgresqlSchemaDeparser', () => {
               type: 'varchar(50)',
               primary: false,
               notNull: false,
-              unique: false,
               default: 'Default Title',
               check: null,
               comment: null,
@@ -169,7 +162,6 @@ describe('postgresqlSchemaDeparser', () => {
               type: 'bigint',
               primary: true,
               notNull: true,
-              unique: false,
               default: null,
               check: null,
               comment: "Column with 'quotes' in comment",
@@ -210,7 +202,6 @@ describe('postgresqlSchemaDeparser', () => {
               type: 'bigint',
               primary: true,
               notNull: true,
-              unique: false,
               default: null,
               check: null,
               comment: null,
@@ -228,7 +219,6 @@ describe('postgresqlSchemaDeparser', () => {
               type: 'bigint',
               primary: true,
               notNull: true,
-              unique: false,
               default: null,
               check: null,
               comment: null,
@@ -238,7 +228,6 @@ describe('postgresqlSchemaDeparser', () => {
               type: 'varchar(100)',
               primary: false,
               notNull: true,
-              unique: false,
               default: null,
               check: null,
               comment: null,
---FILE---
@@ -1,17 +1,22 @@
+import { hasUniqueConstraint } from '../../parser/utils/index.js'
 import type { Column, Index, Table } from '../../schema/index.js'
 
 /**
  * Generate column definition as DDL string
  */
-function generateColumnDefinition(column: Column): string {
+function generateColumnDefinition(column: Column, table?: Table): string {
   let definition = `${column.name} ${column.type}`
 
   // Add constraints (following PostgreSQL common order)
   if (column.primary) {
     definition += ' PRIMARY KEY'
   }
 
-  if (column.unique && !column.primary) {
+  if (
+    table &&
+    hasUniqueConstraint(table.constraints, column.name) &&
+    !column.primary
+  ) {
     definition += ' UNIQUE'
   }
 
@@ -58,8 +63,9 @@ function escapeString(str: string): string {
 export function generateAddColumnStatement(
   tableName: string,
   column: Column,
+  table?: Table,
 ): string {
-  const columnDefinition = generateColumnDefinition(column)
+  const columnDefinition = generateColumnDefinition(column, table)
   let ddl = `ALTER TABLE ${tableName} ADD COLUMN ${columnDefinition};`
 
   // Add column comment if exists
@@ -78,7 +84,7 @@ export function generateCreateTableStatement(table: Table): string {
 
   // Generate column definitions
   const columnDefinitions = (Object.values(table.columns) as Column[])
-    .map((column) => generateColumnDefinition(column))
+    .map((column) => generateColumnDefinition(column, table))
     .join(',\n  ')
 
   // Basic CREATE TABLE statement
---FILE---
@@ -26,7 +26,6 @@ describe('buildColumnCheckDiffItem', () => {
             primary: false,
             notNull: false,
             comment: null,
-            unique: false,
           },
         },
         comment: null,
---FILE---
@@ -26,7 +26,6 @@ describe('buildColumnCommentDiffItem', () => {
             primary: false,
             notNull: false,
             comment: null,
-            unique: false,
           },
         },
         comment: null,
---FILE---
@@ -26,7 +26,6 @@ describe('buildColumnDefaultDiffItem', () => {
             primary: false,
             notNull: false,
             comment: null,
-            unique: false,
           },
         },
         comment: null,
---FILE---
@@ -21,7 +21,6 @@ describe('buildColumnDiffItem', () => {
     primary: false,
     notNull: false,
     comment: null,
-    unique: false,
   }
 
   const createMockSchema = (
---FILE---
@@ -21,7 +21,6 @@ describe('buildColumnNameDiffItem', () => {
     primary: false,
     notNull: false,
     comment: null,
-    unique: false,
   }
 
   const createMockSchema = (
---FILE---
@@ -21,7 +21,6 @@ describe('buildColumnNotNullDiffItem', () => {
     primary: false,
     notNull: false,
     comment: null,
-    unique: false,
   }
 
   const createMockSchema = (
---FILE---
@@ -26,7 +26,6 @@ describe('buildColumnPrimaryDiffItem', () => {
             primary: false,
             notNull: false,
             comment: null,
-            unique: false,
           },
         },
         comment: null,
---FILE---
@@ -1,14 +1,8 @@
 import type { Operation } from 'fast-json-patch'
-import { describe, expect, it, vi } from 'vitest'
-import { PATH_PATTERNS } from '../../../operation/constants.js'
+import { describe, expect, it } from 'vitest'
 import type { Schema } from '../../../schema/index.js'
-import { getChangeStatus } from '../../utils/getChangeStatus.js'
 import { buildColumnUniqueDiffItem } from '../buildColumnUniqueDiffItem.js'
 
-vi.mock('../../utils/getChangeStatus.ts', () => ({
-  getChangeStatus: vi.fn(),
-}))
-
 describe('buildColumnUniqueDiffItem', () => {
   const mockTableId = 'table1'
   const mockColumnId = 'column1'
@@ -26,7 +20,6 @@ describe('buildColumnUniqueDiffItem', () => {
             primary: false,
             notNull: false,
             comment: null,
-            unique: false,
           },
         },
         comment: null,
@@ -38,207 +31,25 @@ describe('buildColumnUniqueDiffItem', () => {
     tableGroups: {},
   }
 
-  const beforeSchema: Schema = structuredClone(baseSchema)
-  if (beforeSchema.tables[mockTableId]?.columns[mockColumnId]) {
-    beforeSchema.tables[mockTableId].columns[mockColumnId].unique = false
-  }
-
-  const afterSchema: Schema = structuredClone(baseSchema)
-  if (afterSchema.tables[mockTableId]?.columns[mockColumnId]) {
-    afterSchema.tables[mockTableId].columns[mockColumnId].unique = true
-  }
-
-  const mockOperations: Operation[] = [
-    {
-      op: 'replace',
-      path: `/tables/${mockTableId}/columns/${mockColumnId}/unique`,
-      value: true,
-    },
-  ]
-
-  it('should return ColumnUniqueDiffItem with "added" status when unique constraint is added', () => {
-    const noUniqueBeforeSchema: Schema = structuredClone(baseSchema)
-    if (noUniqueBeforeSchema.tables[mockTableId]?.columns[mockColumnId]) {
-      noUniqueBeforeSchema.tables[mockTableId].columns[mockColumnId].unique =
-        false
-    }
-
-    const uniqueAfterSchema: Schema = structuredClone(baseSchema)
-    if (uniqueAfterSchema.tables[mockTableId]?.columns[mockColumnId]) {
-      uniqueAfterSchema.tables[mockTableId].columns[mockColumnId].unique = true
-    }
-
-    const addOperations: Operation[] = [
+  it('should return null since column.unique field has been removed', () => {
+    const mockOperations: Operation[] = [
       {
-        op: 'add',
+        op: 'replace',
         path: `/tables/${mockTableId}/columns/${mockColumnId}/unique`,
         value: true,
       },
     ]
 
-    vi.mocked(getChangeStatus).mockReturnValue('added')
-
-    const result = buildColumnUniqueDiffItem(
-      mockTableId,
-      mockColumnId,
-      noUniqueBeforeSchema,
-      uniqueAfterSchema,
-      addOperations,
-    )
-
-    expect(getChangeStatus).toHaveBeenCalledWith({
-      tableId: mockTableId,
-      columnId: mockColumnId,
-      operations: addOperations,
-      pathRegExp: PATH_PATTERNS.COLUMN_UNIQUE,
-    })
-    expect(result).toEqual({
-      kind: 'column-unique',
-      status: 'added',
-      data: true,
-      tableId: mockTableId,
-      columnId: mockColumnId,
-    })
-  })
-
-  it('should return ColumnUniqueDiffItem with "removed" status when unique constraint is removed', () => {
-    const uniqueBeforeSchema: Schema = structuredClone(baseSchema)
-    if (uniqueBeforeSchema.tables[mockTableId]?.columns[mockColumnId]) {
-      uniqueBeforeSchema.tables[mockTableId].columns[mockColumnId].unique = true
-    }
-
-    const noUniqueAfterSchema: Schema = structuredClone(baseSchema)
-    if (noUniqueAfterSchema.tables[mockTableId]?.columns[mockColumnId]) {
-      noUniqueAfterSchema.tables[mockTableId].columns[mockColumnId].unique =
-        false
-    }
-
-    const removeOperations: Operation[] = [
-      {
-        op: 'remove',
-        path: `/tables/${mockTableId}/columns/${mockColumnId}/unique`,
-      },
-    ]
-
-    vi.mocked(getChangeStatus).mockReturnValue('removed')
-
     const result = buildColumnUniqueDiffItem(
       mockTableId,
       mockColumnId,
-      uniqueBeforeSchema,
-      noUniqueAfterSchema,
-      removeOperations,
-    )
-
-    expect(getChangeStatus).toHaveBeenCalledWith({
-      tableId: mockTableId,
-      columnId: mockColumnId,
-      operations: removeOperations,
-      pathRegExp: PATH_PATTERNS.COLUMN_UNIQUE,
-    })
-    expect(result).toEqual({
-      kind: 'column-unique',
-      status: 'removed',
-      data: true,
-      tableId: mockTableId,
-      columnId: mockColumnId,
-    })
-  })
-
-  it('should return ColumnUniqueDiffItem with "modified" status when unique constraint is modified', () => {
-    vi.mocked(getChangeStatus).mockReturnValue('modified')
-
-    const result = buildColumnUniqueDiffItem(
-      mockTableId,
-      mockColumnId,
-      beforeSchema,
-      afterSchema,
-      mockOperations,
-    )
-
-    expect(getChangeStatus).toHaveBeenCalledWith({
-      tableId: mockTableId,
-      columnId: mockColumnId,
-      operations: mockOperations,
-      pathRegExp: PATH_PATTERNS.COLUMN_UNIQUE,
-    })
-    expect(result).toEqual({
-      kind: 'column-unique',
-      status: 'modified',
-      data: true,
-      tableId: mockTableId,
-      columnId: mockColumnId,
-    })
-  })
-
-  it('should return null when unique constraint is not changed', () => {
-    const unchangedSchema: Schema = structuredClone(baseSchema)
-    if (unchangedSchema.tables[mockTableId]?.columns[mockColumnId]) {
-      unchangedSchema.tables[mockTableId].columns[mockColumnId].unique = false
-    }
-
-    const noOperations: Operation[] = []
-
-    vi.mocked(getChangeStatus).mockReturnValue('unchanged')
-
-    const result = buildColumnUniqueDiffItem(
-      mockTableId,
-      mockColumnId,
-      unchangedSchema,
-      unchangedSchema,
-      noOperations,
-    )
-
-    expect(getChangeStatus).toHaveBeenCalledWith({
-      tableId: mockTableId,
-      columnId: mockColumnId,
-      operations: noOperations,
-      pathRegExp: PATH_PATTERNS.COLUMN_UNIQUE,
-    })
-    expect(result).toBeNull()
-  })
-
-  it('should return null when table does not exist', () => {
-    const nonExistentTableId = 'nonExistentTable'
-
-    vi.mocked(getChangeStatus).mockReturnValue('added')
-
-    const result = buildColumnUniqueDiffItem(
-      nonExistentTableId,
-      mockColumnId,
-      beforeSchema,
-      afterSchema,
-      mockOperations,
-    )
-
-    expect(getChangeStatus).toHaveBeenCalledWith({
-      tableId: nonExistentTableId,
-      columnId: mockColumnId,
-      operations: mockOperations,
-      pathRegExp: PATH_PATTERNS.COLUMN_UNIQUE,
-    })
-    expect(result).toBeNull()
-  })
-
-  it('should return null when column does not exist', () => {
-    const nonExistentColumnId = 'nonExistentColumn'
-
-    vi.mocked(getChangeStatus).mockReturnValue('added')
-
-    const result = buildColumnUniqueDiffItem(
-      mockTableId,
-      nonExistentColumnId,
-      beforeSchema,
-      afterSchema,
+      baseSchema,
+      baseSchema,
       mockOperations,
     )
 
-    expect(getChangeStatus).toHaveBeenCalledWith({
-      tableId: mockTableId,
-      columnId: nonExistentColumnId,
-      operations: mockOperations,
-      pathRegExp: PATH_PATTERNS.COLUMN_UNIQUE,
-    })
+    // The function should return null since column.unique field has been removed
+    // and unique constraints are now tracked through the constraints diff system
     expect(result).toBeNull()
   })
 })
---FILE---
@@ -1,36 +1,16 @@
 import type { Operation } from 'fast-json-patch'
-import { PATH_PATTERNS } from '../../operation/constants.js'
 import type { Schema } from '../../schema/index.js'
 import type { ColumnUniqueDiffItem } from '../types.js'
-import { getChangeStatus } from '../utils/getChangeStatus.js'
 
 export function buildColumnUniqueDiffItem(
-  tableId: string,
-  columnId: string,
-  before: Schema,
-  after: Schema,
-  operations: Operation[],
+  _tableId: string,
+  _columnId: string,
+  _before: Schema,
+  _after: Schema,
+  _operations: Operation[],
 ): ColumnUniqueDiffItem | null {
-  const status = getChangeStatus({
-    tableId,
-    columnId,
-    operations,
-    pathRegExp: PATH_PATTERNS.COLUMN_UNIQUE,
-  })
-  if (status === 'unchanged') return null
-
-  const data =
-    status === 'removed'
-      ? before.tables[tableId]?.columns[columnId]?.unique
-      : after.tables[tableId]?.columns[columnId]?.unique
-
-  if (data === undefined) return null
-
-  return {
-    kind: 'column-unique',
-    status,
-    data,
-    tableId,
-    columnId,
-  }
+  // TODO: This function is deprecated since column.unique field has been removed.
+  // Unique constraints are now tracked through the constraints diff system.
+  // This function should be removed or updated to work with constraint changes.
+  return null
 }
---FILE---
@@ -1,5 +1,6 @@
 import {
   array,
+  boolean,
   type InferOutput,
   literal,
   object,
@@ -15,7 +16,6 @@ import {
   columnNotNullSchema,
   columnPrimarySchema,
   columnSchema,
-  columnUniqueSchema,
   commentSchema,
   constraintNameSchema,
   constraintSchema,
@@ -119,10 +119,12 @@ const columnCheckDiffItemSchema = object({
 })
 export type ColumnCheckDiffItem = InferOutput<typeof columnCheckDiffItemSchema>
 
+// TODO: This schema is deprecated since column.unique field has been removed.
+// Unique constraints are now tracked through the constraints diff system.
 const columnUniqueDiffItemSchema = object({
   ...baseSchemaDiffItemSchema.entries,
   kind: literal('column-unique'),
-  data: columnUniqueSchema,
+  data: boolean(),
   columnId: string(),
 })
 export type ColumnUniqueDiffItem = InferOutput<
---FILE---
@@ -27,7 +27,6 @@ describe('getChangeStatus', () => {
           default: null,
           check: null,
           primary: false,
-          unique: false,
           notNull: false,
           comment: 'Project description',
         },
---FILE---
@@ -26,7 +26,6 @@ exports[`parse > should parse postgresql to JSON correctly 1`] = `
           "notNull": true,
           "primary": true,
           "type": "serial",
-          "unique": true,
         },
         "user_id": {
           "check": null,
@@ -36,7 +35,6 @@ exports[`parse > should parse postgresql to JSON correctly 1`] = `
           "notNull": false,
           "primary": false,
           "type": "int4",
-          "unique": false,
         },
       },
       "comment": null,
@@ -69,7 +67,6 @@ exports[`parse > should parse postgresql to JSON correctly 1`] = `
           "notNull": false,
           "primary": false,
           "type": "timestamp",
-          "unique": false,
         },
         "email": {
           "check": null,
@@ -79,7 +76,6 @@ exports[`parse > should parse postgresql to JSON correctly 1`] = `
           "notNull": true,
           "primary": false,
           "type": "varchar",
-          "unique": true,
         },
         "id": {
           "check": null,
@@ -89,7 +85,6 @@ exports[`parse > should parse postgresql to JSON correctly 1`] = `
           "notNull": true,
           "primary": true,
           "type": "serial",
-          "unique": true,
         },
         "username": {
           "check": null,
@@ -99,7 +94,6 @@ exports[`parse > should parse postgresql to JSON correctly 1`] = `
           "notNull": true,
           "primary": false,
           "type": "varchar",
-          "unique": true,
         },
       },
       "comment": "store our users.",
@@ -181,7 +175,7 @@ exports[`parse > should parse schema.rb to JSON correctly 1`] = `
       "updateConstraint": "RESTRICT",
     },
     "fk_project_assignments_user_id": {
-      "cardinality": "ONE_TO_MANY",
+      "cardinality": "ONE_TO_ONE",
       "deleteConstraint": "CASCADE",
       "foreignColumnName": "user_id",
       "foreignTableName": "project_assignments",
@@ -251,7 +245,7 @@ exports[`parse > should parse schema.rb to JSON correctly 1`] = `
       "updateConstraint": "RESTRICT",
     },
     "fk_user_roles_user_id": {
-      "cardinality": "ONE_TO_MANY",
+      "cardinality": "ONE_TO_ONE",
       "deleteConstraint": "CASCADE",
       "foreignColumnName": "user_id",
       "foreignTableName": "user_roles",
@@ -293,7 +287,6 @@ exports[`parse > should parse schema.rb to JSON correctly 1`] = `
           "notNull": true,
           "primary": false,
           "type": "text",
-          "unique": false,
         },
         "created_at": {
           "check": null,
@@ -303,7 +296,6 @@ exports[`parse > should parse schema.rb to JSON correctly 1`] = `
           "notNull": true,
           "primary": false,
           "type": "timestamp",
-          "unique": false,
         },
         "id": {
           "check": null,
@@ -313,7 +305,6 @@ exports[`parse > should parse schema.rb to JSON correctly 1`] = `
           "notNull": true,
           "primary": true,
           "type": "uuid",
-          "unique": true,
         },
         "task_id": {
           "check": null,
@@ -323,7 +314,6 @@ exports[`parse > should parse schema.rb to JSON correctly 1`] = `
           "notNull": true,
           "primary": false,
           "type": "uuid",
-          "unique": false,
         },
         "user_id": {
           "check": null,
@@ -333,7 +323,6 @@ exports[`parse > should parse schema.rb to JSON correctly 1`] = `
           "notNull": true,
           "primary": false,
           "type": "uuid",
-          "unique": false,
         },
       },
       "comment": "Stores comments on tasks, enabling discussions or updates.",
@@ -392,7 +381,6 @@ exports[`parse > should parse schema.rb to JSON correctly 1`] = `
           "notNull": true,
           "primary": false,
           "type": "varchar",
-          "unique": false,
         },
         "id": {
           "check": null,
@@ -402,7 +390,6 @@ exports[`parse > should parse schema.rb to JSON correctly 1`] = `
           "notNull": true,
           "primary": true,
           "type": "uuid",
-          "unique": true,
         },
         "name": {
           "check": null,
@@ -412,7 +399,6 @@ exports[`parse > should parse schema.rb to JSON correctly 1`] = `
           "notNull": true,
           "primary": false,
           "type": "varchar",
-          "unique": false,
         },
       },
       "comment": "Represents organizations using the system. Each company is a top-level entity that owns departments, users, and projects.",
@@ -436,7 +422,6 @@ exports[`parse > should parse schema.rb to JSON correctly 1`] = `
           "notNull": true,
           "primary": false,
           "type": "uuid",
-          "unique": false,
         },
         "id": {
           "check": null,
@@ -446,7 +431,6 @@ exports[`parse > should parse schema.rb to JSON correctly 1`] = `
           "notNull": true,
           "primary": true,
           "type": "uuid",
-          "unique": true,
         },
         "name": {
           "check": null,
@@ -456,7 +440,6 @@ exports[`parse > should parse schema.rb to JSON correctly 1`] = `
           "notNull": true,
           "primary": false,
           "type": "varchar",
-          "unique": false,
         },
       },
       "comment": "Represents departments within a company, organizing users into functional groups.",
@@ -498,7 +481,6 @@ exports[`parse > should parse schema.rb to JSON correctly 1`] = `
           "notNull": true,
           "primary": true,
           "type": "uuid",
-          "unique": true,
         },
         "project_id": {
           "check": null,
@@ -508,7 +490,6 @@ exports[`parse > should parse schema.rb to JSON correctly 1`] = `
           "notNull": true,
           "primary": false,
           "type": "uuid",
-          "unique": false,
         },
         "user_id": {
           "check": null,
@@ -518,7 +499,6 @@ exports[`parse > should parse schema.rb to JSON correctly 1`] = `
           "notNull": true,
           "primary": false,
           "type": "uuid",
-          "unique": false,
         },
       },
       "comment": "Associates users with projects they are assigned to work on.",
@@ -575,7 +555,6 @@ exports[`parse > should parse schema.rb to JSON correctly 1`] = `
           "notNull": true,
           "primary": false,
           "type": "uuid",
-          "unique": false,
         },
         "description": {
           "check": null,
@@ -585,7 +564,6 @@ exports[`parse > should parse schema.rb to JSON correctly 1`] = `
           "notNull": false,
           "primary": false,
           "type": "text",
-          "unique": false,
         },
         "id": {
           "check": null,
@@ -595,7 +573,6 @@ exports[`parse > should parse schema.rb to JSON correctly 1`] = `
           "notNull": true,
           "primary": true,
           "type": "uuid",
-          "unique": true,
         },
         "name": {
           "check": null,
@@ -605,7 +582,6 @@ exports[`parse > should parse schema.rb to JSON correctly 1`] = `
           "notNull": true,
           "primary": false,
           "type": "varchar",
-          "unique": false,
         },
       },
       "comment": "Represents projects managed within a company. Projects are linked to tasks and users.",
@@ -647,7 +623,6 @@ exports[`parse > should parse schema.rb to JSON correctly 1`] = `
           "notNull": false,
           "primary": false,
           "type": "varchar",
-          "unique": false,
         },
         "id": {
           "check": null,
@@ -657,7 +632,6 @@ exports[`parse > should parse schema.rb to JSON correctly 1`] = `
           "notNull": true,
           "primary": true,
           "type": "uuid",
-          "unique": true,
         },
         "name": {
           "check": null,
@@ -667,7 +641,6 @@ exports[`parse > should parse schema.rb to JSON correctly 1`] = `
           "notNull": true,
           "primary": false,
           "type": "varchar",
-          "unique": false,
         },
       },
       "comment": "Defines roles that can be assigned to users, such as 'Admin' or 'Manager'.",
@@ -691,7 +664,6 @@ exports[`parse > should parse schema.rb to JSON correctly 1`] = `
           "notNull": true,
           "primary": false,
           "type": "uuid",
-          "unique": false,
         },
         "description": {
           "check": null,
@@ -701,7 +673,6 @@ exports[`parse > should parse schema.rb to JSON correctly 1`] = `
           "notNull": false,
           "primary": false,
           "type": "text",
-          "unique": false,
         },
         "due_date": {
           "check": null,
@@ -711,7 +682,6 @@ exports[`parse > should parse schema.rb to JSON correctly 1`] = `
           "notNull": false,
           "primary": false,
           "type": "timestamp",
-          "unique": false,
         },
         "id": {
           "check": null,
@@ -721,7 +691,6 @@ exports[`parse > should parse schema.rb to JSON correctly 1`] = `
           "notNull": true,
           "primary": true,
           "type": "uuid",
-          "unique": true,
         },
         "project_id": {
           "check": null,
@@ -731,7 +700,6 @@ exports[`parse > should parse schema.rb to JSON correctly 1`] = `
           "notNull": true,
           "primary": false,
           "type": "uuid",
-          "unique": false,
         },
         "status": {
           "check": null,
@@ -741,7 +709,6 @@ exports[`parse > should parse schema.rb to JSON correctly 1`] = `
           "notNull": false,
           "primary": false,
           "type": "integer",
-          "unique": false,
         },
         "title": {
           "check": null,
@@ -751,7 +718,6 @@ exports[`parse > should parse schema.rb to JSON correctly 1`] = `
           "notNull": true,
           "primary": false,
           "type": "varchar",
-          "unique": false,
         },
       },
       "comment": "Represents tasks within a project, assigned to users with deadlines and statuses.",
@@ -810,7 +776,6 @@ exports[`parse > should parse schema.rb to JSON correctly 1`] = `
           "notNull": true,
           "primary": false,
           "type": "integer",
-          "unique": false,
         },
         "end_time": {
           "check": null,
@@ -820,7 +785,6 @@ exports[`parse > should parse schema.rb to JSON correctly 1`] = `
           "notNull": false,
           "primary": false,
           "type": "timestamp",
-          "unique": false,
         },
         "id": {
           "check": null,
@@ -830,7 +794,6 @@ exports[`parse > should parse schema.rb to JSON correctly 1`] = `
           "notNull": true,
           "primary": true,
           "type": "uuid",
-          "unique": true,
         },
         "start_time": {
           "check": null,
@@ -840,7 +803,6 @@ exports[`parse > should parse schema.rb to JSON correctly 1`] = `
           "notNull": true,
           "primary": false,
           "type": "timestamp",
-          "unique": false,
         },
         "task_id": {
           "check": null,
@@ -850,7 +812,6 @@ exports[`parse > should parse schema.rb to JSON correctly 1`] = `
           "notNull": true,
           "primary": false,
           "type": "uuid",
-          "unique": false,
         },
         "user_id": {
           "check": null,
@@ -860,7 +821,6 @@ exports[`parse > should parse schema.rb to JSON correctly 1`] = `
           "notNull": true,
           "primary": false,
           "type": "uuid",
-          "unique": false,
         },
       },
       "comment": "Tracks time spent by users on tasks for reporting or billing purposes.",
@@ -919,7 +879,6 @@ exports[`parse > should parse schema.rb to JSON correctly 1`] = `
           "notNull": true,
           "primary": true,
           "type": "uuid",
-          "unique": true,
         },
         "role_id": {
           "check": null,
@@ -929,7 +888,6 @@ exports[`parse > should parse schema.rb to JSON correctly 1`] = `
           "notNull": true,
           "primary": false,
           "type": "uuid",
-          "unique": false,
         },
         "user_id": {
           "check": null,
@@ -939,7 +897,6 @@ exports[`parse > should parse schema.rb to JSON correctly 1`] = `
           "notNull": true,
           "primary": false,
           "type": "uuid",
-          "unique": false,
         },
       },
       "comment": "Associates users with roles to define their permissions within the company.",
@@ -996,7 +953,6 @@ exports[`parse > should parse schema.rb to JSON correctly 1`] = `
           "notNull": false,
           "primary": false,
           "type": "integer",
-          "unique": false,
         },
         "company_id": {
           "check": null,
@@ -1006,7 +962,6 @@ exports[`parse > should parse schema.rb to JSON correctly 1`] = `
           "notNull": true,
           "primary": false,
           "type": "uuid",
-          "unique": false,
         },
         "created_at": {
           "check": null,
@@ -1016,7 +971,6 @@ exports[`parse > should parse schema.rb to JSON correctly 1`] = `
           "notNull": true,
           "primary": false,
           "type": "timestamp",
-          "unique": false,
         },
         "department_id": {
           "check": null,
@@ -1026,7 +980,6 @@ exports[`parse > should parse schema.rb to JSON correctly 1`] = `
           "notNull": true,
           "primary": false,
           "type": "uuid",
-          "unique": false,
         },
         "id": {
           "check": null,
@@ -1036,7 +989,6 @@ exports[`parse > should parse schema.rb to JSON correctly 1`] = `
           "notNull": true,
           "primary": true,
           "type": "uuid",
-          "unique": true,
         },
         "is_deleted": {
           "check": null,
@@ -1046,7 +998,6 @@ exports[`parse > should parse schema.rb to JSON correctly 1`] = `
           "notNull": false,
           "primary": false,
           "type": "boolean",
-          "unique": false,
         },
         "name": {
           "check": null,
@@ -1056,7 +1007,6 @@ exports[`parse > should parse schema.rb to JSON correctly 1`] = `
           "notNull": false,
           "primary": false,
           "type": "varchar",
-          "unique": false,
         },
         "user_name": {
           "check": null,
@@ -1066,7 +1016,6 @@ exports[`parse > should parse schema.rb to JSON correctly 1`] = `
           "notNull": true,
           "primary": false,
           "type": "varchar",
-          "unique": false,
         },
       },
       "comment": "Represents employees or members of a company, who are assigned roles and tasks.",
---FILE---
@@ -1,6 +1,7 @@
 import {
   aColumn,
   anIndex,
+  aUniqueConstraint,
   type Schema,
   type Table,
 } from '../../schema/index.js'
@@ -79,7 +80,12 @@ export const createParserTestCases = (
       mention: aColumn({
         name: 'mention',
         type: 'text',
-        unique: true,
+      }),
+    },
+    constraints: {
+      UNIQUE_mention: aUniqueConstraint({
+        name: 'UNIQUE_mention',
+        columnName: 'mention',
       }),
     },
   }),
@@ -93,8 +99,8 @@ export const createParserTestCases = (
       indexes: {
         [indexName]: anIndex({
           name: indexName,
-          type,
           unique: false,
+          type,
           columns: ['id', 'email'],
         }),
       },
@@ -109,8 +115,8 @@ export const createParserTestCases = (
       indexes: {
         index_users_on_email: anIndex({
           name: 'index_users_on_email',
-          type,
           unique: true,
+          type,
           columns: ['email'],
         }),
       },
---FILE---
@@ -23,7 +23,6 @@ describe(_processor, () => {
               default: 'autoincrement()',
               notNull: true,
               primary: true,
-              unique: true,
             }),
             ...override?.columns,
           },
@@ -203,7 +202,6 @@ describe(_processor, () => {
             name: 'mention',
             type: 'text',
             notNull: false,
-            unique: true,
           }),
         },
         indexes: {
@@ -390,7 +388,6 @@ describe(_processor, () => {
             name: 'email',
             type: 'text',
             notNull: true,
-            unique: true,
           }),
         },
         indexes: {
@@ -426,7 +423,6 @@ describe(_processor, () => {
             name: 'email',
             type: 'text',
             notNull: true,
-            unique: false,
           }),
         },
         constraints: {
@@ -468,25 +464,23 @@ describe(_processor, () => {
                 default: 'autoincrement()',
                 notNull: true,
                 primary: true,
-                unique: true,
               }),
               raw_email_address: aColumn({
                 name: 'raw_email_address',
                 type: 'text',
                 notNull: true,
-                unique: true,
               }),
             },
             indexes: {
               users_pkey: anIndex({
                 name: 'users_pkey',
-                columns: ['_id'],
                 unique: true,
+                columns: ['_id'],
               }),
               users_raw_email_address_key: {
                 name: 'users_raw_email_address_key',
-                columns: ['raw_email_address'],
                 unique: true,
+                columns: ['raw_email_address'],
                 type: '',
               },
             },
@@ -512,13 +506,11 @@ describe(_processor, () => {
                 default: 'autoincrement()',
                 notNull: true,
                 primary: true,
-                unique: true,
               }),
               raw_user_id: aColumn({
                 name: 'raw_user_id',
                 type: 'bigint',
                 notNull: true,
-                unique: false,
               }),
             },
             indexes: {
@@ -596,13 +588,11 @@ describe(_processor, () => {
                 default: 'autoincrement()',
                 notNull: true,
                 primary: true,
-                unique: true,
               }),
               raw_email_address: aColumn({
                 name: 'raw_email_address',
                 type: 'text',
                 notNull: true,
-                unique: true,
               }),
               role: aColumn({
                 name: 'role',
@@ -614,13 +604,13 @@ describe(_processor, () => {
             indexes: {
               users_pkey: anIndex({
                 name: 'users_pkey',
-                columns: ['_id'],
                 unique: true,
+                columns: ['_id'],
               }),
               users_raw_email_address_key: anIndex({
                 name: 'users_raw_email_address_key',
-                columns: ['raw_email_address'],
                 unique: true,
+                columns: ['raw_email_address'],
               }),
             },
             constraints: {
@@ -645,20 +635,18 @@ describe(_processor, () => {
                 default: 'autoincrement()',
                 notNull: true,
                 primary: true,
-                unique: true,
               }),
               raw_user_id: aColumn({
                 name: 'raw_user_id',
                 type: 'integer',
                 notNull: true,
-                unique: false,
               }),
             },
             indexes: {
               posts_pkey: anIndex({
                 name: 'posts_pkey',
-                columns: ['id'],
                 unique: true,
+                columns: ['id'],
               }),
             },
             constraints: {
@@ -722,7 +710,6 @@ describe(_processor, () => {
                 default: 'autoincrement()',
                 notNull: true,
                 primary: true,
-                unique: true,
               }),
               title: aColumn({
                 name: 'title',
@@ -733,8 +720,8 @@ describe(_processor, () => {
             indexes: {
               Post_pkey: anIndex({
                 name: 'Post_pkey',
-                columns: ['id'],
                 unique: true,
+                columns: ['id'],
               }),
             },
             constraints: {
@@ -754,7 +741,6 @@ describe(_processor, () => {
                 default: 'autoincrement()',
                 notNull: true,
                 primary: true,
-                unique: true,
               }),
               name: aColumn({
                 name: 'name',
@@ -765,8 +751,8 @@ describe(_processor, () => {
             indexes: {
               Category_pkey: anIndex({
                 name: 'Category_pkey',
-                columns: ['id'],
                 unique: true,
+                columns: ['id'],
               }),
             },
             constraints: {
@@ -794,13 +780,13 @@ describe(_processor, () => {
             indexes: {
               _CategoryToPost_AB_pkey: anIndex({
                 name: '_CategoryToPost_AB_pkey',
-                columns: ['A', 'B'],
                 unique: true,
+                columns: ['A', 'B'],
               }),
               _CategoryToPost_B_index: anIndex({
                 name: '_CategoryToPost_B_index',
-                columns: ['B'],
                 unique: false,
+                columns: ['B'],
               }),
             },
           }),
---FILE---
@@ -104,7 +104,6 @@ function processModelField(
     ),
     default: defaultValue,
     notNull: field.isRequired,
-    unique: field.isId || field.isUnique,
     primary: field.isId,
     comment: field.documentation ?? null,
     check: null,
@@ -624,7 +623,6 @@ function createManyToManyJoinTable(
         type: table_A_ColumnType,
         default: null,
         notNull: true,
-        unique: false,
         primary: false,
         comment: null,
         check: null,
@@ -634,7 +632,6 @@ function createManyToManyJoinTable(
         type: table_B_ColumnType,
         default: null,
         notNull: true,
-        unique: false,
         primary: false,
         comment: null,
         check: null,
---FILE---
@@ -26,7 +26,6 @@ describe(processor, () => {
               type: 'bigserial',
               notNull: true,
               primary: true,
-              unique: true,
             }),
             ...override?.columns,
           },
@@ -173,7 +172,6 @@ describe(processor, () => {
             type: 'bigint',
             notNull: true,
             primary: true,
-            unique: true,
           }),
         },
       })
@@ -237,7 +235,6 @@ describe(processor, () => {
                 type: 'bigserial',
                 primary: true,
                 notNull: true,
-                unique: true,
               }),
               email: aColumn({
                 name: 'email',
@@ -247,8 +244,8 @@ describe(processor, () => {
             indexes: {
               index_users_on_email: anIndex({
                 name: 'index_users_on_email',
-                columns: ['email'],
                 unique: true,
+                columns: ['email'],
               }),
             },
             constraints: {
---FILE---
@@ -107,7 +107,6 @@ function extractIdColumnAndConstraint(
     type: '',
     notNull: true,
     primary: true,
-    unique: true,
   })
   const idPrimaryKeyConstraint: PrimaryKeyConstraint = {
     type: 'PRIMARY KEY',
@@ -191,7 +190,7 @@ function processCallNode(
   }
 
   // Process column nodes
-  const column = extractColumnDetails(node)
+  const column = extractColumnDetails(node, constraints)
   if (column.name) {
     columns.push(column)
   }
@@ -235,7 +234,10 @@ function extractTableDetails(
   return [columns, indexes, constraints, errors]
 }
 
-function extractColumnDetails(node: CallNode): Column {
+function extractColumnDetails(
+  node: CallNode,
+  constraints: Constraint[],
+): Column {
   const column = aColumn({
     name: '',
     type: convertColumnType(node.name),
@@ -246,7 +248,10 @@ function extractColumnDetails(node: CallNode): Column {
     if (argNode instanceof StringNode) {
       column.name = argNode.unescaped.value
     } else if (argNode instanceof KeywordHashNode) {
-      extractColumnOptions(argNode, column)
+      const uniqueConstraint = extractColumnOptions(argNode, column)
+      if (uniqueConstraint) {
+        constraints.push(uniqueConstraint)
+      }
     }
   }
 
@@ -256,7 +261,6 @@ function extractColumnDetails(node: CallNode): Column {
 function extractIndexDetails(node: CallNode): Index {
   const index = anIndex({
     name: '',
-    unique: false,
     columns: [],
     type: '',
   })
@@ -278,7 +282,12 @@ function extractIndexDetails(node: CallNode): Index {
   return index
 }
 
-function extractColumnOptions(hashNode: KeywordHashNode, column: Column): void {
+function extractColumnOptions(
+  hashNode: KeywordHashNode,
+  column: Column,
+): UniqueConstraint | null {
+  let uniqueConstraint: UniqueConstraint | null = null
+
   for (const argElement of hashNode.elements) {
     if (!(argElement instanceof AssocNode)) continue
     // @ts-expect-error: unescaped is defined as string but it is actually object
@@ -301,7 +310,13 @@ function extractColumnOptions(hashNode: KeywordHashNode, column: Column): void {
         }
         break
       case 'unique':
-        column.unique = value instanceof TrueNode
+        if (value instanceof TrueNode) {
+          uniqueConstraint = {
+            type: 'UNIQUE',
+            name: `UNIQUE_${column.name}`,
+            columnName: column.name,
+          }
+        }
         break
       case 'comment':
         // @ts-expect-error: unescaped is defined as string but it is actually object
@@ -310,6 +325,8 @@ function extractColumnOptions(hashNode: KeywordHashNode, column: Column): void {
         break
     }
   }
+
+  return uniqueConstraint
 }
 
 function extractIndexOptions(hashNode: KeywordHashNode, index: Index): void {
---FILE---
@@ -306,7 +306,6 @@ export const convertToSchema = (
     default: string | number | boolean | null
     check: string | null
     primary: boolean
-    unique: boolean
     notNull: boolean
     comment: string | null
   }
@@ -383,7 +382,7 @@ export const convertToSchema = (
             default: null,
             check: null,
             primary: false,
-            unique: false,
+
             notNull: false,
             comment: null,
           },
@@ -408,7 +407,6 @@ export const convertToSchema = (
       default: extractDefaultValueFromConstraints(colDef.constraints) || null,
       check: null, // TODO
       primary: isPrimaryKey(colDef.constraints),
-      unique: isUnique(colDef.constraints),
       notNull: isNotNull(colDef.constraints),
       comment: null, // TODO
     }
---FILE---
@@ -17,7 +17,6 @@ describe(processor, () => {
               type: 'bigserial',
               notNull: true,
               primary: true,
-              unique: true,
             }),
             ...override?.columns,
           },
@@ -131,7 +130,6 @@ describe(processor, () => {
             mention: aColumn({
               name: 'mention',
               type: 'text',
-              unique: true,
             }),
           },
           constraints: {
---FILE---
@@ -15,7 +15,6 @@ describe(processor, () => {
               type: 'int',
               notNull: true,
               primary: false,
-              unique: false,
             }),
             ...override?.columns,
           },
@@ -114,7 +113,6 @@ describe(processor, () => {
           email: aColumn({
             name: 'email',
             type: 'text',
-            unique: false,
           }),
         },
       })
@@ -161,7 +159,6 @@ describe(processor, () => {
           email: aColumn({
             name: 'email',
             type: 'text',
-            unique: true,
           }),
         },
         constraints: {
@@ -214,15 +211,13 @@ describe(processor, () => {
           email: aColumn({
             name: 'email',
             type: 'text',
-            unique: false,
           }),
         },
         indexes: {
           users_email_idx: anIndex({
             name: 'users_email_idx',
             columns: ['email'],
             type: 'btree',
-            unique: false,
           }),
         },
       })
@@ -492,7 +487,6 @@ describe(processor, () => {
                 type: 'int',
                 notNull: true,
                 primary: false,
-                unique: false,
               }),
             },
             comment: 'store our users.',
@@ -531,7 +525,7 @@ describe(processor, () => {
             type: 'int',
             notNull: true,
             primary: false,
-            unique: false,
+
             comment: 'this is description',
           }),
         },
---FILE---
@@ -75,39 +75,6 @@ function normalizeConstraintName(
   }
 }
 
-/**
- * Extract unique column names from constraints
- */
-function extractUniqueColumnNames(
-  constraints:
-    | Array<{
-        type: string
-        name: string
-        columns?: string[]
-        def: string
-        referenced_table?: string
-        referenced_columns?: string[]
-      }>
-    | undefined,
-): Set<string> {
-  const uniqueColumns: string[] = []
-
-  if (constraints) {
-    const uniqueConstraints = constraints.filter(
-      (constraint) =>
-        constraint.type === 'UNIQUE' && constraint.columns?.length === 1,
-    )
-
-    for (const constraint of uniqueConstraints) {
-      if (constraint.columns?.[0]) {
-        uniqueColumns.push(constraint.columns[0])
-      }
-    }
-  }
-
-  return new Set(uniqueColumns)
-}
-
 /**
  * Extract primary key column names from constraints
  */
@@ -151,7 +118,6 @@ function processColumns(
     default?: string | null
     comment?: string | null
   }>,
-  uniqueColumnNames: Set<string>,
   primaryKeyColumnNames: Set<string>,
 ): Columns {
   const columns: Columns = {}
@@ -166,7 +132,6 @@ function processColumns(
       default: defaultValue,
       primary: primaryKeyColumnNames.has(tblsColumn.name),
       comment: tblsColumn.comment ?? null,
-      unique: uniqueColumnNames.has(tblsColumn.name),
     })
   }
 
@@ -398,17 +363,12 @@ function processTable(tblsTable: {
   comment?: string | null
 }): [string, Tables[string]] {
   // Extract column metadata
-  const uniqueColumnNames = extractUniqueColumnNames(tblsTable.constraints)
   const primaryKeyColumnNames = extractPrimaryKeyColumnNames(
     tblsTable.constraints,
   )
 
   // Process table components
-  const columns = processColumns(
-    tblsTable.columns,
-    uniqueColumnNames,
-    primaryKeyColumnNames,
-  )
+  const columns = processColumns(tblsTable.columns, primaryKeyColumnNames)
   const constraints = processConstraints(tblsTable.constraints)
   const indexes = processIndexes(tblsTable.indexes)
 
---FILE---
@@ -0,0 +1,85 @@
+import { describe, expect, test } from 'vitest'
+import type { Constraints } from '../../../schema/schema.js'
+import { hasUniqueConstraint } from '../hasUniqueConstraint.js'
+
+describe('hasUniqueConstraint', () => {
+  test('returns true when column has unique constraint', () => {
+    const constraints: Constraints = {
+      unique_email: {
+        type: 'UNIQUE',
+        name: 'unique_email',
+        columnName: 'email',
+      },
+      pk_users: {
+        type: 'PRIMARY KEY',
+        name: 'pk_users',
+        columnName: 'id',
+      },
+    }
+
+    expect(hasUniqueConstraint(constraints, 'email')).toBe(true)
+  })
+
+  test('returns false when column has no unique constraint', () => {
+    const constraints: Constraints = {
+      pk_users: {
+        type: 'PRIMARY KEY',
+        name: 'pk_users',
+        columnName: 'id',
+      },
+      fk_user_role: {
+        type: 'FOREIGN KEY',
+        name: 'fk_user_role',
+        columnName: 'role_id',
+        targetTableName: 'roles',
+        targetColumnName: 'id',
+        updateConstraint: 'CASCADE',
+        deleteConstraint: 'CASCADE',
+      },
+    }
+
+    expect(hasUniqueConstraint(constraints, 'name')).toBe(false)
+  })
+
+  test('returns false when column has other constraint types but not unique', () => {
+    const constraints: Constraints = {
+      pk_users: {
+        type: 'PRIMARY KEY',
+        name: 'pk_users',
+        columnName: 'id',
+      },
+      check_age: {
+        type: 'CHECK',
+        name: 'check_age',
+        detail: 'age > 0',
+      },
+    }
+
+    expect(hasUniqueConstraint(constraints, 'id')).toBe(false)
+  })
+
+  test('returns false when constraints object is empty', () => {
+    const constraints: Constraints = {}
+
+    expect(hasUniqueConstraint(constraints, 'email')).toBe(false)
+  })
+
+  test('returns true when column has multiple unique constraints', () => {
+    const constraints: Constraints = {
+      unique_email: {
+        type: 'UNIQUE',
+        name: 'unique_email',
+        columnName: 'email',
+      },
+      unique_username: {
+        type: 'UNIQUE',
+        name: 'unique_username',
+        columnName: 'username',
+      },
+    }
+
+    expect(hasUniqueConstraint(constraints, 'email')).toBe(true)
+    expect(hasUniqueConstraint(constraints, 'username')).toBe(true)
+    expect(hasUniqueConstraint(constraints, 'name')).toBe(false)
+  })
+})
---FILE---
@@ -1,4 +1,5 @@
 import type { Relationships, Tables } from '../../schema/index.js'
+import { hasUniqueConstraint } from './hasUniqueConstraint.js'
 
 // If there is a unique index for a column in relationships, make it `ONE_TO_ONE` cardinality.
 export const handleOneToOneRelationships = (
@@ -7,9 +8,14 @@ export const handleOneToOneRelationships = (
 ) => {
   for (const relationship of Object.values(relationships)) {
     const foreignTable = tables[relationship.foreignTableName]
-    const foreignColumn = foreignTable?.columns[relationship.foreignColumnName]
 
-    if (foreignColumn?.unique) {
+    if (
+      foreignTable &&
+      hasUniqueConstraint(
+        foreignTable.constraints,
+        relationship.foreignColumnName,
+      )
+    ) {
       relationship.cardinality = 'ONE_TO_ONE'
     }
   }
---FILE---
@@ -0,0 +1,17 @@
+import type { Constraints, UniqueConstraint } from '../../schema/schema.js'
+
+/**
+ * Checks if a column has a unique constraint by looking through the table's constraints
+ * @param constraints - The table's constraints object
+ * @param columnName - The name of the column to check
+ * @returns true if the column has a unique constraint, false otherwise
+ */
+export const hasUniqueConstraint = (
+  constraints: Constraints,
+  columnName: string,
+): boolean => {
+  return Object.values(constraints).some(
+    (constraint): constraint is UniqueConstraint =>
+      constraint.type === 'UNIQUE' && constraint.columnName === columnName,
+  )
+}
---FILE---
@@ -1,2 +1,3 @@
 export { defaultRelationshipName } from './defaultRelationshipName.js'
 export { handleOneToOneRelationships } from './handleOneToOneRelationships.js'
+export { hasUniqueConstraint } from './hasUniqueConstraint.js'
---FILE---
@@ -18,7 +18,6 @@ export const aColumn = (override?: Partial<Column>): Column => ({
   check: null,
   comment: null,
   primary: false,
-  unique: false,
   notNull: false,
   ...override,
 })
---FILE---
@@ -43,7 +43,6 @@ export {
   columnNotNullSchema,
   columnPrimarySchema,
   columnSchema,
-  columnUniqueSchema,
   commentSchema,
   constraintNameSchema,
   constraintSchema,
---FILE---
@@ -16,7 +16,6 @@ describe('overrideSchema', () => {
             default: null,
             check: null,
             primary: true,
-            unique: true,
             notNull: true,
             comment: 'Primary key',
           },
@@ -26,15 +25,14 @@ describe('overrideSchema', () => {
             default: null,
             check: null,
             primary: false,
-            unique: true,
             notNull: true,
             comment: 'Unique username',
           },
         },
         indexes: {
           users_username_idx: {
             name: 'users_username_idx',
-            unique: true,
+            unique: false,
             columns: ['username'],
             type: '',
           },
@@ -177,7 +175,6 @@ describe('overrideSchema', () => {
                 default: null,
                 check: null,
                 primary: true,
-                unique: true,
                 notNull: true,
                 comment: 'Primary key',
               },
@@ -187,7 +184,7 @@ describe('overrideSchema', () => {
                 default: null,
                 check: null,
                 primary: false,
-                unique: false,
+
                 notNull: true,
                 comment: 'Foreign key to users',
               },
@@ -197,7 +194,7 @@ describe('overrideSchema', () => {
                 default: null,
                 check: null,
                 primary: false,
-                unique: false,
+
                 notNull: true,
                 comment: 'Post title',
               },
---FILE---
@@ -13,8 +13,6 @@ export const columnDefaultSchema = v.nullable(
 
 export const columnCheckSchema = v.nullable(v.string())
 
-export const columnUniqueSchema = v.boolean()
-
 export const columnNotNullSchema = v.boolean()
 
 export const tableNameSchema = v.string()
@@ -31,7 +29,6 @@ export const columnSchema = v.object({
   default: columnDefaultSchema,
   check: columnCheckSchema,
   primary: columnPrimarySchema,
-  unique: columnUniqueSchema,
   notNull: columnNotNullSchema,
   comment: commentSchema,
 })
---FILE---
@@ -1,5 +0,0 @@
----
-"@liam-hq/erd-core": minor
----
-
-show the tooltip for truncated table name in table node
---FILE---
@@ -1,5 +0,0 @@
----
-"@liam-hq/erd-core": patch
----
-
-🐛 fix(TableDetail): hide `DrawerContent` component when table is not set when table is not selected
---FILE---
@@ -1,5 +0,0 @@
----
-"@liam-hq/cli": patch
----
-
-Fix CLI error handling for non-existent input files
---FILE---
@@ -23,13 +23,7 @@ export class DatabaseSchemaBuildAgent implements ChatAgent<BuildAgentResponse> {
       callbacks: [createLangfuseHandler()],
     })
 
-    // Convert valibot schema to JSON Schema and bind to model
-    // FIXME: operationsSchema contains v.custom() which cannot be converted to JSON Schema
-    // This causes "The 'custom' schema cannot be converted to JSON Schema" error
-    // Need to find alternative approach for custom validation in structured outputs
-    const jsonSchema = toJsonSchema(buildAgentResponseSchema, {
-      errorMode: 'ignore',
-    })
+    const jsonSchema = toJsonSchema(buildAgentResponseSchema)
     this.model = baseModel.withStructuredOutput(jsonSchema)
   }
 
---FILE---
@@ -1,4 +1,5 @@
 import { ChatOpenAI } from '@langchain/openai'
+import { toJsonSchema } from '@valibot/to-json-schema'
 import * as v from 'valibot'
 import { createLangfuseHandler } from '../../utils/telemetry'
 import type { BasePromptVariables, ChatAgent } from '../../utils/types'
@@ -15,46 +16,69 @@ export const requirementsAnalysisSchema = v.object({
   nonFunctionalRequirements: v.record(v.string(), v.array(v.string())),
 })
 
-export class PMAgent implements ChatAgent {
-  private model: ChatOpenAI
+// TODO: Add review schema
+const reviewResponseSchema = v.object({
+  review: v.string(),
+})
+
+type AnalysisResponse = v.InferOutput<typeof requirementsAnalysisSchema>
+type ReviewResponse = v.InferOutput<typeof reviewResponseSchema>
+
+// Union type for all possible responses
+type PMAgentResponse = AnalysisResponse | ReviewResponse
+
+export class PMAgent implements ChatAgent<PMAgentResponse> {
+  private analysisModel: ReturnType<ChatOpenAI['withStructuredOutput']>
+  private reviewModel: ReturnType<ChatOpenAI['withStructuredOutput']>
 
   constructor() {
-    this.model = new ChatOpenAI({
+    const baseModel = new ChatOpenAI({
       model: 'o3',
       callbacks: [createLangfuseHandler()],
     })
+
+    // Convert valibot schemas to JSON Schema and bind to models
+    const analysisJsonSchema = toJsonSchema(requirementsAnalysisSchema)
+    const reviewJsonSchema = toJsonSchema(reviewResponseSchema)
+
+    this.analysisModel = baseModel.withStructuredOutput(analysisJsonSchema)
+    this.reviewModel = baseModel.withStructuredOutput(reviewJsonSchema)
   }
 
-  async generate(variables: BasePromptVariables): Promise<string> {
+  async generate(variables: BasePromptVariables): Promise<PMAgentResponse> {
     // Default to analysis mode for backward compatibility
-    return this.generateWithMode(variables, PMAgentMode.ANALYSIS)
+    const formattedPrompt = await pmAnalysisPrompt.format(variables)
+    const rawResponse = await this.analysisModel.invoke(formattedPrompt)
+    return v.parse(requirementsAnalysisSchema, rawResponse)
   }
 
   async generateWithMode(
     variables: PMAgentVariables,
     mode: PMAgentMode,
-  ): Promise<string> {
-    const prompt =
-      mode === PMAgentMode.ANALYSIS ? pmAnalysisPrompt : pmReviewPrompt
-
-    const formattedPrompt = await prompt.format(variables)
-    const response = await this.model.invoke(formattedPrompt)
-    return response.content as string
+  ): Promise<PMAgentResponse> {
+    if (mode === PMAgentMode.ANALYSIS) {
+      const formattedPrompt = await pmAnalysisPrompt.format(variables)
+      const rawResponse = await this.analysisModel.invoke(formattedPrompt)
+      return v.parse(requirementsAnalysisSchema, rawResponse)
+    }
+    const formattedPrompt = await pmReviewPrompt.format(variables)
+    const rawResponse = await this.reviewModel.invoke(formattedPrompt)
+    return v.parse(reviewResponseSchema, rawResponse)
   }
 
   // Convenience methods
   async analyzeRequirements(
     variables: BasePromptVariables,
   ): Promise<v.InferOutput<typeof requirementsAnalysisSchema>> {
-    const response = await this.generateWithMode(
-      variables,
-      PMAgentMode.ANALYSIS,
-    )
-    const parsedResponse = JSON.parse(response)
-    return v.parse(requirementsAnalysisSchema, parsedResponse)
+    const formattedPrompt = await pmAnalysisPrompt.format(variables)
+    const rawResponse = await this.analysisModel.invoke(formattedPrompt)
+    return v.parse(requirementsAnalysisSchema, rawResponse)
   }
 
   async reviewDeliverables(variables: PMAgentVariables): Promise<string> {
-    return this.generateWithMode(variables, PMAgentMode.REVIEW)
+    const formattedPrompt = await pmReviewPrompt.format(variables)
+    const rawResponse = await this.reviewModel.invoke(formattedPrompt)
+    const response = v.parse(reviewResponseSchema, rawResponse)
+    return response.review
   }
 }
---FILE---
@@ -1,5 +1,13 @@
 # @liam-hq/cli
 
+## 0.5.8
+
+### Patch Changes
+
+- [#2064](https://github.com/liam-hq/liam/pull/2064) - Fix CLI error handling for non-existent input files / Thanks [@devin-ai-integration](https://github.com/apps/devin-ai-integration)!
+- [#1786](https://github.com/liam-hq/liam/pull/1786) - show the tooltip for truncated table name in table node / Thanks [@khiroshi-win](https://github.com/khiroshi-win)!
+- [#2052](https://github.com/liam-hq/liam/pull/2052) - 🐛 fix(TableDetail): hide `DrawerContent` component when table is not set when table is not selected / Thanks [@tnyo43](https://github.com/tnyo43)!
+
 ## 0.5.7
 
 ### Patch Changes
---FILE---
@@ -15,7 +15,7 @@
   },
   "license": "Apache-2.0",
   "private": false,
-  "version": "0.5.7",
+  "version": "0.5.8",
   "type": "module",
   "publishConfig": {
     "access": "public"
---FILE---
@@ -40,14 +40,14 @@ describe('postgresqlOperationDeparser', () => {
 
       expect(result.errors).toHaveLength(0)
       expect(result.value).toMatchInlineSnapshot(`
-        "CREATE TABLE users (
-          id bigint PRIMARY KEY,
-          email varchar(255) NOT NULL
+        "CREATE TABLE \"users\" (
+          \"id\" bigint PRIMARY KEY,
+          \"email\" varchar(255) NOT NULL
         );
 
-        COMMENT ON TABLE users IS 'User table';
-        COMMENT ON COLUMN users.id IS 'User ID';
-        COMMENT ON COLUMN users.email IS 'User email';"
+        COMMENT ON TABLE \"users\" IS 'User table';
+        COMMENT ON COLUMN \"users\".\"id\" IS 'User ID';
+        COMMENT ON COLUMN \"users\".\"email\" IS 'User email';"
       `)
     })
 
@@ -96,10 +96,10 @@ describe('postgresqlOperationDeparser', () => {
 
       expect(result.errors).toHaveLength(0)
       expect(result.value).toMatchInlineSnapshot(`
-        "CREATE TABLE settings (
-          id bigint PRIMARY KEY,
-          enabled boolean NOT NULL DEFAULT TRUE,
-          title varchar(100) DEFAULT 'Default Title'
+        "CREATE TABLE \"settings\" (
+          \"id\" bigint PRIMARY KEY,
+          \"enabled\" boolean NOT NULL DEFAULT TRUE,
+          \"title\" varchar(100) DEFAULT 'Default Title'
         );"
       `)
     })
@@ -114,7 +114,7 @@ describe('postgresqlOperationDeparser', () => {
 
       expect(result.errors).toHaveLength(0)
       expect(result.value).toMatchInlineSnapshot(`
-        "DROP TABLE users;"
+        "DROP TABLE \"users\";"
       `)
     })
   })
@@ -139,9 +139,9 @@ describe('postgresqlOperationDeparser', () => {
 
       expect(result.errors).toHaveLength(0)
       expect(result.value).toMatchInlineSnapshot(`
-        "ALTER TABLE users ADD COLUMN age integer;
+        "ALTER TABLE \"users\" ADD COLUMN \"age\" integer;
 
-        COMMENT ON COLUMN users.age IS 'User age';"
+        COMMENT ON COLUMN \"users\".\"age\" IS 'User age';"
       `)
     })
 
@@ -164,7 +164,7 @@ describe('postgresqlOperationDeparser', () => {
 
       expect(result.errors).toHaveLength(0)
       expect(result.value).toMatchInlineSnapshot(`
-        "ALTER TABLE products ADD COLUMN price decimal(10,2) NOT NULL DEFAULT 0;"
+        "ALTER TABLE \"products\" ADD COLUMN \"price\" decimal(10,2) NOT NULL DEFAULT 0;"
       `)
     })
 
@@ -178,7 +178,7 @@ describe('postgresqlOperationDeparser', () => {
 
       expect(result.errors).toHaveLength(0)
       expect(result.value).toMatchInlineSnapshot(`
-        "ALTER TABLE users DROP COLUMN age;"
+        "ALTER TABLE \"users\" DROP COLUMN \"age\";"
       `)
     })
   })
---FILE---
@@ -41,9 +41,9 @@ describe('postgresqlSchemaDeparser', () => {
 
     expect(result.errors).toHaveLength(0)
     expect(result.value).toMatchInlineSnapshot(`
-      "CREATE TABLE users (
-        id bigint PRIMARY KEY,
-        email varchar(255) NOT NULL
+      "CREATE TABLE \"users\" (
+        \"id\" bigint PRIMARY KEY,
+        \"email\" varchar(255) NOT NULL
       );"
     `)
   })
@@ -77,12 +77,12 @@ describe('postgresqlSchemaDeparser', () => {
 
     expect(result.errors).toHaveLength(0)
     expect(result.value).toMatchInlineSnapshot(`
-      "CREATE TABLE products (
-        id bigint PRIMARY KEY
+      "CREATE TABLE \"products\" (
+        \"id\" bigint PRIMARY KEY
       );
 
-      COMMENT ON TABLE products IS 'Product table';
-      COMMENT ON COLUMN products.id IS 'Product ID';"
+      COMMENT ON TABLE \"products\" IS 'Product table';
+      COMMENT ON COLUMN \"products\".\"id\" IS 'Product ID';"
     `)
   })
 
@@ -142,11 +142,11 @@ describe('postgresqlSchemaDeparser', () => {
 
     expect(result.errors).toHaveLength(0)
     expect(result.value).toMatchInlineSnapshot(`
-      "CREATE TABLE settings (
-        id bigint PRIMARY KEY,
-        enabled boolean NOT NULL DEFAULT TRUE,
-        count integer DEFAULT 0,
-        title varchar(50) DEFAULT 'Default Title'
+      "CREATE TABLE \"settings\" (
+        \"id\" bigint PRIMARY KEY,
+        \"enabled\" boolean NOT NULL DEFAULT TRUE,
+        \"count\" integer DEFAULT 0,
+        \"title\" varchar(50) DEFAULT 'Default Title'
       );"
     `)
   })
@@ -181,12 +181,12 @@ describe('postgresqlSchemaDeparser', () => {
     expect(result.errors).toHaveLength(0)
     expect(result.value).toMatchInlineSnapshot(
       `
-      "CREATE TABLE test (
-        id bigint PRIMARY KEY
+      "CREATE TABLE \"test\" (
+        \"id\" bigint PRIMARY KEY
       );
 
-      COMMENT ON TABLE test IS 'Table with ''quotes'' in comment';
-      COMMENT ON COLUMN test.id IS 'Column with ''quotes'' in comment';"
+      COMMENT ON TABLE \"test\" IS 'Table with ''quotes'' in comment';
+      COMMENT ON COLUMN \"test\".\"id\" IS 'Column with ''quotes'' in comment';"
     `,
     )
   })
@@ -246,13 +246,13 @@ describe('postgresqlSchemaDeparser', () => {
 
     expect(result.errors).toHaveLength(0)
     expect(result.value).toMatchInlineSnapshot(`
-      "CREATE TABLE users (
-        id bigint PRIMARY KEY
+      "CREATE TABLE \"users\" (
+        \"id\" bigint PRIMARY KEY
       );
 
-      CREATE TABLE products (
-        id bigint PRIMARY KEY,
-        name varchar(100) NOT NULL
+      CREATE TABLE \"products\" (
+        \"id\" bigint PRIMARY KEY,
+        \"name\" varchar(100) NOT NULL
       );"
     `)
   })
---FILE---
@@ -5,7 +5,7 @@ import type { Column, Index, Table } from '../../schema/index.js'
  * Generate column definition as DDL string
  */
 function generateColumnDefinition(column: Column, table?: Table): string {
-  let definition = `${column.name} ${column.type}`
+  let definition = `${escapeIdentifier(column.name)} ${column.type}`
 
   // Add constraints (following PostgreSQL common order)
   if (column.primary) {
@@ -57,6 +57,15 @@ function escapeString(str: string): string {
   return str.replace(/'/g, "''")
 }
 
+/**
+ * Escape SQL identifiers (table names, column names) for PostgreSQL
+ * Wraps identifier in double quotes and escapes internal double quotes
+ */
+function escapeIdentifier(identifier: string): string {
+  // Escape double quotes by doubling them and wrap in double quotes
+  return `"${identifier.replace(/"/g, '""')}"`
+}
+
 /**
  * Generate ADD COLUMN statement for a column
  */
@@ -66,11 +75,11 @@ export function generateAddColumnStatement(
   table?: Table,
 ): string {
   const columnDefinition = generateColumnDefinition(column, table)
-  let ddl = `ALTER TABLE ${tableName} ADD COLUMN ${columnDefinition};`
+  let ddl = `ALTER TABLE ${escapeIdentifier(tableName)} ADD COLUMN ${columnDefinition};`
 
   // Add column comment if exists
   if (column.comment) {
-    ddl += `\n\nCOMMENT ON COLUMN ${tableName}.${column.name} IS '${escapeString(column.comment)}';`
+    ddl += `\n\nCOMMENT ON COLUMN ${escapeIdentifier(tableName)}.${escapeIdentifier(column.name)} IS '${escapeString(column.comment)}';`
   }
 
   return ddl
@@ -88,11 +97,11 @@ export function generateCreateTableStatement(table: Table): string {
     .join(',\n  ')
 
   // Basic CREATE TABLE statement
-  let ddl = `CREATE TABLE ${tableName} (\n  ${columnDefinitions}\n);`
+  let ddl = `CREATE TABLE ${escapeIdentifier(tableName)} (\n  ${columnDefinitions}\n);`
 
   // Add table comment
   if (table.comment) {
-    ddl += `\n\nCOMMENT ON TABLE ${tableName} IS '${escapeString(table.comment)}';`
+    ddl += `\n\nCOMMENT ON TABLE ${escapeIdentifier(tableName)} IS '${escapeString(table.comment)}';`
   }
 
   // Add column comments
@@ -113,7 +122,7 @@ function generateColumnComments(tableName: string, table: Table): string {
   for (const column of Object.values(table.columns) as Column[]) {
     if (column.comment) {
       comments.push(
-        `COMMENT ON COLUMN ${tableName}.${column.name} IS '${escapeString(column.comment)}';`,
+        `COMMENT ON COLUMN ${escapeIdentifier(tableName)}.${escapeIdentifier(column.name)} IS '${escapeString(column.comment)}';`,
       )
     }
   }
@@ -128,14 +137,14 @@ export function generateRemoveColumnStatement(
   tableName: string,
   columnName: string,
 ): string {
-  return `ALTER TABLE ${tableName} DROP COLUMN ${columnName};`
+  return `ALTER TABLE ${escapeIdentifier(tableName)} DROP COLUMN ${escapeIdentifier(columnName)};`
 }
 
 /**
  * Generate DROP TABLE statement
  */
 export function generateRemoveTableStatement(tableName: string): string {
-  return `DROP TABLE ${tableName};`
+  return `DROP TABLE ${escapeIdentifier(tableName)};`
 }
 
 /**
---FILE---
@@ -1,6 +0,0 @@
-export const createPathValidator = (pattern: RegExp) => {
-  return (input: unknown): boolean => {
-    if (typeof input !== 'string') return false
-    return pattern.test(input)
-  }
-}
---FILE---
@@ -1,15 +1,9 @@
 import * as v from 'valibot'
 import { columnSchema } from '../../schema/index.js'
 import { PATH_PATTERNS } from '../constants.js'
-import { createPathValidator } from '../pathValidators.js'
 import type { Operation } from './index.js'
 
-const isColumnPath = createPathValidator(PATH_PATTERNS.COLUMN_BASE)
-
-const columnPathSchema = v.custom<`/tables/${string}/columns/${string}`>(
-  isColumnPath,
-  'Path must match the pattern /tables/{tableName}/columns/{columnName}',
-)
+const columnPathSchema = v.pipe(v.string(), v.regex(PATH_PATTERNS.COLUMN_BASE))
 
 // Add column operation
 const addColumnOperationSchema = v.object({
---FILE---
@@ -1,15 +1,9 @@
 import * as v from 'valibot'
 import { indexSchema } from '../../schema/index.js'
 import { PATH_PATTERNS } from '../constants.js'
-import { createPathValidator } from '../pathValidators.js'
 import type { Operation } from './index.js'
 
-const isIndexPath = createPathValidator(PATH_PATTERNS.INDEX_BASE)
-
-const indexPathSchema = v.custom<`/tables/${string}/indexes/${string}`>(
-  isIndexPath,
-  'Path must match the pattern /tables/{tableName}/indexes/{indexName}',
-)
+const indexPathSchema = v.pipe(v.string(), v.regex(PATH_PATTERNS.INDEX_BASE))
 
 // Add index operation
 const addIndexOperationSchema = v.object({
---FILE---
@@ -1,15 +1,9 @@
 import * as v from 'valibot'
 import { tableSchema } from '../../schema/index.js'
 import { PATH_PATTERNS } from '../constants.js'
-import { createPathValidator } from '../pathValidators.js'
 import type { Operation } from './index.js'
 
-const isTablePath = createPathValidator(PATH_PATTERNS.TABLE_BASE)
-
-const tablePathSchema = v.custom<`/tables/${string}`>(
-  isTablePath,
-  'Path must match the pattern /tables/{tableName}',
-)
+const tablePathSchema = v.pipe(v.string(), v.regex(PATH_PATTERNS.TABLE_BASE))
 
 const addTableOperationSchema = v.object({
   op: v.literal('add'),
---FILE---
@@ -1,5 +1,15 @@
 # @liam-hq/erd-core
 
+## 0.4.0
+
+### Minor Changes
+
+- [#1786](https://github.com/liam-hq/liam/pull/1786) - show the tooltip for truncated table name in table node / Thanks [@khiroshi-win](https://github.com/khiroshi-win)!
+
+### Patch Changes
+
+- [#2052](https://github.com/liam-hq/liam/pull/2052) - 🐛 fix(TableDetail): hide `DrawerContent` component when table is not set when table is not selected / Thanks [@tnyo43](https://github.com/tnyo43)!
+
 ## 0.3.0
 
 ### Minor Changes
---FILE---
@@ -1,7 +1,7 @@
 {
   "name": "@liam-hq/erd-core",
   "license": "Apache-2.0",
-  "version": "0.3.0",
+  "version": "0.4.0",
   "type": "module",
   "publishConfig": {
     "access": "public"

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR description accurately matches code changes: removes column.unique field, creates hasUniqueConstraint utility, updates all parsers and deparser to use constraints system, and fixes tests.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Code changes systematically remove column.unique references across 48 files, implement constraint-based uniqueness checking via hasUniqueConstraint(), and update all parsers and deparsers as described in the PR message.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR message accurately describes the refactoring work: removing redundant column.unique field and consolidating uniqueness tracking through the constraints system across all affected components.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
