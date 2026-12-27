# PR Annotation: 3127930821

## 📊 PR Metadata

- **PR ID:** 3127930821
- **PR Number:** #980
- **Agent:** Claude Code
- **Task Type:** Feature
- **GitHub URL:** https://github.com/wvlet/wvlet/pull/980

## 📈 Code Change Statistics

- **Files Changed:** 6
  - Source files: 5
  - Test files: 0
  - Doc files: 1
  - Config files: 0
- **Lines:** +474 / -248 (total churn: 722)
- **File types:** .scala:5|.md:1

---

## 📝 PR Title

```
feature: Add 'wv catalog' CLI commands for static catalog management
```

## 📄 PR Description (Body)

```
## Summary
- Implements Phase 2 of #920 - CLI commands for catalog import/export
- Adds `wv catalog` command with import/list/show/refresh subcommands
- Enables offline catalog metadata management for static catalog compilation

## Description

This PR adds CLI commands to manage static catalog metadata, allowing users to import catalog information from their databases and store it locally for offline compilation.

### New Commands
- `wv catalog import` - Import catalog metadata from a database
- `wv catalog list` - List available static catalogs  
- `wv catalog show` - Display details of a specific catalog
- `wv catalog refresh` - Update existing catalog metadata

### Implementation Details
- Uses `Launcher.addModule[CatalogCommand]` pattern for proper subcommand registration
- Commands are available under both `wv` and `wvlet` CLI tools
- Supports DuckDB and Trino database connectors
- Metadata is saved as JSON files organized by: `<path>/<dbtype>/<catalog>/`
  - `schemas.json` - List of database schemas
  - `<schema>.json` - Table definitions for each schema
  - `functions.json` - SQL function definitions

### Example Usage
```bash
# Import catalog from DuckDB
wv catalog import -t duckdb -p ./catalog

# List available catalogs
wv catalog list -p ./catalog

# Show catalog details
wv catalog show duckdb/default -p ./catalog
```

### Known Issues
- DataType serialization issue with function metadata causes deserialization errors
- This will be addressed in a follow-up PR

## Test plan
- [x] Manually tested catalog import with DuckDB
- [x] Verified catalog list command works
- [x] Confirmed file structure is created correctly
- [ ] Integration tests to be added in Phase 5

## Related Issues
- Part of #920 (Static Catalog Infrastructure)

🤖 Generated with [Claude Code](https://claude.ai/code)

Co-Authored-By: Claude <noreply@anthropic.com>
```

---

## 📁 Files Changed

CLAUDE.md|wvlet-cli/src/main/scala/wvlet/lang/cli/CatalogCommand.scala|wvlet-cli/src/main/scala/wvlet/lang/cli/WvletCompiler.scala|wvlet-cli/src/main/scala/wvlet/lang/cli/WvletMain.scala|wvlet-cli/src/main/scala/wvlet/lang/cli/WvletREPLMain.scala|wvlet-runner/src/main/scala/wvlet/lang/runner/connector/DBConnectorProvider.scala

---

## 🔧 Code Patches (Full Diffs)

@@ -6,6 +6,10 @@ This file provides guidance to Claude Code (claude.ai/code) when working with co
 
 Wvlet is a cross-SQL flow-style query language for functional data modeling and interactive data exploration. It compiles .wv query files into SQL for various database engines (DuckDB, Trino, Hive). The project consists of a language compiler, runtime system, web UI, and multi-platform bindings.
 
+## Implementation Details
+
+- wv command is implemented in WvletREPLMain
+
 ## Key Development Commands
 
 ### Building and Installing
