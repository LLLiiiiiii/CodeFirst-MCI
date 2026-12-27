# PR Annotation: 3146561196

## 📊 PR Metadata

- **PR ID:** 3146561196
- **PR Number:** #511
- **Agent:** Claude Code
- **Task Type:** Feature
- **GitHub URL:** https://github.com/modelcontextprotocol/inspector/pull/511

## 📈 Code Change Statistics

- **Files Changed:** 11
  - Source files: 4
  - Test files: 0
  - Doc files: 1
  - Config files: 6
- **Lines:** +595 / -101 (total churn: 696)
- **File types:** .json:5|.js:2|.yml:1|.md:1|.dockerignore:1

---

## 📝 PR Title

```
feat: add version management scripts and CI check
```

## 📄 PR Description (Body)

```
## Summary

This PR adds automated version management scripts and integrates version consistency checking into the CI pipeline.

## What's Added

### Scripts
- **`scripts/update-version.js`** - Automates version updates across all packages
  - Updates all package.json files with a single command
  - Updates workspace dependencies in the root package.json
  - Automatically runs `npm install` to update package-lock.json
  - Provides helpful next steps for committing and tagging

- **`scripts/check-version-consistency.js`** - Verifies version consistency
  - Checks all package.json files have the same version
  - Verifies workspace dependencies match the current version
  - **NEW**: Ensures package-lock.json is in sync with package.json versions
  - Exits with error code 1 if any inconsistencies are found

### CI Integration
- Added version consistency check to the existing GitHub Actions workflow
- The check runs on every PR and push to main
- Build will fail if versions are inconsistent or package-lock.json is out of date

### Documentation
- Added `scripts/README.md` with usage instructions and common workflows

## Usage

```bash
# Update version across all packages
npm run update-version 0.15.0

# Check version consistency
npm run check-version
```

## Why This Matters

Previously, version updates required manually editing 4 different package.json files and remembering to update the workspace dependencies. This was error-prone and easy to miss. 

With these scripts:
- Version updates are automated and consistent
- CI catches version mismatches before they're merged
- package-lock.json sync issues are detected early
- The release process is simplified and documented

## Testing

The scripts have been tested locally and correctly:
- ✅ Update versions across all packages
- ✅ Detect version inconsistencies
- ✅ Detect outdated package-lock.json
- ✅ Provide clear error messages and guidance

🤖 Generated with [Claude Code](https://claude.ai/code)

Co-Authored-By: Claude <noreply@anthropic.com>
```

---

## 📁 Files Changed

.github/workflows/main.yml|package.json|scripts/README.md|scripts/check-version-consistency.js|scripts/update-version.js|.dockerignore|Dockerfile|cli/package.json|client/package.json|package-lock.json|server/package.json

---

## 🔧 Code Patches (Full Diffs)

@@ -26,6 +26,9 @@ jobs:
       # - run: npm ci
       - run: npm install --no-package-lock
 
+      - name: Check version consistency
+        run: npm run check-version
+
       - name: Check linting
         working-directory: ./client
         run: npm run lint
---FILE---
@@ -38,7 +38,9 @@
     "prettier-check": "prettier --check .",
     "lint": "prettier --check . && cd client && npm run lint",
     "prepare": "npm run build",
