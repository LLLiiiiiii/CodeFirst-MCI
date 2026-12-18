# PR Annotation: 3117369127

## 📊 PR Metadata

- **PR ID:** 3117369127
- **PR Number:** #176
- **Agent:** OpenAI Codex
- **Task Type:** Bug Fix
- **GitHub URL:** https://github.com/neohaskell/NeoHaskell/pull/176

## 📈 Code Change Statistics

- **Files Changed:** 2
  - Source files: 1
  - Test files: 1
  - Doc files: 0
  - Config files: 0
- **Lines:** +27 / -4 (total churn: 31)
- **File types:** .hs:2

---

## 📝 PR Title

```
Fix optimistic concurrency test
```

## 📄 PR Description (Body)

```
## Summary
- add `toResult` helper in `Task`
- check optimistic concurrency results and ensure only one append succeeds

## Testing
- `nix-shell --run "cabal test core"` *(fails: unable to download packages)*

------
https://chatgpt.com/codex/tasks/task_e_684020db9cd4832a9d233ae0feabaf16
```

---

## 📁 Files Changed

core/core/Task.hs|core/testlib/Test/Service/EventStore/OptimisticConcurrency/Spec.hs

---

## 🔧 Code Patches (Full Diffs)

@@ -15,6 +15,7 @@ module Task (
   runNoErrors,
   mapArray,
   runResult,
+  toResult,
   unless,
   when,
   recover,
@@ -92,6 +93,15 @@ runResult task = do
     |> Except.runExceptT
     |> IO.map Result.fromEither
 
+-- | Execute a 'Task' and capture its result as a new 'Task'.
+--   Useful when running tasks concurrently and you need to
+--   inspect whether they succeeded or failed.
+toResult :: Task err value -> Task Unit (Result err value)
+toResult task =
+  task
+    |> runResult
+    |> fromIO
+
 
 run :: (Result err value -> IO value) -> Task err value -> IO value
 run reducer task = do
---FILE---
@@ -8,6 +8,7 @@ import Service.Event (Event (..))
 import Service.Event qualified as Event
 import Service.EventStore (EventStore)
 import Service.EventStore.Core qualified as EventStore
+import Result qualified
 import Task qualified
 import Test
 import Test.Service.EventStore.OptimisticConcurrency.Context qualified as Context
@@ -54,19 +55,31 @@ spec newStore = do
             |> ctx.store.appendToStream ctx.streamId (Event.StreamPosition 1)
             |> discard
             |> Task.mapError toText
-            |> Task.recover (\_ -> Task.yield unit)
+            |> Task.toResult
             |> AsyncTask.run
 
         event2Task <-
           event2
             |> ctx.store.appendToStream ctx.streamId (Event.StreamPosition 1)
             |> discard
             |> Task.mapError toText
-            |> Task.recover (\_ -> Task.yield unit)
+            |> Task.toResult
             |> AsyncTask.run
 
-        AsyncTask.waitFor event1Task
-        AsyncTask.waitFor event2Task
+        result1 <- AsyncTask.waitFor event1Task
+        result2 <- AsyncTask.waitFor event2Task
+
+        let successes =
+              (if Result.isOk result1 then 1 else 0)
+                + (if Result.isOk result2 then 1 else 0)
+
+        successes |> shouldBe 1
+
+        let failures =
+              (if Result.isErr result1 then 1 else 0)
+                + (if Result.isErr result2 then 1 else 0)
+
+        failures |> shouldBe 1
 
         -- Read back all events to verify
         events <-

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The PR description accurately describes adding the `toResult` helper and checking that only one append succeeds, which matches the code changes that replace error recovery with result checking and add assertions.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The code implements exactly what the description states: adds `toResult` helper and verifies optimistic concurrency by ensuring exactly one success and one failure in the test.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR is aligned as the description matches the implementation of the helper function and the test assertions that verify optimistic concurrency behavior.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
