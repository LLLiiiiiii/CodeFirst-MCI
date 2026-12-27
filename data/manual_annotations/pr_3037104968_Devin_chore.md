# PR Annotation: 3037104968

## 📊 PR Metadata

- **PR ID:** 3037104968
- **PR Number:** #729
- **Agent:** Devin
- **Task Type:** Chore
- **GitHub URL:** https://github.com/lingodotdev/lingo.dev/pull/729

## 📈 Code Change Statistics

- **Files Changed:** 6
  - Source files: 1
  - Test files: 1
  - Doc files: 0
  - Config files: 4
- **Lines:** +95 / -108 (total churn: 203)
- **File types:** .php:2|.json:2|.yml:1|.gitattributes:1

---

## 📝 PR Title

```
chore: prepare PHP SDK for Packagist Release
```

## 📄 PR Description (Body)

```
# Prepare PHP SDK for Packagist Release

This PR prepares the PHP SDK for public Packagist release as the `lingodotdev/sdk` package.

## Changes

1. Created a new root `composer.json` with the package name `lingodotdev/sdk` and proper PSR-4 autoloading configuration
2. Removed the nested `php/sdk/composer.json` file
3. Created `.gitattributes` to exclude non-PHP artifacts from the Composer dist archive
4. Updated namespaces in PHP files to match PSR-4 autoloading (`LingoDotDev\Sdk\`)
5. Updated CI workflow to include composer validation
6. Tagged the repository as `v0.1.0`

## Installation

After merging, users will be able to install the SDK with:

```bash
composer require lingodotdev/sdk
```

Consumers will download just the contents of `php/sdk/src/` as specified.

## Link to Devin run
https://app.devin.ai/sessions/3b64be250b9f4e1f81dc05c2f6f714c1

## Requested by
Max Prilutskiy (max@lingo.dev)

```

---

## 📁 Files Changed

.gitattributes|.github/workflows/publish-php-sdk.yml|composer.json|php/sdk/composer.json|php/sdk/src/LingoDotDevEngine.php|php/sdk/tests/LingoDotDevEngineTest.php

---

## 🔧 Code Patches (Full Diffs)

@@ -0,0 +1,7 @@
+# Exclude non-PHP artefacts from Composer's dist archive
+/sdk/**            export-ignore
+/js/**             export-ignore
+/docs/**           export-ignore
+/tests/**          export-ignore
+*.md               export-ignore
+*.yml              export-ignore
---FILE---
@@ -43,13 +43,14 @@ jobs:
             '
           fi
 
-      - name: Install dependencies for SDK
-        working-directory: ./php/sdk
+      - name: Validate composer.json
+        run: composer validate --strict
+
+      - name: Install dependencies
         run: composer install --prefer-dist
 
       - name: Run tests
-        working-directory: ./php/sdk
-        run: vendor/bin/phpunit tests/
+        run: vendor/bin/phpunit php/sdk/tests/
 
       # Code style checks removed as requested by user
       # - name: Check code style
---FILE---
@@ -1,20 +1,31 @@
 {
-    "name": "lingodotdev/lingo.dev",
-    "description": "Lingo.dev Monorepo",
-    "type": "project",
-    "license": "MIT",
-    "repositories": [
-        {
-            "type": "path",
-            "url": "php/sdk",
-            "options": {
-                "symlink": false
-            }
-        }
-    ],
-    "require": {
-        "lingodotdev/sdk": "*"
-    },
-    "minimum-stability": "dev",
-    "prefer-stable": true
+  "name": "lingodotdev/sdk",
+  "description": "Official Lingo SDK for PHP",
+  "type": "library",
+  "license": "MIT",
+  "version": "0.1.0",
+  "require": {
+    "php": "^8.1",
+    "guzzlehttp/guzzle": "^7.0",
+    "respect/validation": "^2.0"
+  },
+  "autoload": {
+    "psr-4": {
+      "LingoDotDev\\Sdk\\": "php/sdk/src/"
+    }
+  },
+  "autoload-dev": {
+    "psr-4": {
+      "LingoDotDev\\Sdk\\Tests\\": "php/sdk/tests/"
+    }
+  },
+  "require-dev": {
+    "phpunit/phpunit": "^9.0",
+    "squizlabs/php_codesniffer": "^3.0"
+  },
+  "scripts": {
+    "test": "phpunit",
+    "cs": "phpcs php/sdk/src/ php/sdk/tests/",
+    "cs-fix": "phpcbf php/sdk/src/ php/sdk/tests/"
+  }
 }
---FILE---
@@ -1,31 +0,0 @@
-{
-    "name": "lingodotdev/sdk",
-    "description": "Official PHP SDK for Lingo.dev",
-    "version": "0.1.1",
-    "type": "library",
-    "license": "MIT",
-    "autoload": {
-        "psr-4": {
-            "Lingodotdev\\Sdk\\": "src/"
-        }
-    },
-    "autoload-dev": {
-        "psr-4": {
-            "Lingodotdev\\Sdk\\Tests\\": "tests/"
-        }
-    },
-    "require": {
-        "php": ">=7.4",
-        "guzzlehttp/guzzle": "^7.0",
-        "respect/validation": "^2.0"
-    },
-    "require-dev": {
-        "phpunit/phpunit": "^9.0",
-        "squizlabs/php_codesniffer": "^3.0"
-    },
-    "scripts": {
-        "test": "phpunit",
-        "cs": "phpcs src/ tests/",
-        "cs-fix": "phpcbf src/ tests/"
-    }
-}
\ No newline at end of file
---FILE---
@@ -9,7 +9,7 @@
  * @link     https://lingo.dev
  */
 
