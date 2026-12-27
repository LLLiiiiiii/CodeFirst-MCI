# PR Annotation: 3098167943

## 📊 PR Metadata

- **PR ID:** 3098167943
- **PR Number:** #374
- **Agent:** OpenAI Codex
- **Task Type:** Test
- **GitHub URL:** https://github.com/seasonedcc/remix-forms/pull/374

## 📈 Code Change Statistics

- **Files Changed:** 4
  - Source files: 0
  - Test files: 4
  - Doc files: 0
  - Config files: 0
- **Lines:** +105 / -99 (total churn: 204)
- **File types:** .ts:4

---

## 📝 PR Title

```
Split some e2e specs for parallel test runs
```

## 📄 PR Description (Body)

```
## Summary
- split home.spec.ts into separate JS/NoJS specs
- split dates.spec.ts into JS/NoJS specs

## Testing
- `npm run lint-fix`
- `npm run lint`
- `npm run tsc`
- `npm run test`

```

---

## 📁 Files Changed

apps/web/app/routes/examples/dates-with-js.spec.ts|apps/web/app/routes/examples/dates-without-js.spec.ts|apps/web/app/routes/home-with-js.spec.ts|apps/web/app/routes/home-without-js.spec.ts

---

## 🔧 Code Patches (Full Diffs)

@@ -1,4 +1,4 @@
-import { expect, test, testWithoutJS } from 'tests/setup/tests'
+import { expect, test } from 'tests/setup/tests'
 
 const route = '/examples/schemas/dates'
 
@@ -57,51 +57,3 @@ test('With JS enabled', async ({ example }) => {
     default: expect.stringContaining('2022-04-04'),
   })
 })
-
-testWithoutJS('With JS disabled', async ({ example }) => {
-  const { button, page } = example
-  const mandatory = example.field('mandatory')
-  const optional = example.field('optional')
-  const nullable = example.field('nullable')
-  const defaultField = example.field('default')
-
-  await page.goto(route)
-
-  // Server-side validation
-  await defaultField.input.fill('')
-  await button.click()
-  await page.reload()
-
-  // Show field errors and focus on the first field
-  await example.expectError(mandatory, 'Expected date, received null')
-  await example.expectValid(optional)
-  await example.expectValid(nullable)
-  await example.expectError(defaultField, 'Expected date, received null')
-  await example.expectAutoFocus(mandatory)
-
-  // Make first field be valid, focus goes to the second field
-  // Make field be valid, focus goes to the next field
-  await mandatory.input.fill('2022-01-01')
-  await defaultField.input.fill('')
-  await button.click()
-  await page.reload()
-  await example.expectValid(mandatory)
-  await example.expectError(defaultField, 'Expected date, received null')
-  await example.expectAutoFocus(defaultField)
-
-  // Make form be valid
-  await optional.input.fill('2022-02-02')
-  await nullable.input.fill('2022-03-03')
-  await defaultField.input.fill('2022-04-04')
-
-  // Submit form
-  await button.click()
-  await page.reload()
-
-  await example.expectData({
-    mandatory: expect.stringContaining('2022-01-01'),
-    optional: expect.stringContaining('2022-02-02'),
-    nullable: expect.stringContaining('2022-03-03'),
-    default: expect.stringContaining('2022-04-04'),
-  })
-})
---FILE---
@@ -0,0 +1,51 @@
+import { expect, testWithoutJS } from 'tests/setup/tests'
+
+const route = '/examples/schemas/dates'
+
+testWithoutJS('With JS disabled', async ({ example }) => {
+  const { button, page } = example
+  const mandatory = example.field('mandatory')
+  const optional = example.field('optional')
+  const nullable = example.field('nullable')
+  const defaultField = example.field('default')
+
+  await page.goto(route)
+
+  // Server-side validation
+  await defaultField.input.fill('')
+  await button.click()
+  await page.reload()
+
+  // Show field errors and focus on the first field
+  await example.expectError(mandatory, 'Expected date, received null')
+  await example.expectValid(optional)
+  await example.expectValid(nullable)
+  await example.expectError(defaultField, 'Expected date, received null')
+  await example.expectAutoFocus(mandatory)
+
+  // Make first field be valid, focus goes to the second field
+  // Make field be valid, focus goes to the next field
+  await mandatory.input.fill('2022-01-01')
+  await defaultField.input.fill('')
+  await button.click()
+  await page.reload()
+  await example.expectValid(mandatory)
+  await example.expectError(defaultField, 'Expected date, received null')
+  await example.expectAutoFocus(defaultField)
+
+  // Make form be valid
+  await optional.input.fill('2022-02-02')
+  await nullable.input.fill('2022-03-03')
+  await defaultField.input.fill('2022-04-04')
+
+  // Submit form
+  await button.click()
+  await page.reload()
+
+  await example.expectData({
+    mandatory: expect.stringContaining('2022-01-01'),
+    optional: expect.stringContaining('2022-02-02'),
+    nullable: expect.stringContaining('2022-03-03'),
+    default: expect.stringContaining('2022-04-04'),
+  })
+})
---FILE---
@@ -1,4 +1,4 @@
-import { expect, test, testWithoutJS } from 'tests/setup/tests'
+import { expect, test } from 'tests/setup/tests'
 
 const route = '/'
 
