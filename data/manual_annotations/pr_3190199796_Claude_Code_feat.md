# PR Annotation: 3190199796

## 📊 PR Metadata

- **PR ID:** 3190199796
- **PR Number:** #9
- **Agent:** Claude Code
- **Task Type:** Feature
- **GitHub URL:** https://github.com/yoshiko-pg/difit/pull/9

## 📈 Code Change Statistics

- **Files Changed:** 3
  - Source files: 3
  - Test files: 0
  - Doc files: 0
  - Config files: 0
- **Lines:** +91 / -2 (total churn: 93)
- **File types:** .ts:2|.tsx:1

---

## 📝 PR Title

```
Add comment export feature on process termination
```

## 📄 PR Description (Body)

```
- Added /api/comments endpoint to receive comments from client
- Added /api/comments-output endpoint to retrieve formatted comments
- Implemented automatic comment sending on page unload using sendBeacon
- Added comment output to stdout when CLI process terminates (SIGINT)
- Comments are formatted in same style as 'Copy All Prompt' feature
- Enables seamless integration with Claude Code workflow

🤖 Generated with [Claude Code](https://claude.ai/code)

Co-Authored-By: Claude <noreply@anthropic.com>

```

---

## 📁 Files Changed

src/cli/index.ts|src/client/App.tsx|src/server/server.ts

---

## 🔧 Code Patches (Full Diffs)

@@ -82,7 +82,7 @@ program
         process.exit(1);
       }
 
-      const { url } = await startServer({
+      const { url, port } = await startServer({
         targetCommitish,
         baseCommitish,
         preferredPort: options.port,
@@ -99,8 +99,22 @@ program
         console.log('💡 Use --open to automatically open browser\n');
       }
 
-      process.on('SIGINT', () => {
+      process.on('SIGINT', async () => {
         console.log('\n👋 Shutting down ReviewIt server...');
+
+        // Try to fetch comments before shutting down
+        try {
+          const response = await fetch(`http://localhost:${port}/api/comments-output`);
+          if (response.ok) {
+            const data = await response.text();
+            if (data.trim()) {
+              console.log(data);
+            }
+          }
+        } catch {
+          // Silently ignore fetch errors during shutdown
+        }
+
         process.exit(0);
       });
     } catch (error) {
---FILE---
@@ -50,6 +50,25 @@ function App() {
     void fetchDiffData();
   }, [ignoreWhitespace]);
 
+  // Send comments to server before page unload
+  useEffect(() => {
+    const sendCommentsBeforeUnload = () => {
+      if (comments.length > 0) {
+        // Use sendBeacon for reliable delivery during page unload
+        const data = JSON.stringify({ comments });
+        navigator.sendBeacon('/api/comments', data);
+      }
+    };
+
+    window.addEventListener('beforeunload', sendCommentsBeforeUnload);
+
+    return () => {
+      window.removeEventListener('beforeunload', sendCommentsBeforeUnload);
+      // Also send comments when component unmounts
+      sendCommentsBeforeUnload();
+    };
+  }, [comments]);
+
   // Establish SSE connection for tab close detection
   useEffect(() => {
     const eventSource = new EventSource('/api/heartbeat');
---FILE---
@@ -25,6 +25,7 @@ export async function startServer(options: ServerOptions): Promise<{ port: numbe
   let currentIgnoreWhitespace = options.ignoreWhitespace || false;
 
   app.use(express.json());
+  app.use(express.text()); // For sendBeacon text/plain requests
 
   app.use((_req, res, next) => {
     res.header('Access-Control-Allow-Origin', 'http://localhost:*');
@@ -59,6 +60,60 @@ export async function startServer(options: ServerOptions): Promise<{ port: numbe
     res.json({ ...diffData, ignoreWhitespace });
   });
 
+  // Store comments for final output
+  let finalComments: any[] = [];
+
+  app.post('/api/comments', (req, res) => {
+    try {
+      // Handle both JSON and text/plain content types (sendBeacon sends as text/plain)
+      let comments = [];
+      if (req.headers['content-type']?.includes('application/json')) {
+        comments = req.body.comments || [];
+      } else if (typeof req.body === 'string') {
+        const parsed = JSON.parse(req.body);
+        comments = parsed.comments || [];
+      } else {
+        comments = req.body.comments || [];
+      }
+      finalComments = comments;
+      res.json({ success: true });
+    } catch (error) {
+      console.error('Error parsing comments:', error);
+      res.status(400).json({ error: 'Invalid comment data' });
+    }
+  });
+
+  app.get('/api/comments-output', (_req, res) => {
+    if (finalComments.length > 0) {
+      const output = formatCommentsOutput(finalComments);
+      res.send(output);
+    } else {
+      res.send('');
+    }
+  });
+
+  // Function to format comments for output
+  function formatCommentsOutput(comments: any[]): string {
+    const prompts = comments.map((comment: any) => {
+      return `${comment.file}:${comment.line}\n${comment.body}`;
+    });
+
+    return [
+      '\n📝 Comments from review session:',
+      '='.repeat(50),
+      prompts.join('\n=====\n'),
+      '='.repeat(50),
+      `Total comments: ${comments.length}\n`,
+    ].join('\n');
+  }
+
+  // Function to output comments when server shuts down
+  function outputFinalComments() {
+    if (finalComments.length > 0) {
+      console.log(formatCommentsOutput(finalComments));
+    }
+  }
+
   // SSE endpoint to detect when tab is closed
   app.get('/api/heartbeat', (req, res) => {
     res.writeHead(200, {
@@ -80,6 +135,7 @@ export async function startServer(options: ServerOptions): Promise<{ port: numbe
     req.on('close', () => {
       clearInterval(heartbeatInterval);
       console.log('Client disconnected, shutting down server...');
+      outputFinalComments();
       process.exit(0);
     });
   });

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** New endpoints, sendBeacon comment upload, and CLI shutdown behavior in the code match the described comment export feature and workflow.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Implementation adds server routes, client beacon sending, and formatted stdout output on termination exactly as outlined in the PR description.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotations concur that the functional behavior and integration details in code are fully consistent with the feature description.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
