# PR Annotation: 3107153779

## 📊 PR Metadata

- **PR ID:** 3107153779
- **PR Number:** #679
- **Agent:** OpenAI Codex
- **Task Type:** Bug Fix
- **GitHub URL:** https://github.com/OpenHFT/Chronicle-Bytes/pull/679

## 📈 Code Change Statistics

- **Files Changed:** 2
  - Source files: 2
  - Test files: 0
  - Doc files: 0
  - Config files: 0
- **Lines:** +42 / -8 (total churn: 50)
- **File types:** .java:2

---

## 📝 PR Title

```
Add overflow checks in Binary Array References
```

## 📄 PR Description (Body)

```
## Summary
- validate capacity shifts in `BinaryIntArrayReference` and `BinaryLongArrayReference`
- prevent long overflow in `write`, `lazyWrite`, `peakLength`, `readMarshallable`, and `sizeInBytes`

## Testing
- `mvn -version` *(fails: command not found)*

------
https://chatgpt.com/codex/tasks/task_e_683c121fb7a88329b5befa4de478ddcd
```

---

## 📁 Files Changed

src/main/java/net/openhft/chronicle/bytes/ref/BinaryIntArrayReference.java|src/main/java/net/openhft/chronicle/bytes/ref/BinaryLongArrayReference.java

---

## 🔧 Code Patches (Full Diffs)