-    "publish-all": "npm publish --workspaces --access public && npm publish --access public"
+    "publish-all": "npm publish --workspaces --access public && npm publish --access public",
+    "update-version": "node scripts/update-version.js",
+    "check-version": "node scripts/check-version-consistency.js"
   },
   "dependencies": {
     "@modelcontextprotocol/inspector-cli": "^0.14.1",
---FILE---
@@ -0,0 +1,66 @@
+# Version Management Scripts
+
+This directory contains scripts for managing version consistency across the monorepo.
+
+## Scripts
+
+### update-version.js
+
+Updates the version across all package.json files in the monorepo and updates package-lock.json.
+
+**Usage:**
+```bash
+npm run update-version <new-version>
+# Example:
+npm run update-version 0.14.3
+```
+
+This script will:
+1. Update the version in all package.json files (root, client, server, cli)
+2. Update workspace dependencies in the root package.json
+3. Run `npm install` to update package-lock.json
+4. Provide next steps for committing and tagging
+
+### check-version-consistency.js
+
+Checks that all packages have consistent versions and that package-lock.json is up to date.
+
+**Usage:**
+```bash
+npm run check-version
+```
+
+This script checks:
+1. All package.json files have the same version
+2. Workspace dependencies in root package.json match the current version
+3. package-lock.json version matches package.json
+4. Workspace packages in package-lock.json have the correct versions
+
+This check runs automatically in CI on every PR and push to main.
+
+## CI Integration
+
+The version consistency check is integrated into the GitHub Actions workflow (`.github/workflows/main.yml`) and will fail the build if:
+- Package versions are inconsistent
+- package-lock.json is out of sync
+
+## Common Workflows
+
+### Bumping version for a release:
+```bash
+# Update to new version
+npm run update-version 0.15.0
+
+# Verify everything is correct
+npm run check-version
+
+# Commit the changes
+git add -A
+git commit -m "chore: bump version to 0.15.0"
+
+# Create a tag
+git tag 0.15.0
+
+# Push changes and tag
+git push && git push --tags
+```
\ No newline at end of file
---FILE---
@@ -0,0 +1,169 @@
+#!/usr/bin/env node
+
+import fs from 'fs';
+import path from 'path';
+import { fileURLToPath } from 'url';
+
+const __filename = fileURLToPath(import.meta.url);
+const __dirname = path.dirname(__filename);
+
+/**
+ * Checks version consistency across all package.json files in the monorepo
+ * Exits with code 1 if versions are inconsistent
+ * Usage: node scripts/check-version-consistency.js
+ */
+
+console.log('🔍 Checking version consistency across packages...\n');
+
+// List of package.json files to check
+const packagePaths = [
+  'package.json',
+  'client/package.json',
+  'server/package.json',
+  'cli/package.json'
+];
+
+const versions = new Map();
+const errors = [];
+
+// Read version from each package.json
+packagePaths.forEach(packagePath => {
+  const fullPath = path.join(__dirname, '..', packagePath);
+  
+  if (!fs.existsSync(fullPath)) {
+    console.warn(`⚠️  Skipping ${packagePath} - file not found`);
+    return;
+  }
+
+  try {
+    const packageJson = JSON.parse(fs.readFileSync(fullPath, 'utf8'));
+    const version = packageJson.version;
+    const packageName = packageJson.name || packagePath;
+    
+    versions.set(packagePath, {
+      name: packageName,
+      version: version,
+      dependencies: packageJson.dependencies || {}
+    });
+    
+    console.log(`📦 ${packagePath}:`);
+    console.log(`   Name: ${packageName}`);
+    console.log(`   Version: ${version}`);
+  } catch (error) {
+    errors.push(`Failed to read ${packagePath}: ${error.message}`);
+  }
+});
+
+if (errors.length > 0) {
+  console.error('\n❌ Errors occurred while reading package files:');
+  errors.forEach(error => console.error(`   - ${error}`));
+  process.exit(1);
+}
+
+// Check if all versions match
+const allVersions = Array.from(versions.values()).map(v => v.version);
+const uniqueVersions = [...new Set(allVersions)];
+
+console.log('\n📊 Version Summary:');
+console.log(`   Total packages: ${versions.size}`);
+console.log(`   Unique versions: ${uniqueVersions.length}`);
+
+if (uniqueVersions.length > 1) {
+  console.error('\n❌ Version mismatch detected!');
+  console.error('   Found versions: ' + uniqueVersions.join(', '));
+  
+  console.error('\n   Package versions:');
+  versions.forEach((info, path) => {
+    console.error(`   - ${path}: ${info.version}`);
+  });
+} else {
+  console.log(`   ✅ All packages are at version: ${uniqueVersions[0]}`);
+}
+
+// Check workspace dependencies in root package.json
+const rootPackage = versions.get('package.json');
+if (rootPackage) {
+  console.log('\n🔗 Checking workspace dependencies...');
+  const expectedVersion = rootPackage.version;
+  let dependencyErrors = false;
+  
+  Object.entries(rootPackage.dependencies).forEach(([dep, version]) => {
+    if (dep.startsWith('@modelcontextprotocol/inspector-')) {
+      const expectedDepVersion = `^${expectedVersion}`;
+      if (version !== expectedDepVersion) {
+        console.error(`   ❌ ${dep}: ${version} (expected ${expectedDepVersion})`);
+        dependencyErrors = true;
+      } else {
+        console.log(`   ✅ ${dep}: ${version}`);
+      }
+    }
+  });
+  
+  if (dependencyErrors) {
+    errors.push('Workspace dependency versions do not match package versions');
+  }
+}
+
+// Check if package-lock.json is up to date
+console.log('\n🔒 Checking package-lock.json...');
+const lockPath = path.join(__dirname, '..', 'package-lock.json');
+let lockFileError = false;
+
+if (!fs.existsSync(lockPath)) {
+  console.error('   ❌ package-lock.json not found');
+  lockFileError = true;
+} else {
+  try {
+    const lockFile = JSON.parse(fs.readFileSync(lockPath, 'utf8'));
+    const lockVersion = lockFile.version;
+    const expectedVersion = rootPackage?.version || uniqueVersions[0];
+    
+    if (lockVersion !== expectedVersion) {
+      console.error(`   ❌ package-lock.json version (${lockVersion}) does not match package.json version (${expectedVersion})`);
+      lockFileError = true;
+    } else {
+      console.log(`   ✅ package-lock.json version matches: ${lockVersion}`);
+    }
+    
+    // Check workspace package versions in lock file
+    if (lockFile.packages) {
+      const workspacePackages = [
+        { path: 'client', name: '@modelcontextprotocol/inspector-client' },
+        { path: 'server', name: '@modelcontextprotocol/inspector-server' },
+        { path: 'cli', name: '@modelcontextprotocol/inspector-cli' }
+      ];
+      
+      workspacePackages.forEach(({ path, name }) => {
+        const lockPkgPath = lockFile.packages[path];
+        if (lockPkgPath && lockPkgPath.version !== expectedVersion) {
+          console.error(`   ❌ ${name} in lock file: ${lockPkgPath.version} (expected ${expectedVersion})`);
+          lockFileError = true;
+        }
+      });
+    }
+  } catch (error) {
+    console.error(`   ❌ Failed to parse package-lock.json: ${error.message}`);
+    lockFileError = true;
+  }
+}
+
+// Final result
+console.log('\n🎯 Result:');
+if (uniqueVersions.length === 1 && errors.length === 0 && !lockFileError) {
+  console.log('   ✅ Version consistency check passed!');
+  process.exit(0);
+} else {
+  console.error('   ❌ Version consistency check failed!');
+  if (uniqueVersions.length > 1) {
+    console.error('   - Package versions are not consistent');
+  }
+  if (errors.length > 0) {
+    console.error('   - ' + errors.join('\n   - '));
+  }
+  if (lockFileError) {
+    console.error('   - package-lock.json is out of sync');
+  }
+  console.error('\n💡 Run "npm run update-version <new-version>" to fix version inconsistencies');
+  console.error('   or run "npm install" to update package-lock.json');
+  process.exit(1);
+}
\ No newline at end of file
---FILE---
@@ -0,0 +1,96 @@
+#!/usr/bin/env node
+
+import fs from 'fs';
+import path from 'path';
+import { execSync } from 'child_process';
+import { fileURLToPath } from 'url';
+
+const __filename = fileURLToPath(import.meta.url);
+const __dirname = path.dirname(__filename);
+
+/**
+ * Updates version across all package.json files in the monorepo
+ * Usage: node scripts/update-version.js <new-version>
+ * Example: node scripts/update-version.js 0.14.2
+ */
+
+const newVersion = process.argv[2];
+
+if (!newVersion) {
+  console.error('❌ Please provide a version number');
+  console.error('Usage: node scripts/update-version.js <new-version>');
+  console.error('Example: node scripts/update-version.js 0.14.2');
+  process.exit(1);
+}
+
+// Validate version format
+const versionRegex = /^\d+\.\d+\.\d+(-[\w.]+)?$/;
+if (!versionRegex.test(newVersion)) {
+  console.error('❌ Invalid version format. Please use semantic versioning (e.g., 1.2.3 or 1.2.3-beta.1)');
+  process.exit(1);
+}
+
+console.log(`🔄 Updating all packages to version ${newVersion}...`);
+
+// List of package.json files to update
+const packagePaths = [
+  'package.json',
+  'client/package.json',
+  'server/package.json',
+  'cli/package.json'
+];
+
+const updatedFiles = [];
+
+// Update version in each package.json
+packagePaths.forEach(packagePath => {
+  const fullPath = path.join(__dirname, '..', packagePath);
+  
+  if (!fs.existsSync(fullPath)) {
+    console.warn(`⚠️  Skipping ${packagePath} - file not found`);
+    return;
+  }
+
+  try {
+    const packageJson = JSON.parse(fs.readFileSync(fullPath, 'utf8'));
+    const oldVersion = packageJson.version;
+    packageJson.version = newVersion;
+    
+    // Update workspace dependencies in root package.json
+    if (packagePath === 'package.json' && packageJson.dependencies) {
+      Object.keys(packageJson.dependencies).forEach(dep => {
+        if (dep.startsWith('@modelcontextprotocol/inspector-')) {
+          packageJson.dependencies[dep] = `^${newVersion}`;
+        }
+      });
+    }
+    
+    fs.writeFileSync(fullPath, JSON.stringify(packageJson, null, 2) + '\n');
+    updatedFiles.push(packagePath);
+    console.log(`✅ Updated ${packagePath} from ${oldVersion} to ${newVersion}`);
+  } catch (error) {
+    console.error(`❌ Failed to update ${packagePath}:`, error.message);
+    process.exit(1);
+  }
+});
+
+console.log('\n📝 Summary:');
+console.log(`Updated ${updatedFiles.length} files to version ${newVersion}`);
+
+// Update package-lock.json
+console.log('\n🔒 Updating package-lock.json...');
+try {
+  execSync('npm install', { stdio: 'inherit' });
+  console.log('✅ package-lock.json updated successfully');
+} catch (error) {
+  console.error('❌ Failed to update package-lock.json:', error.message);
+  console.error('Please run "npm install" manually');
+  process.exit(1);
+}
+
+console.log('\n✨ Version update complete!');
+console.log('\nNext steps:');
+console.log('1. Review the changes: git diff');
+console.log('2. Commit the changes: git add -A && git commit -m "chore: bump version to ' + newVersion + '"');
+console.log('3. Create a git tag: git tag v' + newVersion);
+console.log('4. Push changes and tag: git push && git push --tags');
\ No newline at end of file
---FILE---
@@ -9,13 +9,15 @@ This directory contains scripts for managing version consistency across the mono
 Updates the version across all package.json files in the monorepo and updates package-lock.json.
 
 **Usage:**
+
 ```bash
 npm run update-version <new-version>
 # Example:
 npm run update-version 0.14.3
 ```
 
 This script will:
+
 1. Update the version in all package.json files (root, client, server, cli)
 2. Update workspace dependencies in the root package.json
 3. Run `npm install` to update package-lock.json
@@ -26,11 +28,13 @@ This script will:
 Checks that all packages have consistent versions and that package-lock.json is up to date.
 
 **Usage:**
+
 ```bash
 npm run check-version
 ```
 
 This script checks:
+
 1. All package.json files have the same version
 2. Workspace dependencies in root package.json match the current version
 3. package-lock.json version matches package.json
@@ -41,12 +45,14 @@ This check runs automatically in CI on every PR and push to main.
 ## CI Integration
 
 The version consistency check is integrated into the GitHub Actions workflow (`.github/workflows/main.yml`) and will fail the build if:
+
 - Package versions are inconsistent
 - package-lock.json is out of sync
 
 ## Common Workflows
 
 ### Bumping version for a release:
+
 ```bash
 # Update to new version
 npm run update-version 0.15.0
@@ -63,4 +69,4 @@ git tag 0.15.0
 
 # Push changes and tag
 git push && git push --tags
-```
\ No newline at end of file
+```
---FILE---
@@ -1,8 +1,8 @@
 #!/usr/bin/env node
 
-import fs from 'fs';
-import path from 'path';
-import { fileURLToPath } from 'url';
+import fs from "fs";
+import path from "path";
+import { fileURLToPath } from "url";
 
 const __filename = fileURLToPath(import.meta.url);
 const __dirname = path.dirname(__filename);
@@ -13,39 +13,39 @@ const __dirname = path.dirname(__filename);
  * Usage: node scripts/check-version-consistency.js
  */
 
-console.log('🔍 Checking version consistency across packages...\n');
+console.log("🔍 Checking version consistency across packages...\n");
 
 // List of package.json files to check
 const packagePaths = [
-  'package.json',
-  'client/package.json',
-  'server/package.json',
-  'cli/package.json'
+  "package.json",
+  "client/package.json",
+  "server/package.json",
+  "cli/package.json",
 ];
 
 const versions = new Map();
 const errors = [];
 
 // Read version from each package.json
-packagePaths.forEach(packagePath => {
-  const fullPath = path.join(__dirname, '..', packagePath);
-  
+packagePaths.forEach((packagePath) => {
+  const fullPath = path.join(__dirname, "..", packagePath);
+
   if (!fs.existsSync(fullPath)) {
     console.warn(`⚠️  Skipping ${packagePath} - file not found`);
     return;
   }
 
   try {
-    const packageJson = JSON.parse(fs.readFileSync(fullPath, 'utf8'));
+    const packageJson = JSON.parse(fs.readFileSync(fullPath, "utf8"));
     const version = packageJson.version;
     const packageName = packageJson.name || packagePath;
-    
+
     versions.set(packagePath, {
       name: packageName,
       version: version,
-      dependencies: packageJson.dependencies || {}
+      dependencies: packageJson.dependencies || {},
     });
-    
+
     console.log(`📦 ${packagePath}:`);
     console.log(`   Name: ${packageName}`);
     console.log(`   Version: ${version}`);
@@ -55,24 +55,24 @@ packagePaths.forEach(packagePath => {
 });
 
 if (errors.length > 0) {
-  console.error('\n❌ Errors occurred while reading package files:');
-  errors.forEach(error => console.error(`   - ${error}`));
+  console.error("\n❌ Errors occurred while reading package files:");
+  errors.forEach((error) => console.error(`   - ${error}`));
   process.exit(1);
 }
 
 // Check if all versions match
-const allVersions = Array.from(versions.values()).map(v => v.version);
+const allVersions = Array.from(versions.values()).map((v) => v.version);
 const uniqueVersions = [...new Set(allVersions)];
 
-console.log('\n📊 Version Summary:');
+console.log("\n📊 Version Summary:");
 console.log(`   Total packages: ${versions.size}`);
 console.log(`   Unique versions: ${uniqueVersions.length}`);
 
 if (uniqueVersions.length > 1) {
-  console.error('\n❌ Version mismatch detected!');
-  console.error('   Found versions: ' + uniqueVersions.join(', '));
-  
-  console.error('\n   Package versions:');
+  console.error("\n❌ Version mismatch detected!");
+  console.error("   Found versions: " + uniqueVersions.join(", "));
+
+  console.error("\n   Package versions:");
   versions.forEach((info, path) => {
     console.error(`   - ${path}: ${info.version}`);
   });
@@ -81,62 +81,68 @@ if (uniqueVersions.length > 1) {
 }
 
 // Check workspace dependencies in root package.json
-const rootPackage = versions.get('package.json');
+const rootPackage = versions.get("package.json");
 if (rootPackage) {
-  console.log('\n🔗 Checking workspace dependencies...');
+  console.log("\n🔗 Checking workspace dependencies...");
   const expectedVersion = rootPackage.version;
   let dependencyErrors = false;
-  
+
   Object.entries(rootPackage.dependencies).forEach(([dep, version]) => {
-    if (dep.startsWith('@modelcontextprotocol/inspector-')) {
+    if (dep.startsWith("@modelcontextprotocol/inspector-")) {
       const expectedDepVersion = `^${expectedVersion}`;
       if (version !== expectedDepVersion) {
-        console.error(`   ❌ ${dep}: ${version} (expected ${expectedDepVersion})`);
+        console.error(
+          `   ❌ ${dep}: ${version} (expected ${expectedDepVersion})`,
+        );
         dependencyErrors = true;
       } else {
         console.log(`   ✅ ${dep}: ${version}`);
       }
     }
   });
-  
+
   if (dependencyErrors) {
-    errors.push('Workspace dependency versions do not match package versions');
+    errors.push("Workspace dependency versions do not match package versions");
   }
 }
 
 // Check if package-lock.json is up to date
-console.log('\n🔒 Checking package-lock.json...');
-const lockPath = path.join(__dirname, '..', 'package-lock.json');
+console.log("\n🔒 Checking package-lock.json...");
+const lockPath = path.join(__dirname, "..", "package-lock.json");
 let lockFileError = false;
 
 if (!fs.existsSync(lockPath)) {
-  console.error('   ❌ package-lock.json not found');
+  console.error("   ❌ package-lock.json not found");
   lockFileError = true;
 } else {
   try {
-    const lockFile = JSON.parse(fs.readFileSync(lockPath, 'utf8'));
+    const lockFile = JSON.parse(fs.readFileSync(lockPath, "utf8"));
     const lockVersion = lockFile.version;
     const expectedVersion = rootPackage?.version || uniqueVersions[0];
-    
+
     if (lockVersion !== expectedVersion) {
-      console.error(`   ❌ package-lock.json version (${lockVersion}) does not match package.json version (${expectedVersion})`);
+      console.error(
+        `   ❌ package-lock.json version (${lockVersion}) does not match package.json version (${expectedVersion})`,
+      );
       lockFileError = true;
     } else {
       console.log(`   ✅ package-lock.json version matches: ${lockVersion}`);
     }
-    
+
     // Check workspace package versions in lock file
     if (lockFile.packages) {
       const workspacePackages = [
-        { path: 'client', name: '@modelcontextprotocol/inspector-client' },
-        { path: 'server', name: '@modelcontextprotocol/inspector-server' },
-        { path: 'cli', name: '@modelcontextprotocol/inspector-cli' }
+        { path: "client", name: "@modelcontextprotocol/inspector-client" },
+        { path: "server", name: "@modelcontextprotocol/inspector-server" },
+        { path: "cli", name: "@modelcontextprotocol/inspector-cli" },
       ];
-      
+
       workspacePackages.forEach(({ path, name }) => {
         const lockPkgPath = lockFile.packages[path];
         if (lockPkgPath && lockPkgPath.version !== expectedVersion) {
-          console.error(`   ❌ ${name} in lock file: ${lockPkgPath.version} (expected ${expectedVersion})`);
+          console.error(
+            `   ❌ ${name} in lock file: ${lockPkgPath.version} (expected ${expectedVersion})`,
+          );
           lockFileError = true;
         }
       });
@@ -148,22 +154,24 @@ if (!fs.existsSync(lockPath)) {
 }
 
 // Final result
-console.log('\n🎯 Result:');
+console.log("\n🎯 Result:");
 if (uniqueVersions.length === 1 && errors.length === 0 && !lockFileError) {
-  console.log('   ✅ Version consistency check passed!');
+  console.log("   ✅ Version consistency check passed!");
   process.exit(0);
 } else {
-  console.error('   ❌ Version consistency check failed!');
+  console.error("   ❌ Version consistency check failed!");
   if (uniqueVersions.length > 1) {
-    console.error('   - Package versions are not consistent');
+    console.error("   - Package versions are not consistent");
   }
   if (errors.length > 0) {
-    console.error('   - ' + errors.join('\n   - '));
+    console.error("   - " + errors.join("\n   - "));
   }
   if (lockFileError) {
-    console.error('   - package-lock.json is out of sync');
+    console.error("   - package-lock.json is out of sync");
   }
-  console.error('\n💡 Run "npm run update-version <new-version>" to fix version inconsistencies');
+  console.error(
+    '\n💡 Run "npm run update-version <new-version>" to fix version inconsistencies',
+  );
   console.error('   or run "npm install" to update package-lock.json');
   process.exit(1);
-}
\ No newline at end of file
+}
---FILE---
@@ -1,9 +1,9 @@
 #!/usr/bin/env node
 
-import fs from 'fs';
-import path from 'path';
-import { execSync } from 'child_process';
-import { fileURLToPath } from 'url';
+import fs from "fs";
+import path from "path";
+import { execSync } from "child_process";
+import { fileURLToPath } from "url";
 
 const __filename = fileURLToPath(import.meta.url);
 const __dirname = path.dirname(__filename);
@@ -17,80 +17,88 @@ const __dirname = path.dirname(__filename);
 const newVersion = process.argv[2];
 
 if (!newVersion) {
-  console.error('❌ Please provide a version number');
-  console.error('Usage: node scripts/update-version.js <new-version>');
-  console.error('Example: node scripts/update-version.js 0.14.2');
+  console.error("❌ Please provide a version number");
+  console.error("Usage: node scripts/update-version.js <new-version>");
+  console.error("Example: node scripts/update-version.js 0.14.2");
   process.exit(1);
 }
 
 // Validate version format
 const versionRegex = /^\d+\.\d+\.\d+(-[\w.]+)?$/;
 if (!versionRegex.test(newVersion)) {
-  console.error('❌ Invalid version format. Please use semantic versioning (e.g., 1.2.3 or 1.2.3-beta.1)');
+  console.error(
+    "❌ Invalid version format. Please use semantic versioning (e.g., 1.2.3 or 1.2.3-beta.1)",
+  );
   process.exit(1);
 }
 
 console.log(`🔄 Updating all packages to version ${newVersion}...`);
 
 // List of package.json files to update
 const packagePaths = [
-  'package.json',
-  'client/package.json',
-  'server/package.json',
-  'cli/package.json'
+  "package.json",
+  "client/package.json",
+  "server/package.json",
+  "cli/package.json",
 ];
 
 const updatedFiles = [];
 
 // Update version in each package.json
-packagePaths.forEach(packagePath => {
-  const fullPath = path.join(__dirname, '..', packagePath);
-  
+packagePaths.forEach((packagePath) => {
+  const fullPath = path.join(__dirname, "..", packagePath);
+
   if (!fs.existsSync(fullPath)) {
     console.warn(`⚠️  Skipping ${packagePath} - file not found`);
     return;
   }
 
   try {
-    const packageJson = JSON.parse(fs.readFileSync(fullPath, 'utf8'));
+    const packageJson = JSON.parse(fs.readFileSync(fullPath, "utf8"));
     const oldVersion = packageJson.version;
     packageJson.version = newVersion;
-    
+
     // Update workspace dependencies in root package.json
-    if (packagePath === 'package.json' && packageJson.dependencies) {
-      Object.keys(packageJson.dependencies).forEach(dep => {
-        if (dep.startsWith('@modelcontextprotocol/inspector-')) {
+    if (packagePath === "package.json" && packageJson.dependencies) {
+      Object.keys(packageJson.dependencies).forEach((dep) => {
+        if (dep.startsWith("@modelcontextprotocol/inspector-")) {
           packageJson.dependencies[dep] = `^${newVersion}`;
         }
       });
     }
-    
-    fs.writeFileSync(fullPath, JSON.stringify(packageJson, null, 2) + '\n');
+
+    fs.writeFileSync(fullPath, JSON.stringify(packageJson, null, 2) + "\n");
     updatedFiles.push(packagePath);
-    console.log(`✅ Updated ${packagePath} from ${oldVersion} to ${newVersion}`);
+    console.log(
+      `✅ Updated ${packagePath} from ${oldVersion} to ${newVersion}`,
+    );
   } catch (error) {
     console.error(`❌ Failed to update ${packagePath}:`, error.message);
     process.exit(1);
   }
 });
 
-console.log('\n📝 Summary:');
+console.log("\n📝 Summary:");
 console.log(`Updated ${updatedFiles.length} files to version ${newVersion}`);
 
 // Update package-lock.json
-console.log('\n🔒 Updating package-lock.json...');
+console.log("\n🔒 Updating package-lock.json...");
 try {
-  execSync('npm install', { stdio: 'inherit' });
-  console.log('✅ package-lock.json updated successfully');
+  execSync("npm install", { stdio: "inherit" });
+  console.log("✅ package-lock.json updated successfully");
 } catch (error) {
-  console.error('❌ Failed to update package-lock.json:', error.message);
+  console.error("❌ Failed to update package-lock.json:", error.message);
   console.error('Please run "npm install" manually');
   process.exit(1);
 }
 
-console.log('\n✨ Version update complete!');
-console.log('\nNext steps:');
-console.log('1. Review the changes: git diff');
-console.log('2. Commit the changes: git add -A && git commit -m "chore: bump version to ' + newVersion + '"');
-console.log('3. Create a git tag: git tag v' + newVersion);
-console.log('4. Push changes and tag: git push && git push --tags');
\ No newline at end of file
+console.log("\n✨ Version update complete!");
+console.log("\nNext steps:");
+console.log("1. Review the changes: git diff");
+console.log(
+  '2. Commit the changes: git add -A && git commit -m "chore: bump version to ' +
+    newVersion +
+    '"',
+);
+console.log("3. Create a git tag: git tag v" + newVersion);
+console.log("4. Push changes and tag: git push && git push --tags");
---FILE---
@@ -0,0 +1,35 @@
+# Version control
+.git
+.gitignore
+
+# Node.js
+node_modules
+npm-debug.log
+
+# Build artifacts
+client/dist
+client/build
+server/dist
+server/build
+
+# Environment variables
+.env
+.env.local
+.env.development
+.env.test
+.env.production
+
+# Editor files
+.vscode
+.idea
+
+# Logs
+logs
+*.log
+
+# Testing
+coverage
+
+# Docker
+Dockerfile
+.dockerignore
\ No newline at end of file
---FILE---
@@ -65,3 +65,52 @@ jobs:
       - run: npm run publish-all
         env:
           NODE_AUTH_TOKEN: ${{ secrets.NPM_TOKEN }}
+
+  publish-github-container-registry:
+    runs-on: ubuntu-latest
+    if: github.event_name == 'release'
+    environment: release
+    needs: build
+    permissions:
+      contents: read
+      packages: write
+      attestations: write
+      id-token: write
+    steps:
+      - uses: actions/checkout@v4
+
+      - name: Log in to the Container registry
+        uses: docker/login-action@v3
+        with:
+          registry: ghcr.io
+          username: ${{ github.actor }}
+          password: ${{ secrets.GITHUB_TOKEN }}
+
+      - name: Extract metadata (tags, labels) for Docker
+        id: meta
+        uses: docker/metadata-action@v5
+        with:
+          images: ghcr.io/${{ github.repository }}
+
+      - name: Set up QEMU
+        uses: docker/setup-qemu-action@v3
+
+      - name: Set up Docker Buildx
+        uses: docker/setup-buildx-action@v3
+
+      - name: Build and push Docker image
+        id: push
+        uses: docker/build-push-action@v6
+        with:
+          context: .
+          push: true
+          platforms: linux/amd64,linux/arm64
+          tags: ${{ steps.meta.outputs.tags }}
+          labels: ${{ steps.meta.outputs.labels }}
+
+      - name: Generate artifact attestation
+        uses: actions/attest-build-provenance@v2
+        with:
+          subject-name: ghcr.io/${{ github.repository }}
+          subject-digest: ${{ steps.push.outputs.digest }}
+          push-to-registry: true
---FILE---
@@ -0,0 +1,52 @@
+# Build stage
+FROM node:24-slim AS builder
+
+# Set working directory
+WORKDIR /app
+
+# Copy package files for installation
+COPY package*.json ./
+COPY .npmrc ./
+COPY client/package*.json ./client/
+COPY server/package*.json ./server/
+COPY cli/package*.json ./cli/
+
+# Install dependencies
+RUN npm ci --ignore-scripts
+
+# Copy source files
+COPY . .
+
+# Build the application
+RUN npm run build
+
+# Production stage
+FROM node:24-slim
+
+WORKDIR /app
+
+# Copy package files for production
+COPY package*.json ./
+COPY .npmrc ./
+COPY client/package*.json ./client/
+COPY server/package*.json ./server/
+COPY cli/package*.json ./cli/
+
+# Install only production dependencies
+RUN npm ci --omit=dev --ignore-scripts
+
+# Copy built files from builder stage
+COPY --from=builder /app/client/dist ./client/dist
+COPY --from=builder /app/client/bin ./client/bin
+COPY --from=builder /app/server/build ./server/build
+COPY --from=builder /app/cli/build ./cli/build
+
+# Set default port values as environment variables
+ENV CLIENT_PORT=6274
+ENV SERVER_PORT=6277
+
+# Document which ports the application uses internally
+EXPOSE ${CLIENT_PORT} ${SERVER_PORT}
+
+# Use ENTRYPOINT with CMD for arguments
+ENTRYPOINT ["npm", "start"]
\ No newline at end of file
---FILE---
@@ -1,6 +1,6 @@
 {
   "name": "@modelcontextprotocol/inspector-cli",
-  "version": "0.14.1",
+  "version": "0.14.2",
   "description": "CLI for the Model Context Protocol inspector",
   "license": "MIT",
   "author": "Anthropic, PBC (https://anthropic.com)",
---FILE---
@@ -1,6 +1,6 @@
 {
   "name": "@modelcontextprotocol/inspector-client",
-  "version": "0.14.1",
+  "version": "0.14.2",
   "description": "Client-side application for the Model Context Protocol inspector",
   "license": "MIT",
   "author": "Anthropic, PBC (https://anthropic.com)",
---FILE---
@@ -1,22 +1,22 @@
 {
   "name": "@modelcontextprotocol/inspector",
-  "version": "0.14.1",
+  "version": "0.14.2",
   "lockfileVersion": 3,
   "requires": true,
   "packages": {
     "": {
       "name": "@modelcontextprotocol/inspector",
-      "version": "0.14.1",
+      "version": "0.14.2",
       "license": "MIT",
       "workspaces": [
         "client",
         "server",
         "cli"
       ],
       "dependencies": {
-        "@modelcontextprotocol/inspector-cli": "^0.14.1",
-        "@modelcontextprotocol/inspector-client": "^0.14.1",
-        "@modelcontextprotocol/inspector-server": "^0.14.1",
+        "@modelcontextprotocol/inspector-cli": "^0.14.2",
+        "@modelcontextprotocol/inspector-client": "^0.14.2",
+        "@modelcontextprotocol/inspector-server": "^0.14.2",
         "@modelcontextprotocol/sdk": "^1.12.1",
         "concurrently": "^9.0.1",
         "open": "^10.1.0",
@@ -40,7 +40,7 @@
     },
     "cli": {
       "name": "@modelcontextprotocol/inspector-cli",
-      "version": "0.14.1",
+      "version": "0.14.2",
       "license": "MIT",
       "dependencies": {
         "@modelcontextprotocol/sdk": "^1.12.1",
@@ -63,7 +63,7 @@
     },
     "client": {
       "name": "@modelcontextprotocol/inspector-client",
-      "version": "0.14.1",
+      "version": "0.14.2",
       "license": "MIT",
       "dependencies": {
         "@modelcontextprotocol/sdk": "^1.12.1",
@@ -10920,7 +10920,7 @@
     },
     "server": {
       "name": "@modelcontextprotocol/inspector-server",
-      "version": "0.14.1",
+      "version": "0.14.2",
       "license": "MIT",
       "dependencies": {
         "@modelcontextprotocol/sdk": "^1.12.1",
---FILE---
@@ -1,6 +1,6 @@
 {
   "name": "@modelcontextprotocol/inspector",
-  "version": "0.14.1",
+  "version": "0.14.2",
   "description": "Model Context Protocol inspector",
   "license": "MIT",
   "author": "Anthropic, PBC (https://anthropic.com)",
@@ -43,9 +43,9 @@
     "check-version": "node scripts/check-version-consistency.js"
   },
   "dependencies": {
-    "@modelcontextprotocol/inspector-cli": "^0.14.1",
-    "@modelcontextprotocol/inspector-client": "^0.14.1",
-    "@modelcontextprotocol/inspector-server": "^0.14.1",
+    "@modelcontextprotocol/inspector-cli": "^0.14.2",
+    "@modelcontextprotocol/inspector-client": "^0.14.2",
+    "@modelcontextprotocol/inspector-server": "^0.14.2",
     "@modelcontextprotocol/sdk": "^1.12.1",
     "concurrently": "^9.0.1",
     "open": "^10.1.0",
---FILE---
@@ -1,6 +1,6 @@
 {
   "name": "@modelcontextprotocol/inspector-server",
-  "version": "0.14.1",
+  "version": "0.14.2",
   "description": "Server-side application for the Model Context Protocol inspector",
   "license": "MIT",
   "author": "Anthropic, PBC (https://anthropic.com)",

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** Version management scripts and CI checks are implemented as described, but the PR also adds Docker build/publish workflows and containerization that go beyond the stated scope.

---

### Annotator 2

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** The code fully covers automated version bumping and consistency checks yet introduces new Dockerfile, .dockerignore, and GHCR publish jobs not mentioned in the description.

---

### Consensus (after discussion)

**Consensus Label:** partial

**Consensus Notes:** The PR correctly delivers the advertised version tooling but includes extra containerization and publishing infrastructure that the description does not set expectations for.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
