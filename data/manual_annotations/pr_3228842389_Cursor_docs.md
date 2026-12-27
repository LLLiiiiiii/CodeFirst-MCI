# PR Annotation: 3228842389

## 📊 PR Metadata

- **PR ID:** 3228842389
- **PR Number:** #1808
- **Agent:** Cursor
- **Task Type:** Documentation
- **GitHub URL:** https://github.com/imbhargav5/rooks/pull/1808

## 📈 Code Change Statistics

- **Files Changed:** 3
  - Source files: 0
  - Test files: 0
  - Doc files: 3
  - Config files: 0
- **Lines:** +411 / -14 (total churn: 425)
- **File types:** .mdx:3

---

## 📝 PR Title

```
Document hooks with examples for fumadocs
```

## 📄 PR Description (Body)

```
Add comprehensive documentation for `usePromise`, `useOrientation`, and `useNativeMapState` hooks to improve clarity and provide practical examples.
```

---

## 📁 Files Changed

apps/website/content/docs/hooks/useNativeMapState.mdx|apps/website/content/docs/hooks/useOrientation.mdx|apps/website/content/docs/hooks/usePromise.mdx

---

## 🔧 Code Patches (Full Diffs)

@@ -6,14 +6,238 @@ sidebar_label: useNativeMapState
 
 ## About
 
-Manage Map() object state in React
+Hook to manage native JavaScript Map() object state in React with a comprehensive set of map operations.
+<br/>
 
 ## Examples
 
-```tsx
+### Basic usage
+
+```jsx
+import React, { useState } from "react";
+import { useNativeMapState } from "rooks";
+
+export default function App() {
+  const [map, { set, get, has, remove, clear, size }] = useNativeMapState();
+  const [key, setKey] = useState("");
+  const [value, setValue] = useState("");
+
+  const handleAdd = () => {
+    if (key && value) {
+      set(key, value);
+      setKey("");
+      setValue("");
+    }
+  };
+
+  return (
+    <div>
+      <h1>Native Map State</h1>
+      
+      <div>
+        <input 
+          value={key} 
+          onChange={e => setKey(e.target.value)}
+          placeholder="Enter key"
+        />
+        <input 
+          value={value} 
+          onChange={e => setValue(e.target.value)}
+          placeholder="Enter value"
+        />
+        <button onClick={handleAdd}>Add</button>
+        <button onClick={clear}>Clear All</button>
+      </div>
+      
+      <div>
+        <h2>Map Contents ({size()} items)</h2>
+        {Array.from(map.entries()).map(([k, v]) => (
+          <div key={k} style={{ margin: '5px 0' }}>
+            <strong>{k}:</strong> {v}
+            <button onClick={() => remove(k)} style={{ marginLeft: '10px' }}>
+              Remove
+            </button>
+          </div>
+        ))}
+      </div>
+    </div>
+  );
+}
+```
+
+### Individual operations
+
+```jsx
+import React, { useState } from "react";
+import { useNativeMapState } from "rooks";
+
+export default function App() {
+  const initialMap = new Map([
+    ["name", "John"],
+    ["age", "25"],
+    ["city", "New York"]
+  ]);
+  
+  const [map, { set, get, has, remove, clear, size }] = useNativeMapState(initialMap);
+  const [lookupKey, setLookupKey] = useState("");
+  const [result, setResult] = useState("");
+
+  const handleGet = () => {
+    const value = get(lookupKey);
+    setResult(value ? `Value: ${value}` : "Key not found");
+  };
+
+  const handleHas = () => {
+    const exists = has(lookupKey);
+    setResult(exists ? "Key exists" : "Key does not exist");
+  };
+
+  return (
+    <div>
+      <h1>Map Operations</h1>
+      
+      <div>
+        <input 
+          value={lookupKey}
+          onChange={e => setLookupKey(e.target.value)}
+          placeholder="Enter key to lookup"
+        />
+        <button onClick={handleGet}>Get Value</button>
+        <button onClick={handleHas}>Check Exists</button>
+      </div>
+      
+      {result && <div><strong>Result:</strong> {result}</div>}
+      
+      <div>
+        <h2>Current Map (Size: {size()})</h2>
+        {Array.from(map.entries()).map(([k, v]) => (
+          <div key={k}>
+            <strong>{k}:</strong> {v}
+            <button onClick={() => remove(k)}>Remove</button>
+          </div>
+        ))}
+      </div>
+      
+      <div>
+        <button onClick={() => set("timestamp", new Date().toISOString())}>
+          Add Timestamp
+        </button>
+        <button onClick={clear}>Clear All</button>
+      </div>
+    </div>
+  );
+}
+```
+
+### Bulk operations
+
+```jsx
+import React, { useState } from "react";
 import { useNativeMapState } from "rooks";
