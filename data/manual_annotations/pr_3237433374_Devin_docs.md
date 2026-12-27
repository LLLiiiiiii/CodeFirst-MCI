# PR Annotation: 3237433374

## 📊 PR Metadata

- **PR ID:** 3237433374
- **PR Number:** #2461
- **Agent:** Devin
- **Task Type:** Documentation
- **GitHub URL:** https://github.com/onlook-dev/onlook/pull/2461

## 📈 Code Change Statistics

- **Files Changed:** 4
  - Source files: 3
  - Test files: 0
  - Doc files: 1
  - Config files: 0
- **Lines:** +11 / -11 (total churn: 22)
- **File types:** .tsx:2|.lockb:1|.mdx:1

---

## 📝 PR Title

```
Update email addresses from hello@onlook.dev to contact@onlook.com
```

## 📄 PR Description (Body)

```
_PR description is being written. Please check back in a minute._ 

Devin Session: https://app.devin.ai/sessions/2f15fbc4a5854510864607852fd9c7d0
<!-- ELLIPSIS_HIDDEN -->


----

> [!IMPORTANT]
> Update email addresses from `hello@onlook.dev` to `contact@onlook.com` in multiple files.
> 
>   - **Email Update**:
>     - Updated email from `hello@onlook.dev` to `contact@onlook.com` in `privacy-policy/page.tsx`, `terms-of-service/page.tsx`, and `contributing.mdx`.
> 
> <sup>This description was created by </sup>[<img alt="Ellipsis" src="https://img.shields.io/badge/Ellipsis-blue?color=175173">](https://www.ellipsis.dev?ref=onlook-dev%2Fonlook&utm_source=github&utm_medium=referral)<sup> for 02a9fcb66a01e78020a4922f187ac480e6f729c5. You can [customize](https://app.ellipsis.dev/onlook-dev/settings/summaries) this summary. It will automatically update as commits are pushed.</sup>


<!-- ELLIPSIS_HIDDEN -->
```

---

## 📁 Files Changed

apps/web/client/src/app/privacy-policy/page.tsx|apps/web/client/src/app/terms-of-service/page.tsx|bun.lockb|docs/content/docs/developer/contributing.mdx

---

## 🔧 Code Patches (Full Diffs)

