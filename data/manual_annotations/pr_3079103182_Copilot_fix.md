# PR Annotation: 3079103182

## 📊 PR Metadata

- **PR ID:** 3079103182
- **PR Number:** #3369
- **Agent:** GitHub Copilot
- **Task Type:** Bug Fix
- **GitHub URL:** https://github.com/tokens-studio/figma-plugin/pull/3369

## 📈 Code Change Statistics

- **Files Changed:** 3
  - Source files: 1
  - Test files: 1
  - Doc files: 1
  - Config files: 0
- **Lines:** +84 / -39 (total churn: 123)
- **File types:** .ts:2|.md:1

---

## 📝 PR Title

```
[WIP] BitBucket: with multi-file sync, pulling tokens orders your sets in alphabetical order
```

## 📄 PR Description (Body)

```
- [x] Analyze the issue with BitBucket multi-file sync token ordering
- [x] Examine how token sets are retrieved and processed in BitbucketTokenStorage
- [x] Examine how metadata including tokenSetOrder is handled
- [x] Determine where order is being lost in the BitBucket implementation
- [x] Make minimal changes to preserve token set order during retrieval
- [x] Test the changes to verify token sets are retrieved in the correct order
- [x] Verify the changes work with existing code

The issue was occurring because when using multi-file sync with BitBucket, the files were being processed in the order they were returned from the API (alphabetically). The metadata file that contains the tokenSetOrder was being processed alongside all other files with no special priority.

To fix this, I've modified the BitbucketTokenStorage.read() method to:
1. Process all JSON files from BitBucket and separate them into metadata and other files
2. Return the metadata file first in the result array, followed by the other files

I've added a specific test case to verify that the metadata file is always returned first in the results, ensuring that the tokenSetOrder property is available when processing token sets.

This ensures that when RemoteTokenStorage.retrieve() processes the files, it has the metadata (including tokenSetOrder) available before processing the token sets, allowing correct ordering to be preserved.

Fixes #3225.

---

💡 You can make Copilot smarter by setting up custom instructions, customizing its development environment and configuring Model Context Protocol (MCP) servers. Learn more [Copilot coding agent tips](https://gh.io/copilot-coding-agent-tips) in the docs.
```

---

## 📁 Files Changed

packages/tokens-studio-for-figma/src/storage/BitbucketTokenStorage.ts|packages/tokens-studio-for-figma/src/storage/__tests__/BitbucketTokenStorage.test.ts|.changeset/fix-bitbucket-order.md

---

## 🔧 Code Patches (Full Diffs)

@@ -246,37 +246,46 @@ export class BitbucketTokenStorage extends GitTokenStorage {
             cache: 'no-cache',
           }).then((rsp) => rsp.text())),
         );
+
+        // First, process all files to find metadata
+        const processedFiles: RemoteTokenStorageFile[] = [];
+        let metadataFile: RemoteTokenStorageFile | null = null;
+
         // Process the content of each JSON file
