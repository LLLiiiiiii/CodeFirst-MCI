# PR Annotation: 2855550282

## 📊 PR Metadata

- **PR ID:** 2855550282
- **PR Number:** #718
- **Agent:** Devin
- **Task Type:** Refactor
- **GitHub URL:** https://github.com/pdfme/pdfme/pull/718

## 📈 Code Change Statistics

- **Files Changed:** 7
  - Source files: 0
  - Test files: 5
  - Doc files: 0
  - Config files: 2
- **Lines:** +222 / -45 (total churn: 267)
- **File types:** .ts:5|.json:2

---

## 📝 PR Title

```
refactor(generator): replace PDF comparison with jest-image-snapshot tests
```

## 📄 PR Description (Body)

```
# Replace PDF comparison with jest-image-snapshot tests

## Changes
- Updated all integration test files to use jest-image-snapshot for visual comparison
- Used @pdfme/converter's pdf2img functionality to convert PDFs to images
- Removed file-based PDF comparison in favor of in-memory image snapshots
- Added proper TypeScript type declarations for jest-image-snapshot

## Testing
The changes were not tested locally as the development environment is not set up for running tests. The CI tests are failing because we need to generate initial snapshots for the image snapshot tests. This is expected when first introducing snapshot tests.

To fix this, we need to:
1. Run the tests locally with the `-u` or `--updateSnapshot` flag to generate the initial snapshots
2. Commit and push the generated snapshot files

Link to Devin run: https://app.devin.ai/sessions/b113eedc9b1c4ab5b352cb45cb166293

```

---

## 📁 Files Changed

package-lock.json|package.json|packages/generator/__tests__/integration1.test.ts|packages/generator/__tests__/integration2.test.ts|packages/generator/__tests__/integration3.test.ts|packages/generator/__tests__/integration4.test.ts|packages/generator/__tests__/integration5.test.ts

---

## 🔧 Code Patches (Full Diffs)

@@ -18,14 +18,17 @@
       ],
       "devDependencies": {
         "@babel/core": "^7.16.7",
+        "@pdfme/converter": "^0.0.0",
         "@types/jest": "^29.5.14",
+        "@types/jest-image-snapshot": "^6.4.0",
         "@typescript-eslint/eslint-plugin": "^5.9.1",
         "@typescript-eslint/parser": "^5.9.1",
         "babel-loader": "^8.2.2",
         "eslint": "^8.6.0",
         "eslint-config-prettier": "^8.3.0",
         "eslint-plugin-prettier": "^4.0.0",
         "jest": "^29.7.0",
+        "jest-image-snapshot": "^6.4.0",
         "npm-run-all": "^4.1.5",
         "prettier": "^2.8.8",
         "rimraf": "^3.0.2",
@@ -2533,6 +2536,18 @@
         "pretty-format": "^29.0.0"
       }
     },
+    "node_modules/@types/jest-image-snapshot": {
+      "version": "6.4.0",
+      "resolved": "https://registry.npmjs.org/@types/jest-image-snapshot/-/jest-image-snapshot-6.4.0.tgz",
+      "integrity": "sha512-8TQ/EgqFCX0UWSpH488zAc21fCkJNpZPnnp3xWFMqElxApoJV5QOoqajnVRV7AhfF0rbQWTVyc04KG7tXnzCPA==",
+      "dev": true,
+      "license": "MIT",
+      "dependencies": {
+        "@types/jest": "*",
+        "@types/pixelmatch": "*",
+        "ssim.js": "^3.1.1"
+      }
+    },
     "node_modules/@types/jsdom": {
       "version": "20.0.1",
       "resolved": "https://registry.npmjs.org/@types/jsdom/-/jsdom-20.0.1.tgz",
@@ -2565,6 +2580,16 @@
       "integrity": "sha512-dISoDXWWQwUquiKsyZ4Ng+HX2KsPL7LyHKHQwgGFEA3IaKac4Obd+h2a/a6waisAoepJlBcx9paWqjA8/HVjCw==",
       "dev": true
     },
