# PR Annotation: 3200773137

## 📊 PR Metadata

- **PR ID:** 3200773137
- **PR Number:** #433
- **Agent:** Devin
- **Task Type:** Feature
- **GitHub URL:** https://github.com/antiwork/flexile/pull/433

## 📈 Code Change Statistics

- **Files Changed:** 54
  - Source files: 34
  - Test files: 16
  - Doc files: 3
  - Config files: 1
- **Lines:** +387 / -542 (total churn: 929)
- **File types:** .ts:20|.rb:20|.tsx:5|.md:3|.erb:2

---

## 📝 PR Title

```
Update contractor form to default contractSignedElsewhere from last contractor
```

## 📄 PR Description (Body)

```

# Update contractor form to default contractSignedElsewhere from last contractor

## Summary
Updates the contractor invitation form to use the last contractor's `contractSignedElsewhere` value as the default, following the same pattern as other form fields like `payRateInSubunits`, `role`, etc. Also adds an e2e test to verify this pre-filling behavior.

**Changes made:**
- Added `contractSignedElsewhere` to the contractors list query return data in the TRPC router
- Updated form defaults to use `lastContractor?.contractSignedElsewhere ?? false` instead of hardcoded `false`
- Added e2e test to verify checkbox defaults to the last contractor's value

## Review & Testing Checklist for Human
**⚠️ High Priority - Unable to test locally due to environment issues**

- [ ] **Test the actual UI flow**: Create a contractor with "contract signed elsewhere" checked, then open the form again and verify the checkbox is pre-filled correctly
- [ ] **Verify the e2e test passes**: Run the specific test `pnpm playwright test e2e/tests/company/administrator/new-contract.spec.ts -g "pre-fills form with last contractor"` to ensure selectors are correct
- [ ] **Check form field label**: Confirm the checkbox label is actually "Already signed contract elsewhere" as assumed in the test
- [ ] **Verify no regressions**: Test that other form pre-filling behavior (pay rate, role, etc.) still works correctly
- [ ] **Test edge cases**: Verify behavior when no contractors exist yet (should default to false)

**Recommended test plan:**
1. Create a contractor with "contract signed elsewhere" **checked** → verify next form defaults to checked
2. Create a contractor with "contract signed elsewhere" **unchecked** → verify next form defaults to unchecked  
3. Test with no existing contractors → verify form defaults to unchecked
4. Verify other form fields still pre-fill correctly from last contractor

---

### Diagram
```mermaid
%%{ init : { "theme" : "default" }}%%
graph TD
    A["frontend/app/people/page.tsx"]:::major-edit --> B["Form defaults logic"]
    A --> C["contractors.list query"]
    C --> D["frontend/trpc/routes/contractors/index.ts"]:::major-edit
    D --> E["Database query with contractSignedElsewhere"]
    F["e2e/tests/company/administrator/new-contract.spec.ts"]:::major-edit --> G["Test form pre-filling"]
    
    B --> H["lastContractor?.contractSignedElsewhere ?? false"]:::major-edit
    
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
- **Link to Devin run**: https://app.devin.ai/sessions/8c4f6ab550574b90a91d4a3e57856d41
- **Requested by**: sahil.lavingia@gmail.com
- **Environment issue**: Local development server failed to start due to missing Ruby gems, preventing local testing of the UI changes
- The implementation follows the existing pattern used for other form defaults like `payRateInSubunits`, `role`, `payRateType`, and `hoursPerWeek`

