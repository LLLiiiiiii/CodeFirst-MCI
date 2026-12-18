# PR Annotation: 3247870307

## 📊 PR Metadata

- **PR ID:** 3247870307
- **PR Number:** #1818
- **Agent:** Cursor
- **Task Type:** Documentation
- **GitHub URL:** https://github.com/imbhargav5/rooks/pull/1818

## 📈 Code Change Statistics

- **Files Changed:** 1
  - Source files: 0
  - Test files: 0
  - Doc files: 1
  - Config files: 0
- **Lines:** +142 / -5 (total churn: 147)
- **File types:** .mdx:1

---

## 📝 PR Title

```
Document useSafeSetState hook
```

## 📄 PR Description (Body)

```
Add comprehensive documentation for `useSafeSetState` hook to explain its purpose and usage.

---

**Open Background Agent:** 
[Web](https://www.cursor.com/agents?id=bc-ee9a0ae4-f0bf-4de5-a4f9-73ded431234a) · [Cursor](https://cursor.com/background-agent?bcId=bc-ee9a0ae4-f0bf-4de5-a4f9-73ded431234a)

Learn more about [Background Agents](https://docs.cursor.com/background-agents)
```

---

## 📁 Files Changed

apps/website/content/docs/hooks/useSafeSetState.mdx

---

## 🔧 Code Patches (Full Diffs)

@@ -6,14 +6,151 @@ sidebar_label: useSafeSetState
 
 ## About
 
-set state but ignores if component has already unmounted
+A hook that provides a safe version of `useState` that prevents state updates after the component has unmounted. This is particularly useful for async operations to avoid memory leaks and React warnings.
+
+[//]: # "Main"
 
 ## Examples
 
-```tsx
-import {useSafeSetState} from "rooks"
+#### Basic example
+
+```jsx
+import { useSafeSetState } from "rooks";
+
 export default function App() {
-  useSafeSetState();
-  return null
+  const [count, setSafeCount] = useSafeSetState(0);
+
+  const handleAsyncIncrement = async () => {
+    // Simulate an async operation
+    await new Promise(resolve => setTimeout(resolve, 2000));
+    
+    // This will only update state if the component is still mounted
+    setSafeCount(prev => prev + 1);
+  };
+
+  return (
+    <div>
+      <p>Count: {count}</p>
+      <button onClick={handleAsyncIncrement}>
+        Async Increment (2s delay)
+      </button>
+      <button onClick={() => setSafeCount(0)}>
+        Reset
+      </button>
+    </div>
+  );
 }
 ```
+
+#### Example with fetch operation
+
+```jsx
+import { useSafeSetState } from "rooks";
+import { useEffect } from "react";
+
+export default function UserProfile({ userId }) {
+  const [user, setSafeUser] = useSafeSetState(null);
+  const [loading, setSafeLoading] = useSafeSetState(true);
+
+  useEffect(() => {
+    const fetchUser = async () => {
+      try {
+        setSafeLoading(true);
+        const response = await fetch(`/api/users/${userId}`);
+        const userData = await response.json();
+        
+        // Safe to call even if component unmounts during fetch
+        setSafeUser(userData);
+        setSafeLoading(false);
+      } catch (error) {
+        console.error('Failed to fetch user:', error);
+        setSafeLoading(false);
+      }
+    };
+
+    fetchUser();
+  }, [userId, setSafeUser, setSafeLoading]);
+
+  if (loading) return <div>Loading...</div>;
+  if (!user) return <div>User not found</div>;
+
+  return (
+    <div>
+      <h1>{user.name}</h1>
+      <p>{user.email}</p>
+    </div>
+  );
+}
+```
+
+#### Example with functional state updates
+
+```jsx
+import { useSafeSetState } from "rooks";
+
+export default function Counter() {
+  const [state, setSafeState] = useSafeSetState({
+    count: 0,
+    lastUpdated: Date.now()
+  });
+
+  const increment = () => {
+    setSafeState(prevState => ({
+      count: prevState.count + 1,
+      lastUpdated: Date.now()
+    }));
+  };
+
+  const delayedIncrement = () => {
+    setTimeout(() => {
+      // This update will be ignored if component unmounts
+      setSafeState(prevState => ({
+        ...prevState,
+        count: prevState.count + 1
+      }));
+    }, 3000);
+  };
+
+  return (
+    <div>
+      <p>Count: {state.count}</p>
+      <p>Last updated: {new Date(state.lastUpdated).toLocaleTimeString()}</p>
+      <button onClick={increment}>Increment Now</button>
+      <button onClick={delayedIncrement}>Increment in 3s</button>
+    </div>
+  );
+}
+```
+
+### Arguments
+
+| Argument value | Type | Description                    | Default   |
+| -------------- | ---- | ------------------------------ | --------- |
+| initialState   | T    | The initial state value        | undefined |
+
+### Returns
+
+Returns an array with two elements:
+
+| Return value  | Type                              | Description                                                           | Default   |
+| ------------- | --------------------------------- | --------------------------------------------------------------------- | --------- |
+| state         | T                                 | The current state value                                               | undefined |
+| safeSetState  | Dispatch<SetStateAction<T>>       | Function to update state, but only if component is still mounted     | undefined |
+
+### Behavior
+
+The `useSafeSetState` hook behaves identically to React's built-in `useState` hook with one important difference: the setter function (`safeSetState`) will only update the state if the component is still mounted.
+
+This prevents:
+- Memory leaks from async operations
+- React warnings about setting state on unmounted components
+- Unnecessary state updates that won't affect the UI
+
+The hook internally uses `useGetIsMounted` to check if the component is still mounted before allowing state updates.
+
+### Use Cases
+
+- **Async API calls**: Prevent state updates from completed requests after navigation
+- **Timers and intervals**: Avoid state updates from delayed operations
+- **Event handlers**: Safe state updates in long-running event callbacks
+- **Cleanup-sensitive operations**: Any operation that might complete after component unmount

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR description commits to adding comprehensive documentation, and the changes deliver expanded About section, multiple usage examples, argument/return tables, behavior explanation, and use cases.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Documentation changes transform a minimal one-line description into comprehensive documentation with practical examples covering async operations, fetch patterns, and functional updates as promised.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR delivers comprehensive documentation as described.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
