# PR Annotation: 3112609054

## 📊 PR Metadata

- **PR ID:** 3112609054
- **PR Number:** #1864
- **Agent:** Devin
- **Task Type:** Feature
- **GitHub URL:** https://github.com/liam-hq/liam/pull/1864

## 📈 Code Change Statistics

- **Files Changed:** 45
  - Source files: 34
  - Test files: 0
  - Doc files: 2
  - Config files: 9
- **Lines:** +128 / -131 (total churn: 259)
- **File types:** .ts:29|.yml:3|.yaml:3|.md:2|.jsonc:2

---

## 📝 PR Title

```
feat: migrate @liam-hq/jobs package to frontend/internal-packages
```

## 📄 PR Description (Body)

```
# Migrate @liam-hq/jobs package to frontend/internal-packages

This PR migrates the `@liam-hq/jobs` package from `frontend/packages/jobs` to `frontend/internal-packages/jobs` as part of the package reorganization outlined in issue #1077.

## Changes Made

- **Package Migration**: Moved `frontend/packages/jobs` to `frontend/internal-packages/jobs`
- **Workflow Updates**: Updated GitHub workflow files to reference the new package location:
  - `.github/workflows/trigger_dev_staging.yml`
  - `.github/workflows/trigger_dev_production.yml`
  - `.github/workflows/prompt-test.yml`
- **Configuration Updates**: Updated knip configuration for new package location
- **Documentation Updates**: Updated path references in `.clinerules/general.md`
- **Package Script Fix**: Updated postinstall script path for new directory structure
- **Fixture Updates**: Updated fixture files in prompt-test package to reference new paths
- **Workspace**: Regenerated `pnpm-lock.yaml` to reflect workspace changes

## Testing

- ✅ Package workspace configuration verified
- ✅ All path references updated correctly
- ✅ Workspace dependencies resolve correctly
- ✅ Local lint checks pass
- ✅ Postinstall script works with corrected relative path

## Related

- Addresses issue #1077
- Part of the package reorganization to separate public packages from internal packages
- Link to Devin run: https://app.devin.ai/sessions/55e38f89f3cf43c8a5d5077dc2d72556
- Requested by: hirotaka.miyagi@route06.co.jp

This migration maintains all existing functionality while organizing packages according to their intended visibility (public vs internal).

```

---

## 📁 Files Changed

.clinerules/general.md|.github/workflows/prompt-test.yml|.github/workflows/trigger_dev_production.yml|.github/workflows/trigger_dev_staging.yml|frontend/internal-packages/jobs/.gitignore|frontend/internal-packages/jobs/biome.jsonc|frontend/internal-packages/jobs/eslint.config.mjs|frontend/internal-packages/jobs/package.json|frontend/internal-packages/jobs/src/constants.ts|frontend/internal-packages/jobs/src/functions/getInstallationIdFromRepositoryId.ts|frontend/internal-packages/jobs/src/functions/langfuseLangchainHandler.ts|frontend/internal-packages/jobs/src/functions/processCreateKnowledgeSuggestion.ts|frontend/internal-packages/jobs/src/functions/processGenerateDocsSuggestion.ts|frontend/internal-packages/jobs/src/functions/processGenerateSchemaOverride.ts|frontend/internal-packages/jobs/src/functions/processRepositoryAnalysis.ts|frontend/internal-packages/jobs/src/index.ts|frontend/internal-packages/jobs/src/libs/supabase.ts|frontend/internal-packages/jobs/src/prompts/generateDocsSuggestion/docsSuggestionSchema.ts|frontend/internal-packages/jobs/src/prompts/generateDocsSuggestion/generateDocsSuggestion.ts|frontend/internal-packages/jobs/src/prompts/generateReview/generateReview.ts|frontend/internal-packages/jobs/src/prompts/generateReview/index.ts|frontend/internal-packages/jobs/src/prompts/generateReview/reviewSchema.ts|frontend/internal-packages/jobs/src/prompts/generateSchemaOverride/generateSchemaOverride.ts|frontend/internal-packages/jobs/src/prompts/index.ts|frontend/internal-packages/jobs/src/tasks/review/generateReview.ts|frontend/internal-packages/jobs/src/tasks/review/index.ts|frontend/internal-packages/jobs/src/tasks/review/postComment.ts|frontend/internal-packages/jobs/src/tasks/review/savePullRequest.ts|frontend/internal-packages/jobs/src/tasks/review/saveReview.ts|frontend/internal-packages/jobs/src/trigger/flow.md|frontend/internal-packages/jobs/src/trigger/helloworld.ts|frontend/internal-packages/jobs/src/trigger/jobs.ts|frontend/internal-packages/jobs/src/types/index.ts|frontend/internal-packages/jobs/src/utils/categoryUtils.ts|frontend/internal-packages/jobs/src/utils/githubFileUtils.ts|frontend/internal-packages/jobs/src/utils/schemaUtils.ts|frontend/internal-packages/jobs/trigger.config.ts|frontend/internal-packages/jobs/tsconfig.json|frontend/internal-packages/jobs/vitest.config.ts|frontend/packages/jobs/.env|frontend/packages/jobs/.env.local|frontend/packages/prompt-test/src/fixtures/github.com/liam-hq/liam/pull/1033/fixture.yaml|frontend/packages/prompt-test/src/fixtures/github.com/liam-hq/liam/pull/1105/fixture.yaml|knip.jsonc|pnpm-lock.yaml

---

## 🔧 Code Patches (Full Diffs)

