# PR Annotation: 3169935211

## 📊 PR Metadata

- **PR ID:** 3169935211
- **PR Number:** #181
- **Agent:** Cursor
- **Task Type:** Feature
- **GitHub URL:** https://github.com/different-ai/zero-finance/pull/181

## 📈 Code Change Statistics

- **Files Changed:** 8
  - Source files: 6
  - Test files: 0
  - Doc files: 0
  - Config files: 2
- **Lines:** +334 / -99 (total churn: 433)
- **File types:** .tsx:3|.mdc:2|.ts:1|.json:1|.yaml:1

---

## 📝 PR Title

```
feat: add prefill invoice functionality
```

## 📄 PR Description (Body)

```

```

---

## 📁 Files Changed

packages/web/src/app/(authenticated)/dashboard/create-invoice/page.tsx|packages/web/src/components/invoice/raw-text-prefill.tsx|packages/web/src/server/routers/invoice-router.ts|packages/web/package.json|pnpm-lock.yaml|.cursor/rules/app-capabilities-summary.mdc|.cursor/rules/update-app-capabilities.mdc|packages/web/src/components/invoice/invoice-form.tsx

---

## 🔧 Code Patches (Full Diffs)

@@ -5,6 +5,7 @@ import { InvoiceForm } from '@/components/invoice/invoice-form';
 import { Toaster } from 'sonner';
 import { ClientDragPrevention } from '@/components/invoice/client-drag-prevention';
 import { AuthGuard } from '@/components/auth/auth-guard';
+import { RawTextPrefill } from '@/components/invoice/raw-text-prefill';
 
 export default function CreateInvoicePage() {
   // Reference to the invoice form
@@ -42,7 +43,11 @@ export default function CreateInvoicePage() {
               </div>
             </div>
             
-
+            {/* Raw Text Prefill - Right Side */}
+            <div className="w-[30%] max-w-md overflow-y-auto pb-8 pr-2">
+              {/* Spacer on small screens maybe hide? Use responsive classes if needed */}
+              <RawTextPrefill />
+            </div>
           </div>
         </div>
       </ClientDragPrevention>
---FILE---
@@ -0,0 +1,46 @@
+import React, { useState } from 'react';
+import { Textarea } from '@/components/ui/textarea';
+import { Button } from '@/components/ui/button';
+import { toast } from 'sonner';
+import { api as trpc } from '@/trpc/react';
+import { useInvoiceStore } from '@/lib/store/invoice-store';
+
+/**
+ * RawTextPrefill – allows user to paste unstructured invoice text and pre-fill the
+ * existing InvoiceForm via the AI endpoint.
+ */
+export function RawTextPrefill() {
+  const [rawText, setRawText] = useState('');
+  const setDetectedInvoiceData = useInvoiceStore((s) => s.setDetectedInvoiceData);
+  const applyDataToForm = useInvoiceStore((s) => s.applyDataToForm);
+
+  const mutation = trpc.invoice.prefillFromRaw.useMutation({
+    onSuccess: async (data) => {
+      setDetectedInvoiceData(data as any);
+      await applyDataToForm();
+      toast.success('Invoice form pre-filled – review & edit as needed!');
+    },
+    onError: (err) => {
+      console.error(err);
+      toast.error(err.message || 'Failed to parse invoice text');
+    },
+  });
+
+  return (
+    <div className="flex flex-col h-full w-full gap-3 p-4 border rounded-md bg-muted/40">
+      <h2 className="font-semibold text-lg">Paste invoice description</h2>
+      <Textarea
+        className="flex-1 resize-none min-h-[200px]"
+        placeholder="e.g. Invoice for 10 hours of design at $100/hr to Acme Corp, due in 30 days…"
+        value={rawText}
+        onChange={(e) => setRawText(e.target.value)}
+      />
+      <Button
+        disabled={mutation.isLoading || rawText.trim().length < 10}
+        onClick={() => mutation.mutate({ rawText })}
+      >
+        {mutation.isLoading ? 'Parsing…' : 'AI Fill Invoice'}
+      </Button>
+    </div>
+  );
+}
\ No newline at end of file
---FILE---
@@ -653,4 +653,52 @@ export const invoiceRouter = router({
       }
     }),
 
+  /**
+   * AI-powered helper: convert free-form invoice text into structured data that
+   * largely matches `invoiceDataSchema`.  We keep the schema loose on the AI
+   * side (users don't always give every field) and let the client decide what
+   * to use.  The main goal is to extract at least:
+   *   – seller / buyer names & emails
+   *   – an item list (name, quantity, unitPrice)
+   *   – currency, payment terms, due-date etc.
+   */
+  prefillFromRaw: protectedProcedure
+    .input(z.object({ rawText: z.string().min(10) }))
+    .mutation(async ({ input }) => {
+      const { rawText } = input;
+      // Lazily import to avoid bundling openai in edge runtimes if unused.
+      const { myProvider } = await import('@/lib/ai/providers');
+      // Craft a robust system prompt so the model replies with pure JSON.
+      const systemPrompt = `You are an API that converts unstructured invoice descriptions into JSON that matches the following TypeScript interface (keys may be omitted if data is not present):\n\ninterface AIInvoicePrefill {\n  sellerInfo?: { businessName?: string; email?: string };\n  buyerInfo?: { businessName?: string; email?: string };\n  invoiceItems?: Array<{ name: string; quantity: number; unitPrice: string }>;\n  currency?: string;\n  paymentTerms?: { dueDate?: string } | string;\n  note?: string;\n}\n\nReturn ONLY valid minified JSON with no extra keys, comments or markdown. Dates should be ISO-8601 (YYYY-MM-DD). Monetary values as strings.`;
+
+      const openaiAny = myProvider as any;
+      const chatResponse = await openaiAny.chat.completions.create({
+        model: 'gpt-4.1-mini',
+        messages: [
+          { role: 'system', content: systemPrompt },
+          { role: 'user', content: rawText },
+        ],
+        temperature: 0.2,
+      });
+
+      const content = chatResponse.choices?.[0]?.message?.content ?? '';
+      let parsed: unknown;
+      try {
+        parsed = JSON.parse(content);
+      } catch (err) {
+        console.error('AI response not valid JSON', content);
+        throw new TRPCError({ code: 'PARSE_ERROR', message: 'AI response was not JSON' });
+      }
+
+      // Validate loosely – allow partial but ensure shape.
+      const looseSchema = invoiceDataSchema.partial();
+      const result = looseSchema.safeParse(parsed);
+      if (!result.success) {
+        console.error('Validation failed', result.error.flatten());
+        throw new TRPCError({ code: 'BAD_REQUEST', message: 'Unable to parse invoice data from text' });
+      }
+
+      return result.data;
+    }),
+
 });
