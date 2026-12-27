# PR Annotation: 3119422525

## 📊 PR Metadata

- **PR ID:** 3119422525
- **PR Number:** #2051
- **Agent:** OpenAI Codex
- **Task Type:** Test
- **GitHub URL:** https://github.com/onlook-dev/onlook/pull/2051

## 📈 Code Change Statistics

- **Files Changed:** 3
  - Source files: 1
  - Test files: 1
  - Doc files: 0
  - Config files: 1
- **Lines:** +288 / -9 (total churn: 297)
- **File types:** .ts:2|.json:1

---

## 📝 PR Title

```
Add localization test suite
```

## 📄 PR Description (Body)

```
## Summary
- add localization tests to verify keys, structure, and placeholders across translation files

## Testing
- `bun install --no-progress`
- `bun test` *(fails: 9 failing tests)*

------
https://chatgpt.com/codex/tasks/task_e_6840d721d0e8832387f0c6db39da0d68
<!-- ELLIPSIS_HIDDEN -->


----

> [!IMPORTANT]
> Add localization test suite to ensure consistency in translation files and reformat code for readability.
> 
>   - **Localization Tests**:
>     - Added `messages.test.ts` to test localization files for key consistency, structure, and placeholders.
>     - Tests ensure all translation files have the same keys and structure as the English reference.
>     - Checks for valid interpolation placeholders in all translation files.
>   - **JSON Changes**:
>     - Renamed `loginToPublish` to `loginToEdit` in `ko.json`.
>   - **Code Formatting**:
>     - Reformatted `computeWindowMetadata` in `window-metadata.ts` for better readability.
> 
> <sup>This description was created by </sup>[<img alt="Ellipsis" src="https://img.shields.io/badge/Ellipsis-blue?color=175173">](https://www.ellipsis.dev?ref=onlook-dev%2Fonlook&utm_source=github&utm_medium=referral)<sup> for 59e495da5e8001a229160032abc5ab85984a17af. You can [customize](https://app.ellipsis.dev/onlook-dev/settings/summaries) this summary. It will automatically update as commits are pushed.</sup>


<!-- ELLIPSIS_HIDDEN -->
```

---

## 📁 Files Changed

apps/web/client/test/messages.test.ts|packages/utility/src/window-metadata.ts|apps/web/client/messages/ko.json

---

## 🔧 Code Patches (Full Diffs)

