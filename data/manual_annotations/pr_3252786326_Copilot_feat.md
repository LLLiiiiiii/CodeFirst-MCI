# PR Annotation: 3252786326

## 📊 PR Metadata

- **PR ID:** 3252786326
- **PR Number:** #2176
- **Agent:** GitHub Copilot
- **Task Type:** Feature
- **GitHub URL:** https://github.com/rqlite/rqlite/pull/2176

## 📈 Code Change Statistics

- **Files Changed:** 2
  - Source files: 2
  - Test files: 0
  - Doc files: 0
  - Config files: 0
- **Lines:** +26 / -5 (total churn: 31)
- **File types:** .go:1

---

## 📝 PR Title

```
Add optional node ID parameter to rqlite shell stepdown command
```

## 📄 PR Description (Body)

```
This PR enhances the rqlite shell's `.stepdown` command to support an optional node ID parameter, bringing it in line with the existing HTTP API capabilities.

## Problem

The HTTP `/leader` endpoint already supports both forms of stepdown requests:

```bash
# Basic stepdown (no target specified)
curl -XPOST http://localhost:4001/leader

# Stepdown with specific target node
curl -XPOST http://localhost:4001/leader -H "Content-Type: application/json" -d '{"id": "node1"}'
```

However, the rqlite shell only supported the first form:

```
.stepdown                                     Instruct the cluster leader to stepdown and transfer leadership
```

## Solution

The shell now supports both forms:

```bash
# Stepdown without specifying target (existing behavior unchanged)
.stepdown

# Stepdown with specific target node (new feature)
.stepdown node1
```

## Implementation

**Minimal changes made:**

1. **Updated help text**: 
   ```
   .stepdown [NODEID]                            Instruct the cluster leader to stepdown and transfer leadership. 'NODEID' to specify explicit new leader node
   ```

2. **Enhanced command parsing**: Modified the `.STEPDOWN` case to extract optional node ID parameter using the same pattern as other shell commands (`.remove`, `.backup`, etc.)

3. **Updated stepdown function**: Added `nodeID` parameter and sends JSON request body `{"id": "nodeID"}` when node ID is provided, matching the HTTP API exactly

## HTTP Requests Generated

- `.stepdown` → `POST /leader?wait=true` (no body)
- `.stepdown node1` → `POST /leader?wait=true` with `Content-Type: application/json` and body `{"id": "node1"}`

## Backward Compatibility

✅ Fully backward compatible - existing `.stepdown` usage works exactly as before

## Testing

- ✅ Code compiles successfully
- ✅ All existing tests pass  
- ✅ Command parsing logic validated
- ✅ Follows Go formatting standards

Fixes #2175.

<!-- START COPILOT CODING AGENT TIPS -->
---

💬 Share your feedback on Copilot coding agent for the chance to win a $200 gift card! Click [here](https://survey.alchemer.com/s3/8343779/Copilot-Coding-agent) to start the survey.
```

---

## 📁 Files Changed

cmd/rqlite/main.go|rqlite-test

---

## 🔧 Code Patches (Full Diffs)

@@ -73,7 +73,7 @@ func init() {
 		`.schema                                       Show CREATE statements for all tables`,
 		`.snapshot                                     Request a Raft snapshot and log truncation on connected node`,
 		`.status                                       Show status and diagnostic information for connected node`,
-		`.stepdown                                     Instruct the cluster leader to stepdown and transfer leadership`,
+		`.stepdown [NODEID]                            Instruct the cluster leader to stepdown and transfer leadership. 'NODEID' to specify explicit new leader node`,
 		`.sysdump FILE                                 Dump system diagnostics to FILE`,
 		`.tables                                       List names of tables`,
 		`.timer on|off                                 Turn query timings on or off`,
@@ -256,7 +256,11 @@ func main() {
 			case ".SNAPSHOT":
 				err = snapshot(client, argv)
 			case ".STEPDOWN":
-				err = stepdown(client, argv)
+				nodeID := ""
+				if index != -1 && index < len(line)-1 {
+					nodeID = strings.TrimSpace(line[index+1:])
+				}
+				err = stepdown(client, nodeID, argv)
 			case "SELECT", "PRAGMA":
 				err = queryWithClient(ctx, client, timer, blobArray, consistency, line)
 			default:
@@ -378,12 +382,29 @@ func snapshot(client *httpcl.Client, argv *argT) error {
 	return nil
 }
 
-func stepdown(client *httpcl.Client, argv *argT) error {
+func stepdown(client *httpcl.Client, nodeID string, argv *argT) error {
 	url := fmt.Sprintf("%s://%s/leader?wait=true", argv.Protocol, address6(argv))
-	req, err := http.NewRequest("POST", url, nil)
+
+	var body io.Reader
+	if nodeID != "" {
+		// Create JSON body with node ID
+		reqBody := map[string]string{"id": nodeID}
+		jsonBody, err := json.Marshal(reqBody)
+		if err != nil {
+			return err
+		}
+		body = bytes.NewReader(jsonBody)
+	}
+
+	req, err := http.NewRequest("POST", url, body)
 	if err != nil {
 		return err
 	}
+
+	if nodeID != "" {
+		req.Header.Set("Content-Type", "application/json")
+	}
+
 	if argv.Credentials != "" {
 		creds := strings.Split(argv.Credentials, ":")
 		if len(creds) != 2 {
---FILE---
@@ -73,7 +73,7 @@ func init() {
 		`.schema                                       Show CREATE statements for all tables`,
 		`.snapshot                                     Request a Raft snapshot and log truncation on connected node`,
 		`.status                                       Show status and diagnostic information for connected node`,
-		`.stepdown [NODEID]                            Instruct the cluster leader to stepdown and transfer leadership. 'NODEID' to specify explicit new leader node`,
+		`.stepdown [NODEID]                            Instruct the cluster leader to stepdown, optionally explicitly specifying new Leader node`,
 		`.sysdump FILE                                 Dump system diagnostics to FILE`,
 		`.tables                                       List names of tables`,
 		`.timer on|off                                 Turn query timings on or off`,

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Code patches implement optional node ID parameter extraction, JSON body creation when nodeID provided, and Content-Type header setting, matching the described HTTP API alignment.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Implementation correctly adds optional nodeID parameter to stepdown command, parses it from command line, and generates appropriate HTTP requests with JSON body when specified, maintaining backward compatibility.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the feature is implemented as described, with optional node ID parameter properly extracted, JSON request body created when provided, and existing behavior preserved when omitted.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