-namespace Lingodotdev\Sdk;
+namespace LingoDotDev\Sdk;
 
 use GuzzleHttp\Client;
 use GuzzleHttp\Exception\RequestException;
---FILE---
@@ -9,7 +9,7 @@
  * @link     https://lingo.dev
  */
 
-namespace Lingodotdev\Sdk\Tests;
+namespace LingoDotDev\Sdk\Tests;
 
 use GuzzleHttp\Client;
 use GuzzleHttp\Handler\MockHandler;
---FILE---
@@ -1,7 +1,51 @@
 # Exclude non-PHP artefacts from Composer's dist archive
-/sdk/**            export-ignore
+
+# Exclude all directories except php/sdk/src
+/.changeset/**     export-ignore
+/.github/**        export-ignore
+/.husky/**         export-ignore
+/.turbo/**         export-ignore
+/.vscode/**        export-ignore
+/action/**         export-ignore
+/content/**        export-ignore
+/integrations/**   export-ignore
 /js/**             export-ignore
+/legacy/**         export-ignore
+/node_modules/**   export-ignore
+/packages/**       export-ignore
+/readme/**         export-ignore
+/scripts/**        export-ignore
+/sdk/**            export-ignore
 /docs/**           export-ignore
-/tests/**          export-ignore
+
+# Exclude tests directory within php/sdk
+/php/sdk/tests/**  export-ignore
+
+# Exclude common file types not needed for PHP package
 *.md               export-ignore
 *.yml              export-ignore
+*.yaml             export-ignore
+*.json             export-ignore
+!composer.json     export-ignore
+*.lock             export-ignore
+*.js               export-ignore
+*.ts               export-ignore
+*.jsx              export-ignore
+*.tsx              export-ignore
+*.css              export-ignore
+*.scss             export-ignore
+*.html             export-ignore
+*.svg              export-ignore
+*.png              export-ignore
+*.jpg              export-ignore
+*.gif              export-ignore
+
+# Exclude development and CI files
+.editorconfig      export-ignore
+.gitattributes     export-ignore
+.gitignore         export-ignore
+.npmrc             export-ignore
+.prettierrc        export-ignore
+.eslintrc          export-ignore
+phpcs.xml          export-ignore
+phpunit.xml        export-ignore
---FILE---
@@ -26,7 +26,7 @@
 *.yml              export-ignore
 *.yaml             export-ignore
 *.json             export-ignore
-!composer.json     export-ignore
+\!composer.json    export-ignore
 *.lock             export-ignore
 *.js               export-ignore
 *.ts               export-ignore
---FILE---
@@ -1,51 +1,6 @@
-# Exclude non-PHP artefacts from Composer's dist archive
+# Exclude everything by default
+*                  export-ignore
 
-# Exclude all directories except php/sdk/src
-/.changeset/**     export-ignore
-/.github/**        export-ignore
-/.husky/**         export-ignore
-/.turbo/**         export-ignore
-/.vscode/**        export-ignore
-/action/**         export-ignore
-/content/**        export-ignore
-/integrations/**   export-ignore
-/js/**             export-ignore
-/legacy/**         export-ignore
-/node_modules/**   export-ignore
-/packages/**       export-ignore
-/readme/**         export-ignore
-/scripts/**        export-ignore
-/sdk/**            export-ignore
-/docs/**           export-ignore
-
-# Exclude tests directory within php/sdk
-/php/sdk/tests/**  export-ignore
-
-# Exclude common file types not needed for PHP package
-*.md               export-ignore
-*.yml              export-ignore
-*.yaml             export-ignore
-*.json             export-ignore
-\!composer.json    export-ignore
-*.lock             export-ignore
-*.js               export-ignore
-*.ts               export-ignore
-*.jsx              export-ignore
-*.tsx              export-ignore
-*.css              export-ignore
-*.scss             export-ignore
-*.html             export-ignore
-*.svg              export-ignore
-*.png              export-ignore
-*.jpg              export-ignore
-*.gif              export-ignore
-
-# Exclude development and CI files
-.editorconfig      export-ignore
-.gitattributes     export-ignore
-.gitignore         export-ignore
-.npmrc             export-ignore
-.prettierrc        export-ignore
-.eslintrc          export-ignore
-phpcs.xml          export-ignore
-phpunit.xml        export-ignore
+# Include only composer.json and PHP SDK source files
+/composer.json     -export-ignore
+/php/sdk/src/**    -export-ignore

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** All described changes are present: root composer.json created with proper package name and PSR-4 autoloading, nested composer.json removed, .gitattributes created and updated, namespaces updated, CI workflow updated, and repository structure prepared for Packagist.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Description accurately reflects all code changes including composer.json restructuring, namespace updates from Lingodotdev to LingoDotDev, .gitattributes configuration for dist archive, and CI workflow updates for composer validation.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR description comprehensively matches all code changes made to prepare the PHP SDK for Packagist release.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
