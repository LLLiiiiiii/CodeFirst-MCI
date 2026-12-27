# PR Annotation: 3191888907

## 📊 PR Metadata

- **PR ID:** 3191888907
- **PR Number:** #520
- **Agent:** Devin
- **Task Type:** Documentation
- **GitHub URL:** https://github.com/antiwork/gumroad/pull/520

## 📈 Code Change Statistics

- **Files Changed:** 2
  - Source files: 2
  - Test files: 0
  - Doc files: 0
  - Config files: 0
- **Lines:** +2 / -2 (total churn: 4)
- **File types:** .erb:2

---

## 📝 PR Title

```
Update earnings language in help articles to clarify net earnings requirement
```

## 📄 PR Description (Body)

```

# Update earnings language in help articles to clarify net earnings requirement

## Summary
Updated the earnings threshold language in two help articles to clarify that the $100 requirement is based on "net total earnings (after fees)" rather than just "total earnings". This change provides more accurate information to users about when they can send emails through Gumroad's platform.

**Files Changed:**
- Article 169: "How to send an update" 
- Article 131: "Using workflows to send automated updates"

Both articles had the same text updated from:
> "You cannot send emails until you have $100 in total earnings and received a payout."

To:
> "You cannot send emails until you have $100 in net total earnings (after fees) and received a payout."

## Review & Testing Checklist for Human
- [ ] **Verify policy accuracy**: Confirm that "net total earnings (after fees)" correctly reflects the actual business policy for email sending thresholds
- [ ] **Check for completeness**: Search for other help articles or locations in the codebase that may have similar language requiring updates
- [ ] **Review clarity**: Ensure the updated language is clear and understandable to users without being confusing

---

### Diagram
```mermaid
%%{ init : { "theme" : "default" }}%%
graph TD
    A["app/views/help_center/articles/contents/"]
    B["_169-how-to-send-an-update.html.erb"]:::major-edit
    C["_131-using-workflows-to-send-automated-updates.html.erb"]:::major-edit
    D["Other help articles<br/>(not modified)"]:::context
    
    A --> B
    A --> C
    A --> D
    
    subgraph Legend
        L1["Major Edit"]:::major-edit
        L2["Minor Edit"]:::minor-edit  
        L3["Context/No Edit"]:::context
    end
    
    classDef major-edit fill:#90EE90
    classDef minor-edit fill:#87CEEB
    classDef context fill:#F5F5F5
```

### Notes
- This change was requested via Slack from the #gumroad- channel
- The update ensures users have accurate information about earnings thresholds for email functionality
- Link to Devin run: https://app.devin.ai/sessions/b529bb5e843c4d618f75ac9682873dee
- Requested by: kaushikvatsal@gmail.com

```

---

## 📁 Files Changed

app/views/help_center/articles/contents/_131-using-workflows-to-send-automated-updates.html.erb|app/views/help_center/articles/contents/_169-how-to-send-an-update.html.erb

---

## 🔧 Code Patches (Full Diffs)

@@ -22,7 +22,7 @@
       <li>Sending monthly marketing tips to your affiliates</li>
     </ul>
     <div class="bg-red-100 text-red-700 p-4 rounded my-4">
-      <p><b>Note</b>: You cannot send emails until you have $100 in total earnings and received a payout. This limitation is in place to prevent spam and protect Gumroad's email reputation.</p>
+      <p><b>Note</b>: You cannot send emails until you have $100 in net total earnings (after fees) and received a payout. This limitation is in place to prevent spam and protect Gumroad's email reputation.</p>
     </div>
     <h3 id="Create-a-workflow-HRsUU">Create a workflow</h3>
     <div class="callout-yellow">
---FILE---
@@ -17,7 +17,7 @@
       <li><a href="#Subscriber-information-NrcBY" target="_self">Subscriber information</a></li>
     </ul>
     <div class="callout-red">
-      <p><b>Note</b>: You cannot send emails until you have $100 in total earnings and received a payout. This limitation is in place to prevent spam and protect Gumroad's email reputation. </p>
+      <p><b>Note</b>: You cannot send emails until you have $100 in net total earnings (after fees) and received a payout. This limitation is in place to prevent spam and protect Gumroad's email reputation. </p>
     </div>
     <p>To create an email:</p>
     <ol>

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The title and detailed description accurately describe updating two help articles to clarify net earnings requirement, matching the code changes exactly.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR message precisely describes the documentation update from "total earnings" to "net total earnings (after fees)" in both specified files, with clear before/after examples.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR message perfectly matches the code changes, providing clear context about what was updated and why.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