@@ -0,0 +1,285 @@
+import { describe, expect, test } from 'bun:test';
+import { readdir } from 'fs/promises';
+import path from 'path';
+
+// Path to locales directory
+const LOCALES_DIR = path.join(import.meta.dir, '../messages');
+
+// Helper function to get all translation files
+async function getTranslationFiles() {
+    const locales = await readdir(LOCALES_DIR);
+    const translationFiles: { locale: string; path: string }[] = [];
+
+    for (const locale of locales) {
+        const localePath = path.join(LOCALES_DIR, locale);
+        const stats = await Bun.file(localePath).stat();
+
+        if (stats.isFile() && locale.endsWith('.json')) {
+            translationFiles.push({ locale: locale.replace('.json', ''), path: localePath });
+        }
+    }
+
+    return translationFiles;
+}
+
+// Helper function to read and parse a JSON file
+async function readJsonFile(filePath: string) {
+    const file = Bun.file(filePath);
+    const content = await file.text();
+    return JSON.parse(content);
+}
+
+// Helper function to get all keys from an object (recursively)
+function getAllKeys(obj: any, prefix = ''): string[] {
+    let keys: string[] = [];
+
+    for (const key in obj) {
+        const newPrefix = prefix ? `${prefix}.${key}` : key;
+
+        if (typeof obj[key] === 'object' && obj[key] !== null && !Array.isArray(obj[key])) {
+            // Recursively get keys for nested objects
+            keys = [...keys, ...getAllKeys(obj[key], newPrefix)];
+        } else {
+            keys.push(newPrefix);
+        }
+    }
+
+    return keys;
+}
+
+// Helper function to check if a key exists in an object
+function hasKey(obj: any, keyPath: string): boolean {
+    const parts = keyPath.split('.');
+    let current = obj;
+
+    for (const part of parts) {
+        if (current === undefined || current === null || typeof current !== 'object') {
+            return false;
+        }
+
+        current = current[part];
+    }
+
+    return current !== undefined;
+}
+
+// Helper function to get value at a specific key path
+function getValueAtPath(obj: any, keyPath: string): any {
+    const parts = keyPath.split('.');
+    let current = obj;
+
+    for (const part of parts) {
+        if (current === undefined || current === null || typeof current !== 'object') {
+            return undefined;
+        }
+
+        current = current[part];
+    }
+
+    return current;
+}
+
+describe('Localization Files', () => {
+    test('all locales should have translation files', async () => {
+        const translationFiles = await getTranslationFiles();
+        expect(translationFiles.length).toBeGreaterThan(0);
+
+        // Log the found locales for debugging
+        console.log('Found locales:', translationFiles.map((f) => f.locale).join(', '));
+    });
+
+    test('all translation files should have the same keys', async () => {
+        const translationFiles = await getTranslationFiles();
+        expect(translationFiles.length).toBeGreaterThan(0);
+
+        // Use English as the reference
+        const referenceLocale = translationFiles.find((f) => f.locale === 'en');
+        expect(referenceLocale).toBeDefined();
+
+        if (!referenceLocale) {
+            throw new Error('Reference locale (en) not found');
+        }
+
+        const referenceJson = await readJsonFile(referenceLocale.path);
+        const referenceKeys = getAllKeys(referenceJson).sort();
+
+        // Check each locale against the reference
+        for (const file of translationFiles) {
+            if (file.locale === 'en') {
+                continue;
+            } // Skip the reference locale
+
+            const json = await readJsonFile(file.path);
+            const keys = getAllKeys(json).sort();
+
+            // Check if all reference keys exist in this locale
+            const missingKeys = referenceKeys.filter((key) => !hasKey(json, key));
+
+            if (missingKeys.length > 0) {
+                console.error(`Locale ${file.locale} is missing keys:`, missingKeys);
+            }
+
+            expect(missingKeys.length).toBe(0);
+            if (missingKeys.length > 0) {
+                console.error(
+                    `Locale ${file.locale} is missing ${missingKeys.length} keys: ${missingKeys.slice(0, 5).join(', ')}${missingKeys.length > 5 ? '...' : ''}`,
+                );
+            }
+
+            // Check if this locale has extra keys not in the reference
+            const extraKeys = keys.filter((key) => !hasKey(referenceJson, key));
+
+            if (extraKeys.length > 0) {
+                console.error(`Locale ${file.locale} has extra keys:`, extraKeys);
+            }
+
+            expect(extraKeys.length).toBe(0);
+            if (extraKeys.length > 0) {
+                console.error(
+                    `Locale ${file.locale} has ${extraKeys.length} extra keys: ${extraKeys.slice(0, 5).join(', ')}${extraKeys.length > 5 ? '...' : ''}`,
+                );
+            }
+        }
+    });
+
+    test('all translation files should have the same structure (value types)', async () => {
+        const translationFiles = await getTranslationFiles();
+
+        // Use English as the reference
+        const referenceLocale = translationFiles.find((f) => f.locale === 'en');
+        expect(referenceLocale).toBeDefined();
+
+        if (!referenceLocale) {
+            throw new Error('Reference locale (en) not found');
+        }
+
+        const referenceJson = await readJsonFile(referenceLocale.path);
+        const referenceKeys = getAllKeys(referenceJson);
+
+        // Check each locale against the reference
+        for (const file of translationFiles) {
+            if (file.locale === 'en') {
+                continue;
+            } // Skip the reference locale
+
+            const json = await readJsonFile(file.path);
+
+            // Check if all values have the same type
+            const typeMismatches: { key: string; refType: string; actualType: string }[] = [];
+
+            for (const key of referenceKeys) {
+                const refValue = getValueAtPath(referenceJson, key);
+                const actualValue = getValueAtPath(json, key);
+
+                if (actualValue === undefined) {
+                    continue;
+                } // Already checked in the previous test
+
+                const refType = Array.isArray(refValue) ? 'array' : typeof refValue;
+                const actualType = Array.isArray(actualValue) ? 'array' : typeof actualValue;
+
+                if (refType !== actualType) {
+                    typeMismatches.push({
+                        key,
+                        refType,
+                        actualType,
+                    });
+                }
+            }
+
+            if (typeMismatches.length > 0) {
+                console.error(`Locale ${file.locale} has type mismatches:`, typeMismatches);
+            }
+
+            expect(typeMismatches.length).toBe(0);
+            if (typeMismatches.length > 0) {
+                console.error(
+                    `Locale ${file.locale} has ${typeMismatches.length} type mismatches: ${typeMismatches
+                        .slice(0, 3)
+                        .map((m) => `${m.key} (expected ${m.refType}, got ${m.actualType})`)
+                        .join(', ')}${typeMismatches.length > 3 ? '...' : ''}`,
+                );
+            }
+        }
+    });
+
+    test('all translation files should have valid interpolation placeholders', async () => {
+        const translationFiles = await getTranslationFiles();
+
+        // Use English as the reference
+        const referenceLocale = translationFiles.find((f) => f.locale === 'en');
+        expect(referenceLocale).toBeDefined();
+
+        if (!referenceLocale) {
+            throw new Error('Reference locale (en) not found');
+        }
+
+        const referenceJson = await readJsonFile(referenceLocale.path);
+        const referenceKeys = getAllKeys(referenceJson);
+
+        // Find all string values with interpolation placeholders like {{name}}
+        const placeholderRegex = /\{\{([^}]+)\}\}/g;
+        const keysWithPlaceholders = new Map<string, Set<string>>();
+
+        for (const key of referenceKeys) {
+            const value = getValueAtPath(referenceJson, key);
+
+            if (typeof value === 'string') {
+                const matches = [...value.matchAll(placeholderRegex)];
+
+                if (matches.length > 0) {
+                    const placeholders = new Set(matches.map((m) => m[1]));
+                    keysWithPlaceholders.set(key, placeholders);
+                }
+            }
+        }
+
+        // Check each locale for matching placeholders
+        for (const file of translationFiles) {
+            if (file.locale === 'en') {
+                continue;
+            } // Skip the reference locale
+
+            const json = await readJsonFile(file.path);
+            const placeholderMismatches: { key: string; missing: string[]; extra: string[] }[] = [];
+
+            for (const [key, refPlaceholders] of keysWithPlaceholders.entries()) {
+                const value = getValueAtPath(json, key);
+
+                if (typeof value !== 'string') {
+                    continue;
+                } // Already checked in previous tests
+
+                const matches = [...value.matchAll(placeholderRegex)];
+                const actualPlaceholders = new Set(matches.map((m) => m[1]));
+
+                const missing = [...refPlaceholders].filter((p) => !actualPlaceholders.has(p));
+                const extra = [...actualPlaceholders].filter((p) => !refPlaceholders.has(p));
+
+                if (missing.length > 0 || extra.length > 0) {
+                    placeholderMismatches.push({ key, missing, extra });
+                }
+            }
+
+            if (placeholderMismatches.length > 0) {
+                console.error(
+                    `Locale ${file.locale} has placeholder mismatches:`,
+                    placeholderMismatches,
+                );
+            }
+
+            expect(placeholderMismatches.length).toBe(0);
+            if (placeholderMismatches.length > 0) {
+                console.error(
+                    `Locale ${file.locale} has ${placeholderMismatches.length} placeholder mismatches: ${placeholderMismatches
+                        .slice(0, 3)
+                        .map(
+                            (m) =>
+                                `${m.key} (missing: ${m.missing.join(', ')}, extra: ${m.extra.join(', ')})`,
+                        )
+                        .join('; ')}${placeholderMismatches.length > 3 ? '...' : ''}`,
+                );
+            }
+        }
+    });
+});
---FILE---
@@ -1,18 +1,12 @@
 import { DEVICE_OPTIONS, Orientation, Theme } from '@onlook/constants';
 import type { WindowMetadata } from '@onlook/models';
 
