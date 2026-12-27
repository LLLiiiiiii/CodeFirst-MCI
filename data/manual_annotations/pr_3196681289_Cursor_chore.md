# PR Annotation: 3196681289

## 📊 PR Metadata

- **PR ID:** 3196681289
- **PR Number:** #2594
- **Agent:** Cursor
- **Task Type:** Chore
- **GitHub URL:** https://github.com/nrwl/nx-console/pull/2594

## 📈 Code Change Statistics

- **Files Changed:** 1
  - Source files: 0
  - Test files: 0
  - Doc files: 0
  - Config files: 1
- **Lines:** +2 / -2 (total churn: 4)
- **File types:** .yml:1

---

## 📝 PR Title

```
chore(repo): increase CI timeout to one hour
```

## 📄 PR Description (Body)

```
we've been adding more tests and stuff so if everything has to be retested, it might take longer
```

---

## 📁 Files Changed

.github/workflows/ci_checks.yml

---

## 🔧 Code Patches (Full Diffs)

@@ -82,7 +82,7 @@ jobs:
       # todo(cammisuli): disable verifyPlugin for now as its constantly failing on CI
       # - run: yarn nx affected --targets=lint,test,build,e2e-ci,typecheck,verifyPlugin,telemetry-check --configuration=ci --exclude=nx-console --parallel=3
       - run: yarn nx affected --targets=lint,test,build,e2e-ci,typecheck,telemetry-check --configuration=ci --exclude=nx-console --parallel=3
-        timeout-minutes: 45
+        timeout-minutes: 60
 
   main-windows:
     name: Main Windows
@@ -133,7 +133,7 @@ jobs:
 
       # There's no need to check formatting, linting & typecheck again on windows
       - run: yarn nx affected --targets="build,test,e2e-ci" --configuration=ci --exclude=nx-console --parallel=3 --verbose
-        timeout-minutes: 45
+        timeout-minutes: 60
         env:
           NX_VERBOSE_LOGGING: true
           NODE_OPTIONS: --max-old-space-size=4096

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The only change is increasing the CI job timeout from 45 to 60 minutes exactly as the title and description state.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Workflow updates simply bump the timeout to one hour on both jobs to accommodate longer test runs.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both views agree the YAML changes precisely implement the CI timeout increase described in the PR.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
