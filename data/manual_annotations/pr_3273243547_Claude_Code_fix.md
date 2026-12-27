# PR Annotation: 3273243547

## 📊 PR Metadata

- **PR ID:** 3273243547
- **PR Number:** #5828
- **Agent:** Claude Code
- **Task Type:** Bug Fix
- **GitHub URL:** https://github.com/jdx/mise/pull/5828

## 📈 Code Change Statistics

- **Files Changed:** 1
  - Source files: 1
  - Test files: 0
  - Doc files: 0
  - Config files: 0
- **Lines:** +17 / -2 (total churn: 19)
- **File types:** .rs:1

---

## 📝 PR Title

```
fix(tool-stub): use URL hash as version for HTTP backend with "latest"
```

## 📄 PR Description (Body)

```
When tool stubs use the HTTP backend with version "latest" (the default),
generate a stable version string based on the URL hash. This prevents
repeated installations of the same tool when the URL hasn't changed.

The version format becomes "url-{8-char-hash}" instead of "latest",
ensuring consistent caching behavior and avoiding reinstallation on
every run.

🤖 Generated with [Claude Code](https://claude.ai/code)

Co-Authored-By: Claude <noreply@anthropic.com>

```

---

## 📁 Files Changed

src/cli/tool_stub.rs

---

## 🔧 Code Patches (Full Diffs)

@@ -1,6 +1,7 @@
 use std::collections::BTreeMap;
 use std::path::{Path, PathBuf};
 
+use crate::backend::static_helpers::lookup_platform_key;
 use crate::config::Config;
 use crate::dirs;
 use crate::file;
@@ -140,10 +141,24 @@ impl ToolStubFile {
         let options = ToolVersionOptions {
             os: self.os.clone(),
             install_env: self.install_env.clone(),
-            opts,
+            opts: opts.clone(),
         };
 
-        ToolRequest::new_opts(backend_arg.into(), &self.version, options, source)
+        // For HTTP backend with "latest" version, use URL hash as version for stability
+        let version = if self.tool_name.starts_with("http:") && self.version == "latest" {
+            if let Some(url) =
+                lookup_platform_key(&options, "url").or_else(|| opts.get("url").cloned())
+            {
+                // Use first 8 chars of URL hash as version
+                format!("url-{}", &hash::hash_to_str(&url)[..8])
+            } else {
+                self.version.clone()
+            }
+        } else {
+            self.version.clone()
+        };
+
+        ToolRequest::new_opts(backend_arg.into(), &version, options, source)
     }
 }
 

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The description accurately explains the technical solution: generating a stable version string from URL hash when HTTP backend uses "latest", which matches the implemented conditional logic and hash extraction.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The code correctly implements the described behavior by checking for HTTP backend with "latest" version and generating the "url-{8-char-hash}" format as specified.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR description accurately describes the code changes, with the implementation matching the stated goal of preventing repeated installations through stable version hashing.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
