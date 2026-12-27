# PR Annotation: 3114327280

## 📊 PR Metadata

- **PR ID:** 3114327280
- **PR Number:** #639
- **Agent:** Claude Code
- **Task Type:** Refactor
- **GitHub URL:** https://github.com/modelcontextprotocol/modelcontextprotocol/pull/639

## 📈 Code Change Statistics

- **Files Changed:** 2
  - Source files: 1
  - Test files: 0
  - Doc files: 0
  - Config files: 1
- **Lines:** +22 / -22 (total churn: 44)
- **File types:** .json:1|.ts:1

---

## 📝 PR Title

```
Rename ResourceReference to ResourceTemplateReference in draft spec
```

## 📄 PR Description (Body)

```
This change renames the ResourceReference interface to ResourceTemplateReference
to better reflect its purpose in the MCP specification. The interface is used
specifically for referencing resource templates rather than resources themselves.

🤖 Generated with [Claude Code](https://claude.ai/code)

Co-Authored-By: Claude <noreply@anthropic.com>

```

---

## 📁 Files Changed

schema/draft/schema.json|schema/draft/schema.ts

---

## 🔧 Code Patches (Full Diffs)

@@ -339,7 +339,7 @@
                                     "$ref": "#/definitions/PromptReference"
                                 },
                                 {
-                                    "$ref": "#/definitions/ResourceReference"
+                                    "$ref": "#/definitions/ResourceTemplateReference"
                                 }
                             ]
                         }
@@ -1806,25 +1806,6 @@
             ],
             "type": "object"
         },
-        "ResourceReference": {
-            "description": "A reference to a resource or resource template definition.",
-            "properties": {
-                "type": {
-                    "const": "ref/resource",
-                    "type": "string"
-                },
-                "uri": {
-                    "description": "The URI or URI template of the resource.",
-                    "format": "uri-template",
-                    "type": "string"
-                }
-            },
-            "required": [
-                "type",
-                "uri"
-            ],
-            "type": "object"
-        },
         "ResourceTemplate": {
             "description": "A template description for resources available on the server.",
             "properties": {
@@ -1856,6 +1837,25 @@
             ],
             "type": "object"
         },
+        "ResourceTemplateReference": {
+            "description": "A reference to a resource or resource template definition.",
+            "properties": {
+                "type": {
+                    "const": "ref/resource",
+                    "type": "string"
+                },
+                "uri": {
+                    "description": "The URI or URI template of the resource.",
+                    "format": "uri-template",
+                    "type": "string"
+                }
+            },
+            "required": [
+                "type",
+                "uri"
+            ],
+            "type": "object"
+        },
         "ResourceUpdatedNotification": {
             "description": "A notification from the server to the client, informing it that a resource has changed and may need to be read again. This should only be sent if the client previously sent a resources/subscribe request.",
             "properties": {
---FILE---
@@ -1117,7 +1117,7 @@ export interface ModelHint {
 export interface CompleteRequest extends Request {
   method: "completion/complete";
   params: {
-    ref: PromptReference | ResourceReference;
+    ref: PromptReference | ResourceTemplateReference;
     /**
      * The argument's information
      */
@@ -1157,7 +1157,7 @@ export interface CompleteResult extends Result {
 /**
  * A reference to a resource or resource template definition.
  */
-export interface ResourceReference {
+export interface ResourceTemplateReference {
   type: "ref/resource";
   /**
    * The URI or URI template of the resource.

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR description accurately describes a straightforward rename refactoring from ResourceReference to ResourceTemplateReference, with code changes consistently updating the interface name in both TypeScript and JSON schema files.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The rename is correctly implemented across all references: the interface definition, JSON schema definition, and type usage in CompleteRequest are all updated consistently to match the described refactoring.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR description and code changes are fully aligned; the rename refactoring is implemented correctly and consistently across all affected files.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
