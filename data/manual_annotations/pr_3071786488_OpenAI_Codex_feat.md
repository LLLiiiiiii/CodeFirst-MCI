# PR Annotation: 3071786488

## 📊 PR Metadata

- **PR ID:** 3071786488
- **PR Number:** #972
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/lunary-ai/lunary/pull/972

## 📈 Code Change Statistics

- **Files Changed:** 2
  - Source files: 2
  - Test files: 0
  - Doc files: 0
  - Config files: 0
- **Lines:** +45 / -1 (total churn: 46)
- **File types:** .tsx:1|.ts:1

---

## 📝 PR Title

```
codex: add bulk delete for llm logs f06orw
```

## 📄 PR Description (Body)

```

```

---

## 📁 Files Changed

packages/frontend/pages/logs/index.tsx|packages/frontend/utils/dataHooks/index.ts

---

## 🔧 Code Patches (Full Diffs)

@@ -290,7 +290,6 @@ export default function Logs() {
 
       if (type === "llm") {
         if (Array.isArray(evaluators)) {
-          console.log(evaluators);
           evaluators.forEach((ev) => {
             next.llm.push(
               ev.type === "toxicity"
---FILE---
@@ -67,9 +67,11 @@ import {
   useProject,
   useProjectInfiniteSWR,
   useRun,
+  useDeleteRunById,
   useUser,
 } from "@/utils/dataHooks";
 import { buildUrl, fetcher } from "@/utils/fetcher";
+import errorHandler from "@/utils/errors";
 import { formatDateTime } from "@/utils/format";
 
 import { ProjectContext } from "@/utils/context";
@@ -271,6 +273,7 @@ export default function Logs() {
     loading: runLoading,
     deleteRun,
   } = useRun(selectedRunId);
+  const { deleteRun: deleteRunById } = useDeleteRunById();
 
   if (!user.role) {
     return <Loader />;
@@ -433,6 +436,28 @@ export default function Logs() {
     }
   }
 
+  function openBulkDeleteModal() {
+    modals.openConfirmModal({
+      title: "Delete Logs",
+      confirmProps: { color: "red" },
+      children: (
+        <Text size="sm">
+          Are you sure you want to delete the selected logs? This action cannot
+          be undone.
+        </Text>
+      ),
+      labels: { confirm: "Confirm", cancel: "Cancel" },
+      onConfirm: async () => {
+        await Promise.all(
+          selectedRows.map((id) => errorHandler(deleteRunById(id))),
+        );
+        setIsSelectMode(false);
+        setSelectedRows([]);
+        setShouldMutate(true);
+      },
+    });
+  }
+
   // Show button if column changed or view has changes, or it's not a view
   const showSaveView = useMemo(
     () =>
@@ -633,6 +658,16 @@ export default function Logs() {
                   });
                 }}
               />
+              <Button
+                size="xs"
+                color="red"
+                variant="light"
+                leftSection={<IconTrash size={16} />}
+                disabled={selectedRows.length === 0}
+                onClick={openBulkDeleteModal}
+              >
+                Delete
+              </Button>
             )}
           </Group>
         </Group>
---FILE---
@@ -484,6 +484,16 @@ export function useRun(id: string | null, initialData?: any) {
     loading: isLoading,
   };
 }
+
+export function useDeleteRunById() {
+  const { projectId } = useContext(ProjectContext);
+
+  async function deleteRunById(id: string) {
+    await fetcher.delete(generateKey(`/runs/${id}`, projectId));
+  }
+
+  return { deleteRun: deleteRunById };
+}
 export function useLogCount(filters: any) {
   const { data, isLoading } = useProjectSWR(`/runs/count?${filters}`);
 

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The code implements bulk delete functionality for LLM logs as described in the title, including a delete button, confirmation modal, and deletion hook, despite the title typo and missing description.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The implementation fully matches the stated feature with proper error handling, confirmation dialog, and UI integration for bulk deletion of selected logs.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the code correctly implements bulk delete for LLM logs as stated in the PR title, with complete functionality including modal confirmation and proper error handling.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