+
 export default function App() {
-  useNativeMapState();
-  return null;
+  const [map, { 
+    setMultiple, 
+    removeMultiple, 
+    hasSome, 
+    hasEvery, 
+    size 
+  }] = useNativeMapState();
+  
+  const [checkResult, setCheckResult] = useState("");
+
+  const addMultipleUsers = () => {
+    const users = [
+      ["user1", "Alice"],
+      ["user2", "Bob"],
+      ["user3", "Charlie"]
+    ];
+    setMultiple(users);
+  };
+
+  const addMultipleSettings = () => {
+    const settings = [
+      ["theme", "dark"],
+      ["language", "en"],
+      ["notifications", "enabled"]
+    ];
+    setMultiple(settings);
+  };
+
+  const removeUsers = () => {
+    removeMultiple(["user1", "user2", "user3"]);
+  };
+
+  const checkSomeKeys = () => {
+    const keys = ["user1", "theme", "nonexistent"];
+    const result = hasSome(keys);
+    setCheckResult(`Has some of [${keys.join(", ")}]: ${result}`);
+  };
+
+  const checkAllKeys = () => {
+    const keys = ["theme", "language", "notifications"];
+    const result = hasEvery(keys);
+    setCheckResult(`Has all of [${keys.join(", ")}]: ${result}`);
+  };
+
+  return (
+    <div>
+      <h1>Bulk Map Operations</h1>
+      
+      <div>
+        <button onClick={addMultipleUsers}>Add Multiple Users</button>
+        <button onClick={addMultipleSettings}>Add Multiple Settings</button>
+        <button onClick={removeUsers}>Remove All Users</button>
+      </div>
+      
+      <div>
+        <button onClick={checkSomeKeys}>Check Some Keys</button>
+        <button onClick={checkAllKeys}>Check All Settings</button>
+      </div>
+      
+      {checkResult && <div><strong>Check Result:</strong> {checkResult}</div>}
+      
+      <div>
+        <h2>Current Map (Size: {size()})</h2>
+        {Array.from(map.entries()).map(([k, v]) => (
+          <div key={k}>
+            <strong>{k}:</strong> {v}
+          </div>
+        ))}
+      </div>
+    </div>
+  );
 }
 ```
+
+### Arguments
+
+| Argument         | Type          | Description                    | Default value |
+| ---------------- | ------------- | ------------------------------ | ------------- |
+| initialMapState  | Map<K, V>     | Initial map state              | new Map()     |
+
+### Return value
+
+Returns an array with the following items:
+
+| Return value | Type                       | Description                                       |
+| ------------ | -------------------------- | ------------------------------------------------- |
+| map          | ReadonlyMap<K, V>         | Current map state (read-only)                     |
+| controls     | MapControls<K, V>         | Object with methods to manipulate the map        |
+
+### Map Controls
+
+| Method         | Type                           | Description                                  |
+| -------------- | ------------------------------ | -------------------------------------------- |
+| set            | `(key: K, value: V) => void`   | Set a key-value pair                         |
+| get            | `(key: K) => V \| undefined`   | Get value by key                             |
+| has            | `(key: K) => boolean`          | Check if key exists                          |
+| remove         | `(key: K) => void`             | Remove a key-value pair                      |
+| clear          | `() => void`                   | Clear all entries                            |
+| size           | `() => number`                 | Get number of entries                        |
+| setMultiple    | `(entries: [K, V][]) => void`  | Set multiple key-value pairs                 |
+| removeMultiple | `(keys: K[]) => void`          | Remove multiple keys                         |
+| hasSome        | `(keys: K[]) => boolean`       | Check if at least one key exists            |
+| hasEvery       | `(keys: K[]) => boolean`       | Check if all keys exist                      |
+
+---
---FILE---
@@ -6,14 +6,67 @@ sidebar_label: useOrientation
 
 ## About
 
-orientation hook for react
+Hook to detect and track device orientation changes in React applications.
+<br/>
 
 ## Examples
 
-```tsx
-import {useOrientation} from "rooks"
+```jsx
+import React from "react";
+import { useOrientation } from "rooks";
+
 export default function App() {
-  useOrientation();
-  return null
+  const orientation = useOrientation();
+
+  if (!orientation) {
+    return <div>Orientation API not supported</div>;
+  }
+
+  return (
+    <div>
+      <h1>Device Orientation</h1>
+      <div>
+        <strong>Angle:</strong> {orientation.angle}°
+      </div>
+      <div>
+        <strong>Type:</strong> {orientation.type}
+      </div>
+      
+      <div style={{ marginTop: '20px' }}>
+        <p>Try rotating your device to see the orientation change!</p>
+        
+        {orientation.type.includes('portrait') && (
+          <div style={{ color: 'blue' }}>
+            📱 Portrait mode detected
+          </div>
+        )}
+        
+        {orientation.type.includes('landscape') && (
+          <div style={{ color: 'green' }}>
+            🔄 Landscape mode detected
+          </div>
+        )}
+      </div>
+    </div>
+  );
 }
 ```