@@ -131,11 +131,15 @@ public static void write(@NotNull Bytes<?> bytes, @NonNegative long capacity)
             throws BufferOverflowException, IllegalArgumentException, IllegalStateException {
         assert (bytes.writePosition() & 0x7) == 0;
 
+        if (capacity > (Long.MAX_VALUE >> SHIFT))
+            throw new IllegalArgumentException("Capacity " + capacity + " is too large and would overflow when shifted by " + SHIFT);
+
         bytes.writeLong(capacity);
         bytes.writeLong(0L); // used
         long start = bytes.writePosition();
-        bytes.zeroOut(start, start + (capacity << SHIFT));
-        bytes.writeSkip(capacity << SHIFT);
+        long sizeToSkip = capacity << SHIFT;
+        bytes.zeroOut(start, start + sizeToSkip);
+        bytes.writeSkip(sizeToSkip);
     }
 
     /**
@@ -151,9 +155,13 @@ public static void lazyWrite(@NotNull Bytes<?> bytes, @NonNegative long capacity
             throws BufferOverflowException, IllegalStateException {
         assert (bytes.writePosition() & 0x7) == 0;
 
+        if (capacity > (Long.MAX_VALUE >> SHIFT))
+            throw new IllegalArgumentException("Capacity " + capacity + " is too large and would overflow when shifted by " + SHIFT);
+
         bytes.writeLong(capacity);
         bytes.writeLong(0L); // used
-        bytes.writeSkip(capacity << SHIFT);
+        long sizeToSkip = capacity << SHIFT;
+        bytes.writeSkip(sizeToSkip);
     }
 
     /**
@@ -170,6 +178,8 @@ public static long peakLength(@NotNull BytesStore<?, ?> bytes, @NonNegative long
             throws BufferUnderflowException, IllegalStateException {
         final long capacity = bytes.readLong(offset + CAPACITY);
         assert capacity > 0 : "capacity too small " + capacity;
+        if (capacity > (Long.MAX_VALUE - VALUES) >> SHIFT)
+            throw new ArithmeticException("Capacity " + capacity + " is too large, would overflow peakLength calculation.");
         return (capacity << SHIFT) + VALUES;
     }
 
@@ -373,7 +383,11 @@ public void readMarshallable(BytesIn<?> bytes)
         if (used < 0 || used > capacity)
             throw new IORuntimeException("Corrupt used value");
 
-        bytes.readSkip(capacity << SHIFT);
+        if (capacity > (Long.MAX_VALUE >> SHIFT))
+            throw new IllegalArgumentException("Capacity " + capacity + " is too large and would overflow when shifted by " + SHIFT);
+
+        long sizeToSkip = capacity << SHIFT;
+        bytes.readSkip(sizeToSkip);
         long len = bytes.readPosition() - position;
         bytesStore((Bytes) bytes, position, len);
     }
@@ -532,6 +546,8 @@ public long sizeInBytes(@NonNegative long capacity)
             throws IllegalStateException {
         throwExceptionIfClosed();
 
+        if (capacity > (Long.MAX_VALUE - VALUES) >> SHIFT)
+            throw new ArithmeticException("Capacity " + capacity + " is too large, would overflow sizeInBytes calculation.");
         return (capacity << SHIFT) + VALUES;
     }
 
---FILE---
@@ -146,11 +146,15 @@ public static void write(@NotNull Bytes<?> bytes, @NonNegative long capacity)
             throws BufferOverflowException, IllegalArgumentException, IllegalStateException {
         assert (bytes.writePosition() & 0x7) == 0;
 
+        if (capacity > (Long.MAX_VALUE >> SHIFT))
+            throw new IllegalArgumentException("Capacity " + capacity + " is too large and would overflow when shifted by " + SHIFT);
+
         bytes.writeLong(capacity);
         bytes.writeLong(0L); // used
         long start = bytes.writePosition();
-        bytes.zeroOut(start, start + (capacity << SHIFT));
-        bytes.writeSkip(capacity << SHIFT);
+        long sizeToSkip = capacity << SHIFT;
+        bytes.zeroOut(start, start + sizeToSkip);
+        bytes.writeSkip(sizeToSkip);
     }
 
     /**
@@ -168,9 +172,13 @@ public static void lazyWrite(@NotNull Bytes<?> bytes, @NonNegative long capacity
             throws BufferOverflowException, IllegalStateException {
         assert (bytes.writePosition() & 0x7) == 0;
 
+        if (capacity > (Long.MAX_VALUE >> SHIFT))
+            throw new IllegalArgumentException("Capacity " + capacity + " is too large and would overflow when shifted by " + SHIFT);
+
         bytes.writeLong(capacity);
         bytes.writeLong(0L); // used
-        bytes.writeSkip(capacity << SHIFT);
+        long sizeToSkip = capacity << SHIFT;
+        bytes.writeSkip(sizeToSkip);
     }
 
     /**
@@ -188,6 +196,8 @@ public static long peakLength(@NotNull BytesStore<?, ?> bytes, @NonNegative long
             throws BufferUnderflowException, IllegalStateException {
         long capacity = bytes.readLong(offset + CAPACITY);
         assert capacity > 0 : "capacity too small " + capacity;
+        if (capacity > (Long.MAX_VALUE - VALUES) >> SHIFT)
+            throw new ArithmeticException("Capacity " + capacity + " is too large, would overflow peakLength calculation.");
         return (capacity << SHIFT) + VALUES;
     }
 
@@ -213,6 +223,8 @@ public static long peakLength(@NotNull BytesStore<?, ?> bytes, @NonNegative long
             capacity = capacityHint;
         }
         assert capacity > 0 : "capacity too small " + capacity;
+        if (capacity > (Long.MAX_VALUE - VALUES) >> SHIFT)
+            throw new ArithmeticException("Capacity " + capacity + " is too large, would overflow peakLength calculation.");
         return (capacity << SHIFT) + VALUES;
     }
 
@@ -325,7 +337,11 @@ public void readMarshallable(BytesIn<?> bytes)
         if (used < 0 || used > capacity)
             throw new IORuntimeException("Corrupt used value");
 
-        bytes.readSkip(capacity << SHIFT);
+        if (capacity > (Long.MAX_VALUE >> SHIFT))
+            throw new IllegalArgumentException("Capacity " + capacity + " is too large and would overflow when shifted by " + SHIFT);
+
+        long sizeToSkip = capacity << SHIFT;
+        bytes.readSkip(sizeToSkip);
         long len = bytes.readPosition() - position;
         bytesStore((Bytes) bytes, position, len);
     }
@@ -420,6 +436,8 @@ public long sizeInBytes(@NonNegative long capacity)
             throws IllegalStateException {
         throwExceptionIfClosed();
 
+        if (capacity > (Long.MAX_VALUE - VALUES) >> SHIFT)
+            throw new ArithmeticException("Capacity " + capacity + " is too large, would overflow sizeInBytes calculation.");
         return (capacity << SHIFT) + VALUES;
     }
 

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Description states overflow checks added in both classes for the specified methods, and code shows validation checks added exactly as described.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Overflow validation checks are correctly implemented in both BinaryIntArrayReference and BinaryLongArrayReference for all mentioned methods.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the overflow checks match the description across both classes and all specified methods.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