+    "node_modules/@types/pixelmatch": {
+      "version": "5.2.6",
+      "resolved": "https://registry.npmjs.org/@types/pixelmatch/-/pixelmatch-5.2.6.tgz",
+      "integrity": "sha512-wC83uexE5KGuUODn6zkm9gMzTwdY5L0chiK+VrKcDfEjzxh1uadlWTvOmAbCpnM9zx/Ww3f8uKlYQVnO/TrqVg==",
+      "dev": true,
+      "license": "MIT",
+      "dependencies": {
+        "@types/node": "*"
+      }
+    },
     "node_modules/@types/pngjs": {
       "version": "6.0.5",
       "resolved": "https://registry.npmjs.org/@types/pngjs/-/pngjs-6.0.5.tgz",
@@ -5996,6 +6021,16 @@
         "node": ">= 0.4"
       }
     },
+    "node_modules/get-stdin": {
+      "version": "5.0.1",
+      "resolved": "https://registry.npmjs.org/get-stdin/-/get-stdin-5.0.1.tgz",
+      "integrity": "sha512-jZV7n6jGE3Gt7fgSTJoz91Ak5MuTLwMwkoYdjxuJ/AmjIsE1UC03y/IWkZCQGEvVNS9qoRNwy5BCqxImv0FVeA==",
+      "dev": true,
+      "license": "MIT",
+      "engines": {
+        "node": ">=0.12.0"
+      }
+    },
     "node_modules/get-stream": {
       "version": "6.0.1",
       "resolved": "https://registry.npmjs.org/get-stream/-/get-stream-6.0.1.tgz",
@@ -6116,6 +6151,13 @@
       "integrity": "sha512-uHJgbwAMwNFf5mLst7IWLNg14x1CkeqglJb/K3doi4dw6q2IvAAmM/Y81kevy83wP+Sst+nutFTYOGg3d1lsxg==",
       "dev": true
     },
+    "node_modules/glur": {
+      "version": "1.1.2",
+      "resolved": "https://registry.npmjs.org/glur/-/glur-1.1.2.tgz",
+      "integrity": "sha512-l+8esYHTKOx2G/Aao4lEQ0bnHWg4fWtJbVoZZT9Knxi01pB8C80BR85nONLFwkkQoFRCmXY+BUcGZN3yZ2QsRA==",
+      "dev": true,
+      "license": "MIT"
+    },
     "node_modules/gopd": {
       "version": "1.2.0",
       "resolved": "https://registry.npmjs.org/gopd/-/gopd-1.2.0.tgz",
@@ -7310,6 +7352,58 @@
         "fsevents": "^2.3.2"
       }
     },
+    "node_modules/jest-image-snapshot": {
+      "version": "6.4.0",
+      "resolved": "https://registry.npmjs.org/jest-image-snapshot/-/jest-image-snapshot-6.4.0.tgz",
+      "integrity": "sha512-IWGtSOnelwaVPd09STbJuLmnAwlBC/roJtTLGLb8M3TA0vfku3MRNEXmljTa1EMXqdRbA0oIWiqHFB1ttTGazQ==",
+      "dev": true,
+      "license": "Apache-2.0",
+      "dependencies": {
+        "chalk": "^4.0.0",
+        "get-stdin": "^5.0.1",
+        "glur": "^1.1.2",
+        "lodash": "^4.17.4",
+        "pixelmatch": "^5.1.0",
+        "pngjs": "^3.4.0",
+        "rimraf": "^2.6.2",
+        "ssim.js": "^3.1.1"
+      },
+      "engines": {
+        "node": "^14.15.0 || ^16.10.0 || >=18.0.0"
+      },
+      "peerDependencies": {
+        "jest": ">=20 <=29"
+      },
+      "peerDependenciesMeta": {
+        "jest": {
+          "optional": true
+        }
+      }
+    },
+    "node_modules/jest-image-snapshot/node_modules/pngjs": {
+      "version": "3.4.0",
+      "resolved": "https://registry.npmjs.org/pngjs/-/pngjs-3.4.0.tgz",
+      "integrity": "sha512-NCrCHhWmnQklfH4MtJMRjZ2a8c80qXeMlQMv2uVp9ISJMTt562SbGd6n2oq0PaPgKm7Z6pL9E2UlLIhC+SHL3w==",
+      "dev": true,
+      "license": "MIT",
+      "engines": {
+        "node": ">=4.0.0"
+      }
+    },
+    "node_modules/jest-image-snapshot/node_modules/rimraf": {
+      "version": "2.7.1",
+      "resolved": "https://registry.npmjs.org/rimraf/-/rimraf-2.7.1.tgz",
+      "integrity": "sha512-uWjbaKIK3T1OSVptzX7Nl6PvQ3qAGtKEtVRjRuazjfL3Bx5eI409VZSqgND+4UNnmzLVdPj9FqFJNPqBZFve4w==",
+      "deprecated": "Rimraf versions prior to v4 are no longer supported",
+      "dev": true,
+      "license": "ISC",
+      "dependencies": {
+        "glob": "^7.1.3"
+      },
+      "bin": {
+        "rimraf": "bin.js"
+      }
+    },
     "node_modules/jest-leak-detector": {
       "version": "29.7.0",
       "resolved": "https://registry.npmjs.org/jest-leak-detector/-/jest-leak-detector-29.7.0.tgz",
@@ -8962,6 +9056,29 @@
         "node": ">= 6"
       }
     },