+
+### Arguments
+
+This hook takes no arguments.
+
+### Return value
+
+| Return value | Type                        | Description                                                                                   |
+| ------------ | --------------------------- | --------------------------------------------------------------------------------------------- |
+| orientation  | ScreenOrientation \| null   | Current orientation object with `angle` and `type` properties, or null if not supported     |
+
+### ScreenOrientation Properties
+
+| Property | Type   | Description                                                                                        |
+| -------- | ------ | -------------------------------------------------------------------------------------------------- |
+| angle    | number | The orientation angle in degrees (0, 90, 180, or 270)                                             |
+| type     | string | The orientation type (e.g., "portrait-primary", "landscape-primary", "portrait-secondary", etc.) |
+
+---
---FILE---
@@ -6,14 +6,134 @@ sidebar_label: usePromise
 
 ## About
 
-Promise management hook for react
+Promise management hook for React that handles async operations with automatic loading, error, and data states.
+<br/>
 
 ## Examples
 
-```tsx
-import {usePromise} from "rooks"
+### Basic usage
+
+```jsx
+import React from "react";
+import { usePromise } from "rooks";
+
+function fetchUserData() {
+  return fetch('/api/user').then(res => res.json());
+}
+
 export default function App() {
-  usePromise();
-  return null
+  const { data, loading, error } = usePromise(fetchUserData);
+
+  if (loading) return <div>Loading...</div>;
+  if (error) return <div>Error: {error.message}</div>;
+  
+  return (
+    <div>
+      <h1>User Profile</h1>
+      {data && <p>Welcome, {data.name}!</p>}
+    </div>
+  );
 }
 ```
+
+### With dependencies
+
+```jsx
+import React, { useState } from "react";
+import { usePromise } from "rooks";
+
+function fetchUserPosts(userId) {
+  return fetch(`/api/users/${userId}/posts`).then(res => res.json());
+}
+
+export default function App() {
+  const [userId, setUserId] = useState(1);
+  
+  const { data: posts, loading, error } = usePromise(
+    () => fetchUserPosts(userId),
+    [userId] // Re-fetch when userId changes
+  );
+
+  return (
+    <div>
+      <button onClick={() => setUserId(userId + 1)}>
+        Load User {userId + 1} Posts
+      </button>
+      
+      {loading && <div>Loading posts...</div>}
+      {error && <div>Error: {error.message}</div>}
+      
+      {posts && (
+        <ul>
+          {posts.map(post => (
+            <li key={post.id}>{post.title}</li>
+          ))}
+        </ul>
+      )}
+    </div>
+  );
+}
+```
+
+### Error handling
+
+```jsx
+import React, { useState } from "react";
+import { usePromise } from "rooks";
+
+function fetchData(shouldFail = false) {
+  return new Promise((resolve, reject) => {
+    setTimeout(() => {
+      if (shouldFail) {
+        reject(new Error("Network request failed"));
+      } else {
+        resolve({ message: "Data loaded successfully!" });
+      }
+    }, 1000);
+  });
+}
+
+export default function App() {
+  const [shouldFail, setShouldFail] = useState(false);
+  
+  const { data, loading, error } = usePromise(
+    () => fetchData(shouldFail),
+    [shouldFail]
+  );
+
+  return (
+    <div>
+      <button onClick={() => setShouldFail(!shouldFail)}>
+        Toggle Error: {shouldFail ? "Will Fail" : "Will Succeed"}
+      </button>
+      
+      {loading && <div>Loading...</div>}
+      {error && (
+        <div style={{ color: "red" }}>
+          Error occurred: {error.message}
+        </div>
+      )}
+      {data && (
+        <div style={{ color: "green" }}>
+          {data.message}
+        </div>
+      )}
+    </div>
+  );
+}
+```
+
+### Arguments
+
+| Argument      | Type           | Description                                    | Default value |
+| ------------- | -------------- | ---------------------------------------------- | ------------- |
+| asyncFunction | function       | Async function that returns a Promise         | -             |
+| deps          | array          | Dependency array for re-running the promise   | []            |
+
+### Return value
+
+| Return value | Type   | Description                                                                                        |
+| ------------ | ------ | -------------------------------------------------------------------------------------------------- |
+| state        | Object | Object containing `{data: T \| null, loading: boolean, error: Error \| null}`                     |
+
+---

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR description accurately states comprehensive documentation with examples was added for the three hooks, and code changes add extensive examples, argument tables, return value documentation, and method descriptions to all three MDX files.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Description matches implementation: all three hooks (usePromise, useOrientation, useNativeMapState) received comprehensive documentation with multiple practical examples, parameter tables, return value specifications, and detailed method documentation.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR description accurately reflects the comprehensive documentation additions with practical examples, tables, and detailed specifications for all three hooks.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
