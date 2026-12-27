# PR Annotation: 3105911276

## 📊 PR Metadata

- **PR ID:** 3105911276
- **PR Number:** #244
- **Agent:** OpenAI Codex
- **Task Type:** Bug Fix
- **GitHub URL:** https://github.com/CitizensFoundation/your-priorities-app/pull/244

## 📈 Code Change Statistics

- **Files Changed:** 5
  - Source files: 5
  - Test files: 0
  - Doc files: 0
  - Config files: 0
- **Lines:** +80 / -9 (total churn: 89)
- **File types:** .ts:5

---

## 📝 PR Title

```
Fix gallery list component
```

## 📄 PR Description (Body)

```
## Summary
- port missing gallery image component
- switch gallery list to use new component
- adjust share logic to use new gallery image
- fix SSN scripts to use strings instead of numbers

## Testing
- `npx tsc -p webApps/client`
- `npx tsc -p server_api/src`


------
https://chatgpt.com/codex/tasks/task_e_683b476ed8ac832ea59bf0ba5fa65c8f
```

---

## 📁 Files Changed

server_api/src/scripts/users/createUserAddDomain.ts|server_api/src/scripts/users/importUsersForDomainsFromXls.ts|server_api/src/scripts/users/updateUserSsnFromEmail.ts|webApps/client/src/yp-post/yp-post-gallery-image.ts|webApps/client/src/yp-post/yp-post-list-gallery-item.ts

---

## 🔧 Code Patches (Full Diffs)

@@ -24,7 +24,7 @@ import models from '../../models/index.cjs';
       email,
       name,
       status: 'active',
-      ssn: ssn ? Number(ssn) : undefined,
+      ssn: ssn || undefined,
       encrypted_password: hashed,
     });
     await domain.addDomainUsers!(user);
---FILE---
@@ -21,7 +21,7 @@ import models from '../../models/index.cjs';
         const fullUserName = String(row.getCell(2).text).trim();
         const userEmail = String(row.getCell(3).text).trim().toLowerCase();
         const userSsn = String(row.getCell(4).text).trim();
-        const userSsnNumber = userSsn ? Number(userSsn) : undefined;
+        const userSsnNumber = userSsn || undefined;
 
         if (!domainName || !fullUserName || !userEmail) {
           throw new Error(`Missing data in row ${i}`);
---FILE---
@@ -12,7 +12,7 @@ import models from '../../models/index.cjs';
       console.error(`User ${email} not found`);
       process.exit(1);
     }
-    const ssn = Number(ssnArg);
+    const ssn = ssnArg;
     user.ssn = ssn;
     await user.save();
     console.log(`Updated SSN for ${email}`);
---FILE---
@@ -0,0 +1,68 @@
+import { html, css } from 'lit';
+import { customElement, property } from 'lit/decorators.js';
+
+import { YpBaseElement } from '../common/yp-base-element.js';
+import '../common/yp-image.js';
+import { YpMediaHelpers } from '../common/YpMediaHelpers.js';
+
+@customElement('yp-post-gallery-image')
+export class YpPostGalleryImage extends YpBaseElement {
+  @property({ type: Object })
+  post!: YpPostData;
+
+  @property({ type: Number, attribute: 'image-width' })
+  imageWidth?: number;
+
+  @property({ type: Number, attribute: 'image-height' })
+  imageHeight?: number;
+
+  @property({ type: String, attribute: 'alt-tag' })
+  altTag?: string;
+
+  @property({ type: String, attribute: 'sizing-mode' })
+  sizingMode = 'cover';
+
+  static override get styles() {
+    return [
+      super.styles,
+      css`
+        yp-image {
+          max-width: 700px;
+          max-height: 700px;
+          object-fit: scale-down;
+        }
+
+        @media (max-width: 800px) {
+          yp-image {
+            max-width: 80vw;
+            max-height: 350px;
+          }
+        }
+      `,
+    ];
+  }
+
+  get postImagePath() {
+    if (this.post) {
+      return YpMediaHelpers.getImageFormatUrl(this.post.PostHeaderImages, 0);
+    } else {
+      return '';
+    }
+  }
+
+  get anyImagePath() {
+    return this.postImagePath;
+  }
+
+  override render() {
+    const style = `--yp-image-width:${this.imageWidth ?? 'auto'}px;--yp-image-height:${this.imageHeight ?? 'auto'}px;`;
+    return html`
+      <yp-image
+        style="${style}"
+        .alt="${this.altTag || this.post?.name || ''}"
+        .title="${this.post?.name || ''}"
+        .sizing="${this.sizingMode}"
+        src="${this.postImagePath}"></yp-image>
+    `;
+  }
+}
---FILE---
@@ -3,12 +3,12 @@ import { customElement, property } from 'lit/decorators.js';
 import { ifDefined } from 'lit/directives/if-defined.js';
 
 import { YpBaseElement } from '../common/yp-base-element.js';
-import './yp-post-cover-media.js';
+import './yp-post-gallery-image.js';
 import './yp-post-actions.js';
 import '../yp-magic-text/yp-magic-text.js';
 import '@material/web/iconbutton/icon-button.js';
 
-import { YpPostCoverMedia } from './yp-post-cover-media.js';
+import { YpPostGalleryImage } from './yp-post-gallery-image.js';
 
 @customElement('yp-post-list-gallery-item')
 export class YpPostListGalleryItem extends YpBaseElement {
@@ -143,11 +143,14 @@ export class YpPostListGalleryItem extends YpBaseElement {
     return html`
       <div class="layout vertical mainContainer">
         <div class="layout vertical center-center">
-          <yp-post-cover-media
+          <yp-post-gallery-image
             class="image"
             .post="${this.post}"
-            sizingMode="cover"
-          ></yp-post-cover-media>
+            .imageWidth="${this.post.public_data?.galleryImageData?.width}"
+            .imageHeight="${this.post.public_data?.galleryImageData?.height}"
+            alt-tag="${this.post.name}"
+            sizing-mode="cover"
+          ></yp-post-gallery-image>
           <div class="layout vertical mainDataContainer">
             <div class="layout horizontal">
               <div class="layout vertical">
@@ -259,7 +262,7 @@ export class YpPostListGalleryItem extends YpBaseElement {
         dialog.open(
           this._fullPostUrl,
           this.post.name,
-          (this.$$('yp-post-cover-media') as YpPostCoverMedia).anyImagePath || '',
+          (this.$$('yp-post-gallery-image') as YpPostGalleryImage).anyImagePath || '',
           this._sharedContent
         );
       }

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** All four summary points are implemented: new gallery image component created, gallery list switched to use it, share logic updated, and SSN scripts changed to use strings.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Code changes match the description - new component ported, gallery list updated, share logic fixed, and SSN conversion removed from scripts.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators confirm all described changes are present in the code patches.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
