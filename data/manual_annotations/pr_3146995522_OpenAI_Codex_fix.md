# PR Annotation: 3146995522

## 📊 PR Metadata

- **PR ID:** 3146995522
- **PR Number:** #166
- **Agent:** OpenAI Codex
- **Task Type:** Bug Fix
- **GitHub URL:** https://github.com/jdereg/java-util/pull/166

## 📈 Code Change Statistics

- **Files Changed:** 2
  - Source files: 1
  - Test files: 1
  - Doc files: 0
  - Config files: 0
- **Lines:** +65 / -5 (total churn: 70)
- **File types:** .java:2

---

## 📝 PR Title

```
Fix TTLCache LRU replacement logic
```

## 📄 PR Description (Body)

```
## Summary
- remove old LRU node when replacing an entry in TTLCache
- compute TTLCache hash code directly from cacheMap
- test for LRU node reuse on update
- test hashCode consistency after updates

## Testing
- `mvn -q -Dtest=TTLCacheTest test` *(fails: mvn not found)*

------
https://chatgpt.com/codex/tasks/task_b_684e2be27818832a8e2bbd89a5bf3b03
```

---

## 📁 Files Changed

src/main/java/com/cedarsoftware/util/TTLCache.java|src/test/java/com/cedarsoftware/util/TTLCacheTest.java

---

## 🔧 Code Patches (Full Diffs)

@@ -268,6 +268,11 @@ public V put(K key, V value) {
         boolean acquired = lock.tryLock();
         try {
             if (acquired) {
+                if (oldEntry != null) {
+                    // Remove the old node from the LRU chain
+                    unlink(oldEntry.node);
+                }
+
                 insertAtTail(node);
 
                 if (maxSize > -1 && cacheMap.size() > maxSize) {
@@ -539,11 +544,12 @@ public int hashCode() {
         lock.lock();
         try {
             int hashCode = 1;
-            for (Node<K, V> node = head.next; node != tail; node = node.next) {
-                Object key = node.key;
-                Object value = node.value;
-                hashCode = 31 * hashCode + (key == null ? 0 : key.hashCode());
-                hashCode = 31 * hashCode + (value == null ? 0 : value.hashCode());
+            for (Entry<K, CacheEntry<K, V>> entry : cacheMap.entrySet()) {
+                K key = entry.getValue().node.key;
+                V value = entry.getValue().node.value;
+                int entryHash = (key == null ? 0 : key.hashCode());
+                entryHash = 31 * entryHash + (value == null ? 0 : value.hashCode());
+                hashCode = 31 * hashCode + entryHash;
             }
             return hashCode;
         } finally {
---FILE---
@@ -280,6 +280,60 @@ void testHashCode() {
         assertNotEquals(cache1.hashCode(), cache2.hashCode());
     }
 
+    @Test
+    void testUpdateDoesNotCreateExtraNodes() throws Exception {
+        TTLCache<Integer, String> cache = new TTLCache<>(10000, 2);
+        cache.put(1, "A");
+        int nodeCount = getNodeCount(cache);
+
+        cache.put(1, "B");
+        assertEquals(nodeCount, getNodeCount(cache), "Updating key should not add LRU nodes");
+
+        cache.put(2, "C");
+        cache.put(3, "D");
+
+        assertEquals(2, cache.size());
+        assertFalse(cache.containsKey(1));
+    }
+
+    @Test
+    void testHashCodeAfterUpdate() {
+        TTLCache<Integer, String> cache1 = new TTLCache<>(10000, 3);
+        TTLCache<Integer, String> cache2 = new TTLCache<>(10000, 3);
+
+        cache1.put(1, "A");
+        cache2.put(1, "A");
+
+        cache1.put(1, "B");
+        cache2.put(1, "B");
+
+        cache1.put(2, "C");
+        cache2.put(2, "C");
+
+        assertEquals(cache1.hashCode(), cache2.hashCode());
+    }
+
+    // Helper method to count the number of nodes in the LRU list
+    private static int getNodeCount(TTLCache<?, ?> cache) throws Exception {
+        java.lang.reflect.Field headField = TTLCache.class.getDeclaredField("head");
+        headField.setAccessible(true);
+        Object head = headField.get(cache);
+
+        java.lang.reflect.Field tailField = TTLCache.class.getDeclaredField("tail");
+        tailField.setAccessible(true);
+        Object tail = tailField.get(cache);
+
+        java.lang.reflect.Field nextField = head.getClass().getDeclaredField("next");
+
+        int count = 0;
+        Object node = nextField.get(head);
+        while (node != tail) {
+            count++;
+            node = nextField.get(node);
+        }
+        return count;
+    }
+
     @Test
     void testToString() {
         ttlCache = new TTLCache<>(10000, -1);

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Description matches LRU node removal, revised hashCode, and new regression tests for updates.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Code implements the described TTLCache replacement fix and hashCode logic change with targeted tests.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both perspectives agree the bug fix, hashCode update, and tests are fully consistent with the PR description.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