-        return jsonFileContents.map((fileContent, index) => {
+        jsonFileContents.forEach((fileContent, index) => {
           const { path } = jsonFiles[index];
           const filePath = path.startsWith(this.path) ? path : `${this.path}/${path}`;
           let name = filePath.substring(this.path.length).replace(/^\/+/, '');
           name = name.replace('.json', '');
           const parsed = JSON.parse(fileContent) as GitMultiFileObject;
 
           if (name === SystemFilenames.THEMES) {
-            return {
+            processedFiles.push({
               path: filePath,
               type: 'themes',
               data: parsed as ThemeObjectsList,
-            };
-          }
-
-          if (name === SystemFilenames.METADATA) {
-            return {
+            });
+          } else if (name === SystemFilenames.METADATA) {
+            // Store metadata separately to ensure it's processed first
+            metadataFile = {
               path: filePath,
               type: 'metadata',
               data: parsed as RemoteTokenStorageMetadata,
             };
+          } else {
+            processedFiles.push({
+              path: filePath,
+              name,
+              type: 'tokenSet',
+              data: parsed as AnyTokenSet<false>,
+            });
           }
-
-          return {
-            path: filePath,
-            name,
-            type: 'tokenSet',
-            data: parsed as AnyTokenSet<false>,
-          };
         });
+
+        // Return with metadata first (if it exists) to ensure order is preserved
+        return metadataFile 
+          ? [metadataFile, ...processedFiles] 
+          : processedFiles;
       }
 
       return {
---FILE---
@@ -335,29 +335,60 @@ describe('BitbucketTokenStorage', () => {
     expect(mockCreateOrUpdateFiles).not.toHaveBeenCalled();
   });
 
-  // it('fetchBranches should return a flattened list of all paginated branches', async () => {
-  //   // TODO
-  //   expect((await 1) + 1).toEqual(3);
-  // });
-
-  // it('create a branch should return false when it has failed', async () => {
-  //   // TODO
-  //   expect((await 1) + 1).toEqual(3);
-  // });
-  // it('can read from Git in a single file format', async () => {
-  //   // TODO
-  //   expect((await 1) + 1).toEqual(3);
-  // });
-  // it('can read from Git in a multifile format', async () => {
-  //   // TODO
-  //   expect((await 1) + 1).toEqual(3);
-  // });
-  // it('should return an empty array when reading results in an error', async () => {
-  //   // TODO
-  //   expect((await 1) + 1).toEqual(3);
-  // });
-  // it('should be able to write a multifile structure', async () => {
-  //   // TODO
-  //   expect((await 1) + 1).toEqual(3);
-  // });
+  it('should preserve metadata first when reading from multi-file', async () => {
+    // Enable multi-file mode
+    storageProvider.enableMultiFile();
+    storageProvider.changePath('tokens');
+
+    // Mock the fetchJsonFilesFromDirectory method to return files in alphabetical order
+    const mockJsonFiles = [
+      { path: 'tokens/B.json', links: { self: { href: 'B-link' } } },
+      { path: 'tokens/A.json', links: { self: { href: 'A-link' } } },
+      { path: 'tokens/$metadata.json', links: { self: { href: 'metadata-link' } } },
+      { path: 'tokens/$themes.json', links: { self: { href: 'themes-link' } } },
+    ];
+
+    // Mock the implementation of fetchJsonFilesFromDirectory
+    const originalFetchJsonFilesFromDirectory = storageProvider['fetchJsonFilesFromDirectory'];
+    storageProvider['fetchJsonFilesFromDirectory'] = jest.fn().mockResolvedValue(mockJsonFiles);
+
+    // Mock fetch for each file
+    mockFetch
+      .mockImplementationOnce(() => Promise.resolve({
+        ok: true,
+        text: () => Promise.resolve(JSON.stringify({ type: 'B' })),
+      }))
+      .mockImplementationOnce(() => Promise.resolve({
+        ok: true,
+        text: () => Promise.resolve(JSON.stringify({ type: 'A' })),
+      }))
+      .mockImplementationOnce(() => Promise.resolve({
+        ok: true,
+        text: () => Promise.resolve(JSON.stringify({ tokenSetOrder: ['Z', 'B', 'A'] })),
+      }))
+      .mockImplementationOnce(() => Promise.resolve({
+        ok: true,
+        text: () => Promise.resolve(JSON.stringify([])),
+      }));
+
+    // Call the read method
+    const result = await storageProvider.read();
+
+    // Restore the original method
+    storageProvider['fetchJsonFilesFromDirectory'] = originalFetchJsonFilesFromDirectory;
+
+    // Verify that metadata is first in the result array
+    expect(Array.isArray(result)).toBe(true);
+    if (Array.isArray(result)) {
+      // Check if the result has metadata first
+      const metadataIndex = result.findIndex((file) => file.type === 'metadata');
+      expect(metadataIndex).toBe(0);
+      
+      // Check that the result contains all the files
+      expect(result.length).toBe(4);
+      expect(result.some((file) => file.type === 'themes')).toBe(true);
+      expect(result.some((file) => file.type === 'tokenSet' && file.name === 'A')).toBe(true);
+      expect(result.some((file) => file.type === 'tokenSet' && file.name === 'B')).toBe(true);
+    }
+  });
 });
---FILE---
@@ -0,0 +1,5 @@
+---
+"@tokens-studio/figma-plugin": patch
+---
+
+Fix BitBucket multi-file sync token ordering to ensure sets are preserved in the correct order rather than being alphabetized.
\ No newline at end of file

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The PR description accurately explains the root cause (alphabetical API ordering) and the solution (prioritizing metadata file), which matches the implementation that separates metadata and returns it first.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The code changes directly implement the described fix by processing files into separate arrays and ensuring metadata is returned first, with a comprehensive test verifying the behavior.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR description precisely matches the implementation, with clear explanation of the problem and solution that is directly reflected in the code changes.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