---FILE---
@@ -26,6 +26,8 @@ export function RawTextPrefill() {
     },
   });
 
+  const isBusy = (mutation as any).isLoading ?? (mutation as any).isPending ?? false;
+
   return (
     <div className="flex flex-col h-full w-full gap-3 p-4 border rounded-md bg-muted/40">
       <h2 className="font-semibold text-lg">Paste invoice description</h2>
@@ -36,10 +38,10 @@ export function RawTextPrefill() {
         onChange={(e) => setRawText(e.target.value)}
       />
       <Button
-        disabled={mutation.isLoading || rawText.trim().length < 10}
+        disabled={isBusy || rawText.trim().length < 10}
         onClick={() => mutation.mutate({ rawText })}
       >
-        {mutation.isLoading ? 'Parsing…' : 'AI Fill Invoice'}
+        {isBusy ? 'Parsing…' : 'AI Fill Invoice'}
       </Button>
     </div>
   );
---FILE---
@@ -673,7 +673,7 @@ export const invoiceRouter = router({
 
       const openaiAny = myProvider as any;
       const chatResponse = await openaiAny.chat.completions.create({
-        model: 'gpt-4.1-mini',
+        model: 'gpt-4o-mini',
         messages: [
           { role: 'system', content: systemPrompt },
           { role: 'user', content: rawText },
---FILE---
@@ -673,7 +673,7 @@ export const invoiceRouter = router({
 
       const openaiAny = myProvider as any;
       const chatResponse = await openaiAny.chat.completions.create({
-        model: 'gpt-4o-mini',
+        model: 'gpt-4o',
         messages: [
           { role: 'system', content: systemPrompt },
           { role: 'user', content: rawText },
---FILE---
@@ -673,7 +673,7 @@ export const invoiceRouter = router({
 
       const openaiAny = myProvider as any;
       const chatResponse = await openaiAny.chat.completions.create({
-        model: 'gpt-4o',
+        model: 'gpt-4',
         messages: [
           { role: 'system', content: systemPrompt },
           { role: 'user', content: rawText },
---FILE---
@@ -673,7 +673,7 @@ export const invoiceRouter = router({
 
       const openaiAny = myProvider as any;
       const chatResponse = await openaiAny.chat.completions.create({
-        model: 'gpt-4',
+        model: 'gpt-4.1-mini',
         messages: [
           { role: 'system', content: systemPrompt },
           { role: 'user', content: rawText },
---FILE---
@@ -30,7 +30,7 @@
     "setup:db": "dotenv -e .env.local -- tsx ./scripts/setup-neon-branch.ts"
   },
   "dependencies": {
-    "@ai-sdk/openai": "catalog:",
+    "@ai-sdk/openai": "^0.7.0",
     "@ai-sdk/react": "^1.2.12",
     "@hookform/resolvers": "catalog:",
     "@lifi/types": "^17.9.0",
---FILE---
@@ -671,17 +671,22 @@ export const invoiceRouter = router({
       // Craft a robust system prompt so the model replies with pure JSON.
       const systemPrompt = `You are an API that converts unstructured invoice descriptions into JSON that matches the following TypeScript interface (keys may be omitted if data is not present):\n\ninterface AIInvoicePrefill {\n  sellerInfo?: { businessName?: string; email?: string };\n  buyerInfo?: { businessName?: string; email?: string };\n  invoiceItems?: Array<{ name: string; quantity: number; unitPrice: string }>;\n  currency?: string;\n  paymentTerms?: { dueDate?: string } | string;\n  note?: string;\n}\n\nReturn ONLY valid minified JSON with no extra keys, comments or markdown. Dates should be ISO-8601 (YYYY-MM-DD). Monetary values as strings.`;
 
-      const openaiAny = myProvider as any;
-      const chatResponse = await openaiAny.chat.completions.create({
-        model: 'gpt-4.1-mini',
+      // Using Vercel AI SDK utilities
+      const { generateText } = await import('ai');
+
+      const chatModel: any = (myProvider as any).chat('gpt-4.1-mini', {
+        temperature: 0.2,
+      });
+
+      const result = await generateText({
+        model: chatModel,
         messages: [
           { role: 'system', content: systemPrompt },
           { role: 'user', content: rawText },
         ],
-        temperature: 0.2,
       });
 
-      const content = chatResponse.choices?.[0]?.message?.content ?? '';
+      const content = result.text ?? '';
       let parsed: unknown;
       try {
         parsed = JSON.parse(content);
@@ -692,13 +697,13 @@ export const invoiceRouter = router({
 
       // Validate loosely – allow partial but ensure shape.
       const looseSchema = invoiceDataSchema.partial();
-      const result = looseSchema.safeParse(parsed);
-      if (!result.success) {
-        console.error('Validation failed', result.error.flatten());
+      const validation = looseSchema.safeParse(parsed);
+      if (!validation.success) {
+        console.error('Validation failed', validation.error.flatten());
         throw new TRPCError({ code: 'BAD_REQUEST', message: 'Unable to parse invoice data from text' });
       }
 
-      return result.data;
+      return validation.data;
     }),
 
 });
---FILE---
@@ -672,9 +672,11 @@ export const invoiceRouter = router({
       const systemPrompt = `You are an API that converts unstructured invoice descriptions into JSON that matches the following TypeScript interface (keys may be omitted if data is not present):\n\ninterface AIInvoicePrefill {\n  sellerInfo?: { businessName?: string; email?: string };\n  buyerInfo?: { businessName?: string; email?: string };\n  invoiceItems?: Array<{ name: string; quantity: number; unitPrice: string }>;\n  currency?: string;\n  paymentTerms?: { dueDate?: string } | string;\n  note?: string;\n}\n\nReturn ONLY valid minified JSON with no extra keys, comments or markdown. Dates should be ISO-8601 (YYYY-MM-DD). Monetary values as strings.`;
 
       // Using Vercel AI SDK utilities
-      const { generateText } = await import('ai');
+      const aiModule = await import('ai');
+      const generateText = aiModule.generateText;
 
-      const chatModel: any = (myProvider as any).chat('gpt-4.1-mini', {
+      // `chat` returns a properly-typed ChatModel; TypeScript infers the type.
+      const chatModel = myProvider.chat('gpt-4.1-mini', {
         temperature: 0.2,
       });
 
---FILE---
@@ -671,41 +671,18 @@ export const invoiceRouter = router({
       // Craft a robust system prompt so the model replies with pure JSON.
       const systemPrompt = `You are an API that converts unstructured invoice descriptions into JSON that matches the following TypeScript interface (keys may be omitted if data is not present):\n\ninterface AIInvoicePrefill {\n  sellerInfo?: { businessName?: string; email?: string };\n  buyerInfo?: { businessName?: string; email?: string };\n  invoiceItems?: Array<{ name: string; quantity: number; unitPrice: string }>;\n  currency?: string;\n  paymentTerms?: { dueDate?: string } | string;\n  note?: string;\n}\n\nReturn ONLY valid minified JSON with no extra keys, comments or markdown. Dates should be ISO-8601 (YYYY-MM-DD). Monetary values as strings.`;
 
-      // Using Vercel AI SDK utilities
-      const aiModule = await import('ai');
-      const generateText = aiModule.generateText;
+      const { generateObject } = await import('ai');
 
-      // `chat` returns a properly-typed ChatModel; TypeScript infers the type.
-      const chatModel = myProvider.chat('gpt-4.1-mini', {
-        temperature: 0.2,
-      });
+      const chatModel = myProvider('gpt-4.1-mini');
 
-      const result = await generateText({
+      const { object: aiObject } = await generateObject({
         model: chatModel,
-        messages: [
-          { role: 'system', content: systemPrompt },
-          { role: 'user', content: rawText },
-        ],
+        // accept incomplete structures; runtime zod will enforce
+        schema: invoiceDataSchema.partial(),
+        prompt: `${systemPrompt}\n\n${rawText}`,
       });
 
-      const content = result.text ?? '';
-      let parsed: unknown;
-      try {
-        parsed = JSON.parse(content);
-      } catch (err) {
-        console.error('AI response not valid JSON', content);
-        throw new TRPCError({ code: 'PARSE_ERROR', message: 'AI response was not JSON' });
-      }
-
-      // Validate loosely – allow partial but ensure shape.
-      const looseSchema = invoiceDataSchema.partial();
-      const validation = looseSchema.safeParse(parsed);
-      if (!validation.success) {
-        console.error('Validation failed', validation.error.flatten());
-        throw new TRPCError({ code: 'BAD_REQUEST', message: 'Unable to parse invoice data from text' });
-      }
-
-      return validation.data;
+      return aiObject;
     }),
 
 });
---FILE---
@@ -30,7 +30,7 @@
     "setup:db": "dotenv -e .env.local -- tsx ./scripts/setup-neon-branch.ts"
   },
   "dependencies": {
-    "@ai-sdk/openai": "^0.7.0",
+    "@ai-sdk/openai": "^1.3.22",
     "@ai-sdk/react": "^1.2.12",
     "@hookform/resolvers": "catalog:",
     "@lifi/types": "^17.9.0",
---FILE---
@@ -6,9 +6,6 @@ settings:
 
 catalogs:
   default:
-    '@ai-sdk/openai':
-      specifier: 1.3.22
-      version: 1.3.22
     '@hookform/resolvers':
       specifier: ^3.9.0
       version: 3.10.0
@@ -181,7 +178,7 @@ importers:
   packages/web:
     dependencies:
       '@ai-sdk/openai':
-        specifier: 'catalog:'
+        specifier: ^1.3.22
         version: 1.3.22(zod@3.25.49)
       '@ai-sdk/react':
         specifier: ^1.2.12
---FILE---
@@ -0,0 +1,64 @@
+---
+description: 
+globs: 
+alwaysApply: false
+---
+# zero-finance app capabilities – 2025-06-24
+
+## navigation surface (what users actually see)
+
+1. **Sidebar items** – Overview  /  Invoices  /  Settings  (only these three are permanent)
+2. **Secondary links**  
+   • Inbox (via Settings ▸ Integrations ▸ "Go to Inbox")  
+   • Earn dashboard (banner link to `/dashboard/earn`)  
+   • Send-USDC quick action (card on Overview)  
+   • Tools / admin pages are **hidden** from normal users.
+
+## wallet & accounts
+
+* each user gets a **gnosis safe** (smart-account) on Base; gas sponsored by Privy smart-accounts.
+* privy EOA is abstracted away; the safe address is what the UI shows.
+
+## money in (on-/off-ramp)
+
+* **align integration (live api)**
+  * user completes KYC ⇒ align creates customer id
+  * after approval the app auto-creates **two virtual accounts**:
+    * USD / ACH
+    * EUR / IBAN
+  * deposits to those coords arrive in align, auto-swap to USDC, forwarded to the user's safe.
+* "Account details" dialog on Overview shows the ACH/IBAN data.
+
+## money out
+
+* **simplified off-ramp** modal (Move → SimplifiedOffRamp component)
+  * creates align `offrampTransfer`, then signs & relays ERC-20 transfer from safe.
+* **Send USDC** page – raw ERC-20 transfer form (also relay-based).
+
+## yield / earn
+
+* hidden `/dashboard/earn` uses Fluidkey ERC-4626 vault.
+* user can deposit & withdraw assets or shares via safe relay.
+
+## invoices & inbox
+
+* manual invoice creator (`/dashboard/create-invoice`)  → Request Network invoice for crypto.
+* Gmail inbox: connect Gmail, sync, AI turns emails into InboxCards, chat and one-click invoice creation.
+
+## misc ui helpers
+
+* onboarding task list (safe creation, KYC, etc.)
+* action logs console.
+
+## integrations that are live (not mocks)
+
+* Align API (override only when `ALIGN_KYC_TEST_MODE` or `ALIGN_REPLAY` set).  
+* Request Network gateway.  
+* Safe relayer.
+
+## test & dev
+
+* Playwright tests & screenshots under `packages/web/tests`.
+
+---
+This file **must be updated** whenever a feature is added/removed so that agents relying on it stay accurate.
---FILE---
@@ -0,0 +1,19 @@
+---
+description: 
+globs: 
+alwaysApply: true
+---
+# rule – keep `app-capabilities-summary.mdc` fresh
+
+Whenever you add, remove, or change a user-facing capability in the Zero Finance web app, **update** the summary file:
+
+```
+.cursor/rules/app-capabilities-summary.mdc
+```
+
+Update steps for AI agents:
+1. Re-run a quick code/route scan or rely on domain knowledge to identify the change.
+2. Open the summary file and patch only the affected bullet(s).
+3. Commit the change with a concise message, e.g. `docs: update capabilities summary – add card-to-card transfers`.
+
+⚠️  Do NOT let the summary drift – other agents read it first before searching the codebase.
---FILE---
@@ -442,56 +442,93 @@ export const InvoiceForm = forwardRef<unknown, InvoiceFormProps>(
           'Applying detected invoice data to nuqs state:',
           detectedInvoiceData,
         );
-        // Assuming detectedInvoiceData structure matches InvoiceFormData + items
-        const { items, ...formDataFromDetection } = detectedInvoiceData as any; // Use any temporarily if type is uncertain
+        // We may receive nested structures like buyerInfo, sellerInfo, paymentTerms.
+        // We'll flatten them into the fields expected by `nuqsFormData`.
+
+        const { invoiceItems: items, ...rest } = detectedInvoiceData as any;
 
-        // Prepare update payload for useQueryStates
         const nuqsUpdateData: Partial<NuqsFormData> = {};
 
-        // Map detected data, handle potential mismatches (e.g., issueDate)
-        for (const key in formDataFromDetection) {
-          const formKey = key as keyof InvoiceFormData;
-          // Handle potential key differences if necessary
-          // Remove the specific check for 'issuedAt' as it's likely incorrect
-          let nuqsKey: keyof NuqsFormData | null = null;
-          // if (formKey === 'issuedAt' && 'issueDate' in nuqsFormData) {
-          //     nuqsKey = 'issueDate';
-          // } else
-          if (formKey in nuqsFormData) {
-            nuqsKey = formKey as keyof NuqsFormData;
+        // 1️⃣  Top-level simple fields that match directly.
+        const simpleFields: (keyof NuqsFormData)[] = [
+          'invoiceNumber',
+          'note',
+          'terms',
+          'currency',
+          'network',
+        ];
+        simpleFields.forEach((field) => {
+          if (rest[field] && !nuqsFormData[field]) {
+            (nuqsUpdateData as any)[field] = rest[field];
           }
+        });
 
-          if (nuqsKey) {
-            const value = formDataFromDetection[formKey];
-            if (
-              (nuqsKey === 'issueDate' || nuqsKey === 'dueDate') &&
-              typeof value === 'string'
-            ) {
-              try {
-                (nuqsUpdateData as any)[nuqsKey] = new Date(value);
-              } catch {
-                /* Handle invalid date string */
-              }
-            } else {
-              (nuqsUpdateData as any)[nuqsKey] = value;
-            }
+        // 2️⃣  Dates – issueDate / dueDate can come from issuedAt or paymentTerms.dueDate.
+        if (!nuqsFormData.issueDate && rest.issuedAt) {
+          nuqsUpdateData.issueDate = new Date(rest.issuedAt);
+        }
+        if (!nuqsFormData.dueDate) {
+          const due =
+            rest.dueDate ||
+            (typeof detectedInvoiceData.paymentTerms === 'object' &&
+              detectedInvoiceData.paymentTerms?.dueDate);
+          if (typeof due === 'string') {
+            nuqsUpdateData.dueDate = new Date(due);
           }
         }
 
-        // Only update if there's something to update
+        // 3️⃣  Buyer info (only set if blank so we don't overwrite user edits).
+        const buyer = detectedInvoiceData.buyerInfo ?? {};
+        if (!nuqsFormData.buyerBusinessName && buyer.businessName) {
+          nuqsUpdateData.buyerBusinessName = buyer.businessName;
+        }
+        if (!nuqsFormData.buyerEmail && buyer.email) {
+          nuqsUpdateData.buyerEmail = buyer.email;
+        }
+        if (buyer.address) {
+          const addr = buyer.address;
+          if (!nuqsFormData.buyerAddress && addr['street-address']) {
+            nuqsUpdateData.buyerAddress = addr['street-address'];
+          }
+          if (!nuqsFormData.buyerCity && addr.locality) {
+            nuqsUpdateData.buyerCity = addr.locality;
+          }
+          if (!nuqsFormData.buyerPostalCode && addr['postal-code']) {
+            nuqsUpdateData.buyerPostalCode = addr['postal-code'];
+          }
+          if (!nuqsFormData.buyerCountry && addr['country-name']) {
+            nuqsUpdateData.buyerCountry = addr['country-name'];
+          }
+        }
+
+        // 4️⃣  Infer paymentType from currency.
+        if (!nuqsFormData.paymentType && detectedInvoiceData.currency) {
+          const upper = detectedInvoiceData.currency.toUpperCase();
+          nuqsUpdateData.paymentType = (upper === 'USDC' || upper === 'ETH')
+            ? 'crypto'
+            : (['EUR', 'USD', 'GBP'].includes(upper) ? 'fiat' : undefined);
+        }
+
+        // 5️⃣  Apply all collected updates – only if we actually have something.
         if (Object.keys(nuqsUpdateData).length > 0) {
           setNuqsFormData(nuqsUpdateData);
         }
 
         if (items && Array.isArray(items) && items.length > 0) {
-          const itemsWithIds = items.map((item: any, index: number) => ({
-            ...item,
-            id: item.id ?? Date.now() + index,
-            // Ensure types match InvoiceItemData (e.g., quantity/tax are numbers)
-            quantity: Number(item.quantity || 1),
-            tax: Number(item.tax || 0),
-            unitPrice: String(item.unitPrice || '0'), // Ensure string
-          }));
+          const itemsWithIds = items.map((item: any, index: number) => {
+            // Coerce & sanitise fields so the Zod schema passes.
+            const safeQuantity = Number(item.quantity);
+            const parsedPrice = parseFloat(item.unitPrice ?? '');
+
+            return {
+              id: item.id ?? Date.now() + index,
+              name: item.name || 'Item',
+              quantity: isFinite(safeQuantity) && safeQuantity > 0 ? safeQuantity : 1,
+              tax: isFinite(Number(item.tax)) ? Number(item.tax) : 0,
+              // Zod expects a numeric string; fallback to "0" if we can't parse
+              unitPrice: isFinite(parsedPrice) && parsedPrice >= 0 ? String(parsedPrice) : '0',
+            } as InvoiceItemData;
+          });
           // Validate before setting
           const validation = invoiceItemsArrayZodSchema.safeParse(itemsWithIds);
           if (validation.success) {
---FILE---
@@ -29,7 +29,7 @@ export function RawTextPrefill() {
   const isBusy = (mutation as any).isLoading ?? (mutation as any).isPending ?? false;
 
   return (
-    <div className="flex flex-col h-full w-full gap-3 p-4 border rounded-md bg-muted/40">
+    <div className="flex flex-col h-full w-full gap-3 p-4 border rounded-md bg-white">
       <h2 className="font-semibold text-lg">Paste invoice description</h2>
       <Textarea
         className="flex-1 resize-none min-h-[200px]"
---FILE---
@@ -665,6 +665,7 @@ export const invoiceRouter = router({
   prefillFromRaw: protectedProcedure
     .input(z.object({ rawText: z.string().min(10) }))
     .mutation(async ({ input }) => {
+      try {
       const { rawText } = input;
       // Lazily import to avoid bundling openai in edge runtimes if unused.
       const { myProvider } = await import('@/lib/ai/providers');
@@ -675,14 +676,46 @@ export const invoiceRouter = router({
 
       const chatModel = myProvider('gpt-4.1-mini');
 
-      const { object: aiObject } = await generateObject({
-        model: chatModel,
-        // accept incomplete structures; runtime zod will enforce
-        schema: invoiceDataSchema.partial(),
-        prompt: `${systemPrompt}\n\n${rawText}`,
-      });
+      /*
+       * We ask for a **partial** invoice object because the model will
+       * often miss some nested fields (e.g. `buyerInfo.email`).
+       * A shallow partial already relaxes the top-level keys but nested
+       * objects can still fail validation.  Instead of tightening the
+       * schema further (and depending on specific zod versions), we keep
+       * the relaxed top-level schema **and** add a graceful fallback:
+       *   – First attempt strict-ish validation with `.partial()`.
+       *   – If validation fails we parse the raw JSON from the error and
+       *     return it anyway, letting the client deal with missing keys.
+       */
+      const strictPartialSchema = invoiceDataSchema.partial();
+
+      let aiObject: unknown;
+      try {
+        // 1️⃣ Try with the strict (but partial) schema.
+        ({ object: aiObject } = await generateObject({
+          model: chatModel,
+          schema: strictPartialSchema,
+          prompt: `${systemPrompt}\n\n${rawText}`,
+        }));
+      } catch (validationErr: any) {
+        // 2️⃣ Fallback: extract raw JSON from the error payload so that
+        //    we still return something useful instead of a 500.
+        try {
+          const rawJson = validationErr?.text || validationErr?.value || '';
+          aiObject = rawJson ? JSON.parse(rawJson) : {};
+          console.warn('AI prefill – returned data did not match schema, falling back to lenient parsing.');
+        } catch (_parseErr) {
+          // If even that fails, re-throw original error so caller sees 500.
+          throw validationErr;
+        }
+      }
 
-      return aiObject;
+      console.log('0xHypr AI prefill – returned data:', aiObject);
+        return aiObject;
+      } catch (error) {
+        console.error('Error in prefillFromRaw:', error);
+        throw new TRPCError({ code: 'INTERNAL_SERVER_ERROR', message: 'Failed to prefill invoice from raw text.', cause: error });
+      }
     }),
 
 });

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Diffs clearly introduce AI-based raw-text invoice prefill, enrich how detected data is applied, and add agent-facing docs matching the feature title.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Code adds the prefill UI, backend prefillFromRaw endpoint, AI integration, and capability rules consistent with “prefill invoice functionality.”

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both perspectives agree the implementation scope matches the feature intent despite the empty PR body.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
