# PR Annotation: 2886171819

## 📊 PR Metadata

- **PR ID:** 2886171819
- **PR Number:** #108
- **Agent:** Claude Code
- **Task Type:** Bug Fix
- **GitHub URL:** https://github.com/Wan-Video/Wan2.1/pull/108

## 📈 Code Change Statistics

- **Files Changed:** 1
  - Source files: 1
  - Test files: 0
  - Doc files: 0
  - Config files: 0
- **Lines:** +2 / -2 (total churn: 4)
- **File types:** .py:1

---

## 📝 PR Title

```
Fix assertion error in UniPC scheduler for high step counts
```

## 📄 PR Description (Body)

```
This fixes an edge case in the FlowUniPCMultistepScheduler where using high sampling step counts (> 50) would cause an assertion error in the last step. The issue was that with lower_order_final=True, the order calculation could become 0 when step_index equals len(timesteps), causing 'assert self.this_order > 0' to fail.



The fix ensures this_order is always at least 1, maintaining stability while allowing higher quality generation with increased step counts.



🤖 Generated with [Claude Code](https://claude.ai/code)

Co-Authored-By: Claude <noreply@anthropic.com>
```

---

## 📁 Files Changed

wan/utils/fm_solvers_unipc.py

---

## 🔧 Code Patches (Full Diffs)

@@ -710,9 +710,9 @@ def step(self,
         self.timestep_list[-1] = timestep  # pyright: ignore
 
         if self.config.lower_order_final:
-            this_order = min(self.config.solver_order,
+            this_order = max(1, min(self.config.solver_order,
                              len(self.timesteps) -
-                             self.step_index)  # pyright: ignore
+                             self.step_index))  # pyright: ignore
         else:
             this_order = self.config.solver_order
 

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The PR description accurately identifies the root cause (this_order becoming 0) and the code change (max(1, ...)) directly prevents this condition, matching the described fix.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The fix correctly addresses the assertion failure by ensuring this_order never drops below 1, and the description precisely explains both the problem and solution.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR is aligned - the code change directly implements the fix described in the PR message, preventing the assertion error by guaranteeing this_order >= 1.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
