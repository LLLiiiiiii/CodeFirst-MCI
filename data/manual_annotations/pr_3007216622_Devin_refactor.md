# PR Annotation: 3007216622

## 📊 PR Metadata

- **PR ID:** 3007216622
- **PR Number:** #167
- **Agent:** Devin
- **Task Type:** Refactor
- **GitHub URL:** https://github.com/antiwork/flexile/pull/167

## 📈 Code Change Statistics

- **Files Changed:** 43
  - Source files: 30
  - Test files: 10
  - Doc files: 0
  - Config files: 3
- **Lines:** +2699 / -1825 (total churn: 4524)
- **File types:** .tsx:21|.ts:16|.rb:2|.json:2|.css:1

---

## 📝 PR Title

```
Migrate equity grants form to Shadcn form components
```

## 📄 PR Description (Body)

```
Migrated the equity grants form to use Shadcn form components with Zod validation, replacing the custom validation with invalidFieldAttrs.

- Created a comprehensive Zod schema that captures all the validation rules from the original implementation
- Maintained the same form fields, layout, and features
- Replaced custom Input, NumberInput, and Select components with Shadcn equivalents
- Implemented form submission using useForm and handleSubmit
- Preserved all conditional logic for field visibility and validation

Link to Devin run: https://app.devin.ai/sessions/227b9d7964964856af552f2151322966
Requested by: maya@elf.dev

```

---

## 📁 Files Changed

apps/next/app/companies/[companyId]/administrator/equity_grants/new/page.tsx|apps/next/app/administrator/settings/QuickbooksIntegration.tsx|apps/next/app/companies/[companyId]/administrator/onboarding/details/index.tsx|apps/next/app/document_templates/TemplateSelector.tsx|apps/next/app/document_templates/[id]/page.tsx|apps/next/app/document_templates/page.tsx|apps/next/app/documents/Layout.tsx|apps/next/app/documents/page.tsx|apps/next/app/equity/grants/page.tsx|apps/next/app/globals.css|apps/next/app/invoices/Edit.tsx|apps/next/app/people/[id]/page.tsx|apps/next/app/roles/Selector.tsx|apps/next/app/settings/payouts/BankAccountModal.tsx|apps/next/components/ComboBox.tsx|apps/next/components/DataTable.tsx|apps/next/components/Input.tsx|apps/next/components/ui/button.tsx|apps/next/components/ui/dropdown-menu.tsx|apps/next/components/ui/table.tsx|apps/next/trpc/routes/documents/index.ts|apps/rails/package.json|e2e/helpers/bankAccountOnboarding.ts|e2e/helpers/index.ts|e2e/index.ts|e2e/tests/company/administrator/edit-contractor.spec.ts|e2e/tests/company/administrator/investor-details.spec.ts|e2e/tests/company/administrator/new-contract.spec.ts|e2e/tests/company/administrator/onboarding/details.spec.ts|e2e/tests/company/contractor/multiple-companies.spec.ts|e2e/tests/company/contractor/onboarding/bank-account.spec.ts|e2e/tests/company/document_templates.spec.ts|e2e/tests/company/investor/onboarding/bank-account.spec.ts|package.json|pnpm-lock.yaml|apps/next/components/ui/input.tsx|apps/next/db/enums.ts|apps/next/db/schema.ts|apps/next/trpc/routes/equityGrants.ts|apps/next/components/NumberInput.tsx|e2e/tests/company/equity/grants.spec.ts|apps/rails/app/serializers/quickbooks/payment_serializer.rb|apps/rails/spec/models/payment_spec.rb

---

## 🔧 Code Patches (Full Diffs)

@@ -1,68 +1,213 @@
 "use client";
 
-import { useMutation } from "@tanstack/react-query";
+import { zodResolver } from "@hookform/resolvers/zod";
 import Link from "next/link";
 import { useRouter } from "next/navigation";
-import { useEffect, useMemo, useRef, useState } from "react";
+import { useEffect, useMemo } from "react";
+import { useForm } from "react-hook-form";
 import { z } from "zod";
 import { optionGrantTypeDisplayNames, relationshipDisplayNames, vestingTriggerDisplayNames } from "@/app/equity/grants";
+import ComboBox from "@/components/ComboBox";
 import FormSection from "@/components/FormSection";
-import Input from "@/components/Input";
 import MainLayout from "@/components/layouts/Main";
-import MutationButton from "@/components/MutationButton";
-import NumberInput from "@/components/NumberInput";
-import Select from "@/components/Select";
 import { Button } from "@/components/ui/button";
 import { CardContent } from "@/components/ui/card";
+import { Form, FormControl, FormDescription, FormField, FormItem, FormLabel, FormMessage } from "@/components/ui/form";
+import { Input } from "@/components/ui/input";
 import { useCurrentCompany } from "@/global";
 import { trpc } from "@/trpc/client";
 import { assertDefined } from "@/utils/assert";
 
 const MAX_VESTING_DURATION_IN_MONTHS = 120;
 
-const fieldAttributeName = z.enum([
-  "contractor",
-  "option_pool",
-  "number_of_shares",
-  "issue_date_relationship",
-  "option_grant_type",
-  "expires_at",
-  "vesting_commencement_date",
-  "vesting_trigger",
-  "vesting_schedule_id",
-  "total_vesting_duration_months",
-  "cliff_duration_months",
-  "vesting_frequency_months",
-  "voluntary_termination_exercise_months",
-  "involuntary_termination_exercise_months",
-  "termination_with_cause_exercise_months",
-  "death_exercise_months",
-  "disability_exercise_months",
-  "retirement_exercise_months",
-]);
-type FieldAttributeName = z.infer<typeof fieldAttributeName>;
-
-type ErrorInfo = { error: string; attribute_name: FieldAttributeName | null };
-
-const invalidFieldAttrs = (name: FieldAttributeName, errorInfo: ErrorInfo | null, defaultHelp?: string) => {
-  const invalid = errorInfo?.attribute_name === name;
-  const help = invalid ? errorInfo.error : defaultHelp;
-
-  return { invalid, help };
-};
-
-type IssueDateRelationship = keyof typeof relationshipDisplayNames;
-type OptionGrantType = keyof typeof optionGrantTypeDisplayNames;
-type VestingTrigger = keyof typeof vestingTriggerDisplayNames;
+// type IssueDateRelationship = keyof typeof relationshipDisplayNames;
+// type OptionGrantType = keyof typeof optionGrantTypeDisplayNames;
+// type VestingTrigger = keyof typeof vestingTriggerDisplayNames;
 
 const vestingFrequencyOptions = [
   { label: "Monthly", value: "1" },
   { label: "Quarterly", value: "3" },
   { label: "Annually", value: "12" },
 ];
 
