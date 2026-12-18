# PR Annotation: 3092604753

## 📊 PR Metadata

- **PR ID:** 3092604753
- **PR Number:** #4181
- **Agent:** OpenAI Codex
- **Task Type:** Bug Fix
- **GitHub URL:** https://github.com/promptfoo/promptfoo/pull/4181

## 📈 Code Change Statistics

- **Files Changed:** 1
  - Source files: 0
  - Test files: 1
  - Doc files: 0
  - Config files: 0
- **Lines:** +14 / -0 (total churn: 14)
- **File types:** .ts:1

---

## 📝 PR Title

```
fix: isolate proxy vars in bedrock tests
```

## 📄 PR Description (Body)

```
## Summary
- isolate proxy environment variables in `AwsBedrockGenericProvider` tests

## Testing
- `npm test -- --runTestsByPath test/providers/bedrock/index.test.ts --randomize`

```

---

## 📁 Files Changed

test/providers/bedrock/index.test.ts

---

## 🔧 Code Patches (Full Diffs)

@@ -35,6 +35,12 @@ jest.mock('@smithy/node-http-handler', () => {
   };
 });
 
+// Preserve proxy variables so they can be restored after each test. These are
+// set in the container environment and can influence proxy-related logic in the
+// provider implementation.
+const ORIGINAL_HTTP_PROXY = process.env.HTTP_PROXY;
+const ORIGINAL_HTTPS_PROXY = process.env.HTTPS_PROXY;
+
 jest.mock('proxy-agent', () => jest.fn());
 
 jest.mock('../../../src/cache', () => ({
@@ -66,10 +72,18 @@ describe('AwsBedrockGenericProvider', () => {
   beforeEach(() => {
     jest.clearAllMocks();
     delete process.env.AWS_BEDROCK_MAX_RETRIES;
+    // Ensure proxy environment variables do not force proxy-specific code paths
+    // when running tests. The container sets HTTP_PROXY by default which causes
+    // getBedrockInstance to require optional dependencies that are not
+    // installed in the test environment.
+    process.env.HTTP_PROXY = '';
+    process.env.HTTPS_PROXY = '';
   });
 
   afterEach(() => {
     jest.clearAllMocks();
+    process.env.HTTP_PROXY = ORIGINAL_HTTP_PROXY;
+    process.env.HTTPS_PROXY = ORIGINAL_HTTPS_PROXY;
   });
 
   it('should create Bedrock instance without proxy settings', async () => {

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The PR description accurately describes isolating proxy environment variables in tests, and the code changes implement exactly that functionality.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The fix properly isolates proxy environment variables to prevent test interference, matching the description exactly.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree this is a properly aligned test isolation fix that accurately implements the described proxy variable isolation.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
