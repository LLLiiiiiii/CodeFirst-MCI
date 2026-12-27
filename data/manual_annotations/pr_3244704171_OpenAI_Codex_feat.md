# PR Annotation: 3244704171

## 📊 PR Metadata

- **PR ID:** 3244704171
- **PR Number:** #9895
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/mochilang/mochi/pull/9895

## 📈 Code Change Statistics

- **Files Changed:** 2
  - Source files: 0
  - Test files: 2
  - Doc files: 0
  - Config files: 0
- **Lines:** +66 / -0 (total churn: 66)
- **File types:** .mochi:1|.out:1

---

## 📝 PR Title

```
Add Mochi solution for Rosetta task 250
```

## 📄 PR Description (Body)

```
## Summary
- add Mochi translation for "Define a primitive data type"
- include expected output for the new program

## Testing
- `go test ./...` *(fails: signal interrupt)*

------
https://chatgpt.com/codex/tasks/task_e_687ae5406a4c83208e38c760e11082ae
```

---

## 📁 Files Changed

tests/rosetta/x/Mochi/define-a-primitive-data-type.mochi|tests/rosetta/x/Mochi/define-a-primitive-data-type.out

---

## 🔧 Code Patches (Full Diffs)

@@ -0,0 +1,57 @@
+// Mochi translation of Rosetta "Define a primitive data type" task
+// Translated from Go version in tests/rosetta/x/Go/define-a-primitive-data-type.go
+
+type TinyInt {
+  value: int
+
+  fun Add(t2: TinyInt): TinyInt {
+    return NewTinyInt(value + t2.value)
+  }
+
+  fun Sub(t2: TinyInt): TinyInt {
+    return NewTinyInt(value - t2.value)
+  }
+
+  fun Mul(t2: TinyInt): TinyInt {
+    return NewTinyInt(value * t2.value)
+  }
+
+  fun Div(t2: TinyInt): TinyInt {
+    return NewTinyInt(value / t2.value)
+  }
+
+  fun Rem(t2: TinyInt): TinyInt {
+    return NewTinyInt(value % t2.value)
+  }
+
+  fun Inc(): TinyInt {
+    return Add(NewTinyInt(1))
+  }
+
+  fun Dec(): TinyInt {
+    return Sub(NewTinyInt(1))
+  }
+}
+
+fun NewTinyInt(i: int): TinyInt {
+  if i < 1 { i = 1 }
+  else if i > 10 { i = 10 }
+  return TinyInt{ value: i }
+}
+
+fun main() {
+  let t1 = NewTinyInt(6)
+  let t2 = NewTinyInt(3)
+
+  print("t1      = " + str(t1.value))
+  print("t2      = " + str(t2.value))
+  print("t1 + t2 = " + str(t1.Add(t2).value))
+  print("t1 - t2 = " + str(t1.Sub(t2).value))
+  print("t1 * t2 = " + str(t1.Mul(t2).value))
+  print("t1 / t2 = " + str(t1.Div(t2).value))
+  print("t1 % t2 = " + str(t1.Rem(t2).value))
+  print("t1 + 1  = " + str(t1.Inc().value))
+  print("t1 - 1  = " + str(t1.Dec().value))
+}
+
+main()
---FILE---
@@ -0,0 +1,9 @@
+t1      = 6
+t2      = 3
+t1 + t2 = 9
+t1 - t2 = 3
+t1 * t2 = 10
+t1 / t2 = 2
+t1 % t2 = 1
+t1 + 1  = 7
+t1 - 1  = 5

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The PR description states adding Mochi translation for "Define a primitive data type" with expected output, which matches the TinyInt implementation and output file added.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Code adds a complete Mochi implementation of a primitive data type with arithmetic operations and the corresponding expected output file as described.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the implementation directly fulfills the stated goal of adding a Mochi translation with expected output for the primitive data type task.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