-const isLiteralValue = <T extends string>(value: string, literalValues: Record<T, unknown>): value is T =>
-  value in literalValues;
+const relationshipKeys = Object.keys(relationshipDisplayNames) as Array<keyof typeof relationshipDisplayNames>;
+const optionGrantTypeKeys = Object.keys(optionGrantTypeDisplayNames) as Array<keyof typeof optionGrantTypeDisplayNames>;
+const vestingTriggerKeys = Object.keys(vestingTriggerDisplayNames) as Array<keyof typeof vestingTriggerDisplayNames>;
+
+const formSchema = z.object({
+  contractor: z.string().min(1, "Must be present."),
+  option_pool: z.string().min(1, "Must be present."),
+  number_of_shares: z.number().gt(0, "Must be present and greater than 0."),
+  issue_date_relationship: z.enum(relationshipKeys, {
+    required_error: "Must be present.",
+  }),
+  option_grant_type: z.enum(optionGrantTypeKeys, {
+    required_error: "Must be present.",
+  }),
+  expires_at: z.number().min(0, "Must be present and greater than or equal to 0."),
+  vesting_trigger: z.enum(vestingTriggerKeys, {
+    required_error: "Must be present.",
+  }),
+  vesting_schedule_id: z.string().optional(),
+  vesting_commencement_date: z.string().optional(),
+  total_vesting_duration_months: z.number().nullable(),
+  cliff_duration_months: z.number().nullable(),
+  vesting_frequency_months: z.string().nullable(),
+  voluntary_termination_exercise_months: z.number().min(0, "Must be present and greater than or equal to 0."),
+  involuntary_termination_exercise_months: z.number().min(0, "Must be present and greater than or equal to 0."),
+  termination_with_cause_exercise_months: z.number().min(0, "Must be present and greater than or equal to 0."),
+  death_exercise_months: z.number().min(0, "Must be present and greater than or equal to 0."),
+  disability_exercise_months: z.number().min(0, "Must be present and greater than or equal to 0."),
+  retirement_exercise_months: z.number().min(0, "Must be present and greater than or equal to 0."),
+});
+
+interface OptionPool {
+  id: string;
+  name: string;
+  availableShares: number;
+}
+
+type FormValues = z.infer<typeof formSchema>;
+
+interface FormContext {
+  optionPools: OptionPool[];
+}
+
+const formSchemaWithRefinements = formSchema
+  .refine(
+    (data, ctx) => {
+      const context = ctx as unknown as FormContext;
+      const optionPool = data.option_pool 
+        ? context.optionPools?.find((pool) => pool.id === data.option_pool) 
+        : undefined;
+
+      return !optionPool || optionPool.availableShares >= data.number_of_shares;
+    },
+    {
+      message: "Not enough shares available in the option pool to create a grant with this number of options.",
+      path: ["number_of_shares"],
+    },
+  )
+  .refine(
+    (data) =>
+      data.option_grant_type !== "iso" ||
+      data.issue_date_relationship === "employee" ||
+      data.issue_date_relationship === "founder",
+    {
+      message: "ISOs can only be issued to employees or founders.",
+      path: ["option_grant_type"],
+    },
+  )
+  .refine(
+    (data) => {
+      if (data.vesting_trigger === "scheduled") {
+        return !!data.vesting_schedule_id;
+      }
+      return true;
+    },
+    {
+      message: "Must be present.",
+      path: ["vesting_schedule_id"],
+    },
+  )
+  .refine(
+    (data) => {
+      if (data.vesting_trigger === "scheduled") {
+        return !!data.vesting_commencement_date;
+      }
+      return true;
+    },
+    {
+      message: "Must be present.",
+      path: ["vesting_commencement_date"],
+    },
+  )
+  .refine(
+    (data) => {
+      if (data.vesting_trigger === "scheduled" && data.vesting_schedule_id === "custom") {
+        return !!data.total_vesting_duration_months && data.total_vesting_duration_months > 0;
+      }
+      return true;
+    },
+    {
+      message: "Must be present and greater than 0.",
+      path: ["total_vesting_duration_months"],
+    },
+  )
+  .refine(
+    (data) => {
+      if (
+        data.vesting_trigger === "scheduled" &&
+        data.vesting_schedule_id === "custom" &&
+        data.total_vesting_duration_months
+      ) {
+        return data.total_vesting_duration_months <= MAX_VESTING_DURATION_IN_MONTHS;
+      }
+      return true;
+    },
+    {
+      message: `Must not be more than ${MAX_VESTING_DURATION_IN_MONTHS} months (${MAX_VESTING_DURATION_IN_MONTHS / 12} years).`,
+      path: ["total_vesting_duration_months"],
+    },
+  )
+  .refine(
+    (data) => {
+      if (data.vesting_trigger === "scheduled" && data.vesting_schedule_id === "custom") {
+        return data.cliff_duration_months !== null && data.cliff_duration_months >= 0;
+      }
+      return true;
+    },
+    {
+      message: "Must be present and greater than or equal to 0.",
+      path: ["cliff_duration_months"],
+    },
+  )
+  .refine(
+    (data) => {
+      if (
+        data.vesting_trigger === "scheduled" &&
+        data.vesting_schedule_id === "custom" &&
+        data.cliff_duration_months !== null &&
+        data.total_vesting_duration_months !== null
+      ) {
+        return data.cliff_duration_months < data.total_vesting_duration_months;
+      }
+      return true;
+    },
+    {
+      message: "Must be less than total vesting duration.",
+      path: ["cliff_duration_months"],
+    },
+  )
+  .refine(
+    (data) => {
+      if (data.vesting_trigger === "scheduled" && data.vesting_schedule_id === "custom") {
+        return !!data.vesting_frequency_months;
+      }
+      return true;
+    },
+    {
+      message: "Must be present.",
+      path: ["vesting_frequency_months"],
+    },
+  )
+  .refine(
+    (data) => {
+      if (
+        data.vesting_trigger === "scheduled" &&
+        data.vesting_schedule_id === "custom" &&
+        data.vesting_frequency_months &&
+        data.total_vesting_duration_months
+      ) {
+        return Number(data.vesting_frequency_months) <= data.total_vesting_duration_months;
+      }
+      return true;
+    },
+    {
+      message: "Must be less than total vesting duration.",
+      path: ["vesting_frequency_months"],
+    },
+  );
 
 export default function NewEquityGrant() {
   const today = assertDefined(new Date().toISOString().split("T")[0]);
@@ -72,6 +217,7 @@ export default function NewEquityGrant() {
   const [data] = trpc.equityGrants.new.useSuspenseQuery({
     companyId: company.id,
   });
+
   const recipientOptions = useMemo(
     () =>
       data.workers
@@ -95,300 +241,92 @@ export default function NewEquityGrant() {
     { label: "Custom", value: "custom" },
   ];
 
-  const [recipientId, setRecipientId] = useState<string | undefined>();
-  const [optionPoolId, setOptionPoolId] = useState(data.optionPools.length === 1 ? data.optionPools[0]?.id : undefined);
-  const optionPool = data.optionPools.find((pool) => pool.id === optionPoolId);
-  const [numberOfShares, setNumberOfShares] = useState<number | null>(null);
-  const [issueDateRelationship, setIssueDateRelationship] = useState<IssueDateRelationship | undefined>();
-  const [grantType, setGrantType] = useState<OptionGrantType>("nso");
-  const [expiryInMonths, setExpiryInMonths] = useState<number | null>(null);
-  const [vestingTrigger, setVestingTrigger] = useState<VestingTrigger | undefined>();
-  const [vestingScheduleId, setVestingScheduleId] = useState<string | undefined>();
-  const [vestingCommencementDate, setVestingCommencementDate] = useState(today);
-  const [totalVestingDurationMonths, setTotalVestingDurationMonths] = useState<number | null>(null);
-  const [cliffDurationMonths, setCliffDurationMonths] = useState<number | null>(null);
-  const [vestingFrequencyMonths, setVestingFrequencyMonths] = useState<string | null>(null);
-  const [voluntaryTerminationExercisePeriodInMonths, setVoluntaryTerminationExercisePeriodInMonths] = useState<
-    number | null
-  >(null);
-  const [involuntaryTerminationExercisePeriodInMonths, setInvoluntaryTerminationExercisePeriodInMonths] = useState<
-    number | null
-  >(null);
-  const [terminationWithCauseExercisePeriodInMonths, setTerminationWithCauseExercisePeriodInMonths] = useState<
-    number | null
-  >(null);
-  const [deathExercisePeriodInMonths, setDeathExercisePeriodInMonths] = useState<number | null>(null);
-  const [disabilityExercisePeriodInMonths, setDisabilityExercisePeriodInMonths] = useState<number | null>(null);
-  const [retirementExercisePeriodInMonths, setRetirementExercisePeriodInMonths] = useState<number | null>(null);
-
-  const [errorInfo, setErrorInfo] = useState<ErrorInfo | null>(null);
-
-  const recipientRef = useRef<HTMLSelectElement>(null);
-  const optionPoolRef = useRef<HTMLSelectElement>(null);
-  const numberOfSharesRef = useRef<HTMLInputElement>(null);
-  const relationshipRef = useRef<HTMLSelectElement>(null);
-  const grantTypeRef = useRef<HTMLSelectElement>(null);
-  const expiryRef = useRef<HTMLInputElement>(null);
-  const vestingTriggerRef = useRef<HTMLSelectElement>(null);
-  const vestingScheduleRef = useRef<HTMLSelectElement>(null);
-  const vestingCommencementRef = useRef<HTMLInputElement>(null);
-  const totalVestingDurationRef = useRef<HTMLInputElement>(null);
-  const cliffDurationRef = useRef<HTMLInputElement>(null);
-  const vestingFrequencyRef = useRef<HTMLSelectElement>(null);
-  const voluntaryTerminationRef = useRef<HTMLInputElement>(null);
-  const involuntaryTerminationRef = useRef<HTMLInputElement>(null);
-  const terminationWithCauseRef = useRef<HTMLInputElement>(null);
-  const deathExerciseRef = useRef<HTMLInputElement>(null);
-  const disabilityExerciseRef = useRef<HTMLInputElement>(null);
-  const retirementExerciseRef = useRef<HTMLInputElement>(null);
+  const form = useForm<FormValues>({
+    resolver: zodResolver(formSchemaWithRefinements),
+    defaultValues: {
+      contractor: "",
+      option_pool: data.optionPools.length === 1 ? data.optionPools[0]?.id : "",
+      number_of_shares: 0,
+      issue_date_relationship: undefined,
+      option_grant_type: "nso",
+      expires_at: null,
+      vesting_trigger: undefined,
+      vesting_schedule_id: undefined,
+      vesting_commencement_date: today,
+      total_vesting_duration_months: null,
+      cliff_duration_months: null,
+      vesting_frequency_months: null,
+      voluntary_termination_exercise_months: null,
+      involuntary_termination_exercise_months: null,
+      termination_with_cause_exercise_months: null,
+      death_exercise_months: null,
+      disability_exercise_months: null,
+      retirement_exercise_months: null,
+    },
+    context: {
+      optionPools: data.optionPools,
+    },
+  });
+
+  const recipientId = form.watch("contractor");
+  const optionPoolId = form.watch("option_pool");
+  const issueDateRelationship = form.watch("issue_date_relationship");
+  const grantType = form.watch("option_grant_type");
+  const vestingTrigger = form.watch("vesting_trigger");
+  const vestingScheduleId = form.watch("vesting_schedule_id");
 
+  const optionPool = data.optionPools.find((pool) => pool.id === optionPoolId);
   const recipient = data.workers.find(({ id }) => id === recipientId);
+
   useEffect(() => {
     if (!recipientId) return;
 
     if (recipient?.salaried) {
-      setGrantType("iso");
-      setIssueDateRelationship("employee");
+      form.setValue("option_grant_type", "iso");
+      form.setValue("issue_date_relationship", "employee");
     } else {
       const lastGrant = recipient?.lastGrant;
-      setGrantType(lastGrant?.optionGrantType ?? "nso");
-      setIssueDateRelationship(lastGrant?.issueDateRelationship);
+      form.setValue("option_grant_type", lastGrant?.optionGrantType ?? "nso");
+      form.setValue("issue_date_relationship", lastGrant?.issueDateRelationship);
     }
-  }, [recipientId]);
+  }, [recipientId, recipient, form]);
 
   useEffect(() => {
     if (!optionPool) return;
 
-    setExpiryInMonths(optionPool.defaultOptionExpiryMonths);
-    setVoluntaryTerminationExercisePeriodInMonths(optionPool.voluntaryTerminationExerciseMonths);
-    setInvoluntaryTerminationExercisePeriodInMonths(optionPool.involuntaryTerminationExerciseMonths);
-    setTerminationWithCauseExercisePeriodInMonths(optionPool.terminationWithCauseExerciseMonths);
-    setDeathExercisePeriodInMonths(optionPool.deathExerciseMonths);
-    setDisabilityExercisePeriodInMonths(optionPool.disabilityExerciseMonths);
-    setRetirementExercisePeriodInMonths(optionPool.retirementExerciseMonths);
-  }, [optionPoolId]);
+    form.setValue("expires_at", optionPool.defaultOptionExpiryMonths);
+    form.setValue("voluntary_termination_exercise_months", optionPool.voluntaryTerminationExerciseMonths);
+    form.setValue("involuntary_termination_exercise_months", optionPool.involuntaryTerminationExerciseMonths);
+    form.setValue("termination_with_cause_exercise_months", optionPool.terminationWithCauseExerciseMonths);
+    form.setValue("death_exercise_months", optionPool.deathExerciseMonths);
+    form.setValue("disability_exercise_months", optionPool.disabilityExerciseMonths);
+    form.setValue("retirement_exercise_months", optionPool.retirementExerciseMonths);
+  }, [optionPoolId, optionPool, form]);
 
   useEffect(() => {
-    setVestingTrigger(
+    form.setValue(
+      "vesting_trigger",
       !issueDateRelationship
         ? undefined
         : issueDateRelationship === "employee" || issueDateRelationship === "founder"
           ? "scheduled"
           : "invoice_paid",
     );
-  }, [issueDateRelationship]);
+  }, [issueDateRelationship, form]);
 
   useEffect(() => {
     if (vestingTrigger !== "scheduled") {
-      setVestingScheduleId(undefined);
+      form.setValue("vesting_schedule_id", undefined);
     }
-  }, [vestingTrigger]);
+  }, [vestingTrigger, form]);
 
   useEffect(() => {
     if (vestingScheduleId !== "custom") {
-      setTotalVestingDurationMonths(null);
-      setCliffDurationMonths(null);
-      setVestingFrequencyMonths(null);
-    }
-  }, [vestingScheduleId]);
-
-  useEffect(
-    () => setErrorInfo(null),
-    [
-      recipientId,
-      optionPoolId,
-      numberOfShares,
-      issueDateRelationship,
-      grantType,
-      expiryInMonths,
-      vestingTrigger,
-      vestingScheduleId,
-      vestingCommencementDate,
-      totalVestingDurationMonths,
-      cliffDurationMonths,
-      vestingFrequencyMonths,
-      voluntaryTerminationExercisePeriodInMonths,
-      involuntaryTerminationExercisePeriodInMonths,
-      terminationWithCauseExercisePeriodInMonths,
-      deathExercisePeriodInMonths,
-      disabilityExercisePeriodInMonths,
-      retirementExercisePeriodInMonths,
-    ],
-  );
-
-  const validate = () => {
-    if (!recipientId) {
-      setErrorInfo({ error: "Must be present.", attribute_name: "contractor" });
-      recipientRef.current?.focus();
-      return false;
-    }
-
-    if (!optionPoolId) {
-      setErrorInfo({ error: "Must be present.", attribute_name: "option_pool" });
-      optionPoolRef.current?.focus();
-      return false;
-    }
-
-    if (!numberOfShares || numberOfShares <= 0) {
-      setErrorInfo({ error: "Must be present and greater than 0.", attribute_name: "number_of_shares" });
-      numberOfSharesRef.current?.focus();
-      return false;
-    }
-
-    if (optionPool && optionPool.availableShares < numberOfShares) {
-      setErrorInfo({
-        error: `Not enough shares available in the option pool "${optionPool.name}" to create a grant with this number of options.`,
-        attribute_name: "number_of_shares",
-      });
-      numberOfSharesRef.current?.focus();
-      return false;
-    }
-
-    if (!issueDateRelationship) {
-      setErrorInfo({ error: "Must be present.", attribute_name: "issue_date_relationship" });
-      relationshipRef.current?.focus();
-      return false;
+      form.setValue("total_vesting_duration_months", null);
+      form.setValue("cliff_duration_months", null);
+      form.setValue("vesting_frequency_months", null);
     }
-
-    if (grantType === "iso" && issueDateRelationship !== "employee" && issueDateRelationship !== "founder") {
-      setErrorInfo({ error: "ISOs can only be issued to employees or founders.", attribute_name: "option_grant_type" });
-      grantTypeRef.current?.focus();
-      return false;
-    }
-
-    if (expiryInMonths === null || expiryInMonths < 0) {
-      setErrorInfo({ error: "Must be present and greater than or equal to 0.", attribute_name: "expires_at" });
-      expiryRef.current?.focus();
-      return false;
-    }
-
-    if (!vestingTrigger) {
-      setErrorInfo({ error: "Must be present.", attribute_name: "vesting_trigger" });
-      vestingTriggerRef.current?.focus();
-      return false;
-    }
-
-    if (vestingTrigger === "scheduled") {
-      if (!vestingScheduleId) {
-        setErrorInfo({ error: "Must be present.", attribute_name: "vesting_schedule_id" });
-        vestingScheduleRef.current?.focus();
-        return false;
-      }
-
-      if (!vestingCommencementDate) {
-        setErrorInfo({ error: "Must be present.", attribute_name: "vesting_commencement_date" });
-        vestingCommencementRef.current?.focus();
-        return false;
-      }
-
-      if (vestingScheduleId === "custom") {
-        if (!totalVestingDurationMonths || totalVestingDurationMonths <= 0) {
-          setErrorInfo({
-            error: "Must be present and greater than 0.",
-            attribute_name: "total_vesting_duration_months",
-          });
-          totalVestingDurationRef.current?.focus();
-          return false;
-        }
-
-        if (totalVestingDurationMonths > MAX_VESTING_DURATION_IN_MONTHS) {
-          setErrorInfo({
-            error: `Must not be more than ${MAX_VESTING_DURATION_IN_MONTHS} months (${MAX_VESTING_DURATION_IN_MONTHS / 12} years).`,
-            attribute_name: "total_vesting_duration_months",
-          });
-          totalVestingDurationRef.current?.focus();
-          return false;
-        }
-
-        if (cliffDurationMonths === null || cliffDurationMonths < 0) {
-          setErrorInfo({
-            error: "Must be present and greater than or equal to 0.",
-            attribute_name: "cliff_duration_months",
-          });
-          cliffDurationRef.current?.focus();
-          return false;
-        }
-
-        if (cliffDurationMonths >= totalVestingDurationMonths) {
-          setErrorInfo({ error: "Must be less than total vesting duration.", attribute_name: "cliff_duration_months" });
-          cliffDurationRef.current?.focus();
-          return false;
-        }
-
-        if (!vestingFrequencyMonths) {
-          setErrorInfo({ error: "Must be present.", attribute_name: "vesting_frequency_months" });
-          vestingFrequencyRef.current?.focus();
-          return false;
-        }
-
-        if (Number(vestingFrequencyMonths) > totalVestingDurationMonths) {
-          setErrorInfo({
-            error: "Must be less than total vesting duration.",
-            attribute_name: "vesting_frequency_months",
-          });
-          vestingFrequencyRef.current?.focus();
-          return false;
-        }
-      }
-    }
-
-    if (voluntaryTerminationExercisePeriodInMonths === null || voluntaryTerminationExercisePeriodInMonths < 0) {
-      setErrorInfo({
-        error: "Must be present and greater than or equal to 0.",
-        attribute_name: "voluntary_termination_exercise_months",
-      });
-      voluntaryTerminationRef.current?.focus();
-      return false;
-    }
-
-    if (involuntaryTerminationExercisePeriodInMonths === null || involuntaryTerminationExercisePeriodInMonths < 0) {
-      setErrorInfo({
-        error: "Must be present and greater than or equal to 0.",
-        attribute_name: "involuntary_termination_exercise_months",
-      });
-      involuntaryTerminationRef.current?.focus();
-      return false;
-    }
-
-    if (terminationWithCauseExercisePeriodInMonths === null || terminationWithCauseExercisePeriodInMonths < 0) {
-      setErrorInfo({
-        error: "Must be present and greater than or equal to 0.",
-        attribute_name: "termination_with_cause_exercise_months",
-      });
-      terminationWithCauseRef.current?.focus();
-      return false;
-    }
-
-    if (deathExercisePeriodInMonths === null || deathExercisePeriodInMonths < 0) {
-      setErrorInfo({
-        error: "Must be present and greater than or equal to 0.",
-        attribute_name: "death_exercise_months",
-      });
-      deathExerciseRef.current?.focus();
-      return false;
-    }
-
-    if (disabilityExercisePeriodInMonths === null || disabilityExercisePeriodInMonths < 0) {
-      setErrorInfo({
-        error: "Must be present and greater than or equal to 0.",
-        attribute_name: "disability_exercise_months",
-      });
-      disabilityExerciseRef.current?.focus();
-      return false;
-    }
-
-    if (retirementExercisePeriodInMonths === null || retirementExercisePeriodInMonths < 0) {
-      setErrorInfo({
-        error: "Must be present and greater than or equal to 0.",
-        attribute_name: "retirement_exercise_months",
-      });
-      retirementExerciseRef.current?.focus();
-      return false;
-    }
-
-    setErrorInfo(null);
-    return true;
-  };
+  }, [vestingScheduleId, form]);
 
   const createEquityGrant = trpc.equityGrants.create.useMutation({
     onSuccess: async () => {
@@ -400,52 +338,64 @@ export default function NewEquityGrant() {
       router.push(`/equity/grants`);
     },
     onError: (error) => {
-      const errorInfoSchema = z.object({
-        error: z.string(),
-        attribute_name: z
-          .string()
-          .nullable()
-          .transform((value) => {
-            if (!value) return null;
-            const result = fieldAttributeName.safeParse(value);
-            return result.success ? result.data : null;
-          }),
-      });
-
-      const errorInfo = errorInfoSchema.parse(JSON.parse(error.message));
-      setErrorInfo(errorInfo);
-    },
-  });
-  const submitMutation = useMutation({
-    mutationFn: async () => {
-      if (!validate()) throw new Error("Invalid form data");
-
-      const isCustomVestingSchedule = vestingTrigger === "scheduled" && vestingScheduleId === "custom";
-
-      await createEquityGrant.mutateAsync({
-        companyId: company.id,
-        companyWorkerId: recipientId ?? "",
-        optionPoolId: optionPoolId ?? "",
-        numberOfShares: numberOfShares ?? 0,
-        issueDateRelationship: issueDateRelationship ?? "employee",
-        optionGrantType: grantType,
-        optionExpiryMonths: expiryInMonths ?? 0,
-        voluntaryTerminationExerciseMonths: voluntaryTerminationExercisePeriodInMonths ?? 0,
-        involuntaryTerminationExerciseMonths: involuntaryTerminationExercisePeriodInMonths ?? 0,
-        terminationWithCauseExerciseMonths: terminationWithCauseExercisePeriodInMonths ?? 0,
-        deathExerciseMonths: deathExercisePeriodInMonths ?? 0,
-        disabilityExerciseMonths: disabilityExercisePeriodInMonths ?? 0,
-        retirementExerciseMonths: retirementExercisePeriodInMonths ?? 0,
-        vestingTrigger: vestingTrigger ?? "scheduled",
-        vestingScheduleId: isCustomVestingSchedule ? null : (vestingScheduleId ?? ""),
-        vestingCommencementDate: vestingTrigger === "scheduled" ? vestingCommencementDate : null,
-        totalVestingDurationMonths: isCustomVestingSchedule ? totalVestingDurationMonths : null,
-        cliffDurationMonths: isCustomVestingSchedule ? cliffDurationMonths : null,
-        vestingFrequencyMonths: isCustomVestingSchedule ? vestingFrequencyMonths : null,
-      });
+      try {
+        type FormFieldName = keyof FormValues | "root";
+        
+        const errorInfoSchema = z.object({
+          error: z.string(),
+          attribute_name: z
+            .string()
+            .nullable()
+            .transform((value): FormFieldName | null => {
+              if (!value) return null;
+              return value as FormFieldName;
+            }),
+        });
+
+        const errorInfo = errorInfoSchema.parse(JSON.parse(error.message));
+        if (errorInfo.attribute_name) {
+          form.setError(errorInfo.attribute_name, {
+            message: errorInfo.error,
+          });
+        } else {
+          form.setError("root", {
+            message: errorInfo.error,
+          });
+        }
+      } catch (_e) {
+        form.setError("root", {
+          message: error.message || "An unexpected error occurred",
+        });
+      }
     },
   });
 
+  const onSubmit = (values: FormValues) => {
+    const isCustomVestingSchedule = values.vesting_trigger === "scheduled" && values.vesting_schedule_id === "custom";
+
+    return createEquityGrant.mutateAsync({
+      companyId: company.id,
+      companyWorkerId: values.contractor,
+      optionPoolId: values.option_pool,
+      numberOfShares: values.number_of_shares,
+      issueDateRelationship: values.issue_date_relationship,
+      optionGrantType: values.option_grant_type,
+      optionExpiryMonths: values.expires_at,
+      voluntaryTerminationExerciseMonths: values.voluntary_termination_exercise_months,
+      involuntaryTerminationExerciseMonths: values.involuntary_termination_exercise_months,
+      terminationWithCauseExerciseMonths: values.termination_with_cause_exercise_months,
+      deathExerciseMonths: values.death_exercise_months,
+      disabilityExerciseMonths: values.disability_exercise_months,
+      retirementExerciseMonths: values.retirement_exercise_months,
+      vestingTrigger: values.vesting_trigger,
+      vestingScheduleId: isCustomVestingSchedule ? null : values.vesting_schedule_id,
+      vestingCommencementDate: values.vesting_trigger === "scheduled" ? values.vesting_commencement_date : null,
+      totalVestingDurationMonths: isCustomVestingSchedule ? values.total_vesting_duration_months : null,
+      cliffDurationMonths: isCustomVestingSchedule ? values.cliff_duration_months : null,
+      vestingFrequencyMonths: isCustomVestingSchedule ? values.vesting_frequency_months : null,
+    });
+  };
+
   return (
     <MainLayout
       title="Create option grant"
@@ -455,243 +405,424 @@ export default function NewEquityGrant() {
         </Button>
       }
     >
-      <FormSection title="Grant details">
-        <CardContent className="grid gap-4">
-          <fieldset>
-            <Select
-              label="Recipient"
-              options={recipientOptions}
-              value={recipientId}
-              placeholder="Select recipient"
-              onChange={setRecipientId}
-              ref={recipientRef}
-              {...invalidFieldAttrs("contractor", errorInfo)}
-            />
-          </fieldset>
-          <fieldset>
-            <Select
-              label="Option pool"
-              options={optionPoolOptions}
-              value={optionPoolId}
-              placeholder="Select option pool"
-              onChange={setOptionPoolId}
-              ref={optionPoolRef}
-              {...invalidFieldAttrs(
-                "option_pool",
-                errorInfo,
-                optionPool
-                  ? `Available shares in this option pool: ${optionPool.availableShares.toLocaleString()}`
-                  : undefined,
-              )}
-            />
-          </fieldset>
-          <fieldset>
-            <NumberInput
-              label="Number of options"
-              value={numberOfShares}
-              placeholder="0"
-              onChange={setNumberOfShares}
-              ref={numberOfSharesRef}
-              {...invalidFieldAttrs("number_of_shares", errorInfo)}
-            />
-          </fieldset>
-          <fieldset>
-            <Select
-              label="Relationship to company"
-              options={Object.entries(relationshipDisplayNames).map(([key, value]) => ({ label: value, value: key }))}
-              value={issueDateRelationship}
-              placeholder="Select relationship"
-              onChange={(v) => setIssueDateRelationship(isLiteralValue(v, relationshipDisplayNames) ? v : undefined)}
-              ref={relationshipRef}
-              {...invalidFieldAttrs("issue_date_relationship", errorInfo)}
-            />
-          </fieldset>
-          <fieldset>
-            <Select
-              label="Grant type"
-              options={Object.entries(optionGrantTypeDisplayNames).map(([key, value]) => ({
-                label: value,
-                value: key,
-              }))}
-              value={grantType}
-              onChange={(v) => isLiteralValue(v, optionGrantTypeDisplayNames) && setGrantType(v)}
-              ref={grantTypeRef}
-              {...invalidFieldAttrs("option_grant_type", errorInfo)}
-            />
-          </fieldset>
-          <fieldset>
-            <NumberInput
-              label="Expiry"
-              value={expiryInMonths}
-              placeholder="0"
-              onChange={setExpiryInMonths}
-              suffix="months"
-              ref={expiryRef}
-              {...invalidFieldAttrs(
-                "expires_at",
-                errorInfo,
-                "If not exercised, options will expire after this period.",
-              )}
-            />
-          </fieldset>
-        </CardContent>
-      </FormSection>
-      <FormSection title="Vesting details">
-        <CardContent className="grid gap-4">
-          <fieldset>
-            <Select
-              label="Shares will vest"
-              options={Object.entries(vestingTriggerDisplayNames).map(([key, value]) => ({ label: value, value: key }))}
-              value={vestingTrigger}
-              placeholder="Select an option"
-              onChange={(v) => isLiteralValue(v, vestingTriggerDisplayNames) && setVestingTrigger(v)}
-              ref={vestingTriggerRef}
-              {...invalidFieldAttrs("vesting_trigger", errorInfo)}
-            />
-          </fieldset>
-          {vestingTrigger === "scheduled" ? (
-            <>
-              <fieldset>
-                <Select
-                  label="Vesting schedule"
-                  options={vestingScheduleOptions}
-                  value={vestingScheduleId}
-                  placeholder="Select a vesting schedule"
-                  onChange={setVestingScheduleId}
-                  ref={vestingScheduleRef}
-                  {...invalidFieldAttrs("vesting_schedule_id", errorInfo)}
-                />
-              </fieldset>
-              <fieldset>
-                <Input
-                  label="Vesting commencement date"
-                  type="date"
-                  value={vestingCommencementDate}
-                  onChange={setVestingCommencementDate}
-                  ref={vestingCommencementRef}
-                  {...invalidFieldAttrs("vesting_commencement_date", errorInfo)}
-                />
-              </fieldset>
-              {vestingScheduleId === "custom" ? (
+      <Form {...form}>
+        <form onSubmit={form.handleSubmit(onSubmit)}>
+          <FormSection title="Grant details">
+            <CardContent className="grid gap-4">
+              <FormField
+                control={form.control}
+                name="contractor"
+                render={({ field }) => (
+                  <FormItem>
+                    <FormLabel>Recipient</FormLabel>
+                    <FormControl>
+                      <ComboBox
+                        options={recipientOptions}
+                        value={[field.value]}
+                        onChange={(value) => field.onChange(value[0])}
+                        placeholder="Select recipient"
+                      />
+                    </FormControl>
+                    <FormMessage />
+                  </FormItem>
+                )}
+              />
+
+              <FormField
+                control={form.control}
+                name="option_pool"
+                render={({ field }) => (
+                  <FormItem>
+                    <FormLabel>Option pool</FormLabel>
+                    <FormControl>
+                      <ComboBox
+                        options={optionPoolOptions}
+                        value={[field.value]}
+                        onChange={(value) => field.onChange(value[0])}
+                        placeholder="Select option pool"
+                      />
+                    </FormControl>
+                    <FormMessage />
+                    {optionPool ? (
+                      <FormDescription>
+                        Available shares in this option pool: {optionPool.availableShares.toLocaleString()}
+                      </FormDescription>
+                    ) : null}
+                  </FormItem>
+                )}
+              />
+
+              <FormField
+                control={form.control}
+                name="number_of_shares"
+                render={({ field }) => (
+                  <FormItem>
+                    <FormLabel>Number of options</FormLabel>
+                    <FormControl>
+                      <Input
+                        type="number"
+                        placeholder="0"
+                        value={field.value ?? ""}
+                        onChange={(e) => field.onChange(e.target.value === "" ? null : Number(e.target.value))}
+                      />
+                    </FormControl>
+                    <FormMessage />
+                  </FormItem>
+                )}
+              />
+
+              <FormField
+                control={form.control}
+                name="issue_date_relationship"
+                render={({ field }) => (
+                  <FormItem>
+                    <FormLabel>Relationship to company</FormLabel>
+                    <FormControl>
+                      <ComboBox
+                        options={Object.entries(relationshipDisplayNames).map(([key, value]) => ({
+                          label: value,
+                          value: key,
+                        }))}
+                        value={field.value ? [field.value] : []}
+                        onChange={(value) => field.onChange(value[0])}
+                        placeholder="Select relationship"
+                      />
+                    </FormControl>
+                    <FormMessage />
+                  </FormItem>
+                )}
+              />
+
+              <FormField
+                control={form.control}
+                name="option_grant_type"
+                render={({ field }) => (
+                  <FormItem>
+                    <FormLabel>Grant type</FormLabel>
+                    <FormControl>
+                      <ComboBox
+                        options={Object.entries(optionGrantTypeDisplayNames).map(([key, value]) => ({
+                          label: value,
+                          value: key,
+                        }))}
+                        value={[field.value]}
+                        onChange={(value) => field.onChange(value[0])}
+                        placeholder="Select grant type"
+                      />
+                    </FormControl>
+                    <FormMessage />
+                  </FormItem>
+                )}
+              />
+
+              <FormField
+                control={form.control}
+                name="expires_at"
+                render={({ field }) => (
+                  <FormItem>
+                    <FormLabel>Expiry</FormLabel>
+                    <FormControl>
+                      <div className="flex items-center">
+                        <Input
+                          type="number"
+                          placeholder="0"
+                          value={field.value ?? ""}
+                          onChange={(e) => field.onChange(e.target.value === "" ? null : Number(e.target.value))}
+                        />
+                        <span className="ml-2 text-gray-600">months</span>
+                      </div>
+                    </FormControl>
+                    <FormMessage />
+                    <FormDescription>If not exercised, options will expire after this period.</FormDescription>
+                  </FormItem>
+                )}
+              />
+            </CardContent>
+          </FormSection>
+
+          <FormSection title="Vesting details">
+            <CardContent className="grid gap-4">
+              <FormField
+                control={form.control}
+                name="vesting_trigger"
+                render={({ field }) => (
+                  <FormItem>
+                    <FormLabel>Shares will vest</FormLabel>
+                    <FormControl>
+                      <ComboBox
+                        options={Object.entries(vestingTriggerDisplayNames).map(([key, value]) => ({
+                          label: value,
+                          value: key,
+                        }))}
+                        value={field.value ? [field.value] : []}
+                        onChange={(value) => field.onChange(value[0])}
+                        placeholder="Select an option"
+                      />
+                    </FormControl>
+                    <FormMessage />
+                  </FormItem>
+                )}
+              />
+
+              {vestingTrigger === "scheduled" && (
                 <>
-                  <fieldset>
-                    <NumberInput
-                      label="Total vesting duration"
-                      value={totalVestingDurationMonths}
-                      placeholder="0"
-                      onChange={setTotalVestingDurationMonths}
-                      suffix="months"
-                      ref={totalVestingDurationRef}
-                      {...invalidFieldAttrs("total_vesting_duration_months", errorInfo)}
-                    />
-                  </fieldset>
-                  <fieldset>
-                    <NumberInput
-                      label="Cliff period"
-                      value={cliffDurationMonths}
-                      placeholder="0"
-                      onChange={setCliffDurationMonths}
-                      suffix="months"
-                      ref={cliffDurationRef}
-                      {...invalidFieldAttrs("cliff_duration_months", errorInfo)}
-                    />
-                  </fieldset>
-                  <fieldset>
-                    <Select
-                      label="Vesting frequency"
-                      options={vestingFrequencyOptions}
-                      value={vestingFrequencyMonths}
-                      placeholder="Select vesting frequency"
-                      onChange={setVestingFrequencyMonths}
-                      ref={vestingFrequencyRef}
-                      {...invalidFieldAttrs("vesting_frequency_months", errorInfo)}
-                    />
-                  </fieldset>
+                  <FormField
+                    control={form.control}
+                    name="vesting_schedule_id"
+                    render={({ field }) => (
+                      <FormItem>
+                        <FormLabel>Vesting schedule</FormLabel>
+                        <FormControl>
+                          <ComboBox
+                            options={vestingScheduleOptions}
+                            value={field.value ? [field.value] : []}
+                            onChange={(value) => field.onChange(value[0])}
+                            placeholder="Select a vesting schedule"
+                          />
+                        </FormControl>
+                        <FormMessage />
+                      </FormItem>
+                    )}
+                  />
+
+                  <FormField
+                    control={form.control}
+                    name="vesting_commencement_date"
+                    render={({ field }) => (
+                      <FormItem>
+                        <FormLabel>Vesting commencement date</FormLabel>
+                        <FormControl>
+                          <Input type="date" {...field} />
+                        </FormControl>
+                        <FormMessage />
+                      </FormItem>
+                    )}
+                  />
+
+                  {vestingScheduleId === "custom" && (
+                    <>
+                      <FormField
+                        control={form.control}
+                        name="total_vesting_duration_months"
+                        render={({ field }) => (
+                          <FormItem>
+                            <FormLabel>Total vesting duration</FormLabel>
+                            <FormControl>
+                              <div className="flex items-center">
+                                <Input
+                                  type="number"
+                                  placeholder="0"
+                                  value={field.value ?? ""}
+                                  onChange={(e) =>
+                                    field.onChange(e.target.value === "" ? null : Number(e.target.value))
+                                  }
+                                />
+                                <span className="ml-2 text-gray-600">months</span>
+                              </div>
+                            </FormControl>
+                            <FormMessage />
+                          </FormItem>
+                        )}
+                      />
+
+                      <FormField
+                        control={form.control}
+                        name="cliff_duration_months"
+                        render={({ field }) => (
+                          <FormItem>
+                            <FormLabel>Cliff period</FormLabel>
+                            <FormControl>
+                              <div className="flex items-center">
+                                <Input
+                                  type="number"
+                                  placeholder="0"
+                                  value={field.value ?? ""}
+                                  onChange={(e) =>
+                                    field.onChange(e.target.value === "" ? null : Number(e.target.value))
+                                  }
+                                />
+                                <span className="ml-2 text-gray-600">months</span>
+                              </div>
+                            </FormControl>
+                            <FormMessage />
+                          </FormItem>
+                        )}
+                      />
+
+                      <FormField
+                        control={form.control}
+                        name="vesting_frequency_months"
+                        render={({ field }) => (
+                          <FormItem>
+                            <FormLabel>Vesting frequency</FormLabel>
+                            <FormControl>
+                              <ComboBox
+                                options={vestingFrequencyOptions}
+                                value={field.value ? [field.value] : []}
+                                onChange={(value) => field.onChange(value[0])}
+                                placeholder="Select vesting frequency"
+                              />
+                            </FormControl>
+                            <FormMessage />
+                          </FormItem>
+                        )}
+                      />
+                    </>
+                  )}
                 </>
+              )}
+            </CardContent>
+          </FormSection>
+
+          <FormSection title="Post-termination exercise periods">
+            <CardContent className="grid gap-4">
+              <FormField
+                control={form.control}
+                name="voluntary_termination_exercise_months"
+                render={({ field }) => (
+                  <FormItem>
+                    <FormLabel>Voluntary termination exercise period</FormLabel>
+                    <FormControl>
+                      <div className="flex items-center">
+                        <Input
+                          type="number"
+                          placeholder="0"
+                          value={field.value ?? ""}
+                          onChange={(e) => field.onChange(e.target.value === "" ? null : Number(e.target.value))}
+                        />
+                        <span className="ml-2 text-gray-600">months</span>
+                      </div>
+                    </FormControl>
+                    <FormMessage />
+                  </FormItem>
+                )}
+              />
+
+              <FormField
+                control={form.control}
+                name="involuntary_termination_exercise_months"
+                render={({ field }) => (
+                  <FormItem>
+                    <FormLabel>Involuntary termination exercise period</FormLabel>
+                    <FormControl>
+                      <div className="flex items-center">
+                        <Input
+                          type="number"
+                          placeholder="0"
+                          value={field.value ?? ""}
+                          onChange={(e) => field.onChange(e.target.value === "" ? null : Number(e.target.value))}
+                        />
+                        <span className="ml-2 text-gray-600">months</span>
+                      </div>
+                    </FormControl>
+                    <FormMessage />
+                  </FormItem>
+                )}
+              />
+
+              <FormField
+                control={form.control}
+                name="termination_with_cause_exercise_months"
+                render={({ field }) => (
+                  <FormItem>
+                    <FormLabel>Termination with cause exercise period</FormLabel>
+                    <FormControl>
+                      <div className="flex items-center">
+                        <Input
+                          type="number"
+                          placeholder="0"
+                          value={field.value ?? ""}
+                          onChange={(e) => field.onChange(e.target.value === "" ? null : Number(e.target.value))}
+                        />
+                        <span className="ml-2 text-gray-600">months</span>
+                      </div>
+                    </FormControl>
+                    <FormMessage />
+                  </FormItem>
+                )}
+              />
+
+              <FormField
+                control={form.control}
+                name="death_exercise_months"
+                render={({ field }) => (
+                  <FormItem>
+                    <FormLabel>Death exercise period</FormLabel>
+                    <FormControl>
+                      <div className="flex items-center">
+                        <Input
+                          type="number"
+                          placeholder="0"
+                          value={field.value ?? ""}
+                          onChange={(e) => field.onChange(e.target.value === "" ? null : Number(e.target.value))}
+                        />
+                        <span className="ml-2 text-gray-600">months</span>
+                      </div>
+                    </FormControl>
+                    <FormMessage />
+                  </FormItem>
+                )}
+              />
+
+              <FormField
+                control={form.control}
+                name="disability_exercise_months"
+                render={({ field }) => (
+                  <FormItem>
+                    <FormLabel>Disability exercise period</FormLabel>
+                    <FormControl>
+                      <div className="flex items-center">
+                        <Input
+                          type="number"
+                          placeholder="0"
+                          value={field.value ?? ""}
+                          onChange={(e) => field.onChange(e.target.value === "" ? null : Number(e.target.value))}
+                        />
+                        <span className="ml-2 text-gray-600">months</span>
+                      </div>
+                    </FormControl>
+                    <FormMessage />
+                  </FormItem>
+                )}
+              />
+
+              <FormField
+                control={form.control}
+                name="retirement_exercise_months"
+                render={({ field }) => (
+                  <FormItem>
+                    <FormLabel>Retirement exercise period</FormLabel>
+                    <FormControl>
+                      <div className="flex items-center">
+                        <Input
+                          type="number"
+                          placeholder="0"
+                          value={field.value ?? ""}
+                          onChange={(e) => field.onChange(e.target.value === "" ? null : Number(e.target.value))}
+                        />
+                        <span className="ml-2 text-gray-600">months</span>
+                      </div>
+                    </FormControl>
+                    <FormMessage />
+                  </FormItem>
+                )}
+              />
+            </CardContent>
+          </FormSection>
+
+          <div className="grid gap-x-5 gap-y-3 md:grid-cols-[25%_1fr]">
+            <div></div>
+            <div className="grid gap-2">
+              {form.formState.errors.root ? (
+                <div className="text-red text-center text-xs">{form.formState.errors.root.message}</div>
               ) : null}
-            </>
-          ) : null}
-        </CardContent>
-      </FormSection>
-      <FormSection title="Post-termination exercise periods">
-        <CardContent className="grid gap-4">
-          <fieldset>
-            <NumberInput
-              label="Voluntary termination exercise period"
-              value={voluntaryTerminationExercisePeriodInMonths}
-              placeholder="0"
-              onChange={setVoluntaryTerminationExercisePeriodInMonths}
-              suffix="months"
-              ref={voluntaryTerminationRef}
-              {...invalidFieldAttrs("voluntary_termination_exercise_months", errorInfo)}
-            />
-          </fieldset>
-          <fieldset>
-            <NumberInput
-              label="Involuntary termination exercise period"
-              value={involuntaryTerminationExercisePeriodInMonths}
-              placeholder="0"
-              onChange={setInvoluntaryTerminationExercisePeriodInMonths}
-              suffix="months"
-              ref={involuntaryTerminationRef}
-              {...invalidFieldAttrs("involuntary_termination_exercise_months", errorInfo)}
-            />
-          </fieldset>
-          <fieldset>
-            <NumberInput
-              label="Termination with cause exercise period"
-              value={terminationWithCauseExercisePeriodInMonths}
-              placeholder="0"
-              onChange={setTerminationWithCauseExercisePeriodInMonths}
-              suffix="months"
-              ref={terminationWithCauseRef}
-              {...invalidFieldAttrs("termination_with_cause_exercise_months", errorInfo)}
-            />
-          </fieldset>
-          <fieldset>
-            <NumberInput
-              label="Death exercise period"
-              value={deathExercisePeriodInMonths}
-              placeholder="0"
-              onChange={setDeathExercisePeriodInMonths}
-              suffix="months"
-              ref={deathExerciseRef}
-              {...invalidFieldAttrs("death_exercise_months", errorInfo)}
-            />
-          </fieldset>
-          <fieldset>
-            <NumberInput
-              label="Disability exercise period"
-              value={disabilityExercisePeriodInMonths}
-              placeholder="0"
-              onChange={setDisabilityExercisePeriodInMonths}
-              suffix="months"
-              ref={disabilityExerciseRef}
-              {...invalidFieldAttrs("disability_exercise_months", errorInfo)}
-            />
-          </fieldset>
-          <fieldset>
-            <NumberInput
-              label="Retirement exercise period"
-              value={retirementExercisePeriodInMonths}
-              placeholder="0"
-              onChange={setRetirementExercisePeriodInMonths}
-              suffix="months"
-              ref={retirementExerciseRef}
-              {...invalidFieldAttrs("retirement_exercise_months", errorInfo)}
-            />
-          </fieldset>
-        </CardContent>
-      </FormSection>
-      <div className="grid gap-x-5 gap-y-3 md:grid-cols-[25%_1fr]">
-        <div></div>
-        <div className="grid gap-2">
-          {errorInfo?.attribute_name === null ? (
-            <div className="text-red text-center text-xs">{errorInfo.error}</div>
-          ) : null}
-          <MutationButton mutation={submitMutation}>Create option grant</MutationButton>
-        </div>
-      </div>
+              <Button type="submit" disabled={createEquityGrant.isLoading}>
+                {createEquityGrant.isLoading ? "Creating..." : "Create option grant"}
+              </Button>
+            </div>
+          </div>
+        </form>
+      </Form>
     </MainLayout>
   );
 }
---FILE---
@@ -30,9 +30,9 @@ const vestingFrequencyOptions = [
   { label: "Annually", value: "12" },
 ];
 
-const relationshipKeys = Object.keys(relationshipDisplayNames) as Array<keyof typeof relationshipDisplayNames>;
-const optionGrantTypeKeys = Object.keys(optionGrantTypeDisplayNames) as Array<keyof typeof optionGrantTypeDisplayNames>;
-const vestingTriggerKeys = Object.keys(vestingTriggerDisplayNames) as Array<keyof typeof vestingTriggerDisplayNames>;
+const relationshipKeys = Object.keys(relationshipDisplayNames) as (keyof typeof relationshipDisplayNames)[];
+const optionGrantTypeKeys = Object.keys(optionGrantTypeDisplayNames) as (keyof typeof optionGrantTypeDisplayNames)[];
+const vestingTriggerKeys = Object.keys(vestingTriggerDisplayNames) as (keyof typeof vestingTriggerDisplayNames)[];
 
 const formSchema = z.object({
   contractor: z.string().min(1, "Must be present."),
@@ -76,9 +76,9 @@ interface FormContext {
 const formSchemaWithRefinements = formSchema
   .refine(
     (data, ctx) => {
-      const context = ctx as unknown as FormContext;
-      const optionPool = data.option_pool 
-        ? context.optionPools?.find((pool) => pool.id === data.option_pool) 
+      const context = ctx.contextualErrorMap ? ctx : undefined;
+      const optionPool = data.option_pool
+        ? context?.optionPools?.find((pool) => pool.id === data.option_pool)
         : undefined;
 
       return !optionPool || optionPool.availableShares >= data.number_of_shares;
@@ -271,7 +271,7 @@ export default function NewEquityGrant() {
   const recipientId = form.watch("contractor");
   const optionPoolId = form.watch("option_pool");
   const issueDateRelationship = form.watch("issue_date_relationship");
-  const grantType = form.watch("option_grant_type");
+  const _grantType = form.watch("option_grant_type");
   const vestingTrigger = form.watch("vesting_trigger");
   const vestingScheduleId = form.watch("vesting_schedule_id");
 
@@ -346,9 +346,11 @@ export default function NewEquityGrant() {
           attribute_name: z
             .string()
             .nullable()
-            .transform((value): FormFieldName | null => {
+            .transform((value) => {
               if (!value) return null;
-              return value as FormFieldName;
+              const isFormField = (val: string): val is FormFieldName => 
+                Object.keys(formSchema.shape).includes(val) || val === "root";
+              return isFormField(value) ? value : "root";
             }),
         });
 
---FILE---
@@ -30,22 +30,26 @@ const vestingFrequencyOptions = [
   { label: "Annually", value: "12" },
 ];
 
-const relationshipKeys = Object.keys(relationshipDisplayNames) as (keyof typeof relationshipDisplayNames)[];
-const optionGrantTypeKeys = Object.keys(optionGrantTypeDisplayNames) as (keyof typeof optionGrantTypeDisplayNames)[];
-const vestingTriggerKeys = Object.keys(vestingTriggerDisplayNames) as (keyof typeof vestingTriggerDisplayNames)[];
+function getTypedKeys<T extends Record<string, unknown>>(obj: T): Array<keyof T> {
+  return Object.keys(obj) as Array<keyof T>;
+}
+
+const relationshipKeys = getTypedKeys(relationshipDisplayNames);
+const optionGrantTypeKeys = getTypedKeys(optionGrantTypeDisplayNames);
+const vestingTriggerKeys = getTypedKeys(vestingTriggerDisplayNames);
 
 const formSchema = z.object({
   contractor: z.string().min(1, "Must be present."),
   option_pool: z.string().min(1, "Must be present."),
   number_of_shares: z.number().gt(0, "Must be present and greater than 0."),
-  issue_date_relationship: z.enum(relationshipKeys, {
+  issue_date_relationship: z.enum(Object.keys(relationshipDisplayNames) as [string, ...string[]], {
     required_error: "Must be present.",
   }),
-  option_grant_type: z.enum(optionGrantTypeKeys, {
+  option_grant_type: z.enum(Object.keys(optionGrantTypeDisplayNames) as [string, ...string[]], {
     required_error: "Must be present.",
   }),
   expires_at: z.number().min(0, "Must be present and greater than or equal to 0."),
-  vesting_trigger: z.enum(vestingTriggerKeys, {
+  vesting_trigger: z.enum(Object.keys(vestingTriggerDisplayNames) as [string, ...string[]], {
     required_error: "Must be present.",
   }),
   vesting_schedule_id: z.string().optional(),
@@ -69,19 +73,23 @@ interface OptionPool {
 
 type FormValues = z.infer<typeof formSchema>;
 
-interface FormContext {
-  optionPools: OptionPool[];
-}
+// interface FormContext {
+//   optionPools: OptionPool[];
+// }
 
 const formSchemaWithRefinements = formSchema
   .refine(
     (data, ctx) => {
-      const context = ctx.contextualErrorMap ? ctx : undefined;
-      const optionPool = data.option_pool
-        ? context?.optionPools?.find((pool) => pool.id === data.option_pool)
+      interface ZodContext {
+        optionPools?: OptionPool[];
+      }
+      const context = ctx as unknown as ZodContext;
+      const optionPool = data.option_pool && context.optionPools
+        ? context.optionPools.find((pool) => pool.id === data.option_pool)
         : undefined;
 
-      return !optionPool || optionPool.availableShares >= data.number_of_shares;
+      if (!optionPool) return true;
+      return optionPool.availableShares >= data.number_of_shares;
     },
     {
       message: "Not enough shares available in the option pool to create a grant with this number of options.",
@@ -408,7 +416,9 @@ export default function NewEquityGrant() {
       }
     >
       <Form {...form}>
-        <form onSubmit={form.handleSubmit(onSubmit)}>
+        <form onSubmit={form.handleSubmit((values) => {
+          void onSubmit(values);
+        })}>
           <FormSection title="Grant details">
             <CardContent className="grid gap-4">
               <FormField
@@ -528,7 +538,7 @@ export default function NewEquityGrant() {
                         <Input
                           type="number"
                           placeholder="0"
-                          value={field.value ?? ""}
+                          value={field.value || ""}
                           onChange={(e) => field.onChange(e.target.value === "" ? null : Number(e.target.value))}
                         />
                         <span className="ml-2 text-gray-600">months</span>
@@ -614,7 +624,7 @@ export default function NewEquityGrant() {
                                 <Input
                                   type="number"
                                   placeholder="0"
-                                  value={field.value ?? ""}
+                                  value={field.value || ""}
                                   onChange={(e) =>
                                     field.onChange(e.target.value === "" ? null : Number(e.target.value))
                                   }
@@ -638,7 +648,7 @@ export default function NewEquityGrant() {
                                 <Input
                                   type="number"
                                   placeholder="0"
-                                  value={field.value ?? ""}
+                                  value={field.value || ""}
                                   onChange={(e) =>
                                     field.onChange(e.target.value === "" ? null : Number(e.target.value))
                                   }
@@ -689,7 +699,7 @@ export default function NewEquityGrant() {
                         <Input
                           type="number"
                           placeholder="0"
-                          value={field.value ?? ""}
+                          value={field.value || ""}
                           onChange={(e) => field.onChange(e.target.value === "" ? null : Number(e.target.value))}
                         />
                         <span className="ml-2 text-gray-600">months</span>
@@ -711,7 +721,7 @@ export default function NewEquityGrant() {
                         <Input
                           type="number"
                           placeholder="0"
-                          value={field.value ?? ""}
+                          value={field.value || ""}
                           onChange={(e) => field.onChange(e.target.value === "" ? null : Number(e.target.value))}
                         />
                         <span className="ml-2 text-gray-600">months</span>
@@ -733,7 +743,7 @@ export default function NewEquityGrant() {
                         <Input
                           type="number"
                           placeholder="0"
-                          value={field.value ?? ""}
+                          value={field.value || ""}
                           onChange={(e) => field.onChange(e.target.value === "" ? null : Number(e.target.value))}
                         />
                         <span className="ml-2 text-gray-600">months</span>
@@ -755,7 +765,7 @@ export default function NewEquityGrant() {
                         <Input
                           type="number"
                           placeholder="0"
-                          value={field.value ?? ""}
+                          value={field.value || ""}
                           onChange={(e) => field.onChange(e.target.value === "" ? null : Number(e.target.value))}
                         />
                         <span className="ml-2 text-gray-600">months</span>
@@ -777,7 +787,7 @@ export default function NewEquityGrant() {
                         <Input
                           type="number"
                           placeholder="0"
-                          value={field.value ?? ""}
+                          value={field.value || ""}
                           onChange={(e) => field.onChange(e.target.value === "" ? null : Number(e.target.value))}
                         />
                         <span className="ml-2 text-gray-600">months</span>
@@ -799,7 +809,7 @@ export default function NewEquityGrant() {
                         <Input
                           type="number"
                           placeholder="0"
-                          value={field.value ?? ""}
+                          value={field.value || ""}
                           onChange={(e) => field.onChange(e.target.value === "" ? null : Number(e.target.value))}
                         />
                         <span className="ml-2 text-gray-600">months</span>
@@ -816,7 +826,7 @@ export default function NewEquityGrant() {
             <div></div>
             <div className="grid gap-2">
               {form.formState.errors.root ? (
-                <div className="text-red text-center text-xs">{form.formState.errors.root.message}</div>
+                <div className="text-red text-center text-xs">{form.formState.errors.root.message || "An error occurred"}</div>
               ) : null}
               <Button type="submit" disabled={createEquityGrant.isLoading}>
                 {createEquityGrant.isLoading ? "Creating..." : "Create option grant"}
---FILE---
@@ -30,14 +30,13 @@ const vestingFrequencyOptions = [
   { label: "Annually", value: "12" },
 ];
 
-function getTypedKeys<T extends Record<string, unknown>>(obj: T): Array<keyof T> {
-  return Object.keys(obj) as Array<keyof T>;
+function isLiteralValue<T extends Record<string, unknown>>(
+  value: string, 
+  obj: T
+): value is keyof T {
+  return Object.keys(obj).includes(value);
 }
 
-const relationshipKeys = getTypedKeys(relationshipDisplayNames);
-const optionGrantTypeKeys = getTypedKeys(optionGrantTypeDisplayNames);
-const vestingTriggerKeys = getTypedKeys(vestingTriggerDisplayNames);
-
 const formSchema = z.object({
   contractor: z.string().min(1, "Must be present."),
   option_pool: z.string().min(1, "Must be present."),
@@ -83,12 +82,14 @@ const formSchemaWithRefinements = formSchema
       interface ZodContext {
         optionPools?: OptionPool[];
       }
-      const context = ctx as unknown as ZodContext;
-      const optionPool = data.option_pool && context.optionPools
-        ? context.optionPools.find((pool) => pool.id === data.option_pool)
-        : undefined;
-
+      const context = ctx.contextualErrorMap ? ctx : { optionPools: [] };
+      const optionPools = 'optionPools' in context ? context.optionPools : undefined;
+      
+      if (!data.option_pool || !optionPools) return true;
+      
+      const optionPool = optionPools.find((pool) => pool.id === data.option_pool);
       if (!optionPool) return true;
+      
       return optionPool.availableShares >= data.number_of_shares;
     },
     {
@@ -474,7 +475,7 @@ export default function NewEquityGrant() {
                       <Input
                         type="number"
                         placeholder="0"
-                        value={field.value ?? ""}
+                        value={field.value || ""}
                         onChange={(e) => field.onChange(e.target.value === "" ? null : Number(e.target.value))}
                       />
                     </FormControl>
---FILE---
@@ -30,27 +30,28 @@ const vestingFrequencyOptions = [
   { label: "Annually", value: "12" },
 ];
 
-function isLiteralValue<T extends Record<string, unknown>>(
+function _isLiteralValue<T extends Record<string, unknown>>(
   value: string, 
   obj: T
 ): value is keyof T {
   return Object.keys(obj).includes(value);
 }
 
+function createEnumSchema<T extends Record<string, string>>(obj: T, errorMsg: string) {
+  return z.enum(
+    Object.keys(obj).filter((key): key is keyof T => key in obj),
+    { required_error: errorMsg }
+  );
+}
+
 const formSchema = z.object({
   contractor: z.string().min(1, "Must be present."),
   option_pool: z.string().min(1, "Must be present."),
   number_of_shares: z.number().gt(0, "Must be present and greater than 0."),
-  issue_date_relationship: z.enum(Object.keys(relationshipDisplayNames) as [string, ...string[]], {
-    required_error: "Must be present.",
-  }),
-  option_grant_type: z.enum(Object.keys(optionGrantTypeDisplayNames) as [string, ...string[]], {
-    required_error: "Must be present.",
-  }),
+  issue_date_relationship: createEnumSchema(relationshipDisplayNames, "Must be present."),
+  option_grant_type: createEnumSchema(optionGrantTypeDisplayNames, "Must be present."),
   expires_at: z.number().min(0, "Must be present and greater than or equal to 0."),
-  vesting_trigger: z.enum(Object.keys(vestingTriggerDisplayNames) as [string, ...string[]], {
-    required_error: "Must be present.",
-  }),
+  vesting_trigger: createEnumSchema(vestingTriggerDisplayNames, "Must be present."),
   vesting_schedule_id: z.string().optional(),
   vesting_commencement_date: z.string().optional(),
   total_vesting_duration_months: z.number().nullable(),
@@ -76,19 +77,21 @@ type FormValues = z.infer<typeof formSchema>;
 //   optionPools: OptionPool[];
 // }
 
+interface FormContext {
+  optionPools?: OptionPool[];
+}
+
 const formSchemaWithRefinements = formSchema
   .refine(
     (data, ctx) => {
-      interface ZodContext {
-        optionPools?: OptionPool[];
-      }
-      const context = ctx.contextualErrorMap ? ctx : { optionPools: [] };
-      const optionPools = 'optionPools' in context ? context.optionPools : undefined;
+      const contextObj = typeof ctx === 'object' && ctx !== null ? ctx : {};
+      const formContext = 'context' in contextObj ? contextObj.context : undefined;
+      const optionPools = formContext && 'optionPools' in formContext ? formContext.optionPools : undefined;
       
       if (!data.option_pool || !optionPools) return true;
       
       const optionPool = optionPools.find((pool) => pool.id === data.option_pool);
-      if (!optionPool) return true;
+      if (!optionPool || typeof optionPool.availableShares !== 'number') return true;
       
       return optionPool.availableShares >= data.number_of_shares;
     },
@@ -381,10 +384,10 @@ export default function NewEquityGrant() {
     },
   });
 
-  const onSubmit = (values: FormValues) => {
+  const onSubmit = async (values: FormValues): Promise<void> => {
     const isCustomVestingSchedule = values.vesting_trigger === "scheduled" && values.vesting_schedule_id === "custom";
 
-    return createEquityGrant.mutateAsync({
+    await createEquityGrant.mutateAsync({
       companyId: company.id,
       companyWorkerId: values.contractor,
       optionPoolId: values.option_pool,
@@ -827,7 +830,11 @@ export default function NewEquityGrant() {
             <div></div>
             <div className="grid gap-2">
               {form.formState.errors.root ? (
-                <div className="text-red text-center text-xs">{form.formState.errors.root.message || "An error occurred"}</div>
+                <div className="text-red text-center text-xs">
+                  {typeof form.formState.errors.root.message === 'string' 
+                    ? form.formState.errors.root.message 
+                    : "An error occurred"}
+                </div>
               ) : null}
               <Button type="submit" disabled={createEquityGrant.isLoading}>
                 {createEquityGrant.isLoading ? "Creating..." : "Create option grant"}
---FILE---
@@ -185,8 +185,8 @@ export default function QuickbooksRow() {
                       <FormControl>
                         <ComboBox
                           options={expenseAccountOptions}
-                          value={[field.value ?? ""]}
-                          onChange={(value) => field.onChange(value[0])}
+                          value={field.value ?? ""}
+                          onChange={(value) => field.onChange(value)}
                           placeholder="Select an account"
                         />
                       </FormControl>
@@ -210,8 +210,8 @@ export default function QuickbooksRow() {
                     <FormControl>
                       <ComboBox
                         options={bankAccountOptions}
-                        value={[field.value]}
-                        onChange={(value) => field.onChange(value[0])}
+                        value={field.value}
+                        onChange={(value) => field.onChange(value)}
                         placeholder="Select an account"
                       />
                     </FormControl>
---FILE---
@@ -1,19 +1,35 @@
+"use client";
+
+import { zodResolver } from "@hookform/resolvers/zod";
 import { useMutation, useQueryClient, useSuspenseQuery } from "@tanstack/react-query";
-import { Set } from "immutable";
-import { useState } from "react";
+import { useForm } from "react-hook-form";
 import { z } from "zod";
-import Input from "@/components/Input";
-import MutationButton from "@/components/MutationButton";
-import Select from "@/components/Select";
+import ComboBox from "@/components/ComboBox";
+import { MutationStatusButton } from "@/components/MutationButton";
+import { Form, FormControl, FormField, FormItem, FormLabel, FormMessage } from "@/components/ui/form";
+import { Input } from "@/components/ui/input";
 import { useCurrentUser } from "@/global";
 import { usStates } from "@/models";
-import { e } from "@/utils";
 import { request } from "@/utils/request";
 import { company_administrator_onboarding_path, details_company_administrator_onboarding_path } from "@/utils/routes";
 
+const formSchema = z.object({
+  legal_name: z.string().refine((val) => /\S+\s+\S+/u.test(val), {
+    message: "This doesn't look like a complete full name",
+  }),
+  company: z.object({
+    name: z.string().min(1, "This field is required"),
+    street_address: z.string().min(1, "This field is required"),
+    city: z.string().min(1, "This field is required"),
+    state: z.string().min(1, "This field is required"),
+    zip_code: z.string().regex(/^\d+$/u, { message: "Enter a valid ZIP code" }),
+  }),
+});
+
+type FormValues = z.infer<typeof formSchema>;
+
 export const CompanyDetails = () => {
   const user = useCurrentUser();
-  const [errors, setErrors] = useState(Set<string>());
   const queryClient = useQueryClient();
 
   const { data } = useSuspenseQuery({
@@ -41,85 +57,142 @@ export const CompanyDetails = () => {
         .parse(await response.json());
     },
   });
-  const [legalName, setLegalName] = useState(data.legal_name || "");
-  const [companyName, setCompanyName] = useState(data.company.name || "");
-  const [streetAddress, setStreetAddress] = useState(data.company.street_address || "");
-  const [city, setCity] = useState(data.company.city || "");
-  const [state, setState] = useState(data.company.state || "");
-  const [zipCode, setZipCode] = useState(data.company.zip_code || "");
-  const companyData = { name: companyName, street_address: streetAddress, city, state, zip_code: zipCode };
-  const submit = useMutation({
-    mutationFn: async () => {
-      const newErrors = errors.clear().withMutations((errors) => {
-        Object.entries(companyData).forEach(([key, value]) => {
-          if (!value) errors.add(key);
-        });
-        // For US companies, validate ZIP code format; otherwise just check for numbers
-        if (zipCode && !/\d/u.test(zipCode)) {
-          errors.add("zip_code");
-        }
-        if (!/\S+\s+\S+/u.test(legalName)) errors.add("legal_name");
-      });
 
-      setErrors(newErrors);
-      if (newErrors.size) throw new Error("Invalid data");
+  const form = useForm<FormValues>({
+    resolver: zodResolver(formSchema),
+    defaultValues: {
+      legal_name: data.legal_name || "",
+      company: {
+        name: data.company.name || "",
+        street_address: data.company.street_address || "",
+        city: data.company.city || "",
+        state: data.company.state || "",
+        zip_code: data.company.zip_code || "",
+      },
+    },
+  });
 
+  const submit = useMutation({
+    mutationFn: async (values: FormValues) => {
       await request({
         method: "PATCH",
         accept: "json",
         url: company_administrator_onboarding_path(user.currentCompanyId || "_"),
         assertOk: true,
-        jsonData: { company: companyData, legal_name: legalName },
+        jsonData: values,
       });
 
       await queryClient.invalidateQueries({ queryKey: ["currentUser"] });
     },
   });
 
+  const onSubmit = form.handleSubmit((values) => submit.mutate(values));
+
   return (
-    <form className="grid gap-4" onSubmit={e(() => submit.mutate(), "prevent")}>
-      <Input
-        value={legalName}
-        onChange={setLegalName}
-        label="Your full legal name"
-        invalid={errors.has("legal_name")}
-        help={errors.has("legal_name") ? "This doesn't look like a complete full name" : undefined}
-        autoFocus
-      />
-      <Input
-        value={companyName}
-        onChange={setCompanyName}
-        label="Your company's legal name"
-        invalid={errors.has("name")}
-      />
-      <Input
-        value={streetAddress}
-        onChange={setStreetAddress}
-        label="Street address, apt number"
-        invalid={errors.has("street_address")}
-      />
-      <div className="grid gap-3 md:grid-cols-3">
-        <Input value={city} onChange={setCity} label="City" invalid={errors.has("city")} />
-        <Select
-          value={state}
-          onChange={setState}
-          placeholder="Choose State"
-          options={usStates.map(({ name, code }) => ({ value: code, label: name }))}
-          label="State"
-          invalid={errors.has("state")}
+    <Form {...form}>
+      <form
+        className="grid gap-4"
+        onSubmit={(e) => {
+          e.preventDefault();
+          void onSubmit();
+        }}
+      >
+        <FormField
+          control={form.control}
+          name="legal_name"
+          render={({ field }) => (
+            <FormItem>
+              <FormLabel>Your full legal name</FormLabel>
+              <FormControl>
+                <Input {...field} autoFocus />
+              </FormControl>
+              <FormMessage />
+            </FormItem>
+          )}
         />
-        <Input
-          value={zipCode}
-          onChange={setZipCode}
-          label="ZIP code"
-          invalid={errors.has("zip_code")}
-          help={errors.has("zip_code") ? "Enter a valid ZIP code (5 or 9 digits)" : undefined}
+
+        <FormField
+          control={form.control}
+          name="company.name"
+          render={({ field }) => (
+            <FormItem>
+              <FormLabel>Your company's legal name</FormLabel>
+              <FormControl>
+                <Input {...field} />
+              </FormControl>
+              <FormMessage />
+            </FormItem>
+          )}
+        />
+
+        <FormField
+          control={form.control}
+          name="company.street_address"
+          render={({ field }) => (
+            <FormItem>
+              <FormLabel>Street address, apt number</FormLabel>
+              <FormControl>
+                <Input {...field} />
+              </FormControl>
+              <FormMessage />
+            </FormItem>
+          )}
         />
-      </div>
-      <div className="text-xs">Flexile is only available for companies based in the United States.</div>
-      <MutationButton mutation={submit} idleVariant="primary" type="submit" loadingText="Saving...">
-        Continue
-      </MutationButton>
-    </form>
+
+        <div className="grid gap-3 md:grid-cols-3">
+          <FormField
+            control={form.control}
+            name="company.city"
+            render={({ field }) => (
+              <FormItem>
+                <FormLabel>City</FormLabel>
+                <FormControl>
+                  <Input {...field} />
+                </FormControl>
+                <FormMessage />
+              </FormItem>
+            )}
+          />
+
+          <FormField
+            control={form.control}
+            name="company.state"
+            render={({ field }) => (
+              <FormItem>
+                <FormLabel>State</FormLabel>
+                <FormControl>
+                  <ComboBox
+                    {...field}
+                    placeholder="Choose State"
+                    options={usStates.map(({ name, code }) => ({ value: code, label: name }))}
+                  />
+                </FormControl>
+                <FormMessage />
+              </FormItem>
+            )}
+          />
+
+          <FormField
+            control={form.control}
+            name="company.zip_code"
+            render={({ field }) => (
+              <FormItem>
+                <FormLabel>ZIP code</FormLabel>
+                <FormControl>
+                  <Input {...field} />
+                </FormControl>
+                <FormMessage />
+              </FormItem>
+            )}
+          />
+        </div>
+
+        <div className="text-xs">Flexile is only available for companies based in the United States.</div>
+
+        <MutationStatusButton mutation={submit} idleVariant="primary" type="submit" loadingText="Saving...">
+          Continue
+        </MutationStatusButton>
+      </form>
+    </Form>
   );
 };
---FILE---
@@ -1,5 +1,6 @@
-import React, { useEffect } from "react";
-import Select from "@/components/Select";
+import React, { useEffect, useId } from "react";
+import ComboBox from "@/components/ComboBox";
+import { Label } from "@/components/ui/label";
 import { DocumentTemplateType, trpc } from "@/trpc/client";
 
 const TemplateSelector = ({
@@ -14,6 +15,7 @@ const TemplateSelector = ({
   companyId: string | null;
   type: DocumentTemplateType;
 }) => {
+  const uid = useId();
   const [templates] = trpc.documents.templates.list.useSuspenseQuery({ companyId, type, signable: true });
   const filteredTemplates = templates.filter(
     (template) => !template.generic || !templates.some((t) => !t.generic && t.type === template.type),
@@ -22,13 +24,16 @@ const TemplateSelector = ({
     if (!filteredTemplates.some((t) => t.id === selected)) setSelected(filteredTemplates[0]?.id ?? null);
   }, [filteredTemplates]);
   return filteredTemplates.length > 1 ? (
-    <Select
-      label="Contract"
-      value={selected}
-      options={filteredTemplates.map((t) => ({ label: t.name, value: t.id }))}
-      onChange={setSelected}
-      {...props}
-    />
+    <>
+      <Label htmlFor={`template-${uid}`}>Contract</Label>
+      <ComboBox
+        id={`template-${uid}`}
+        value={selected ?? ""}
+        options={filteredTemplates.map((t) => ({ label: t.name, value: t.id }))}
+        onChange={setSelected}
+        {...props}
+      />
+    </>
   ) : null;
 };
 
---FILE---
@@ -213,9 +213,9 @@ export default function EditTemplatePage() {
       }
       headerActions={
         <Button variant="outline" asChild>
-          <Link href="/document_templates">
+          <Link href="/documents">
             <ArrowLeftIcon className="size-4" />
-            Back to templates
+            Back to documents
           </Link>
         </Button>
       }
---FILE---
@@ -1,144 +0,0 @@
-"use client";
-import { InformationCircleIcon } from "@heroicons/react/24/outline";
-import { FilePlusIcon, FileTextIcon, GavelIcon, PercentIcon } from "lucide-react";
-import Link from "next/link";
-import { useRouter } from "next/navigation";
-import { useMemo, useState } from "react";
-import DataTable, { createColumnHelper, useTable } from "@/components/DataTable";
-import Modal from "@/components/Modal";
-import MutationButton from "@/components/MutationButton";
-import { Alert, AlertDescription } from "@/components/ui/alert";
-import { Button } from "@/components/ui/button";
-import { DocumentTemplateType } from "@/db/enums";
-import { useCurrentCompany, useCurrentUser } from "@/global";
-import type { RouterOutput } from "@/trpc";
-import { trpc } from "@/trpc/client";
-import { formatDate } from "@/utils/time";
-import DocumentsLayout from "../documents/Layout";
-
-type Template = RouterOutput["documents"]["templates"]["list"][number];
-const typeLabels = {
-  [DocumentTemplateType.ConsultingContract]: "Agreement",
-  [DocumentTemplateType.EquityPlanContract]: "Equity plan",
-  [DocumentTemplateType.BoardConsent]: "Board consent",
-};
-
-const columnHelper = createColumnHelper<Template>();
-const columns = [
-  columnHelper.accessor("name", {
-    header: "Template",
-    cell: (info) => (
-      <Link href={`/document_templates/${info.row.original.id}`} className="after:absolute after:inset-0">
-        {info.getValue()}
-      </Link>
-    ),
-  }),
-  columnHelper.simple("type", "Type", (value) => typeLabels[value]),
-  columnHelper.simple("updatedAt", "Last updated", formatDate),
-];
-
-export default function TemplatesPage() {
-  const user = useCurrentUser();
-  const router = useRouter();
-  const company = useCurrentCompany();
-  const [templates, { refetch }] = trpc.documents.templates.list.useSuspenseQuery({ companyId: company.id });
-  const filteredTemplates = useMemo(
-    () =>
-      company.id && templates.length > 1
-        ? templates.filter(
-            (template) => !template.generic || !templates.some((t) => !t.generic && t.type === template.type),
-          )
-        : templates,
-    [templates],
-  );
-  const table = useTable({ columns, data: filteredTemplates });
-  const [showTemplateModal, setShowTemplateModal] = useState(false);
-  const create = trpc.documents.templates.create.useMutation({
-    onSuccess: (id) => {
-      void refetch();
-      router.push(`/document_templates/${id}`);
-    },
-  });
-
-  return (
-    <DocumentsLayout
-      headerActions={
-        user.activeRole === "administrator" || user.activeRole === "lawyer" ? (
-          <>
-            <Button onClick={() => setShowTemplateModal(true)}>
-              <FilePlusIcon className="size-4" />
-              New template
-            </Button>
-
-            <Modal title="Select template type" open={showTemplateModal} onClose={() => setShowTemplateModal(false)}>
-              <div className="grid gap-4">
-                <Alert>
-                  <InformationCircleIcon />
-                  <AlertDescription>
-                    By creating a custom document template, you acknowledge that Flexile shall not be liable for any
-                    claims, liabilities, or damages arising from or related to such documents. See our{" "}
-                    <Link href="/terms" className="text-blue-600 hover:underline">
-                      Terms of Service
-                    </Link>{" "}
-                    for more details.
-                  </AlertDescription>
-                </Alert>
-                <div className="grid grid-cols-2 gap-4">
-                  <MutationButton
-                    idleVariant="outline"
-                    className="h-auto rounded-md p-6"
-                    mutation={create}
-                    param={{
-                      companyId: company.id,
-                      name: "Consulting agreement",
-                      type: DocumentTemplateType.ConsultingContract,
-                    }}
-                  >
-                    <div className="flex flex-col items-center">
-                      <FileTextIcon className="size-6" />
-                      <span className="mt-2">Consulting agreement</span>
-                    </div>
-                  </MutationButton>
-                  <MutationButton
-                    idleVariant="outline"
-                    className="h-auto rounded-md p-6"
-                    mutation={create}
-                    param={{
-                      companyId: company.id,
-                      name: "Equity grant contract",
-                      type: DocumentTemplateType.EquityPlanContract,
-                    }}
-                  >
-                    <div className="flex flex-col items-center">
-                      <PercentIcon className="size-6" />
-                      <span className="mt-2">Equity grant contract</span>
-                    </div>
-                  </MutationButton>
-                  <MutationButton
-                    idleVariant="outline"
-                    className="h-auto rounded-md p-6"
-                    mutation={create}
-                    param={{
-                      companyId: company.id,
-                      name: "Option grant board consent",
-                      type: DocumentTemplateType.BoardConsent,
-                    }}
-                  >
-                    <div className="flex flex-col items-center">
-                      <GavelIcon className="size-6" />
-                      <span className="mt-2 whitespace-normal">Option grant board consent</span>
-                    </div>
-                  </MutationButton>
-                </div>
-              </div>
-            </Modal>
-          </>
-        ) : null
-      }
-    >
-      <div className="overflow-x-auto">
-        <DataTable table={table} />
-      </div>
-    </DocumentsLayout>
-  );
-}
---FILE---
@@ -1,36 +0,0 @@
-"use client";
-
-import { useMemo } from "react";
-import MainLayout from "@/components/layouts/Main";
-import Tabs from "@/components/Tabs";
-import { useCurrentUser } from "@/global";
-
-const DocumentsLayout = ({
-  headerActions,
-  children,
-}: {
-  headerActions?: React.ReactNode;
-  children: React.ReactNode;
-}) => {
-  const user = useCurrentUser();
-  const showDocumentTemplates = useMemo(
-    () => user.activeRole === "administrator" || user.activeRole === "lawyer",
-    [user.activeRole],
-  );
-
-  return (
-    <MainLayout title="Documents" headerActions={headerActions}>
-      {showDocumentTemplates ? (
-        <Tabs
-          links={[
-            { label: "Signatures", route: "/documents" },
-            { label: "Templates", route: "/document_templates" },
-          ]}
-        />
-      ) : null}
-      {children}
-    </MainLayout>
-  );
-};
-
-export default DocumentsLayout;
---FILE---
@@ -1,30 +1,212 @@
 "use client";
-import { BriefcaseIcon, CheckCircleIcon, PaperAirplaneIcon } from "@heroicons/react/24/outline";
-import { useMutation } from "@tanstack/react-query";
-import { parseAsInteger, useQueryState } from "nuqs";
-import React, { useState } from "react";
+import { ArrowDownTrayIcon, InformationCircleIcon } from "@heroicons/react/16/solid";
+import { BriefcaseIcon, CheckCircleIcon, PaperAirplaneIcon, PencilIcon } from "@heroicons/react/24/outline";
+import { skipToken, useMutation } from "@tanstack/react-query";
+import { getFilteredRowModel, getSortedRowModel } from "@tanstack/react-table";
+import { FileTextIcon, GavelIcon, PercentIcon } from "lucide-react";
+import type { Route } from "next";
+import Link from "next/link";
+import { useRouter } from "next/navigation";
+import { useQueryState } from "nuqs";
+import React, { useEffect, useMemo, useState } from "react";
+import DocusealForm from "@/app/documents/DocusealForm";
+import DataTable, { createColumnHelper, useTable } from "@/components/DataTable";
 import Input from "@/components/Input";
+import MainLayout from "@/components/layouts/Main";
 import Modal from "@/components/Modal";
 import MutationButton from "@/components/MutationButton";
 import Placeholder from "@/components/Placeholder";
-import Select from "@/components/Select";
+import Status, { type Variant as StatusVariant } from "@/components/Status";
 import { Alert, AlertDescription, AlertTitle } from "@/components/ui/alert";
 import { Button } from "@/components/ui/button";
+import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from "@/components/ui/table";
 import { useCurrentCompany, useCurrentUser } from "@/global";
-import { trpc } from "@/trpc/client";
+import type { RouterOutput } from "@/trpc";
+import { DocumentTemplateType, DocumentType, trpc } from "@/trpc/client";
+import { assertDefined } from "@/utils/assert";
 import { formatDate } from "@/utils/time";
-import DocumentsLayout from "./Layout";
-import DocumentsList from "./List";
+
+type Document = RouterOutput["documents"]["list"][number];
+type SignableDocument = Document & { docusealSubmissionId: number };
+
+const typeLabels = {
+  [DocumentType.ConsultingContract]: "Agreement",
+  [DocumentType.ShareCertificate]: "Certificate",
+  [DocumentType.TaxDocument]: "Tax form",
+  [DocumentType.ExerciseNotice]: "Exercise notice",
+  [DocumentType.EquityPlanContract]: "Equity plan",
+  [DocumentType.BoardConsent]: "Board consent",
+};
+
+const templateTypeLabels = {
+  [DocumentTemplateType.ConsultingContract]: "Agreement",
+  [DocumentTemplateType.EquityPlanContract]: "Equity plan",
+  [DocumentTemplateType.BoardConsent]: "Board consent",
+};
+
+const getCompletedAt = (document: Document) =>
+  document.signatories.every((signatory) => signatory.signedAt)
+    ? document.signatories.reduce<Date | null>(
+        (acc, signatory) =>
+          acc ? (signatory.signedAt && signatory.signedAt > acc ? signatory.signedAt : acc) : signatory.signedAt,
+        null,
+      )
+    : undefined;
+
+function getStatus(document: Document): { variant: StatusVariant | undefined; name: string; text: string } {
+  const completedAt = getCompletedAt(document);
+
+  switch (document.type) {
+    case DocumentType.TaxDocument:
+      if (document.name.startsWith("W-") || completedAt) {
+        return {
+          variant: "success",
+          name: "Signed",
+          text: completedAt ? `Filed on ${formatDate(completedAt)}` : "Signed",
+        };
+      }
+      return { variant: undefined, name: "Ready for filing", text: "Ready for filing" };
+    case DocumentType.ShareCertificate:
+    case DocumentType.ExerciseNotice:
+      return { variant: "success", name: "Issued", text: "Issued" };
+    case DocumentType.BoardConsent:
+    case DocumentType.ConsultingContract:
+    case DocumentType.EquityPlanContract:
+      if (document.type === DocumentType.BoardConsent && !document.lawyerApproved) {
+        return { variant: "secondary", name: "Awaiting approval", text: "Awaiting approval" };
+      }
+      return completedAt
+        ? { variant: "success", name: "Signed", text: "Signed" }
+        : { variant: "critical", name: "Signature required", text: "Signature required" };
+  }
+}
+
+const EditTemplates = () => {
+  const company = useCurrentCompany();
+  const router = useRouter();
+
+  const [open, setOpen] = useState(false);
+  const [templates, { refetch: refetchTemplates }] = trpc.documents.templates.list.useSuspenseQuery({
+    companyId: company.id,
+  });
+  const filteredTemplates = useMemo(
+    () =>
+      company.id && templates.length > 1
+        ? templates.filter(
+            (template) => !template.generic || !templates.some((t) => !t.generic && t.type === template.type),
+          )
+        : templates,
+    [templates],
+  );
+  const createTemplate = trpc.documents.templates.create.useMutation({
+    onSuccess: (id) => {
+      void refetchTemplates();
+      router.push(`/document_templates/${id}`);
+    },
+  });
+
+  return (
+    <>
+      <Button variant="outline" size="small" onClick={() => setOpen(true)}>
+        <PencilIcon className="size-4" />
+        Edit templates
+      </Button>
+      <Modal open={open} onClose={() => setOpen(false)} title="Edit templates">
+        <div className="grid gap-4">
+          <Table>
+            <TableHeader>
+              <TableRow>
+                <TableHead>Name</TableHead>
+                <TableHead>Type</TableHead>
+              </TableRow>
+            </TableHeader>
+            <TableBody>
+              {filteredTemplates.map((template) => (
+                <TableRow key={template.id}>
+                  <TableCell>
+                    <Link href={`/document_templates/${template.id}`} className="after:absolute after:inset-0">
+                      {template.name}
+                    </Link>
+                  </TableCell>
+                  <TableCell>{templateTypeLabels[template.type]}</TableCell>
+                </TableRow>
+              ))}
+            </TableBody>
+          </Table>
+          <h3 className="text-lg font-medium">Create a new template</h3>
+          <Alert>
+            <InformationCircleIcon />
+            <AlertDescription>
+              By creating a custom document template, you acknowledge that Flexile shall not be liable for any claims,
+              liabilities, or damages arising from or related to such documents. See our{" "}
+              <Link href="/terms" className="text-blue-600 hover:underline">
+                Terms of Service
+              </Link>{" "}
+              for more details.
+            </AlertDescription>
+          </Alert>
+          <div className="grid grid-cols-2 gap-4">
+            <MutationButton
+              idleVariant="outline"
+              className="h-auto rounded-md p-6"
+              mutation={createTemplate}
+              param={{
+                companyId: company.id,
+                name: "Consulting agreement",
+                type: DocumentTemplateType.ConsultingContract,
+              }}
+            >
+              <div className="flex flex-col items-center">
+                <FileTextIcon className="size-6" />
+                <span className="mt-2">Consulting agreement</span>
+              </div>
+            </MutationButton>
+            <MutationButton
+              idleVariant="outline"
+              className="h-auto rounded-md p-6"
+              mutation={createTemplate}
+              param={{
+                companyId: company.id,
+                name: "Equity grant contract",
+                type: DocumentTemplateType.EquityPlanContract,
+              }}
+            >
+              <div className="flex flex-col items-center">
+                <PercentIcon className="size-6" />
+                <span className="mt-2">Equity grant contract</span>
+              </div>
+            </MutationButton>
+            <MutationButton
+              idleVariant="outline"
+              className="h-auto rounded-md p-6"
+              mutation={createTemplate}
+              param={{
+                companyId: company.id,
+                name: "Option grant board consent",
+                type: DocumentTemplateType.BoardConsent,
+              }}
+            >
+              <div className="flex flex-col items-center">
+                <GavelIcon className="size-6" />
+                <span className="mt-2 whitespace-normal">Option grant board consent</span>
+              </div>
+            </MutationButton>
+          </div>
+        </div>
+      </Modal>
+    </>
+  );
+};
 
 export default function DocumentsPage() {
   const user = useCurrentUser();
   const company = useCurrentCompany();
   const [showInviteModal, setShowInviteModal] = useState(false);
-  const userId = user.activeRole === "administrator" || user.activeRole === "lawyer" ? null : user.id;
+  const isCompanyRepresentative = user.activeRole === "administrator" || user.activeRole === "lawyer";
+  const userId = isCompanyRepresentative ? null : user.id;
 
-  const [years] = trpc.documents.years.useSuspenseQuery({ companyId: company.id, userId });
-  const defaultYear = years[0] ?? new Date().getFullYear();
-  const [year, setYear] = useQueryState("year", parseAsInteger.withDefault(defaultYear));
+  const currentYear = new Date().getFullYear();
+  const [documents] = trpc.documents.list.useSuspenseQuery({ companyId: company.id, userId });
 
   const [lawyerEmail, setLawyerEmail] = useState("");
   const inviteLawyer = trpc.lawyers.invite.useMutation();
@@ -39,31 +221,173 @@ export default function DocumentsPage() {
     },
   });
 
+  const columnHelper = createColumnHelper<Document>();
+  const [downloadDocument, setDownloadDocument] = useState<bigint | null>(null);
+  const { data: downloadUrl } = trpc.documents.getUrl.useQuery(
+    downloadDocument ? { companyId: company.id, id: downloadDocument } : skipToken,
+  );
+  const [signDocumentParam] = useQueryState("sign");
+  const [signDocumentId, setSignDocumentId] = useState<bigint | null>(null);
+  const isSignable = (document: Document): document is SignableDocument => {
+    if (document.type === DocumentType.BoardConsent && !document.lawyerApproved) {
+      return false;
+    }
+
+    if (
+      document.type === DocumentType.BoardConsent &&
+      user.activeRole === "administrator" &&
+      !user.roles.administrator?.isBoardMember
+    ) {
+      return false;
+    }
+
+    return !!document.docusealSubmissionId && document.signatories.some((signatory) => !signatory.signedAt);
+  };
+  const isLawyerApprovable = (document: Document): document is SignableDocument =>
+    document.type === DocumentType.BoardConsent && !document.lawyerApproved;
+  const signDocument = signDocumentId
+    ? documents.find(
+        (document): document is SignableDocument =>
+          document.id === signDocumentId && (isSignable(document) || isLawyerApprovable(document)),
+      )
+    : null;
+  useEffect(() => {
+    const document = signDocumentParam ? documents.find((document) => document.id === BigInt(signDocumentParam)) : null;
+    if (document && (isSignable(document) || isLawyerApprovable(document))) setSignDocumentId(document.id);
+  }, [documents, signDocumentParam]);
+  useEffect(() => {
+    if (downloadUrl) window.location.href = downloadUrl;
+  }, [downloadUrl]);
+
+  const columns = useMemo(
+    () =>
+      [
+        userId && user.activeRole === "contractorOrInvestor"
+          ? null
+          : columnHelper.accessor(
+              (row) =>
+                assertDefined(row.signatories.find((signatory) => signatory.title !== "Company Representative")).name,
+              { header: "Signer" },
+            ),
+        columnHelper.simple("name", "Document"),
+        columnHelper.accessor((row) => typeLabels[row.type], {
+          header: "Type",
+          meta: { filterOptions: [...new Set(documents.map((document) => typeLabels[document.type]))] },
+        }),
+        columnHelper.accessor("createdAt", {
+          header: "Date",
+          cell: (info) => formatDate(info.getValue()),
+          meta: {
+            filterOptions: [...new Set(documents.map((document) => document.createdAt.getFullYear().toString()))],
+          },
+          filterFn: (row, _, filterValue) =>
+            Array.isArray(filterValue) && filterValue.includes(row.original.createdAt.getFullYear().toString()),
+        }),
+        columnHelper.accessor((row) => getStatus(row).name, {
+          header: "Status",
+          meta: { filterOptions: [...new Set(documents.map((document) => getStatus(document).name))] },
+          cell: (info) => {
+            const { variant, text } = getStatus(info.row.original);
+            return <Status variant={variant}>{text}</Status>;
+          },
+        }),
+        columnHelper.display({
+          id: "actions",
+          cell: (info) => {
+            const document = info.row.original;
+
+            if (
+              document.type === DocumentType.BoardConsent &&
+              user.activeRole === "lawyer" &&
+              !document.lawyerApproved
+            ) {
+              return (
+                <Button variant="outline" size="small" onClick={() => setSignDocumentId(document.id)}>
+                  Approve
+                </Button>
+              );
+            }
+
+            return (
+              <>
+                {isSignable(document) ? (
+                  <Button variant="outline" size="small" onClick={() => setSignDocumentId(document.id)}>
+                    Review & sign
+                  </Button>
+                ) : null}
+                {document.attachment ? (
+                  <Button variant="outline" size="small" asChild>
+                    <a href={document.attachment} download>
+                      <ArrowDownTrayIcon className="size-4" />
+                      Download
+                    </a>
+                  </Button>
+                ) : document.docusealSubmissionId && document.signatories.every((signatory) => signatory.signedAt) ? (
+                  <Button variant="outline" size="small" onClick={() => setDownloadDocument(document.id)}>
+                    <ArrowDownTrayIcon className="size-4" />
+                    Download
+                  </Button>
+                ) : null}
+              </>
+            );
+          },
+        }),
+      ].filter((column) => !!column),
+    [userId],
+  );
+  const table = useTable({
+    columns,
+    data: documents,
+    initialState: {
+      sorting: [{ id: "createdAt", desc: true }],
+    },
+    getSortedRowModel: getSortedRowModel(),
+    getFilteredRowModel: getFilteredRowModel(),
+  });
+
+  const filingDueDateFor1099DIV = new Date(currentYear, 2, 31);
+
   return (
-    <DocumentsLayout
+    <MainLayout
+      title="Documents"
       headerActions={
-        user.activeRole === "administrator" && company.flags.includes("lawyers") ? (
-          <Button onClick={() => setShowInviteModal(true)}>
-            <BriefcaseIcon className="size-4" />
-            Invite lawyer
-          </Button>
-        ) : null
+        <>
+          {isCompanyRepresentative && documents.length === 0 ? <EditTemplates /> : null}
+          {user.activeRole === "administrator" && company.flags.includes("lawyers") ? (
+            <Button onClick={() => setShowInviteModal(true)}>
+              <BriefcaseIcon className="size-4" />
+              Invite lawyer
+            </Button>
+          ) : null}
+        </>
       }
     >
       <div className="grid gap-4">
-        <div className="flex justify-between">
-          <div>
-            <Select
-              ariaLabel="Filter by year"
-              value={year.toString()}
-              options={years.map((year) => ({ label: year.toString(), value: year.toString() }))}
-              onChange={(value) => {
-                void setYear(parseInt(value, 10));
-              }}
+        {company.flags.includes("irs_tax_forms") &&
+        user.activeRole === "administrator" &&
+        new Date() <= filingDueDateFor1099DIV ? (
+          <Alert className="mb-4">
+            <AlertTitle>Upcoming filing dates for 1099-NEC, 1099-DIV, and 1042-S</AlertTitle>
+            <AlertDescription>
+              We will submit form 1099-NEC to the IRS on {formatDate(new Date(currentYear, 0, 31))}, form 1042-S on{" "}
+              {formatDate(new Date(currentYear, 2, 15))}, and form 1099-DIV on {formatDate(filingDueDateFor1099DIV)}.
+            </AlertDescription>
+          </Alert>
+        ) : null}
+        {documents.length > 0 ? (
+          <>
+            <DataTable
+              table={table}
+              actions={isCompanyRepresentative ? <EditTemplates /> : undefined}
+              searchColumn="Signer"
             />
-          </div>
-        </div>
-        <Documents year={year} />
+            {signDocument ? (
+              <SignDocumentModal document={signDocument} onClose={() => setSignDocumentId(null)} />
+            ) : null}
+          </>
+        ) : (
+          <Placeholder icon={CheckCircleIcon}>No documents yet.</Placeholder>
+        )}
       </div>
       <Modal open={showInviteModal} onClose={() => setShowInviteModal(false)} title="Who's joining?">
         <form>
@@ -87,47 +411,87 @@ export default function DocumentsPage() {
           </MutationButton>
         </form>
       </Modal>
-    </DocumentsLayout>
+    </MainLayout>
   );
 }
 
-const useQuery = (year: number) => {
-  const user = useCurrentUser();
-  const company = useCurrentCompany();
-  const userId = user.activeRole === "administrator" || user.activeRole === "lawyer" ? null : user.id;
-  return trpc.documents.list.useSuspenseQuery({ companyId: company.id, userId, year });
-};
-
-function Documents({ year }: { year: number }) {
+const SignDocumentModal = ({ document, onClose }: { document: SignableDocument; onClose: () => void }) => {
   const user = useCurrentUser();
   const company = useCurrentCompany();
-  const currentYear = new Date().getFullYear();
-  const userId = user.activeRole === "administrator" || user.activeRole === "lawyer" ? null : user.id;
-  const [documents] = useQuery(year);
-
-  const filingDueDateFor1099NEC = new Date(currentYear, 0, 31);
-  const filingDueDateFor1042S = new Date(currentYear, 2, 15);
-  const filingDueDateFor1099DIV = new Date(currentYear, 2, 31);
-
-  const isFilingDueDateApproaching = year === currentYear && new Date() <= filingDueDateFor1099DIV;
+  const [redirectUrl] = useQueryState("next");
+  const router = useRouter();
+  const [{ slug, readonlyFields }] = trpc.documents.templates.getSubmitterSlug.useSuspenseQuery({
+    id: document.docusealSubmissionId,
+    companyId: company.id,
+  });
+  const trpcUtils = trpc.useUtils();
+  const documentLawyerApproval = trpc.documents.approveByLawyer.useMutation({
+    onSuccess: async () => {
+      await trpcUtils.documents.list.invalidate();
+      router.push("/documents");
+      onClose();
+    },
+  });
+  const documentMemberApproval = trpc.documents.approveByMember.useMutation({
+    onSuccess: async () => {
+      await trpcUtils.documents.list.invalidate();
+      router.push("/documents");
+      onClose();
+    },
+  });
+  const signDocument = trpc.documents.sign.useMutation({
+    onSuccess: async (data) => {
+      if (data.complete) {
+        documentMemberApproval.mutate({
+          companyId: company.id,
+          id: data.documentId,
+        });
+      }
+      await trpcUtils.documents.list.refetch();
+      // eslint-disable-next-line @typescript-eslint/consistent-type-assertions -- not ideal, but there's no good way to assert this right now
+      if (redirectUrl) router.push(redirectUrl as Route);
+      else onClose();
+    },
+  });
 
   return (
-    <>
-      {company.flags.includes("irs_tax_forms") && user.activeRole === "administrator" && isFilingDueDateApproaching ? (
-        <Alert className="mb-4">
-          <AlertTitle>Upcoming filing dates for 1099-NEC, 1099-DIV, and 1042-S</AlertTitle>
-          <AlertDescription>
-            We will submit form 1099-NEC to the IRS on {formatDate(filingDueDateFor1099NEC)}, form 1042-S on{" "}
-            {formatDate(filingDueDateFor1042S)}, and form 1099-DIV on {formatDate(filingDueDateFor1099DIV)}.
-          </AlertDescription>
-        </Alert>
-      ) : null}
-
-      {documents.length > 0 ? (
-        <DocumentsList userId={userId} documents={documents} />
-      ) : (
-        <Placeholder icon={CheckCircleIcon}>No documents for {year}.</Placeholder>
+    <Modal open onClose={onClose}>
+      {user.activeRole === "lawyer" && document.type === DocumentType.BoardConsent && (
+        <header className="flex justify-end gap-4">
+          <MutationButton
+            mutation={documentLawyerApproval}
+            param={{ companyId: company.id, id: document.id }}
+            loadingText="Approving..."
+            successText="Approved!"
+            errorText="Failed to approve"
+          >
+            Approve
+          </MutationButton>
+        </header>
       )}
-    </>
+      <DocusealForm
+        src={`https://docuseal.com/s/${slug}`}
+        readonlyFields={readonlyFields}
+        preview={user.activeRole === "lawyer" && document.type === DocumentType.BoardConsent}
+        onComplete={() => {
+          const userIsSigner = document.signatories.some(
+            (signatory) => signatory.id === user.id && signatory.title === "Signer",
+          );
+          const role = userIsSigner
+            ? "Signer"
+            : document.type === DocumentType.BoardConsent
+              ? assertDefined(
+                  document.signatories.find((signatory) => signatory.id === user.id)?.title,
+                  "User is not a board member",
+                )
+              : "Company Representative";
+          signDocument.mutate({
+            companyId: company.id,
+            id: document.id,
+            role,
+          });
+        }}
+      />
+    </Modal>
   );
-}
+};
---FILE---
@@ -108,7 +108,7 @@ const CompanyGrantList = () => {
         <Alert>
           <InformationCircleIcon />
           <AlertDescription>
-            <Link href="/document_templates" className={linkClasses}>
+            <Link href="/documents" className={linkClasses}>
               Create equity plan contract and board consent templates
             </Link>{" "}
             before adding new option grants.
---FILE---
@@ -34,9 +34,9 @@
   --primary-foreground: hsl(0 0% 98%);
   --secondary: hsl(0 0% 96.1%);
   --secondary-foreground: hsl(0 0% 9%);
-  --muted: hsl(0 0% 96.1%);
-  --muted-foreground: hsl(0 0% 45.1%);
-  --accent: hsl(0 0% 96.1%);
+  --muted: hsl(0 0% 80%);
+  --muted-foreground: hsl(0 0% 45%);
+  --accent: hsl(0 0% 93.1%);
   --accent-foreground: hsl(0 0% 9%);
   --destructive: hsl(0 84.2% 60.2%);
   --destructive-foreground: hsl(0 0% 98%);
---FILE---
@@ -10,11 +10,11 @@ import { useParams, useRouter, useSearchParams } from "next/navigation";
 import { useRef, useState } from "react";
 import { z } from "zod";
 import EquityPercentageLockModal from "@/app/invoices/EquityPercentageLockModal";
+import ComboBox from "@/components/ComboBox";
 import DecimalInput from "@/components/DecimalInput";
 import DurationInput from "@/components/DurationInput";
 import Input from "@/components/Input";
 import MainLayout from "@/components/layouts/Main";
-import Select from "@/components/Select";
 import { Button } from "@/components/ui/button";
 import { Card, CardContent } from "@/components/ui/card";
 import { Label } from "@/components/ui/label";
@@ -461,14 +461,14 @@ const Edit = () => {
                       />
                     </TableCell>
                     <TableCell>
-                      <Select
+                      <ComboBox
                         value={expense.category_id.toString()}
                         options={data.company.expenses.categories.map((category) => ({
                           value: category.id.toString(),
                           label: category.name,
                         }))}
                         aria-label="Category"
-                        invalid={expense.errors?.includes("category")}
+                        aria-invalid={expense.errors?.includes("category")}
                         onChange={(value) => updateExpense(rowIndex, { category_id: Number(value) })}
                       />
                     </TableCell>
---FILE---
@@ -15,7 +15,6 @@ import { Decimal } from "decimal.js";
 import { useParams, useRouter } from "next/navigation";
 import { parseAsString, useQueryState } from "nuqs";
 import React, { useEffect, useMemo, useState } from "react";
-import DocumentsList from "@/app/documents/List";
 import DividendStatusIndicator from "@/app/equity/DividendStatusIndicator";
 import EquityGrantExerciseStatusIndicator from "@/app/equity/EquityGrantExerciseStatusIndicator";
 import DetailsModal from "@/app/equity/grants/DetailsModal";
@@ -58,10 +57,6 @@ export default function ContractorPage() {
   const trpcUtils = trpc.useUtils();
   const { id } = useParams<{ id: string }>();
   const [user] = trpc.users.get.useSuspenseQuery({ companyId: company.id, id });
-  const { data: documents } = trpc.documents.list.useQuery(
-    { companyId: company.id, userId: id },
-    { enabled: currentUser.activeRole === "administrator" },
-  );
   const { data: contractor, refetch } = trpc.contractors.get.useQuery(
     { companyId: company.id, userId: id },
     { enabled: currentUser.activeRole === "administrator" },
@@ -134,7 +129,6 @@ export default function ContractorPage() {
     convertiblesData?.convertibleSecurities.length ? ({ label: "Convertibles", tab: `convertibles` } as const) : null,
     equityGrantExercises?.length ? ({ label: "Exercises", tab: `exercises` } as const) : null,
     dividends?.length ? ({ label: "Dividends", tab: `dividends` } as const) : null,
-    (contractor || investor) && ({ label: "Documents", tab: `documents` } as const),
     contractor && company.flags.includes("team_updates") ? ({ label: "Updates", tab: `updates` } as const) : null,
   ].filter((link) => !!link);
   const [selectedTab] = useQueryState("tab", parseAsString.withDefault(tabs[0]?.tab ?? ""));
@@ -447,14 +441,6 @@ export default function ContractorPage() {
             return investor ? <ExercisesTab investorId={investor.id} /> : null;
           case "dividends":
             return investor ? <DividendsTab investorId={investor.id} /> : null;
-          case "documents":
-            return documents ? (
-              documents.length > 0 ? (
-                <DocumentsList userId={id} documents={documents} />
-              ) : (
-                <Placeholder icon={CheckCircleIcon}>All documents will show up here.</Placeholder>
-              )
-            ) : null;
           case "details":
             return (
               <DetailsTab
---FILE---
@@ -1,6 +1,7 @@
-import React, { useState } from "react";
-import Select from "@/components/Select";
+import React, { useId, useState } from "react";
+import ComboBox from "@/components/ComboBox";
 import { Button } from "@/components/ui/button";
+import { Label } from "@/components/ui/label";
 import { useCurrentCompany } from "@/global";
 import { trpc } from "@/trpc/client";
 import ManageModal from "./ManageModal";
@@ -9,21 +10,21 @@ const Selector = ({ value, onChange }: { value: string | null; onChange: (id: st
   const company = useCurrentCompany();
   const [roles] = trpc.roles.list.useSuspenseQuery({ companyId: company.id });
   const [creatingRole, setCreatingRole] = useState(false);
+  const uid = useId();
 
   return (
     <>
-      <Select
-        value={value ?? undefined}
+      <Label htmlFor={`role-${uid}`} className="flex items-center justify-between">
+        Role
+        <Button variant="link" onClick={() => setCreatingRole(true)}>
+          Create new
+        </Button>
+      </Label>
+      <ComboBox
+        id={`role-${uid}`}
+        value={value}
         onChange={onChange}
         options={roles.map((role) => ({ value: role.id, label: role.name }))}
-        label={
-          <div className="flex justify-between">
-            Role
-            <Button variant="link" onClick={() => setCreatingRole(true)}>
-              Create new
-            </Button>
-          </div>
-        }
       />
       {creatingRole ? <ManageModal open onClose={() => setCreatingRole(false)} id={null} onCreated={onChange} /> : null}
     </>
---FILE---
@@ -1,13 +1,12 @@
 import { useMutation, useSuspenseQuery } from "@tanstack/react-query";
 import { Map as ImmutableMap } from "immutable";
 import { set } from "lodash-es";
-import { useEffect, useMemo, useRef, useState } from "react";
+import { useEffect, useId, useMemo, useRef, useState } from "react";
 import { z } from "zod";
 import ComboBox from "@/components/ComboBox";
 import Input from "@/components/Input";
 import MutationButton from "@/components/MutationButton";
 import RadioButtons from "@/components/RadioButtons";
-import Select from "@/components/Select";
 import { Button } from "@/components/ui/button";
 import { Checkbox } from "@/components/ui/checkbox";
 import { Dialog, DialogContent, DialogHeader, DialogTitle } from "@/components/ui/dialog";
@@ -120,6 +119,7 @@ const BankAccountModal = ({ open, billingDetails, bankAccount, onComplete, onClo
   detailsRef.current = details;
   const [errors, setErrors] = useState(new Map<string, string>());
   const previousForms = useRef<Form[] | null>(null);
+  const uid = useId();
 
   const nestedDetails = () => {
     const result = {};
@@ -399,12 +399,15 @@ const BankAccountModal = ({ open, billingDetails, bankAccount, onComplete, onClo
         <DialogHeader>
           <DialogTitle>Bank account</DialogTitle>
         </DialogHeader>
-        <Select
-          value={currency}
-          onChange={(value) => setCurrency(z.enum(currencyCodes).parse(value))}
-          options={CURRENCIES.map(({ value, name }) => ({ value, label: name }))}
-          label="Currency"
-        />
+        <div className="grid gap-2">
+          <Label htmlFor={`currency-${uid}`}>Currency</Label>
+          <ComboBox
+            id={`currency-${uid}`}
+            value={currency}
+            onChange={(value) => setCurrency(z.enum(currencyCodes).parse(value))}
+            options={CURRENCIES.map(({ value, name }) => ({ value, label: name }))}
+          />
+        </div>
 
         {formSwitch ? (
           <Checkbox
@@ -415,14 +418,16 @@ const BankAccountModal = ({ open, billingDetails, bankAccount, onComplete, onClo
             onCheckedChange={() => setSelectedFormIndex((prev) => (prev + 1) % 2)}
           />
         ) : forms.length > 2 ? (
-          <Select
-            value={selectedFormIndex.toString()}
-            onChange={(value) => setSelectedFormIndex(Number(value))}
-            placeholder="Choose account type"
-            options={forms.map((form, i) => ({ value: i.toString(), label: form.title }))}
-            label="Account Type"
-            disabled={isPending}
-          />
+          <div className="grid gap-2">
+            <Label htmlFor={`form-${uid}`}>Account Type</Label>
+            <ComboBox
+              id={`form-${uid}`}
+              value={selectedFormIndex.toString()}
+              onChange={(value) => setSelectedFormIndex(Number(value))}
+              options={forms.map((form, i) => ({ value: i.toString(), label: form.title }))}
+              disabled={isPending}
+            />
+          </div>
         ) : null}
 
         {visibleFields?.map((field) => {
@@ -441,9 +446,9 @@ const BankAccountModal = ({ open, billingDetails, bankAccount, onComplete, onClo
                   </Label>
                   <ComboBox
                     id={field.key}
-                    value={[details.get(field.key) ?? ""]}
-                    onChange={(value: string[]) => {
-                      setDetails((prev) => prev.set(field.key, value[0] ?? null));
+                    value={details.get(field.key) ?? ""}
+                    onChange={(value) => {
+                      setDetails((prev) => prev.set(field.key, value));
                       setTimeout(() => fieldUpdated(field), 0);
                     }}
                     modal
---FILE---
@@ -15,15 +15,13 @@ const ComboBox = ({
   className,
   modal,
   ...props
-}: {
-  options: { value: string; label: string }[];
-  value: string[];
-  multiple?: boolean;
-  onChange: (value: string[]) => void;
-  placeholder?: string;
-  modal?: boolean;
-} & Omit<React.ComponentProps<typeof Button>, "value" | "onChange">) => {
+}: { options: { value: string; label: string }[]; placeholder?: string; modal?: boolean } & (
+  | { multiple: true; value: string[]; onChange: (value: string[]) => void }
+  | { multiple?: false; value: string | null; onChange: (value: string) => void }
+) &
+  Omit<React.ComponentProps<typeof Button>, "value" | "onChange">) => {
   const [open, setOpen] = React.useState(false);
+  const getLabel = (value: string) => options.find((o) => o.value === value)?.label;
 
   return (
     <Popover open={open} onOpenChange={setOpen} modal={modal || false}>
@@ -36,7 +34,7 @@ const ComboBox = ({
           className={cn("justify-between", className)}
         >
           <div className="truncate">
-            {value.length > 0 ? value.map((v) => options.find((o) => o.value === v)?.label).join(", ") : placeholder}
+            {value?.length ? (multiple ? value.map(getLabel).join(", ") : getLabel(value)) : placeholder}
           </div>
           <ChevronsUpDown className="ml-2 size-4 shrink-0 opacity-50" />
         </Button>
@@ -59,12 +57,17 @@ const ComboBox = ({
                           : [...value, currentValue],
                       );
                     } else {
-                      onChange([currentValue]);
+                      onChange(currentValue);
                       setOpen(false);
                     }
                   }}
                 >
-                  <Check className={cn("mr-2 h-4 w-4", value.includes(option.value) ? "opacity-100" : "opacity-0")} />
+                  <Check
+                    className={cn(
+                      "mr-2 h-4 w-4",
+                      multiple ? (value.includes(option.value) ? "opacity-100" : "opacity-0") : option.value === value,
+                    )}
+                  />
                   {option.label}
                 </CommandItem>
               ))}
---FILE---
@@ -12,8 +12,24 @@ import {
   type TableOptions,
   useReactTable,
 } from "@tanstack/react-table";
+import { FilterIcon, SearchIcon } from "lucide-react";
 import React, { useMemo } from "react";
+import { z } from "zod";
+import { Badge } from "@/components/ui/badge";
+import { Button } from "@/components/ui/button";
 import { Checkbox } from "@/components/ui/checkbox";
+import {
+  DropdownMenu,
+  DropdownMenuCheckboxItem,
+  DropdownMenuContent,
+  DropdownMenuItem,
+  DropdownMenuSeparator,
+  DropdownMenuSub,
+  DropdownMenuSubContent,
+  DropdownMenuSubTrigger,
+  DropdownMenuTrigger,
+} from "@/components/ui/dropdown-menu";
+import { Input } from "@/components/ui/input";
 import {
   Table as ShadcnTable,
   TableBody,
@@ -30,6 +46,7 @@ declare module "@tanstack/react-table" {
   // eslint-disable-next-line @typescript-eslint/no-unused-vars
   interface ColumnMeta<TData extends RowData, TValue> {
     numeric?: boolean;
+    filterOptions?: string[];
   }
 }
 
@@ -64,23 +81,44 @@ interface TableProps<T> {
   table: Table<T>;
   caption?: string;
   onRowClicked?: ((row: T) => void) | undefined;
+  actions?: React.ReactNode;
+  searchColumn?: string;
 }
 
-export default function DataTable<T extends RowData>({ table, caption, onRowClicked }: TableProps<T>) {
-  const data = useMemo(() => {
-    const headers = table
-      .getHeaderGroups()
-      .filter((group) => group.headers.some((header) => header.column.columnDef.header));
-    const rows = table.getRowModel().rows;
-    const footers = table
-      .getFooterGroups()
-      .filter((group) => group.headers.some((header) => header.column.columnDef.footer));
-    const firstRow = headers[0] ?? rows[0] ?? footers[0];
-    const lastRow = (footers.length ? footers : rows.length ? rows : headers).at(-1);
-    const sortable = !!table.options.getSortedRowModel;
-    const selectable = !!table.options.enableRowSelection;
-    return { headers, rows, footers, firstRow, lastRow, sortable, selectable };
-  }, [table.getState()]);
+export default function DataTable<T extends RowData>({
+  table,
+  caption,
+  onRowClicked,
+  actions,
+  searchColumn,
+}: TableProps<T>) {
+  const data = useMemo(
+    () => ({
+      headers: table
+        .getHeaderGroups()
+        .filter((group) => group.headers.some((header) => header.column.columnDef.header)),
+      rows: table.getRowModel().rows,
+      footers: table
+        .getFooterGroups()
+        .filter((group) => group.headers.some((header) => header.column.columnDef.footer)),
+    }),
+    [table.getState()],
+  );
+  const sortable = !!table.options.getSortedRowModel;
+  const filterable = !!table.options.getFilteredRowModel;
+  const selectable = !!table.options.enableRowSelection;
+  const filterableColumns = table.getAllColumns().filter((column) => column.columnDef.meta?.filterOptions);
+
+  const activeFilterCount = useMemo(
+    () =>
+      table
+        .getState()
+        .columnFilters.reduce(
+          (count, filter) => count + (Array.isArray(filter.value) ? filter.value.length : filter.value ? 1 : 0),
+          0,
+        ),
+    [table.getState().columnFilters],
+  );
 
   const rowClasses = "py-2 not-print:max-md:grid";
   const cellClasses = (column: Column<T> | null, type?: "header" | "footer") => {
@@ -93,100 +131,202 @@ export default function DataTable<T extends RowData>({ table, caption, onRowClic
   };
 
   return (
-    <ShadcnTable className="caption-top not-print:max-md:grid">
-      {caption ? <TableCaption className="mb-2 text-left text-lg font-bold text-black">{caption}</TableCaption> : null}
-      <TableHeader className="not-print:max-md:hidden">
-        {data.headers.map((headerGroup) => (
-          <TableRow key={headerGroup.id}>
-            {data.selectable ? (
-              <TableHead className={cellClasses(null, "header")}>
-                <Checkbox
-                  checked={table.getIsAllRowsSelected()}
-                  aria-label="Select all"
-                  onCheckedChange={(checked) => table.toggleAllRowsSelected(checked === true)}
+    <div className="grid gap-4">
+      {filterable || actions ? (
+        <div className="flex justify-between">
+          <div className="flex gap-2">
+            {table.options.enableGlobalFilter !== false || searchColumn ? (
+              <div className="relative">
+                <SearchIcon className="text-muted-foreground absolute top-2.5 left-2.5 size-4" />
+                <Input
+                  value={
+                    z
+                      .string()
+                      .nullish()
+                      .parse(
+                        searchColumn ? table.getColumn(searchColumn)?.getFilterValue() : table.getState().globalFilter,
+                      ) ?? ""
+                  }
+                  onChange={(e) =>
+                    searchColumn
+                      ? table.getColumn(searchColumn)?.setFilterValue(e.target.value)
+                      : table.setGlobalFilter(e.target.value)
+                  }
+                  className="w-60 pl-8"
+                  placeholder="Search ..."
                 />
-              </TableHead>
+              </div>
             ) : null}
-            {headerGroup.headers.map((header) => (
-              <TableHead
-                key={header.id}
-                colSpan={header.colSpan}
-                className={`${cellClasses(header.column, "header")} ${data.sortable && header.column.getCanSort() ? "cursor-pointer" : ""}`}
-                aria-sort={
-                  header.column.getIsSorted() === "asc"
-                    ? "ascending"
-                    : header.column.getIsSorted() === "desc"
-                      ? "descending"
-                      : undefined
-                }
-                onClick={() => data.sortable && header.column.getCanSort() && header.column.toggleSorting()}
-              >
-                {!header.isPlaceholder && flexRender(header.column.columnDef.header, header.getContext())}
-                {header.column.getIsSorted() === "asc" && <ChevronUpIcon className="size-5" />}
-                {header.column.getIsSorted() === "desc" && <ChevronDownIcon className="size-5" />}
-              </TableHead>
-            ))}
-          </TableRow>
-        ))}
-      </TableHeader>
-      <TableBody className="not-print:max-md:contents">
-        {data.rows.map((row) => (
-          <TableRow
-            key={row.id}
-            className={`translate-x-0 ${rowClasses}`}
-            data-state={row.getIsSelected() ? "selected" : undefined}
-            onClick={() => onRowClicked?.(row.original)}
-          >
-            {data.selectable ? (
-              <TableCell className={cellClasses(null)} onClick={(e) => e.stopPropagation()}>
-                <Checkbox
-                  checked={row.getIsSelected()}
-                  aria-label="Select row"
-                  disabled={!row.getCanSelect()}
-                  onCheckedChange={row.getToggleSelectedHandler()}
-                />
-              </TableCell>
-            ) : null}
-            {row.getVisibleCells().map((cell) => (
-              <TableCell
-                key={cell.id}
-                className={`${cellClasses(cell.column)} ${cell.column.id === "actions" ? "md:text-right print:hidden" : ""}`}
-                onClick={(e) => cell.column.id === "actions" && e.stopPropagation()}
-              >
-                {typeof cell.column.columnDef.header === "string" && (
-                  <div className="text-gray-500 md:hidden print:hidden" aria-hidden>
-                    {cell.column.columnDef.header}
-                  </div>
-                )}
-                {flexRender(cell.column.columnDef.cell, cell.getContext())}
-              </TableCell>
-            ))}
-          </TableRow>
-        ))}
-      </TableBody>
-      {data.footers.length > 0 && (
-        <TableFooter>
-          {data.footers.map((footerGroup) => (
-            <TableRow key={footerGroup.id} className={rowClasses}>
-              {data.selectable ? <TableCell className={cellClasses(null, "footer")} /> : null}
-              {footerGroup.headers.map((header) => (
-                <TableCell key={header.id} className={cellClasses(header.column, "footer")} colSpan={header.colSpan}>
-                  {header.isPlaceholder ? null : (
-                    <>
-                      {typeof header.column.columnDef.header === "string" && (
-                        <div className="text-gray-500 md:hidden print:hidden" aria-hidden>
-                          {header.column.columnDef.header}
-                        </div>
+            {filterableColumns.length > 0 ? (
+              <DropdownMenu>
+                <DropdownMenuTrigger asChild>
+                  <Button variant="outline" size="small">
+                    <div className="flex items-center gap-1">
+                      <FilterIcon className="size-4" />
+                      Filter
+                      {activeFilterCount > 0 && (
+                        <Badge variant="secondary" className="rounded-sm px-1 font-normal">
+                          {activeFilterCount}
+                        </Badge>
                       )}
-                      {flexRender(header.column.columnDef.footer, header.getContext())}
+                    </div>
+                  </Button>
+                </DropdownMenuTrigger>
+                <DropdownMenuContent>
+                  {filterableColumns.map((column) => {
+                    const filterValue = z.array(z.string()).nullish().parse(column.getFilterValue());
+                    return (
+                      <DropdownMenuSub key={column.id}>
+                        <DropdownMenuSubTrigger>
+                          <div className="flex items-center gap-1">
+                            <span>{typeof column.columnDef.header === "string" ? column.columnDef.header : ""}</span>
+                            {Array.isArray(filterValue) && filterValue.length > 0 && (
+                              <Badge variant="secondary" className="rounded-sm px-1 font-normal">
+                                {filterValue.length}
+                              </Badge>
+                            )}
+                          </div>
+                        </DropdownMenuSubTrigger>
+                        <DropdownMenuSubContent>
+                          <DropdownMenuCheckboxItem
+                            checked={!filterValue?.length}
+                            onCheckedChange={() => column.setFilterValue(undefined)}
+                          >
+                            All
+                          </DropdownMenuCheckboxItem>
+                          {column.columnDef.meta?.filterOptions?.map((option) => (
+                            <DropdownMenuCheckboxItem
+                              key={option}
+                              checked={filterValue?.includes(option) ?? false}
+                              onCheckedChange={(checked) =>
+                                column.setFilterValue(
+                                  checked
+                                    ? [...(filterValue ?? []), option]
+                                    : filterValue && filterValue.length > 1
+                                      ? filterValue.filter((o) => o !== option)
+                                      : undefined,
+                                )
+                              }
+                            >
+                              {option}
+                            </DropdownMenuCheckboxItem>
+                          ))}
+                        </DropdownMenuSubContent>
+                      </DropdownMenuSub>
+                    );
+                  })}
+                  {activeFilterCount > 0 && (
+                    <>
+                      <DropdownMenuSeparator />
+                      <DropdownMenuItem variant="destructive" onSelect={() => table.resetColumnFilters()}>
+                        Clear all filters
+                      </DropdownMenuItem>
                     </>
                   )}
+                </DropdownMenuContent>
+              </DropdownMenu>
+            ) : null}
+          </div>
+          <div className="flex gap-2">{actions}</div>
+        </div>
+      ) : null}
+      <ShadcnTable className="caption-top not-print:max-md:grid">
+        {caption ? (
+          <TableCaption className="mb-2 text-left text-lg font-bold text-black">{caption}</TableCaption>
+        ) : null}
+        <TableHeader className="not-print:max-md:hidden">
+          {data.headers.map((headerGroup) => (
+            <TableRow key={headerGroup.id}>
+              {selectable ? (
+                <TableHead className={cellClasses(null, "header")}>
+                  <Checkbox
+                    checked={table.getIsAllRowsSelected()}
+                    aria-label="Select all"
+                    onCheckedChange={(checked) => table.toggleAllRowsSelected(checked === true)}
+                  />
+                </TableHead>
+              ) : null}
+              {headerGroup.headers.map((header) => (
+                <TableHead
+                  key={header.id}
+                  colSpan={header.colSpan}
+                  className={`${cellClasses(header.column, "header")} ${sortable && header.column.getCanSort() ? "cursor-pointer" : ""}`}
+                  aria-sort={
+                    header.column.getIsSorted() === "asc"
+                      ? "ascending"
+                      : header.column.getIsSorted() === "desc"
+                        ? "descending"
+                        : undefined
+                  }
+                  onClick={() => sortable && header.column.getCanSort() && header.column.toggleSorting()}
+                >
+                  {!header.isPlaceholder && flexRender(header.column.columnDef.header, header.getContext())}
+                  {header.column.getIsSorted() === "asc" && <ChevronUpIcon className="inline size-5" />}
+                  {header.column.getIsSorted() === "desc" && <ChevronDownIcon className="inline size-5" />}
+                </TableHead>
+              ))}
+            </TableRow>
+          ))}
+        </TableHeader>
+        <TableBody className="not-print:max-md:contents">
+          {data.rows.map((row) => (
+            <TableRow
+              key={row.id}
+              className={rowClasses}
+              data-state={row.getIsSelected() ? "selected" : undefined}
+              onClick={() => onRowClicked?.(row.original)}
+            >
+              {selectable ? (
+                <TableCell className={cellClasses(null)} onClick={(e) => e.stopPropagation()}>
+                  <Checkbox
+                    checked={row.getIsSelected()}
+                    aria-label="Select row"
+                    disabled={!row.getCanSelect()}
+                    onCheckedChange={row.getToggleSelectedHandler()}
+                  />
+                </TableCell>
+              ) : null}
+              {row.getVisibleCells().map((cell) => (
+                <TableCell
+                  key={cell.id}
+                  className={`${cellClasses(cell.column)} ${cell.column.id === "actions" ? "md:text-right print:hidden" : ""}`}
+                  onClick={(e) => cell.column.id === "actions" && e.stopPropagation()}
+                >
+                  {typeof cell.column.columnDef.header === "string" && (
+                    <div className="text-gray-500 md:hidden print:hidden" aria-hidden>
+                      {cell.column.columnDef.header}
+                    </div>
+                  )}
+                  {flexRender(cell.column.columnDef.cell, cell.getContext())}
                 </TableCell>
               ))}
             </TableRow>
           ))}
-        </TableFooter>
-      )}
-    </ShadcnTable>
+        </TableBody>
+        {data.footers.length > 0 && (
+          <TableFooter>
+            {data.footers.map((footerGroup) => (
+              <TableRow key={footerGroup.id} className={rowClasses}>
+                {selectable ? <TableCell className={cellClasses(null, "footer")} /> : null}
+                {footerGroup.headers.map((header) => (
+                  <TableCell key={header.id} className={cellClasses(header.column, "footer")} colSpan={header.colSpan}>
+                    {header.isPlaceholder ? null : (
+                      <>
+                        {typeof header.column.columnDef.header === "string" && (
+                          <div className="text-gray-500 md:hidden print:hidden" aria-hidden>
+                            {header.column.columnDef.header}
+                          </div>
+                        )}
+                        {flexRender(header.column.columnDef.footer, header.getContext())}
+                      </>
+                    )}
+                  </TableCell>
+                ))}
+              </TableRow>
+            ))}
+          </TableFooter>
+        )}
+      </ShadcnTable>
+    </div>
   );
 }
---FILE---
@@ -15,7 +15,7 @@ export type InputProps = Omit<
   suffix?: React.ReactNode;
   help?: React.ReactNode;
   invalid?: boolean | undefined;
-  ref?: React.RefObject<(HTMLInputElement | HTMLTextAreaElement) | null>;
+  ref?: React.Ref<(HTMLInputElement | HTMLTextAreaElement) | null>;
   type?: "text" | "date" | "datetime-local" | "email" | "password" | "url" | "textarea";
   onChange?: (text: string) => void;
   value?: string | null;
@@ -65,7 +65,8 @@ const Input = ({
           <Textarea
             id={inputId}
             ref={(e: HTMLTextAreaElement) => {
-              if (ref) ref.current = e;
+              if (typeof ref === "function") ref(e);
+              else if (ref) ref.current = e;
             }}
             value={value ?? ""}
             onChange={(e: React.ChangeEvent<HTMLTextAreaElement>) => onChange?.(e.target.value)}
@@ -77,7 +78,8 @@ const Input = ({
             id={inputId}
             ref={(e: HTMLInputElement) => {
               inputRef.current = e;
-              if (ref) ref.current = e;
+              if (typeof ref === "function") ref(e);
+              else if (ref) ref.current = e;
             }}
             type={type}
             value={value ?? ""}
---FILE---
@@ -4,16 +4,17 @@ import * as React from "react";
 import { cn } from "@/utils";
 
 const buttonVariants = cva(
-  "inline-flex items-center justify-center px-4 border rounded-full gap-1.5 whitespace-nowrap cursor-pointer disabled:opacity-50 [&[inert]]:opacity-50 disabled:pointer-events-none",
+  "inline-flex items-center justify-center px-3 border rounded-lg gap-1.5 whitespace-nowrap cursor-pointer disabled:opacity-50 [&[inert]]:opacity-50 disabled:pointer-events-none",
   {
     variants: {
       variant: {
         default: "bg-black text-white border-black hover:bg-blue-600 hover:border-blue-600",
         primary: "bg-blue-600 text-white border-blue-600 hover:bg-black hover:border-black",
         critical: "bg-red text-white border-red",
         success: "bg-green text-white border-green",
-        outline: "bg-transparent text-inherit border-current hover:text-blue-600",
+        outline: "bg-transparent text-inherit border-muted shadow-xs hover:bg-accent",
         dashed: "bg-transparent text-inherit border-dashed border-current hover:text-blue-600",
+        ghost: "border-transparent hover:bg-accent hover:text-accent-foreground",
         link: "gap-1 border-none underline hover:text-blue-600 !py-0 justify-start px-0",
       },
       size: {
---FILE---
@@ -0,0 +1,216 @@
+import * as DropdownMenuPrimitive from "@radix-ui/react-dropdown-menu";
+import { CheckIcon, ChevronRightIcon, CircleIcon } from "lucide-react";
+import * as React from "react";
+import { cn } from "@/utils/index";
+
+function DropdownMenu({ ...props }: React.ComponentProps<typeof DropdownMenuPrimitive.Root>) {
+  return <DropdownMenuPrimitive.Root data-slot="dropdown-menu" {...props} />;
+}
+
+function DropdownMenuPortal({ ...props }: React.ComponentProps<typeof DropdownMenuPrimitive.Portal>) {
+  return <DropdownMenuPrimitive.Portal data-slot="dropdown-menu-portal" {...props} />;
+}
+
+function DropdownMenuTrigger({ ...props }: React.ComponentProps<typeof DropdownMenuPrimitive.Trigger>) {
+  return <DropdownMenuPrimitive.Trigger data-slot="dropdown-menu-trigger" {...props} />;
+}
+
+function DropdownMenuContent({
+  className,
+  sideOffset = 4,
+  align = "start",
+  ...props
+}: React.ComponentProps<typeof DropdownMenuPrimitive.Content>) {
+  return (
+    <DropdownMenuPrimitive.Portal>
+      <DropdownMenuPrimitive.Content
+        data-slot="dropdown-menu-content"
+        sideOffset={sideOffset}
+        align={align}
+        className={cn(
+          "bg-popover text-popover-foreground data-[state=open]:animate-in data-[state=closed]:animate-out data-[state=closed]:fade-out-0 data-[state=open]:fade-in-0 data-[state=closed]:zoom-out-95 data-[state=open]:zoom-in-95 data-[side=bottom]:slide-in-from-top-2 data-[side=left]:slide-in-from-right-2 data-[side=right]:slide-in-from-left-2 data-[side=top]:slide-in-from-bottom-2 border-muted z-50 max-h-(--radix-dropdown-menu-content-available-height) min-w-[8rem] origin-(--radix-dropdown-menu-content-transform-origin) overflow-x-hidden overflow-y-auto rounded-md border p-1 shadow-md",
+          className,
+        )}
+        {...props}
+      />
+    </DropdownMenuPrimitive.Portal>
+  );
+}
+
+function DropdownMenuGroup({ ...props }: React.ComponentProps<typeof DropdownMenuPrimitive.Group>) {
+  return <DropdownMenuPrimitive.Group data-slot="dropdown-menu-group" {...props} />;
+}
+
+function DropdownMenuItem({
+  className,
+  inset,
+  variant = "default",
+  ...props
+}: React.ComponentProps<typeof DropdownMenuPrimitive.Item> & {
+  inset?: boolean;
+  variant?: "default" | "destructive";
+}) {
+  return (
+    <DropdownMenuPrimitive.Item
+      data-slot="dropdown-menu-item"
+      data-inset={inset}
+      data-variant={variant}
+      className={cn(
+        "focus:bg-accent focus:text-accent-foreground data-[variant=destructive]:text-destructive data-[variant=destructive]:focus:bg-destructive/10 dark:data-[variant=destructive]:focus:bg-destructive/20 data-[variant=destructive]:focus:text-destructive data-[variant=destructive]:*:[svg]:!text-destructive [&_svg:not([class*='text-'])]:text-muted-foreground relative flex cursor-default items-center gap-2 rounded-sm px-2 py-1.5 outline-hidden select-none data-[disabled]:pointer-events-none data-[disabled]:opacity-50 data-[inset]:pl-8 [&_svg]:pointer-events-none [&_svg]:shrink-0 [&_svg:not([class*='size-'])]:size-4",
+        className,
+      )}
+      {...props}
+    />
+  );
+}
+
+function DropdownMenuCheckboxItem({
+  className,
+  children,
+  ...props
+}: React.ComponentProps<typeof DropdownMenuPrimitive.CheckboxItem>) {
+  return (
+    <DropdownMenuPrimitive.CheckboxItem
+      data-slot="dropdown-menu-checkbox-item"
+      className={cn(
+        "focus:bg-accent focus:text-accent-foreground relative flex cursor-default items-center gap-2 rounded-sm py-1.5 pr-8 pl-2 outline-hidden select-none data-[disabled]:pointer-events-none data-[disabled]:opacity-50 [&_svg]:pointer-events-none [&_svg]:shrink-0 [&_svg:not([class*='size-'])]:size-4",
+        className,
+      )}
+      {...props}
+    >
+      {children}
+      <span className="pointer-events-none absolute right-2 flex size-3.5 items-center justify-center">
+        <DropdownMenuPrimitive.ItemIndicator>
+          <CheckIcon className="size-4" />
+        </DropdownMenuPrimitive.ItemIndicator>
+      </span>
+    </DropdownMenuPrimitive.CheckboxItem>
+  );
+}
+
+function DropdownMenuRadioGroup({ ...props }: React.ComponentProps<typeof DropdownMenuPrimitive.RadioGroup>) {
+  return <DropdownMenuPrimitive.RadioGroup data-slot="dropdown-menu-radio-group" {...props} />;
+}
+
+function DropdownMenuRadioItem({
+  className,
+  children,
+  ...props
+}: React.ComponentProps<typeof DropdownMenuPrimitive.RadioItem>) {
+  return (
+    <DropdownMenuPrimitive.RadioItem
+      data-slot="dropdown-menu-radio-item"
+      className={cn(
+        "focus:bg-accent focus:text-accent-foreground relative flex cursor-default items-center gap-2 rounded-sm py-1.5 pr-2 pl-8 text-sm outline-hidden select-none data-[disabled]:pointer-events-none data-[disabled]:opacity-50 [&_svg]:pointer-events-none [&_svg]:shrink-0 [&_svg:not([class*='size-'])]:size-4",
+        className,
+      )}
+      {...props}
+    >
+      <span className="pointer-events-none absolute left-2 flex size-3.5 items-center justify-center">
+        <DropdownMenuPrimitive.ItemIndicator>
+          <CircleIcon className="size-2 fill-current" />
+        </DropdownMenuPrimitive.ItemIndicator>
+      </span>
+      {children}
+    </DropdownMenuPrimitive.RadioItem>
+  );
+}
+
+function DropdownMenuLabel({
+  className,
+  inset,
+  ...props
+}: React.ComponentProps<typeof DropdownMenuPrimitive.Label> & {
+  inset?: boolean;
+}) {
+  return (
+    <DropdownMenuPrimitive.Label
+      data-slot="dropdown-menu-label"
+      data-inset={inset}
+      className={cn("px-2 py-1.5 text-sm font-medium data-[inset]:pl-8", className)}
+      {...props}
+    />
+  );
+}
+
+function DropdownMenuSeparator({ className, ...props }: React.ComponentProps<typeof DropdownMenuPrimitive.Separator>) {
+  return (
+    <DropdownMenuPrimitive.Separator
+      data-slot="dropdown-menu-separator"
+      className={cn("bg-border -mx-1 my-1 h-px", className)}
+      {...props}
+    />
+  );
+}
+
+function DropdownMenuShortcut({ className, ...props }: React.ComponentProps<"span">) {
+  return (
+    <span
+      data-slot="dropdown-menu-shortcut"
+      className={cn("text-muted-foreground ml-auto text-xs tracking-widest", className)}
+      {...props}
+    />
+  );
+}
+
+function DropdownMenuSub({ ...props }: React.ComponentProps<typeof DropdownMenuPrimitive.Sub>) {
+  return <DropdownMenuPrimitive.Sub data-slot="dropdown-menu-sub" {...props} />;
+}
+
+function DropdownMenuSubTrigger({
+  className,
+  inset,
+  children,
+  ...props
+}: React.ComponentProps<typeof DropdownMenuPrimitive.SubTrigger> & {
+  inset?: boolean;
+}) {
+  return (
+    <DropdownMenuPrimitive.SubTrigger
+      data-slot="dropdown-menu-sub-trigger"
+      data-inset={inset}
+      className={cn(
+        "focus:bg-accent focus:text-accent-foreground data-[state=open]:bg-accent data-[state=open]:text-accent-foreground flex cursor-default items-center rounded-sm px-2 py-1.5 outline-hidden select-none data-[inset]:pl-8",
+        className,
+      )}
+      {...props}
+    >
+      {children}
+      <ChevronRightIcon className="ml-auto size-4" />
+    </DropdownMenuPrimitive.SubTrigger>
+  );
+}
+
+function DropdownMenuSubContent({
+  className,
+  ...props
+}: React.ComponentProps<typeof DropdownMenuPrimitive.SubContent>) {
+  return (
+    <DropdownMenuPrimitive.SubContent
+      data-slot="dropdown-menu-sub-content"
+      className={cn(
+        "bg-popover text-popover-foreground data-[state=open]:animate-in data-[state=closed]:animate-out data-[state=closed]:fade-out-0 data-[state=open]:fade-in-0 data-[state=closed]:zoom-out-95 data-[state=open]:zoom-in-95 data-[side=bottom]:slide-in-from-top-2 data-[side=left]:slide-in-from-right-2 data-[side=right]:slide-in-from-left-2 data-[side=top]:slide-in-from-bottom-2 border-muted z-50 min-w-[8rem] origin-(--radix-dropdown-menu-content-transform-origin) overflow-hidden rounded-md border p-1 shadow-lg",
+        className,
+      )}
+      {...props}
+    />
+  );
+}
+
+export {
+  DropdownMenu,
+  DropdownMenuCheckboxItem,
+  DropdownMenuContent,
+  DropdownMenuGroup,
+  DropdownMenuItem,
+  DropdownMenuLabel,
+  DropdownMenuPortal,
+  DropdownMenuRadioGroup,
+  DropdownMenuRadioItem,
+  DropdownMenuSeparator,
+  DropdownMenuShortcut,
+  DropdownMenuSub,
+  DropdownMenuSubContent,
+  DropdownMenuSubTrigger,
+  DropdownMenuTrigger,
+};
---FILE---
@@ -31,7 +31,10 @@ function TableRow({ className, ...props }: React.ComponentProps<"tr">) {
   return (
     <tr
       data-slot="table-row"
-      className={cn("hover:bg-muted/50 data-[state=selected]:bg-muted border-b transition-colors", className)}
+      className={cn(
+        "hover:bg-muted/50 data-[state=selected]:bg-muted translate-x-0 border-b transition-colors",
+        className,
+      )}
       {...props}
     />
   );
---FILE---
@@ -30,7 +30,7 @@ const visibleDocuments = (companyId: bigint, userId: bigint | SQLWrapper | undef
   );
 export const documentsRouter = createRouter({
   list: companyProcedure
-    .input(z.object({ userId: z.string().nullable(), year: z.number().optional(), signable: z.boolean().optional() }))
+    .input(z.object({ userId: z.string().nullable(), signable: z.boolean().optional() }))
     .query(async ({ ctx, input }) => {
       if (input.userId !== ctx.user.externalId && !ctx.companyAdministrator && !ctx.companyLawyer)
         throw new TRPCError({ code: "FORBIDDEN" });
@@ -40,7 +40,6 @@ export const documentsRouter = createRouter({
       );
       const where = and(
         visibleDocuments(ctx.company.id, input.userId ? byExternalId(users, input.userId) : undefined),
-        input.year ? eq(documents.year, input.year) : undefined,
         input.signable != null ? (input.signable ? signable : not(signable)) : undefined,
       );
       const rows = await db
@@ -98,19 +97,6 @@ export const documentsRouter = createRouter({
           })),
       }));
     }),
-  years: companyProcedure.input(z.object({ userId: z.string().nullable() })).query(async ({ ctx, input }) => {
-    if (input.userId !== ctx.user.externalId && !ctx.companyAdministrator && !ctx.companyLawyer)
-      throw new TRPCError({ code: "FORBIDDEN" });
-
-    const where = visibleDocuments(ctx.company.id, input.userId ? byExternalId(users, input.userId) : undefined);
-    const rows = await db
-      .selectDistinct(pick(documents, "year"))
-      .from(documents)
-      .innerJoin(documentSignatures, eq(documents.id, documentSignatures.documentId))
-      .where(where)
-      .orderBy(desc(documents.year));
-    return rows.map((row) => row.year);
-  }),
   getUrl: companyProcedure.input(z.object({ id: z.bigint() })).query(async ({ ctx, input }) => {
     const [document] = await db
       .select({ docusealSubmissionId: documents.docusealSubmissionId })
---FILE---
@@ -1,6 +1,6 @@
 {
   "name": "rails",
-  "packageManager": "pnpm@10.7.1",
+  "packageManager": "pnpm@10.8.0",
   "dependencies": {
     "puppeteer": "^24.4.0"
   },
---FILE---
@@ -1,4 +1,5 @@
-import { type Page } from "../index";
+import { type Page } from "..";
+import { selectComboboxOption } from ".";
 
 type BankAccountFormValues = {
   legalName: string;
@@ -11,7 +12,7 @@ type BankAccountFormValues = {
   accountNumber: string;
 };
 export async function fillOutUsdBankAccountForm(page: Page, formValues: BankAccountFormValues) {
-  await page.getByLabel("Currency").selectOption("USD (United States Dollar)");
+  await selectComboboxOption(page, "Currency", "USD (United States Dollar)");
   await page.getByLabel("Full name of the account holder").fill(formValues.legalName);
   await page.getByLabel("Routing number").fill(formValues.routingNumber);
   await page.getByLabel("Account number").fill(formValues.accountNumber);
---FILE---
@@ -0,0 +1,6 @@
+import type { Page } from "@playwright/test";
+
+export const selectComboboxOption = async (page: Page, name: string, option: string) => {
+  await page.getByRole("combobox", { name }).click();
+  await page.getByRole("option", { name: option }).click();
+};
---FILE---
@@ -36,7 +36,9 @@ export const test = baseTest.extend<{
 
 export const expect = baseExpect.extend({
   async toBeValid(locator: Locator) {
-    const actual = await locator.evaluate((el: HTMLInputElement) => el.validity.valid);
+    const actual =
+      (await locator.evaluate((el: HTMLInputElement) => el.validity.valid)) &&
+      (await locator.getAttribute("aria-invalid")) !== "true";
 
     return {
       message: () => `expected element to be ${this.isNot ? "invalid" : "valid"}`,
---FILE---
@@ -4,6 +4,7 @@ import { companyAdministratorsFactory } from "@test/factories/companyAdministrat
 import { companyContractorsFactory } from "@test/factories/companyContractors";
 import { companyRolesFactory } from "@test/factories/companyRoles";
 import { usersFactory } from "@test/factories/users";
+import { selectComboboxOption } from "@test/helpers";
 import { login } from "@test/helpers/auth";
 import { mockDocuseal } from "@test/helpers/docuseal";
 import { expect, test } from "@test/index";
@@ -47,7 +48,7 @@ test.describe("Edit contractor", () => {
     await expect(page.getByLabel("Legal name")).toHaveValue(contractor.legalName);
     await expect(page.getByLabel("Legal name")).toBeDisabled();
 
-    await page.getByLabel("Role").selectOption(otherRole.name);
+    await selectComboboxOption(page, "Role", otherRole.name);
     await page.getByLabel("Rate").fill("107");
     await page.getByLabel("Average hours").fill("24");
     await page.getByRole("button", { name: "Save changes" }).click();
@@ -107,7 +108,7 @@ test.describe("Edit contractor", () => {
     await page.getByRole("heading", { name: projectBasedUser.preferredName }).click();
     await expect(page.getByLabel("Role")).toContainText(projectBasedRole.name);
 
-    await page.getByLabel("Role").selectOption(otherProjectBasedRole.name);
+    await selectComboboxOption(page, "Role", otherProjectBasedRole.name);
     await page.getByLabel("Rate").fill("2000");
     await page.getByRole("button", { name: "Save changes" }).click();
     await expect(page.getByRole("button", { name: "Sign now" })).toBeVisible();
@@ -151,7 +152,7 @@ test.describe("Edit contractor", () => {
     await page.getByLabel("New role").getByLabel("Rate", { exact: true }).fill("200");
     await page.getByRole("button", { name: "Create", exact: true }).click();
 
-    await page.getByLabel("RoleCreate New").selectOption("Example Role");
+    await selectComboboxOption(page, "Role", "Example Role");
     await expect(page.getByLabel("RoleCreate New")).toContainText("Example Role");
     await expect(page.getByLabel("Rate")).toHaveValue("200");
     await page.getByRole("button", { name: "Save changes" }).click();
---FILE---
@@ -1,41 +0,0 @@
-import { companiesFactory } from "@test/factories/companies";
-import { companyAdministratorsFactory } from "@test/factories/companyAdministrators";
-import { companyInvestorsFactory } from "@test/factories/companyInvestors";
-import { documentsFactory } from "@test/factories/documents";
-import { userComplianceInfosFactory } from "@test/factories/userComplianceInfos";
-import { usersFactory } from "@test/factories/users";
-import { login } from "@test/helpers/auth";
-import { expect, test } from "@test/index";
-
-test.describe("Investor details", () => {
-  test("shows investor documents", async ({ page }) => {
-    const { company } = await companiesFactory.create({
-      equityCompensationEnabled: true,
-    });
-    const { user: admin } = await usersFactory.create();
-    await companyAdministratorsFactory.create({
-      companyId: company.id,
-      userId: admin.id,
-    });
-
-    const { user: investor } = await usersFactory.createWithoutComplianceInfo();
-    const { userComplianceInfo } = await userComplianceInfosFactory.create({ userId: investor.id });
-    await companyInvestorsFactory.create({
-      companyId: company.id,
-      userId: investor.id,
-    });
-    await documentsFactory.createTaxDocument(
-      {
-        companyId: company.id,
-        userComplianceInfoId: userComplianceInfo.id,
-      },
-      { signatures: [{ userId: investor.id, title: "Signer" }], signed: true },
-    );
-
-    await login(page, admin);
-    await page.goto(`/people/${investor.externalId}`);
-
-    await page.getByRole("tab", { name: "Documents" }).click();
-    await expect(page.getByRole("cell", { name: "W-9" })).toBeVisible();
-  });
-});
---FILE---
@@ -5,6 +5,7 @@ import { companiesFactory } from "@test/factories/companies";
 import { companyAdministratorsFactory } from "@test/factories/companyAdministrators";
 import { companyRolesFactory } from "@test/factories/companyRoles";
 import { usersFactory } from "@test/factories/users";
+import { selectComboboxOption } from "@test/helpers";
 import { login } from "@test/helpers/auth";
 import { mockDocuseal as mockDocusealHelper } from "@test/helpers/docuseal";
 import { expect, type Page, test, withinModal } from "@test/index";
@@ -94,7 +95,7 @@ test.describe("New Contractor", () => {
         'Maximum fee payable to Contractor on this Project Assignment, including all items in the first two paragraphs above is $152,460 (the "Maximum Fee").',
     });
     const { email, date } = await fillForm(page);
-    await page.getByLabel("Role").selectOption("Hourly Role 1");
+    await selectComboboxOption(page, "Role", "Hourly Role 1");
     await page.getByLabel("Average hours").fill("25");
     await page.getByLabel("Rate").fill("99");
 
@@ -137,7 +138,7 @@ test.describe("New Contractor", () => {
     });
     await mockForm(page);
     const { email, date } = await fillForm(page);
-    await page.getByLabel("Role").selectOption("Project-based Role");
+    await selectComboboxOption(page, "Role", "Project-based Role");
     await page.getByLabel("Rate").fill("1000");
 
     await page.getByRole("button", { name: "Send invite" }).click();
@@ -171,7 +172,7 @@ test.describe("New Contractor", () => {
 
   test("allows inviting a salary-based contractor", async ({ page }) => {
     const { email, date } = await fillForm(page);
-    await page.getByLabel("Role").selectOption("Salaried Role");
+    await selectComboboxOption(page, "Role", "Salaried Role");
     await page.getByLabel("Rate").fill("120000");
 
     await page.getByRole("button", { name: "Send invite" }).click();
---FILE---
@@ -2,6 +2,7 @@ import { faker } from "@faker-js/faker";
 import { db, takeOrThrow } from "@test/db";
 import { companiesFactory } from "@test/factories/companies";
 import { companyAdministratorsFactory } from "@test/factories/companyAdministrators";
+import { selectComboboxOption } from "@test/helpers";
 import { login } from "@test/helpers/auth";
 import { expect, test } from "@test/index";
 import { eq } from "drizzle-orm";
@@ -41,7 +42,7 @@ test.describe("Company administrator onboarding - company details", () => {
     await page.getByLabel("Your company's legal name").fill(companyName);
     await page.getByLabel("Street address, apt number").fill(streetAddress);
     await page.getByLabel("City").fill(city);
-    await page.getByLabel("State").selectOption(state);
+    await selectComboboxOption(page, "State", state);
     await page.getByLabel("ZIP code").fill(zipCode);
 
     await page.getByRole("button", { name: "Continue" }).click();
---FILE---
@@ -5,6 +5,7 @@ import { companyAdministratorsFactory } from "@test/factories/companyAdministrat
 import { companyContractorsFactory } from "@test/factories/companyContractors";
 import { companyRolesFactory } from "@test/factories/companyRoles";
 import { usersFactory } from "@test/factories/users";
+import { selectComboboxOption } from "@test/helpers";
 import { login } from "@test/helpers/auth";
 import { mockDocuseal } from "@test/helpers/docuseal";
 import { expect, test, withinModal } from "@test/index";
@@ -114,7 +115,7 @@ test.describe("Contractor for multiple companies", () => {
     await page.getByLabel("Your company's legal name").fill("Test Company");
     await page.getByLabel("Street address, apt number").fill("123 Main St");
     await page.getByLabel("City").fill("Anytown");
-    await page.getByLabel("State").selectOption("Missouri");
+    await selectComboboxOption(page, "State", "Missouri");
     await page.getByLabel("ZIP code").fill("12345");
     await page.getByRole("button", { name: "Continue" }).click();
     await expect(page.getByRole("button", { name: "Start using Flexile" })).toBeDisabled();
---FILE---
@@ -2,6 +2,7 @@ import { db, takeOrThrow } from "@test/db";
 import { companiesFactory } from "@test/factories/companies";
 import { companyContractorsFactory } from "@test/factories/companyContractors";
 import { usersFactory } from "@test/factories/users";
+import { selectComboboxOption } from "@test/helpers";
 import { login } from "@test/helpers/auth";
 import { fillOutUsdBankAccountForm } from "@test/helpers/bankAccountOnboarding";
 import { expect, test } from "@test/index";
@@ -55,7 +56,7 @@ test.describe("Contractor onboarding - bank account", () => {
 
   test("allows setting a bank account from Mexico", async ({ page }) => {
     await page.getByRole("button", { name: "Set up" }).click();
-    await page.getByLabel("Currency").selectOption("MXN (Mexican Peso)");
+    await selectComboboxOption(page, "Currency", "MXN (Mexican Peso)");
     await page.getByLabel("Full name of the account holder").fill(onboardingUser.legalName ?? "");
     await page.getByLabel("CLABE").fill("032180000118359719");
 
@@ -84,15 +85,15 @@ test.describe("Contractor onboarding - bank account", () => {
 
   test("hides optional fields for USD", async ({ page }) => {
     await page.getByRole("button", { name: "Set up" }).click();
-    await page.getByLabel("Currency").selectOption("USD (United States Dollar)");
+    await selectComboboxOption(page, "Currency", "USD (United States Dollar)");
 
     await expect(page.getByLabel("Full name of the account holder")).toBeVisible();
     await expect(page.getByLabel("Email")).not.toBeVisible();
   });
 
   test("hides optional fields for AED", async ({ page }) => {
     await page.getByRole("button", { name: "Set up" }).click();
-    await page.getByLabel("Currency").selectOption("AED (United Arab Emirates Dirham)");
+    await selectComboboxOption(page, "Currency", "AED (United Arab Emirates Dirham)");
 
     await expect(page.getByLabel("Full name of the account holder")).toBeVisible();
     await expect(page.getByLabel("Date of birth")).not.toBeVisible();
@@ -147,7 +148,7 @@ test.describe("Contractor onboarding - bank account", () => {
 
   test("allows an EUR Recipient to submit bank account info", async ({ page }) => {
     await page.getByRole("button", { name: "Set up" }).click();
-    await page.getByLabel("Currency").selectOption("EUR (Euro)");
+    await selectComboboxOption(page, "Currency", "EUR (Euro)");
     await expect(page.getByLabel("Full name of the account holder")).toHaveValue(onboardingUser.legalName ?? "");
     await page.getByLabel("IBAN").fill("HR7624020064583467589");
     await page.getByRole("button", { name: "Continue" }).click();
@@ -165,7 +166,7 @@ test.describe("Contractor onboarding - bank account", () => {
 
   test("allows a CAD Recipient to submit bank account info", async ({ page }) => {
     await page.getByRole("button", { name: "Set up" }).click();
-    await page.getByLabel("Currency").selectOption("CAD (Canadian Dollar)");
+    await selectComboboxOption(page, "Currency", "CAD (Canadian Dollar)");
     await expect(page.getByLabel("Full name of the account holder")).toHaveValue(onboardingUser.legalName ?? "");
     await page.getByLabel("Institution number").fill("006");
     await page.getByLabel("Transit number").fill("04841");
@@ -187,7 +188,7 @@ test.describe("Contractor onboarding - bank account", () => {
 
   test("shows relevant account types for individual entity", async ({ page }) => {
     await page.getByRole("button", { name: "Set up" }).click();
-    await page.getByLabel("Currency").selectOption("KRW (South Korean Won)");
+    await selectComboboxOption(page, "Currency", "KRW (South Korean Won)");
     await expect(page.getByLabel("Date of birth")).toBeVisible();
     await expect(page.getByLabel("Bank name")).toBeVisible();
     await expect(page.getByLabel("Account number (KRW accounts only)")).toBeVisible();
@@ -206,23 +207,23 @@ test.describe("Contractor onboarding - bank account", () => {
 
     test("shows relevant account types", async ({ page }) => {
       await page.getByRole("button", { name: "Set up" }).click();
-      await page.getByLabel("Currency").selectOption("KRW (South Korean Won)");
+      await selectComboboxOption(page, "Currency", "KRW (South Korean Won)");
       await expect(page.getByLabel("Name of the business / organisation")).toBeVisible();
       await expect(page.getByLabel("Bank name")).toBeVisible();
       await expect(page.getByLabel("Account number (KRW accounts only)")).toBeVisible();
     });
 
     test("prefills the account holder field with the business name", async ({ page }) => {
       await page.getByRole("button", { name: "Set up" }).click();
-      await page.getByLabel("Currency").selectOption("USD (United States Dollar)");
+      await selectComboboxOption(page, "Currency", "USD (United States Dollar)");
       await expect(page.getByLabel("Name of the business / organisation")).toHaveValue("Business Inc.");
     });
   });
 
   test.describe("address fields", () => {
     test("shows state field", async ({ page }) => {
       await page.getByRole("button", { name: "Set up" }).click();
-      await page.getByLabel("Currency").selectOption("USD (United States Dollar)");
+      await selectComboboxOption(page, "Currency", "USD (United States Dollar)");
       await page.getByRole("button", { name: "Continue" }).click();
       await page.getByLabel("Country").click();
       await page.getByRole("option", { name: "United States", exact: true }).click();
@@ -232,7 +233,7 @@ test.describe("Contractor onboarding - bank account", () => {
 
     test("shows province field", async ({ page }) => {
       await page.getByRole("button", { name: "Set up" }).click();
-      await page.getByLabel("Currency").selectOption("USD (United States Dollar)");
+      await selectComboboxOption(page, "Currency", "USD (United States Dollar)");
       await page.getByRole("button", { name: "Continue" }).click();
       await page.getByLabel("Country").click();
       await page.getByRole("option", { name: "Canada" }).click();
@@ -242,7 +243,7 @@ test.describe("Contractor onboarding - bank account", () => {
 
     test("only shows post code field for United Kingdom", async ({ page }) => {
       await page.getByRole("button", { name: "Set up" }).click();
-      await page.getByLabel("Currency").selectOption("USD (United States Dollar)");
+      await selectComboboxOption(page, "Currency", "USD (United States Dollar)");
       await page.getByRole("button", { name: "Continue" }).click();
       await page.getByLabel("Country").click();
       await page.getByRole("option", { name: "United Kingdom" }).click();
@@ -253,7 +254,7 @@ test.describe("Contractor onboarding - bank account", () => {
 
     test("does not show state or post code fields for Bahamas", async ({ page }) => {
       await page.getByRole("button", { name: "Set up" }).click();
-      await page.getByLabel("Currency").selectOption("USD (United States Dollar)");
+      await selectComboboxOption(page, "Currency", "USD (United States Dollar)");
       await page.getByRole("button", { name: "Continue" }).click();
       await page.getByLabel("Country").click();
       await page.getByRole("option", { name: "Bahamas" }).click();
@@ -328,7 +329,7 @@ test.describe("Contractor onboarding - bank account", () => {
   test.describe("account type selection", () => {
     test("hides account type and selects the only account type option for AED currency", async ({ page }) => {
       await page.getByRole("button", { name: "Set up" }).click();
-      await page.getByLabel("Currency").selectOption("AED (United Arab Emirates Dirham)");
+      await selectComboboxOption(page, "Currency", "AED (United Arab Emirates Dirham)");
       await expect(page.getByLabel("Full name of the account holder")).toBeVisible();
       await expect(page.getByLabel("IBAN")).toBeVisible();
       await expect(page.getByLabel("Account Type")).not.toBeVisible();
@@ -340,7 +341,7 @@ test.describe("Contractor onboarding - bank account", () => {
       });
 
       test("shows local bank account when the currency is GBP", async ({ page }) => {
-        await page.getByLabel("Currency").selectOption("GBP (British Pound)");
+        await selectComboboxOption(page, "Currency", "GBP (British Pound)");
         await expect(page.getByLabel("Full name of the account holder")).toBeVisible();
         await expect(page.getByLabel("UK sort code")).toBeVisible();
         await expect(page.getByLabel("Account number")).toBeVisible();
@@ -349,7 +350,7 @@ test.describe("Contractor onboarding - bank account", () => {
       });
 
       test("shows local bank account when the currency is HKD", async ({ page }) => {
-        await page.getByLabel("Currency").selectOption("HKD (Hong Kong Dollar)");
+        await selectComboboxOption(page, "Currency", "HKD (Hong Kong Dollar)");
         await page.getByLabel("I'd prefer to use FPS ID").click();
         await expect(page.getByLabel("Full name of the account holder")).toBeVisible();
         await expect(page.getByLabel("Bank name")).toBeVisible();
@@ -359,47 +360,47 @@ test.describe("Contractor onboarding - bank account", () => {
       });
 
       test("shows local bank account when the currency is HUF", async ({ page }) => {
-        await page.getByLabel("Currency").selectOption("HUF (Hungarian Forint)");
+        await selectComboboxOption(page, "Currency", "HUF (Hungarian Forint)");
         await expect(page.getByLabel("Full name of the account holder")).toBeVisible();
         await expect(page.getByLabel("Account number")).toBeVisible();
         await expect(page.getByLabel("I'd prefer to use IBAN")).toBeVisible();
         await expect(page.getByLabel("Account Type")).not.toBeVisible();
       });
 
       test("shows local bank account when the currency is IDR", async ({ page }) => {
-        await page.getByLabel("Currency").selectOption("IDR (Indonesian Rupiah)");
+        await selectComboboxOption(page, "Currency", "IDR (Indonesian Rupiah)");
         await expect(page.getByLabel("Full name of the account holder")).toBeVisible();
         await expect(page.getByLabel("Bank name")).toBeVisible();
         await expect(page.getByLabel("Account number (IDR accounts only)")).toBeVisible();
         await expect(page.getByLabel("Account Type")).not.toBeVisible();
       });
 
       test("shows local bank account when the currency is KES", async ({ page }) => {
-        await page.getByLabel("Currency").selectOption("KES (Kenyan Shilling)");
+        await selectComboboxOption(page, "Currency", "KES (Kenyan Shilling)");
         await expect(page.getByLabel("Full name of the account holder")).toBeVisible();
         await expect(page.getByLabel("Bank name")).toBeVisible();
         await expect(page.getByLabel("Account number")).toBeVisible();
         await expect(page.getByLabel("Account Type")).not.toBeVisible();
       });
 
       test("shows local bank account when the currency is PHP", async ({ page }) => {
-        await page.getByLabel("Currency").selectOption("PHP (Philippine Peso)");
+        await selectComboboxOption(page, "Currency", "PHP (Philippine Peso)");
         await expect(page.getByLabel("Full name of the account holder")).toBeVisible();
         await expect(page.getByLabel("Bank name")).toBeVisible();
         await expect(page.getByLabel("Account number (PHP accounts only)")).toBeVisible();
         await expect(page.getByLabel("Account Type")).not.toBeVisible();
       });
 
       test("shows local bank account when the currency is PLN", async ({ page }) => {
-        await page.getByLabel("Currency").selectOption("PLN (Polish Złoty)");
+        await selectComboboxOption(page, "Currency", "PLN (Polish Złoty)");
         await expect(page.getByLabel("Full name of the account holder")).toBeVisible();
         await expect(page.getByLabel("Account number")).toBeVisible();
         await expect(page.getByLabel("I'd prefer to use IBAN")).toBeVisible();
         await expect(page.getByLabel("Account Type")).not.toBeVisible();
       });
 
       test("shows IBAN when the currency is UAH", async ({ page }) => {
-        await page.getByLabel("Currency").selectOption("UAH (Ukrainian Hryvnia)");
+        await selectComboboxOption(page, "Currency", "UAH (Ukrainian Hryvnia)");
         await expect(page.getByLabel("Full name of the account holder")).toBeVisible();
         await expect(page.getByLabel("IBAN")).toBeVisible();
         await expect(page.getByLabel("I'd prefer to use PrivatBank card")).toBeVisible();
---FILE---
@@ -2,7 +2,7 @@ import { companiesFactory } from "@test/factories/companies";
 import { companyAdministratorsFactory } from "@test/factories/companyAdministrators";
 import { usersFactory } from "@test/factories/users";
 import { login } from "@test/helpers/auth";
-import { expect, test } from "@test/index";
+import { expect, test, withinModal } from "@test/index";
 
 test.describe("Document templates", () => {
   test("allows viewing and managing document templates", async ({ page, next }) => {
@@ -27,18 +27,23 @@ test.describe("Document templates", () => {
     });
 
     await login(page, adminUser);
-    await page.goto("/document_templates");
-    await expect(page.locator("tbody tr")).toHaveCount(1);
+    await page.goto("/documents");
+    await page.getByRole("button", { name: "Edit templates" }).click();
+    await withinModal(
+      async (modal) => {
+        await expect(modal.locator("tbody tr")).toHaveCount(1);
+        await modal.getByRole("link", { name: "Consulting agreement" }).click();
+      },
+      { page },
+    );
 
-    await page.getByRole("link", { name: "Consulting agreement" }).click();
     await expect(
       page.getByText("This is our default template. Replace it with your own to fully customize it."),
     ).toBeVisible();
     await expect(page.getByText("Default Consulting Agreement")).toBeVisible();
     await page.getByRole("button", { name: "Replace default template" }).click();
     await expect(page.getByText("Consulting agreement", { exact: true })).toBeVisible();
-    await page.getByRole("link", { name: "Back to templates" }).click();
-    await expect(page.locator("tbody tr")).toHaveCount(1);
+    await page.getByRole("link", { name: "Back to documents" }).click();
 
     next.onFetch(async (request) => {
       if (request.url === "https://api.docuseal.com/templates/pdf") {
@@ -49,17 +54,24 @@ test.describe("Document templates", () => {
         return Response.json({ name: "Equity grant contract", ...docusealData });
       }
     });
-    await page.getByRole("button", { name: "New template" }).click();
-    await expect(
-      page.getByText(
-        "By creating a custom document template, you acknowledge that Flexile shall not be liable for any claims, liabilities, or damages arising from or related to such documents. See our Terms of Service for more details.",
-      ),
-    ).toBeVisible();
-    await page.getByRole("button", { name: "Equity grant contract" }).click();
+    await page.getByRole("button", { name: "Edit templates" }).click();
+    await withinModal(
+      async (modal) => {
+        await expect(modal.locator("tbody tr")).toHaveCount(1);
+        await expect(
+          modal.getByText(
+            "By creating a custom document template, you acknowledge that Flexile shall not be liable for any claims, liabilities, or damages arising from or related to such documents. See our Terms of Service for more details.",
+          ),
+        ).toBeVisible();
+        await modal.getByRole("button", { name: "Equity grant contract" }).click();
+      },
+      { page },
+    );
 
     await expect(page.locator("#title_container").getByText("Equity grant contract")).toBeVisible();
-    await page.getByRole("link", { name: "Back to templates" }).click();
+    await page.getByRole("link", { name: "Back to documents" }).click();
 
-    await expect(page.locator("tbody tr")).toHaveCount(2);
+    await page.getByRole("button", { name: "Edit templates" }).click();
+    await withinModal(async (modal) => expect(modal.locator("tbody tr")).toHaveCount(2), { page });
   });
 });
---FILE---
@@ -3,6 +3,7 @@ import { companiesFactory } from "@test/factories/companies";
 import { companyAdministratorsFactory } from "@test/factories/companyAdministrators";
 import { companyInvestorsFactory } from "@test/factories/companyInvestors";
 import { usersFactory } from "@test/factories/users";
+import { selectComboboxOption } from "@test/helpers";
 import { login } from "@test/helpers/auth";
 import { fillOutUsdBankAccountForm } from "@test/helpers/bankAccountOnboarding";
 import { expect, test } from "@test/index";
@@ -71,15 +72,15 @@ test.describe("Investor onboarding - bank account", () => {
 
   test("hides optional fields for USD", async ({ page }) => {
     await page.getByRole("button", { name: "Set up" }).click();
-    await page.getByLabel("Currency").selectOption("USD (United States Dollar)");
+    await selectComboboxOption(page, "Currency", "USD (United States Dollar)");
 
     await expect(page.getByText("Full name of the account holder")).toBeVisible();
     await expect(page.getByLabel("Email")).not.toBeVisible();
   });
 
   test("hides optional fields for AED", async ({ page }) => {
     await page.getByRole("button", { name: "Set up" }).click();
-    await page.getByLabel("Currency").selectOption("AED (United Arab Emirates Dirham)");
+    await selectComboboxOption(page, "Currency", "AED (United Arab Emirates Dirham)");
 
     await expect(page.getByText("Full name of the account holder")).toBeVisible();
     await expect(page.getByText("Date of birth (Optional)")).not.toBeVisible();
@@ -88,15 +89,15 @@ test.describe("Investor onboarding - bank account", () => {
 
   test("formats IBAN field for AED", async ({ page }) => {
     await page.getByRole("button", { name: "Set up" }).click();
-    await page.getByLabel("Currency").selectOption("AED (United Arab Emirates Dirham)");
+    await selectComboboxOption(page, "Currency", "AED (United Arab Emirates Dirham)");
     await page.getByLabel("IBAN").fill("AE070331234567890123456");
 
     await expect(page.getByLabel("IBAN")).toHaveValue("AE07 0331 2345 6789 0123 456");
   });
 
   test("replaces select field with radio field for fields with 5 or fewer choices", async ({ page }) => {
     await page.getByRole("button", { name: "Set up" }).click();
-    await page.getByLabel("Currency").selectOption("CLP (Chilean Peso)");
+    await selectComboboxOption(page, "Currency", "CLP (Chilean Peso)");
 
     await expect(page.getByLabel("Checking [cuenta corriente]")).toBeVisible();
     await expect(page.getByLabel("Savings [cuenta de ahorro]")).toBeVisible();
@@ -152,7 +153,7 @@ test.describe("Investor onboarding - bank account", () => {
 
   test("allows a CAD recipient to submit bank account info", async ({ page }) => {
     await page.getByRole("button", { name: "Set up" }).click();
-    await page.getByLabel("Currency").selectOption("CAD (Canadian Dollar)");
+    await selectComboboxOption(page, "Currency", "CAD (Canadian Dollar)");
     await page.getByLabel("Institution number").fill("006");
     await page.getByLabel("Transit number").fill("04841");
     await page.getByLabel("Account number").fill("3456712");
@@ -173,7 +174,7 @@ test.describe("Investor onboarding - bank account", () => {
 
   test("shows relevant account types for individual entity", async ({ page }) => {
     await page.getByRole("button", { name: "Set up" }).click();
-    await page.getByLabel("Currency").selectOption("KRW (South Korean Won)");
+    await selectComboboxOption(page, "Currency", "KRW (South Korean Won)");
     await expect(page.getByLabel("Date of birth")).toBeVisible();
     await expect(page.getByLabel("Bank name")).toBeVisible();
     await expect(page.getByLabel("Account number (KRW accounts only)")).toBeVisible();
@@ -192,23 +193,23 @@ test.describe("Investor onboarding - bank account", () => {
 
     test("shows relevant account types", async ({ page }) => {
       await page.getByRole("button", { name: "Set up" }).click();
-      await page.getByLabel("Currency").selectOption("KRW (South Korean Won)");
+      await selectComboboxOption(page, "Currency", "KRW (South Korean Won)");
       await expect(page.getByLabel("Name of the business / organisation")).toBeVisible();
       await expect(page.getByLabel("Bank name")).toBeVisible();
       await expect(page.getByLabel("Account number (KRW accounts only)")).toBeVisible();
     });
 
     test("prefills the account holder field with the business name", async ({ page }) => {
       await page.getByRole("button", { name: "Set up" }).click();
-      await page.getByLabel("Currency").selectOption("USD (United States Dollar)");
+      await selectComboboxOption(page, "Currency", "USD (United States Dollar)");
       await expect(page.getByLabel("Name of the business / organisation")).toHaveValue("Business Inc.");
     });
   });
 
   test.describe("address fields", () => {
     test("shows state field", async ({ page }) => {
       await page.getByRole("button", { name: "Set up" }).click();
-      await page.getByLabel("Currency").selectOption("USD (United States Dollar)");
+      await selectComboboxOption(page, "Currency", "USD (United States Dollar)");
       await page.getByRole("button", { name: "Continue" }).click();
       await page.getByLabel("Country").click();
       await page.getByRole("option", { name: "United States", exact: true }).click();
@@ -218,7 +219,7 @@ test.describe("Investor onboarding - bank account", () => {
 
     test("shows province field", async ({ page }) => {
       await page.getByRole("button", { name: "Set up" }).click();
-      await page.getByLabel("Currency").selectOption("USD (United States Dollar)");
+      await selectComboboxOption(page, "Currency", "USD (United States Dollar)");
       await page.getByRole("button", { name: "Continue" }).click();
       await page.getByLabel("Country").click();
       await page.getByRole("option", { name: "Canada" }).click();
@@ -228,7 +229,7 @@ test.describe("Investor onboarding - bank account", () => {
 
     test("only shows post code field for United Kingdom", async ({ page }) => {
       await page.getByRole("button", { name: "Set up" }).click();
-      await page.getByLabel("Currency").selectOption("USD (United States Dollar)");
+      await selectComboboxOption(page, "Currency", "USD (United States Dollar)");
       await page.getByRole("button", { name: "Continue" }).click();
       await page.getByLabel("Country").click();
       await page.getByRole("option", { name: "United Kingdom" }).click();
@@ -239,7 +240,7 @@ test.describe("Investor onboarding - bank account", () => {
 
     test("does not show state or post code fields for Bahamas", async ({ page }) => {
       await page.getByRole("button", { name: "Set up" }).click();
-      await page.getByLabel("Currency").selectOption("USD (United States Dollar)");
+      await selectComboboxOption(page, "Currency", "USD (United States Dollar)");
       await page.getByRole("button", { name: "Continue" }).click();
       await page.getByLabel("Country").click();
       await page.getByRole("option", { name: "Bahamas" }).click();
@@ -250,7 +251,7 @@ test.describe("Investor onboarding - bank account", () => {
 
     test("shows the optional Prefecture field for Japan", async ({ page }) => {
       await page.getByRole("button", { name: "Set up" }).click();
-      await page.getByLabel("Currency").selectOption("USD (United States Dollar)");
+      await selectComboboxOption(page, "Currency", "USD (United States Dollar)");
       await page.getByRole("button", { name: "Continue" }).click();
       await page.getByLabel("Country").click();
       await page.getByRole("option", { name: "Japan" }).click();
@@ -259,7 +260,7 @@ test.describe("Investor onboarding - bank account", () => {
 
     test("shows the optional Region field for New Zealand", async ({ page }) => {
       await page.getByRole("button", { name: "Set up" }).click();
-      await page.getByLabel("Currency").selectOption("USD (United States Dollar)");
+      await selectComboboxOption(page, "Currency", "USD (United States Dollar)");
       await page.getByRole("button", { name: "Continue" }).click();
       await page.getByLabel("Country").click();
       await page.getByRole("option", { name: "New Zealand" }).click();
@@ -315,7 +316,7 @@ test.describe("Investor onboarding - bank account", () => {
   test.describe("account type selection", () => {
     test("hides account type and selects the only account type option for AED currency", async ({ page }) => {
       await page.getByRole("button", { name: "Set up" }).click();
-      await page.getByLabel("Currency").selectOption("AED (United Arab Emirates Dirham)");
+      await selectComboboxOption(page, "Currency", "AED (United Arab Emirates Dirham)");
       await expect(page.getByLabel("Full name of the account holder")).toBeVisible();
       await expect(page.getByLabel("IBAN")).toBeVisible();
       await expect(page.getByLabel("Account Type")).not.toBeVisible();
@@ -327,7 +328,7 @@ test.describe("Investor onboarding - bank account", () => {
       });
 
       test("shows local bank account when the currency is GBP", async ({ page }) => {
-        await page.getByLabel("Currency").selectOption("GBP (British Pound)");
+        await selectComboboxOption(page, "Currency", "GBP (British Pound)");
         await expect(page.getByLabel("Full name of the account holder")).toBeVisible();
         await expect(page.getByLabel("UK sort code")).toBeVisible();
         await expect(page.getByLabel("Account number")).toBeVisible();
@@ -336,7 +337,7 @@ test.describe("Investor onboarding - bank account", () => {
       });
 
       test("shows local bank account when the currency is HKD", async ({ page }) => {
-        await page.getByLabel("Currency").selectOption("HKD (Hong Kong Dollar)");
+        await selectComboboxOption(page, "Currency", "HKD (Hong Kong Dollar)");
         await page.getByLabel("I'd prefer to use FPS ID").click();
         await expect(page.getByLabel("Full name of the account holder")).toBeVisible();
         await expect(page.getByLabel("Bank name")).toBeVisible();
@@ -346,47 +347,47 @@ test.describe("Investor onboarding - bank account", () => {
       });
 
       test("shows local bank account when the currency is HUF", async ({ page }) => {
-        await page.getByLabel("Currency").selectOption("HUF (Hungarian Forint)");
+        await selectComboboxOption(page, "Currency", "HUF (Hungarian Forint)");
         await expect(page.getByLabel("Full name of the account holder")).toBeVisible();
         await expect(page.getByLabel("Account number")).toBeVisible();
         await expect(page.getByLabel("I'd prefer to use IBAN")).toBeVisible();
         await expect(page.getByLabel("Account Type")).not.toBeVisible();
       });
 
       test("shows local bank account when the currency is IDR", async ({ page }) => {
-        await page.getByLabel("Currency").selectOption("IDR (Indonesian Rupiah)");
+        await selectComboboxOption(page, "Currency", "IDR (Indonesian Rupiah)");
         await expect(page.getByLabel("Full name of the account holder")).toBeVisible();
         await expect(page.getByLabel("Bank name")).toBeVisible();
         await expect(page.getByLabel("Account number (IDR accounts only)")).toBeVisible();
         await expect(page.getByLabel("Account Type")).not.toBeVisible();
       });
 
       test("shows local bank account when the currency is KES", async ({ page }) => {
-        await page.getByLabel("Currency").selectOption("KES (Kenyan Shilling)");
+        await selectComboboxOption(page, "Currency", "KES (Kenyan Shilling)");
         await expect(page.getByLabel("Full name of the account holder")).toBeVisible();
         await expect(page.getByLabel("Bank name")).toBeVisible();
         await expect(page.getByLabel("Account number")).toBeVisible();
         await expect(page.getByLabel("Account Type")).not.toBeVisible();
       });
 
       test("shows local bank account when the currency is PHP", async ({ page }) => {
-        await page.getByLabel("Currency").selectOption("PHP (Philippine Peso)");
+        await selectComboboxOption(page, "Currency", "PHP (Philippine Peso)");
         await expect(page.getByLabel("Full name of the account holder")).toBeVisible();
         await expect(page.getByLabel("Bank name")).toBeVisible();
         await expect(page.getByLabel("Account number (PHP accounts only)")).toBeVisible();
         await expect(page.getByLabel("Account Type")).not.toBeVisible();
       });
 
       test("shows local bank account when the currency is PLN", async ({ page }) => {
-        await page.getByLabel("Currency").selectOption("PLN (Polish Złoty)");
+        await selectComboboxOption(page, "Currency", "PLN (Polish Złoty)");
         await expect(page.getByLabel("Full name of the account holder")).toBeVisible();
         await expect(page.getByLabel("Account number")).toBeVisible();
         await expect(page.getByLabel("I'd prefer to use IBAN")).toBeVisible();
         await expect(page.getByLabel("Account Type")).not.toBeVisible();
       });
 
       test("shows IBAN when the currency is UAH", async ({ page }) => {
-        await page.getByLabel("Currency").selectOption("UAH (Ukrainian Hryvnia)");
+        await selectComboboxOption(page, "Currency", "UAH (Ukrainian Hryvnia)");
         await expect(page.getByLabel("Full name of the account holder")).toBeVisible();
         await expect(page.getByLabel("IBAN")).toBeVisible();
         await expect(page.getByLabel("I'd prefer to use PrivatBank card")).toBeVisible();
---FILE---
@@ -70,6 +70,7 @@
     "@radix-ui/react-avatar": "^1.1.4",
     "@radix-ui/react-checkbox": "^1.1.5",
     "@radix-ui/react-dialog": "^1.1.6",
+    "@radix-ui/react-dropdown-menu": "^2.1.11",
     "@radix-ui/react-label": "^2.1.2",
     "@radix-ui/react-popover": "^1.1.6",
     "@radix-ui/react-progress": "^1.1.3",
@@ -152,7 +153,7 @@
       "@tailwindcss/postcss": {}
     }
   },
-  "packageManager": "pnpm@10.7.1+sha512.2d92c86b7928dc8284f53494fb4201f983da65f0fb4f0d40baafa5cf628fa31dae3e5968f12466f17df7e97310e30f343a648baea1b9b350685dafafffdf5808",
+  "packageManager": "pnpm@10.8.0+sha512.0e82714d1b5b43c74610193cb20734897c1d00de89d0e18420aebc5977fa13d780a9cb05734624e81ebd81cc876cd464794850641c48b9544326b5622ca29971",
   "pnpm": {
     "patchedDependencies": {
       "inngest": "patches/inngest.patch",
---FILE---
@@ -73,6 +73,9 @@ importers:
       '@radix-ui/react-dialog':
         specifier: ^1.1.6
         version: 1.1.6(@types/react-dom@19.0.4(@types/react@19.0.10))(@types/react@19.0.10)(react-dom@19.0.0(react@19.0.0))(react@19.0.0)
+      '@radix-ui/react-dropdown-menu':
+        specifier: ^2.1.11
+        version: 2.1.11(@types/react-dom@19.0.4(@types/react@19.0.10))(@types/react@19.0.10)(react-dom@19.0.0(react@19.0.0))(react@19.0.0)
       '@radix-ui/react-label':
         specifier: ^2.1.2
         version: 2.1.2(@types/react-dom@19.0.4(@types/react@19.0.10))(@types/react@19.0.10)(react-dom@19.0.0(react@19.0.0))(react@19.0.0)
@@ -1395,6 +1398,19 @@ packages:
       '@types/react-dom':
         optional: true
 
+  '@radix-ui/react-arrow@1.1.4':
+    resolution: {integrity: sha512-qz+fxrqgNxG0dYew5l7qR3c7wdgRu1XVUHGnGYX7rg5HM4p9SWaRmJwfgR3J0SgyUKayLmzQIun+N6rWRgiRKw==}
+    peerDependencies:
+      '@types/react': '*'
+      '@types/react-dom': '*'
+      react: ^16.8 || ^17.0 || ^18.0 || ^19.0 || ^19.0.0-rc
+      react-dom: ^16.8 || ^17.0 || ^18.0 || ^19.0 || ^19.0.0-rc
+    peerDependenciesMeta:
+      '@types/react':
+        optional: true
+      '@types/react-dom':
+        optional: true
+
   '@radix-ui/react-avatar@1.1.4':
     resolution: {integrity: sha512-+kBesLBzwqyDiYCtYFK+6Ktf+N7+Y6QOTUueLGLIbLZ/YeyFW6bsBGDsN+5HxHpM55C90u5fxsg0ErxzXTcwKA==}
     peerDependencies:
@@ -1434,6 +1450,19 @@ packages:
       '@types/react-dom':
         optional: true
 
+  '@radix-ui/react-collection@1.1.4':
+    resolution: {integrity: sha512-cv4vSf7HttqXilDnAnvINd53OTl1/bjUYVZrkFnA7nwmY9Ob2POUy0WY0sfqBAe1s5FyKsyceQlqiEGPYNTadg==}
+    peerDependencies:
+      '@types/react': '*'
+      '@types/react-dom': '*'
+      react: ^16.8 || ^17.0 || ^18.0 || ^19.0 || ^19.0.0-rc
+      react-dom: ^16.8 || ^17.0 || ^18.0 || ^19.0 || ^19.0.0-rc
+    peerDependenciesMeta:
+      '@types/react':
+        optional: true
+      '@types/react-dom':
+        optional: true
+
   '@radix-ui/react-compose-refs@1.1.1':
     resolution: {integrity: sha512-Y9VzoRDSJtgFMUCoiZBDVo084VQ5hfpXxVE+NgkdNsjiDBByiImMZKKhxMwCbdHvhlENG6a833CbFkOQvTricw==}
     peerDependencies:
@@ -1492,6 +1521,15 @@ packages:
       '@types/react':
         optional: true
 
+  '@radix-ui/react-direction@1.1.1':
+    resolution: {integrity: sha512-1UEWRX6jnOA2y4H5WczZ44gOOjTEmlqv1uNW4GAJEO5+bauCBhv8snY65Iw5/VOS/ghKN9gr2KjnLKxrsvoMVw==}
+    peerDependencies:
+      '@types/react': '*'
+      react: ^16.8 || ^17.0 || ^18.0 || ^19.0 || ^19.0.0-rc
+    peerDependenciesMeta:
+      '@types/react':
+        optional: true
+
   '@radix-ui/react-dismissable-layer@1.1.5':
     resolution: {integrity: sha512-E4TywXY6UsXNRhFrECa5HAvE5/4BFcGyfTyK36gP+pAW1ed7UTK4vKwdr53gAJYwqbfCWC6ATvJa3J3R/9+Qrg==}
     peerDependencies:
@@ -1505,6 +1543,32 @@ packages:
       '@types/react-dom':
         optional: true
 
+  '@radix-ui/react-dismissable-layer@1.1.7':
+    resolution: {integrity: sha512-j5+WBUdhccJsmH5/H0K6RncjDtoALSEr6jbkaZu+bjw6hOPOhHycr6vEUujl+HBK8kjUfWcoCJXxP6e4lUlMZw==}
+    peerDependencies:
+      '@types/react': '*'
+      '@types/react-dom': '*'
+      react: ^16.8 || ^17.0 || ^18.0 || ^19.0 || ^19.0.0-rc
+      react-dom: ^16.8 || ^17.0 || ^18.0 || ^19.0 || ^19.0.0-rc
+    peerDependenciesMeta:
+      '@types/react':
+        optional: true
+      '@types/react-dom':
+        optional: true
+
+  '@radix-ui/react-dropdown-menu@2.1.11':
+    resolution: {integrity: sha512-wbPE3cFBfLl+S+LCxChWQGX0k14zUxgvep1HEnLhJ9mNhjyO3ETzRviAeKZ3XomT/iVRRZAWFsnFZ3N0wI8OmA==}
+    peerDependencies:
+      '@types/react': '*'
+      '@types/react-dom': '*'
+      react: ^16.8 || ^17.0 || ^18.0 || ^19.0 || ^19.0.0-rc
+      react-dom: ^16.8 || ^17.0 || ^18.0 || ^19.0 || ^19.0.0-rc
+    peerDependenciesMeta:
+      '@types/react':
+        optional: true
+      '@types/react-dom':
+        optional: true
+
   '@radix-ui/react-focus-guards@1.1.1':
     resolution: {integrity: sha512-pSIwfrT1a6sIoDASCSpFwOasEwKTZWDw/iBdtnqKO7v6FeOzYJ7U53cPzYFVR3geGGXgVHaH+CdngrrAzqUGxg==}
     peerDependencies:
@@ -1514,6 +1578,15 @@ packages:
       '@types/react':
         optional: true
 
+  '@radix-ui/react-focus-guards@1.1.2':
+    resolution: {integrity: sha512-fyjAACV62oPV925xFCrH8DR5xWhg9KYtJT4s3u54jxp+L/hbpTY2kIeEFFbFe+a/HCE94zGQMZLIpVTPVZDhaA==}
+    peerDependencies:
+      '@types/react': '*'
+      react: ^16.8 || ^17.0 || ^18.0 || ^19.0 || ^19.0.0-rc
+    peerDependenciesMeta:
+      '@types/react':
+        optional: true
+
   '@radix-ui/react-focus-scope@1.1.2':
     resolution: {integrity: sha512-zxwE80FCU7lcXUGWkdt6XpTTCKPitG1XKOwViTxHVKIJhZl9MvIl2dVHeZENCWD9+EdWv05wlaEkRXUykU27RA==}
     peerDependencies:
@@ -1527,6 +1600,19 @@ packages:
       '@types/react-dom':
         optional: true
 
+  '@radix-ui/react-focus-scope@1.1.4':
+    resolution: {integrity: sha512-r2annK27lIW5w9Ho5NyQgqs0MmgZSTIKXWpVCJaLC1q2kZrZkcqnmHkCHMEmv8XLvsLlurKMPT+kbKkRkm/xVA==}
+    peerDependencies:
+      '@types/react': '*'
+      '@types/react-dom': '*'
+      react: ^16.8 || ^17.0 || ^18.0 || ^19.0 || ^19.0.0-rc
+      react-dom: ^16.8 || ^17.0 || ^18.0 || ^19.0 || ^19.0.0-rc
+    peerDependenciesMeta:
+      '@types/react':
+        optional: true
+      '@types/react-dom':
+        optional: true
+
   '@radix-ui/react-id@1.1.0':
     resolution: {integrity: sha512-EJUrI8yYh7WOjNOqpoJaf1jlFIH2LvtgAl+YcFqNCa+4hj64ZXmPkAKOFs/ukjz3byN6bdb/AVUqHkI8/uWWMA==}
     peerDependencies:
@@ -1536,6 +1622,15 @@ packages:
       '@types/react':
         optional: true
 
+  '@radix-ui/react-id@1.1.1':
+    resolution: {integrity: sha512-kGkGegYIdQsOb4XjsfM97rXsiHaBwco+hFI66oO4s9LU+PLAC5oJ7khdOVFxkhsmlbpUqDAvXw11CluXP+jkHg==}
+    peerDependencies:
+      '@types/react': '*'
+      react: ^16.8 || ^17.0 || ^18.0 || ^19.0 || ^19.0.0-rc
+    peerDependenciesMeta:
+      '@types/react':
+        optional: true
+
   '@radix-ui/react-label@2.1.2':
     resolution: {integrity: sha512-zo1uGMTaNlHehDyFQcDZXRJhUPDuukcnHz0/jnrup0JA6qL+AFpAnty+7VKa9esuU5xTblAZzTGYJKSKaBxBhw==}
     peerDependencies:
@@ -1549,6 +1644,19 @@ packages:
       '@types/react-dom':
         optional: true
 
+  '@radix-ui/react-menu@2.1.11':
+    resolution: {integrity: sha512-sbFI4Qaw02J0ogmR9tOMsSqsdrGNpUanlPYAqTE2JJafow8ecHtykg4fSTjNHBdDl4deiKMK+RhTEwyVhP7UDA==}
+    peerDependencies:
+      '@types/react': '*'
+      '@types/react-dom': '*'
+      react: ^16.8 || ^17.0 || ^18.0 || ^19.0 || ^19.0.0-rc
+      react-dom: ^16.8 || ^17.0 || ^18.0 || ^19.0 || ^19.0.0-rc
+    peerDependenciesMeta:
+      '@types/react':
+        optional: true
+      '@types/react-dom':
+        optional: true
+
   '@radix-ui/react-popover@1.1.6':
     resolution: {integrity: sha512-NQouW0x4/GnkFJ/pRqsIS3rM/k97VzKnVb2jB7Gq7VEGPy5g7uNV1ykySFt7eWSp3i2uSGFwaJcvIRJBAHmmFg==}
     peerDependencies:
@@ -1575,6 +1683,19 @@ packages:
       '@types/react-dom':
         optional: true
 
+  '@radix-ui/react-popper@1.2.4':
+    resolution: {integrity: sha512-3p2Rgm/a1cK0r/UVkx5F/K9v/EplfjAeIFCGOPYPO4lZ0jtg4iSQXt/YGTSLWaf4x7NG6Z4+uKFcylcTZjeqDA==}
+    peerDependencies:
+      '@types/react': '*'
+      '@types/react-dom': '*'
+      react: ^16.8 || ^17.0 || ^18.0 || ^19.0 || ^19.0.0-rc
+      react-dom: ^16.8 || ^17.0 || ^18.0 || ^19.0 || ^19.0.0-rc
+    peerDependenciesMeta:
+      '@types/react':
+        optional: true
+      '@types/react-dom':
+        optional: true
+
   '@radix-ui/react-portal@1.1.4':
     resolution: {integrity: sha512-sn2O9k1rPFYVyKd5LAJfo96JlSGVFpa1fS6UuBJfrZadudiw5tAmru+n1x7aMRQ84qDM71Zh1+SzK5QwU0tJfA==}
     peerDependencies:
@@ -1588,6 +1709,19 @@ packages:
       '@types/react-dom':
         optional: true
 
+  '@radix-ui/react-portal@1.1.6':
+    resolution: {integrity: sha512-XmsIl2z1n/TsYFLIdYam2rmFwf9OC/Sh2avkbmVMDuBZIe7hSpM0cYnWPAo7nHOVx8zTuwDZGByfcqLdnzp3Vw==}
+    peerDependencies:
+      '@types/react': '*'
+      '@types/react-dom': '*'
+      react: ^16.8 || ^17.0 || ^18.0 || ^19.0 || ^19.0.0-rc
+      react-dom: ^16.8 || ^17.0 || ^18.0 || ^19.0 || ^19.0.0-rc
+    peerDependenciesMeta:
+      '@types/react':
+        optional: true
+      '@types/react-dom':
+        optional: true
+
   '@radix-ui/react-presence@1.1.2':
     resolution: {integrity: sha512-18TFr80t5EVgL9x1SwF/YGtfG+l0BS0PRAlCWBDoBEiDQjeKgnNZRVJp/oVBl24sr3Gbfwc/Qpj4OcWTQMsAEg==}
     peerDependencies:
@@ -1640,6 +1774,19 @@ packages:
       '@types/react-dom':
         optional: true
 
+  '@radix-ui/react-primitive@2.1.0':
+    resolution: {integrity: sha512-/J/FhLdK0zVcILOwt5g+dH4KnkonCtkVJsa2G6JmvbbtZfBEI1gMsO3QMjseL4F/SwfAMt1Vc/0XKYKq+xJ1sw==}
+    peerDependencies:
+      '@types/react': '*'
+      '@types/react-dom': '*'
+      react: ^16.8 || ^17.0 || ^18.0 || ^19.0 || ^19.0.0-rc
+      react-dom: ^16.8 || ^17.0 || ^18.0 || ^19.0 || ^19.0.0-rc
+    peerDependenciesMeta:
+      '@types/react':
+        optional: true
+      '@types/react-dom':
+        optional: true
+
   '@radix-ui/react-progress@1.1.3':
     resolution: {integrity: sha512-F56aZPGTPb4qJQ/vDjnAq63oTu/DRoIG/Asb5XKOWj8rpefNLtUllR969j5QDN2sRrTk9VXIqQDRj5VvAuquaw==}
     peerDependencies:
@@ -1653,6 +1800,19 @@ packages:
       '@types/react-dom':
         optional: true
 
+  '@radix-ui/react-roving-focus@1.1.7':
+    resolution: {integrity: sha512-C6oAg451/fQT3EGbWHbCQjYTtbyjNO1uzQgMzwyivcHT3GKNEmu1q3UuREhN+HzHAVtv3ivMVK08QlC+PkYw9Q==}
+    peerDependencies:
+      '@types/react': '*'
+      '@types/react-dom': '*'
+      react: ^16.8 || ^17.0 || ^18.0 || ^19.0 || ^19.0.0-rc
+      react-dom: ^16.8 || ^17.0 || ^18.0 || ^19.0 || ^19.0.0-rc
+    peerDependenciesMeta:
+      '@types/react':
+        optional: true
+      '@types/react-dom':
+        optional: true
+
   '@radix-ui/react-separator@1.1.3':
     resolution: {integrity: sha512-2omrWKJvxR0U/tkIXezcc1nFMwtLU0+b/rDK40gnzJqTLWQ/TD/D5IYVefp9sC3QWfeQbpSbEA6op9MQKyaALQ==}
     peerDependencies:
@@ -1759,6 +1919,24 @@ packages:
       '@types/react':
         optional: true
 
+  '@radix-ui/react-use-controllable-state@1.2.2':
+    resolution: {integrity: sha512-BjasUjixPFdS+NKkypcyyN5Pmg83Olst0+c6vGov0diwTEo6mgdqVR6hxcEgFuh4QrAs7Rc+9KuGJ9TVCj0Zzg==}
+    peerDependencies:
+      '@types/react': '*'
+      react: ^16.8 || ^17.0 || ^18.0 || ^19.0 || ^19.0.0-rc
+    peerDependenciesMeta:
+      '@types/react':
+        optional: true
+
+  '@radix-ui/react-use-effect-event@0.0.2':
+    resolution: {integrity: sha512-Qp8WbZOBe+blgpuUT+lw2xheLP8q0oatc9UpmiemEICxGvFLYmHm9QowVZGHtJlGbS6A6yJ3iViad/2cVjnOiA==}
+    peerDependencies:
+      '@types/react': '*'
+      react: ^16.8 || ^17.0 || ^18.0 || ^19.0 || ^19.0.0-rc
+    peerDependenciesMeta:
+      '@types/react':
+        optional: true
+
   '@radix-ui/react-use-escape-keydown@1.1.0':
     resolution: {integrity: sha512-L7vwWlR1kTTQ3oh7g1O0CBF3YCyyTj8NmhLR+phShpyA50HCfBFKVJTpshm9PzLiKmehsrQzTYTpX9HvmC9rhw==}
     peerDependencies:
@@ -1768,6 +1946,15 @@ packages:
       '@types/react':
         optional: true
 
+  '@radix-ui/react-use-escape-keydown@1.1.1':
+    resolution: {integrity: sha512-Il0+boE7w/XebUHyBjroE+DbByORGR9KKmITzbR7MyQ4akpORYP/ZmbhAr0DG7RmmBqoOnZdy2QlvajJ2QA59g==}
+    peerDependencies:
+      '@types/react': '*'
+      react: ^16.8 || ^17.0 || ^18.0 || ^19.0 || ^19.0.0-rc
+    peerDependenciesMeta:
+      '@types/react':
+        optional: true
+
   '@radix-ui/react-use-layout-effect@1.1.0':
     resolution: {integrity: sha512-+FPE0rOdziWSrH9athwI1R0HDVbWlEhd+FR+aSDk4uWGmSJ9Z54sdZVDQPZAinJhJXwfT+qnj969mCsT2gfm5w==}
     peerDependencies:
@@ -1813,6 +2000,15 @@ packages:
       '@types/react':
         optional: true
 
+  '@radix-ui/react-use-rect@1.1.1':
+    resolution: {integrity: sha512-QTYuDesS0VtuHNNvMh+CjlKJ4LJickCMUAqjlE3+j8w+RlRpwyX3apEQKGFzbZGdo7XNG1tXa+bQqIE7HIXT2w==}
+    peerDependencies:
+      '@types/react': '*'
+      react: ^16.8 || ^17.0 || ^18.0 || ^19.0 || ^19.0.0-rc
+    peerDependenciesMeta:
+      '@types/react':
+        optional: true
+
   '@radix-ui/react-use-size@1.1.0':
     resolution: {integrity: sha512-XW3/vWuIXHa+2Uwcc2ABSfcCledmXhhQPlGbfcRXbiUQI5Icjcg19BGCZVKKInYbvUCut/ufbbLLPFC5cbb1hw==}
     peerDependencies:
@@ -1847,6 +2043,9 @@ packages:
   '@radix-ui/rect@1.1.0':
     resolution: {integrity: sha512-A9+lCBZoaMJlVKcRBz2YByCG+Cp2t6nAnMnNba+XiWxnj6r4JUFqfsgwocMBZU9LPtdxC6wB56ySYpc7LQIoJg==}
 
+  '@radix-ui/rect@1.1.1':
+    resolution: {integrity: sha512-HPwpGIzkl28mWyZqG52jiqDJ12waP11Pa1lGoiyUkIEuMLBP0oeK/C89esbXrxsky5we7dfd8U58nm0SgAWpVw==}
+
   '@react-email/body@0.0.11':
     resolution: {integrity: sha512-ZSD2SxVSgUjHGrB0Wi+4tu3MEpB4fYSbezsFNEJk2xCWDBkFiOeEsjTmR5dvi+CxTK691hQTQlHv0XWuP7ENTg==}
     peerDependencies:
@@ -6814,6 +7013,15 @@ snapshots:
       '@types/react': 19.0.10
       '@types/react-dom': 19.0.4(@types/react@19.0.10)
 
+  '@radix-ui/react-arrow@1.1.4(@types/react-dom@19.0.4(@types/react@19.0.10))(@types/react@19.0.10)(react-dom@19.0.0(react@19.0.0))(react@19.0.0)':
+    dependencies:
+      '@radix-ui/react-primitive': 2.1.0(@types/react-dom@19.0.4(@types/react@19.0.10))(@types/react@19.0.10)(react-dom@19.0.0(react@19.0.0))(react@19.0.0)
+      react: 19.0.0
+      react-dom: 19.0.0(react@19.0.0)
+    optionalDependencies:
+      '@types/react': 19.0.10
+      '@types/react-dom': 19.0.4(@types/react@19.0.10)
+
   '@radix-ui/react-avatar@1.1.4(@types/react-dom@19.0.4(@types/react@19.0.10))(@types/react@19.0.10)(react-dom@19.0.0(react@19.0.0))(react@19.0.0)':
     dependencies:
       '@radix-ui/react-context': 1.1.2(@types/react@19.0.10)(react@19.0.0)
@@ -6854,6 +7062,18 @@ snapshots:
       '@types/react': 19.0.10
       '@types/react-dom': 19.0.4(@types/react@19.0.10)
 
+  '@radix-ui/react-collection@1.1.4(@types/react-dom@19.0.4(@types/react@19.0.10))(@types/react@19.0.10)(react-dom@19.0.0(react@19.0.0))(react@19.0.0)':
+    dependencies:
+      '@radix-ui/react-compose-refs': 1.1.2(@types/react@19.0.10)(react@19.0.0)
+      '@radix-ui/react-context': 1.1.2(@types/react@19.0.10)(react@19.0.0)
+      '@radix-ui/react-primitive': 2.1.0(@types/react-dom@19.0.4(@types/react@19.0.10))(@types/react@19.0.10)(react-dom@19.0.0(react@19.0.0))(react@19.0.0)
+      '@radix-ui/react-slot': 1.2.0(@types/react@19.0.10)(react@19.0.0)
+      react: 19.0.0
+      react-dom: 19.0.0(react@19.0.0)
+    optionalDependencies:
+      '@types/react': 19.0.10
+      '@types/react-dom': 19.0.4(@types/react@19.0.10)
+
   '@radix-ui/react-compose-refs@1.1.1(@types/react@19.0.10)(react@19.0.0)':
     dependencies:
       react: 19.0.0
@@ -6906,6 +7126,12 @@ snapshots:
     optionalDependencies:
       '@types/react': 19.0.10
 
+  '@radix-ui/react-direction@1.1.1(@types/react@19.0.10)(react@19.0.0)':
+    dependencies:
+      react: 19.0.0
+    optionalDependencies:
+      '@types/react': 19.0.10
+
   '@radix-ui/react-dismissable-layer@1.1.5(@types/react-dom@19.0.4(@types/react@19.0.10))(@types/react@19.0.10)(react-dom@19.0.0(react@19.0.0))(react@19.0.0)':
     dependencies:
       '@radix-ui/primitive': 1.1.1
@@ -6919,12 +7145,46 @@ snapshots:
       '@types/react': 19.0.10
       '@types/react-dom': 19.0.4(@types/react@19.0.10)
 
+  '@radix-ui/react-dismissable-layer@1.1.7(@types/react-dom@19.0.4(@types/react@19.0.10))(@types/react@19.0.10)(react-dom@19.0.0(react@19.0.0))(react@19.0.0)':
+    dependencies:
+      '@radix-ui/primitive': 1.1.2
+      '@radix-ui/react-compose-refs': 1.1.2(@types/react@19.0.10)(react@19.0.0)
+      '@radix-ui/react-primitive': 2.1.0(@types/react-dom@19.0.4(@types/react@19.0.10))(@types/react@19.0.10)(react-dom@19.0.0(react@19.0.0))(react@19.0.0)
+      '@radix-ui/react-use-callback-ref': 1.1.1(@types/react@19.0.10)(react@19.0.0)
+      '@radix-ui/react-use-escape-keydown': 1.1.1(@types/react@19.0.10)(react@19.0.0)
+      react: 19.0.0
+      react-dom: 19.0.0(react@19.0.0)
+    optionalDependencies:
+      '@types/react': 19.0.10
+      '@types/react-dom': 19.0.4(@types/react@19.0.10)
+
+  '@radix-ui/react-dropdown-menu@2.1.11(@types/react-dom@19.0.4(@types/react@19.0.10))(@types/react@19.0.10)(react-dom@19.0.0(react@19.0.0))(react@19.0.0)':
+    dependencies:
+      '@radix-ui/primitive': 1.1.2
+      '@radix-ui/react-compose-refs': 1.1.2(@types/react@19.0.10)(react@19.0.0)
+      '@radix-ui/react-context': 1.1.2(@types/react@19.0.10)(react@19.0.0)
+      '@radix-ui/react-id': 1.1.1(@types/react@19.0.10)(react@19.0.0)
+      '@radix-ui/react-menu': 2.1.11(@types/react-dom@19.0.4(@types/react@19.0.10))(@types/react@19.0.10)(react-dom@19.0.0(react@19.0.0))(react@19.0.0)
+      '@radix-ui/react-primitive': 2.1.0(@types/react-dom@19.0.4(@types/react@19.0.10))(@types/react@19.0.10)(react-dom@19.0.0(react@19.0.0))(react@19.0.0)
+      '@radix-ui/react-use-controllable-state': 1.2.2(@types/react@19.0.10)(react@19.0.0)
+      react: 19.0.0
+      react-dom: 19.0.0(react@19.0.0)
+    optionalDependencies:
+      '@types/react': 19.0.10
+      '@types/react-dom': 19.0.4(@types/react@19.0.10)
+
   '@radix-ui/react-focus-guards@1.1.1(@types/react@19.0.10)(react@19.0.0)':
     dependencies:
       react: 19.0.0
     optionalDependencies:
       '@types/react': 19.0.10
 
+  '@radix-ui/react-focus-guards@1.1.2(@types/react@19.0.10)(react@19.0.0)':
+    dependencies:
+      react: 19.0.0
+    optionalDependencies:
+      '@types/react': 19.0.10
+
   '@radix-ui/react-focus-scope@1.1.2(@types/react-dom@19.0.4(@types/react@19.0.10))(@types/react@19.0.10)(react-dom@19.0.0(react@19.0.0))(react@19.0.0)':
     dependencies:
       '@radix-ui/react-compose-refs': 1.1.1(@types/react@19.0.10)(react@19.0.0)
@@ -6936,13 +7196,31 @@ snapshots:
       '@types/react': 19.0.10
       '@types/react-dom': 19.0.4(@types/react@19.0.10)
 
+  '@radix-ui/react-focus-scope@1.1.4(@types/react-dom@19.0.4(@types/react@19.0.10))(@types/react@19.0.10)(react-dom@19.0.0(react@19.0.0))(react@19.0.0)':
+    dependencies:
+      '@radix-ui/react-compose-refs': 1.1.2(@types/react@19.0.10)(react@19.0.0)
+      '@radix-ui/react-primitive': 2.1.0(@types/react-dom@19.0.4(@types/react@19.0.10))(@types/react@19.0.10)(react-dom@19.0.0(react@19.0.0))(react@19.0.0)
+      '@radix-ui/react-use-callback-ref': 1.1.1(@types/react@19.0.10)(react@19.0.0)
+      react: 19.0.0
+      react-dom: 19.0.0(react@19.0.0)
+    optionalDependencies:
+      '@types/react': 19.0.10
+      '@types/react-dom': 19.0.4(@types/react@19.0.10)
+
   '@radix-ui/react-id@1.1.0(@types/react@19.0.10)(react@19.0.0)':
     dependencies:
       '@radix-ui/react-use-layout-effect': 1.1.0(@types/react@19.0.10)(react@19.0.0)
       react: 19.0.0
     optionalDependencies:
       '@types/react': 19.0.10
 
+  '@radix-ui/react-id@1.1.1(@types/react@19.0.10)(react@19.0.0)':
+    dependencies:
+      '@radix-ui/react-use-layout-effect': 1.1.1(@types/react@19.0.10)(react@19.0.0)
+      react: 19.0.0
+    optionalDependencies:
+      '@types/react': 19.0.10
+
   '@radix-ui/react-label@2.1.2(@types/react-dom@19.0.4(@types/react@19.0.10))(@types/react@19.0.10)(react-dom@19.0.0(react@19.0.0))(react@19.0.0)':
     dependencies:
       '@radix-ui/react-primitive': 2.0.2(@types/react-dom@19.0.4(@types/react@19.0.10))(@types/react@19.0.10)(react-dom@19.0.0(react@19.0.0))(react@19.0.0)
@@ -6952,6 +7230,32 @@ snapshots:
       '@types/react': 19.0.10
       '@types/react-dom': 19.0.4(@types/react@19.0.10)
 
+  '@radix-ui/react-menu@2.1.11(@types/react-dom@19.0.4(@types/react@19.0.10))(@types/react@19.0.10)(react-dom@19.0.0(react@19.0.0))(react@19.0.0)':
+    dependencies:
+      '@radix-ui/primitive': 1.1.2
+      '@radix-ui/react-collection': 1.1.4(@types/react-dom@19.0.4(@types/react@19.0.10))(@types/react@19.0.10)(react-dom@19.0.0(react@19.0.0))(react@19.0.0)
+      '@radix-ui/react-compose-refs': 1.1.2(@types/react@19.0.10)(react@19.0.0)
+      '@radix-ui/react-context': 1.1.2(@types/react@19.0.10)(react@19.0.0)
+      '@radix-ui/react-direction': 1.1.1(@types/react@19.0.10)(react@19.0.0)
+      '@radix-ui/react-dismissable-layer': 1.1.7(@types/react-dom@19.0.4(@types/react@19.0.10))(@types/react@19.0.10)(react-dom@19.0.0(react@19.0.0))(react@19.0.0)
+      '@radix-ui/react-focus-guards': 1.1.2(@types/react@19.0.10)(react@19.0.0)
+      '@radix-ui/react-focus-scope': 1.1.4(@types/react-dom@19.0.4(@types/react@19.0.10))(@types/react@19.0.10)(react-dom@19.0.0(react@19.0.0))(react@19.0.0)
+      '@radix-ui/react-id': 1.1.1(@types/react@19.0.10)(react@19.0.0)
+      '@radix-ui/react-popper': 1.2.4(@types/react-dom@19.0.4(@types/react@19.0.10))(@types/react@19.0.10)(react-dom@19.0.0(react@19.0.0))(react@19.0.0)
+      '@radix-ui/react-portal': 1.1.6(@types/react-dom@19.0.4(@types/react@19.0.10))(@types/react@19.0.10)(react-dom@19.0.0(react@19.0.0))(react@19.0.0)
+      '@radix-ui/react-presence': 1.1.3(@types/react-dom@19.0.4(@types/react@19.0.10))(@types/react@19.0.10)(react-dom@19.0.0(react@19.0.0))(react@19.0.0)
+      '@radix-ui/react-primitive': 2.1.0(@types/react-dom@19.0.4(@types/react@19.0.10))(@types/react@19.0.10)(react-dom@19.0.0(react@19.0.0))(react@19.0.0)
+      '@radix-ui/react-roving-focus': 1.1.7(@types/react-dom@19.0.4(@types/react@19.0.10))(@types/react@19.0.10)(react-dom@19.0.0(react@19.0.0))(react@19.0.0)
+      '@radix-ui/react-slot': 1.2.0(@types/react@19.0.10)(react@19.0.0)
+      '@radix-ui/react-use-callback-ref': 1.1.1(@types/react@19.0.10)(react@19.0.0)
+      aria-hidden: 1.2.4
+      react: 19.0.0
+      react-dom: 19.0.0(react@19.0.0)
+      react-remove-scroll: 2.6.3(@types/react@19.0.10)(react@19.0.0)
+    optionalDependencies:
+      '@types/react': 19.0.10
+      '@types/react-dom': 19.0.4(@types/react@19.0.10)
+
   '@radix-ui/react-popover@1.1.6(@types/react-dom@19.0.4(@types/react@19.0.10))(@types/react@19.0.10)(react-dom@19.0.0(react@19.0.0))(react@19.0.0)':
     dependencies:
       '@radix-ui/primitive': 1.1.1
@@ -6993,6 +7297,24 @@ snapshots:
       '@types/react': 19.0.10
       '@types/react-dom': 19.0.4(@types/react@19.0.10)
 
+  '@radix-ui/react-popper@1.2.4(@types/react-dom@19.0.4(@types/react@19.0.10))(@types/react@19.0.10)(react-dom@19.0.0(react@19.0.0))(react@19.0.0)':
+    dependencies:
+      '@floating-ui/react-dom': 2.1.2(react-dom@19.0.0(react@19.0.0))(react@19.0.0)
+      '@radix-ui/react-arrow': 1.1.4(@types/react-dom@19.0.4(@types/react@19.0.10))(@types/react@19.0.10)(react-dom@19.0.0(react@19.0.0))(react@19.0.0)
+      '@radix-ui/react-compose-refs': 1.1.2(@types/react@19.0.10)(react@19.0.0)
+      '@radix-ui/react-context': 1.1.2(@types/react@19.0.10)(react@19.0.0)
+      '@radix-ui/react-primitive': 2.1.0(@types/react-dom@19.0.4(@types/react@19.0.10))(@types/react@19.0.10)(react-dom@19.0.0(react@19.0.0))(react@19.0.0)
+      '@radix-ui/react-use-callback-ref': 1.1.1(@types/react@19.0.10)(react@19.0.0)
+      '@radix-ui/react-use-layout-effect': 1.1.1(@types/react@19.0.10)(react@19.0.0)
+      '@radix-ui/react-use-rect': 1.1.1(@types/react@19.0.10)(react@19.0.0)
+      '@radix-ui/react-use-size': 1.1.1(@types/react@19.0.10)(react@19.0.0)
+      '@radix-ui/rect': 1.1.1
+      react: 19.0.0
+      react-dom: 19.0.0(react@19.0.0)
+    optionalDependencies:
+      '@types/react': 19.0.10
+      '@types/react-dom': 19.0.4(@types/react@19.0.10)
+
   '@radix-ui/react-portal@1.1.4(@types/react-dom@19.0.4(@types/react@19.0.10))(@types/react@19.0.10)(react-dom@19.0.0(react@19.0.0))(react@19.0.0)':
     dependencies:
       '@radix-ui/react-primitive': 2.0.2(@types/react-dom@19.0.4(@types/react@19.0.10))(@types/react@19.0.10)(react-dom@19.0.0(react@19.0.0))(react@19.0.0)
@@ -7003,6 +7325,16 @@ snapshots:
       '@types/react': 19.0.10
       '@types/react-dom': 19.0.4(@types/react@19.0.10)
 
+  '@radix-ui/react-portal@1.1.6(@types/react-dom@19.0.4(@types/react@19.0.10))(@types/react@19.0.10)(react-dom@19.0.0(react@19.0.0))(react@19.0.0)':
+    dependencies:
+      '@radix-ui/react-primitive': 2.1.0(@types/react-dom@19.0.4(@types/react@19.0.10))(@types/react@19.0.10)(react-dom@19.0.0(react@19.0.0))(react@19.0.0)
+      '@radix-ui/react-use-layout-effect': 1.1.1(@types/react@19.0.10)(react@19.0.0)
+      react: 19.0.0
+      react-dom: 19.0.0(react@19.0.0)
+    optionalDependencies:
+      '@types/react': 19.0.10
+      '@types/react-dom': 19.0.4(@types/react@19.0.10)
+
   '@radix-ui/react-presence@1.1.2(@types/react-dom@19.0.4(@types/react@19.0.10))(@types/react@19.0.10)(react-dom@19.0.0(react@19.0.0))(react@19.0.0)':
     dependencies:
       '@radix-ui/react-compose-refs': 1.1.1(@types/react@19.0.10)(react@19.0.0)
@@ -7041,6 +7373,15 @@ snapshots:
       '@types/react': 19.0.10
       '@types/react-dom': 19.0.4(@types/react@19.0.10)
 
+  '@radix-ui/react-primitive@2.1.0(@types/react-dom@19.0.4(@types/react@19.0.10))(@types/react@19.0.10)(react-dom@19.0.0(react@19.0.0))(react@19.0.0)':
+    dependencies:
+      '@radix-ui/react-slot': 1.2.0(@types/react@19.0.10)(react@19.0.0)
+      react: 19.0.0
+      react-dom: 19.0.0(react@19.0.0)
+    optionalDependencies:
+      '@types/react': 19.0.10
+      '@types/react-dom': 19.0.4(@types/react@19.0.10)
+
   '@radix-ui/react-progress@1.1.3(@types/react-dom@19.0.4(@types/react@19.0.10))(@types/react@19.0.10)(react-dom@19.0.0(react@19.0.0))(react@19.0.0)':
     dependencies:
       '@radix-ui/react-context': 1.1.2(@types/react@19.0.10)(react@19.0.0)
@@ -7051,6 +7392,23 @@ snapshots:
       '@types/react': 19.0.10
       '@types/react-dom': 19.0.4(@types/react@19.0.10)
 
+  '@radix-ui/react-roving-focus@1.1.7(@types/react-dom@19.0.4(@types/react@19.0.10))(@types/react@19.0.10)(react-dom@19.0.0(react@19.0.0))(react@19.0.0)':
+    dependencies:
+      '@radix-ui/primitive': 1.1.2
+      '@radix-ui/react-collection': 1.1.4(@types/react-dom@19.0.4(@types/react@19.0.10))(@types/react@19.0.10)(react-dom@19.0.0(react@19.0.0))(react@19.0.0)
+      '@radix-ui/react-compose-refs': 1.1.2(@types/react@19.0.10)(react@19.0.0)
+      '@radix-ui/react-context': 1.1.2(@types/react@19.0.10)(react@19.0.0)
+      '@radix-ui/react-direction': 1.1.1(@types/react@19.0.10)(react@19.0.0)
+      '@radix-ui/react-id': 1.1.1(@types/react@19.0.10)(react@19.0.0)
+      '@radix-ui/react-primitive': 2.1.0(@types/react-dom@19.0.4(@types/react@19.0.10))(@types/react@19.0.10)(react-dom@19.0.0(react@19.0.0))(react@19.0.0)
+      '@radix-ui/react-use-callback-ref': 1.1.1(@types/react@19.0.10)(react@19.0.0)
+      '@radix-ui/react-use-controllable-state': 1.2.2(@types/react@19.0.10)(react@19.0.0)
+      react: 19.0.0
+      react-dom: 19.0.0(react@19.0.0)
+    optionalDependencies:
+      '@types/react': 19.0.10
+      '@types/react-dom': 19.0.4(@types/react@19.0.10)
+
   '@radix-ui/react-separator@1.1.3(@types/react-dom@19.0.4(@types/react@19.0.10))(@types/react@19.0.10)(react-dom@19.0.0(react@19.0.0))(react@19.0.0)':
     dependencies:
       '@radix-ui/react-primitive': 2.0.3(@types/react-dom@19.0.4(@types/react@19.0.10))(@types/react@19.0.10)(react-dom@19.0.0(react@19.0.0))(react@19.0.0)
@@ -7154,13 +7512,35 @@ snapshots:
     optionalDependencies:
       '@types/react': 19.0.10
 
+  '@radix-ui/react-use-controllable-state@1.2.2(@types/react@19.0.10)(react@19.0.0)':
+    dependencies:
+      '@radix-ui/react-use-effect-event': 0.0.2(@types/react@19.0.10)(react@19.0.0)
+      '@radix-ui/react-use-layout-effect': 1.1.1(@types/react@19.0.10)(react@19.0.0)
+      react: 19.0.0
+    optionalDependencies:
+      '@types/react': 19.0.10
+
+  '@radix-ui/react-use-effect-event@0.0.2(@types/react@19.0.10)(react@19.0.0)':
+    dependencies:
+      '@radix-ui/react-use-layout-effect': 1.1.1(@types/react@19.0.10)(react@19.0.0)
+      react: 19.0.0
+    optionalDependencies:
+      '@types/react': 19.0.10
+
   '@radix-ui/react-use-escape-keydown@1.1.0(@types/react@19.0.10)(react@19.0.0)':
     dependencies:
       '@radix-ui/react-use-callback-ref': 1.1.0(@types/react@19.0.10)(react@19.0.0)
       react: 19.0.0
     optionalDependencies:
       '@types/react': 19.0.10
 
+  '@radix-ui/react-use-escape-keydown@1.1.1(@types/react@19.0.10)(react@19.0.0)':
+    dependencies:
+      '@radix-ui/react-use-callback-ref': 1.1.1(@types/react@19.0.10)(react@19.0.0)
+      react: 19.0.0
+    optionalDependencies:
+      '@types/react': 19.0.10
+
   '@radix-ui/react-use-layout-effect@1.1.0(@types/react@19.0.10)(react@19.0.0)':
     dependencies:
       react: 19.0.0
@@ -7192,6 +7572,13 @@ snapshots:
     optionalDependencies:
       '@types/react': 19.0.10
 
+  '@radix-ui/react-use-rect@1.1.1(@types/react@19.0.10)(react@19.0.0)':
+    dependencies:
+      '@radix-ui/rect': 1.1.1
+      react: 19.0.0
+    optionalDependencies:
+      '@types/react': 19.0.10
+
   '@radix-ui/react-use-size@1.1.0(@types/react@19.0.10)(react@19.0.0)':
     dependencies:
       '@radix-ui/react-use-layout-effect': 1.1.0(@types/react@19.0.10)(react@19.0.0)
@@ -7217,6 +7604,8 @@ snapshots:
 
   '@radix-ui/rect@1.1.0': {}
 
+  '@radix-ui/rect@1.1.1': {}
+
   '@react-email/body@0.0.11(react@19.0.0)':
     dependencies:
       react: 19.0.0
---FILE---
@@ -3,342 +3,106 @@
 import { zodResolver } from "@hookform/resolvers/zod";
 import Link from "next/link";
 import { useRouter } from "next/navigation";
-import { useEffect, useMemo } from "react";
+import { useEffect } from "react";
 import { useForm } from "react-hook-form";
 import { z } from "zod";
 import { optionGrantTypeDisplayNames, relationshipDisplayNames, vestingTriggerDisplayNames } from "@/app/equity/grants";
 import ComboBox from "@/components/ComboBox";
 import FormSection from "@/components/FormSection";
 import MainLayout from "@/components/layouts/Main";
+import { MutationStatusButton } from "@/components/MutationButton";
+import NumberInput from "@/components/NumberInput";
 import { Button } from "@/components/ui/button";
 import { CardContent } from "@/components/ui/card";
 import { Form, FormControl, FormDescription, FormField, FormItem, FormLabel, FormMessage } from "@/components/ui/form";
 import { Input } from "@/components/ui/input";
+import { optionGrantIssueDateRelationships, optionGrantTypes, optionGrantVestingTriggers } from "@/db/enums";
 import { useCurrentCompany } from "@/global";
 import { trpc } from "@/trpc/client";
 import { assertDefined } from "@/utils/assert";
 
 const MAX_VESTING_DURATION_IN_MONTHS = 120;
 
-// type IssueDateRelationship = keyof typeof relationshipDisplayNames;
-// type OptionGrantType = keyof typeof optionGrantTypeDisplayNames;
-// type VestingTrigger = keyof typeof vestingTriggerDisplayNames;
-
-const vestingFrequencyOptions = [
-  { label: "Monthly", value: "1" },
-  { label: "Quarterly", value: "3" },
-  { label: "Annually", value: "12" },
-];
-
-function _isLiteralValue<T extends Record<string, unknown>>(
-  value: string, 
-  obj: T
-): value is keyof T {
-  return Object.keys(obj).includes(value);
-}
-
-function createEnumSchema<T extends Record<string, string>>(obj: T, errorMsg: string) {
-  return z.enum(
-    Object.keys(obj).filter((key): key is keyof T => key in obj),
-    { required_error: errorMsg }
-  );
-}
-
 const formSchema = z.object({
-  contractor: z.string().min(1, "Must be present."),
-  option_pool: z.string().min(1, "Must be present."),
-  number_of_shares: z.number().gt(0, "Must be present and greater than 0."),
-  issue_date_relationship: createEnumSchema(relationshipDisplayNames, "Must be present."),
-  option_grant_type: createEnumSchema(optionGrantTypeDisplayNames, "Must be present."),
-  expires_at: z.number().min(0, "Must be present and greater than or equal to 0."),
-  vesting_trigger: createEnumSchema(vestingTriggerDisplayNames, "Must be present."),
-  vesting_schedule_id: z.string().optional(),
-  vesting_commencement_date: z.string().optional(),
-  total_vesting_duration_months: z.number().nullable(),
-  cliff_duration_months: z.number().nullable(),
-  vesting_frequency_months: z.string().nullable(),
-  voluntary_termination_exercise_months: z.number().min(0, "Must be present and greater than or equal to 0."),
-  involuntary_termination_exercise_months: z.number().min(0, "Must be present and greater than or equal to 0."),
-  termination_with_cause_exercise_months: z.number().min(0, "Must be present and greater than or equal to 0."),
-  death_exercise_months: z.number().min(0, "Must be present and greater than or equal to 0."),
-  disability_exercise_months: z.number().min(0, "Must be present and greater than or equal to 0."),
-  retirement_exercise_months: z.number().min(0, "Must be present and greater than or equal to 0."),
+  companyWorkerId: z.string().min(1, "Must be present."),
+  optionPoolId: z.string().min(1, "Must be present."),
+  numberOfShares: z.number().gt(0),
+  issueDateRelationship: z.enum(optionGrantIssueDateRelationships),
+  optionGrantType: z.enum(optionGrantTypes),
+  optionExpiryMonths: z.number().min(0),
+  vestingTrigger: z.enum(optionGrantVestingTriggers),
+  vestingScheduleId: z.string().nullable(),
+  vestingCommencementDate: z.string().nullable(),
+  totalVestingDurationMonths: z.number().nullable(),
+  cliffDurationMonths: z.number().nullable(),
+  vestingFrequencyMonths: z.string().nullable(),
+  voluntaryTerminationExerciseMonths: z.number().min(0),
+  involuntaryTerminationExerciseMonths: z.number().min(0),
+  terminationWithCauseExerciseMonths: z.number().min(0),
+  deathExerciseMonths: z.number().min(0),
+  disabilityExerciseMonths: z.number().min(0),
+  retirementExerciseMonths: z.number().min(0),
 });
-
-interface OptionPool {
-  id: string;
-  name: string;
-  availableShares: number;
-}
+const refinedSchema = formSchema.refine(
+  (data) => data.optionGrantType !== "iso" || !["employee", "founder"].includes(data.issueDateRelationship),
+  {
+    message: "ISOs can only be issued to employees or founders.",
+    path: ["optionGrantType"],
+  },
+);
 
 type FormValues = z.infer<typeof formSchema>;
 
-// interface FormContext {
-//   optionPools: OptionPool[];
-// }
-
-interface FormContext {
-  optionPools?: OptionPool[];
-}
-
-const formSchemaWithRefinements = formSchema
-  .refine(
-    (data, ctx) => {
-      const contextObj = typeof ctx === 'object' && ctx !== null ? ctx : {};
-      const formContext = 'context' in contextObj ? contextObj.context : undefined;
-      const optionPools = formContext && 'optionPools' in formContext ? formContext.optionPools : undefined;
-      
-      if (!data.option_pool || !optionPools) return true;
-      
-      const optionPool = optionPools.find((pool) => pool.id === data.option_pool);
-      if (!optionPool || typeof optionPool.availableShares !== 'number') return true;
-      
-      return optionPool.availableShares >= data.number_of_shares;
-    },
-    {
-      message: "Not enough shares available in the option pool to create a grant with this number of options.",
-      path: ["number_of_shares"],
-    },
-  )
-  .refine(
-    (data) =>
-      data.option_grant_type !== "iso" ||
-      data.issue_date_relationship === "employee" ||
-      data.issue_date_relationship === "founder",
-    {
-      message: "ISOs can only be issued to employees or founders.",
-      path: ["option_grant_type"],
-    },
-  )
-  .refine(
-    (data) => {
-      if (data.vesting_trigger === "scheduled") {
-        return !!data.vesting_schedule_id;
-      }
-      return true;
-    },
-    {
-      message: "Must be present.",
-      path: ["vesting_schedule_id"],
-    },
-  )
-  .refine(
-    (data) => {
-      if (data.vesting_trigger === "scheduled") {
-        return !!data.vesting_commencement_date;
-      }
-      return true;
-    },
-    {
-      message: "Must be present.",
-      path: ["vesting_commencement_date"],
-    },
-  )
-  .refine(
-    (data) => {
-      if (data.vesting_trigger === "scheduled" && data.vesting_schedule_id === "custom") {
-        return !!data.total_vesting_duration_months && data.total_vesting_duration_months > 0;
-      }
-      return true;
-    },
-    {
-      message: "Must be present and greater than 0.",
-      path: ["total_vesting_duration_months"],
-    },
-  )
-  .refine(
-    (data) => {
-      if (
-        data.vesting_trigger === "scheduled" &&
-        data.vesting_schedule_id === "custom" &&
-        data.total_vesting_duration_months
-      ) {
-        return data.total_vesting_duration_months <= MAX_VESTING_DURATION_IN_MONTHS;
-      }
-      return true;
-    },
-    {
-      message: `Must not be more than ${MAX_VESTING_DURATION_IN_MONTHS} months (${MAX_VESTING_DURATION_IN_MONTHS / 12} years).`,
-      path: ["total_vesting_duration_months"],
-    },
-  )
-  .refine(
-    (data) => {
-      if (data.vesting_trigger === "scheduled" && data.vesting_schedule_id === "custom") {
-        return data.cliff_duration_months !== null && data.cliff_duration_months >= 0;
-      }
-      return true;
-    },
-    {
-      message: "Must be present and greater than or equal to 0.",
-      path: ["cliff_duration_months"],
-    },
-  )
-  .refine(
-    (data) => {
-      if (
-        data.vesting_trigger === "scheduled" &&
-        data.vesting_schedule_id === "custom" &&
-        data.cliff_duration_months !== null &&
-        data.total_vesting_duration_months !== null
-      ) {
-        return data.cliff_duration_months < data.total_vesting_duration_months;
-      }
-      return true;
-    },
-    {
-      message: "Must be less than total vesting duration.",
-      path: ["cliff_duration_months"],
-    },
-  )
-  .refine(
-    (data) => {
-      if (data.vesting_trigger === "scheduled" && data.vesting_schedule_id === "custom") {
-        return !!data.vesting_frequency_months;
-      }
-      return true;
-    },
-    {
-      message: "Must be present.",
-      path: ["vesting_frequency_months"],
-    },
-  )
-  .refine(
-    (data) => {
-      if (
-        data.vesting_trigger === "scheduled" &&
-        data.vesting_schedule_id === "custom" &&
-        data.vesting_frequency_months &&
-        data.total_vesting_duration_months
-      ) {
-        return Number(data.vesting_frequency_months) <= data.total_vesting_duration_months;
-      }
-      return true;
-    },
-    {
-      message: "Must be less than total vesting duration.",
-      path: ["vesting_frequency_months"],
-    },
-  );
-
 export default function NewEquityGrant() {
   const today = assertDefined(new Date().toISOString().split("T")[0]);
   const router = useRouter();
   const trpcUtils = trpc.useUtils();
   const company = useCurrentCompany();
-  const [data] = trpc.equityGrants.new.useSuspenseQuery({
-    companyId: company.id,
-  });
+  const [data] = trpc.equityGrants.new.useSuspenseQuery({ companyId: company.id });
 
-  const recipientOptions = useMemo(
-    () =>
-      data.workers
-        .sort((a, b) => a.user.name.localeCompare(b.user.name))
-        .map((worker) => ({ label: worker.user.name, value: worker.id })),
-    [data.workers],
-  );
-  const optionPoolOptions = useMemo(
-    () =>
-      data.optionPools.map((optionPool) => ({
-        label: optionPool.name,
-        value: optionPool.id,
-      })),
-    [data.optionPools],
-  );
-  const vestingScheduleOptions = [
-    ...data.defaultVestingSchedules.map((schedule) => ({
-      label: schedule.name,
-      value: schedule.id,
-    })),
-    { label: "Custom", value: "custom" },
-  ];
-
-  const form = useForm<FormValues>({
-    resolver: zodResolver(formSchemaWithRefinements),
+  const form = useForm({
+    resolver: zodResolver(refinedSchema),
     defaultValues: {
-      contractor: "",
-      option_pool: data.optionPools.length === 1 ? data.optionPools[0]?.id : "",
-      number_of_shares: 0,
-      issue_date_relationship: undefined,
-      option_grant_type: "nso",
-      expires_at: null,
-      vesting_trigger: undefined,
-      vesting_schedule_id: undefined,
-      vesting_commencement_date: today,
-      total_vesting_duration_months: null,
-      cliff_duration_months: null,
-      vesting_frequency_months: null,
-      voluntary_termination_exercise_months: null,
-      involuntary_termination_exercise_months: null,
-      termination_with_cause_exercise_months: null,
-      death_exercise_months: null,
-      disability_exercise_months: null,
-      retirement_exercise_months: null,
+      companyWorkerId: "",
+      optionPoolId: data.optionPools[0]?.id ?? "",
+      numberOfShares: 0,
+      optionGrantType: "nso",
+      vestingCommencementDate: today,
     },
     context: {
       optionPools: data.optionPools,
     },
   });
 
-  const recipientId = form.watch("contractor");
-  const optionPoolId = form.watch("option_pool");
-  const issueDateRelationship = form.watch("issue_date_relationship");
-  const _grantType = form.watch("option_grant_type");
-  const vestingTrigger = form.watch("vesting_trigger");
-  const vestingScheduleId = form.watch("vesting_schedule_id");
-
+  const recipientId = form.watch("companyWorkerId");
+  const optionPoolId = form.watch("optionPoolId");
   const optionPool = data.optionPools.find((pool) => pool.id === optionPoolId);
   const recipient = data.workers.find(({ id }) => id === recipientId);
 
   useEffect(() => {
     if (!recipientId) return;
 
     if (recipient?.salaried) {
-      form.setValue("option_grant_type", "iso");
-      form.setValue("issue_date_relationship", "employee");
+      form.setValue("optionGrantType", "iso");
+      form.setValue("issueDateRelationship", "employee");
     } else {
       const lastGrant = recipient?.lastGrant;
-      form.setValue("option_grant_type", lastGrant?.optionGrantType ?? "nso");
-      form.setValue("issue_date_relationship", lastGrant?.issueDateRelationship);
+      form.setValue("optionGrantType", lastGrant?.optionGrantType ?? "nso");
+      form.setValue("issueDateRelationship", lastGrant?.issueDateRelationship ?? "employee");
     }
-  }, [recipientId, recipient, form]);
+  }, [recipientId]);
 
   useEffect(() => {
     if (!optionPool) return;
 
-    form.setValue("expires_at", optionPool.defaultOptionExpiryMonths);
-    form.setValue("voluntary_termination_exercise_months", optionPool.voluntaryTerminationExerciseMonths);
-    form.setValue("involuntary_termination_exercise_months", optionPool.involuntaryTerminationExerciseMonths);
-    form.setValue("termination_with_cause_exercise_months", optionPool.terminationWithCauseExerciseMonths);
-    form.setValue("death_exercise_months", optionPool.deathExerciseMonths);
-    form.setValue("disability_exercise_months", optionPool.disabilityExerciseMonths);
-    form.setValue("retirement_exercise_months", optionPool.retirementExerciseMonths);
-  }, [optionPoolId, optionPool, form]);
-
-  useEffect(() => {
-    form.setValue(
-      "vesting_trigger",
-      !issueDateRelationship
-        ? undefined
-        : issueDateRelationship === "employee" || issueDateRelationship === "founder"
-          ? "scheduled"
-          : "invoice_paid",
-    );
-  }, [issueDateRelationship, form]);
-
-  useEffect(() => {
-    if (vestingTrigger !== "scheduled") {
-      form.setValue("vesting_schedule_id", undefined);
-    }
-  }, [vestingTrigger, form]);
-
-  useEffect(() => {
-    if (vestingScheduleId !== "custom") {
-      form.setValue("total_vesting_duration_months", null);
-      form.setValue("cliff_duration_months", null);
-      form.setValue("vesting_frequency_months", null);
-    }
-  }, [vestingScheduleId, form]);
+    form.setValue("optionExpiryMonths", optionPool.defaultOptionExpiryMonths);
+    form.setValue("voluntaryTerminationExerciseMonths", optionPool.voluntaryTerminationExerciseMonths);
+    form.setValue("involuntaryTerminationExerciseMonths", optionPool.involuntaryTerminationExerciseMonths);
+    form.setValue("terminationWithCauseExerciseMonths", optionPool.terminationWithCauseExerciseMonths);
+    form.setValue("deathExerciseMonths", optionPool.deathExerciseMonths);
+    form.setValue("disabilityExerciseMonths", optionPool.disabilityExerciseMonths);
+    form.setValue("retirementExerciseMonths", optionPool.retirementExerciseMonths);
+  }, [optionPoolId]);
 
   const createEquityGrant = trpc.equityGrants.create.useMutation({
     onSuccess: async () => {
@@ -350,65 +114,54 @@ export default function NewEquityGrant() {
       router.push(`/equity/grants`);
     },
     onError: (error) => {
-      try {
-        type FormFieldName = keyof FormValues | "root";
-        
-        const errorInfoSchema = z.object({
-          error: z.string(),
-          attribute_name: z
-            .string()
-            .nullable()
-            .transform((value) => {
-              if (!value) return null;
-              const isFormField = (val: string): val is FormFieldName => 
-                Object.keys(formSchema.shape).includes(val) || val === "root";
-              return isFormField(value) ? value : "root";
-            }),
-        });
-
-        const errorInfo = errorInfoSchema.parse(JSON.parse(error.message));
-        if (errorInfo.attribute_name) {
-          form.setError(errorInfo.attribute_name, {
-            message: errorInfo.error,
-          });
-        } else {
-          form.setError("root", {
-            message: errorInfo.error,
-          });
-        }
-      } catch (_e) {
-        form.setError("root", {
-          message: error.message || "An unexpected error occurred",
-        });
-      }
+      const fieldNames = Object.keys(formSchema.shape);
+      const errorInfoSchema = z.object({
+        error: z.string(),
+        attribute_name: z
+          .string()
+          .nullable()
+          .transform((value) => {
+            const isFormField = (val: string): val is keyof FormValues => fieldNames.includes(val);
+            return value && isFormField(value) ? value : "root";
+          }),
+      });
+
+      const errorInfo = errorInfoSchema.parse(JSON.parse(error.message));
+      form.setError(errorInfo.attribute_name, { message: errorInfo.error });
     },
   });
 
-  const onSubmit = async (values: FormValues): Promise<void> => {
-    const isCustomVestingSchedule = values.vesting_trigger === "scheduled" && values.vesting_schedule_id === "custom";
-
-    await createEquityGrant.mutateAsync({
-      companyId: company.id,
-      companyWorkerId: values.contractor,
-      optionPoolId: values.option_pool,
-      numberOfShares: values.number_of_shares,
-      issueDateRelationship: values.issue_date_relationship,
-      optionGrantType: values.option_grant_type,
-      optionExpiryMonths: values.expires_at,
-      voluntaryTerminationExerciseMonths: values.voluntary_termination_exercise_months,
-      involuntaryTerminationExerciseMonths: values.involuntary_termination_exercise_months,
-      terminationWithCauseExerciseMonths: values.termination_with_cause_exercise_months,
-      deathExerciseMonths: values.death_exercise_months,
-      disabilityExerciseMonths: values.disability_exercise_months,
-      retirementExerciseMonths: values.retirement_exercise_months,
-      vestingTrigger: values.vesting_trigger,
-      vestingScheduleId: isCustomVestingSchedule ? null : values.vesting_schedule_id,
-      vestingCommencementDate: values.vesting_trigger === "scheduled" ? values.vesting_commencement_date : null,
-      totalVestingDurationMonths: isCustomVestingSchedule ? values.total_vesting_duration_months : null,
-      cliffDurationMonths: isCustomVestingSchedule ? values.cliff_duration_months : null,
-      vestingFrequencyMonths: isCustomVestingSchedule ? values.vesting_frequency_months : null,
-    });
-  };
+  const submit = form.handleSubmit(async (values: FormValues): Promise<void> => {
+    if (optionPool && optionPool.availableShares < values.numberOfShares)
+      return form.setError("numberOfShares", {
+        message: `Not enough shares available in the option pool "${optionPool.name}" to create a grant with this number of options.`,
+      });
+
+    if (values.vestingTrigger === "scheduled") {
+      if (!values.vestingScheduleId) return form.setError("vestingScheduleId", { message: "Must be present." });
+      if (!values.vestingCommencementDate)
+        return form.setError("vestingCommencementDate", { message: "Must be present." });
+
+      if (values.vestingScheduleId === "custom") {
+        if (!values.totalVestingDurationMonths || values.totalVestingDurationMonths <= 0)
+          return form.setError("totalVestingDurationMonths", { message: "Must be present and greater than 0." });
+        if (values.totalVestingDurationMonths > MAX_VESTING_DURATION_IN_MONTHS)
+          return form.setError("totalVestingDurationMonths", {
+            message: `Must not be more than ${MAX_VESTING_DURATION_IN_MONTHS} months (${MAX_VESTING_DURATION_IN_MONTHS / 12} years).`,
+          });
+        if (values.cliffDurationMonths === null || values.cliffDurationMonths < 0)
+          return form.setError("cliffDurationMonths", { message: "Must be present and greater than or equal to 0." });
+        if (values.cliffDurationMonths >= values.totalVestingDurationMonths)
+          return form.setError("cliffDurationMonths", { message: "Must be less than total vesting duration." });
+        if (!values.vestingFrequencyMonths)
+          return form.setError("vestingFrequencyMonths", { message: "Must be present." });
+        if (Number(values.vestingFrequencyMonths) > values.totalVestingDurationMonths)
+          return form.setError("vestingFrequencyMonths", { message: "Must be less than total vesting duration." });
+      }
+    }
+
+    await createEquityGrant.mutateAsync({ companyId: company.id, ...values });
+  });
 
   return (
     <MainLayout
@@ -420,22 +173,21 @@ export default function NewEquityGrant() {
       }
     >
       <Form {...form}>
-        <form onSubmit={form.handleSubmit((values) => {
-          void onSubmit(values);
-        })}>
+        <form onSubmit={(e) => void submit(e)}>
           <FormSection title="Grant details">
             <CardContent className="grid gap-4">
               <FormField
                 control={form.control}
-                name="contractor"
+                name="companyWorkerId"
                 render={({ field }) => (
                   <FormItem>
                     <FormLabel>Recipient</FormLabel>
                     <FormControl>
                       <ComboBox
-                        options={recipientOptions}
-                        value={[field.value]}
-                        onChange={(value) => field.onChange(value[0])}
+                        {...field}
+                        options={data.workers
+                          .sort((a, b) => a.user.name.localeCompare(b.user.name))
+                          .map((worker) => ({ label: worker.user.name, value: worker.id }))}
                         placeholder="Select recipient"
                       />
                     </FormControl>
@@ -446,15 +198,17 @@ export default function NewEquityGrant() {
 
               <FormField
                 control={form.control}
-                name="option_pool"
+                name="optionPoolId"
                 render={({ field }) => (
                   <FormItem>
                     <FormLabel>Option pool</FormLabel>
                     <FormControl>
                       <ComboBox
-                        options={optionPoolOptions}
-                        value={[field.value]}
-                        onChange={(value) => field.onChange(value[0])}
+                        {...field}
+                        options={data.optionPools.map((optionPool) => ({
+                          label: optionPool.name,
+                          value: optionPool.id,
+                        }))}
                         placeholder="Select option pool"
                       />
                     </FormControl>
@@ -470,17 +224,12 @@ export default function NewEquityGrant() {
 
               <FormField
                 control={form.control}
-                name="number_of_shares"
+                name="numberOfShares"
                 render={({ field }) => (
                   <FormItem>
                     <FormLabel>Number of options</FormLabel>
                     <FormControl>
-                      <Input
-                        type="number"
-                        placeholder="0"
-                        value={field.value || ""}
-                        onChange={(e) => field.onChange(e.target.value === "" ? null : Number(e.target.value))}
-                      />
+                      <NumberInput {...field} />
                     </FormControl>
                     <FormMessage />
                   </FormItem>
@@ -489,18 +238,17 @@ export default function NewEquityGrant() {
 
               <FormField
                 control={form.control}
-                name="issue_date_relationship"
+                name="issueDateRelationship"
                 render={({ field }) => (
                   <FormItem>
                     <FormLabel>Relationship to company</FormLabel>
                     <FormControl>
                       <ComboBox
+                        {...field}
                         options={Object.entries(relationshipDisplayNames).map(([key, value]) => ({
                           label: value,
                           value: key,
                         }))}
-                        value={field.value ? [field.value] : []}
-                        onChange={(value) => field.onChange(value[0])}
                         placeholder="Select relationship"
                       />
                     </FormControl>
@@ -511,18 +259,17 @@ export default function NewEquityGrant() {
 
               <FormField
                 control={form.control}
-                name="option_grant_type"
+                name="optionGrantType"
                 render={({ field }) => (
                   <FormItem>
                     <FormLabel>Grant type</FormLabel>
                     <FormControl>
                       <ComboBox
+                        {...field}
                         options={Object.entries(optionGrantTypeDisplayNames).map(([key, value]) => ({
                           label: value,
                           value: key,
                         }))}
-                        value={[field.value]}
-                        onChange={(value) => field.onChange(value[0])}
                         placeholder="Select grant type"
                       />
                     </FormControl>
@@ -533,18 +280,13 @@ export default function NewEquityGrant() {
 
               <FormField
                 control={form.control}
-                name="expires_at"
+                name="optionExpiryMonths"
                 render={({ field }) => (
                   <FormItem>
                     <FormLabel>Expiry</FormLabel>
                     <FormControl>
                       <div className="flex items-center">
-                        <Input
-                          type="number"
-                          placeholder="0"
-                          value={field.value || ""}
-                          onChange={(e) => field.onChange(e.target.value === "" ? null : Number(e.target.value))}
-                        />
+                        <NumberInput {...field} />
                         <span className="ml-2 text-gray-600">months</span>
                       </div>
                     </FormControl>
@@ -560,18 +302,17 @@ export default function NewEquityGrant() {
             <CardContent className="grid gap-4">
               <FormField
                 control={form.control}
-                name="vesting_trigger"
+                name="vestingTrigger"
                 render={({ field }) => (
                   <FormItem>
                     <FormLabel>Shares will vest</FormLabel>
                     <FormControl>
                       <ComboBox
+                        {...field}
                         options={Object.entries(vestingTriggerDisplayNames).map(([key, value]) => ({
                           label: value,
                           value: key,
                         }))}
-                        value={field.value ? [field.value] : []}
-                        onChange={(value) => field.onChange(value[0])}
                         placeholder="Select an option"
                       />
                     </FormControl>
@@ -580,19 +321,24 @@ export default function NewEquityGrant() {
                 )}
               />
 
-              {vestingTrigger === "scheduled" && (
+              {form.watch("vestingTrigger") === "scheduled" && (
                 <>
                   <FormField
                     control={form.control}
-                    name="vesting_schedule_id"
+                    name="vestingScheduleId"
                     render={({ field }) => (
                       <FormItem>
                         <FormLabel>Vesting schedule</FormLabel>
                         <FormControl>
                           <ComboBox
-                            options={vestingScheduleOptions}
-                            value={field.value ? [field.value] : []}
-                            onChange={(value) => field.onChange(value[0])}
+                            {...field}
+                            options={[
+                              ...data.defaultVestingSchedules.map((schedule) => ({
+                                label: schedule.name,
+                                value: schedule.id,
+                              })),
+                              { label: "Custom", value: "custom" },
+                            ]}
                             placeholder="Select a vesting schedule"
                           />
                         </FormControl>
@@ -603,7 +349,7 @@ export default function NewEquityGrant() {
 
                   <FormField
                     control={form.control}
-                    name="vesting_commencement_date"
+                    name="vestingCommencementDate"
                     render={({ field }) => (
                       <FormItem>
                         <FormLabel>Vesting commencement date</FormLabel>
@@ -615,24 +361,17 @@ export default function NewEquityGrant() {
                     )}
                   />
 
-                  {vestingScheduleId === "custom" && (
+                  {form.watch("vestingScheduleId") === "custom" && (
                     <>
                       <FormField
                         control={form.control}
-                        name="total_vesting_duration_months"
+                        name="totalVestingDurationMonths"
                         render={({ field }) => (
                           <FormItem>
                             <FormLabel>Total vesting duration</FormLabel>
                             <FormControl>
                               <div className="flex items-center">
-                                <Input
-                                  type="number"
-                                  placeholder="0"
-                                  value={field.value || ""}
-                                  onChange={(e) =>
-                                    field.onChange(e.target.value === "" ? null : Number(e.target.value))
-                                  }
-                                />
+                                <NumberInput {...field} />
                                 <span className="ml-2 text-gray-600">months</span>
                               </div>
                             </FormControl>
@@ -643,20 +382,13 @@ export default function NewEquityGrant() {
 
                       <FormField
                         control={form.control}
-                        name="cliff_duration_months"
+                        name="cliffDurationMonths"
                         render={({ field }) => (
                           <FormItem>
                             <FormLabel>Cliff period</FormLabel>
                             <FormControl>
                               <div className="flex items-center">
-                                <Input
-                                  type="number"
-                                  placeholder="0"
-                                  value={field.value || ""}
-                                  onChange={(e) =>
-                                    field.onChange(e.target.value === "" ? null : Number(e.target.value))
-                                  }
-                                />
+                                <NumberInput {...field} />
                                 <span className="ml-2 text-gray-600">months</span>
                               </div>
                             </FormControl>
@@ -667,15 +399,18 @@ export default function NewEquityGrant() {
 
                       <FormField
                         control={form.control}
-                        name="vesting_frequency_months"
+                        name="vestingFrequencyMonths"
                         render={({ field }) => (
                           <FormItem>
                             <FormLabel>Vesting frequency</FormLabel>
                             <FormControl>
                               <ComboBox
-                                options={vestingFrequencyOptions}
-                                value={field.value ? [field.value] : []}
-                                onChange={(value) => field.onChange(value[0])}
+                                {...field}
+                                options={[
+                                  { label: "Monthly", value: "1" },
+                                  { label: "Quarterly", value: "3" },
+                                  { label: "Annually", value: "12" },
+                                ]}
                                 placeholder="Select vesting frequency"
                               />
                             </FormControl>
@@ -694,18 +429,13 @@ export default function NewEquityGrant() {
             <CardContent className="grid gap-4">
               <FormField
                 control={form.control}
-                name="voluntary_termination_exercise_months"
+                name="voluntaryTerminationExerciseMonths"
                 render={({ field }) => (
                   <FormItem>
                     <FormLabel>Voluntary termination exercise period</FormLabel>
                     <FormControl>
                       <div className="flex items-center">
-                        <Input
-                          type="number"
-                          placeholder="0"
-                          value={field.value || ""}
-                          onChange={(e) => field.onChange(e.target.value === "" ? null : Number(e.target.value))}
-                        />
+                        <NumberInput {...field} />
                         <span className="ml-2 text-gray-600">months</span>
                       </div>
                     </FormControl>
@@ -716,18 +446,13 @@ export default function NewEquityGrant() {
 
               <FormField
                 control={form.control}
-                name="involuntary_termination_exercise_months"
+                name="involuntaryTerminationExerciseMonths"
                 render={({ field }) => (
                   <FormItem>
                     <FormLabel>Involuntary termination exercise period</FormLabel>
                     <FormControl>
                       <div className="flex items-center">
-                        <Input
-                          type="number"
-                          placeholder="0"
-                          value={field.value || ""}
-                          onChange={(e) => field.onChange(e.target.value === "" ? null : Number(e.target.value))}
-                        />
+                        <NumberInput {...field} />
                         <span className="ml-2 text-gray-600">months</span>
                       </div>
                     </FormControl>
@@ -738,18 +463,13 @@ export default function NewEquityGrant() {
 
               <FormField
                 control={form.control}
-                name="termination_with_cause_exercise_months"
+                name="terminationWithCauseExerciseMonths"
                 render={({ field }) => (
                   <FormItem>
                     <FormLabel>Termination with cause exercise period</FormLabel>
                     <FormControl>
                       <div className="flex items-center">
-                        <Input
-                          type="number"
-                          placeholder="0"
-                          value={field.value || ""}
-                          onChange={(e) => field.onChange(e.target.value === "" ? null : Number(e.target.value))}
-                        />
+                        <NumberInput {...field} />
                         <span className="ml-2 text-gray-600">months</span>
                       </div>
                     </FormControl>
@@ -760,18 +480,13 @@ export default function NewEquityGrant() {
 
               <FormField
                 control={form.control}
-                name="death_exercise_months"
+                name="deathExerciseMonths"
                 render={({ field }) => (
                   <FormItem>
                     <FormLabel>Death exercise period</FormLabel>
                     <FormControl>
                       <div className="flex items-center">
-                        <Input
-                          type="number"
-                          placeholder="0"
-                          value={field.value || ""}
-                          onChange={(e) => field.onChange(e.target.value === "" ? null : Number(e.target.value))}
-                        />
+                        <NumberInput {...field} />
                         <span className="ml-2 text-gray-600">months</span>
                       </div>
                     </FormControl>
@@ -782,18 +497,13 @@ export default function NewEquityGrant() {
 
               <FormField
                 control={form.control}
-                name="disability_exercise_months"
+                name="disabilityExerciseMonths"
                 render={({ field }) => (
                   <FormItem>
                     <FormLabel>Disability exercise period</FormLabel>
                     <FormControl>
                       <div className="flex items-center">
-                        <Input
-                          type="number"
-                          placeholder="0"
-                          value={field.value || ""}
-                          onChange={(e) => field.onChange(e.target.value === "" ? null : Number(e.target.value))}
-                        />
+                        <NumberInput {...field} />
                         <span className="ml-2 text-gray-600">months</span>
                       </div>
                     </FormControl>
@@ -804,18 +514,13 @@ export default function NewEquityGrant() {
 
               <FormField
                 control={form.control}
-                name="retirement_exercise_months"
+                name="retirementExerciseMonths"
                 render={({ field }) => (
                   <FormItem>
                     <FormLabel>Retirement exercise period</FormLabel>
                     <FormControl>
                       <div className="flex items-center">
-                        <Input
-                          type="number"
-                          placeholder="0"
-                          value={field.value || ""}
-                          onChange={(e) => field.onChange(e.target.value === "" ? null : Number(e.target.value))}
-                        />
+                        <NumberInput {...field} />
                         <span className="ml-2 text-gray-600">months</span>
                       </div>
                     </FormControl>
@@ -831,14 +536,12 @@ export default function NewEquityGrant() {
             <div className="grid gap-2">
               {form.formState.errors.root ? (
                 <div className="text-red text-center text-xs">
-                  {typeof form.formState.errors.root.message === 'string' 
-                    ? form.formState.errors.root.message 
-                    : "An error occurred"}
+                  {form.formState.errors.root.message ?? "An error occurred"}
                 </div>
               ) : null}
-              <Button type="submit" disabled={createEquityGrant.isLoading}>
-                {createEquityGrant.isLoading ? "Creating..." : "Create option grant"}
-              </Button>
+              <MutationStatusButton type="submit" mutation={createEquityGrant}>
+                Create option grant
+              </MutationStatusButton>
             </div>
           </div>
         </form>
---FILE---
@@ -1,7 +1,13 @@
 import * as React from "react";
 import { cn } from "@/utils";
 
-function Input({ className, type, ...props }: React.ComponentProps<"input">) {
+type InputProps = React.ComponentProps<"input">;
+function Input({
+  className,
+  type,
+  value,
+  ...props
+}: Omit<InputProps, "value"> & { value?: InputProps["value"] | null }) {
   return (
     <input
       type={type}
---FILE---
@@ -43,3 +43,15 @@ export enum BoardConsentStatus {
   LawyerApproved = "lawyer_approved",
   BoardApproved = "board_approved",
 }
+
+export const optionGrantTypes = ["iso", "nso"] as const;
+export const optionGrantVestingTriggers = ["scheduled", "invoice_paid"] as const;
+export const optionGrantIssueDateRelationships = [
+  "employee",
+  "consultant",
+  "investor",
+  "founder",
+  "officer",
+  "executive",
+  "board_member",
+] as const;
---FILE---
@@ -25,6 +25,9 @@ import {
   BusinessType,
   DocumentTemplateType,
   DocumentType,
+  optionGrantIssueDateRelationships,
+  optionGrantTypes,
+  optionGrantVestingTriggers,
   PayRateType,
   RoleApplicationStatus,
   TaxClassification,
@@ -41,17 +44,12 @@ export const equityGrantTransactionsTransactionType = pgEnum("equity_grant_trans
   "manual_adjustment",
   "end_of_period_forfeiture",
 ]);
-export const equityGrantsIssueDateRelationship = pgEnum("equity_grants_issue_date_relationship", [
-  "employee",
-  "consultant",
-  "investor",
-  "founder",
-  "officer",
-  "executive",
-  "board_member",
-]);
-export const equityGrantsOptionGrantType = pgEnum("equity_grants_option_grant_type", ["iso", "nso"]);
-export const equityGrantsVestingTrigger = pgEnum("equity_grants_vesting_trigger", ["scheduled", "invoice_paid"]);
+export const equityGrantsIssueDateRelationship = pgEnum(
+  "equity_grants_issue_date_relationship",
+  optionGrantIssueDateRelationships,
+);
+export const equityGrantsOptionGrantType = pgEnum("equity_grants_option_grant_type", optionGrantTypes);
+export const equityGrantsVestingTrigger = pgEnum("equity_grants_vesting_trigger", optionGrantVestingTriggers);
 export const expenseCardsProcessors = pgEnum("expense_cards_processors", ["stripe"]);
 export const integrationStatus = pgEnum("integration_status", ["initialized", "active", "out_of_sync", "deleted"]);
 export const taxDocumentsStatus = pgEnum("tax_documents_status", ["initialized", "submitted", "deleted"]);
---FILE---
@@ -18,7 +18,7 @@ import { createInsertSchema } from "drizzle-zod";
 import { omit, pick } from "lodash-es";
 import { z } from "zod";
 import { byExternalId, db } from "@/db";
-import { PayRateType } from "@/db/enums";
+import { optionGrantTypes, optionGrantVestingTriggers, PayRateType } from "@/db/enums";
 import {
   companyContractors,
   companyInvestors,
@@ -157,15 +157,15 @@ export const equityGrantsRouter = createRouter({
           companyWorkerId: z.string(),
           optionPoolId: z.string(),
           numberOfShares: z.number(),
-          optionGrantType: z.enum(["iso", "nso"]),
+          optionGrantType: z.enum(optionGrantTypes),
           optionExpiryMonths: z.number(),
           voluntaryTerminationExerciseMonths: z.number(),
           involuntaryTerminationExerciseMonths: z.number(),
           terminationWithCauseExerciseMonths: z.number(),
           deathExerciseMonths: z.number(),
           disabilityExerciseMonths: z.number(),
           retirementExerciseMonths: z.number(),
-          vestingTrigger: z.enum(["scheduled", "invoice_paid"]),
+          vestingTrigger: z.enum(optionGrantVestingTriggers),
           vestingScheduleId: z.string().nullable(),
           vestingCommencementDate: z.string().nullable(),
           totalVestingDurationMonths: z.number().nullable(),
---FILE---
@@ -31,11 +31,11 @@ const formSchema = z.object({
   optionGrantType: z.enum(optionGrantTypes),
   optionExpiryMonths: z.number().min(0),
   vestingTrigger: z.enum(optionGrantVestingTriggers),
-  vestingScheduleId: z.string().nullable(),
-  vestingCommencementDate: z.string().nullable(),
-  totalVestingDurationMonths: z.number().nullable(),
-  cliffDurationMonths: z.number().nullable(),
-  vestingFrequencyMonths: z.string().nullable(),
+  vestingScheduleId: z.string().nullish(),
+  vestingCommencementDate: z.string().nullish(),
+  totalVestingDurationMonths: z.number().nullish(),
+  cliffDurationMonths: z.number().nullish(),
+  vestingFrequencyMonths: z.string().nullish(),
   voluntaryTerminationExerciseMonths: z.number().min(0),
   involuntaryTerminationExerciseMonths: z.number().min(0),
   terminationWithCauseExerciseMonths: z.number().min(0),
@@ -68,6 +68,7 @@ export default function NewEquityGrant() {
       numberOfShares: 0,
       optionGrantType: "nso",
       vestingCommencementDate: today,
+      vestingTrigger: "invoice_paid",
     },
     context: {
       optionPools: data.optionPools,
@@ -149,7 +150,7 @@ export default function NewEquityGrant() {
           return form.setError("totalVestingDurationMonths", {
             message: `Must not be more than ${MAX_VESTING_DURATION_IN_MONTHS} months (${MAX_VESTING_DURATION_IN_MONTHS / 12} years).`,
           });
-        if (values.cliffDurationMonths === null || values.cliffDurationMonths < 0)
+        if (values.cliffDurationMonths == null || values.cliffDurationMonths < 0)
           return form.setError("cliffDurationMonths", { message: "Must be present and greater than or equal to 0." });
         if (values.cliffDurationMonths >= values.totalVestingDurationMonths)
           return form.setError("cliffDurationMonths", { message: "Must be less than total vesting duration." });
@@ -160,7 +161,15 @@ export default function NewEquityGrant() {
       }
     }
 
-    await createEquityGrant.mutateAsync({ companyId: company.id, ...values });
+    await createEquityGrant.mutateAsync({
+      companyId: company.id,
+      ...values,
+      totalVestingDurationMonths: values.totalVestingDurationMonths ?? null,
+      cliffDurationMonths: values.cliffDurationMonths ?? null,
+      vestingFrequencyMonths: values.vestingFrequencyMonths ?? null,
+      vestingCommencementDate: values.vestingCommencementDate ?? null,
+      vestingScheduleId: values.vestingScheduleId ?? null,
+    });
   });
 
   return (
@@ -172,8 +181,9 @@ export default function NewEquityGrant() {
         </Button>
       }
     >
+      {/*TODO use a <form> here after FormSection is cleaned up*/}
       <Form {...form}>
-        <form onSubmit={(e) => void submit(e)}>
+        <form onSubmit={(e) => void submit(e)} className="grid gap-6">
           <FormSection title="Grant details">
             <CardContent className="grid gap-4">
               <FormField
@@ -285,10 +295,7 @@ export default function NewEquityGrant() {
                   <FormItem>
                     <FormLabel>Expiry</FormLabel>
                     <FormControl>
-                      <div className="flex items-center">
-                        <NumberInput {...field} />
-                        <span className="ml-2 text-gray-600">months</span>
-                      </div>
+                      <NumberInput {...field} suffix="months" />
                     </FormControl>
                     <FormMessage />
                     <FormDescription>If not exercised, options will expire after this period.</FormDescription>
@@ -370,10 +377,7 @@ export default function NewEquityGrant() {
                           <FormItem>
                             <FormLabel>Total vesting duration</FormLabel>
                             <FormControl>
-                              <div className="flex items-center">
-                                <NumberInput {...field} />
-                                <span className="ml-2 text-gray-600">months</span>
-                              </div>
+                              <NumberInput {...field} suffix="months" />
                             </FormControl>
                             <FormMessage />
                           </FormItem>
@@ -387,10 +391,7 @@ export default function NewEquityGrant() {
                           <FormItem>
                             <FormLabel>Cliff period</FormLabel>
                             <FormControl>
-                              <div className="flex items-center">
-                                <NumberInput {...field} />
-                                <span className="ml-2 text-gray-600">months</span>
-                              </div>
+                              <NumberInput {...field} suffix="months" />
                             </FormControl>
                             <FormMessage />
                           </FormItem>
@@ -434,10 +435,7 @@ export default function NewEquityGrant() {
                   <FormItem>
                     <FormLabel>Voluntary termination exercise period</FormLabel>
                     <FormControl>
-                      <div className="flex items-center">
-                        <NumberInput {...field} />
-                        <span className="ml-2 text-gray-600">months</span>
-                      </div>
+                      <NumberInput {...field} suffix="months" />
                     </FormControl>
                     <FormMessage />
                   </FormItem>
@@ -451,10 +449,7 @@ export default function NewEquityGrant() {
                   <FormItem>
                     <FormLabel>Involuntary termination exercise period</FormLabel>
                     <FormControl>
-                      <div className="flex items-center">
-                        <NumberInput {...field} />
-                        <span className="ml-2 text-gray-600">months</span>
-                      </div>
+                      <NumberInput {...field} suffix="months" />
                     </FormControl>
                     <FormMessage />
                   </FormItem>
@@ -468,10 +463,7 @@ export default function NewEquityGrant() {
                   <FormItem>
                     <FormLabel>Termination with cause exercise period</FormLabel>
                     <FormControl>
-                      <div className="flex items-center">
-                        <NumberInput {...field} />
-                        <span className="ml-2 text-gray-600">months</span>
-                      </div>
+                      <NumberInput {...field} suffix="months" />
                     </FormControl>
                     <FormMessage />
                   </FormItem>
@@ -485,10 +477,7 @@ export default function NewEquityGrant() {
                   <FormItem>
                     <FormLabel>Death exercise period</FormLabel>
                     <FormControl>
-                      <div className="flex items-center">
-                        <NumberInput {...field} />
-                        <span className="ml-2 text-gray-600">months</span>
-                      </div>
+                      <NumberInput {...field} suffix="months" />
                     </FormControl>
                     <FormMessage />
                   </FormItem>
@@ -502,10 +491,7 @@ export default function NewEquityGrant() {
                   <FormItem>
                     <FormLabel>Disability exercise period</FormLabel>
                     <FormControl>
-                      <div className="flex items-center">
-                        <NumberInput {...field} />
-                        <span className="ml-2 text-gray-600">months</span>
-                      </div>
+                      <NumberInput {...field} suffix="months" />
                     </FormControl>
                     <FormMessage />
                   </FormItem>
@@ -519,10 +505,7 @@ export default function NewEquityGrant() {
                   <FormItem>
                     <FormLabel>Retirement exercise period</FormLabel>
                     <FormControl>
-                      <div className="flex items-center">
-                        <NumberInput {...field} />
-                        <span className="ml-2 text-gray-600">months</span>
-                      </div>
+                      <NumberInput {...field} suffix="months" />
                     </FormControl>
                     <FormMessage />
                   </FormItem>
---FILE---
@@ -17,7 +17,7 @@ const ComboBox = ({
   ...props
 }: { options: { value: string; label: string }[]; placeholder?: string; modal?: boolean } & (
   | { multiple: true; value: string[]; onChange: (value: string[]) => void }
-  | { multiple?: false; value: string | null; onChange: (value: string) => void }
+  | { multiple?: false; value: string | null | undefined; onChange: (value: string) => void }
 ) &
   Omit<React.ComponentProps<typeof Button>, "value" | "onChange">) => {
   const [open, setOpen] = React.useState(false);
@@ -65,7 +65,7 @@ const ComboBox = ({
                   <Check
                     className={cn(
                       "mr-2 h-4 w-4",
-                      multiple ? (value.includes(option.value) ? "opacity-100" : "opacity-0") : option.value === value,
+                      multiple ? value.includes(option.value) : option.value === value ? "opacity-100" : "opacity-0",
                     )}
                   />
                   {option.label}
---FILE---
@@ -6,7 +6,7 @@ const NumberInput = ({
   onChange,
   ...props
 }: {
-  value: number | null;
+  value: number | null | undefined;
   onChange: (value: number | null) => void;
 } & Omit<React.ComponentProps<typeof Input>, "value" | "onChange" | "inputMode">) => {
   const [input, setInput] = useState(value?.toString() ?? "");
---FILE---
@@ -9,6 +9,7 @@ import { equityAllocationsFactory } from "@test/factories/equityAllocations";
 import { equityGrantsFactory } from "@test/factories/equityGrants";
 import { optionPoolsFactory } from "@test/factories/optionPools";
 import { usersFactory } from "@test/factories/users";
+import { selectComboboxOption } from "@test/helpers";
 import { login } from "@test/helpers/auth";
 import { mockDocuseal } from "@test/helpers/docuseal";
 import { expect, test, withinModal } from "@test/index";
@@ -70,9 +71,9 @@ test.describe("New Contractor", () => {
     await page.reload();
     await expect(page.getByText("Create equity plan contract and board consent templates")).not.toBeVisible();
     await page.getByRole("link", { name: "New option grant" }).click();
-    await page.getByLabel("Recipient").selectOption(contractorUser.preferredName);
+    await selectComboboxOption(page, "Recipient", contractorUser.preferredName);
     await page.getByLabel("Number of options").fill("10");
-    await page.getByLabel("Relationship to company").selectOption("Consultant");
+    await selectComboboxOption(page, "Relationship to company", "Consultant");
     await page.getByRole("button", { name: "Create option grant" }).click();
 
     await expect(page.getByRole("table")).toHaveCount(2);
@@ -92,9 +93,9 @@ test.describe("New Contractor", () => {
     );
 
     await page.getByRole("link", { name: "New option grant" }).click();
-    await page.getByLabel("Recipient").selectOption(projectBasedUser.preferredName);
+    await selectComboboxOption(page, "Recipient", projectBasedUser.preferredName);
     await page.getByLabel("Number of options").fill("20");
-    await page.getByLabel("Relationship to company").selectOption("Consultant");
+    await selectComboboxOption(page, "Relationship to company", "Consultant");
     await page.getByRole("button", { name: "Create option grant" }).click();
 
     await expect(page.getByRole("table")).toHaveCount(2);
---FILE---
@@ -18,6 +18,7 @@ def attributes
         }
       ],
       TotalAmt: invoice.cash_amount_in_usd,
+      TxnDate: invoice.paid_at.present? ? invoice.paid_at.to_date.iso8601 : Date.current.iso8601,
       PayType: "Check",
       CheckPayment: {
         BankAccountRef: {
---FILE---
@@ -149,30 +149,68 @@
     let!(:invoice_integration_record) { create(:integration_record, integratable: invoice, integration:) }
     let(:payment) { create(:payment, invoice:) }
 
-    it "returns the serialized object" do
-      expect(payment.serialize(namespace: "Quickbooks")).to eq(
-        {
-          Line: [
-            {
-              Amount: 60.0,
-              LinkedTxn: [
-                TxnId: invoice_integration_record.integration_external_id,
-                TxnType: "Bill",
-              ],
-            }
-          ],
-          TotalAmt: 60.0,
-          PayType: "Check",
-          CheckPayment: {
-            BankAccountRef: {
-              value: integration.flexile_clearance_bank_account_id,
+    context "when invoice has no paid_at date" do
+      it "returns the serialized object with current date as TxnDate" do
+        expect(payment.serialize(namespace: "Quickbooks")).to eq(
+          {
+            Line: [
+              {
+                Amount: 60.0,
+                LinkedTxn: [
+                  TxnId: invoice_integration_record.integration_external_id,
+                  TxnType: "Bill",
+                ],
+              }
+            ],
+            TotalAmt: 60.0,
+            TxnDate: Date.current.iso8601,
+            PayType: "Check",
+            CheckPayment: {
+              BankAccountRef: {
+                value: integration.flexile_clearance_bank_account_id,
+              },
             },
-          },
-          VendorRef: {
-            value: contractor.integration_external_id,
-          },
-        }.to_json
-      )
+            VendorRef: {
+              value: contractor.integration_external_id,
+            },
+          }.to_json
+        )
+      end
+    end
+
+    context "when invoice has a paid_at date" do
+      let(:paid_date) { Date.new(2025, 1, 15) }
+
+      before do
+        invoice.update!(paid_at: paid_date)
+      end
+
+      it "returns the serialized object with invoice's paid_at date as TxnDate" do
+        expect(payment.serialize(namespace: "Quickbooks")).to eq(
+          {
+            Line: [
+              {
+                Amount: 60.0,
+                LinkedTxn: [
+                  TxnId: invoice_integration_record.integration_external_id,
+                  TxnType: "Bill",
+                ],
+              }
+            ],
+            TotalAmt: 60.0,
+            TxnDate: paid_date.iso8601,
+            PayType: "Check",
+            CheckPayment: {
+              BankAccountRef: {
+                value: integration.flexile_clearance_bank_account_id,
+              },
+            },
+            VendorRef: {
+              value: contractor.integration_external_id,
+            },
+          }.to_json
+        )
+      end
     end
   end
 end
---FILE---
@@ -11,6 +11,7 @@ function Input({
   return (
     <input
       type={type}
+      value={value ?? ""}
       data-slot="input"
       className={cn(
         "file:text-foreground placeholder:text-muted-foreground selection:bg-primary selection:text-primary-foreground dark:bg-input/30 border-input flex h-9 w-full min-w-0 rounded-md border bg-transparent px-3 py-1 text-base shadow-xs transition-[color,box-shadow] outline-none file:inline-flex file:h-7 file:border-0 file:bg-transparent file:text-sm file:font-medium disabled:pointer-events-none disabled:cursor-not-allowed disabled:opacity-50 md:text-sm",
---FILE---
@@ -71,7 +71,7 @@ test.describe("New Contractor", () => {
     await page.reload();
     await expect(page.getByText("Create equity plan contract and board consent templates")).not.toBeVisible();
     await page.getByRole("link", { name: "New option grant" }).click();
-    await selectComboboxOption(page, "Recipient", contractorUser.preferredName);
+    await selectComboboxOption(page, "Recipient", contractorUser.preferredName ?? "");
     await page.getByLabel("Number of options").fill("10");
     await selectComboboxOption(page, "Relationship to company", "Consultant");
     await page.getByRole("button", { name: "Create option grant" }).click();
@@ -93,7 +93,7 @@ test.describe("New Contractor", () => {
     );
 
     await page.getByRole("link", { name: "New option grant" }).click();
-    await selectComboboxOption(page, "Recipient", projectBasedUser.preferredName);
+    await selectComboboxOption(page, "Recipient", projectBasedUser.preferredName ?? "");
     await page.getByLabel("Number of options").fill("20");
     await selectComboboxOption(page, "Relationship to company", "Consultant");
     await page.getByRole("button", { name: "Create option grant" }).click();
---FILE---
@@ -181,7 +181,6 @@ export default function NewEquityGrant() {
         </Button>
       }
     >
-      {/*TODO use a <form> here after FormSection is cleaned up*/}
       <Form {...form}>
         <form onSubmit={(e) => void submit(e)} className="grid gap-6">
           <FormSection title="Grant details">

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR accurately describes migration from custom validation to Zod schema and Shadcn form components, with all validation rules preserved.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Description truthfully captures the refactoring: custom validation → Zod, custom components → Shadcn, useState → react-hook-form.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR description accurately describes the form migration refactoring without functional changes.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
