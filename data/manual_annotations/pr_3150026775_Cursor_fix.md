# PR Annotation: 3150026775

## 📊 PR Metadata

- **PR ID:** 3150026775
- **PR Number:** #4476
- **Agent:** Cursor
- **Task Type:** Bug Fix
- **GitHub URL:** https://github.com/getsentry/sentry-python/pull/4476

## 📈 Code Change Statistics

- **Files Changed:** 2
  - Source files: 1
  - Test files: 1
  - Doc files: 0
  - Config files: 0
- **Lines:** +13 / -4 (total churn: 17)
- **File types:** .py:2

---

## 📝 PR Title

```
fix(langchain): Make `span_map` an instance variable
```

## 📄 PR Description (Body)

```
`span_map` should be an instance variable; otherwise, separate instances of the `SentryLangchainCallback` share the same `span_map` object, which is clearly not intended here.



Also, remove the `max_span_map_size` class variable, it is always set on the instance, and so not needed.



Ref #4443
```

---

## 📁 Files Changed

sentry_sdk/integrations/langchain.py|tests/integrations/langchain/test_langchain.py

---

## 🔧 Code Patches (Full Diffs)

@@ -89,12 +89,9 @@ def __init__(self, span):
 class SentryLangchainCallback(BaseCallbackHandler):  # type: ignore[misc]
     """Base callback handler that can be used to handle callbacks from langchain."""
 
-    span_map = OrderedDict()  # type: OrderedDict[UUID, WatchedSpan]
-
-    max_span_map_size = 0
-
     def __init__(self, max_span_map_size, include_prompts, tiktoken_encoding_name=None):
         # type: (int, bool, Optional[str]) -> None
+        self.span_map = OrderedDict()  # type: OrderedDict[UUID, WatchedSpan]
         self.max_span_map_size = max_span_map_size
         self.include_prompts = include_prompts
 
---FILE---
@@ -416,3 +416,15 @@ def _identifying_params(self):
 
     # Verify the callback ID matches our manual callback
     assert id(manual_callback) in tracked_callback_instances
+
+
+def test_span_map_is_instance_variable():
+    """Test that each SentryLangchainCallback instance has its own span_map."""
+    # Create two separate callback instances
+    callback1 = SentryLangchainCallback(max_span_map_size=100, include_prompts=True)
+    callback2 = SentryLangchainCallback(max_span_map_size=100, include_prompts=True)
+
+    # Verify they have different span_map instances
+    assert (
+        callback1.span_map is not callback2.span_map
+    ), "span_map should be an instance variable, not shared between instances"

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Code moves span_map from a class variable to an instance attribute and adds a test to ensure instance isolation, exactly matching the described bug fix.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Implementation ensures each callback instance gets its own span_map and removes the unnecessary class-level max_span_map_size, consistent with the PR description.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the change makes span_map instance-scoped and tests this behavior, fully addressing the described bug.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