-export const computeWindowMetadata = (
-    width: string,
-    height: string,
-): WindowMetadata => {
+export const computeWindowMetadata = (width: string, height: string): WindowMetadata => {
     const numericWidth = Number(width);
     const numericHeight = Number(height);
 
     return {
-        orientation:
-            numericWidth > numericHeight
-                ? Orientation.Landscape
-                : Orientation.Portrait,
+        orientation: numericWidth > numericHeight ? Orientation.Landscape : Orientation.Portrait,
         aspectRatioLocked: true,
         device: computeDevice(numericWidth, numericHeight),
         theme: Theme.System,
---FILE---
@@ -85,7 +85,7 @@
             "github": "GitHub으로 로그인",
             "google": "Google로 로그인",
             "lastUsed": "마지막으로 로그인한 계정",
-            "loginToPublish": "편집하려면 로그인하세요",
+            "loginToEdit": "편집하려면 로그인하세요",
             "shareProjects": "프로젝트를 공유하고, 협업하고, 코드로 더 많은 디자인을 해보세요."
         },
         "terms": {

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR message accurately describes the localization test suite, but omits the code formatting changes and JSON key rename that are also included in the changes.

---

### Annotator 2

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** Main PR description only mentions adding tests, while the code also includes function reformatting and a translation key rename that aren't mentioned in the primary description.

---

### Consensus (after discussion)

**Consensus Label:** partial

**Consensus Notes:** Both annotators agree the PR message correctly describes the main test addition but misses the formatting and key rename changes.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
