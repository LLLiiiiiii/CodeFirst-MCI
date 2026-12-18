# PR Annotation: 3204788124

## 📊 PR Metadata

- **PR ID:** 3204788124
- **PR Number:** #441
- **Agent:** Devin
- **Task Type:** Feature
- **GitHub URL:** https://github.com/antiwork/flexile/pull/441

## 📈 Code Change Statistics

- **Files Changed:** 1
  - Source files: 1
  - Test files: 0
  - Doc files: 0
  - Config files: 0
- **Lines:** +8 / -1 (total churn: 9)
- **File types:** .tsx:1

---

## 📝 PR Title

```
Remove mailto: prefix from contractor invite email input
```

## 📄 PR Description (Body)

```

# Remove mailto: prefix from contractor invite email input

## Summary
Implements a quality of life improvement for the contractor invite form by automatically removing "mailto:" prefixes from email addresses when users copy-paste them into the email input field.

**Changes made:**
- Added `removeMailtoPrefix` utility function that strips "mailto:" prefix (case-insensitive) using regex `/^mailto:/iu`
- Modified email input field's `onChange` handler to preprocess input values before form validation
- Follows existing input preprocessing patterns used in the codebase (similar to `formatTaxId` and `formatPhoneNumber`)

## Review & Testing Checklist for Human
**⚠️ Important: I was unable to test this locally due to development server issues, so manual testing is critical**

- [ ] **Test mailto: prefix removal**: Copy-paste email addresses with "mailto:" prefixes (try `mailto:test@example.com`, `MAILTO:test@example.com`, `Mailto:test@example.com`) and verify the prefix is automatically stripped
- [ ] **Test normal email input**: Verify that regular email typing/pasting without mailto: prefix still works correctly
- [ ] **Test form validation**: Ensure email validation still works properly after preprocessing (test invalid emails, empty inputs, etc.)
- [ ] **Test end-to-end contractor invite flow**: Complete a full contractor invitation to ensure the preprocessing doesn't break form submission or backend processing
- [ ] **Test edge cases**: Try pasting emails with multiple mailto: prefixes, emails that contain "mailto:" in the middle, etc.

---

### Diagram
```mermaid
%%{ init : { "theme" : "default" }}%%
graph TB
    subgraph "Contractor Invite Form"
        EmailInput["Email Input Field<br/>frontend/app/people/page.tsx:171-178"]:::major-edit
        RemoveFunction["removeMailtoPrefix()<br/>frontend/app/people/page.tsx:42"]:::major-edit
        FormValidation["Zod Email Schema<br/>frontend/app/people/page.tsx:32"]:::context
    end
    
    subgraph "User Actions"
        UserPaste["User Pastes<br/>mailto:email@example.com"]:::context
        UserType["User Types<br/>email@example.com"]:::context
    end
    
    UserPaste --> EmailInput
    UserType --> EmailInput
    EmailInput --> RemoveFunction
    RemoveFunction --> FormValidation
    FormValidation --> BackendSubmission["Backend Submission<br/>trpc.contractors.create"]:::context
    
    subgraph Legend
        L1[Major Edit]:::major-edit
        L2[Minor Edit]:::minor-edit
        L3[Context/No Edit]:::context
    end
    
    classDef major-edit fill:#90EE90
    classDef minor-edit fill:#87CEEB
    classDef context fill:#FFFFFF
```

### Notes
- Implementation follows established patterns in the codebase (see `formatTaxId` and `formatPhoneNumber` in administrator settings)
- The regex uses both `i` (case-insensitive) and `u` (unicode) flags to comply with ESLint rules
- Only strips "mailto:" from the beginning of the string, not from the middle
- **Critical**: This change was not tested locally due to development environment issues

**Link to Devin session**: https://app.devin.ai/sessions/84e71509b72e4788a3e17399457eb45a  
**Requested by**: sahil.lavingia@gmail.com

```

---

## 📁 Files Changed

frontend/app/people/page.tsx

---

## 🔧 Code Patches (Full Diffs)

@@ -39,6 +39,8 @@ const schema = z.object({
   contractSignedElsewhere: z.boolean().default(false),
 });
 
+const removeMailtoPrefix = (email: string) => email.replace(/^mailto:/iu, "");
+
 export default function PeoplePage() {
   const company = useCurrentCompany();
   const router = useRouter();
@@ -166,7 +168,12 @@ export default function PeoplePage() {
                   <FormItem>
                     <FormLabel>Email</FormLabel>
                     <FormControl>
-                      <Input {...field} type="email" placeholder="Contractor's email" />
+                      <Input
+                        {...field}
+                        type="email"
+                        placeholder="Contractor's email"
+                        onChange={(e) => field.onChange(removeMailtoPrefix(e.target.value))}
+                      />
                     </FormControl>
                     <FormMessage />
                   </FormItem>

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR description accurately describes the implementation of removeMailtoPrefix function and its integration into the email input onChange handler, matching the code changes exactly.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The code implementation matches the PR description perfectly - the utility function is added with the correct regex pattern, and the onChange handler modification is implemented as described.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR is fully aligned - the description accurately captures the code changes, including the function implementation, regex pattern, and integration point.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