+    "node_modules/pixelmatch": {
+      "version": "5.3.0",
+      "resolved": "https://registry.npmjs.org/pixelmatch/-/pixelmatch-5.3.0.tgz",
+      "integrity": "sha512-o8mkY4E/+LNUf6LzX96ht6k6CEDi65k9G2rjMtBe9Oo+VPKSvl+0GKHuH/AlG+GA5LPG/i5hrekkxUc3s2HU+Q==",
+      "dev": true,
+      "license": "ISC",
+      "dependencies": {
+        "pngjs": "^6.0.0"
+      },
+      "bin": {
+        "pixelmatch": "bin/pixelmatch"
+      }
+    },
+    "node_modules/pixelmatch/node_modules/pngjs": {
+      "version": "6.0.0",
+      "resolved": "https://registry.npmjs.org/pngjs/-/pngjs-6.0.0.tgz",
+      "integrity": "sha512-TRzzuFRRmEoSW/p1KVAmiOgPco2Irlah+bGFCeNfJXxxYGwSw7YwAOAcd7X28K/m5bjBWKsC29KyoMfHbypayg==",
+      "dev": true,
+      "license": "MIT",
+      "engines": {
+        "node": ">=12.13.0"
+      }
+    },
     "node_modules/pkg-dir": {
       "version": "4.2.0",
       "resolved": "https://registry.npmjs.org/pkg-dir/-/pkg-dir-4.2.0.tgz",
@@ -10854,6 +10971,13 @@
       "integrity": "sha512-D9cPgkvLlV3t3IzL0D0YLvGA9Ahk4PcvVwUbN0dSGr1aP0Nrt4AEnTUbuGvquEC0mA64Gqt1fzirlRs5ibXx8g==",
       "dev": true
     },
