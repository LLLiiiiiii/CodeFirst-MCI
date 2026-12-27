# PR Annotation: 2844564140

## 📊 PR Metadata

- **PR ID:** 2844564140
- **PR Number:** #655
- **Agent:** Devin
- **Task Type:** Documentation
- **GitHub URL:** https://github.com/ensdomains/ensdomains-landing/pull/655

## 📈 Code Change Statistics

- **Files Changed:** 3
  - Source files: 0
  - Test files: 0
  - Doc files: 0
  - Config files: 3
- **Lines:** +14 / -12 (total churn: 26)
- **File types:** .json:3

---

## 📝 PR Title

```
move: dark mode and pipeline improvements to completed
```

## 📄 PR Description (Body)

```
Move Dark Mode and Development Pipeline Improvements to Recently completed section.

Link to Devin run: https://app.devin.ai/sessions/386d33dcbb324696b09dcf7bfaef8b01
Requested by: Leon
```

---

## 📁 Files Changed

src/components/Roadmap/content/completed.json|src/components/Roadmap/content/inProgress.json|src/components/Roadmap/content/upNext.json

---

## 🔧 Code Patches (Full Diffs)

@@ -1,4 +1,16 @@
 [
+    {
+        "title": "Dark Mode",
+        "description": "Dark mode for the ENS manager.",
+        "tag": "Launched February 2024",
+        "icon": "Moon"
+    },
+    {
+        "title": "Development Pipeline Improvements",
+        "description": "Changes to the testing pipeline that allow feature releases to be expedited.",
+        "tag": "Launched February 2024",
+        "icon": "Cog"
+    },
     {
         "title": "Gasless DNS Names",
         "description": "A gas-free method for using DNS names in ENS, utilising CCIP-Read.",
---FILE---
@@ -1,9 +1,4 @@
 [
-    {
-        "title": "Development Pipeline Improvements",
-        "description": "Changes to the testing pipeline that allow feature releases to be expedited.",
-        "icon": "Cog"
-    },
     {
         "title": "Multi-Delegate Manager",
         "description": "Dapp designed to enable frictionless delegation across multiple ENS delegates.",
---FILE---
@@ -9,11 +9,6 @@
     "description": "Re-introduction of an improved \"favourites\" feature within the ENS manager.",
     "icon": "Heart"
   },
-  {
-    "title": "Dark Mode",
-    "description": "Dark mode for the ENS manager.",
-    "icon": "Moon"
-  },
   {
     "title": "Eth.link Site Refresh",
     "description": "Refreshing the Eth.link site with Thorin styles.",
---FILE---
@@ -2,13 +2,13 @@
     {
         "title": "Dark Mode",
         "description": "Dark mode for the ENS manager.",
-        "tag": "Launched February 2024",
+        "tag": "Launched February 2025",
         "icon": "Moon"
     },
     {
         "title": "Development Pipeline Improvements",
         "description": "Changes to the testing pipeline that allow feature releases to be expedited.",
-        "tag": "Launched February 2024",
+        "tag": "Launched May 2024",
         "icon": "Cog"
     },
     {

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR message accurately describes moving items to completed section but omits the tag date updates (February 2024 to February 2025 for Dark Mode, and to May 2024 for Pipeline Improvements).

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The core action of moving both items to completed section is accurately described; tag updates are minor metadata adjustments that are part of the move operation.

---

### Consensus (after discussion)

**Consensus Label:** partial

**Consensus Notes:** While the main action is correctly described, the PR message doesn't mention the tag date updates which are substantive changes beyond just moving items between sections.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