@@ -51,7 +51,7 @@ Follow these rules when you write code:
   const data = parse(UserSchema, await response.json());
   ```
 
-- Rule: Use database types from `@liam-hq/db/supabase/database.types` for database entities in `frontend/apps/app/**/*.ts{,x}` and `frontend/packages/jobs/**/*.ts`. This ensures type safety and consistency with the database schema:
+- Rule: Use database types from `@liam-hq/db/supabase/database.types` for database entities in `frontend/apps/app/**/*.ts{,x}` and `frontend/internal-packages/jobs/**/*.ts`. This ensures type safety and consistency with the database schema:
 
   ```typescript
   // Avoid defining database types manually
---FILE---
@@ -3,7 +3,7 @@ on:
   pull_request:
     paths:
       - ".github/workflows/prompt-test.yml"
-      - "frontend/packages/jobs/**"
+      - "frontend/internal-packages/jobs/**"
       - "frontend/packages/prompt-test/**"
 
 jobs:
---FILE---
@@ -5,7 +5,7 @@ on:
       - main
     paths:
       - .github/workflows/trigger_dev_production.yml
-      - frontend/packages/jobs/**
+      - frontend/internal-packages/jobs/**
       - frontend/packages/db-structure/**
       - frontend/packages/github/**
       - frontend/packages/db/**
---FILE---
@@ -5,7 +5,7 @@ on:
       - staging
     paths:
       - .github/workflows/trigger_dev_staging.yml
-      - frontend/packages/jobs/**
+      - frontend/internal-packages/jobs/**
       - frontend/packages/db-structure/**
       - frontend/packages/github/**
       - frontend/packages/db/**
---FILE---
@@ -49,7 +49,7 @@
     "lint:biome": "biome check .",
     "lint:eslint": "eslint .",
     "lint:tsc": "tsc --noEmit",
-    "postinstall": "cp ../db-structure/node_modules/@ruby/prism/src/prism.wasm prism.wasm",
+    "postinstall": "cp ../../packages/db-structure/node_modules/@ruby/prism/src/prism.wasm prism.wasm",
     "test": "vitest --watch=false --passWithNoTests",
     "trigger:dev": "trigger dev"
   }
---FILE---
@@ -20,7 +20,7 @@ const triggerProjectId = process.env.TRIGGER_PROJECT_ID || 'project-id'
 const __filename = fileURLToPath(import.meta.url)
 const __dirname = dirname(__filename)
 
-// Project root directory (3 levels up from trigger.config.ts in frontend/packages/jobs)
+// Project root directory (3 levels up from trigger.config.ts in frontend/internal-packages/jobs)
 const rootDir = resolve(__dirname, '../../..')
 
 // Find Prisma WASM files using glob patterns relative to the project root
---FILE---
@@ -1 +0,0 @@
-../../../.env
\ No newline at end of file
---FILE---
@@ -1 +0,0 @@
-../../../.env.local
\ No newline at end of file
---FILE---
@@ -1185,7 +1185,7 @@ vars:
     patch: "@@ -181,7 +181,7 @@ export const updateFileContent = async (\n   sha:
       string,\n   message: string,\n   installationId: number,\n-  branch = 'tmp-knowledge-suggestion',\n+
       \ branch: string,\n ): Promise<boolean> => {\n   const [owner, repo] = repositoryFullName.split('/')\n "
-  - filename: frontend/packages/jobs/src/functions/processCreateKnowledgeSuggestion.ts
+  - filename: frontend/internal-packages/jobs/src/functions/processCreateKnowledgeSuggestion.ts
     status: modified
     changes: 1
     patch: "@@ -77,6 +77,7 @@ export const processCreateKnowledgeSuggestion = async
---FILE---
@@ -1147,7 +1147,7 @@ vars:
        ): Promise<boolean> => {
        const [owner, repo] = repositoryFullName.split('/')
 
-  - filename: frontend/packages/jobs/src/functions/processCreateKnowledgeSuggestion.ts
+  - filename: frontend/internal-packages/jobs/src/functions/processCreateKnowledgeSuggestion.ts
     status: modified
     changes: 1
     patch: |-
---FILE---
@@ -12,14 +12,14 @@
   "ignore": [
     // - config files
     "frontend/turbo/generators/config.ts",
-    "frontend/packages/jobs/trigger.config.ts",
+    "frontend/internal-packages/jobs/trigger.config.ts",
     "frontend/apps/docs/source.config.ts",
     // - Generated files may contain unused exports
     "frontend/packages/db/supabase/database.types.ts",
     // - Script for workaround
     "frontend/apps/app/scripts/install-prisma-internals.mjs",
     // - Script file which is read from trigger.config.ts
-    "frontend/packages/jobs/src/trigger/jobs.ts",
+    "frontend/internal-packages/jobs/src/trigger/jobs.ts",
     // - Next.js special files
     "frontend/apps/docs/app/docs/sitemap.ts",
     "frontend/apps/app/next.config.ts",
---FILE---
@@ -104,7 +104,7 @@ importers:
         version: link:../../packages/github
       '@liam-hq/jobs':
         specifier: workspace:*
-        version: link:../../packages/jobs
+        version: link:../../internal-packages/jobs
       '@liam-hq/ui':
         specifier: workspace:*
         version: link:../../packages/ui
@@ -113,7 +113,7 @@ importers:
         version: 0.9.4(@valibot/to-json-schema@1.2.0(valibot@1.1.0(typescript@5.8.3)))(effect@3.16.3)(openapi-types@12.1.3)(react@18.3.1)(valibot@1.1.0(typescript@5.8.3))(zod@3.23.8)
       '@next/third-parties':
         specifier: 15.3.2
-        version: 15.3.2(next@15.3.2(@opentelemetry/api@1.9.0)(@playwright/test@1.52.0)(react-dom@18.3.1(react@18.3.1))(react@18.3.1))(react@18.3.1)
+        version: 15.3.2(next@15.3.2(@babel/core@7.27.4)(@opentelemetry/api@1.9.0)(@playwright/test@1.52.0)(react-dom@18.3.1(react@18.3.1))(react@18.3.1))(react@18.3.1)
       '@octokit/auth-app':
         specifier: 7.2.1
         version: 7.2.1
@@ -122,7 +122,7 @@ importers:
         version: 21.1.1
       '@sentry/nextjs':
         specifier: '9'
-        version: 9.24.0(@opentelemetry/context-async-hooks@1.30.1(@opentelemetry/api@1.9.0))(@opentelemetry/core@1.30.1(@opentelemetry/api@1.9.0))(@opentelemetry/instrumentation@0.57.2(@opentelemetry/api@1.9.0))(@opentelemetry/sdk-trace-base@1.30.1(@opentelemetry/api@1.9.0))(next@15.3.2(@opentelemetry/api@1.9.0)(@playwright/test@1.52.0)(react-dom@18.3.1(react@18.3.1))(react@18.3.1))(react@18.3.1)(webpack@5.99.9(esbuild@0.25.4))
+        version: 9.24.0(@opentelemetry/context-async-hooks@1.30.1(@opentelemetry/api@1.9.0))(@opentelemetry/core@1.30.1(@opentelemetry/api@1.9.0))(@opentelemetry/sdk-trace-base@1.30.1(@opentelemetry/api@1.9.0))(next@15.3.2(@babel/core@7.27.4)(@opentelemetry/api@1.9.0)(@playwright/test@1.52.0)(react-dom@18.3.1(react@18.3.1))(react@18.3.1))(react@18.3.1)(webpack@5.99.9(esbuild@0.25.4))
       '@trigger.dev/build':
         specifier: 3.3.17
         version: 3.3.17(typescript@5.8.3)
@@ -134,7 +134,7 @@ importers:
         version: 15.5.13
       '@vercel/otel':
         specifier: 1.12.0
-        version: 1.12.0(@opentelemetry/api@1.9.0)(@opentelemetry/instrumentation@0.57.2(@opentelemetry/api@1.9.0))(@opentelemetry/resources@1.30.1(@opentelemetry/api@1.9.0))(@opentelemetry/sdk-metrics@1.30.1(@opentelemetry/api@1.9.0))(@opentelemetry/sdk-trace-base@1.30.1(@opentelemetry/api@1.9.0))
+        version: 1.12.0(@opentelemetry/api@1.9.0)(@opentelemetry/resources@1.30.1(@opentelemetry/api@1.9.0))(@opentelemetry/sdk-metrics@1.30.1(@opentelemetry/api@1.9.0))(@opentelemetry/sdk-trace-base@1.30.1(@opentelemetry/api@1.9.0))
       ai:
         specifier: 4.3.15
         version: 4.3.15(react@18.3.1)(zod@3.23.8)
@@ -158,7 +158,7 @@ importers:
         version: 3.1.1
       flags:
         specifier: 4.0.0
-        version: 4.0.0(@opentelemetry/api@1.9.0)(next@15.3.2(@opentelemetry/api@1.9.0)(@playwright/test@1.52.0)(react-dom@18.3.1(react@18.3.1))(react@18.3.1))(react-dom@18.3.1(react@18.3.1))(react@18.3.1)
+        version: 4.0.0(@opentelemetry/api@1.9.0)(next@15.3.2(@babel/core@7.27.4)(@opentelemetry/api@1.9.0)(@playwright/test@1.52.0)(react-dom@18.3.1(react@18.3.1))(react@18.3.1))(react-dom@18.3.1(react@18.3.1))(react@18.3.1)
       langfuse-vercel:
         specifier: 3.37.2
         version: 3.37.2(ai@4.3.15(react@18.3.1)(zod@3.23.8))
@@ -246,13 +246,13 @@ importers:
         version: link:../../packages/ui
       '@next/third-parties':
         specifier: 15.3.2
-        version: 15.3.2(next@15.3.2(@opentelemetry/api@1.9.0)(@playwright/test@1.52.0)(react-dom@18.3.1(react@18.3.1))(react@18.3.1))(react@18.3.1)
+        version: 15.3.2(next@15.3.2(@babel/core@7.27.4)(@opentelemetry/api@1.9.0)(@playwright/test@1.52.0)(react-dom@18.3.1(react@18.3.1))(react@18.3.1))(react@18.3.1)
       '@rive-app/react-canvas':
         specifier: 4.20.1
         version: 4.20.1(react@18.3.1)
       '@sentry/nextjs':
         specifier: '9'
-        version: 9.24.0(@opentelemetry/context-async-hooks@1.30.1(@opentelemetry/api@1.9.0))(@opentelemetry/core@1.30.1(@opentelemetry/api@1.9.0))(@opentelemetry/instrumentation@0.57.2(@opentelemetry/api@1.9.0))(@opentelemetry/sdk-trace-base@1.30.1(@opentelemetry/api@1.9.0))(next@15.3.2(@opentelemetry/api@1.9.0)(@playwright/test@1.52.0)(react-dom@18.3.1(react@18.3.1))(react@18.3.1))(react@18.3.1)(webpack@5.99.9)
+        version: 9.24.0(@opentelemetry/context-async-hooks@1.30.1(@opentelemetry/api@1.9.0))(@opentelemetry/core@1.30.1(@opentelemetry/api@1.9.0))(@opentelemetry/instrumentation@0.57.2(@opentelemetry/api@1.9.0))(@opentelemetry/sdk-trace-base@1.30.1(@opentelemetry/api@1.9.0))(next@15.3.2(@babel/core@7.27.4)(@opentelemetry/api@1.9.0)(@playwright/test@1.52.0)(react-dom@18.3.1(react@18.3.1))(react@18.3.1))(react@18.3.1)(webpack@5.99.9)
       clsx:
         specifier: 2.1.1
         version: 2.1.1
@@ -261,16 +261,16 @@ importers:
         version: 4.1.0
       fumadocs-core:
         specifier: 15.3.1
-        version: 15.3.1(@types/react@18.3.23)(next@15.3.2(@opentelemetry/api@1.9.0)(@playwright/test@1.52.0)(react-dom@18.3.1(react@18.3.1))(react@18.3.1))(react-dom@18.3.1(react@18.3.1))(react@18.3.1)
+        version: 15.3.1(@types/react@18.3.23)(next@15.3.2(@babel/core@7.27.4)(@opentelemetry/api@1.9.0)(@playwright/test@1.52.0)(react-dom@18.3.1(react@18.3.1))(react@18.3.1))(react-dom@18.3.1(react@18.3.1))(react@18.3.1)
       fumadocs-docgen:
         specifier: 2.0.0
         version: 2.0.0
       fumadocs-mdx:
         specifier: 11.6.3
-        version: 11.6.3(acorn@8.14.1)(fumadocs-core@15.3.1(@types/react@18.3.23)(next@15.3.2(@opentelemetry/api@1.9.0)(@playwright/test@1.52.0)(react-dom@18.3.1(react@18.3.1))(react@18.3.1))(react-dom@18.3.1(react@18.3.1))(react@18.3.1))(next@15.3.2(@opentelemetry/api@1.9.0)(@playwright/test@1.52.0)(react-dom@18.3.1(react@18.3.1))(react@18.3.1))
+        version: 11.6.3(acorn@8.14.1)(fumadocs-core@15.3.1(@types/react@18.3.23)(next@15.3.2(@babel/core@7.27.4)(@opentelemetry/api@1.9.0)(@playwright/test@1.52.0)(react-dom@18.3.1(react@18.3.1))(react@18.3.1))(react-dom@18.3.1(react@18.3.1))(react@18.3.1))(next@15.3.2(@babel/core@7.27.4)(@opentelemetry/api@1.9.0)(@playwright/test@1.52.0)(react-dom@18.3.1(react@18.3.1))(react@18.3.1))
       fumadocs-ui:
         specifier: 15.3.1
-        version: 15.3.1(@types/react-dom@18.3.7(@types/react@18.3.23))(@types/react@18.3.23)(next@15.3.2(@opentelemetry/api@1.9.0)(@playwright/test@1.52.0)(react-dom@18.3.1(react@18.3.1))(react@18.3.1))(react-dom@18.3.1(react@18.3.1))(react@18.3.1)(tailwindcss@4.1.8)
+        version: 15.3.1(@types/react-dom@18.3.7(@types/react@18.3.23))(@types/react@18.3.23)(next@15.3.2(@babel/core@7.27.4)(@opentelemetry/api@1.9.0)(@playwright/test@1.52.0)(react-dom@18.3.1(react@18.3.1))(react@18.3.1))(react-dom@18.3.1(react@18.3.1))(react@18.3.1)(tailwindcss@4.1.8)
       lucide-react:
         specifier: 0.511.0
         version: 0.511.0(react@18.3.1)
@@ -367,6 +367,97 @@ importers:
         specifier: workspace:*
         version: link:../configs
 
+  frontend/internal-packages/jobs:
+    dependencies:
+      '@langchain/core':
+        specifier: 0.3.56
+        version: 0.3.56(openai@4.104.0(ws@8.18.2)(zod@3.23.8))
+      '@langchain/openai':
+        specifier: 0.5.10
+        version: 0.5.10(@langchain/core@0.3.56(openai@4.104.0(ws@8.18.2)(zod@3.23.8)))(ws@8.18.2)
+      '@liam-hq/db':
+        specifier: workspace:*
+        version: link:../../packages/db
+      '@liam-hq/db-structure':
+        specifier: workspace:*
+        version: link:../../packages/db-structure
+      '@liam-hq/github':
+        specifier: workspace:*
+        version: link:../../packages/github
+      '@octokit/auth-app':
+        specifier: 7.2.1
+        version: 7.2.1
+      '@octokit/rest':
+        specifier: 21.1.1
+        version: 21.1.1
+      '@sentry/node':
+        specifier: 9.19.0
+        version: 9.19.0
+      '@trigger.dev/build':
+        specifier: 3.3.17
+        version: 3.3.17(typescript@5.8.3)
+      '@trigger.dev/sdk':
+        specifier: 3.3.17
+        version: 3.3.17(zod@3.23.8)
+      '@valibot/to-json-schema':
+        specifier: 1.2.0
+        version: 1.2.0(valibot@1.1.0(typescript@5.8.3))
+      langfuse-langchain:
+        specifier: 3.37.2
+        version: 3.37.2(langchain@0.3.27(@langchain/core@0.3.56(openai@4.104.0(ws@8.18.2)(zod@3.23.8)))(axios@1.9.0)(cheerio@1.0.0)(handlebars@4.7.8)(openai@4.104.0(ws@8.18.2)(zod@3.23.8))(ws@8.18.2))
+      minimatch:
+        specifier: 10.0.1
+        version: 10.0.1
+      uuid:
+        specifier: 11.1.0
+        version: 11.1.0
+      valibot:
+        specifier: 1.1.0
+        version: 1.1.0(typescript@5.8.3)
+      yaml:
+        specifier: 2.8.0
+        version: 2.8.0
+    devDependencies:
+      '@biomejs/biome':
+        specifier: 1.9.4
+        version: 1.9.4
+      '@liam-hq/configs':
+        specifier: workspace:*
+        version: link:../configs
+      '@sentry/esbuild-plugin':
+        specifier: 3.4.0
+        version: 3.4.0
+      '@types/json-schema':
+        specifier: 7.0.15
+        version: 7.0.15
+      '@types/node':
+        specifier: 22.15.19
+        version: 22.15.19
+      '@types/uuid':
+        specifier: 10.0.0
+        version: 10.0.0
+      dotenv:
+        specifier: 16.5.0
+        version: 16.5.0
+      eslint:
+        specifier: 9.27.0
+        version: 9.27.0(jiti@2.4.2)
+      glob:
+        specifier: 11.0.2
+        version: 11.0.2
+      json-schema:
+        specifier: 0.4.0
+        version: 0.4.0
+      trigger.dev:
+        specifier: 3.3.17
+        version: 3.3.17(typescript@5.8.3)
+      typescript:
+        specifier: 5.8.3
+        version: 5.8.3
+      vitest:
+        specifier: 3.1.3
+        version: 3.1.3(@edge-runtime/vm@3.2.0)(@types/debug@4.1.12)(@types/node@22.15.19)(jiti@2.4.2)(lightningcss@1.30.1)(terser@5.40.0)(tsx@4.19.4)(yaml@2.8.0)
+
   frontend/internal-packages/mcp-server:
     dependencies:
       '@modelcontextprotocol/sdk':
@@ -718,97 +809,6 @@ importers:
         specifier: 3.1.3
         version: 3.1.3(@edge-runtime/vm@3.2.0)(@types/debug@4.1.12)(@types/node@22.15.19)(jiti@2.4.2)(lightningcss@1.30.1)(terser@5.40.0)(tsx@4.19.4)(yaml@2.8.0)
 
-  frontend/packages/jobs:
-    dependencies:
-      '@langchain/core':
-        specifier: 0.3.56
-        version: 0.3.56(openai@4.104.0(ws@8.18.2)(zod@3.23.8))
-      '@langchain/openai':
-        specifier: 0.5.10
-        version: 0.5.10(@langchain/core@0.3.56(openai@4.104.0(ws@8.18.2)(zod@3.23.8)))(ws@8.18.2)
-      '@liam-hq/db':
-        specifier: workspace:*
-        version: link:../db
-      '@liam-hq/db-structure':
-        specifier: workspace:*
-        version: link:../db-structure
-      '@liam-hq/github':
-        specifier: workspace:*
-        version: link:../github
-      '@octokit/auth-app':
-        specifier: 7.2.1
-        version: 7.2.1
-      '@octokit/rest':
-        specifier: 21.1.1
-        version: 21.1.1
-      '@sentry/node':
-        specifier: 9.19.0
-        version: 9.19.0
-      '@trigger.dev/build':
-        specifier: 3.3.17
-        version: 3.3.17(typescript@5.8.3)
-      '@trigger.dev/sdk':
-        specifier: 3.3.17
-        version: 3.3.17(zod@3.23.8)
-      '@valibot/to-json-schema':
-        specifier: 1.2.0
-        version: 1.2.0(valibot@1.1.0(typescript@5.8.3))
-      langfuse-langchain:
-        specifier: 3.37.2
-        version: 3.37.2(langchain@0.3.27(@langchain/core@0.3.56(openai@4.104.0(ws@8.18.2)(zod@3.23.8)))(axios@1.9.0)(cheerio@1.0.0)(handlebars@4.7.8)(openai@4.104.0(ws@8.18.2)(zod@3.23.8))(ws@8.18.2))
-      minimatch:
-        specifier: 10.0.1
-        version: 10.0.1
-      uuid:
-        specifier: 11.1.0
-        version: 11.1.0
-      valibot:
-        specifier: 1.1.0
-        version: 1.1.0(typescript@5.8.3)
-      yaml:
-        specifier: 2.8.0
-        version: 2.8.0
-    devDependencies:
-      '@biomejs/biome':
-        specifier: 1.9.4
-        version: 1.9.4
-      '@liam-hq/configs':
-        specifier: workspace:*
-        version: link:../../internal-packages/configs
-      '@sentry/esbuild-plugin':
-        specifier: 3.4.0
-        version: 3.4.0
-      '@types/json-schema':
-        specifier: 7.0.15
-        version: 7.0.15
-      '@types/node':
-        specifier: 22.15.19
-        version: 22.15.19
-      '@types/uuid':
-        specifier: 10.0.0
-        version: 10.0.0
-      dotenv:
-        specifier: 16.5.0
-        version: 16.5.0
-      eslint:
-        specifier: 9.27.0
-        version: 9.27.0(jiti@2.4.2)
-      glob:
-        specifier: 11.0.2
-        version: 11.0.2
-      json-schema:
-        specifier: 0.4.0
-        version: 0.4.0
-      trigger.dev:
-        specifier: 3.3.17
-        version: 3.3.17(typescript@5.8.3)
-      typescript:
-        specifier: 5.8.3
-        version: 5.8.3
-      vitest:
-        specifier: 3.1.3
-        version: 3.1.3(@edge-runtime/vm@3.2.0)(@types/debug@4.1.12)(@types/node@22.15.19)(jiti@2.4.2)(lightningcss@1.30.1)(terser@5.40.0)(tsx@4.19.4)(yaml@2.8.0)
-
   frontend/packages/prompt-test:
     devDependencies:
       '@biomejs/biome':
@@ -822,7 +822,7 @@ importers:
         version: link:../../internal-packages/configs
       '@liam-hq/jobs':
         specifier: workspace:*
-        version: link:../jobs
+        version: link:../../internal-packages/jobs
       dotenv:
         specifier: 16.5.0
         version: 16.5.0
@@ -14611,7 +14611,7 @@ snapshots:
   '@next/swc-win32-x64-msvc@15.3.2':
     optional: true
 
-  '@next/third-parties@15.3.2(next@15.3.2(@opentelemetry/api@1.9.0)(@playwright/test@1.52.0)(react-dom@18.3.1(react@18.3.1))(react@18.3.1))(react@18.3.1)':
+  '@next/third-parties@15.3.2(next@15.3.2(@babel/core@7.27.4)(@opentelemetry/api@1.9.0)(@playwright/test@1.52.0)(react-dom@18.3.1(react@18.3.1))(react@18.3.1))(react@18.3.1)':
     dependencies:
       next: 15.3.2(@babel/core@7.27.4)(@opentelemetry/api@1.9.0)(@playwright/test@1.52.0)(react-dom@18.3.1(react@18.3.1))(react@18.3.1)
       react: 18.3.1
@@ -15326,7 +15326,7 @@ snapshots:
       '@opentelemetry/api': 1.9.0
       '@opentelemetry/api-logs': 0.52.1
       '@types/shimmer': 1.2.0
-      import-in-the-middle: 1.11.0
+      import-in-the-middle: 1.14.0
       require-in-the-middle: 7.5.2
       semver: 7.7.2
       shimmer: 1.2.1
@@ -16691,7 +16691,7 @@ snapshots:
       - encoding
       - supports-color
 
-  '@sentry/nextjs@9.24.0(@opentelemetry/context-async-hooks@1.30.1(@opentelemetry/api@1.9.0))(@opentelemetry/core@1.30.1(@opentelemetry/api@1.9.0))(@opentelemetry/instrumentation@0.57.2(@opentelemetry/api@1.9.0))(@opentelemetry/sdk-trace-base@1.30.1(@opentelemetry/api@1.9.0))(next@15.3.2(@opentelemetry/api@1.9.0)(@playwright/test@1.52.0)(react-dom@18.3.1(react@18.3.1))(react@18.3.1))(react@18.3.1)(webpack@5.99.9(esbuild@0.25.4))':
+  '@sentry/nextjs@9.24.0(@opentelemetry/context-async-hooks@1.30.1(@opentelemetry/api@1.9.0))(@opentelemetry/core@1.30.1(@opentelemetry/api@1.9.0))(@opentelemetry/instrumentation@0.57.2(@opentelemetry/api@1.9.0))(@opentelemetry/sdk-trace-base@1.30.1(@opentelemetry/api@1.9.0))(next@15.3.2(@babel/core@7.27.4)(@opentelemetry/api@1.9.0)(@playwright/test@1.52.0)(react-dom@18.3.1(react@18.3.1))(react@18.3.1))(react@18.3.1)(webpack@5.99.9)':
     dependencies:
       '@opentelemetry/api': 1.9.0
       '@opentelemetry/semantic-conventions': 1.34.0
@@ -16702,7 +16702,7 @@ snapshots:
       '@sentry/opentelemetry': 9.24.0(@opentelemetry/api@1.9.0)(@opentelemetry/context-async-hooks@1.30.1(@opentelemetry/api@1.9.0))(@opentelemetry/core@1.30.1(@opentelemetry/api@1.9.0))(@opentelemetry/instrumentation@0.57.2(@opentelemetry/api@1.9.0))(@opentelemetry/sdk-trace-base@1.30.1(@opentelemetry/api@1.9.0))(@opentelemetry/semantic-conventions@1.34.0)
       '@sentry/react': 9.24.0(react@18.3.1)
       '@sentry/vercel-edge': 9.24.0
-      '@sentry/webpack-plugin': 3.5.0(webpack@5.99.9(esbuild@0.25.4))
+      '@sentry/webpack-plugin': 3.5.0(webpack@5.99.9)
       chalk: 3.0.0
       next: 15.3.2(@babel/core@7.27.4)(@opentelemetry/api@1.9.0)(@playwright/test@1.52.0)(react-dom@18.3.1(react@18.3.1))(react@18.3.1)
       resolve: 1.22.8
@@ -16718,7 +16718,7 @@ snapshots:
       - supports-color
       - webpack
 
-  '@sentry/nextjs@9.24.0(@opentelemetry/context-async-hooks@1.30.1(@opentelemetry/api@1.9.0))(@opentelemetry/core@1.30.1(@opentelemetry/api@1.9.0))(@opentelemetry/instrumentation@0.57.2(@opentelemetry/api@1.9.0))(@opentelemetry/sdk-trace-base@1.30.1(@opentelemetry/api@1.9.0))(next@15.3.2(@opentelemetry/api@1.9.0)(@playwright/test@1.52.0)(react-dom@18.3.1(react@18.3.1))(react@18.3.1))(react@18.3.1)(webpack@5.99.9)':
+  '@sentry/nextjs@9.24.0(@opentelemetry/context-async-hooks@1.30.1(@opentelemetry/api@1.9.0))(@opentelemetry/core@1.30.1(@opentelemetry/api@1.9.0))(@opentelemetry/sdk-trace-base@1.30.1(@opentelemetry/api@1.9.0))(next@15.3.2(@babel/core@7.27.4)(@opentelemetry/api@1.9.0)(@playwright/test@1.52.0)(react-dom@18.3.1(react@18.3.1))(react@18.3.1))(react@18.3.1)(webpack@5.99.9(esbuild@0.25.4))':
     dependencies:
       '@opentelemetry/api': 1.9.0
       '@opentelemetry/semantic-conventions': 1.34.0
@@ -16729,7 +16729,7 @@ snapshots:
       '@sentry/opentelemetry': 9.24.0(@opentelemetry/api@1.9.0)(@opentelemetry/context-async-hooks@1.30.1(@opentelemetry/api@1.9.0))(@opentelemetry/core@1.30.1(@opentelemetry/api@1.9.0))(@opentelemetry/instrumentation@0.57.2(@opentelemetry/api@1.9.0))(@opentelemetry/sdk-trace-base@1.30.1(@opentelemetry/api@1.9.0))(@opentelemetry/semantic-conventions@1.34.0)
       '@sentry/react': 9.24.0(react@18.3.1)
       '@sentry/vercel-edge': 9.24.0
-      '@sentry/webpack-plugin': 3.5.0(webpack@5.99.9)
+      '@sentry/webpack-plugin': 3.5.0(webpack@5.99.9(esbuild@0.25.4))
       chalk: 3.0.0
       next: 15.3.2(@babel/core@7.27.4)(@opentelemetry/api@1.9.0)(@playwright/test@1.52.0)(react-dom@18.3.1(react@18.3.1))(react@18.3.1)
       resolve: 1.22.8
@@ -18270,10 +18270,9 @@ snapshots:
       - rollup
       - supports-color
 
-  '@vercel/otel@1.12.0(@opentelemetry/api@1.9.0)(@opentelemetry/instrumentation@0.57.2(@opentelemetry/api@1.9.0))(@opentelemetry/resources@1.30.1(@opentelemetry/api@1.9.0))(@opentelemetry/sdk-metrics@1.30.1(@opentelemetry/api@1.9.0))(@opentelemetry/sdk-trace-base@1.30.1(@opentelemetry/api@1.9.0))':
+  '@vercel/otel@1.12.0(@opentelemetry/api@1.9.0)(@opentelemetry/resources@1.30.1(@opentelemetry/api@1.9.0))(@opentelemetry/sdk-metrics@1.30.1(@opentelemetry/api@1.9.0))(@opentelemetry/sdk-trace-base@1.30.1(@opentelemetry/api@1.9.0))':
     dependencies:
       '@opentelemetry/api': 1.9.0
-      '@opentelemetry/instrumentation': 0.57.2(@opentelemetry/api@1.9.0)
       '@opentelemetry/resources': 1.30.1(@opentelemetry/api@1.9.0)
       '@opentelemetry/sdk-metrics': 1.30.1(@opentelemetry/api@1.9.0)
       '@opentelemetry/sdk-trace-base': 1.30.1(@opentelemetry/api@1.9.0)
@@ -18714,7 +18713,7 @@ snapshots:
   axios@1.9.0(debug@4.4.1):
     dependencies:
       follow-redirects: 1.15.9(debug@4.4.1)
-      form-data: 4.0.0
+      form-data: 4.0.2
       proxy-from-env: 1.1.0
     transitivePeerDependencies:
       - debug
@@ -20215,7 +20214,7 @@ snapshots:
     dependencies:
       micromatch: 4.0.8
 
-  flags@4.0.0(@opentelemetry/api@1.9.0)(next@15.3.2(@opentelemetry/api@1.9.0)(@playwright/test@1.52.0)(react-dom@18.3.1(react@18.3.1))(react@18.3.1))(react-dom@18.3.1(react@18.3.1))(react@18.3.1):
+  flags@4.0.0(@opentelemetry/api@1.9.0)(next@15.3.2(@babel/core@7.27.4)(@opentelemetry/api@1.9.0)(@playwright/test@1.52.0)(react-dom@18.3.1(react@18.3.1))(react@18.3.1))(react-dom@18.3.1(react@18.3.1))(react@18.3.1):
     dependencies:
       '@edge-runtime/cookies': 5.0.2
       jose: 5.10.0
@@ -20368,7 +20367,7 @@ snapshots:
   fsevents@2.3.3:
     optional: true
 
-  fumadocs-core@15.3.1(@types/react@18.3.23)(next@15.3.2(@opentelemetry/api@1.9.0)(@playwright/test@1.52.0)(react-dom@18.3.1(react@18.3.1))(react@18.3.1))(react-dom@18.3.1(react@18.3.1))(react@18.3.1):
+  fumadocs-core@15.3.1(@types/react@18.3.23)(next@15.3.2(@babel/core@7.27.4)(@opentelemetry/api@1.9.0)(@playwright/test@1.52.0)(react-dom@18.3.1(react@18.3.1))(react@18.3.1))(react-dom@18.3.1(react@18.3.1))(react@18.3.1):
     dependencies:
       '@formatjs/intl-localematcher': 0.6.1
       '@orama/orama': 3.1.7
@@ -20402,7 +20401,7 @@ snapshots:
       unist-util-visit: 5.0.0
       zod: 3.24.4
 
-  fumadocs-mdx@11.6.3(acorn@8.14.1)(fumadocs-core@15.3.1(@types/react@18.3.23)(next@15.3.2(@opentelemetry/api@1.9.0)(@playwright/test@1.52.0)(react-dom@18.3.1(react@18.3.1))(react@18.3.1))(react-dom@18.3.1(react@18.3.1))(react@18.3.1))(next@15.3.2(@opentelemetry/api@1.9.0)(@playwright/test@1.52.0)(react-dom@18.3.1(react@18.3.1))(react@18.3.1)):
+  fumadocs-mdx@11.6.3(acorn@8.14.1)(fumadocs-core@15.3.1(@types/react@18.3.23)(next@15.3.2(@babel/core@7.27.4)(@opentelemetry/api@1.9.0)(@playwright/test@1.52.0)(react-dom@18.3.1(react@18.3.1))(react@18.3.1))(react-dom@18.3.1(react@18.3.1))(react@18.3.1))(next@15.3.2(@babel/core@7.27.4)(@opentelemetry/api@1.9.0)(@playwright/test@1.52.0)(react-dom@18.3.1(react@18.3.1))(react@18.3.1)):
     dependencies:
       '@mdx-js/mdx': 3.1.0(acorn@8.14.1)
       '@standard-schema/spec': 1.0.0
@@ -20411,7 +20410,7 @@ snapshots:
       esbuild: 0.25.4
       estree-util-value-to-estree: 3.4.0
       fast-glob: 3.3.3
-      fumadocs-core: 15.3.1(@types/react@18.3.23)(next@15.3.2(@opentelemetry/api@1.9.0)(@playwright/test@1.52.0)(react-dom@18.3.1(react@18.3.1))(react@18.3.1))(react-dom@18.3.1(react@18.3.1))(react@18.3.1)
+      fumadocs-core: 15.3.1(@types/react@18.3.23)(next@15.3.2(@babel/core@7.27.4)(@opentelemetry/api@1.9.0)(@playwright/test@1.52.0)(react-dom@18.3.1(react@18.3.1))(react@18.3.1))(react-dom@18.3.1(react@18.3.1))(react@18.3.1)
       gray-matter: 4.0.3
       js-yaml: 4.1.0
       lru-cache: 11.1.0
@@ -20423,7 +20422,7 @@ snapshots:
       - acorn
       - supports-color
 
-  fumadocs-ui@15.3.1(@types/react-dom@18.3.7(@types/react@18.3.23))(@types/react@18.3.23)(next@15.3.2(@opentelemetry/api@1.9.0)(@playwright/test@1.52.0)(react-dom@18.3.1(react@18.3.1))(react@18.3.1))(react-dom@18.3.1(react@18.3.1))(react@18.3.1)(tailwindcss@4.1.8):
+  fumadocs-ui@15.3.1(@types/react-dom@18.3.7(@types/react@18.3.23))(@types/react@18.3.23)(next@15.3.2(@babel/core@7.27.4)(@opentelemetry/api@1.9.0)(@playwright/test@1.52.0)(react-dom@18.3.1(react@18.3.1))(react@18.3.1))(react-dom@18.3.1(react@18.3.1))(react@18.3.1)(tailwindcss@4.1.8):
     dependencies:
       '@radix-ui/react-accordion': 1.2.11(@types/react-dom@18.3.7(@types/react@18.3.23))(@types/react@18.3.23)(react-dom@18.3.1(react@18.3.1))(react@18.3.1)
       '@radix-ui/react-collapsible': 1.1.10(@types/react-dom@18.3.7(@types/react@18.3.23))(@types/react@18.3.23)(react-dom@18.3.1(react@18.3.1))(react@18.3.1)
@@ -20436,7 +20435,7 @@ snapshots:
       '@radix-ui/react-slot': 1.2.2(@types/react@18.3.23)(react@18.3.1)
       '@radix-ui/react-tabs': 1.1.11(@types/react-dom@18.3.7(@types/react@18.3.23))(@types/react@18.3.23)(react-dom@18.3.1(react@18.3.1))(react@18.3.1)
       class-variance-authority: 0.7.1
-      fumadocs-core: 15.3.1(@types/react@18.3.23)(next@15.3.2(@opentelemetry/api@1.9.0)(@playwright/test@1.52.0)(react-dom@18.3.1(react@18.3.1))(react@18.3.1))(react-dom@18.3.1(react@18.3.1))(react@18.3.1)
+      fumadocs-core: 15.3.1(@types/react@18.3.23)(next@15.3.2(@babel/core@7.27.4)(@opentelemetry/api@1.9.0)(@playwright/test@1.52.0)(react-dom@18.3.1(react@18.3.1))(react@18.3.1))(react-dom@18.3.1(react@18.3.1))(react@18.3.1)
       lodash.merge: 4.6.2
       next: 15.3.2(@babel/core@7.27.4)(@opentelemetry/api@1.9.0)(@playwright/test@1.52.0)(react-dom@18.3.1(react@18.3.1))(react@18.3.1)
       next-themes: 0.4.6(react-dom@18.3.1(react@18.3.1))(react@18.3.1)
@@ -20928,7 +20927,7 @@ snapshots:
       isstream: 0.1.2
       jsonwebtoken: 9.0.2
       mime-types: 2.1.35
-      retry-axios: 2.6.0(axios@1.9.0(debug@4.4.1))
+      retry-axios: 2.6.0(axios@1.9.0)
       tough-cookie: 4.1.4
     transitivePeerDependencies:
       - supports-color
@@ -23605,7 +23604,7 @@ snapshots:
       onetime: 7.0.0
       signal-exit: 4.1.0
 
-  retry-axios@2.6.0(axios@1.9.0(debug@4.4.1)):
+  retry-axios@2.6.0(axios@1.9.0):
     dependencies:
       axios: 1.9.0(debug@4.4.1)
 

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The PR description accurately lists all path updates across workflow files, configuration files, documentation, and workspace dependencies, matching the code changes exactly.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The migration description matches the actual code changes - package moved, all path references updated correctly, and workspace configuration properly updated.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR message accurately describes the package migration with comprehensive path updates across all affected files.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
