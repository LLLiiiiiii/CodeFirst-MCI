# PR Annotation: 3161217789

## 📊 PR Metadata

- **PR ID:** 3161217789
- **PR Number:** #1493
- **Agent:** OpenAI Codex
- **Task Type:** Bug Fix
- **GitHub URL:** https://github.com/EricLBuehler/mistral.rs/pull/1493

## 📈 Code Change Statistics

- **Files Changed:** 4
  - Source files: 4
  - Test files: 0
  - Doc files: 0
  - Config files: 0
- **Lines:** +37 / -36 (total churn: 73)
- **File types:** .rs:4

---

## 📝 PR Title

```
Make bos/eos token IDs optional
```

## 📄 PR Description (Body)

```
## Summary
- allow `bos_token_id` and `eos_token_id` to be omitted in `GenerationConfig`
- update token config parsing

## Testing
- `cargo clippy --workspace --tests --examples -- -D warnings`
- `cargo test -p mistralrs-core -p mistralrs-quant -p mistralrs-vision` *(fails: tls connection init failed)*

------
https://chatgpt.com/codex/tasks/task_e_685451c8d94c8322be08fed2e59ec743

<!-- This is an auto-generated comment: release notes by coderabbit.ai -->

## Summary by CodeRabbit

- **Bug Fixes**
	- Improved handling of configuration files by allowing certain token ID fields to be optional, reducing errors when these fields are missing.
- **Chores**
	- Simplified error messages when loading generation configuration files.

<!-- end of auto-generated comment: release notes by coderabbit.ai -->
```

---

## 📁 Files Changed

mistralrs-core/src/pipeline/chat_template.rs|mistralrs-core/src/pipeline/ggml.rs|mistralrs-core/src/pipeline/gguf.rs|mistralrs-core/src/pipeline/vision.rs

---

## 🔧 Code Patches (Full Diffs)

@@ -114,29 +114,33 @@ pub fn calculate_eos_tokens(
     }
 
     if let Some(gen_conf) = gen_conf {
-        let ids = match gen_conf.eos_token_id {
-            Either::Left(id) => vec![id],
-            Either::Right(ids) => ids,
-        };
-        for id in ids {
-            let s = tokenizer
-                .decode(&[id], false)
-                .unwrap_or_else(|_| panic!("Unable to decode id {id})"));
-            if !eos_tok_ids.contains(&s) {
-                eos_tok_ids.push(s);
+        if let Some(eos_field) = gen_conf.eos_token_id {
+            let ids = match eos_field {
+                Either::Left(id) => vec![id],
+                Either::Right(ids) => ids,
+            };
+            for id in ids {
+                let s = tokenizer
+                    .decode(&[id], false)
+                    .unwrap_or_else(|_| panic!("Unable to decode id {id})"));
+                if !eos_tok_ids.contains(&s) {
+                    eos_tok_ids.push(s);
+                }
             }
         }
 
-        let ids = match gen_conf.bos_token_id {
-            Either::Left(id) => vec![id],
-            Either::Right(ids) => ids,
-        };
-        for id in ids {
-            let s = tokenizer
-                .decode(&[id], false)
-                .unwrap_or_else(|_| panic!("Unable to decode id {id})"));
-            if !bos_tok_ids.contains(&s) {
-                bos_tok_ids.push(s);
+        if let Some(bos_field) = gen_conf.bos_token_id {
+            let ids = match bos_field {
+                Either::Left(id) => vec![id],
+                Either::Right(ids) => ids,
+            };
+            for id in ids {
+                let s = tokenizer
+                    .decode(&[id], false)
+                    .unwrap_or_else(|_| panic!("Unable to decode id {id})"));
+                if !bos_tok_ids.contains(&s) {
+                    bos_tok_ids.push(s);
+                }
             }
         }
     }
@@ -176,10 +180,10 @@ pub fn calculate_eos_tokens(
 #[allow(dead_code)]
 #[derive(Debug, Deserialize)]
 pub struct GenerationConfig {
-    #[serde(with = "either::serde_untagged")]
-    bos_token_id: Either<u32, Vec<u32>>,
-    #[serde(with = "either::serde_untagged")]
-    eos_token_id: Either<u32, Vec<u32>>,
+    #[serde(with = "either::serde_untagged_optional")]
+    bos_token_id: Option<Either<u32, Vec<u32>>>,
+    #[serde(with = "either::serde_untagged_optional")]
+    eos_token_id: Option<Either<u32, Vec<u32>>>,
 }
 
 fn tojson(value: Value, kwargs: Kwargs) -> Result<Value, Error> {
---FILE---
@@ -343,10 +343,9 @@ impl Loader for GGMLLoader {
         };
 
         let tokenizer = get_tokenizer(paths.get_tokenizer_filename(), None)?;
-        let gen_conf: Option<GenerationConfig> = paths.get_gen_conf_filename().map(|f| {
-            serde_json::from_str(&fs::read_to_string(f).unwrap())
-                .expect("bos_token_id/eos_token_id missing in generation_config.json")
-        });
+        let gen_conf: Option<GenerationConfig> = paths
+            .get_gen_conf_filename()
+            .map(|f| serde_json::from_str(&fs::read_to_string(f).unwrap()).unwrap());
         let chat_template_explicit = paths
             .get_chat_template_explicit()
             .as_ref()
---FILE---
@@ -489,10 +489,9 @@ impl Loader for GGUFLoader {
             (None, None)
         };
 
-        let gen_conf: Option<GenerationConfig> = paths.get_gen_conf_filename().map(|f| {
-            serde_json::from_str(&fs::read_to_string(f).unwrap())
-                .expect("bos_token_id/eos_token_id missing in generation_config.json")
-        });
+        let gen_conf: Option<GenerationConfig> = paths
+            .get_gen_conf_filename()
+            .map(|f| serde_json::from_str(&fs::read_to_string(f).unwrap()).unwrap());
         let chat_template_explicit = paths
             .get_chat_template_explicit()
             .as_ref()
---FILE---
@@ -539,10 +539,9 @@ impl Loader for VisionLoader {
             Some(processor.get_special_tokens()),
         )?;
 
-        let gen_conf: Option<GenerationConfig> = paths.get_gen_conf_filename().map(|f| {
-            serde_json::from_str(&fs::read_to_string(f).unwrap())
-                .expect("bos_token_id/eos_token_id missing in generation_config.json")
-        });
+        let gen_conf: Option<GenerationConfig> = paths
+            .get_gen_conf_filename()
+            .map(|f| serde_json::from_str(&fs::read_to_string(f).unwrap()).unwrap());
         let chat_template_explicit = paths
             .get_chat_template_explicit()
             .as_ref()

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR claims bos/eos token IDs become optional in generation config, and the changes wrap these fields in Option and guard their usage while removing the hard failure on missing IDs.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Loader code stops panicking on absent bos/eos fields and `calculate_eos_tokens` only decodes them when present, matching the described bug fix without adding unrelated behavior.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both viewpoints agree the implementation directly addresses optional bos/eos token IDs exactly as the PR summary states.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