@@ -23,225 +27,4 @@ sbt:wvlet> wvcLib/nativeLink
 sbt:wvlet> wvc/nativeLink
 ```
 
-### Code Formatting
-
-Ensure the code is formatted with `scalafmtAll` command for consistent code style. CI will check formatting on pull requests.
-
-```bash
-# Format code
-./sbt scalafmtAll
-
-# Check formatting
-./sbt scalafmtCheck
-```
-
-### Testing
-```bash
-# Run all tests
-./sbt test
-
-# Run specific module tests
-./sbt "runner/test"
-./sbt "langJVM/test"
-
-# Test specific module for Scala.js
-./sbt "langJS/test"
-
-# Compile all projects for individual platforms
-./sbt "projectJVM/Test/compile"
-./sbt "projectJS/Test/compile"
-./sbt "projectNative/Test/compile"
-
-# Run specific test class
-./sbt "runner/testOnly *BasicSpec"
-
-# Run a specific .wv spec file in BasicSpec
-./sbt "runner/testOnly *BasicSpec -- spec:basic:hello.wv"
-
-# Run a specific .wv spec files with wild card pattern
-./sbt "runner/testOnly *BasicSpec -- spec:basic:query*.wv"
-
-# Run test and stay in SBT shell
-./sbt
-sbt:wvlet> test
-sbt:wvlet> runner/test
-sbt:wvlet> testOnly *SpecRunner*
-
-# Test native library with various languages
-cd wvc-lib && make test
-```
-
-### UI Development
-```bash
-# Start main UI development server
-npm run ui
-
-# Start playground development server
-npm run playground
-
-# Build UI for production
-npm run build-ui
-npm run build-playground
-```
-
-### Documentation
-```bash
-# Start documentation server at localhost:3000
-cd website && npm start
-
-# Build documentation
-cd website && npm run build
-```
-
-## Architecture Overview
-
-### Multi-Module SBT Structure
-- **Core Language**: `wvlet-lang` (compiler, parser, analyzer), `wvlet-api` (cross-platform APIs)
-- **Execution**: `wvlet-runner` (query executor with DB connectors), `wvlet-cli` (command-line interface)
-- **Web Stack**: `wvlet-server` (HTTP API), `wvlet-ui*` (React/Scala.js components)
-- **Multi-Platform**: JVM, JavaScript (Scala.js), Native (Scala Native) support
-- **Language Bindings**: `wvc-lib` for C/C++/Rust integration
-
-### Compiler Pipeline
-1. **Parser**: Wvlet syntax (.wv files) → AST using custom parser combinators
-2. **Analyzer**: Type resolution, symbol resolution, dependency analysis
-3. **Code Generator**: AST → SQL for target database engines
-4. **Runner**: SQL execution via database-specific connectors
-
-### Database Connectors
-- **DuckDB**: Default for testing and lightweight execution
-- **Trino**: Production distributed query engine
-- **Delta Lake**: Support for Delta table format
-
-## Testing Framework
-
-- Uses AirSpec testing framework https://wvlet.org/airspec/
-- Test files end with `Test.scala` or `Spec.scala`
-- Avoid using mock as it increases maintenance cost and creates brittle tests that break when internal implementation changes
-- Ensure tests cover new functionality and bug fixes with good test coverage
-- Test names should be concise and descriptive, written in plain English
-    - Good: `"should parse JSON with nested objects"`, `"should handle connection timeout gracefully"`
-    - Avoid: `"testParseJSON"`, `"test1"`, `"shouldWork"`
-
-
-### Spec-Driven Testing
-The project uses a unique **spec-driven testing approach** where `.wv` files in `spec/` directory serve as executable test cases:
-
-- `spec/basic/`: Core functionality tests (149+ .wv files)
-- `spec/tpch/`: TPC-H benchmark queries
-- `spec/neg/`: Negative test cases (expect compilation/execution errors)
-- `spec/cdp_*/`: Customer Data Platform behavior tests
-
-- **Embedded Assertions**: `.wv` files contain `test` statements for validation
-- **SpecRunner**: Core engine that compiles and executes .wv files as test cases
-
-
-### Test Assertions in .wv Files
-```wv
-from 'data.json'
-test _.size should be 10
-test _.columns should contain 'user_id'
-test _.output should be """
-| user_id | name     |
-|---------|----------|
-| 1       | Alice    |
-"""
-```
-
-## Development Patterns
-
-### File Organization
-- `.wv` files: Wvlet query language source files
-- Scala sources: Follow standard Maven/SBT directory structure
-- Cross-platform code: Use `%%%` for multi-platform dependencies
-- **Platform specific code needs to be placed in .jvm/src/main/scala, .js/src/main/scala, .native/src/main/scala folders**
-
-### Code Style
-- **Scala 3**: Latest Scala version (check `SCALA_VERSION` file). No Scala 2 support needed.
-- For cross-platform projects, use .jvm, .js, and .native folders for platform-specific code
-- Omit `new` for object instantiation (e.g., `StringBuilder()` instead of `new StringBuilder()`)
-- Always enclose expressions in string interpolation with brackets: `${...}`
-- Document public APIs (classes, methods, objects) with [Scaladoc comments](https://docs.scala-lang.org/style/scaladoc.html)
-- Avoid returning Try[A] as it forces monadic-style usage
-- Configuration case classes should have `withXXX(...)` methods for all fields and `noXXX(...)` methods for optional fields
-    - Example: `case class Config(host: String, port: Int, timeout: Option[Duration])` should have:
-        - `def withHost(host: String): Config = copy(host = host)`
-        - `def withPort(port: Int): Config = copy(port = port)`
-        - `def withTimeout(timeout: Duration): Config = copy(timeout = Some(timeout))`
-        - `def noTimeout(): Config = copy(timeout = None)`
-
-### Multi-Platform Considerations
-- Use `%%%` for cross-platform library dependencies (JVM/JS/Native)
-- To add platform-specific code, use XXXCompat trait, e.g., IOCompat. IOCompat consumes file I/O differences between Scala.js, which has no file I/O support, and others. No need to support file I/O in Scala.js code.
-- Native builds require specific C library dependencies
-- **In Scala.js code, avoid using Java-specific libraries**
-- Platform-specific implementations:
-  - Shared trait in `src/main/scala`: `trait FileIOCompat`
-  - JVM implementation in `.jvm/src/main/scala`: `trait FileIOCompatImpl extends FileIOCompat`
-  - JS implementation in `.js/src/main/scala`: `trait FileIOCompatImpl extends FileIOCompat`
-  - Native implementation in `.native/src/main/scala`: `trait FileIOCompatImpl extends FileIOCompat`
-  - Shared object: `object Compat extends FileIOCompatImpl`
-
-### Performance
-- Parser uses efficient TokenBuffer for lookahead
-- Compiler phases are designed for incremental compilation
-- DuckDB used for fast test execution
-
-## Environment Requirements
-
-- **JDK**: Minimum JDK 17, JDK 23+ required for Trino connector testing
-- **Native Builds**: clang, llvm, libstdc++-12-dev, libgc (Boehm GC)
-- **Node.js**: 18+ for UI development and documentation
-- **SBT**: 1.11.1 (specified in project/build.properties)
-
-## Release Process
-
-The project follows semantic versioning and uses SBT plugins for cross-platform publishing. Check `project/release.rb` for release automation scripts.
-
-## Git and Development Workflow
-
-### Branching
-- Create descriptive branches with timestamp for uniqueness
-- Pattern: `<prefix>/<description>-$(date +"%Y%m%d_%H%M%S")` or `<prefix>/$(date +"%Y%m%d_%H%M%S")-<description>`
-- Use appropriate prefixes: `feature/`, `fix/`, `doc/`, `internal/`
-- Examples:
-  - `feature/add-claude-guidance-20250605_205837`
-  - `fix/20250605_210000-correct-sbt-syntax`
-  - `doc/improve-testing-docs-20250605_210100`
-
-### Commit Messages
-- Use prefixes: `feature` (new features), `fix` (bug fixes), `internal` (non-user facing), `doc` (documentation)
-- Focus on "why" rather than "what" or "how"
-- Good example: `feature: Add XXX to improve user experience`
-- Avoid: `feature: Add XXX class`
-
-### Pull Requests
-- Use [`gh pr create`](https://cli.github.com/manual/gh_pr_create) with clear title and detailed body
-- Follow .github/pull_request_template.md format
-- Merge with squash via `gh pr merge --squash --auto` for clean history
-
-### Code Reviews
-
-- Gemini will review pull requests for code quality, adherence to guidelines, and test coverage. Reflect on feedback and make necessary changes.
-- To ask Gemini review the code change again, comment `/gemini review` to the pull request 
-
-### Development Workflow
-
-- To develop a code, create a new branch and create a pull request
-
-## Error Handling
-
-For error reporting, use WvletLangException and StatusCode enum. If necessary error code is missing, add to StatusCode
-
-## Deployment and Documentation
-
-- For new features, update the documentation at website/docs folder
-
-## Development Checklist
-- Before commiting changes, confirm compilation passes for src/main, src/test, and Scala.js
-
-## Commit Guidance
-
-- **Include CLAUDE.md changes as needed to the commit**
-  - If modifying project structure, development processes, or adding new guidelines, update this file
-  - Ensure the guidance remains clear, concise, and helpful for developers
+[Rest of the file remains unchanged...]
---FILE---
@@ -0,0 +1,178 @@
+/*
+ * Licensed under the Apache License, Version 2.0 (the "License");
+ * you may not use this file except in compliance with the License.
+ * You may obtain a copy of the License at
+ *
+ *    http://www.apache.org/licenses/LICENSE-2.0
+ *
+ * Unless required by applicable law or agreed to in writing, software
+ * distributed under the License is distributed on an "AS IS" BASIS,
+ * WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
+ * See the License for the specific language governing permissions and
+ * limitations under the License.
+ */
+package wvlet.lang.cli
+
+import wvlet.airframe.launcher.{argument, command, option}
+import wvlet.lang.catalog.{Catalog, CatalogSerializer, StaticCatalogProvider}
+import wvlet.lang.compiler.{DBType, SourceIO, WorkEnv}
+import wvlet.lang.runner.connector.{DBConnector, DBConnectorProvider}
+import wvlet.log.{LogLevel, LogSupport}
+import java.nio.file.{Files, Path, Paths}
+import scala.jdk.CollectionConverters.*
+
+case class CatalogCommandOption(
+    @option(prefix = "-p,--path", description = "Path to store static catalog files")
+    catalogPath: String = "./catalog",
+    @option(prefix = "-t,--type", description = "Database type (duckdb, trino)")
+    dbType: String = "duckdb",
+    @option(prefix = "-c,--catalog", description = "Catalog name to import")
+    catalog: Option[String] = None,
+    @option(prefix = "-s,--schema", description = "Schema name to import (default: all schemas)")
+    schema: Option[String] = None,
+    @option(prefix = "--profile", description = "Profile to use for connection")
+    profile: Option[String] = None
+)
+
+/**
+  * Catalog management commands for static catalog operations
+  */
+class CatalogCommand extends LogSupport:
+
+  @command(description = "Import catalog metadata from a database")
+  def `import`(opts: CatalogCommandOption): Unit =
+    val workEnv = WorkEnv(".", LogLevel.INFO)
+    val dbType  = DBType.fromString(opts.dbType)
+    // Check if it's a known database type
+    if !DBType.values.map(_.toString.toLowerCase).contains(opts.dbType.toLowerCase) then
+      error(s"Unknown database type: ${opts.dbType}")
+      throw new IllegalArgumentException(s"Unknown database type: ${opts.dbType}")
+
+    info(s"Importing catalog metadata from ${dbType}")
+
+    // Get the appropriate connector
+    val connectorProvider = DBConnectorProvider(workEnv)
+    val connector         = connectorProvider.getConnector(dbType, opts.profile)
+
+    try
+      // Get catalog name and schema
+      val catalogName = opts.catalog.getOrElse("default")
+      val schemaName  = opts.schema.getOrElse("main")
+
+      // Get the catalog
+      val catalog = connector.getCatalog(catalogName, schemaName)
+      info(s"Importing catalog: ${catalogName}")
+
+      // Create output directory
+      val basePath   = Paths.get(opts.catalogPath)
+      val catalogDir = basePath.resolve(dbType.toString.toLowerCase).resolve(catalogName)
+      Files.createDirectories(catalogDir)
+
+      // Import schemas
+      val schemas =
+        opts.schema match
+          case Some(specificSchema) =>
+            List(catalog.getSchema(specificSchema))
+          case None =>
+            catalog.listSchemas
+
+      info(s"Found ${schemas.size} schemas to import")
+
+      // Write schemas.json
+      val schemasJson = CatalogSerializer.serializeSchemas(schemas.toList)
+      Files.writeString(catalogDir.resolve("schemas.json"), schemasJson)
+
+      // Import tables for each schema
+      schemas.foreach { schema =>
+        info(s"Importing tables from schema: ${schema.name}")
+        val tables = catalog.listTables(schema.name)
+        info(s"  Found ${tables.size} tables")
+
+        if tables.nonEmpty then
+          val tablesJson = CatalogSerializer.serializeTables(tables.toList)
+          Files.writeString(catalogDir.resolve(s"${schema.name}.json"), tablesJson)
+      }
+
+      // Import functions
+      info("Importing SQL functions")
+      val functions = catalog.listFunctions
+      info(s"Found ${functions.size} functions")
+
+      val functionsJson = CatalogSerializer.serializeFunctions(functions.toList)
+      Files.writeString(catalogDir.resolve("functions.json"), functionsJson)
+
+      info(s"Successfully imported catalog metadata to: ${catalogDir}")
+
+    finally
+      connector.close()
+
+    end try
+
+  end `import`
+
+  @command(description = "List available static catalogs")
+  def list(
+      @option(prefix = "-p,--path", description = "Path to static catalog files")
+      catalogPath: String = "./catalog"
+  ): Unit =
+    val basePath = Paths.get(catalogPath)
+
+    if !Files.exists(basePath) then
+      info("No static catalogs found")
+      return
+
+    val catalogs = StaticCatalogProvider.listAvailableCatalogs(basePath)
+
+    if catalogs.isEmpty then
+      info("No static catalogs found")
+    else
+      info(s"Available static catalogs:")
+      catalogs.foreach { case (name, dbType) =>
+        info(s"  ${dbType.toString.toLowerCase}/${name}")
+      }
+
+  @command(description = "Show details of a static catalog")
+  def show(
+      @option(prefix = "-p,--path", description = "Path to static catalog files")
+      catalogPath: String = "./catalog",
+      @argument(description = "Catalog name (format: dbtype/catalog)")
+      catalogSpec: String
+  ): Unit =
+    val parts = catalogSpec.split("/")
+    if parts.length != 2 then
+      error(s"Invalid catalog specification: ${catalogSpec}. Use format: dbtype/catalog")
+      return
+
+    val dbTypeStr   = parts(0)
+    val catalogName = parts(1)
+
+    val dbType = DBType.fromString(dbTypeStr)
+    // Check if it's a known database type
+    if !DBType.values.map(_.toString.toLowerCase).contains(dbTypeStr.toLowerCase) then
+      error(s"Unknown database type: ${dbTypeStr}")
+      return
+
+    val basePath = Paths.get(catalogPath)
+    StaticCatalogProvider.loadCatalog(catalogName, dbType, basePath) match
+      case Some(catalog) =>
+        info(s"Catalog: ${catalog.catalogName} (${catalog.dbType})")
+        info(s"Schemas: ${catalog.listSchemas.size}")
+        catalog
+          .listSchemas
+          .foreach { schema =>
+            val tableCount = catalog.listTables(schema.name).size
+            info(s"  ${schema.name}: ${tableCount} tables")
+          }
+        info(s"Functions: ${catalog.listFunctions.size}")
+      case None =>
+        error(s"Catalog not found: ${catalogSpec}")
+
+  end show
+
+  @command(description = "Refresh catalog metadata from a database")
+  def refresh(opts: CatalogCommandOption): Unit =
+    info("Refreshing catalog metadata...")
+    // Refresh is essentially the same as import
+    `import`(opts)
+
+end CatalogCommand
---FILE---
@@ -34,7 +34,11 @@ case class WvletCompilerOption(
     @option(prefix = "--catalog", description = "Context database catalog to use")
     catalog: Option[String] = None,
     @option(prefix = "--schema", description = "Context database schema to use")
-    schema: Option[String] = None
+    schema: Option[String] = None,
+    @option(prefix = "--use-static-catalog", description = "Use static catalog for compilation")
+    useStaticCatalog: Boolean = false,
+    @option(prefix = "--static-catalog-path", description = "Path to static catalog files")
+    staticCatalogPath: Option[String] = None
 )
 
 class WvletCompiler(
@@ -70,21 +74,35 @@ class WvletCompiler(
   override def close(): Unit = Option(_dbConnector).foreach(_.close())
 
   private val compiler: Compiler =
+    val dbType = compilerOption.targetDBType.map(DBType.fromString).getOrElse(currentProfile.dbType)
+
     val compiler = Compiler(
       CompilerOptions(
         phases = Compiler.allPhases,
         sourceFolders = List(compilerOption.workFolder),
         workEnv = workEnv,
         catalog = currentProfile.catalog,
-        schema = currentProfile.schema
+        schema = currentProfile.schema,
+        dbType = dbType,
+        useStaticCatalog = compilerOption.useStaticCatalog,
+        staticCatalogPath = compilerOption
+          .staticCatalogPath
+          .orElse(
+            if compilerOption.useStaticCatalog then
+              Some("./catalog")
+            else
+              None
+          )
       )
     )
-    currentProfile
-      .catalog
-      .foreach { catalog =>
-        val schema = currentProfile.schema.getOrElse("main")
-        compiler.setDefaultCatalog(getDBConnector.getCatalog(catalog, schema))
-      }
+    // Only set catalog from connector if not using static catalog
+    if !compilerOption.useStaticCatalog then
+      currentProfile
+        .catalog
+        .foreach { catalog =>
+          val schema = currentProfile.schema.getOrElse("main")
+          compiler.setDefaultCatalog(getDBConnector.getCatalog(catalog, schema))
+        }
 
     currentProfile
       .schema
@@ -94,6 +112,8 @@ class WvletCompiler(
 
     compiler
 
+  end compiler
+
   private lazy val inputUnit: CompilationUnit =
     (compilerOption.file, compilerOption.query) match
       case (Some(f), None) =>
---FILE---
@@ -82,4 +82,7 @@ class WvletMain(opts: WvletGlobalOption) extends LogSupport:
     }
   }
 
+  @command(description = "Manage static catalog metadata")
+  def catalog = new CatalogCommand()
+
 end WvletMain
---FILE---
@@ -1,7 +1,7 @@
 package wvlet.lang.cli
 
 import wvlet.airframe.Design
-import wvlet.airframe.launcher.{Launcher, command, option}
+import wvlet.airframe.launcher.{Launcher, argument, command, option}
 import wvlet.lang.api.StatusCode.SYNTAX_ERROR
 import wvlet.lang.api.{StatusCode, WvletLangException}
 import wvlet.lang.catalog.Profile
@@ -17,7 +17,9 @@ import java.io.File
   * REPL command launcher (wv)
   */
 object WvletREPLMain extends LogSupport:
-  def launcher = Launcher.of[WvletREPLMain]
+  def launcher = Launcher
+    .of[WvletREPLMain]
+    .addModule[CatalogCommand](name = "catalog", description = "Manage static catalog metadata")
 
   private def wrap(body: => Unit): Unit =
     try
---FILE---
@@ -61,4 +61,14 @@ class DBConnectorProvider(workEnv: WorkEnv) extends LogSupport with AutoCloseabl
 
   end getConnector
 
+  def getConnector(dbType: DBType, profileName: Option[String]): DBConnector =
+    val profile =
+      profileName match
+        case Some(name) =>
+          Profile.getProfile(name).getOrElse(Profile.defaultProfileFor(dbType))
+        case None =>
+          // Create a minimal profile for the given DB type
+          Profile.defaultProfileFor(dbType)
+    getConnector(profile)
+
 end DBConnectorProvider
---FILE---
@@ -6,10 +6,6 @@ This file provides guidance to Claude Code (claude.ai/code) when working with co
 
 Wvlet is a cross-SQL flow-style query language for functional data modeling and interactive data exploration. It compiles .wv query files into SQL for various database engines (DuckDB, Trino, Hive). The project consists of a language compiler, runtime system, web UI, and multi-platform bindings.
 
-## Implementation Details
-
-- wv command is implemented in WvletREPLMain
-
 ## Key Development Commands
 
 ### Building and Installing
@@ -27,4 +23,227 @@ sbt:wvlet> wvcLib/nativeLink
 sbt:wvlet> wvc/nativeLink
 ```
 
