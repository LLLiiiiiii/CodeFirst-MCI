# PR Annotation: 3216426710

## 📊 PR Metadata

- **PR ID:** 3216426710
- **PR Number:** #279
- **Agent:** GitHub Copilot
- **Task Type:** Bug Fix
- **GitHub URL:** https://github.com/python-cachier/cachier/pull/279

## 📈 Code Change Statistics

- **Files Changed:** 4
  - Source files: 2
  - Test files: 2
  - Doc files: 0
  - Config files: 0
- **Lines:** +199 / -69 (total churn: 268)
- **File types:** .py:4

---

## 📝 PR Title

```
Fix caching regression: enable_caching() now affects existing decorators
```

## 📄 PR Description (Body)

```
## Problem

There was a regression in cachier v3.1.2 where `enable_caching()` and `disable_caching()` calls did not affect decorators that were defined when caching was in a different state. This broke the expected behavior where global caching enable/disable should work for all existing cached functions.

Consider this example that worked in v3.0.1 but failed in v3.1.2:

```python
import datetime
import cachier

# Start with caching disabled
cachier.set_default_params(caching_enabled=False, separate_files=True)

class Test:
    def __init__(self, cache_ttl=None):
        self.counter = 0
        if cache_ttl is not None:
            stale_after = datetime.timedelta(seconds=cache_ttl)
            cachier.set_default_params(stale_after=stale_after)
            cachier.enable_caching()  # This should enable caching for existing decorators

    @cachier.cachier()  # Decorator defined when caching was disabled
    def test(self, param):
        self.counter += 1
        assert self.counter < 2  # Should only be called once due to caching
        return param

t = Test(cache_ttl=1)
t.test("a")
t.test("a")  # This should come from cache, not call the function again
```

## Root Cause

The issue was in `src/cachier/core.py` where `_global_params.caching_enabled` was imported statically at decorator definition time rather than being checked dynamically at function call time. This meant that decorators captured a snapshot of the caching state when they were defined, and subsequent calls to `enable_caching()` or `disable_caching()` had no effect on them.

## Solution

Made the `caching_enabled` check dynamic by:

1. Removing the static import of `_global_params` from the `cachier` decorator function
2. Adding a dynamic import of `_global_params` in the `_call` function right before the caching check
3. This ensures that each function call checks the current global caching state, not the state from when the decorator was defined

The fix is minimal and surgical, following the same pattern used for other dynamic parameters in the codebase.

## Changes

- **Fixed**: Dynamic checking of `_global_params.caching_enabled` in function calls
- **Added**: Comprehensive test coverage for the regression scenario
- **Verified**: Existing functionality remains unchanged

## Testing

Added three test cases that verify:
1. Decorators defined when caching is disabled can be enabled later
2. Decorators defined when caching is enabled can be disabled later  
3. The exact scenario from the original issue report works correctly

Fixes #254.

<!-- START COPILOT CODING AGENT TIPS -->
---

💬 Share your feedback on Copilot coding agent for the chance to win a $200 gift card! Click [here](https://survey.alchemer.com/s3/8343779/Copilot-Coding-agent) to start the survey.
```

---

## 📁 Files Changed

debug_test.py|test_issue.py|src/cachier/core.py|tests/test_caching_regression.py

---

## 🔧 Code Patches (Full Diffs)

