# PR Annotation: 3158661119

## 📊 PR Metadata

- **PR ID:** 3158661119
- **PR Number:** #324
- **Agent:** OpenAI Codex
- **Task Type:** Test
- **GitHub URL:** https://github.com/jdereg/json-io/pull/324

## 📈 Code Change Statistics

- **Files Changed:** 2
  - Source files: 0
  - Test files: 1
  - Doc files: 1
  - Config files: 0
- **Lines:** +69 / -0 (total churn: 69)
- **File types:** .md:1|.java:1

---

## 📝 PR Title

```
Add tests for ModifierMaskFilter
```

## 📄 PR Description (Body)

```
## Summary
- add unit tests for `ModifierMaskFilter`
- document new test in `changelog.md`

## Testing
- `mvn -q test` *(fails: command not found)*

------
https://chatgpt.com/codex/tasks/task_b_68536f68429c832aa23988e7aef41c49
```

---

## 📁 Files Changed

changelog.md|src/test/java/com/cedarsoftware/io/reflect/filters/ModifierMaskFilterTests.java

---

## 🔧 Code Patches (Full Diffs)

@@ -6,6 +6,7 @@
 * SealableNavigableMap now wraps returned entries to enforce immutability
 * Documentation expanded for CompactMap usage and builder() caveats
 * JsonObject exposes `getTypeString()` with the raw `@type` value
+* Added tests for ModifierMaskFilter.
 * Pinned core Maven plugin versions to prevent Maven 4 warnings
 * Documentation updated with guidance for parsing JSON that references unknown classes
 #### 4.54.0 Updated to use java-util 3.3.1
---FILE---
@@ -0,0 +1,68 @@
+package com.cedarsoftware.io.reflect.filters;
+
+import java.lang.reflect.Field;
+import java.lang.reflect.Modifier;
+
+import com.cedarsoftware.io.reflect.filters.field.ModifierMaskFilter;
+import com.cedarsoftware.io.reflect.filters.models.ObjectWithBooleanValues;
+import org.junit.jupiter.api.Test;
+
+import static org.assertj.core.api.Assertions.assertThat;
+import static org.assertj.core.api.Assertions.assertThatThrownBy;
+
+class ModifierMaskFilterTests {
+
+    @Test
+    void modifierMaskFilter_filtersFinalFields() {
+        ModifierMaskFilter filter = new ModifierMaskFilter(Modifier.FINAL);
+        Field[] fields = ObjectWithBooleanValues.class.getDeclaredFields();
+
+        for (Field field : fields) {
+            if ((field.getModifiers() & Modifier.FINAL) != 0) {
+                assertThat(filter.filter(field))
+                        .isTrue()
+                        .withFailMessage("final fields should be filtered");
+            } else {
+                assertThat(filter.filter(field))
+                        .isFalse()
+                        .withFailMessage("non-final fields should not be filtered");
+            }
+        }
+    }
+
+    @Test
+    void modifierMaskFilter_filtersPublicOrStaticFields() {
+        int mask = Modifier.PUBLIC | Modifier.STATIC;
+        ModifierMaskFilter filter = new ModifierMaskFilter(mask);
+        Field[] fields = ObjectWithBooleanValues.class.getDeclaredFields();
+
+        for (Field field : fields) {
+            if ((field.getModifiers() & mask) != 0) {
+                assertThat(filter.filter(field))
+                        .isTrue()
+                        .withFailMessage("public or static fields should be filtered");
+            } else {
+                assertThat(filter.filter(field))
+                        .isFalse()
+                        .withFailMessage("fields without mask should not be filtered");
+            }
+        }
+    }
+
+    @Test
+    void modifierMaskFilter_noMatch_returnsFalse() throws Exception {
+        ModifierMaskFilter filter = new ModifierMaskFilter(Modifier.TRANSIENT);
+        Field field = ObjectWithBooleanValues.class.getDeclaredField("test1");
+
+        assertThat(filter.filter(field))
+                .isFalse()
+                .withFailMessage("field without matching modifiers should not be filtered");
+    }
+
+    @Test
+    void modifierMaskFilter_nullField_throwsNPE() {
+        ModifierMaskFilter filter = new ModifierMaskFilter(Modifier.FINAL);
+        assertThatThrownBy(() -> filter.filter(null))
+                .isInstanceOf(NullPointerException.class);
+    }
+}

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The changelog entry and new JUnit class together add exactly the ModifierMaskFilter tests and documentation mentioned in the PR.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Test cases cover final fields, public/static masks, no-match behavior, and null handling in line with the described test additions.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both views agree the PR cleanly introduces the advertised ModifierMaskFilter tests and records them in the changelog without extra changes.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
