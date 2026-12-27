# PR Annotation: 3161152304

## 📊 PR Metadata

- **PR ID:** 3161152304
- **PR Number:** #411
- **Agent:** OpenAI Codex
- **Task Type:** Test
- **GitHub URL:** https://github.com/jdereg/json-io/pull/411

## 📈 Code Change Statistics

- **Files Changed:** 2
  - Source files: 0
  - Test files: 1
  - Doc files: 1
  - Config files: 0
- **Lines:** +20 / -0 (total churn: 20)
- **File types:** .md:1|.java:1

---

## 📝 PR Title

```
Add regression test for timestamp map
```

## 📄 PR Description (Body)

```
## Summary
- add MapTimestampConversionTest to reproduce timestamp map handling
- document the new test in changelog

## Testing
- `mvn -q test` *(fails: command not found)*

------
https://chatgpt.com/codex/tasks/task_b_68545f7d01f4832a820ae94176661da5
```

---

## 📁 Files Changed

changelog.md|src/test/java/com/cedarsoftware/io/MapTimestampConversionTest.java

---

## 🔧 Code Patches (Full Diffs)

@@ -43,6 +43,7 @@
 * Added tests covering Pattern and Currency serialization
 * Added Javadoc for ZoneIdWriter describing its behavior
 * Updated JsonReaderHandleObjectRootTest to expect JsonIoException on return type mismatch
+* Added regression test for ISO Timestamp Map conversion
 #### 4.54.0 Updated to use java-util 3.3.1
 * Updated [java-util](https://github.com/jdereg/java-util/blob/master/changelog.md) from `3.3.1` to `3.3.2.`
 #### 4.53.0 Updated to use java-util 3.3.1
---FILE---
@@ -0,0 +1,19 @@
+package com.cedarsoftware.io;
+
+import java.sql.Timestamp;
+
+import org.junit.jupiter.api.Test;
+
+import static org.junit.jupiter.api.Assertions.assertThrows;
+
+/**
+ * Regression tests for converting Map representations to {@link Timestamp}.
+ */
+class MapTimestampConversionTest {
+    @Test
+    void testIsoStringTimestampFails() {
+        String json = "{\"@type\":\"java.sql.Timestamp\",\"timestamp\":\"2025-06-19T13:46:38.745Z\"}";
+        assertThrows(IllegalArgumentException.class, () -> TestUtil.toObjects(json, Timestamp.class));
+    }
+}
+

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR states it adds a regression test for timestamp map and documents it, and the diff exactly adds a changelog entry plus a JUnit test verifying the ISO timestamp map behavior.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Title and body mention a timestamp map regression test and the only code change is a focused JUnit test plus matching changelog line without extra functionality.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both reviewers agree the change set fully matches the described goal of adding a timestamp map regression test and documenting it.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