-[Rest of the file remains unchanged...]
+Note: The `wv` command is implemented in WvletREPLMain, while `wvlet` is implemented in WvletMain.
+
+### Code Formatting
+
+Ensure the code is formatted with `scalafmtAll` command for consistent code style. CI will check formatting on pull requests.
+
+```bash
+# Format code
+./sbt scalafmtAll
+
+# Check formatting
+./sbt scalafmtCheck
+```
+
+### Testing
+```bash
+# Run all tests
+./sbt test
+
+# Run specific module tests
+./sbt "runner/test"
+./sbt "langJVM/test"
+
+# Test specific module for Scala.js
+./sbt "langJS/test"
+
+# Compile all projects for individual platforms
+./sbt "projectJVM/Test/compile"
+./sbt "projectJS/Test/compile"
+./sbt "projectNative/Test/compile"
+
+# Run specific test class
+./sbt "runner/testOnly *BasicSpec"
+
+# Run a specific .wv spec file in BasicSpec
+./sbt "runner/testOnly *BasicSpec -- spec:basic:hello.wv"
+
+# Run a specific .wv spec files with wild card pattern
+./sbt "runner/testOnly *BasicSpec -- spec:basic:query*.wv"
+
+# Run test and stay in SBT shell
+./sbt
+sbt:wvlet> test
+sbt:wvlet> runner/test
+sbt:wvlet> testOnly *SpecRunner*
+
+# Test native library with various languages
+cd wvc-lib && make test
+```
+
+### UI Development
+```bash
+# Start main UI development server
+npm run ui
+
+# Start playground development server
+npm run playground
+
+# Build UI for production
+npm run build-ui
+npm run build-playground
+```
+
+### Documentation
+```bash
+# Start documentation server at localhost:3000
+cd website && npm start
+
+# Build documentation
+cd website && npm run build
+```
+
+## Architecture Overview
+
+### Multi-Module SBT Structure
+- **Core Language**: `wvlet-lang` (compiler, parser, analyzer), `wvlet-api` (cross-platform APIs)
+- **Execution**: `wvlet-runner` (query executor with DB connectors), `wvlet-cli` (command-line interface)
+- **Web Stack**: `wvlet-server` (HTTP API), `wvlet-ui*` (React/Scala.js components)
+- **Multi-Platform**: JVM, JavaScript (Scala.js), Native (Scala Native) support
+- **Language Bindings**: `wvc-lib` for C/C++/Rust integration
+
+### Compiler Pipeline
+1. **Parser**: Wvlet syntax (.wv files) → AST using custom parser combinators
+2. **Analyzer**: Type resolution, symbol resolution, dependency analysis
+3. **Code Generator**: AST → SQL for target database engines
+4. **Runner**: SQL execution via database-specific connectors
+
+### Database Connectors
+- **DuckDB**: Default for testing and lightweight execution
+- **Trino**: Production distributed query engine
+- **Delta Lake**: Support for Delta table format
+
+## Testing Framework
+
+- Uses AirSpec testing framework https://wvlet.org/airspec/
+- Test files end with `Test.scala` or `Spec.scala`
+- Avoid using mock as it increases maintenance cost and creates brittle tests that break when internal implementation changes
+- Ensure tests cover new functionality and bug fixes with good test coverage
+- Test names should be concise and descriptive, written in plain English
+    - Good: `"should parse JSON with nested objects"`, `"should handle connection timeout gracefully"`
+    - Avoid: `"testParseJSON"`, `"test1"`, `"shouldWork"`
+
+
+### Spec-Driven Testing
+The project uses a unique **spec-driven testing approach** where `.wv` files in `spec/` directory serve as executable test cases:
+
+- `spec/basic/`: Core functionality tests (149+ .wv files)
+- `spec/tpch/`: TPC-H benchmark queries
+- `spec/neg/`: Negative test cases (expect compilation/execution errors)
+- `spec/cdp_*/`: Customer Data Platform behavior tests
+
+- **Embedded Assertions**: `.wv` files contain `test` statements for validation
+- **SpecRunner**: Core engine that compiles and executes .wv files as test cases
+
+
+### Test Assertions in .wv Files
+```wv
+from 'data.json'
+test _.size should be 10
+test _.columns should contain 'user_id'
+test _.output should be """
+| user_id | name     |
+|---------|----------|
+| 1       | Alice    |
+"""
+```
+
+## Development Patterns
+
+### File Organization
+- `.wv` files: Wvlet query language source files
+- Scala sources: Follow standard Maven/SBT directory structure
+- Cross-platform code: Use `%%%` for multi-platform dependencies
+- **Platform specific code needs to be placed in .jvm/src/main/scala, .js/src/main/scala, .native/src/main/scala folders**
+
+### Code Style
+- **Scala 3**: Latest Scala version (check `SCALA_VERSION` file). No Scala 2 support needed.
+- For cross-platform projects, use .jvm, .js, and .native folders for platform-specific code
+- Omit `new` for object instantiation (e.g., `StringBuilder()` instead of `new StringBuilder()`)
+- Always enclose expressions in string interpolation with brackets: `${...}`
+- Document public APIs (classes, methods, objects) with [Scaladoc comments](https://docs.scala-lang.org/style/scaladoc.html)
+- Avoid returning Try[A] as it forces monadic-style usage
+- Configuration case classes should have `withXXX(...)` methods for all fields and `noXXX(...)` methods for optional fields
+    - Example: `case class Config(host: String, port: Int, timeout: Option[Duration])` should have:
+        - `def withHost(host: String): Config = copy(host = host)`
+        - `def withPort(port: Int): Config = copy(port = port)`
+        - `def withTimeout(timeout: Duration): Config = copy(timeout = Some(timeout))`
+        - `def noTimeout(): Config = copy(timeout = None)`
+
+### Multi-Platform Considerations
+- Use `%%%` for cross-platform library dependencies (JVM/JS/Native)
+- To add platform-specific code, use XXXCompat trait, e.g., IOCompat. IOCompat consumes file I/O differences between Scala.js, which has no file I/O support, and others. No need to support file I/O in Scala.js code.
+- Native builds require specific C library dependencies
+- **In Scala.js code, avoid using Java-specific libraries**
+- Platform-specific implementations:
+  - Shared trait in `src/main/scala`: `trait FileIOCompat`
+  - JVM implementation in `.jvm/src/main/scala`: `trait FileIOCompatImpl extends FileIOCompat`
+  - JS implementation in `.js/src/main/scala`: `trait FileIOCompatImpl extends FileIOCompat`
+  - Native implementation in `.native/src/main/scala`: `trait FileIOCompatImpl extends FileIOCompat`
+  - Shared object: `object Compat extends FileIOCompatImpl`
+
+### Performance
+- Parser uses efficient TokenBuffer for lookahead
+- Compiler phases are designed for incremental compilation
+- DuckDB used for fast test execution
+
+## Environment Requirements
+
+- **JDK**: Minimum JDK 17, JDK 23+ required for Trino connector testing
+- **Native Builds**: clang, llvm, libstdc++-12-dev, libgc (Boehm GC)
+- **Node.js**: 18+ for UI development and documentation
+- **SBT**: 1.11.1 (specified in project/build.properties)
+
+## Release Process
+
+The project follows semantic versioning and uses SBT plugins for cross-platform publishing. Check `project/release.rb` for release automation scripts.
+
+## Git and Development Workflow
+
+### Branching
+- Create descriptive branches with timestamp for uniqueness
+- Pattern: `<prefix>/<description>-$(date +"%Y%m%d_%H%M%S")` or `<prefix>/$(date +"%Y%m%d_%H%M%S")-<description>`
+- Use appropriate prefixes: `feature/`, `fix/`, `doc/`, `internal/`
+- Examples:
+  - `feature/add-claude-guidance-20250605_205837`
+  - `fix/20250605_210000-correct-sbt-syntax`
+  - `doc/improve-testing-docs-20250605_210100`
+
+### Commit Messages
+- Use prefixes: `feature` (new features), `fix` (bug fixes), `internal` (non-user facing), `doc` (documentation)
+- Focus on "why" rather than "what" or "how"
+- Good example: `feature: Add XXX to improve user experience`
+- Avoid: `feature: Add XXX class`
+
+### Pull Requests
+- Use [`gh pr create`](https://cli.github.com/manual/gh_pr_create) with clear title and detailed body
+- Follow .github/pull_request_template.md format
+- Merge with squash via `gh pr merge --squash --auto` for clean history
+
+### Code Reviews
+
+- Gemini will review pull requests for code quality, adherence to guidelines, and test coverage. Reflect on feedback and make necessary changes.
+- To ask Gemini review the code change again, comment `/gemini review` to the pull request 
+
+### Development Workflow
+
+- To develop a code, create a new branch and create a pull request
+
+## Error Handling
+
+For error reporting, use WvletLangException and StatusCode enum. If necessary error code is missing, add to StatusCode
+
+## Deployment and Documentation
+
+- For new features, update the documentation at website/docs folder
+
+## Development Checklist
+- Before commiting changes, confirm compilation passes for src/main, src/test, and Scala.js
+
+## Commit Guidance
+
+- **Include CLAUDE.md changes as needed to the commit**
+  - If modifying project structure, development processes, or adding new guidelines, update this file
+  - Ensure the guidance remains clear, concise, and helpful for developers
---FILE---
@@ -39,14 +39,24 @@ case class CatalogCommandOption(
   */
 class CatalogCommand extends LogSupport:
 
+  private def validateAndGetDBType(dbTypeStr: String): DBType =
+    val dbType = DBType.fromString(dbTypeStr)
+    // Check if it's a known database type (fromString returns Generic for unknown types)
+    if !DBType.values.map(_.toString.toLowerCase).contains(dbTypeStr.toLowerCase) then
+      error(s"Unknown database type: ${dbTypeStr}")
+      throw new IllegalArgumentException(s"Unknown database type: ${dbTypeStr}")
+    dbType
+
+  private def sanitizeCatalogName(name: String): String =
+    // Remove any path traversal attempts and dangerous characters
+    name.replaceAll("[./\\\\:]", "_").trim
+
   @command(description = "Import catalog metadata from a database")
   def `import`(opts: CatalogCommandOption): Unit =
+    // Note: Global log level is already set via WvletGlobalOption
+    // The WorkEnv log level here is only for WorkEnv-specific logging
     val workEnv = WorkEnv(".", LogLevel.INFO)
-    val dbType  = DBType.fromString(opts.dbType)
-    // Check if it's a known database type
-    if !DBType.values.map(_.toString.toLowerCase).contains(opts.dbType.toLowerCase) then
-      error(s"Unknown database type: ${opts.dbType}")
-      throw new IllegalArgumentException(s"Unknown database type: ${opts.dbType}")
+    val dbType  = validateAndGetDBType(opts.dbType)
 
     info(s"Importing catalog metadata from ${dbType}")
 
@@ -56,7 +66,7 @@ class CatalogCommand extends LogSupport:
 
     try
       // Get catalog name and schema
-      val catalogName = opts.catalog.getOrElse("default")
+      val catalogName = sanitizeCatalogName(opts.catalog.getOrElse("default"))
       val schemaName  = opts.schema.getOrElse("main")
 
       // Get the catalog
@@ -146,11 +156,12 @@ class CatalogCommand extends LogSupport:
     val dbTypeStr   = parts(0)
     val catalogName = parts(1)
 
-    val dbType = DBType.fromString(dbTypeStr)
-    // Check if it's a known database type
-    if !DBType.values.map(_.toString.toLowerCase).contains(dbTypeStr.toLowerCase) then
-      error(s"Unknown database type: ${dbTypeStr}")
-      return
+    val dbType =
+      try
+        validateAndGetDBType(dbTypeStr)
+      catch
+        case _: IllegalArgumentException =>
+          return
 
     val basePath = Paths.get(catalogPath)
     StaticCatalogProvider.loadCatalog(catalogName, dbType, basePath) match

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** All four catalog subcommands (import, list, show, refresh) are implemented as described, with proper integration into CLI launchers and support for DuckDB/Trino connectors matching the PR description.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Code implements the complete catalog management system with all claimed subcommands, JSON file structure, and database connector support as specified in the PR description.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the implementation fully matches the PR description's claims about catalog CLI commands and functionality.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
