# PR Annotation: 3104613438

## 📊 PR Metadata

- **PR ID:** 3104613438
- **PR Number:** #3931
- **Agent:** GitHub Copilot
- **Task Type:** Bug Fix
- **GitHub URL:** https://github.com/wvlet/airframe/pull/3931

## 📈 Code Change Statistics

- **Files Changed:** 1
  - Source files: 0
  - Test files: 1
  - Doc files: 0
  - Config files: 0
- **Lines:** +55 / -0 (total churn: 55)
- **File types:** .scala:1

---

## 📝 PR Title

```
[WIP] Surface.of[Int] after Surface.of[1] returns Surface.of[Object]
```

## 📄 PR Description (Body)

```
- [x] Explored repository structure and build system
- [x] Reproduced the issue described in the problem statement
- [x] Confirmed the issue occurs in Scala 2.13 but not Scala 3
- [x] Created test case that demonstrates the problem
- [ ] Analyze the root cause of the cache key collision between literal types and base types
- [ ] Implement fix to generate distinct cache keys for literal vs base types  
- [ ] Verify fix works for all affected literal types (Int, Double, Char, Boolean)
- [ ] Run full test suite to ensure no regressions

The issue is confirmed: In Scala 2, `Surface.of[1]` and `Surface.of[Int]` generate the same cache key, causing `Surface.of[Int]` to return an Object surface instead of Primitive.Int. This affects other primitive types as well.

Fixes #3813.

---

💡 You can make Copilot smarter by setting up custom instructions, customizing its development environment and configuring Model Context Protocol (MCP) servers. Learn more [Copilot coding agent tips](https://gh.io/copilot-coding-agent-tips) in the docs.
```

---

## 📁 Files Changed

airframe-surface/src/test/scala/wvlet/airframe/surface/LiteralSurfaceTest.scala

---

## 🔧 Code Patches (Full Diffs)

@@ -0,0 +1,55 @@
+/*
+ * Licensed under the Apache License, Version 2.0 (the "License");
+ * you may not use this file except in compliance with the License.
+ * You may obtain a copy of the License at
+ *
+ *    http://www.apache.org/licenses/LICENSE-2.0
+ *
+ * Unless required by applicable law or agreed to in writing, software
+ * distributed under the License is distributed on an "AS IS" BASIS,
+ * WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
+ * See the License for the specific language governing permissions and
+ * limitations under the License.
+ */
+
+package wvlet.airframe.surface
+
+import wvlet.airspec.AirSpec
+
+/**
+  * Test for literal surface handling issue
+  */
+class LiteralSurfaceTest extends AirSpec {
+  test("reproduce the exact issue from the problem statement") {
+    // Clear cache to ensure fresh state
+    surfaceCache.clear()
+    
+    // Follow the exact sequence in the problem statement
+    val literal1 = Surface.of[1] // Object
+    val intSurface = Surface.of[Int] // Object
+    val seqIntSurface = Surface.of[Seq[Int]]
+    
+    println(s"Surface.of[1]: ${literal1}")
+    println(s"Surface.of[Int]: ${intSurface}")
+    println(s"Surface.of[Seq[Int]].toString() == 'Seq[Object]': ${seqIntSurface.toString() == "Seq[Object]"}")
+    
+    // All of these return Object if run in this order
+    val literal1_0 = Surface.of[1.0]
+    val doubleSurface = Surface.of[Double]
+    
+    println(s"Surface.of[1.0]: ${literal1_0}")
+    println(s"Surface.of[Double]: ${doubleSurface}")
+    
+    val literalChar = Surface.of['a']
+    val charSurface = Surface.of[Char]
+    
+    println(s"Surface.of['a']: ${literalChar}")
+    println(s"Surface.of[Char]: ${charSurface}")
+    
+    val literalBool = Surface.of[true]
+    val boolSurface = Surface.of[Boolean]
+    
+    println(s"Surface.of[true]: ${literalBool}")
+    println(s"Surface.of[Boolean]: ${boolSurface}")
+  }
+}
\ No newline at end of file

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** misaligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The PR is labeled as a bug fix but only adds a test case that reproduces the issue; the actual fix implementation is not present despite being mentioned in the unchecked tasks.

---

### Annotator 2

**Label (aligned / partial / misaligned):** misaligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The PR title indicates a fix but the code changes only include a test file reproducing the bug, with the fix implementation tasks still unchecked in the description.

---

### Consensus (after discussion)

**Consensus Label:** misaligned

**Consensus Notes:** Both annotators agree the PR is misaligned because it claims to be a fix but only contains test code that reproduces the issue, not the actual fix implementation.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