@@ -12,7 +12,7 @@ export default function PrivacyPage() {
 
                     <div className="prose prose-invert max-w-none">
                         <p className="text-foreground-secondary mb-8">
-                            If you have any questions, please write to us at [email protected]
+                            If you have any questions, please write to us at contact@onlook.com
                         </p>
 
                         <h2 className="text-2xl font-light text-foreground-primary mt-12 mb-6">Introduction</h2>
@@ -190,13 +190,13 @@ export default function PrivacyPage() {
 
                         <h2 className="text-2xl font-light text-foreground-primary mt-12 mb-6">Personal Data of Children</h2>
                         <p className="text-foreground-secondary mb-6">
-                            As noted in the Terms of Use, we do not knowingly collect or solicit Personal Data from children under 13 years of age; if you are a child under the age of 13, please do not attempt to register for or otherwise use the Services or send us any Personal Data. If we learn we have collected Personal Data from a child under 13 years of age, we will delete that information as quickly as possible. If you believe that a child under 13 years of age may have provided Personal Data to us, please contact us at [email protected].
+                            As noted in the Terms of Use, we do not knowingly collect or solicit Personal Data from children under 13 years of age; if you are a child under the age of 13, please do not attempt to register for or otherwise use the Services or send us any Personal Data. If we learn we have collected Personal Data from a child under 13 years of age, we will delete that information as quickly as possible. If you believe that a child under 13 years of age may have provided Personal Data to us, please contact us at contact@onlook.com.
                         </p>
 
                         <h2 className="text-2xl font-light text-foreground-primary mt-12 mb-6">Other State Law Privacy Rights</h2>
                         <h3 className="text-xl font-light text-foreground-primary mt-8 mb-4">California Resident Rights</h3>
                         <p className="text-foreground-secondary mb-6">
-                            Under California Civil Code Sections 1798.83-1798.84, California residents are entitled to contact us to prevent disclosure of Personal Data to third parties for such third parties' direct marketing purposes; in order to submit such a request, please contact us at [email protected].
+                            Under California Civil Code Sections 1798.83-1798.84, California residents are entitled to contact us to prevent disclosure of Personal Data to third parties for such third parties' direct marketing purposes; in order to submit such a request, please contact us at contact@onlook.com.
                         </p>
 
                         <h3 className="text-xl font-light text-foreground-primary mt-8 mb-4">Nevada Resident Rights</h3>
@@ -217,4 +217,4 @@ export default function PrivacyPage() {
             </main>
         </WebsiteLayout>
     );
-} 
\ No newline at end of file
+}  
\ No newline at end of file
---FILE---
@@ -12,7 +12,7 @@ export default function TermsPage() {
 
                     <div className="prose prose-invert max-w-none">
                         <p className="text-foreground-secondary mb-8">
-                            If you have any questions, please write to us at [email protected]
+                            If you have any questions, please write to us at contact@onlook.com
                         </p>
 
                         <h2 className="text-2xl font-light text-foreground-primary mt-12 mb-6">Introduction</h2>
@@ -56,7 +56,7 @@ export default function TermsPage() {
 
                         <h2 className="text-2xl font-light text-foreground-primary mt-12 mb-6">6. Communications</h2>
                         <p className="text-foreground-secondary mb-6">
-                            You agree that Onlook may send you emails concerning our products and services, as well as those of third parties. You may opt out of promotional emails by responding to the promotional email itself or emailing us at [email protected].
+                            You agree that Onlook may send you emails concerning our products and services, as well as those of third parties. You may opt out of promotional emails by responding to the promotional email itself or emailing us at contact@onlook.com.
                         </p>
 
                         <h2 className="text-2xl font-light text-foreground-primary mt-12 mb-6">7. Suspension; Termination</h2>
@@ -93,4 +93,4 @@ export default function TermsPage() {
             </main>
         </WebsiteLayout>
     );
-} 
\ No newline at end of file
+}  
\ No newline at end of file
---FILE---
@@ -210,11 +210,11 @@ export default function PrivacyPage() {
                         </p>
                         <ul className="text-foreground-secondary mb-6 list-disc pl-6">
                             <li>https://onlook.dev/</li>
-                            <li>contact@onlook.dev</li>
+                            <li>contact@onlook.com</li>
                         </ul>
                     </div>
                 </div>
             </main>
         </WebsiteLayout>
     );
-}  
\ No newline at end of file
+}    
\ No newline at end of file
---FILE---
@@ -8,7 +8,7 @@ description: How to contribute to the Onlook project
 We welcome contributions to Onlook! This guide will help you get started with contributing to the project.
 
 When contributing to this repository, please first discuss the change you wish to make via [issues](https://github.com/onlook-dev/onlook/issues),
-[Discord](https://discord.gg/hERDfFZCsH), [email](mailto:contact@onlook.dev), or any other method with the owners of this repository before making a change. 
+[Discord](https://discord.gg/hERDfFZCsH), [email](mailto:contact@onlook.com), or any other method with the owners of this repository before making a change. 
 
 Please note we have a [code of conduct](https://github.com/onlook-dev/onlook/blob/main/CODE_OF_CONDUCT.md), please follow it in all your interactions with the project.
 
@@ -62,4 +62,4 @@ We use [TypeScript](https://www.typescriptlang.org/) for type safety.
 To check types of the web client, run:
 ```bash
 cd apps/web/client && bun run typecheck
-```
\ No newline at end of file
+```

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR description states updating from hello@onlook.dev, but actual patches show updates from both [email protected] and contact@onlook.dev to contact@onlook.com, indicating incomplete description of source addresses.

---

### Annotator 2

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** The PR title mentions hello@onlook.dev as the source, but code changes update multiple different email addresses ([email protected] and contact@onlook.dev) to contact@onlook.com, showing the description doesn't fully capture all changes made.

---

### Consensus (after discussion)

**Consensus Label:** partial

**Consensus Notes:** Both annotators agree the PR is partially aligned - the overall intent to update email addresses to contact@onlook.com is correct, but the description inaccurately states only hello@onlook.dev as the source when the code actually updates [email protected] and contact@onlook.dev as well.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
