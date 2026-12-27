# PR Annotation: 3137841799

## 📊 PR Metadata

- **PR ID:** 3137841799
- **PR Number:** #16558
- **Agent:** Cursor
- **Task Type:** Chore
- **GitHub URL:** https://github.com/getsentry/sentry-javascript/pull/16558

## 📈 Code Change Statistics

- **Files Changed:** 1
  - Source files: 0
  - Test files: 0
  - Doc files: 1
  - Config files: 0
- **Lines:** +17 / -0 (total churn: 17)
- **File types:** .md:1

---

## 📝 PR Title

```
chore: Document `process.env.DEBUG` in node integration tests README
```

## 📄 PR Description (Body)

```
A new "Debugging Tests" section was added to `dev-packages/node-integration-tests/README.md`.



This section documents the `DEBUG` environment variable, which enables verbose logging for the integration test suite.



When `DEBUG=1` is set (e.g., `DEBUG=1 yarn test`), the test runner provides detailed output, including:

*   Test scenario startup information (path, flags, DSN).

*   Docker Compose output when tests use `withDockerCompose`.

*   Child process stdout and stderr.

*   HTTP requests made during tests.

*   Process errors and exceptions.

*   Line-by-line output from test scenarios.



This addition improves discoverability and understanding of the debugging capabilities, aiding in troubleshooting failing tests and analyzing test execution flow.
```

---

## 📁 Files Changed

dev-packages/node-integration-tests/README.md

---

## 🔧 Code Patches (Full Diffs)

@@ -47,3 +47,19 @@ To run tests with Vitest's watch mode:
 To filter tests by their title:
 
 `yarn test -t "set different properties of a scope"`
+
+## Debugging Tests
+
+To enable verbose logging during test execution, set the `DEBUG` environment variable:
+
+`DEBUG=1 yarn test`
+
+When `DEBUG` is enabled, the test runner will output:
+- Test scenario startup information (path, flags, DSN)
+- Docker Compose output when using `withDockerCompose`
+- Child process stdout and stderr output
+- HTTP requests made during tests
+- Process errors and exceptions
+- Line-by-line output from test scenarios
+
+This is particularly useful when debugging failing tests or understanding the test execution flow.
---FILE---
@@ -55,6 +55,7 @@ To enable verbose logging during test execution, set the `DEBUG` environment var
 `DEBUG=1 yarn test`
 
 When `DEBUG` is enabled, the test runner will output:
+
 - Test scenario startup information (path, flags, DSN)
 - Docker Compose output when using `withDockerCompose`
 - Child process stdout and stderr output

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR description accurately describes the addition of a "Debugging Tests" section documenting the DEBUG environment variable, and the code patch adds exactly this section with matching content.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Documentation change matches the description perfectly - new section added with the exact DEBUG variable documentation and usage examples as described.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the documentation change matches the PR description perfectly. The new "Debugging Tests" section with DEBUG environment variable documentation is implemented exactly as described.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