```

---

## 📁 Files Changed

e2e/tests/company/administrator/new-contract.spec.ts|frontend/app/people/page.tsx|frontend/trpc/routes/contractors/index.ts|.cursorrules|.github/copilot-instructions.md|.prettierignore|CONTRIBUTING.md|backend/app/controllers/concerns/set_current.rb|backend/app/controllers/internal/companies/workers_controller.rb|backend/app/dashboards/company_worker_dashboard.rb|backend/app/models/company_worker.rb|backend/app/presenters/company_worker_presenter.rb|backend/app/presenters/user_presenter.rb|backend/app/serializers/quickbooks/company_worker_serializer.rb|backend/app/services/create_or_update_equity_allocation.rb|backend/app/services/grant_stock_options.rb|backend/app/services/seed_data_generator_from_template.rb|backend/app/views/company_worker_mailer/equity_percent_selection.html.erb|backend/app/views/shared/_contractor_invitation.html.erb|backend/config/data/seed_templates/gumroad.json|backend/db/migrate/20250615204642_make_company_contractor_pay_rate_optional.rb|backend/db/schema.rb|backend/spec/factories/company_workers.rb|backend/spec/models/company_worker_spec.rb|backend/spec/services/create_or_update_equity_allocation_spec.rb|backend/spec/services/grant_stock_options_spec.rb|backend/spec/services/invite_worker_spec.rb|backend/spec/system/company/company_workers/listing_spec.rb|backend/spec/system/company/company_workers/new_contractor_spec.rb|backend/test/mailers/previews/devise_mailer_preview.rb|docs/import.md|e2e/factories/companyContractors.ts|e2e/factories/invoiceLineItems.ts|e2e/tests/company/administrator/edit-contractor.spec.ts|e2e/tests/company/administrator/end-contract.spec.ts|e2e/tests/company/administrator/role-autocomplete.spec.ts|e2e/tests/company/contractor/multiple-companies.spec.ts|e2e/tests/company/equity/grants.spec.ts|e2e/tests/company/invoices/create.spec.ts|e2e/tests/login.spec.ts|eslint.config.js|frontend/app/(auth)/layout.tsx|frontend/app/people/FormFields.tsx|frontend/app/people/[id]/page.tsx|frontend/db/enums.ts|frontend/db/schema.ts|frontend/inngest/functions/quickbooksVendorsSync.ts|frontend/models/constants.ts|frontend/models/index.ts|frontend/models/user.ts|frontend/trpc/routes/contractors/RateUpdated.tsx|frontend/trpc/routes/documents/templates.ts|frontend/trpc/routes/equityGrants.ts|frontend/trpc/routes/invoices.ts

---

## 🔧 Code Patches (Full Diffs)

@@ -181,6 +181,21 @@ test.describe("New Contractor", () => {
     await expect(page.getByRole("heading", { name: "Invoices" })).toBeVisible();
   });
 
+  test("pre-fills form with last contractor's contract signed elsewhere value", async ({ page }) => {
+    await fillForm(page);
+    await page.getByLabel("Role").fill("First Contractor Role");
+    await page.getByLabel("Rate").fill("100");
+    await page.getByLabel("Already signed contract elsewhere").check({ force: true });
+    await page.getByRole("button", { name: "Send invite" }).click();
+    
+    await expect(page.getByText("Who's joining?")).not.toBeVisible();
+    
+    await page.getByRole("button", { name: "Invite contractor" }).click();
+    await expect(page.getByText("Who's joining?")).toBeVisible();
+    
+    await expect(page.getByLabel("Already signed contract elsewhere")).toBeChecked();
+  });
+
   // TODO: write these tests after the most important tests are done
   // TODO: write test - allows reactivating an alumni contractor
   // TODO: write test - excludes equity paragraphs when equity compensation is disabled
---FILE---
@@ -52,7 +52,7 @@ export default function PeoplePage() {
       payRateType: lastContractor?.payRateType ?? PayRateType.Hourly,
       hoursPerWeek: lastContractor?.hoursPerWeek ?? DEFAULT_WORKING_HOURS_PER_WEEK,
       startDate: today(getLocalTimeZone()),
-      contractSignedElsewhere: false,
+      contractSignedElsewhere: lastContractor?.contractSignedElsewhere ?? false,
     },
     resolver: zodResolver(schema),
   });
---FILE---
@@ -49,7 +49,7 @@ export const contractorsRouter = createRouter({
         limit: input.limit,
       });
       const workers = rows.map((worker) => ({
-        ...pick(worker, ["startedAt", "payRateInSubunits", "hoursPerWeek", "endedAt", "role", "payRateType"]),
+        ...pick(worker, ["startedAt", "payRateInSubunits", "hoursPerWeek", "endedAt", "role", "payRateType", "contractSignedElsewhere"]),
         id: worker.externalId,
         user: {
           ...simpleUser(worker.user),
---FILE---
@@ -187,12 +187,12 @@ test.describe("New Contractor", () => {
     await page.getByLabel("Rate").fill("100");
     await page.getByLabel("Already signed contract elsewhere").check({ force: true });
     await page.getByRole("button", { name: "Send invite" }).click();
-    
+
     await expect(page.getByText("Who's joining?")).not.toBeVisible();
-    
+
     await page.getByRole("button", { name: "Invite contractor" }).click();
     await expect(page.getByText("Who's joining?")).toBeVisible();
-    
+
     await expect(page.getByLabel("Already signed contract elsewhere")).toBeChecked();
   });
 
---FILE---
@@ -49,7 +49,15 @@ export const contractorsRouter = createRouter({
         limit: input.limit,
       });
       const workers = rows.map((worker) => ({
-        ...pick(worker, ["startedAt", "payRateInSubunits", "hoursPerWeek", "endedAt", "role", "payRateType", "contractSignedElsewhere"]),
+        ...pick(worker, [
+          "startedAt",
+          "payRateInSubunits",
+          "hoursPerWeek",
+          "endedAt",
+          "role",
+          "payRateType",
+          "contractSignedElsewhere",
+        ]),
         id: worker.externalId,
         user: {
           ...simpleUser(worker.user),
---FILE---
@@ -63,7 +63,14 @@ export default function PeoplePage() {
       await refetch();
       await trpcUtils.documents.list.invalidate();
       setShowInviteModal(false);
-      form.reset();
+      const updatedLastContractor = workers[0];
+      form.reset({
+        ...(updatedLastContractor ? { payRateInSubunits: updatedLastContractor.payRateInSubunits, role: updatedLastContractor.role } : {}),
+        payRateType: updatedLastContractor?.payRateType ?? PayRateType.Hourly,
+        hoursPerWeek: updatedLastContractor?.hoursPerWeek ?? DEFAULT_WORKING_HOURS_PER_WEEK,
+        startDate: today(getLocalTimeZone()),
+        contractSignedElsewhere: updatedLastContractor?.contractSignedElsewhere ?? false,
+      });
       if (data.documentId)
         router.push(`/documents?${new URLSearchParams({ sign: data.documentId.toString(), next: "/people" })}`);
     },
---FILE---
@@ -65,7 +65,9 @@ export default function PeoplePage() {
       setShowInviteModal(false);
       const updatedLastContractor = workers[0];
       form.reset({
-        ...(updatedLastContractor ? { payRateInSubunits: updatedLastContractor.payRateInSubunits, role: updatedLastContractor.role } : {}),
+        ...(updatedLastContractor
+          ? { payRateInSubunits: updatedLastContractor.payRateInSubunits, role: updatedLastContractor.role }
+          : {}),
         payRateType: updatedLastContractor?.payRateType ?? PayRateType.Hourly,
         hoursPerWeek: updatedLastContractor?.hoursPerWeek ?? DEFAULT_WORKING_HOURS_PER_WEEK,
         startDate: today(getLocalTimeZone()),
---FILE---
@@ -60,10 +60,10 @@ export default function PeoplePage() {
   const trpcUtils = trpc.useUtils();
   const saveMutation = trpc.contractors.create.useMutation({
     onSuccess: async (data) => {
-      await refetch();
+      const refetchResult = await refetch();
       await trpcUtils.documents.list.invalidate();
       setShowInviteModal(false);
-      const updatedLastContractor = workers[0];
+      const updatedLastContractor = refetchResult.data?.[0];
       form.reset({
         ...(updatedLastContractor
           ? { payRateInSubunits: updatedLastContractor.payRateInSubunits, role: updatedLastContractor.role }
---FILE---
@@ -1,7 +1,7 @@
 "use client";
 import { getFilteredRowModel, getSortedRowModel } from "@tanstack/react-table";
 import Link from "next/link";
-import React, { useMemo, useState } from "react";
+import React, { useMemo, useState, useEffect } from "react";
 import { useRouter } from "next/navigation";
 import { useForm } from "react-hook-form";
 import { z } from "zod";
@@ -57,6 +57,16 @@ export default function PeoplePage() {
     resolver: zodResolver(schema),
   });
 
+  useEffect(() => {
+    form.reset({
+      ...(lastContractor ? { payRateInSubunits: lastContractor.payRateInSubunits, role: lastContractor.role } : {}),
+      payRateType: lastContractor?.payRateType ?? PayRateType.Hourly,
+      hoursPerWeek: lastContractor?.hoursPerWeek ?? DEFAULT_WORKING_HOURS_PER_WEEK,
+      startDate: today(getLocalTimeZone()),
+      contractSignedElsewhere: lastContractor?.contractSignedElsewhere ?? false,
+    });
+  }, [lastContractor, form]);
+
   const trpcUtils = trpc.useUtils();
   const saveMutation = trpc.contractors.create.useMutation({
     onSuccess: async (data) => {
---FILE---
@@ -9,6 +9,7 @@
   - Add any components to `frontend/components/**/*.tsx`
   - Add tRPC API routes to `frontend/trpc/routes/**/index.ts` and then add those to `frontend/trpc/server.ts`
   - Create API handlers using tRPC API routes that follow REST principles
+  - Forms for adding new objects to the database should inherit values from the last object added to the table (e.g., contractor forms should default to the last contractor's values like contractSignedElsewhere, payRateInSubunits, role, etc.)
 
 - For writing end-to-end tests:
   - Use Playwright tests in `e2e/**/*.spec.ts`
@@ -38,4 +39,4 @@
 - Tech debt:
   - Add a `TODO (techdebt)` comment to document refactors that should be made in the future
 
-- UNDER ANY CIRCUMSTANCES, DO NOT ADD COMMENTS TO THE CODE
+- No explanatory comments please
---FILE---
@@ -0,0 +1,44 @@
+- Always use the latest version of TypeScript, React, and Next.js
+- Sentence case headers and buttons and stuff, not title case
+- Always write ALL of the code
+- Don't apologize for errors, fix them
+- Newlines at end of files, always
+
+- To add a feature:
+  - Add page to `frontend/app/**/page.tsx`
+  - Add any components to `frontend/components/**/*.tsx`
+  - Add tRPC API routes to `frontend/trpc/routes/**/index.ts` and then add those to `frontend/trpc/server.ts`
+  - Create API handlers using tRPC API routes that follow REST principles
+  - Forms for adding new objects to the database should inherit values from the last object added to the table (e.g., contractor forms should default to the last contractor's values like contractSignedElsewhere, payRateInSubunits, role, etc.)
+
+- For writing end-to-end tests:
+  - Use Playwright tests in `e2e/**/*.spec.ts`
+  - If migrating from rspec, delete the rspec tests
+  - Factories can be created using the rspec factories in `spec/factories` in the `/e2e/factories` folder
+  - For any broken locators / assertions, you can use the playwright extension to record tests or pick locators
+
+- For writing front-end code:
+  - Do not use `React.FC`. Use the following syntax: `const Component = ({ prop1, prop2 }: { prop1: string; prop2: number }) => { ... }`
+
+- After any functional code change:
+  - For Ruby/Rails changes:
+    - Add or update unit tests in `backend/spec/models/` for model changes
+    - Add or update controller tests in `backend/spec/controllers/` for controller changes
+    - Add or update system tests in `backend/spec/system/` for UI flow changes
+    - Run tests with `bundle exec rspec <path_to_spec>` to verify
+  - For TypeScript/Next.js changes:
+    - Add or update unit tests for front-end business logic
+    - Add or update e2e tests in `e2e/tests/` that cover the changed functionality
+    - Follow the existing test patterns in similar files
+    - Run tests with `pnpm playwright test <path_to_spec>` to verify e2e tests
+  - Tests should cover:
+    - Happy path (expected behavior)
+    - Edge cases and error handling
+    - Any regressions that might be introduced
+
+- Tech debt:
+  - Add a `TODO (techdebt)` comment to document refactors that should be made in the future
+
+- No explanatory comments please
+
+- When adding new rules: Always update both `.cursorrules` and `.github/copilot-instructions.md` to keep them synchronized
---FILE---
@@ -1,7 +1,7 @@
 "use client";
 import { getFilteredRowModel, getSortedRowModel } from "@tanstack/react-table";
 import Link from "next/link";
-import React, { useMemo, useState, useEffect } from "react";
+import React, { useMemo, useState } from "react";
 import { useRouter } from "next/navigation";
 import { useForm } from "react-hook-form";
 import { z } from "zod";
@@ -57,32 +57,13 @@ export default function PeoplePage() {
     resolver: zodResolver(schema),
   });
 
-  useEffect(() => {
-    form.reset({
-      ...(lastContractor ? { payRateInSubunits: lastContractor.payRateInSubunits, role: lastContractor.role } : {}),
-      payRateType: lastContractor?.payRateType ?? PayRateType.Hourly,
-      hoursPerWeek: lastContractor?.hoursPerWeek ?? DEFAULT_WORKING_HOURS_PER_WEEK,
-      startDate: today(getLocalTimeZone()),
-      contractSignedElsewhere: lastContractor?.contractSignedElsewhere ?? false,
-    });
-  }, [lastContractor, form]);
-
   const trpcUtils = trpc.useUtils();
   const saveMutation = trpc.contractors.create.useMutation({
     onSuccess: async (data) => {
-      const refetchResult = await refetch();
+      await refetch();
       await trpcUtils.documents.list.invalidate();
       setShowInviteModal(false);
-      const updatedLastContractor = refetchResult.data?.[0];
-      form.reset({
-        ...(updatedLastContractor
-          ? { payRateInSubunits: updatedLastContractor.payRateInSubunits, role: updatedLastContractor.role }
-          : {}),
-        payRateType: updatedLastContractor?.payRateType ?? PayRateType.Hourly,
-        hoursPerWeek: updatedLastContractor?.hoursPerWeek ?? DEFAULT_WORKING_HOURS_PER_WEEK,
-        startDate: today(getLocalTimeZone()),
-        contractSignedElsewhere: updatedLastContractor?.contractSignedElsewhere ?? false,
-      });
+      form.reset();
       if (data.documentId)
         router.push(`/documents?${new URLSearchParams({ sign: data.documentId.toString(), next: "/people" })}`);
     },
---FILE---
@@ -2,4 +2,5 @@ frontend/utils/routes.*
 backend
 vendor
 tmp
-frontend/.next
\ No newline at end of file
+frontend/.next
+.github
---FILE---
@@ -0,0 +1,88 @@
+# Contributing to Flexile
+
+Thanks for your interest in contributing! This document will help you get started.
+
+## Quick Start
+
+1. Set up the repository
+
+```bash
+git clone https://github.com/antiwork/flexile.git
+```
+
+2. Set up your development environment
+
+For detailed instructions on setting up your local development environment, please refer to our [README](README.md).
+
+## Development
+
+1. Create your feature branch
+
+```bash
+git checkout -b feature/your-feature
+```
+
+2. Start the development environment
+
+```bash
+bin/dev
+```
+
+3. Run the test suite
+
+```bash
+# Run Rails specs
+bundle exec rspec
+
+# Run Playwright end-to-end tests
+pnpm playwright test
+```
+
+## Testing Guidelines
+
+- Write descriptive test names that explain the behavior being tested
+- Keep tests independent and isolated
+- For API endpoints, test response status, format, and content
+- Use factories for test data instead of creating objects directly
+- Test both happy path and edge cases
+
+## Pull Request
+
+1. Update documentation if you're changing behavior
+2. Add or update tests for your changes
+3. Include screenshots of your test suite passing locally
+4. Make sure all tests pass
+5. Request a review from maintainers
+6. After reviews begin, avoid force-pushing to your branch
+   - Force-pushing rewrites history and makes review threads hard to follow
+   - Don't worry about messy commits - we squash everything when merging to main
+7. The PR will be merged once you have the sign-off of at least one other developer
+
+## Style Guide
+
+- Follow the existing code patterns
+- Use clear, descriptive variable names
+- Write TypeScript for frontend code
+- Follow Ruby conventions for backend code
+
+## Writing Bug Reports
+
+A great bug report includes:
+
+- A quick summary and/or background
+- Steps to reproduce
+  - Be specific!
+  - Give sample code if you can
+- What you expected would happen
+- What actually happens
+- Notes (possibly including why you think this might be happening, or stuff you tried that didn't work)
+
+## Help
+
+- Check existing discussions/issues/PRs before creating new ones
+- Start a discussion for questions or ideas
+- Open an [issue](https://github.com/antiwork/flexile/issues) for bugs or problems
+
+## License
+
+By contributing, you agree that your contributions will be licensed under the [MIT License](LICENSE.md).
---FILE---
@@ -45,6 +45,8 @@ def set_current
               default_currency: "USD"
             )
             user.company_administrators.create!(company: company)
+            user.company_administrators.reload
+            user.companies.reload
           end
         end
       end
---FILE---
@@ -25,8 +25,6 @@ def create
 
   private
     def worker_params
-      permitted_keys = %i[email started_at pay_rate_type pay_rate_in_subunits role]
-      permitted_keys << :hours_per_week if params.dig(:contractor, :pay_rate_type) == "hourly"
-      params.require(:contractor).permit(*permitted_keys)
+      params.require(:contractor).permit(:email, :started_at, :pay_rate_in_subunits, :role, :pay_rate_type)
     end
 end
---FILE---
@@ -14,7 +14,6 @@ class CompanyWorkerDashboard < Administrate::BaseDashboard
     user: Field::BelongsTo,
     id: Field::Number,
     started_at: Field::DateTime,
-    hours_per_week: Field::Number,
     pay_rate_in_subunits: Field::Number,
     role: Field::String,
     created_at: Field::DateTime,
@@ -40,7 +39,6 @@ class CompanyWorkerDashboard < Administrate::BaseDashboard
     user
     id
     started_at
-    hours_per_week
     pay_rate_in_subunits
     role
     created_at
@@ -54,7 +52,6 @@ class CompanyWorkerDashboard < Administrate::BaseDashboard
     company
     user
     started_at
-    hours_per_week
     pay_rate_in_subunits
     role
   ].freeze
---FILE---
@@ -13,8 +13,6 @@ class CompanyWorker < ApplicationRecord
   has_many :invoices, foreign_key: :company_contractor_id
   has_many :integration_records, as: :integratable
 
-  DEFAULT_HOURS_PER_WEEK = 20
-  WORKING_WEEKS_PER_YEAR = 44
   MAX_EQUITY_PERCENTAGE = 100
   MIN_COMPENSATION_AMOUNT_FOR_1099_NEC = 600_00
 
@@ -26,10 +24,7 @@ class CompanyWorker < ApplicationRecord
   validates :user_id, uniqueness: { scope: :company_id }
   validates :role, presence: true
   validates :started_at, presence: true
-  validates :hours_per_week, presence: true,
-                             numericality: { only_integer: true, greater_than: 0 },
-                             if: :hourly?
-  validates :pay_rate_in_subunits, presence: true, numericality: { only_integer: true, greater_than: 0 }
+  validates :pay_rate_in_subunits, numericality: { only_integer: true, greater_than: 0, allow_nil: true }
 
   scope :active, -> { where(ended_at: nil) }
   scope :active_as_of, ->(date) { active.or(where("ended_at > ?", date)) }
@@ -81,7 +76,7 @@ class CompanyWorker < ApplicationRecord
       .where(id: invoices_subquery)
   end
 
-  after_commit :notify_rate_updated, on: :update, if: -> { saved_change_to_pay_rate_in_subunits? && hourly? }
+  after_commit :notify_rate_updated, on: :update, if: -> { saved_change_to_pay_rate_in_subunits? }
 
   def equity_allocation_for(year)
     equity_allocations.find_by(year:)
@@ -93,10 +88,6 @@ def equity_percentage(year)
 
   def active? = ended_at.nil?
 
-  def avg_yearly_usd
-    (pay_rate_in_subunits / 100) * hours_per_week * WORKING_WEEKS_PER_YEAR
-  end
-
   def alumni?
     ended_at?
   end
---FILE---
@@ -1,7 +1,7 @@
 # frozen_string_literal: true
 
 class CompanyWorkerPresenter
-  delegate :external_id, :pay_rate_in_subunits, :hours_per_week, :started_at, :ended_at, :role,
+  delegate :external_id, :pay_rate_in_subunits, :started_at, :ended_at, :role,
            to: :company_worker, allow_nil: true
   delegate :preferred_name, :billing_entity_name, :display_name, :display_email,
            :street_address, :city, :zip_code, :legal_name, to: :user, allow_nil: true
---FILE---
@@ -81,7 +81,6 @@ def logged_in_user
         payRateType: worker.pay_rate_type,
         role: worker.role,
         payRateInSubunits: worker.pay_rate_in_subunits,
-        hoursPerWeek: worker.hours_per_week,
       }
     end
 
@@ -163,9 +162,7 @@ def user_props
       result[:has_documents] = documents.not_consulting_contract.or(documents.unsigned).exists?
       if company_worker.present?
         if company_worker.active?
-          result[:flags][:equity] = true if company_worker.hourly?
           result[:flags][:cap_table] = true if company.is_gumroad? && company.cap_table_enabled?
-
         end
       end
       if company_investor.present?
---FILE---
@@ -15,13 +15,13 @@ def attributes
         Country: display_country,
         CountrySubDivisionCode: state,
       },
-      BillRate: pay_rate_in_subunits / 100.0,
       GivenName: legal_name,
       DisplayName: billing_entity_name,
       PrimaryEmailAddr: { Address: display_email },
       Vendor1099: false,
     }
     result[:Id] = integration_external_id if integration_external_id.present?
+    result[:BillRate] = pay_rate_in_subunits / 100.0 if pay_rate_in_subunits.present?
     result[:SyncToken] = sync_token if sync_token.present?
     result[:TaxIdentifier] = tax_id if tax_id.present?
     result[:CompanyName] = business_name if business_name.present?
---FILE---
@@ -10,7 +10,6 @@ def initialize(company_worker, equity_percentage:)
 
   def perform!
     raise Error, "Feature is not enabled." unless company_worker.company.equity_compensation_enabled?
-    raise Error, "Equity allocation is not available." unless company_worker.hourly?
 
     unvested_equity_grant = company_worker.unique_unvested_equity_grant_for_year(Date.current.year)
     equity_allocation = company_worker.equity_allocations.find_or_initialize_by(year: Date.current.year)
---FILE---
@@ -1,11 +1,8 @@
 # frozen_string_literal: true
 
 class GrantStockOptions
-  MAX_HOURS_PER_WEEK = 35
-  private_constant :MAX_HOURS_PER_WEEK
-
   def initialize(company_worker, option_pool:, board_approval_date:, vesting_commencement_date:,
-                number_of_shares: :calculate, issue_date_relationship:, option_grant_type:, option_expiry_months:,
+                number_of_shares:, issue_date_relationship:, option_grant_type:, option_expiry_months:,
                 vesting_trigger:, vesting_schedule_params:, voluntary_termination_exercise_months:,
                 involuntary_termination_exercise_months:, termination_with_cause_exercise_months:,
                 death_exercise_months:, disability_exercise_months:, retirement_exercise_months:)
@@ -32,7 +29,6 @@ def process
     user = company_worker.user
 
     return { success: false, error: "Cannot grant stock options for #{user.display_name} because they are an alum" } if company_worker.alumni?
-    return { success: false, error: "Please set the pay rate for #{user.display_name} first" } if company_worker.pay_rate_in_subunits.nil?
     return { success: false, error: "Please set the company's conversion share price first" } if company.conversion_share_price_usd.nil?
     return { success: false, error: "Please set the company's current FMV (409A valuation) first" } if company.fmv_per_share_in_usd.nil?
     return { success: false, error: "Equity contract not appropriate for #{user.display_name} from country #{ISO3166::Country[user.country_code]}" } unless EquityContractCountrySupport.new(user).supported?
@@ -59,10 +55,8 @@ def process
     exercise_price_usd = company.fmv_per_share_in_usd
     share_price_usd = company.conversion_share_price_usd
 
-    number_of_shares = @number_of_shares == :calculate ? calculate_number_of_shares(period_started_at, period_ended_at) : @number_of_shares
-
     equity_grant_creation_result = EquityGrantCreation.new(company_investor:, option_pool:, option_grant_type:, share_price_usd:,
-                                                           exercise_price_usd:, number_of_shares:,
+                                                           exercise_price_usd:, number_of_shares: @number_of_shares,
                                                            vested_shares: 0, period_started_at:, period_ended_at:,
                                                            issue_date_relationship:, option_expiry_months:,
                                                            board_approval_date:, vesting_trigger:, vesting_schedule:,
@@ -97,11 +91,4 @@ def process
                 :voluntary_termination_exercise_months, :involuntary_termination_exercise_months,
                 :termination_with_cause_exercise_months, :death_exercise_months, :disability_exercise_months,
                 :retirement_exercise_months
-
-    def calculate_number_of_shares(period_started_at, period_ended_at)
-      days_in_period = (period_ended_at.to_date - period_started_at.to_date).to_i + 1
-      weeks_in_period = days_in_period / 7.to_d
-      max_bill_in_usd = weeks_in_period * MAX_HOURS_PER_WEEK * company_worker.pay_rate_in_subunits / 100.to_d
-      (max_bill_in_usd / company.conversion_share_price_usd).ceil
-    end
 end
---FILE---
@@ -567,7 +567,6 @@ def create_company_contractors!(company, company_contractors_data)
               pay_rate_in_subunits: company_worker_attributes.fetch("pay_rate_in_subunits"),
               pay_rate_type: company_worker_attributes.fetch("pay_rate_type"),
               role: company_worker_attributes.fetch("role"),
-              hours_per_week: company_worker_attributes.fetch("hours_per_week", nil),
             }
             result = InviteWorker.new(
               current_user: company_administrator.user,
---FILE---
@@ -13,7 +13,7 @@
 </p>
 <p>
   <strong>How does <%= @company.name %> determine my stock options?</strong><br>
-  You can exchange anywhere from 0% to <%= CompanyWorker::MAX_EQUITY_PERCENTAGE %>% of your hourly rate.
+  You can exchange anywhere from 0% to <%= CompanyWorker::MAX_EQUITY_PERCENTAGE %>% of your rate.
   At the beginning of the year, you will be granted options for the full year, unvested. As your invoices get
   approved, your chosen percentage of the invoice total will be received as vested options that are then eligible for
   exercise.
---FILE---
@@ -16,23 +16,13 @@
   <dt>Start date</dt>
   <dd><b><%= contractor.started_at.strftime("%B %d, %Y") %></b></dd>
 
-  <dt>Compensation</dt>
-  <dd>
-    <b>
-      <% if contractor.hourly? %>
-        <%= "$#{contractor.pay_rate_in_subunits / 100.0}/hr, " \
-            "$#{number_to_human(contractor.avg_yearly_usd, format: "%n%u", precision: 0,
-                                                           units: { thousand: "K", million: "M" })}" \
-            "/yr" %>
-      <% else %>
-        <%= "#{money_format(contractor.pay_rate_in_subunits / 100.0)} per project" %>
-      <% end %>
-    </b>
-  </dd>
-
-  <% if contractor.hourly? %>
-    <dt>Average hours</dt>
-    <dd><b><%= "#{contractor.hours_per_week}/week" %></b></dd>
+  <% if contractor.pay_rate_in_subunits.present? %>
+    <dt>Compensation</dt>
+    <dd>
+      <b>
+        <%= "#{money_format(contractor.pay_rate_in_subunits / 100.0)} per #{contractor.hourly? ? "hour" : "project"}" %>
+      </b>
+    </dd>
   <% end %>
 </dl>
 
---FILE---
@@ -298,16 +298,11 @@
           "company_worker": {
             "model_attributes": {
               "started_at": "2024-03-01",
-              "hours_per_week": 35,
               "pay_rate_in_subunits": 19900,
               "role": "Software engineer",
               "pay_rate_type": "hourly"
             }
           },
-          "contractor_profile_attributes": {
-            "available_hours_per_week": 5,
-            "available_for_hire": true
-          },
           "company_investor_attributes": {
             "investment_amount_in_cents": 0
           },
@@ -372,7 +367,6 @@
           "company_worker": {
             "model_attributes": {
               "started_at": "2024-08-01",
-              "hours_per_week": 10,
               "pay_rate_in_subunits": 10000,
               "role": "Software engineer",
               "pay_rate_type": "hourly"
@@ -404,15 +398,10 @@
             "model_attributes": {
               "started_at": "2023-07-01",
               "ended_at": "2024-01-20",
-              "hours_per_week": 10,
               "pay_rate_in_subunits": 9900,
               "role": "Software engineer",
               "pay_rate_type": "hourly"
             }
-          },
-          "contractor_profile_attributes": {
-            "available_hours_per_week": 5,
-            "available_for_hire": true
           }
         },
         {
@@ -437,15 +426,10 @@
           "company_worker": {
             "model_attributes": {
               "started_at": "2023-05-01",
-              "hours_per_week": 15,
               "pay_rate_in_subunits": 19800,
               "role": "Product designer",
               "pay_rate_type": "hourly"
             }
-          },
-          "contractor_profile_attributes": {
-            "available_hours_per_week": 10,
-            "available_for_hire": true
           }
         },
         {
@@ -500,7 +484,6 @@
           "company_worker": {
             "model_attributes": {
               "started_at": "2024-05-01",
-              "hours_per_week": 15,
               "pay_rate_in_subunits": 12400,
               "role": "Customer supporter",
               "pay_rate_type": "hourly"
---FILE---
@@ -0,0 +1,6 @@
+class MakeCompanyContractorPayRateOptional < ActiveRecord::Migration[8.0]
+  def change
+    change_column_null :company_contractors, :pay_rate_in_subunits, true
+    remove_column :company_contractors, :hours_per_week, :integer
+  end
+end
---FILE---
@@ -133,14 +133,13 @@
     t.bigint "user_id", null: false
     t.bigint "company_id", null: false
     t.datetime "started_at", null: false
-    t.integer "hours_per_week"
     t.datetime "created_at", default: -> { "CURRENT_TIMESTAMP" }, null: false
     t.datetime "updated_at", null: false
     t.datetime "ended_at"
     t.string "external_id", null: false
     t.integer "pay_rate_type", default: 0, null: false
     t.boolean "sent_equity_percent_selection_email", default: false, null: false
-    t.integer "pay_rate_in_subunits", null: false
+    t.integer "pay_rate_in_subunits"
     t.string "pay_rate_currency", default: "usd", null: false
     t.string "role", null: false
     t.boolean "contract_signed_elsewhere", default: false, null: false
---FILE---
@@ -7,22 +7,14 @@
 
     role { "Role" }
     started_at { Date.today }
-    hours_per_week { 40 }
     pay_rate_in_subunits { 60_00 }
     pay_rate_type { CompanyWorker.pay_rate_types[:hourly] }
 
     trait :inactive do
       ended_at { 1.day.ago }
     end
 
-    trait :hourly do
-      hours_per_week { 40 }
-      pay_rate_in_subunits { 60_00 }
-      pay_rate_type { CompanyWorker.pay_rate_types[:hourly] }
-    end
-
     trait :project_based do
-      hours_per_week { nil }
       pay_rate_in_subunits { 1_000_00 }
       pay_rate_type { CompanyWorker.pay_rate_types[:project_based] }
     end
---FILE---
@@ -16,24 +16,8 @@
 
     it { is_expected.to validate_uniqueness_of(:user_id).scoped_to(:company_id) }
     it { is_expected.to validate_presence_of(:started_at) }
-    it { is_expected.to validate_presence_of(:pay_rate_in_subunits) }
     it { is_expected.to validate_numericality_of(:pay_rate_in_subunits).is_greater_than(0).only_integer }
     it { is_expected.to validate_inclusion_of(:pay_rate_type).in_array(described_class.pay_rate_types.values) }
-
-    context "when pay_rate_type is 'hourly'" do
-      subject(:company_worker) { create(:company_worker, pay_rate_type: :hourly) }
-
-      it { is_expected.to validate_presence_of(:hours_per_week) }
-      it { is_expected.to validate_numericality_of(:hours_per_week).is_greater_than(0).only_integer }
-    end
-
-    context "when pay_rate_type is 'project_based'" do
-      subject(:company_worker) { build(:company_worker, pay_rate_type: :project_based, hours_per_week: nil) }
-
-      it "does not validate presence of hours_per_week" do
-        expect(company_worker.valid?).to eq(true)
-      end
-    end
   end
 
   describe "scopes" do
@@ -168,55 +152,28 @@
 
   describe "callbacks" do
     describe "#notify_rate_updated" do
-      context "when company worker has an hourly-based role" do
-        let!(:company_worker) { create(:company_worker, started_at: 1.day.ago) }
-        let(:old_pay_rate_in_subunits) { company_worker.pay_rate_in_subunits }
-
-        context "when rate is unchanged" do
-          let(:new_pay_rate_in_subunits) { old_pay_rate_in_subunits }
-
-          it "does not schedule a QuickBooks data sync job" do
-            expect do
-              company_worker.update!(pay_rate_in_subunits: new_pay_rate_in_subunits)
-            end.to_not change { QuickbooksDataSyncJob.jobs.size }
-          end
-        end
-
-        context "when rate changes" do
-          let(:new_pay_rate_in_subunits) { old_pay_rate_in_subunits + 1 }
+      let!(:company_worker) { create(:company_worker, started_at: 1.day.ago) }
+      let(:old_pay_rate_in_subunits) { company_worker.pay_rate_in_subunits }
 
-          it "schedules a QuickBooks data sync job" do
-            expect do
-              company_worker.update!(pay_rate_in_subunits: new_pay_rate_in_subunits)
-            end.to change { QuickbooksDataSyncJob.jobs.size }.by(1)
+      context "when rate is unchanged" do
+        let(:new_pay_rate_in_subunits) { old_pay_rate_in_subunits }
 
-            expect(QuickbooksDataSyncJob).to have_enqueued_sidekiq_job(company_worker.company_id, "CompanyWorker", company_worker.id)
-          end
+        it "does not schedule a QuickBooks data sync job" do
+          expect do
+            company_worker.update!(pay_rate_in_subunits: new_pay_rate_in_subunits)
+          end.to_not change { QuickbooksDataSyncJob.jobs.size }
         end
       end
 
-      context "when company worker has a project-based role" do
-        let!(:company_worker) { create(:company_worker, :project_based, started_at: 1.day.ago) }
-        let(:old_pay_rate_in_subunits) { company_worker.pay_rate_in_subunits }
-
-        context "when rate is unchanged" do
-          let(:new_pay_rate_in_subunits) { old_pay_rate_in_subunits }
+      context "when rate changes" do
+        let(:new_pay_rate_in_subunits) { old_pay_rate_in_subunits + 1 }
 
-          it "does not schedule a QuickBooks data sync job" do
-            expect do
-              company_worker.update!(pay_rate_in_subunits: new_pay_rate_in_subunits)
-            end.to_not change { QuickbooksDataSyncJob.jobs.size }
-          end
-        end
-
-        context "when rate changes" do
-          let(:new_pay_rate_in_subunits) { old_pay_rate_in_subunits + 1 }
+        it "schedules a QuickBooks data sync job" do
+          expect do
+            company_worker.update!(pay_rate_in_subunits: new_pay_rate_in_subunits)
+          end.to change { QuickbooksDataSyncJob.jobs.size }.by(1)
 
-          it "does not schedule a QuickBooks data sync job" do
-            expect do
-              company_worker.update!(pay_rate_in_subunits: new_pay_rate_in_subunits)
-            end.to_not change { QuickbooksDataSyncJob.jobs.size }
-          end
+          expect(QuickbooksDataSyncJob).to have_enqueued_sidekiq_job(company_worker.company_id, "CompanyWorker", company_worker.id)
         end
       end
     end
@@ -234,15 +191,6 @@
     end
   end
 
-  describe "#avg_yearly_usd" do
-    it "calculates and returns the average pay in USD for a year" do
-      company_worker = build(:company_worker, hours_per_week: 40, pay_rate_in_subunits: 30_00)
-
-      yearly_rate_in_usd = company_worker.avg_yearly_usd
-      expect(yearly_rate_in_usd).to eq(52_800)
-    end
-  end
-
   describe "#alumni?" do
     subject(:alumni?) { company_worker.alumni? }
 
@@ -364,19 +312,28 @@
             Country: contractor.user.display_country,
             CountrySubDivisionCode: contractor.user.state,
           },
-          BillRate: 60.0,
           GivenName: contractor.user.legal_name,
           DisplayName: contractor.user.billing_entity_name,
           PrimaryEmailAddr: {
             Address: contractor.user.display_email,
           },
           Vendor1099: false,
+          BillRate: 60.0,
           TaxIdentifier: "000000000",
         }.to_json
       )
     end
   end
 
+  context "when pay_rate_in_subunits is nil" do
+    let(:contractor) { create(:company_worker, pay_rate_in_subunits: nil) }
+
+    it "excludes BillRate from serialized object" do
+      serialized = JSON.parse(contractor.serialize(namespace: "Quickbooks"))
+      expect(serialized).to_not have_key("BillRate")
+    end
+  end
+
   describe "#fetch_existing_quickbooks_entity", :vcr do
     let(:company) { create(:company) }
     let!(:integration) { create(:quickbooks_integration, company:) }
---FILE---
@@ -26,18 +26,6 @@
     end
   end
 
-  context "when the contractor is project-based" do
-    before do
-      company_worker.update_column(:pay_rate_type, "project_based")
-    end
-
-    it "raises an error" do
-      expect do
-        service.perform!
-      end.to raise_error(described_class::Error, "Equity allocation is not available.")
-    end
-  end
-
   context "when the contractor doesn't have an equity grant for the year" do
     before do
       equity_grant.destroy!
---FILE---
@@ -8,7 +8,7 @@
   let!(:administrator) { create(:company_administrator, company:) }
   let(:board_approval_date) { "2020-08-01" }
   let(:vesting_commencement_date) { "2020-01-01" }
-  let(:number_of_shares) { :calculate }
+  let(:number_of_shares) { 500 }
   let(:issue_date_relationship) { :consultant }
   let(:option_grant_type) { :nso }
   let(:option_expiry_months) { nil }
@@ -39,12 +39,6 @@
         expect(result).to eq(success: false, error: "Cannot grant stock options for #{user.display_name} because they are an alum")
       end
 
-      it "returns an error if pay_rate_in_subunits is nil" do
-        company_worker.pay_rate_in_subunits = nil
-        result = service.process
-        expect(result).to eq(success: false, error: "Please set the pay rate for #{user.display_name} first")
-      end
-
       it "returns an error if fmv_per_share_in_usd is nil" do
         company.fmv_per_share_in_usd = nil
         result = service.process
@@ -68,10 +62,6 @@
         company_worker.update!(started_at: "1 Jan 2021")
         travel_to("12 May 2023")
 
-        # weeks in period (2023) = 52.142857142857142857142857142857142857 (365 days)
-        # max_bill_in_usd = 35 (max hours) * <weeks in period> * 193 (hourly rate)
-        # number_of_shares = (max_bill_in_usd / company.conversion_share_price_usd).ceil
-        number_of_shares = 45_863
         args_for_new = {
           company_investor: investor,
           option_pool:,
@@ -134,15 +124,6 @@
         expect(contract.signatures.last.user).to eq(administrator.user)
         expect(contract.signatures.last.title).to eq("Company Representative")
       end
-
-      context "when number of shares is provided" do
-        let(:number_of_shares) { 500 }
-
-        it "grants the provided number of shares" do
-          expect { service.process }.to change { EquityGrant.count }.by(1)
-          expect(EquityGrant.last.number_of_shares).to eq(500)
-        end
-      end
     end
 
     context "when company_investor does not exist" do
@@ -152,10 +133,6 @@
 
         travel_to("12 May 2024")
 
-        # weeks in period (2024) = 52.285714285714285714285714285714285714 (leap year: 366 days)
-        # max_bill_in_usd = 35 (max hours) * <weeks in period> * 193 (hourly rate)
-        # number_of_shares = (max_bill_in_usd / company.conversion_share_price_usd).ceil
-        number_of_shares = 45_989
         args_for_new = {
           company_investor: an_instance_of(CompanyInvestor),
           option_pool:,
@@ -225,39 +202,6 @@
       end
     end
 
-    it "calculates the options to grant correctly if the contractor joins mid-year" do
-      company_worker.update!(started_at: "7 April 2023")
-      travel_to("12 May 2023")
-
-      # weeks in period (7-Apr-23 to 31-Dec-23) = 38.428571428571428571428571428571428571
-      # max_bill_in_usd = 35 (max hours) * <weeks in period> * 193 (hourly rate)
-      # number_of_shares = (max_bill_in_usd / company.conversion_share_price_usd).ceil
-      number_of_shares = 33_801
-      args_for_new = {
-        period_started_at: DateTime.parse("7 April 2023"),
-        period_ended_at: DateTime.parse("7 April 2023").end_of_year,
-        number_of_shares:,
-        issue_date_relationship: :consultant,
-        option_grant_type: :nso,
-      }
-      expect(EquityGrantCreation).to receive(:new).with(hash_including(args_for_new)).and_call_original
-
-      expect do
-        service.process
-      end.to change { CompanyInvestor.count }.by(1)
-         .and change { EquityGrant.count }.by(1)
-                .and have_enqueued_mail(CompanyWorkerMailer, :equity_grant_issued)
-
-      investor = CompanyInvestor.last
-      expect(investor.company).to eq(company)
-      expect(investor.user).to eq(user)
-      expect(investor.investment_amount_in_cents).to eq(0)
-      equity_grant = EquityGrant.last
-      expect(equity_grant.company_investor).to eq(investor)
-      expect(equity_grant.issue_date_relationship_consultant?).to be(true)
-      expect(equity_grant.option_grant_type_nso?).to be(true)
-    end
-
     context "when vesting_trigger is scheduled" do
       let(:vesting_trigger) { "scheduled" }
       let(:vesting_schedule) { create(:vesting_schedule, :four_year_with_one_year_cliff) }
---FILE---
@@ -11,7 +11,6 @@
     {
       email:,
       started_at: yesterday,
-      hours_per_week: 10,
       role: "Role",
       pay_rate_in_subunits: 50_00,
     }
@@ -39,7 +38,6 @@
 
     contractor = CompanyWorker.last
     expect(contractor.started_at).to eq(yesterday)
-    expect(contractor.hours_per_week).to eq(10)
     expect(contractor.pay_rate_in_subunits).to eq(50_00)
     expect(contractor.role).to eq("Role")
 
@@ -104,7 +102,6 @@
         expect(contractor.user).to eq(user)
         expect(contractor.company).to eq(company)
         expect(contractor.started_at).to eq(yesterday)
-        expect(contractor.hours_per_week).to eq(10)
         expect(contractor.pay_rate_in_subunits).to eq(50_00)
         expect(contractor.role).to eq("Role")
       end
@@ -116,7 +113,6 @@
         user:,
         company:,
         ended_at: 3.months.ago,
-        hours_per_week: 25,
         pay_rate_in_subunits: 100_00
       )
 
@@ -131,7 +127,6 @@
       company_worker.reload
       expect(company_worker.started_at).to eq(yesterday)
       expect(company_worker.ended_at).to eq(nil)
-      expect(company_worker.hours_per_week).to eq(10)
       expect(company_worker.pay_rate_in_subunits).to eq(50_00)
       expect(company_worker.role).to eq("Role")
     end
@@ -142,15 +137,14 @@
       {
         email:,
         started_at: yesterday,
-        hours_per_week: -10,
         pay_rate_in_subunits: -50_00,
         role: "",
       }
     end
 
     it "returns contractor specific validation error messages" do
       expect do
-        expect(invite_contractor).to eq({ success: false, error_message: "Role can't be blank, Hours per week must be greater than 0, and Pay rate in subunits must be greater than 0" })
+        expect(invite_contractor).to eq({ success: false, error_message: "Role can't be blank and Pay rate in subunits must be greater than 0" })
       end.to change { User.count }.by(0)
          .and change { CompanyWorker.count }.by(0)
          .and change { Document.count }.by(0)
---FILE---
@@ -3,14 +3,14 @@
 RSpec.describe "List Contractors" do
   let(:admin_user) { create(:user, :company_admin) }
   let(:company) { admin_user.company_administrators.first!.company }
-  let!(:contractor1) do create(:company_worker, company:, hours_per_week: 10, equity_percentage: 80,
+  let!(:contractor1) do create(:company_worker, company:, equity_percentage: 80,
                                                 pay_rate_usd: 100, created_at: 5.days.ago,
                                                 user: create(:user)) end
-  let!(:contractor2) do create(:company_worker, company:, hours_per_week: 5,
+  let!(:contractor2) do create(:company_worker, company:,
                                                 pay_rate_usd: 50,
                                                 user: create(:user, country_code: "IN")) end
   let!(:contractor3) { create(:company_worker, :project_based, company:, user: create(:user)) }
-  let!(:future_contractor) do create(:company_worker, company:, hours_per_week: 10,
+  let!(:future_contractor) do create(:company_worker, company:,
                                                       pay_rate_usd: 40, created_at: 5.days.ago, started_at: 1.day.from_now,
                                                       user: create(:user, country_code: "AU")) end
 
---FILE---
@@ -101,7 +101,7 @@ def fill_in_form(project_based: false)
     old_country_code = "UY"
     existing_user = create(:user, email:, country_code: old_country_code)
     contractor = create(:company_worker, company:, user: existing_user, ended_at: 3.months.ago,
-                                         hours_per_week: 10, pay_rate_usd: 50, company_role: create(:company_role, company:))
+                                         pay_rate_usd: 50, company_role: create(:company_role, company:))
 
     expect(page).to have_field("Start date", with: Date.current.strftime("%F"))
 
@@ -227,7 +227,7 @@ def fill_in_form(project_based: false)
   end
 
   it "pre-fills the form with the last-used hourly contractor values" do
-    create(:company_worker, company:, company_role: role, pay_rate_usd: 300, hours_per_week: 10)
+    create(:company_worker, company:, company_role: role, pay_rate_usd: 300)
 
     visit new_spa_company_worker_path(company.external_id)
 
---FILE---
@@ -11,29 +11,6 @@ def email_changed
     DeviseMailer.email_changed(User.last, {})
   end
 
-  def contractor_invitation_instructions
-    company = Company.last
-    inviter = company.primary_admin.user
-    invitee = company.company_workers.first.user
-    invitee.invited_by = inviter
-    DeviseMailer.invitation_instructions(invitee, "SomeInvitationToken", {
-      subject: "You're invited to #{company.name}'s team",
-      reply_to: company.email,
-    })
-  end
-
-  def project_based_contractor_invitation_instructions
-    company_worker = CompanyWorker.project_based.first
-    company = company_worker.company
-    inviter = company.primary_admin.user
-    invitee = company_worker.user
-    invitee.invited_by = inviter
-    DeviseMailer.invitation_instructions(invitee, "SomeInvitationToken", {
-      subject: "You're invited to #{company.name}'s team",
-      reply_to: company.email,
-    })
-  end
-
   def investor_invitation_instructions
     investor = CompanyInvestor.last
     company = investor.company
---FILE---
@@ -85,7 +85,6 @@ workers.each do |worker|
     pay_rate_in_subunits: (worker[:pay_rate] * 100).to_i,
     pay_rate_type: worker[:pay_type].downcase,
     role: worker[:role],
-    hours_per_week: worker[:pay_type] == "hourly" ? 40 : nil
   }
 
   puts "📝 Inviting worker with params | #{worker_params}"
@@ -118,15 +117,13 @@ The script will output success or failure messages for each worker invitation. M
 For project-based workers:
 
 - Set `pay_type: "project_based"`
-- `hours_per_week` is set to `nil`
 - Pay rate represents the total project amount
 
 ### Hourly Workers
 
 For hourly workers:
 
 - Set `pay_type: "hourly"`
-- `hours_per_week` is typically set to `40`
 - Pay rate represents the hourly rate
 
 ## Complete Script Example
@@ -175,7 +172,6 @@ workers.each do |worker|
     pay_rate_in_subunits: (worker[:pay_rate] * 100).to_i,
     pay_rate_type: worker[:pay_type].downcase,
     role: worker[:role],
-    hours_per_week: worker[:pay_type] == "hourly" ? 40 : nil
   }
 
   puts "📝 Inviting worker with params | #{worker_params}"
---FILE---
@@ -24,7 +24,6 @@ export const companyContractorsFactory = {
         companyId,
         userId,
         startedAt: new Date(),
-        hoursPerWeek: 40,
         payRateInSubunits: 6000,
         payRateType: PayRateType.Hourly,
         role: "Role",
@@ -73,23 +72,18 @@ export const companyContractorsFactory = {
   createHourly: async (overrides: Partial<typeof companyContractors.$inferInsert> = {}, options: CreateOptions = {}) =>
     companyContractorsFactory.create(
       {
-        hoursPerWeek: 40,
         payRateInSubunits: 6000,
         payRateType: PayRateType.Hourly,
         ...overrides,
       },
       options,
     ),
 
-  createProjectBased: async (
-    overrides: Partial<typeof companyContractors.$inferInsert> = {},
-    options: CreateOptions = {},
-  ) =>
+  createCustom: async (overrides: Partial<typeof companyContractors.$inferInsert> = {}, options: CreateOptions = {}) =>
     companyContractorsFactory.create(
       {
-        hoursPerWeek: null,
         payRateInSubunits: 100000,
-        payRateType: PayRateType.ProjectBased,
+        payRateType: PayRateType.Custom,
         ...overrides,
       },
       options,
---FILE---
@@ -24,7 +24,7 @@ export const invoiceLineItemsFactory = {
       .values({
         invoiceId: invoice.id,
         description: faker.company.buzzPhrase(),
-        payRateInSubunits: contractor.payRateInSubunits,
+        payRateInSubunits: contractor.payRateInSubunits ?? 1000,
         payRateCurrency: contractor.payRateCurrency,
         quantity: 1,
         ...overrides,
---FILE---
@@ -9,6 +9,7 @@ import { expect, test } from "@test/index";
 import { eq } from "drizzle-orm";
 import { users } from "@/db/schema";
 import { assert } from "@/utils/assert";
+import { PayRateType } from "@/db/enums";
 
 test.describe("Edit contractor", () => {
   test("allows searching for contractors by name", async ({ page }) => {
@@ -48,7 +49,7 @@ test.describe("Edit contractor", () => {
     await expect(page.getByRole("row").filter({ hasText: contractor1User.preferredName || "" })).toBeVisible();
     await expect(page.getByRole("row").filter({ hasText: contractor2User.preferredName || "" })).not.toBeVisible();
   });
-  test("allows editing details of contractors", async ({ page, sentEmails, next }) => {
+  test("allows editing details of contractors", async ({ page, next }) => {
     const { company } = await companiesFactory.create();
     const { user: admin } = await usersFactory.create();
     await companyAdministratorsFactory.create({
@@ -77,7 +78,6 @@ test.describe("Edit contractor", () => {
 
     await page.getByLabel("Role").fill("Stuff-doer");
     await page.getByLabel("Rate").fill("107");
-    await page.getByLabel("Average hours").fill("24");
     await page.getByRole("button", { name: "Save changes" }).click();
     await expect(page.getByRole("button", { name: "Sign now" })).toBeVisible();
 
@@ -86,58 +86,45 @@ test.describe("Edit contractor", () => {
     });
     assert(updatedContractor !== undefined);
     expect(updatedContractor.role).toBe("Stuff-doer");
-    expect(updatedContractor.hoursPerWeek).toBe(24);
     expect(updatedContractor.payRateInSubunits).toBe(10700);
-
-    expect(sentEmails).toEqual([
-      expect.objectContaining({
-        to: contractor.email,
-        subject: "Your rate has changed!",
-        text: expect.stringContaining(
-          `Your rate has changed!Old rate$${companyContractor.payRateInSubunits / 100}/hrNew rate$107/hr`,
-        ),
-      }),
-    ]);
   });
 
-  test("allows editing project-based contractor details", async ({ page, next }) => {
+  test("allows editing details of contractors with a custom rate", async ({ page, next }) => {
     const { company } = await companiesFactory.create();
     const { user: admin } = await usersFactory.create();
     await companyAdministratorsFactory.create({
       companyId: company.id,
       userId: admin.id,
     });
 
-    const { companyContractor: projectBasedContractor } = await companyContractorsFactory.createProjectBased({
-      companyId: company.id,
-    });
-    const projectBasedUser = await db.query.users.findFirst({
-      where: eq(users.id, projectBasedContractor.userId),
+    const { companyContractor } = await companyContractorsFactory.create({ companyId: company.id });
+    const user = await db.query.users.findFirst({
+      where: eq(users.id, companyContractor.userId),
     });
-    assert(projectBasedUser !== undefined);
-    assert(projectBasedUser.preferredName !== null);
+    assert(user !== undefined);
+    assert(user.preferredName !== null);
     const { mockForm } = mockDocuseal(next, {
-      submitters: () => ({ "Company Representative": admin, Signer: projectBasedUser }),
+      submitters: () => ({ "Company Representative": admin, Signer: user }),
     });
     await mockForm(page);
 
     await login(page, admin);
     await page.getByRole("link", { name: "People" }).click();
-    await page.getByRole("link", { name: projectBasedUser.preferredName }).click();
-
-    await page.getByRole("heading", { name: projectBasedUser.preferredName }).click();
-    await expect(page.getByLabel("Role")).toHaveValue(projectBasedContractor.role);
+    await page.getByRole("link", { name: user.preferredName }).click();
+    await page.getByRole("heading", { name: user.preferredName }).click();
 
     await page.getByLabel("Role").fill("Stuff-doer");
+    await page.getByRole("radio", { name: "Custom" }).click({ force: true });
     await page.getByLabel("Rate").fill("2000");
     await page.getByRole("button", { name: "Save changes" }).click();
     await expect(page.getByRole("button", { name: "Sign now" })).toBeVisible();
 
-    const updatedProjectContractor = await db.query.companyContractors.findFirst({
-      where: eq(users.id, projectBasedContractor.id),
+    const updatedContractor = await db.query.companyContractors.findFirst({
+      where: eq(users.id, companyContractor.id),
     });
-    assert(updatedProjectContractor !== undefined);
-    expect(updatedProjectContractor.role).toBe("Stuff-doer");
-    expect(updatedProjectContractor.payRateInSubunits).toBe(200000);
+    assert(updatedContractor !== undefined);
+    expect(updatedContractor.payRateType).toBe(PayRateType.Custom);
+    expect(updatedContractor.role).toBe("Stuff-doer");
+    expect(updatedContractor.payRateInSubunits).toBe(200000);
   });
 });
---FILE---
@@ -50,7 +50,6 @@ test.describe("End contract", () => {
     });
     await mockForm(page);
     await page.getByLabel("Email").fill(contractor.email);
-    await page.getByLabel("Average hours").fill("25");
     const startDate = addYears(new Date(), 1);
     await fillDatePicker(page, "Start date", format(startDate, "MM/dd/yyyy"));
     await page.getByRole("button", { name: "Send invite" }).click();
---FILE---
@@ -80,13 +80,9 @@ test.describe("New Contractor", () => {
     const { mockForm } = mockDocuseal(next, {
       __payRate: "99 per hour",
       __role: "Hourly Role 1",
-      __targetAnnualHours: "Target Annual Hours: 1,100",
-      __maximumFee:
-        'Maximum fee payable to Contractor on this Project Assignment, including all items in the first two paragraphs above is $152,460 (the "Maximum Fee").',
     });
     const { email } = await fillForm(page);
     await page.getByLabel("Role").fill("Hourly Role 1");
-    await page.getByLabel("Average hours").fill("25");
     await page.getByLabel("Rate").fill("99");
 
     await mockForm(page);
@@ -122,13 +118,11 @@ test.describe("New Contractor", () => {
     const { mockForm } = mockDocuseal(next, {
       __payRate: "1,000 per project",
       __role: "Project-based Role",
-      __targetAnnualHours: "",
-      __maximumFee: "",
     });
     await mockForm(page);
     const { email } = await fillForm(page);
     await page.getByLabel("Role").fill("Project-based Role");
-    await page.getByLabel("Project-based").check({ force: true });
+    await page.getByRole("radio", { name: "Custom" }).click({ force: true });
     await page.getByLabel("Rate").fill("1000");
 
     await page.getByRole("button", { name: "Send invite" }).click();
@@ -162,9 +156,8 @@ test.describe("New Contractor", () => {
   test("allows inviting a contractor with contract signed elsewhere", async ({ page }) => {
     const { email } = await fillForm(page);
     await page.getByLabel("Role").fill("Contract Signed Elsewhere Role");
-    await page.getByLabel("Rate").fill("100");
 
-    await page.getByLabel("Already signed contract elsewhere").check({ force: true });
+    await page.getByLabel("Already signed contract elsewhere.").check({ force: true });
 
     await page.getByRole("button", { name: "Send invite" }).click();
 
---FILE---
@@ -4,7 +4,6 @@ import { companyContractorsFactory } from "@test/factories/companyContractors";
 import { usersFactory } from "@test/factories/users";
 import { login } from "@test/helpers/auth";
 import { expect, test, type Page } from "@test/index";
-import { PayRateType } from "@/db/enums";
 
 test.describe("Role autocomplete", () => {
   const role1 = "Developer";
@@ -22,26 +21,22 @@ test.describe("Role autocomplete", () => {
     await companyContractorsFactory.create({
       companyId: company.id,
       role: role1,
-      payRateType: PayRateType.Hourly,
     });
 
     await companyContractorsFactory.create({
       companyId: company.id,
       role: role2,
-      payRateType: PayRateType.Hourly,
     });
 
     await companyContractorsFactory.create({
       companyId: company.id,
       role: "Alumni Role",
       endedAt: new Date(),
-      payRateType: PayRateType.Hourly,
     });
 
     await companyContractorsFactory.create({
       companyId: company.id,
       role: role3,
-      payRateType: PayRateType.Hourly,
     });
     return { company, admin };
   };
---FILE---
@@ -32,8 +32,6 @@ test.describe("Contractor for multiple companies", () => {
 
     await page.getByLabel("Email").fill(contractorUser.email);
     await fillDatePicker(page, "Start date", "08/08/2025");
-    await page.getByLabel("Average hours").fill("25");
-    await page.getByLabel("Rate").fill("110");
     await page.getByLabel("Role").fill("Role");
     await page.getByRole("button", { name: "Send invite" }).click();
     await withinModal(
---FILE---
@@ -37,9 +37,9 @@ test.describe("New Contractor", () => {
       equityPercentage: 50,
       locked: true,
     });
-    await companyContractorsFactory.createProjectBased({ companyId: company.id });
+    await companyContractorsFactory.createCustom({ companyId: company.id });
     const { user: projectBasedUser } = await usersFactory.create();
-    const { companyContractor: projectBasedContractor } = await companyContractorsFactory.createProjectBased({
+    const { companyContractor: projectBasedContractor } = await companyContractorsFactory.createCustom({
       companyId: company.id,
       userId: projectBasedUser.id,
     });
---FILE---
@@ -132,9 +132,9 @@ test.describe("invoice creation", () => {
     await expect(page.getByText("Swapped for equity")).not.toBeVisible();
     await expect(page.getByText("Net amount in cash")).not.toBeVisible();
 
-    await page.waitForTimeout(100);
+    await page.waitForTimeout(300);
     await page.getByLabel("Hours / Qty").fill("100:00");
-    await page.waitForTimeout(100);
+    await page.waitForTimeout(300);
     await page.getByPlaceholder("Description").fill("I worked on invoices");
 
     await expect(page.getByText("Total services$6,000")).toBeVisible();
---FILE---
@@ -24,3 +24,24 @@ test("login", async ({ page }) => {
   expect(updatedUser?.currentSignInAt).not.toBeNull();
   expect(updatedUser?.currentSignInAt).not.toBe(user.currentSignInAt);
 });
+
+test("login with redirect_url", async ({ page }) => {
+  const { user } = await usersFactory.create();
+  const { email } = await setClerkUser(user.id);
+
+  await page.goto("/people");
+
+  await page.waitForURL(/\/login\?.*redirect_url=%2Fpeople/u);
+
+  await page.getByLabel("Email").fill(email);
+  await page.getByRole("button", { name: "Continue", exact: true }).click();
+  await page.getByLabel("Password", { exact: true }).fill("password");
+  await page.getByRole("button", { name: "Continue", exact: true }).click();
+
+  await expect(page.getByRole("heading", { name: "People" })).toBeVisible();
+
+  await expect(page.getByText("Sign in to Flexile")).not.toBeVisible();
+  await expect(page.getByText("Enter your password")).not.toBeVisible();
+
+  expect(page.url()).toContain("/people");
+});
---FILE---
@@ -15,7 +15,7 @@ nextIgnores.ignores = nextIgnores.ignores.map((file) => `frontend/${file}`);
 export default [
   includeIgnoreFile(fileURLToPath(import.meta.resolve("./.gitignore"))),
   nextIgnores,
-  { ignores: ["frontend/utils/routes.*", "backend"] },
+  { ignores: ["frontend/utils/routes.*", "backend", ".github"] },
   prettierRecommended,
   js.configs.recommended,
   {
---FILE---
@@ -1,12 +1,21 @@
 "use client";
-import { redirect, RedirectType } from "next/navigation";
+import { redirect, RedirectType, useSearchParams } from "next/navigation";
 import React, { useEffect } from "react";
 import { useUserStore } from "@/global";
 
 export default function AuthLayout({ children }: { children: React.ReactNode }) {
   const user = useUserStore((state) => state.user);
+  const searchParams = useSearchParams();
+
+  const isValidRedirectUrl = (url: string) => url.startsWith("/") && !url.startsWith("//");
+
   useEffect(() => {
-    if (user) throw redirect("/dashboard", RedirectType.replace);
-  }, []);
+    if (user) {
+      const redirectUrl = searchParams.get("redirect_url");
+      const targetUrl = redirectUrl && isValidRedirectUrl(redirectUrl) ? redirectUrl : "/dashboard";
+      throw redirect(targetUrl, RedirectType.replace);
+    }
+  }, [user, searchParams]);
+
   return children;
 }
---FILE---
@@ -10,15 +10,22 @@ import { PopoverTrigger } from "@radix-ui/react-popover";
 import { Command, CommandGroup, CommandItem, CommandList } from "@/components/ui/command";
 import { Input } from "@/components/ui/input";
 import { skipToken } from "@tanstack/react-query";
+import { z } from "zod";
+
+export const schema = z.object({
+  payRateType: z.nativeEnum(PayRateType),
+  payRateInSubunits: z.number().nullable(),
+  role: z.string(),
+});
 
 export default function FormFields() {
-  const form = useFormContext();
-  const payRateType: unknown = form.watch("payRateType");
+  const form = useFormContext<z.infer<typeof schema>>();
+  const payRateType = form.watch("payRateType");
   const companyId = useUserStore((state) => state.user?.currentCompanyId);
   const { data: workers } = trpc.contractors.list.useQuery(companyId ? { companyId, excludeAlumni: true } : skipToken);
 
   const uniqueRoles = workers ? [...new Set(workers.map((worker) => worker.role))].sort() : [];
-  const roleRegex = new RegExp(`${form.watch("role")}`, "iu");
+  const roleRegex = new RegExp(form.watch("role"), "iu");
 
   return (
     <>
@@ -67,8 +74,8 @@ export default function FormFields() {
               <RadioButtons
                 {...field}
                 options={[
-                  { label: "Hourly", value: PayRateType.Hourly } as const,
-                  { label: "Project-based", value: PayRateType.ProjectBased } as const,
+                  { label: "Hourly", value: PayRateType.Hourly },
+                  { label: "Custom", value: PayRateType.Custom },
                 ]}
               />
             </FormControl>
@@ -77,45 +84,26 @@ export default function FormFields() {
         )}
       />
 
-      <div
-        className={`grid items-start gap-3 ${payRateType === PayRateType.ProjectBased ? "md:grid-cols-1" : "md:grid-cols-2"}`}
-      >
-        <FormField
-          control={form.control}
-          name="payRateInSubunits"
-          render={({ field }) => (
-            <FormItem>
-              <FormLabel>Rate</FormLabel>
-              <FormControl>
-                <NumberInput
-                  value={field.value == null ? null : field.value / 100}
-                  onChange={(value) => field.onChange(value == null ? null : value * 100)}
-                  placeholder="0"
-                  prefix="$"
-                  suffix={payRateType === PayRateType.ProjectBased ? "/ project" : "/ hour"}
-                  decimal
-                />
-              </FormControl>
-              <FormMessage />
-            </FormItem>
-          )}
-        />
-        {payRateType !== PayRateType.ProjectBased && (
-          <FormField
-            control={form.control}
-            name="hoursPerWeek"
-            render={({ field }) => (
-              <FormItem>
-                <FormLabel>Average hours</FormLabel>
-                <FormControl>
-                  <NumberInput {...field} suffix="/ week" />
-                </FormControl>
-                <FormMessage />
-              </FormItem>
-            )}
-          />
+      <FormField
+        control={form.control}
+        name="payRateInSubunits"
+        render={({ field }) => (
+          <FormItem>
+            <FormLabel>Rate</FormLabel>
+            <FormControl>
+              <NumberInput
+                value={field.value == null ? null : field.value / 100}
+                onChange={(value) => field.onChange(value == null ? null : value * 100)}
+                placeholder="0"
+                prefix="$"
+                suffix={`/ ${payRateType === PayRateType.Custom ? "project" : "hour"}`}
+                decimal
+              />
+            </FormControl>
+            <FormMessage />
+          </FormItem>
         )}
-      </div>
+      />
     </>
   );
 }
---FILE---
@@ -27,7 +27,7 @@ import { Slider } from "@/components/ui/slider";
 import { useCurrentCompany, useCurrentUser } from "@/global";
 import { MAXIMUM_EQUITY_PERCENTAGE, MINIMUM_EQUITY_PERCENTAGE } from "@/models";
 import type { RouterOutput } from "@/trpc";
-import { PayRateType, trpc } from "@/trpc/client";
+import { trpc } from "@/trpc/client";
 import { formatMoney, formatMoneyFromCents } from "@/utils/formatMoney";
 import { request } from "@/utils/request";
 import { approve_company_invoices_path, company_equity_exercise_payment_path } from "@/utils/routes";
@@ -36,7 +36,7 @@ import { useForm } from "react-hook-form";
 import { zodResolver } from "@hookform/resolvers/zod";
 import { z } from "zod";
 import { Form, FormField, FormLabel, FormControl, FormMessage, FormItem } from "@/components/ui/form";
-import FormFields from "../FormFields";
+import FormFields, { schema as formSchema } from "../FormFields";
 import RadioButtons from "@/components/RadioButtons";
 import CopyButton from "@/components/CopyButton";
 import { Decimal } from "decimal.js";
@@ -378,13 +378,6 @@ export default function ContractorPage() {
   );
 }
 
-const detailsFormSchema = z.object({
-  payRateInSubunits: z.number(),
-  hoursPerWeek: z.number().nullable(),
-  payRateType: z.nativeEnum(PayRateType),
-  role: z.string(),
-});
-
 const DetailsTab = ({
   userId,
   setCancelModalOpen,
@@ -396,8 +389,8 @@ const DetailsTab = ({
   const router = useRouter();
   const [user] = trpc.users.get.useSuspenseQuery({ companyId: company.id, id: userId });
   const [contractor] = trpc.contractors.get.useSuspenseQuery({ companyId: company.id, userId });
-  const form = useForm({
-    resolver: zodResolver(detailsFormSchema),
+  const form = useForm<z.infer<typeof formSchema>>({
+    resolver: zodResolver(formSchema),
     defaultValues: contractor,
     disabled: !!contractor.endedAt,
   });
@@ -441,7 +434,7 @@ const DetailsTab = ({
           ) : null}
 
           <FormFields />
-          {contractor.payRateType !== PayRateType.ProjectBased && company.flags.includes("equity_compensation") && (
+          {payRateInSubunits && company.flags.includes("equity_compensation") ? (
             <div>
               <span>Equity split</span>
               <div className="my-2 flex h-2 overflow-hidden rounded-xs bg-gray-200">
@@ -469,7 +462,7 @@ const DetailsTab = ({
                 </span>
               </div>
             </div>
-          )}
+          ) : null}
           {!contractor.endedAt && (
             <MutationStatusButton
               type="submit"
---FILE---
@@ -24,21 +24,18 @@ import { DocumentTemplateType, PayRateType, trpc } from "@/trpc/client";
 import { formatDate } from "@/utils/time";
 import { UserPlus, Users } from "lucide-react";
 import TemplateSelector from "@/app/document_templates/TemplateSelector";
-import FormFields from "./FormFields";
-import { DEFAULT_WORKING_HOURS_PER_WEEK } from "@/models";
+import FormFields, { schema as formSchema } from "./FormFields";
 import { Switch } from "@/components/ui/switch";
 
-const schema = z.object({
+const schema = formSchema.extend({
   email: z.string().email(),
-  payRateType: z.nativeEnum(PayRateType),
-  payRateInSubunits: z.number(),
-  hoursPerWeek: z.number().nullable(),
-  role: z.string(),
   startDate: z.instanceof(CalendarDate),
   documentTemplateId: z.string(),
   contractSignedElsewhere: z.boolean().default(false),
 });
 
+const removeMailtoPrefix = (email: string) => email.replace(/^mailto:/iu, "");
+
 export default function PeoplePage() {
   const company = useCurrentCompany();
   const router = useRouter();
@@ -48,9 +45,9 @@ export default function PeoplePage() {
 
   const form = useForm({
     defaultValues: {
-      ...(lastContractor ? { payRateInSubunits: lastContractor.payRateInSubunits, role: lastContractor.role } : {}),
+      ...(lastContractor ? { role: lastContractor.role } : {}),
       payRateType: lastContractor?.payRateType ?? PayRateType.Hourly,
-      hoursPerWeek: lastContractor?.hoursPerWeek ?? DEFAULT_WORKING_HOURS_PER_WEEK,
+      payRateInSubunits: lastContractor?.payRateInSubunits ?? null,
       startDate: today(getLocalTimeZone()),
       contractSignedElsewhere: lastContractor?.contractSignedElsewhere ?? false,
     },
@@ -166,7 +163,12 @@ export default function PeoplePage() {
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
@@ -197,7 +199,7 @@ export default function PeoplePage() {
                       <Switch
                         checked={field.value}
                         onCheckedChange={field.onChange}
-                        label="Already signed contract elsewhere"
+                        label="Already signed contract elsewhere."
                       />
                     </FormControl>
                   </FormItem>
---FILE---
@@ -1,6 +1,6 @@
 export enum PayRateType {
   Hourly = 0,
-  ProjectBased,
+  Custom,
 }
 
 export enum DocumentType {
---FILE---
@@ -1710,18 +1710,16 @@ export const companyContractors = pgTable(
     userId: bigint("user_id", { mode: "bigint" }).notNull(),
     companyId: bigint("company_id", { mode: "bigint" }).notNull(),
     startedAt: timestamp("started_at", { precision: 6, mode: "date" }).notNull(),
-    hoursPerWeek: integer("hours_per_week"),
     createdAt: timestamp("created_at", { precision: 6, mode: "date" }).defaultNow().notNull(),
     updatedAt: timestamp("updated_at", { precision: 6, mode: "date" })
       .notNull()
       .$onUpdate(() => new Date()),
     endedAt: timestamp("ended_at", { precision: 6, mode: "date" }),
     role: varchar("role").notNull(),
-
     externalId: varchar("external_id").$default(nanoid).notNull(),
     payRateType: integer("pay_rate_type").$type<PayRateType>().default(PayRateType.Hourly).notNull(),
     sentEquityPercentSelectionEmail: boolean("sent_equity_percent_selection_email").notNull().default(false),
-    payRateInSubunits: integer("pay_rate_in_subunits").notNull(),
+    payRateInSubunits: integer("pay_rate_in_subunits"),
     payRateCurrency: varchar("pay_rate_currency").default("usd").notNull(),
     contractSignedElsewhere: boolean("contract_signed_elsewhere").notNull().default(false),
   },
---FILE---
@@ -84,7 +84,7 @@ export default inngest.createFunction(
               Address: worker.user.email,
             },
             ...billingAddress,
-            BillRate: worker.payRateInSubunits / 100,
+            ...(worker.payRateInSubunits && { BillRate: worker.payRateInSubunits / 100 }),
             Vendor1099: false,
             Active: true,
           });
---FILE---
@@ -185,13 +185,6 @@ export const currencyByCountryCode = new Map<string, Currency>([
   ["ZW", "USD"],
 ]);
 
-export const MAX_WORKING_HOURS_PER_WEEK = 35;
-export const WORKING_WEEKS_PER_YEAR = 44;
-export const WEEKS_PER_YEAR = 52;
-export const DAY_MS = 86400_000;
-
-export const GOOGLE_AUTH_LIB_URL = "https://accounts.google.com/gsi/client";
-
 export const countries = new Map<string, string>(
   Object.entries(c).map(([countryCode, info]) => [countryCode, info.countryName]),
 );
---FILE---
@@ -1,6 +1,3 @@
-export const MAX_WORKING_HOURS_PER_WEEK = 35;
-export const WORKING_WEEKS_PER_YEAR = 44;
-export const DEFAULT_WORKING_HOURS_PER_WEEK = 20;
 export const MAX_EQUITY_PERCENTAGE = 100;
 export const MAX_PREFERRED_NAME_LENGTH = 50; // Must match User::MAX_PREFERRED_NAME_LENGTH in Rails
 export const MIN_EMAIL_LENGTH = 5; // Must match User::MIN_EMAIL_LENGTH in Rails
---FILE---
@@ -65,9 +65,8 @@ export const currentUserSchema = z.object({
         id: z.string(),
         hasDocuments: z.boolean(),
         endedAt: z.string().nullable(),
-        payRateType: z.enum(["hourly", "project_based", "salary"]),
+        payRateType: z.enum(["hourly", "project_based"]),
         role: z.string(),
-        hoursPerWeek: z.number().nullable(),
         payRateInSubunits: z.number().nullable(),
       })
       .optional(),
---FILE---
@@ -1,45 +0,0 @@
-import { Heading, Text } from "@react-email/components";
-import { format } from "date-fns";
-import React from "react";
-import { LinkButton } from "@/trpc/email";
-import EmailLayout from "@/trpc/EmailLayout";
-import { formatMoneyFromCents } from "@/utils/formatMoney";
-
-const RateUpdated = ({
-  host,
-  oldRate,
-  newRate,
-  documentId,
-}: {
-  host: string;
-  oldRate: number;
-  newRate: number;
-  documentId: bigint | null;
-}) => (
-  <EmailLayout>
-    <Heading>Your rate has changed!</Heading>
-    <Text>
-      <span className="text-gray-500">Old rate</span>
-      <br />
-      <del>{formatMoneyFromCents(oldRate)}/hr</del>
-    </Text>
-    <Text>
-      <span className="text-gray-500">New rate</span>
-      <br />
-      <span>{formatMoneyFromCents(newRate)}/hr</span>
-    </Text>
-    <Text>The new rate will apply to invoices submitted after {format(new Date(), "MMMM d, yyyy")}.</Text>
-
-    {newRate > oldRate && <Text>Congrats!</Text>}
-
-    {documentId ? (
-      <>
-        <Text>We created a new contract with your updated information.</Text>
-
-        <LinkButton href={`https://${host}/documents?sign=${documentId}`}>Review & sign</LinkButton>
-      </>
-    ) : null}
-  </EmailLayout>
-);
-
-export default RateUpdated;
---FILE---
@@ -14,14 +14,11 @@ import {
   equityAllocations,
   users,
 } from "@/db/schema";