@@ -54,52 +54,3 @@ test('With JS enabled', async ({ example }) => {
   await expect(button).toBeDisabled()
   await expect(page).toHaveURL(/\/success\/?$/)
 })
-
-testWithoutJS('With JS disabled', async ({ example }) => {
-  const { firstName, email, button, page } = example
-  const howDidYouFindUs = example.field('howDidYouFindUs')
-
-  await page.goto(route)
-
-  // Server-side validation
-  await button.click()
-  await page.reload()
-
-  // Show field errors and focus on the first field
-  await example.expectError(
-    firstName,
-    'String must contain at least 1 character(s)'
-  )
-
-  await example.expectErrors(
-    email,
-    'String must contain at least 1 character(s)',
-    'Invalid email'
-  )
-
-  await example.expectAutoFocus(firstName)
-  await example.expectNoAutoFocus(email)
-
-  // Make first field be valid, focus goes to the second field
-  await firstName.input.fill('John')
-  await button.click()
-  await page.reload()
-  await example.expectValid(firstName)
-  await example.expectNoAutoFocus(firstName)
-  await example.expectAutoFocus(email)
-
-  // Try another invalid message
-  await email.input.fill('john')
-  await button.click()
-  await page.reload()
-  await example.expectError(email, 'Invalid email')
-
-  // Make form be valid and test selecting an option
-  await email.input.fill('john@doe.com')
-  await howDidYouFindUs.input.selectOption('google')
-
-  // Submit form
-  await button.click()
-  await page.reload()
-  await expect(page).toHaveURL('/success/')
-})
---FILE---
@@ -0,0 +1,52 @@
+import { expect, testWithoutJS } from 'tests/setup/tests'
+
+const route = '/'
+
+testWithoutJS('With JS disabled', async ({ example }) => {
+  const { firstName, email, button, page } = example
+  const howDidYouFindUs = example.field('howDidYouFindUs')
+
+  await page.goto(route)
+
+  // Server-side validation
+  await button.click()
+  await page.reload()
+
+  // Show field errors and focus on the first field
+  await example.expectError(
+    firstName,
+    'String must contain at least 1 character(s)'
+  )
+
+  await example.expectErrors(
+    email,
+    'String must contain at least 1 character(s)',
+    'Invalid email'
+  )
+
+  await example.expectAutoFocus(firstName)
+  await example.expectNoAutoFocus(email)
+
+  // Make first field be valid, focus goes to the second field
+  await firstName.input.fill('John')
+  await button.click()
+  await page.reload()
+  await example.expectValid(firstName)
+  await example.expectNoAutoFocus(firstName)
+  await example.expectAutoFocus(email)
+
+  // Try another invalid message
+  await email.input.fill('john')
+  await button.click()
+  await page.reload()
+  await example.expectError(email, 'Invalid email')
+
+  // Make form be valid and test selecting an option
+  await email.input.fill('john@doe.com')
+  await howDidYouFindUs.input.selectOption('google')
+
+  // Submit form
+  await button.click()
+  await page.reload()
+  await expect(page).toHaveURL('/success/')
+})

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR description accurately states splitting home.spec.ts and dates.spec.ts into separate JS/NoJS specs, which matches the code changes that extract testWithoutJS tests into new files.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Code changes exactly match the PR description - test files are split into JS-enabled and JS-disabled versions for parallel execution.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR message accurately describes the code changes with high confidence.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
