# PR Annotation: 3076931043

## 📊 PR Metadata

- **PR ID:** 3076931043
- **PR Number:** #65
- **Agent:** OpenAI Codex
- **Task Type:** Test
- **GitHub URL:** https://github.com/vadimpronin/guacamole-lite/pull/65

## 📈 Code Change Statistics

- **Files Changed:** 2
  - Source files: 0
  - Test files: 2
  - Doc files: 0
  - Config files: 0
- **Lines:** +29 / -1 (total churn: 30)
- **File types:** .js:2

---

## 📝 PR Title

```
Add functional tests for websocket query overrides and timezone
```

## 📄 PR Description (Body)

```
## Summary
- add test ensuring query parameters override token settings
- add GuacdClient test to verify timezone instruction
- make prior guacd server test listener run once

## Testing
- `npm test`
```

---

## 📁 Files Changed

test/GuacdClient.test.js|test/WebSocketServer.test.js

---

## 🔧 Code Patches (Full Diffs)

@@ -123,6 +123,18 @@ describe('GuacdClient Tests', () => {
         });
     });
 
+    test('Timezone instruction is sent when provided', (done) => {
+        guacdClient.connectionSettings.timezone = 'Europe/Berlin';
+        mockGuacdServer.once('connect', (connection) => {
+            connection.on('handshake-instruction', (instruction) => {
+                if (instruction[0] === 'timezone') {
+                    expect(instruction).toEqual(['timezone', 'Europe/Berlin']);
+                    done();
+                }
+            });
+        });
+    });
+
     // test('Inactivity Timeout', (done) => {
     //     mockGuacdServer.on('connect', (connection) => {
     //         connection.disableHeartBeats = true;
---FILE---
@@ -89,12 +89,28 @@ describe('WebSocket Server Tests', () => {
             // wsClient.send('select');
         });
 
-        mockGuacdServer.on('connect', (connection) => {
+        mockGuacdServer.once('connect', (connection) => {
             connection.on('handshake-instruction', (instruction) => {
                 expect(instruction).toContain('select');
                 wsClient.close();
                 done();
             });
         });
     });
+
+    test('Query parameters override token settings', (done) => {
+        const token = generateValidToken();
+        let wsClient;
+        mockGuacdServer.once('connect', (connection) => {
+            connection.on('handshake-instruction', (instruction) => {
+                if (instruction[0] === 'size') {
+                    expect(instruction).toEqual(['size', '800', '600', '120']);
+                    wsClient.close();
+                    done();
+                }
+            });
+        });
+
+        wsClient = new WebSocket(`ws://localhost:${wsPort}/?token=${token}&width=800&height=600&dpi=120`);
+    });
 });

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Description accurately matches code changes - adds timezone test, query parameter override test, and changes listener from `on` to `once` as stated.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** All three described changes are present in the code patches with correct implementation matching the summary.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Complete alignment between description and implementation - all three stated changes are verified in the code patches.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