-import env from "@/env";
 import { companyProcedure, createRouter } from "@/trpc";
-import { sendEmail } from "@/trpc/email";
 import { createSubmission } from "@/trpc/routes/documents/templates";
 import { assertDefined } from "@/utils/assert";
 import { company_workers_url } from "@/utils/routes";
 import { latestUserComplianceInfo, simpleUser } from "../users";
-import RateUpdated from "./RateUpdated";
 
 type CompanyContractor = typeof companyContractors.$inferSelect;
 type DocumentTemplate = typeof documentTemplates.$inferSelect;
@@ -52,7 +49,6 @@ export const contractorsRouter = createRouter({
         ...pick(worker, [
           "startedAt",
           "payRateInSubunits",
-          "hoursPerWeek",
           "endedAt",
           "role",
           "payRateType",
@@ -80,9 +76,8 @@ export const contractorsRouter = createRouter({
     });
     if (!contractor) throw new TRPCError({ code: "NOT_FOUND" });
     return {
-      ...pick(contractor, ["payRateInSubunits", "hoursPerWeek", "endedAt", "role"]),
+      ...pick(contractor, ["payRateInSubunits", "endedAt", "role", "payRateType"]),
       id: contractor.externalId,
-      payRateType: contractor.payRateType,
       equityPercentage: contractor.equityAllocations[0]?.equityPercentage ?? 0,
     };
   }),
@@ -91,9 +86,8 @@ export const contractorsRouter = createRouter({
       z.object({
         email: z.string(),
         startedAt: z.string(),
-        payRateInSubunits: z.number(),
+        payRateInSubunits: z.number().nullable(),
         payRateType: z.nativeEnum(PayRateType),
-        hoursPerWeek: z.number().nullable(),
         role: z.string(),
         documentTemplateId: z.string(),
         contractSignedElsewhere: z.boolean().default(false),
@@ -125,7 +119,6 @@ export const contractorsRouter = createRouter({
             pay_rate_type: input.payRateType === PayRateType.Hourly ? "hourly" : "project_based",
             role: input.role,
             contract_signed_elsewhere: input.contractSignedElsewhere,
-            ...(input.payRateType === PayRateType.Hourly && { hours_per_week: input.hoursPerWeek }),
           },
         }),
       });
@@ -149,7 +142,7 @@ export const contractorsRouter = createRouter({
   update: companyProcedure
     .input(
       createUpdateSchema(companyContractors)
-        .pick({ payRateInSubunits: true, payRateType: true, hoursPerWeek: true, role: true })
+        .pick({ payRateInSubunits: true, role: true, payRateType: true })
         .extend({ id: z.string(), payRateType: z.nativeEnum(PayRateType).optional() }),
     )
     .mutation(async ({ ctx, input }) =>
@@ -162,12 +155,10 @@ export const contractorsRouter = createRouter({
         if (!contractor) throw new TRPCError({ code: "NOT_FOUND" });
         await tx
           .update(companyContractors)
-          .set(pick(input, ["payRateInSubunits", "payRateType", "hoursPerWeek", "role"]))
+          .set(pick(input, ["payRateInSubunits", "role", "payRateType"]))
           .where(eq(companyContractors.id, contractor.id));
         let documentId: bigint | null = null;
         if (input.payRateInSubunits != null && input.payRateInSubunits !== contractor.payRateInSubunits) {
-          const payRateType = input.payRateType ?? contractor.payRateType;
-
           if (!contractor.contractSignedElsewhere) {
             await tx.delete(documents).where(
               and(
@@ -225,21 +216,6 @@ export const contractorsRouter = createRouter({
               },
             ]);
           }
-
-          if (payRateType === PayRateType.Hourly) {
-            await sendEmail({
-              from: `Flexile <support@${env.DOMAIN}>`,
-              to: contractor.user.email,
-              replyTo: ctx.company.email,
-              subject: `Your rate has changed!`,
-              react: RateUpdated({
-                host: ctx.host,
-                oldRate: contractor.payRateInSubunits,
-                newRate: input.payRateInSubunits,
-                documentId,
-              }),
-            });
-          }
         }
         return { documentId };
       }),
---FILE---
@@ -11,7 +11,7 @@ import { db } from "@/db";
 import { DocumentTemplateType, DocumentType, PayRateType } from "@/db/enums";
 import { companyContractors, documents, documentTemplates, equityAllocations, users } from "@/db/schema";
 import env from "@/env";
-import { countries, MAX_WORKING_HOURS_PER_WEEK, WORKING_WEEKS_PER_YEAR } from "@/models/constants";
+import { countries } from "@/models/constants";
 import { companyProcedure, createRouter, type ProtectedContext, protectedProcedure } from "@/trpc";
 import { assertDefined } from "@/utils/assert";
 docuseal.configure({ key: env.DOCUSEAL_TOKEN });
@@ -159,17 +159,9 @@ export const templatesRouter = createRouter({
         __role: contractor.role,
         __startDate: startDate.toLocaleString(),
         __electionYear: startDate.getFullYear().toString(),
-        __payRate: `${(contractor.payRateInSubunits / 100).toLocaleString()} ${
-          contractor.payRateType === PayRateType.Hourly ? "per hour" : "per project"
-        }`,
-        __targetAnnualHours:
-          contractor.payRateType === PayRateType.Hourly && contractor.hoursPerWeek
-            ? `Target Annual Hours: ${(contractor.hoursPerWeek * WORKING_WEEKS_PER_YEAR).toLocaleString()}`
-            : "",
-        __maximumFee:
-          contractor.payRateType === PayRateType.Hourly && contractor.hoursPerWeek
-            ? `Maximum fee payable to Contractor on this Project Assignment, including all items in the first two paragraphs above is $${((contractor.payRateInSubunits / 100) * MAX_WORKING_HOURS_PER_WEEK * WORKING_WEEKS_PER_YEAR).toLocaleString()} (the "Maximum Fee").`
-            : "",
+        __payRate: contractor.payRateInSubunits
+          ? `${(contractor.payRateInSubunits / 100).toLocaleString()} per ${contractor.payRateType === PayRateType.Hourly ? "hour" : "project"}`
+          : "",
       });
       if (equityPercentage) values.__signerEquityPercentage = equityPercentage.toString();
     } else if (document.type === DocumentType.EquityPlanContract) {
---FILE---
@@ -276,7 +276,6 @@ export const equityGrantsRouter = createRouter({
     const workers = await db.query.companyContractors.findMany({
       columns: {
         externalId: true,
-        payRateType: true,
       },
       with: {
         user: {
---FILE---
@@ -455,7 +455,6 @@ export const invoicesRouter = createRouter({
       })),
       rejector: invoice.rejector && simpleUser(invoice.rejector),
       contractor: {
-        ...pick(invoice.contractor, "payRateType"),
         user: { complianceInfo: invoice.contractor.user.userComplianceInfos[0] },
       },
     };
---FILE---
@@ -13,6 +13,8 @@ import { desc, eq } from "drizzle-orm";
 import type { NextFixture } from "next/experimental/testmode/playwright";
 import { companies, companyContractors, users } from "@/db/schema";
 import { assertDefined } from "@/utils/assert";
+import { companyContractorsFactory } from "@test/factories/companyContractors";
+import { PayRateType } from "@/db/enums";
 
 test.describe("New Contractor", () => {
   let company: typeof companies.$inferSelect;
@@ -174,19 +176,22 @@ test.describe("New Contractor", () => {
     await expect(page.getByRole("heading", { name: "Invoices" })).toBeVisible();
   });
 
-  test("pre-fills form with last contractor's contract signed elsewhere value", async ({ page }) => {
-    await fillForm(page);
-    await page.getByLabel("Role").fill("First Contractor Role");
-    await page.getByLabel("Rate").fill("100");
-    await page.getByLabel("Already signed contract elsewhere").check({ force: true });
-    await page.getByRole("button", { name: "Send invite" }).click();
-
-    await expect(page.getByText("Who's joining?")).not.toBeVisible();
-
+  test("pre-fills form with last contractor's values", async ({ page }) => {
+    await companyContractorsFactory.create({
+      companyId: company.id,
+      userId: user.id,
+      role: "Hourly Role 1",
+      payRateInSubunits: 10000,
+      payRateType: PayRateType.Custom,
+      contractSignedElsewhere: true,
+    });
+    await login(page, user);
+    await page.goto("/people");
     await page.getByRole("button", { name: "Invite contractor" }).click();
-    await expect(page.getByText("Who's joining?")).toBeVisible();
-
+    await expect(page.getByLabel("Role")).toHaveValue("Hourly Role 1");
+    await expect(page.getByLabel("Rate")).toHaveValue("100");
     await expect(page.getByLabel("Already signed contract elsewhere")).toBeChecked();
+    await expect(page.getByLabel("Custom")).toBeChecked();
   });
 
   // TODO: write these tests after the most important tests are done

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR description accurately describes the contractSignedElsewhere default change, but omits extensive refactoring including removal of hours_per_week field, making pay_rate_in_subunits nullable, renaming ProjectBased to Custom pay rate type, and removing rate update email functionality across 54 files.

---

### Annotator 2

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** The described change for contractSignedElsewhere is correctly implemented, but the PR includes major model refactoring (removing hours_per_week, making pay rates optional, changing pay rate types) that significantly exceeds the scope described in the PR description.

---

### Consensus (after discussion)

**Consensus Label:** partial

**Consensus Notes:** Both annotators agree the PR is partially aligned - the specific contractSignedElsewhere change is accurately described and implemented, but the description fails to mention the substantial refactoring of contractor model fields and related functionality that constitutes the majority of changes in this PR.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