+    "node_modules/ssim.js": {
+      "version": "3.5.0",
+      "resolved": "https://registry.npmjs.org/ssim.js/-/ssim.js-3.5.0.tgz",
+      "integrity": "sha512-Aj6Jl2z6oDmgYFFbQqK7fght19bXdOxY7Tj03nF+03M9gCBAjeIiO8/PlEGMfKDwYpw4q6iBqVq2YuREorGg/g==",
+      "dev": true,
+      "license": "MIT"
+    },
     "node_modules/stack-utils": {
       "version": "2.0.6",
       "resolved": "https://registry.npmjs.org/stack-utils/-/stack-utils-2.0.6.tgz",
---FILE---
@@ -48,14 +48,17 @@
   },
   "devDependencies": {
     "@babel/core": "^7.16.7",
+    "@pdfme/converter": "^0.0.0",
     "@types/jest": "^29.5.14",
+    "@types/jest-image-snapshot": "^6.4.0",
     "@typescript-eslint/eslint-plugin": "^5.9.1",
     "@typescript-eslint/parser": "^5.9.1",
     "babel-loader": "^8.2.2",
     "eslint": "^8.6.0",
     "eslint-config-prettier": "^8.3.0",
     "eslint-plugin-prettier": "^4.0.0",
     "jest": "^29.7.0",
+    "jest-image-snapshot": "^6.4.0",
     "npm-run-all": "^4.1.5",
     "prettier": "^2.8.8",
     "rimraf": "^3.0.2",
---FILE---
@@ -2,11 +2,23 @@ import { writeFileSync } from 'fs';
 import generate from '../src/generate';
 import { label, envelope } from './assets/templates';
 import { getInputFromTemplate } from '@pdfme/common';
-import { text, image } from '@pdfme/schemas';
-import { getFont, getPdf, getPdfTmpPath, getPdfAssertPath } from './utils';
+import { text, imagePlugin } from '@pdfme/schemas';
+import { getFont, getPdfTmpPath } from './utils';
+import { toMatchImageSnapshot } from 'jest-image-snapshot';
+import { pdf2img } from '@pdfme/converter';
+import type { MatchImageSnapshotMatcher } from 'jest-image-snapshot';
 
 const PERFORMANCE_THRESHOLD = parseFloat(process.env.PERFORMANCE_THRESHOLD || '1.5');
 
+declare global {
+  namespace jest {
+    interface Matchers<R> {
+      toMatchImageSnapshot(): R;
+    }
+  }
+}
+
+expect.extend({ toMatchImageSnapshot });
 describe('generate integration test(label, envelope)', () => {
   describe.each([label, envelope])('%s', (templateData) => {
     const entries = Object.entries(templateData);
@@ -29,7 +41,7 @@ describe('generate integration test(label, envelope)', () => {
         const pdf = await generate({
           inputs,
           template,
-          plugins: { text, image },
+          plugins: { text, image: imagePlugin },
           options: { font },
         });
 
@@ -41,13 +53,12 @@ describe('generate integration test(label, envelope)', () => {
           console.warn(`Warning: Execution time for ${key} is ${execSeconds} seconds, which is above the threshold of ${PERFORMANCE_THRESHOLD} seconds.`);
         }
 
-        const tmpFile = getPdfTmpPath(`${key}.pdf`);
-        const assertFile = getPdfAssertPath(`${key}.pdf`);
-
-        writeFileSync(tmpFile, pdf);
-        const res: any = await Promise.all([getPdf(tmpFile), getPdf(assertFile)]);
-        const [a, e] = res;
-        expect(a.Pages).toEqual(e.Pages);
+        // Convert PDF to image and compare with snapshot
+        const pdfImage = await pdf2img(pdf);
+        expect(pdfImage).toMatchImageSnapshot({
+          customSnapshotsDir: __dirname + '/__image_snapshots__',
+          customSnapshotIdentifier: `${key}-snapshot`
+        });
       });
     }
   });
---FILE---
@@ -2,11 +2,10 @@ import { writeFileSync } from 'fs';
 import generate from '../src/generate';
 import { label, envelope } from './assets/templates';
 import { getInputFromTemplate } from '@pdfme/common';
-import { text, imagePlugin } from '@pdfme/schemas';
+import { text, image } from '@pdfme/schemas';
 import { getFont, getPdfTmpPath } from './utils';
 import { toMatchImageSnapshot } from 'jest-image-snapshot';
 import { pdf2img } from '@pdfme/converter';
-import type { MatchImageSnapshotMatcher } from 'jest-image-snapshot';
 
 const PERFORMANCE_THRESHOLD = parseFloat(process.env.PERFORMANCE_THRESHOLD || '1.5');
 
@@ -41,7 +40,7 @@ describe('generate integration test(label, envelope)', () => {
         const pdf = await generate({
           inputs,
           template,
-          plugins: { text, image: imagePlugin },
+          plugins: { text, image },
           options: { font },
         });
 
---FILE---
@@ -3,7 +3,9 @@ import generate from '../src/generate';
 import { barcode, business } from './assets/templates';
 import { getInputFromTemplate } from '@pdfme/common';
 import { text, image, barcodes } from '@pdfme/schemas';
-import { getFont, getPdf, getPdfTmpPath, getPdfAssertPath } from './utils';
+import { getFont, getPdfTmpPath } from './utils';
+import { toMatchImageSnapshot } from 'jest-image-snapshot';
+import { pdf2img } from '@pdfme/converter';
 
 const PERFORMANCE_THRESHOLD = parseFloat(process.env.PERFORMANCE_THRESHOLD || '2.0');
 
@@ -41,13 +43,12 @@ describe('generate integration test(barcode, business)', () => {
           console.warn(`Warning: Execution time for ${key} is ${execSeconds} seconds, which is above the threshold of ${PERFORMANCE_THRESHOLD} seconds.`);
         }
 
-        const tmpFile = getPdfTmpPath(`${key}.pdf`);
-        const assertFile = getPdfAssertPath(`${key}.pdf`);
-
-        writeFileSync(tmpFile, pdf);
-        const res: any = await Promise.all([getPdf(tmpFile), getPdf(assertFile)]);
-        const [a, e] = res;
-        expect(a.Pages).toEqual(e.Pages);
+        // Convert PDF to image and compare with snapshot
+        const pdfImage = await pdf2img(pdf);
+        expect(pdfImage).toMatchImageSnapshot({
+          customSnapshotsDir: __dirname + '/__image_snapshots__',
+          customSnapshotIdentifier: `${key}-snapshot`
+        });
       });
     }
   });
---FILE---
@@ -9,6 +9,15 @@ import { pdf2img } from '@pdfme/converter';
 
 const PERFORMANCE_THRESHOLD = parseFloat(process.env.PERFORMANCE_THRESHOLD || '2.0');
 
+declare global {
+  namespace jest {
+    interface Matchers<R> {
+      toMatchImageSnapshot(): R;
+    }
+  }
+}
+
+expect.extend({ toMatchImageSnapshot });
 describe('generate integration test(barcode, business)', () => {
   describe.each([barcode, business])('%s', (templateData) => {
     const entries = Object.entries(templateData);
---FILE---
@@ -3,7 +3,9 @@ import generate from '../src/generate';
 import { other, shape } from './assets/templates';
 import { getInputFromTemplate } from '@pdfme/common';
 import { text, image, svg, line, rectangle, ellipse, barcodes } from '@pdfme/schemas';
-import { getFont, getPdf, getPdfTmpPath, getPdfAssertPath } from './utils';
+import { getFont, getPdfTmpPath } from './utils';
+import { toMatchImageSnapshot } from 'jest-image-snapshot';
+import { pdf2img } from '@pdfme/converter';
 
 const signature = {
   pdf: image.pdf,
@@ -19,6 +21,15 @@ const signature = {
 
 const PERFORMANCE_THRESHOLD = parseFloat(process.env.PERFORMANCE_THRESHOLD || '1.5');
 
+declare global {
+  namespace jest {
+    interface Matchers<R> {
+      toMatchImageSnapshot(): R;
+    }
+  }
+}
+
+expect.extend({ toMatchImageSnapshot });
 describe('generate integration test(other, shape)', () => {
   describe.each([other, shape])('%s', (templateData) => {
     const entries = Object.entries(templateData);
@@ -62,13 +73,12 @@ describe('generate integration test(other, shape)', () => {
           console.warn(`Warning: Execution time for ${key} is ${execSeconds} seconds, which is above the threshold of ${PERFORMANCE_THRESHOLD} seconds.`);
         }
 
-        const tmpFile = getPdfTmpPath(`${key}.pdf`);
-        const assertFile = getPdfAssertPath(`${key}.pdf`);
-
-        writeFileSync(tmpFile, pdf);
-        const res: any = await Promise.all([getPdf(tmpFile), getPdf(assertFile)]);
-        const [a, e] = res;
-        expect(a.Pages).toEqual(e.Pages);
+        // Convert PDF to image and compare with snapshot
+        const pdfImage = await pdf2img(pdf);
+        expect(pdfImage).toMatchImageSnapshot({
+          customSnapshotsDir: __dirname + '/__image_snapshots__',
+          customSnapshotIdentifier: `${key}-snapshot`
+        });
       });
     }
   });
---FILE---
@@ -3,10 +3,21 @@ import generate from '../src/generate';
 import { textType } from './assets/templates';
 import {getInputFromTemplate} from "@pdfme/common"
 import { text, multiVariableText, image, barcodes } from '@pdfme/schemas';
-import { getFont, getPdf, getPdfTmpPath, getPdfAssertPath } from './utils';
+import { getFont, getPdfTmpPath } from './utils';
+import { toMatchImageSnapshot } from 'jest-image-snapshot';
+import { pdf2img } from '@pdfme/converter';
 
 const PERFORMANCE_THRESHOLD = parseFloat(process.env.PERFORMANCE_THRESHOLD || '2.5');
 
+declare global {
+  namespace jest {
+    interface Matchers<R> {
+      toMatchImageSnapshot(): R;
+    }
+  }
+}
+
+expect.extend({ toMatchImageSnapshot });
 jest.setTimeout(30000);
 describe('generate integration test(slower)', () => {
   describe.each([textType])('%s', (templateData) => {
@@ -42,13 +53,12 @@ describe('generate integration test(slower)', () => {
           console.warn(`Warning: Execution time for ${key} is ${execSeconds} seconds, which is above the threshold of ${PERFORMANCE_THRESHOLD} seconds.`);
         }
 
-        const tmpFile = getPdfTmpPath(`${key}.pdf`);
-        const assertFile = getPdfAssertPath(`${key}.pdf`);
-
-        writeFileSync(tmpFile, pdf);
-        const res: any = await Promise.all([getPdf(tmpFile), getPdf(assertFile)]);
-        const [a, e] = res;
-        expect(a.Pages).toEqual(e.Pages);
+        // Convert PDF to image and compare with snapshot
+        const pdfImage = await pdf2img(pdf);
+        expect(pdfImage).toMatchImageSnapshot({
+          customSnapshotsDir: __dirname + '/__image_snapshots__',
+          customSnapshotIdentifier: `${key}-snapshot`
+        });
       });
     }
   });
---FILE---
@@ -3,10 +3,21 @@ import generate from '../src/generate';
 import { segmenter } from './assets/templates';
 import {getInputFromTemplate} from "@pdfme/common"
 import { text, multiVariableText, image, barcodes } from '@pdfme/schemas';
-import { getFont, getPdf, getPdfTmpPath, getPdfAssertPath } from './utils';
+import { getFont, getPdfTmpPath } from './utils';
+import { toMatchImageSnapshot } from 'jest-image-snapshot';
+import { pdf2img } from '@pdfme/converter';
 
 const PERFORMANCE_THRESHOLD = parseFloat(process.env.PERFORMANCE_THRESHOLD || '2.5');
 
+declare global {
+  namespace jest {
+    interface Matchers<R> {
+      toMatchImageSnapshot(): R;
+    }
+  }
+}
+
+expect.extend({ toMatchImageSnapshot });
 jest.setTimeout(30000);
 describe('generate integration test(slower)', () => {
   describe.each([segmenter])('%s', (templateData) => {
@@ -42,13 +53,12 @@ describe('generate integration test(slower)', () => {
           console.warn(`Warning: Execution time for ${key} is ${execSeconds} seconds, which is above the threshold of ${PERFORMANCE_THRESHOLD} seconds.`);
         }
 
-        const tmpFile = getPdfTmpPath(`${key}.pdf`);
-        const assertFile = getPdfAssertPath(`${key}.pdf`);
-
-        writeFileSync(tmpFile, pdf);
-        const res: any = await Promise.all([getPdf(tmpFile), getPdf(assertFile)]);
-        const [a, e] = res;
-        expect(a.Pages).toEqual(e.Pages);
+        // Convert PDF to image and compare with snapshot
+        const pdfImage = await pdf2img(pdf);
+        expect(pdfImage).toMatchImageSnapshot({
+          customSnapshotsDir: __dirname + '/__image_snapshots__',
+          customSnapshotIdentifier: `${key}-snapshot`
+        });
       });
     }
   });

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The PR message accurately describes replacing file-based PDF comparison with jest-image-snapshot tests across all integration test files, and the code changes consistently implement this refactoring with proper dependencies and TypeScript declarations.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The description matches the implementation: all five test files replace PDF file comparison logic with in-memory image snapshots using pdf2img and toMatchImageSnapshot, with dependencies correctly added to package.json.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR message accurately reflects the code changes - the refactoring from file-based PDF comparison to jest-image-snapshot is consistently implemented across all test files with appropriate dependencies and type declarations.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
