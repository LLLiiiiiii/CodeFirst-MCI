# PR Annotation: 3243971111

## 📊 PR Metadata

- **PR ID:** 3243971111
- **PR Number:** #1070
- **Agent:** OpenAI Codex
- **Task Type:** Refactor
- **GitHub URL:** https://github.com/stanford-crfm/levanter/pull/1070

## 📈 Code Change Statistics

- **Files Changed:** 1
  - Source files: 1
  - Test files: 0
  - Doc files: 0
  - Config files: 0
- **Lines:** +3 / -3 (total churn: 6)
- **File types:** .py:1

---

## 📝 PR Title

```
Make rotary config fields static
```

## 📄 PR Description (Body)

```
## Summary
- make `config` static fields for equinox modules in rotary embeddings

## Testing
- `pre-commit run --files src/levanter/layers/rotary.py`
- `pytest tests -m "not entry and not slow and not ray"` *(fails: cannot import name `BuiltInKeyEntry` from `jax`)*

------
https://chatgpt.com/codex/tasks/task_e_687a7927940c8331b379aa3a26750f5b
```

---

## 📁 Files Changed

src/levanter/layers/rotary.py

---

## 🔧 Code Patches (Full Diffs)

@@ -26,7 +26,7 @@ def __call__(self, q: NamedArray, position_ids: NamedArray) -> NamedArray:
 
 class DefaultRotaryEmbeddings(RotaryEmbeddings):
     HeadDim: Axis = eqx.field(static=True)
-    config: "DefaultRotaryEmbeddingsConfig"
+    config: "DefaultRotaryEmbeddingsConfig" = eqx.field(static=True)
 
     def __call__(self, q: NamedArray, position_ids: NamedArray) -> NamedArray:
         with jax.ensure_compile_time_eval():
@@ -93,7 +93,7 @@ def to_hf_config(self) -> tuple[float, dict | None]:
 
 class Llama3RotaryEmbeddings(RotaryEmbeddings):
     HeadDim: Axis = eqx.field(static=True)
-    config: "Llama3RotaryEmbeddingsConfig"
+    config: "Llama3RotaryEmbeddingsConfig" = eqx.field(static=True)
 
     def __call__(self, q: NamedArray, position_ids: NamedArray) -> NamedArray:
         inv_freq_llama = self._compute_inv_freq_llama()
@@ -182,7 +182,7 @@ def to_hf_config(self) -> tuple[float, dict]:
 
 class YarnRotaryEmbeddings(RotaryEmbeddings):
     HeadDim: Axis = eqx.field(static=True)
-    config: "YarnRotaryEmbeddingsConfig"
+    config: "YarnRotaryEmbeddingsConfig" = eqx.field(static=True)
 
     def __call__(self, q: NamedArray, position_ids: NamedArray) -> NamedArray:
         import math

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The PR description explicitly states making config fields static, and the code changes add `= eqx.field(static=True)` to all three config fields in the rotary embedding classes, directly matching the stated intent.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The title and description clearly describe making config fields static, and the implementation correctly applies `eqx.field(static=True)` to DefaultRotaryEmbeddings, Llama3RotaryEmbeddings, and YarnRotaryEmbeddings config fields as described.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR message accurately describes the code changes - making config fields static by adding the static field decorator to three rotary embedding classes.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
