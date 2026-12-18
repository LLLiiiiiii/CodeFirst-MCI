# PR Annotation: 3188719077

## 📊 PR Metadata

- **PR ID:** 3188719077
- **PR Number:** #4208
- **Agent:** OpenAI Codex
- **Task Type:** Test
- **GitHub URL:** https://github.com/mochilang/mochi/pull/4208

## 📈 Code Change Statistics

- **Files Changed:** 1
  - Source files: 0
  - Test files: 1
  - Doc files: 0
  - Config files: 0
- **Lines:** +86 / -90 (total churn: 176)
- **File types:** .out:1

---

## 📝 PR Title

```
Update TPCH q11 IR golden
```

## 📄 PR Description (Body)

```
## Summary
- refresh TPCH q11 IR golden file after VM changes

## Testing
- `go test ./tests/vm -tags slow -run TestVM_TPCH/q11.mochi -v`
- `go test ./...`

------
https://chatgpt.com/codex/tasks/task_e_68629c44eef88320913abba46b3f64a0
```

---

## 📁 Files Changed

tests/dataset/tpc-h/out/q11.ir.out

---

## 🔧 Code Patches (Full Diffs)

@@ -1,4 +1,4 @@
-func main (regs=146)
+func main (regs=141)
   // let nation = [
   Const        r0, [{"n_name": "GERMANY", "n_nationkey": 1}, {"n_name": "FRANCE", "n_nationkey": 2}]
   // let supplier = [
@@ -99,7 +99,8 @@ L0:
   Len          r57, r56
   Const        r58, 0
   MakeMap      r59, 0, r0
-  Const        r60, []
+  Const        r61, []
+  Move         r60, r61
 L9:
   LessInt      r62, r58, r57
   JumpIfFalse  r62, L7
@@ -110,127 +111,122 @@ L9:
   In           r67, r66, r59
   JumpIfTrue   r67, L8
   // from x in filtered
-  Const        r68, []
-  Const        r69, "__group__"
-  Const        r70, true
-  Const        r71, "key"
+  Const        r68, "__group__"
+  Const        r69, true
   // group by x.ps_partkey into g
-  Move         r72, r65
+  Move         r70, r65
   // from x in filtered
-  Const        r73, "items"
+  Const        r71, "items"
+  Move         r72, r61
+  Const        r73, "count"
   Move         r74, r68
-  Const        r75, "count"
-  Const        r76, 0
-  Move         r77, r69
-  Move         r78, r70
-  Move         r79, r71
-  Move         r80, r72
-  Move         r81, r73
-  Move         r82, r74
-  Move         r83, r75
-  Move         r84, r76
-  MakeMap      r85, 4, r77
-  SetIndex     r59, r66, r85
-  Append       r60, r60, r85
+  Move         r75, r69
+  Move         r76, r55
+  Move         r77, r70
+  Move         r78, r71
+  Move         r79, r72
+  Move         r80, r73
+  Move         r81, r13
+  MakeMap      r82, 4, r74
+  SetIndex     r59, r66, r82
+  Append       r60, r60, r82
 L8:
-  Const        r87, "items"
-  Index        r88, r59, r66
-  Index        r89, r88, r87
-  Append       r90, r89, r63
-  SetIndex     r88, r87, r90
-  Const        r91, "count"
-  Index        r92, r88, r91
-  AddInt       r93, r92, r53
-  SetIndex     r88, r91, r93
+  Index        r84, r59, r66
+  Index        r85, r84, r71
+  Append       r86, r85, r63
+  SetIndex     r84, r71, r86
+  Index        r87, r84, r73
+  AddInt       r88, r87, r53
+  SetIndex     r84, r73, r88
   AddInt       r58, r58, r53
   Jump         L9
 L7:
-  Move         r94, r13
-  Len          r95, r60
+  Move         r89, r13
+  Len          r90, r60
 L13:
-  LessInt      r96, r94, r95
-  JumpIfFalse  r96, L10
-  Index        r98, r60, r94
+  LessInt      r91, r89, r90
+  JumpIfFalse  r91, L10
+  Index        r93, r60, r89
   // ps_partkey: g.key,
-  Const        r99, "ps_partkey"
-  Index        r100, r98, r55
+  Const        r94, "ps_partkey"
+  Index        r95, r93, r55
   // value: sum(from r in g select r.value)