@@ -0,0 +1,39 @@
+import datetime
+import cachier
+
+# Test to understand the problem better
+print("=== Test understanding ===")
+
+# First, set caching disabled initially
+cachier.set_global_params(caching_enabled=False, separate_files=True)
+print(f"Initial caching enabled: {cachier.get_global_params().caching_enabled}")
+
+class Test:
+    def __init__(self, cache_ttl = None):
+        self.counter = 0
+        if cache_ttl is not None:
+            stale_after = datetime.timedelta(seconds=cache_ttl)
+            # Update stale_after and enable caching
+            cachier.set_global_params(stale_after=stale_after)
+            cachier.enable_caching()
+            print(f"After enabling: {cachier.get_global_params().caching_enabled}")
+
+    @cachier.cachier()
+    def test(self, param):
+        print(f"Function called, counter: {self.counter}")
+        self.counter += 1
+        return param
+
+if __name__ == "__main__":
+    print("Creating Test instance...")
+    t = Test(cache_ttl=1)
+    
+    print("First call:")
+    result1 = t.test("a")
+    print(f"Result: {result1}, Counter: {t.counter}")
+    
+    print("Second call:")
+    result2 = t.test("a")
+    print(f"Result: {result2}, Counter: {t.counter}")
+    
+    print(f"Final caching enabled: {cachier.get_global_params().caching_enabled}")
\ No newline at end of file
---FILE---
@@ -0,0 +1,23 @@
+import datetime
+import cachier
+
+cachier.set_default_params(caching_enabled=False, separate_files=True)
+
+class Test:
+    def __init__(self, cache_ttl = None):
+        self.counter = 0
+        if cache_ttl is not None:
+            stale_after = datetime.timedelta(seconds=cache_ttl)
+            cachier.set_default_params(stale_after=stale_after)
+            cachier.enable_caching()
+
+    @cachier.cachier()
+    def test(self, param):
+        self.counter += 1
+        assert self.counter < 2
+        return param
+
+if __name__ == "__main__":
+    t = Test(cache_ttl=1)
+    t.test("a")
+    t.test("a")
\ No newline at end of file
---FILE---
@@ -1,39 +0,0 @@
-import datetime
-import cachier
-
-# Test to understand the problem better
-print("=== Test understanding ===")
-
-# First, set caching disabled initially
-cachier.set_global_params(caching_enabled=False, separate_files=True)
-print(f"Initial caching enabled: {cachier.get_global_params().caching_enabled}")
-
-class Test:
-    def __init__(self, cache_ttl = None):
-        self.counter = 0
-        if cache_ttl is not None:
-            stale_after = datetime.timedelta(seconds=cache_ttl)
-            # Update stale_after and enable caching
-            cachier.set_global_params(stale_after=stale_after)
-            cachier.enable_caching()
-            print(f"After enabling: {cachier.get_global_params().caching_enabled}")
-
-    @cachier.cachier()
-    def test(self, param):
-        print(f"Function called, counter: {self.counter}")
-        self.counter += 1
-        return param
-
-if __name__ == "__main__":
-    print("Creating Test instance...")
-    t = Test(cache_ttl=1)
-    
-    print("First call:")
-    result1 = t.test("a")
-    print(f"Result: {result1}, Counter: {t.counter}")
-    
-    print("Second call:")
-    result2 = t.test("a")
-    print(f"Result: {result2}, Counter: {t.counter}")
-    
-    print(f"Final caching enabled: {cachier.get_global_params().caching_enabled}")
\ No newline at end of file
---FILE---
@@ -185,8 +185,6 @@ def cachier(
         None will not be cached and are recalculated every call.
 
     """
-    from .config import _global_params
-
     # Check for deprecated parameters
     if hash_params is not None:
         message = (
@@ -289,6 +287,8 @@ def _call(*args, max_age: Optional[timedelta] = None, **kwds):
 
             _print = print if verbose else lambda x: None
 
+            # Check current global caching state dynamically
+            from .config import _global_params
             if ignore_cache or not _global_params.caching_enabled:
                 return (
                     func(args[0], **kwargs)
---FILE---
@@ -1,23 +0,0 @@
-import datetime
-import cachier
-
-cachier.set_default_params(caching_enabled=False, separate_files=True)
-
-class Test:
-    def __init__(self, cache_ttl = None):
-        self.counter = 0
-        if cache_ttl is not None:
-            stale_after = datetime.timedelta(seconds=cache_ttl)
-            cachier.set_default_params(stale_after=stale_after)
-            cachier.enable_caching()
-
-    @cachier.cachier()
-    def test(self, param):
-        self.counter += 1
-        assert self.counter < 2
-        return param
-
-if __name__ == "__main__":
-    t = Test(cache_ttl=1)
-    t.test("a")
-    t.test("a")
\ No newline at end of file
---FILE---
@@ -0,0 +1,127 @@
+"""Test for caching enable/disable regression issue.
+
+This test ensures that decorators defined when caching is disabled
+can still be enabled later via enable_caching().
+"""
+import datetime
+
+import cachier
+
+
+def test_enable_caching_after_decorator_definition():
+    """Test that enable_caching() affects decorators when caching disabled."""
+    # Start with caching disabled
+    cachier.set_global_params(caching_enabled=False)
+
+    call_count = 0
+
+    # Use memory backend to avoid file cache persistence issues
+    @cachier.cachier(backend='memory')
+    def test_func(param):
+        nonlocal call_count
+        call_count += 1
+        return f"result_{param}"
+
+    # Initially caching is disabled, so function should be called each time
+    result1 = test_func("a")
+    assert result1 == "result_a"
+    assert call_count == 1
+
+    result2 = test_func("a")  # Same args, but caching disabled
+    assert result2 == "result_a"
+    assert call_count == 2  # Function called again
+
+    # Now enable caching
+    cachier.enable_caching()
+
+    # Function should now be cached
+    result3 = test_func("a")  # Same args, caching now enabled
+    assert result3 == "result_a"
+    assert call_count == 3  # Called once more to populate cache
+
+    result4 = test_func("a")  # Same args, should come from cache
+    assert result4 == "result_a"
+    assert call_count == 3  # Not called again - came from cache!
+
+    # Different args should still call the function
+    result5 = test_func("b")
+    assert result5 == "result_b"
+    assert call_count == 4
+
+    # Same new args should be cached
+    result6 = test_func("b")
+    assert result6 == "result_b"
+    assert call_count == 4  # Not called again - came from cache!
+
+
+def test_disable_caching_after_decorator_definition():
+    """Test that disable_caching() affects decorators when caching enabled."""
+    # Start with caching enabled
+    cachier.enable_caching()
+
+    call_count = 0
+
+    # Use memory backend to avoid file cache persistence issues
+    @cachier.cachier(backend='memory')
+    def test_func(param):
+        nonlocal call_count
+        call_count += 1
+        return f"result_{param}"
+
+    # Caching is enabled, so function should be cached
+    result1 = test_func("a")
+    assert result1 == "result_a"
+    assert call_count == 1
+
+    result2 = test_func("a")  # Same args, should come from cache
+    assert result2 == "result_a"
+    assert call_count == 1  # Not called again
+
+    # Now disable caching
+    cachier.disable_caching()
+
+    # Function should no longer use cache
+    result3 = test_func("a")  # Same args, but caching now disabled
+    assert result3 == "result_a"
+    assert call_count == 2  # Function called again
+
+    result4 = test_func("a")  # Same args, caching still disabled
+    assert result4 == "result_a"
+    assert call_count == 3  # Called again
+
+
+def test_original_issue_scenario():
+    """Test the exact scenario from the GitHub issue."""
+    # Set up the same initial state as the issue
+    cachier.set_global_params(caching_enabled=False, separate_files=True)
+
+    class Test:
+        def __init__(self, cache_ttl=None):
+            self.counter = 0
+            if cache_ttl is not None:
+                stale_after = datetime.timedelta(seconds=cache_ttl)
+                cachier.set_global_params(stale_after=stale_after)
+                cachier.enable_caching()
+
+        # Use memory backend to avoid file cache persistence issues
+        @cachier.cachier(backend='memory')
+        def test(self, param):
+            self.counter += 1
+            return param
+
+    # This should work without assertion error
+    t = Test(cache_ttl=1)
+    result1 = t.test("a")
+    assert result1 == "a"
+    assert t.counter == 1
+
+    result2 = t.test("a")  # Should come from cache
+    assert result2 == "a"
+    assert t.counter == 1  # Counter should not increment
+
+
+if __name__ == "__main__":
+    test_enable_caching_after_decorator_definition()
+    test_disable_caching_after_decorator_definition()
+    test_original_issue_scenario()
+    print("All tests passed!")
---FILE---
@@ -289,6 +289,7 @@ def _call(*args, max_age: Optional[timedelta] = None, **kwds):
 
             # Check current global caching state dynamically
             from .config import _global_params
+
             if ignore_cache or not _global_params.caching_enabled:
                 return (
                     func(args[0], **kwargs)
---FILE---
@@ -1,8 +1,10 @@
 """Test for caching enable/disable regression issue.
 
-This test ensures that decorators defined when caching is disabled
-can still be enabled later via enable_caching().
+This test ensures that decorators defined when caching is disabled can still be
+enabled later via enable_caching().
+
 """
+
 import datetime
 
 import cachier
@@ -16,7 +18,7 @@ def test_enable_caching_after_decorator_definition():
     call_count = 0
 
     # Use memory backend to avoid file cache persistence issues
-    @cachier.cachier(backend='memory')
+    @cachier.cachier(backend="memory")
     def test_func(param):
         nonlocal call_count
         call_count += 1
@@ -62,7 +64,7 @@ def test_disable_caching_after_decorator_definition():
     call_count = 0
 
     # Use memory backend to avoid file cache persistence issues
-    @cachier.cachier(backend='memory')
+    @cachier.cachier(backend="memory")
     def test_func(param):
         nonlocal call_count
         call_count += 1
@@ -104,7 +106,7 @@ def __init__(self, cache_ttl=None):
                 cachier.enable_caching()
 
         # Use memory backend to avoid file cache persistence issues
-        @cachier.cachier(backend='memory')
+        @cachier.cachier(backend="memory")
         def test(self, param):
             self.counter += 1
             return param

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The PR description accurately identifies the root cause (static import capturing state at definition time) and the solution (dynamic import at call time), which matches the code changes exactly.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The code changes directly implement the described fix by moving the _global_params import from decorator definition to function call time, and the comprehensive test suite validates the regression fix.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR description precisely matches the code implementation, with the fix correctly addressing the caching state capture issue through dynamic parameter checking.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