-  Const        r101, "value"
-  Const        r102, []
-  IterPrep     r103, r98
-  Len          r104, r103
-  Move         r105, r13
+  Const        r96, "value"
+  Const        r97, []
+  IterPrep     r98, r93
+  Len          r99, r98
+  Move         r100, r13
 L12:
-  LessInt      r106, r105, r104
-  JumpIfFalse  r106, L11
-  Index        r108, r103, r105
-  Index        r109, r108, r7
-  Append       r102, r102, r109
-  AddInt       r105, r105, r53
+  LessInt      r101, r100, r99
+  JumpIfFalse  r101, L11
+  Index        r103, r98, r100
+  Index        r104, r103, r7
+  Append       r97, r97, r104
+  AddInt       r100, r100, r53
   Jump         L12
 L11:
-  Sum          r111, r102
+  Sum          r106, r97
   // ps_partkey: g.key,
-  Move         r112, r99
-  Move         r113, r100
+  Move         r107, r94
+  Move         r108, r95
   // value: sum(from r in g select r.value)
-  Move         r114, r101
-  Move         r115, r111
+  Move         r109, r96
+  Move         r110, r106
   // select {
-  MakeMap      r116, 2, r112
+  MakeMap      r111, 2, r107
   // from x in filtered
-  Append       r54, r54, r116
-  AddInt       r94, r94, r53
+  Append       r54, r54, r111
+  AddInt       r89, r89, r53
   Jump         L13
 L10:
   // sum(from x in filtered select x.value)
-  Const        r118, []
-  IterPrep     r119, r4
-  Len          r120, r119
-  Move         r121, r13
+  Const        r113, []
+  IterPrep     r114, r4
+  Len          r115, r114
+  Move         r116, r13
 L15:
-  LessInt      r122, r121, r120
-  JumpIfFalse  r122, L14
-  Index        r64, r119, r121
-  Index        r124, r64, r7
-  Append       r118, r118, r124
-  AddInt       r121, r121, r53
+  LessInt      r117, r116, r115
+  JumpIfFalse  r117, L14
+  Index        r64, r114, r116
+  Index        r119, r64, r7
+  Append       r113, r113, r119
+  AddInt       r116, r116, r53
   Jump         L15
 L14:
-  Sum          r126, r118
+  Sum          r121, r113
   // let threshold = total * 0.0001
-  Const        r127, 0.0001
-  MulFloat     r128, r126, r127
+  Const        r122, 0.0001
+  MulFloat     r123, r121, r122
   // from x in grouped
-  Const        r129, []
-  IterPrep     r130, r54
-  Len          r131, r130
-  Move         r132, r13
+  Const        r124, []
+  IterPrep     r125, r54
+  Len          r126, r125
+  Move         r127, r13
 L18:
-  LessInt      r133, r132, r131
-  JumpIfFalse  r133, L16
-  Index        r64, r130, r132
+  LessInt      r128, r127, r126
+  JumpIfFalse  r128, L16
+  Index        r64, r125, r127
   // where x.value > threshold
-  Index        r135, r64, r7
-  LessFloat    r136, r128, r135
-  JumpIfFalse  r136, L17
+  Index        r130, r64, r7
+  LessFloat    r131, r123, r130
+  JumpIfFalse  r131, L17
   // sort by -x.value
-  Index        r137, r64, r7
-  Neg          r139, r137
+  Index        r132, r64, r7
+  Neg          r134, r132
   // from x in grouped
-  Move         r140, r64
-  MakeList     r141, 2, r139
-  Append       r129, r129, r141
+  Move         r135, r64
+  MakeList     r136, 2, r134
+  Append       r124, r124, r136
 L17:
-  AddInt       r132, r132, r53
+  AddInt       r127, r127, r53
   Jump         L18
 L16:
   // sort by -x.value
-  Sort         r129, r129
+  Sort         r124, r124
   // json(result)
-  JSON         r129
+  JSON         r124
   // expect result == [
-  Const        r144, [{"ps_partkey": 1000, "value": 2000}, {"ps_partkey": 2000, "value": 50}]
-  Equal        r145, r129, r144
-  Expect       r145
+  Const        r139, [{"ps_partkey": 1000, "value": 2000}, {"ps_partkey": 2000, "value": 50}]
+  Equal        r140, r124, r139
+  Expect       r140
   Return       r0

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Description explains refreshing the TPCH q11 IR golden after VM changes, and the only diff updates that golden IR file accordingly.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** All modifications are confined to the q11 IR output used by tests, matching the narrow test-update scope described in the PR message.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR message and the single golden-file change are perfectly consistent, so it is fully aligned.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
