# PR Annotation: 3177565431

## 📊 PR Metadata

- **PR ID:** 3177565431
- **PR Number:** #1050
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/dcSpark/shinkai-local-ai-agents/pull/1050

## 📈 Code Change Statistics

- **Files Changed:** 10
  - Source files: 4
  - Test files: 0
  - Doc files: 0
  - Config files: 6
- **Lines:** +124 / -57 (total churn: 181)
- **File types:** .json:6|.tsx:2|.ts:2

---

## 📝 PR Title

```
Improve agent publish dialog defaults
```

## 📄 PR Description (Body)

```
## Summary
- auto-populate payment address from wallet
- default asset to USDC and remove asset input
- allow multiline description with Textarea

## Testing
- `npx prettier -w apps/shinkai-desktop/src/components/agent/publish-agent-dialog.tsx`
- `npx nx lint shinkai-desktop` *(fails: terminated)*/
- `npx nx test shinkai-desktop` *(fails: terminated)*/

------
https://chatgpt.com/codex/tasks/task_e_685cb577531083218e9c70b4389d5197
```

---

## 📁 Files Changed

apps/shinkai-desktop/src/components/agent/publish-agent-dialog.tsx|apps/shinkai-desktop/src/pages/network-agents.tsx|libs/shinkai-i18n/locales/en-US.json|libs/shinkai-i18n/locales/es-ES.json|libs/shinkai-i18n/locales/id-ID.json|libs/shinkai-i18n/locales/ja-JP.json|libs/shinkai-i18n/locales/tr-TR.json|libs/shinkai-i18n/locales/zh-CN.json|libs/shinkai-i18n/src/lib/default/index.ts|libs/shinkai-message-ts/src/api/tools/types.ts

---

## 🔧 Code Patches (Full Diffs)

@@ -7,6 +7,7 @@ import {
 import { useSetToolOffering } from '@shinkai_network/shinkai-node-state/v2/mutations/setToolOffering/useSetToolOffering';
 import { useGetTools } from '@shinkai_network/shinkai-node-state/v2/queries/getToolsList/useGetToolsList';
 import { useGetToolsWithOfferings } from '@shinkai_network/shinkai-node-state/v2/queries/getToolsWithOfferings/useGetToolsWithOfferings';
+import { useGetWalletList } from '@shinkai_network/shinkai-node-state/v2/queries/getWalletList/useGetWalletList';
 import {
   Dialog,
   DialogTrigger,
@@ -17,21 +18,25 @@ import {
   Button,
   SearchInput,
   Input,
+  Textarea,
 } from '@shinkai_network/shinkai-ui';
-import { useState, useMemo } from 'react';
+import { useState, useMemo, useEffect } from 'react';
 import { useAuth } from '../../store/auth';
 
 export default function PublishAgentDialog() {
   const [open, setOpen] = useState(false);
   const [search, setSearch] = useState('');
   const [selected, setSelected] = useState<ShinkaiToolHeader | null>(null);
   const [payTo, setPayTo] = useState('');
-  const [asset, setAsset] = useState('');
   const [amount, setAmount] = useState('');
   const [description, setDescription] = useState('');
 
   const auth = useAuth((s) => s.auth);
   const { t } = useTranslation();
+  const { data: walletInfo } = useGetWalletList({
+    nodeAddress: auth?.node_address ?? '',
+    token: auth?.api_v2_key ?? '',
+  });
   const { data: tools } = useGetTools({
     nodeAddress: auth?.node_address ?? '',
     token: auth?.api_v2_key ?? '',
@@ -56,17 +61,24 @@ export default function PublishAgentDialog() {
     [tools, search],
   );
 
+  const asset = 'USDC';
+
   const { mutateAsync: publish, isPending } = useSetToolOffering({
     onSuccess: () => {
       setOpen(false);
       setSelected(null);
       setPayTo('');
-      setAsset('');
       setAmount('');
       setDescription('');
     },
   });
 
+  useEffect(() => {
+    if (selected && walletInfo?.payment_wallet?.data?.address?.address_id) {
+      setPayTo(walletInfo.payment_wallet.data.address.address_id);
+    }
+  }, [selected, walletInfo]);
+
   const handlePublish = async () => {
     if (!selected) return;
     const usage: ToolUsageType = {
@@ -122,22 +134,20 @@ export default function PublishAgentDialog() {
               <Input
                 placeholder={t('agents.publishDialog.paymentAddress')}
                 value={payTo}
-                onChange={(e) => setPayTo(e.target.value)}
-              />
-              <Input
-                placeholder={t('agents.publishDialog.asset')}
-                value={asset}
-                onChange={(e) => setAsset(e.target.value)}
+                disabled
+                readOnly
               />
               <Input
                 placeholder={t('agents.publishDialog.amount')}
                 value={amount}
                 onChange={(e) => setAmount(e.target.value)}
               />
-              <Input
+              <Textarea
                 placeholder={t('agents.publishDialog.description')}
                 value={description}
                 onChange={(e) => setDescription(e.target.value)}
+                resize="vertical"
+                className="!min-h-[100px]"
               />
             </div>
             <DialogFooter className="mt-4 flex justify-end gap-2">
---FILE---
@@ -1,11 +1,11 @@
 import { useTranslation } from '@shinkai_network/shinkai-i18n';
+import { type Agent } from '@shinkai_network/shinkai-message-ts/api/agents/types';
 import {
-  type ShinkaiToolHeader,
   type ToolOffering,
   type ToolUsageType,
 } from '@shinkai_network/shinkai-message-ts/api/tools/types';
 import { useSetToolOffering } from '@shinkai_network/shinkai-node-state/v2/mutations/setToolOffering/useSetToolOffering';
-import { useGetTools } from '@shinkai_network/shinkai-node-state/v2/queries/getToolsList/useGetToolsList';
+import { useGetAgents } from '@shinkai_network/shinkai-node-state/v2/queries/getAgents/useGetAgents';
 import { useGetToolsWithOfferings } from '@shinkai_network/shinkai-node-state/v2/queries/getToolsWithOfferings/useGetToolsWithOfferings';
 import { useGetWalletList } from '@shinkai_network/shinkai-node-state/v2/queries/getWalletList/useGetWalletList';
 import {
@@ -26,21 +26,22 @@ import { useAuth } from '../../store/auth';
 export default function PublishAgentDialog() {
   const [open, setOpen] = useState(false);
   const [search, setSearch] = useState('');
-  const [selected, setSelected] = useState<ShinkaiToolHeader | null>(null);
+  const [selected, setSelected] = useState<Agent | null>(null);
   const [payTo, setPayTo] = useState('');
   const [amount, setAmount] = useState('');
   const [description, setDescription] = useState('');
 
   const auth = useAuth((s) => s.auth);
   const { t } = useTranslation();
+
   const { data: walletInfo } = useGetWalletList({
     nodeAddress: auth?.node_address ?? '',
     token: auth?.api_v2_key ?? '',
   });
-  const { data: tools } = useGetTools({
+
+  const { data: agents } = useGetAgents({
     nodeAddress: auth?.node_address ?? '',
     token: auth?.api_v2_key ?? '',
-    category: 'default',
   });
 
   const { data: offerings } = useGetToolsWithOfferings({
@@ -55,10 +56,10 @@ export default function PublishAgentDialog() {
 
   const filtered = useMemo(
     () =>
-      (tools ?? []).filter((t) =>
-        t.name.toLowerCase().includes(search.toLowerCase()),
+      (agents ?? []).filter((agent) =>
+        agent.name.toLowerCase().includes(search.toLowerCase()),
       ),
-    [tools, search],
+    [agents, search],
   );
 
   const asset = 'USDC';
@@ -102,9 +103,10 @@ export default function PublishAgentDialog() {
       Downloadable: { Payment: [] },
     };
 
+    if (!selected.tools.length) return;
     const offering: ToolOffering = {
       meta_description: description,
-      tool_key: selected.tool_router_key,
+      tool_key: selected.tools[0],
       usage_type: usage,
     };
 
@@ -171,23 +173,23 @@ export default function PublishAgentDialog() {
               classNames={{ input: 'bg-transparent' }}
             />
             <div className="mt-4 max-h-[50vh] space-y-2 overflow-y-auto">
-              {filtered?.map((tool) => (
+              {filtered?.map((agent) => (
                 <div
-                  key={tool.tool_router_key}
+                  key={agent.agent_id}
                   className="hover:bg-official-gray-800 flex items-center justify-between gap-2 rounded p-2"
                 >
                   <div>
-                    <p className="text-sm font-medium">{tool.name}</p>
+                    <p className="text-sm font-medium">{agent.name}</p>
                     <p className="text-official-gray-400 line-clamp-1 text-xs">
-                      {tool.description}
+                      {agent.ui_description}
                     </p>
                   </div>
-                  {publishedKeys.has(tool.tool_router_key) ? (
+                  {publishedKeys.has(agent.tools[0]) ? (
                     <Button size="sm" variant="secondary" disabled>
                       {t('agents.publishDialog.published')}
                     </Button>
                   ) : (
-                    <Button size="sm" onClick={() => setSelected(tool)}>
+                    <Button size="sm" onClick={() => setSelected(agent)}>
                       {t('agents.publishDialog.publish')}
                     </Button>
                   )}
---FILE---
@@ -371,6 +371,7 @@ const DiscoverNetworkAgents = ({
 };
 
 const PublishedAgents = () => {
+  const { t } = useTranslation();
   const auth = useAuth((state) => state.auth);
   const { data } = useGetToolsWithOfferings({
     nodeAddress: auth?.node_address ?? '',
@@ -402,6 +403,17 @@ const PublishedAgents = () => {
     });
   }, [data]);
 
+  if (publishedAgents.length === 0) {
+    return (
+      <div className="flex flex-col items-center gap-3 pt-20">
+        <p className="text-center text-base font-medium">
+          {t('networkAgentsPage.noPublishedAgents')}
+        </p>
+        <PublishAgentDialog />
+      </div>
+    );
+  }
+
   return (
     <div className="grid grid-cols-1 gap-6 md:grid-cols-2">
       {publishedAgents.map((agent) => (
---FILE---
@@ -1039,7 +1039,8 @@
     "processingPayment": "Processing Payment",
     "pleaseWait": "Please wait while we process your transaction...",
     "paymentSuccessful": "Payment Successful!",
-    "paymentSuccessfulDescription": "Your payment went through successfully. The tool is now executing..."
+    "paymentSuccessfulDescription": "Your payment went through successfully. The tool is now executing...",
+    "noPublishedAgents": "You haven't shared any agents yet. Publish your agent pressing here."
   },
   "mcpPage": {
     "exposeToolsTab": "Expose Tools",
---FILE---
@@ -619,6 +619,7 @@
     "paymentRecipient": "Destinatario del Pago",
     "paymentSuccessful": "¡Pago Exitoso!",
     "paymentSuccessfulDescription": "Tu pago se realizó con éxito. La herramienta se está ejecutando ahora...",
+    "noPublishedAgents": "Aún no has compartido ningún agente. Publica tu agente presionando aquí.",
     "pleaseWait": "Por favor, espera mientras procesamos tu transacción...",
     "processingPayment": "Procesando Pago",
     "publishedTab": "Agentes Publicados",
---FILE---
@@ -619,6 +619,7 @@
     "paymentRecipient": "Penerima Pembayaran",
     "paymentSuccessful": "Pembayaran Berhasil!",
     "paymentSuccessfulDescription": "Pembayaran Anda berhasil. Alat sekarang sedang dijalankan...",
+    "noPublishedAgents": "Anda belum membagikan agen apa pun. Publikasikan agen Anda dengan menekan di sini.",
     "pleaseWait": "Silakan tunggu sementara kami memproses transaksi Anda...",
     "processingPayment": "Memproses Pembayaran",
     "publishedTab": "Agen yang Diterbitkan",
---FILE---
@@ -619,6 +619,7 @@
     "paymentRecipient": "支払い受取人",
     "paymentSuccessful": "支払い成功！",
     "paymentSuccessfulDescription": "支払いが正常に完了しました。ツールが実行中です... ",
+    "noPublishedAgents": "まだエージェントを共有していません。ここを押してあなたのエージェントを公開しましょう。",
     "pleaseWait": "取引を処理していますのでお待ちください...",
     "processingPayment": "支払い処理中",
     "publishedTab": "公開されたエージェント",
---FILE---
@@ -619,6 +619,7 @@
     "paymentRecipient": "Ödeme Alıcısı",
     "paymentSuccessful": "Ödeme Başarılı!",
     "paymentSuccessfulDescription": "Ödemeniz başarıyla gerçekleşti. Araç şimdi çalışıyor...",
+    "noPublishedAgents": "Henüz hiç ajan paylaşmadınız. Buraya basarak ajanınızı yayınlayın.",
     "pleaseWait": "İşleminizi gerçekleştirirken lütfen bekleyin...",
     "processingPayment": "Ödeme İşleniyor",
     "publishedTab": "Yayınlanan Ajanlar",
---FILE---
@@ -619,6 +619,7 @@
     "paymentRecipient": "付款接收人",
     "paymentSuccessful": "付款成功！",
     "paymentSuccessfulDescription": "您的付款已成功完成。工具正在执行...",
+    "noPublishedAgents": "你还没有分享任何代理。点击此处发布你的代理。",
     "pleaseWait": "请稍等，我们正在处理您的交易...",
     "processingPayment": "正在处理付款",
     "publishedTab": "已发布代理",
---FILE---
@@ -1174,6 +1174,8 @@ export default {
     paymentSuccessful: 'Payment Successful!',
     paymentSuccessfulDescription:
       'Your payment went through successfully. The tool is now executing...',
+    noPublishedAgents:
+      "You haven't shared any agents yet. Publish your agent pressing here.",
   },
   mcpPage: {
     exposeToolsTab: 'Expose Tools',
---FILE---
@@ -112,6 +112,12 @@ export default function PublishAgentDialog() {
 
     await publish({
       nodeAddress: auth?.node_address ?? '',
+              <p className="text-official-gray-400 text-sm">
+                {t('agents.publishDialog.amountHelper')}
+              </p>
+              <p className="text-official-gray-400 text-sm">
+                {t('agents.publishDialog.descriptionHelper')}
+              </p>
       token: auth?.api_v2_key ?? '',
       offering,
     });
---FILE---
@@ -970,6 +970,8 @@
       "asset": "Asset",
       "amount": "Amount",
       "description": "Description",
+      "amountHelper": "Value in USDC",
+      "descriptionHelper": "Shown to other users when searching for this agent.",
       "selectAgent": "Select Agent",
       "searchAgents": "Search agents",
       "publish": "Publish",
---FILE---
@@ -80,6 +80,8 @@
       "amount": "Cantidad",
       "asset": "Activo",
       "description": "Descripción",
+      "amountHelper": "Valor en USDC",
+      "descriptionHelper": "Este texto se mostrará a otros usuarios cuando busquen este agente.",
       "open": "Publicar Agente",
       "paymentAddress": "Dirección de Pago",
       "publish": "Publicar",
---FILE---
@@ -80,6 +80,8 @@
       "amount": "Jumlah",
       "asset": "Aset",
       "description": "Deskripsi",
+      "amountHelper": "Nilai dalam USDC",
+      "descriptionHelper": "Teks ini akan ditampilkan kepada pengguna lain saat mereka mencari agen ini.",
       "open": "Terbitkan Agen",
       "paymentAddress": "Alamat Pembayaran",
       "publish": "Terbitkan",
---FILE---
@@ -80,6 +80,8 @@
       "amount": "金額",
       "asset": "資産",
       "description": "説明",
+      "amountHelper": "金額はUSDCです",
+      "descriptionHelper": "この説明は他のユーザーがこのエージェントを探す際に表示されます。",
       "open": "エージェントを公開",
       "paymentAddress": "支払いアドレス",
       "publish": "公開",
---FILE---
@@ -80,6 +80,8 @@
       "amount": "Miktar",
       "asset": "Varlık",
       "description": "Açıklama",
+      "amountHelper": "Değer USDC cinsindendir",
+      "descriptionHelper": "Diğer kullanıcılar bu ajanı aradığında bu açıklama gösterilecektir.",
       "open": "Ajanı Yayınla",
       "paymentAddress": "Ödeme Adresi",
       "publish": "Yayınla",
---FILE---
@@ -80,6 +80,8 @@
       "amount": "金额",
       "asset": "资产",
       "description": "描述",
+      "amountHelper": "金额以 USDC 为单位",
+      "descriptionHelper": "当其他用户搜索该代理时会显示此说明。",
       "open": "发布代理",
       "paymentAddress": "支付地址",
       "publish": "发布",
---FILE---
@@ -65,8 +65,8 @@ export default function PublishAgentDialog() {
   const asset = 'USDC';
 
   const { mutateAsync: publish, isPending } = useSetToolOffering({
-    onSuccess: () => {
-      setOpen(false);
+            extra: { name: asset, version: '2' },
+      Downloadable: 'Free',
       setSelected(null);
       setPayTo('');
       setAmount('');
---FILE---
@@ -74,7 +74,6 @@ export default function PublishAgentDialog() {
     },
   });
 
-  useEffect(() => {
     if (selected && walletInfo?.payment_wallet?.data?.address?.address_id) {
       setPayTo(walletInfo.payment_wallet.data.address.address_id);
     }
---FILE---
@@ -277,7 +277,7 @@ export type ToolPrice =
 
 export type ToolUsageType = {
   PerUse: ToolPrice;
-  Downloadable: ToolPrice;
+  // Downloadable: ToolPrice; // TODO: add this back in when backend is ready
 };
 export type PaymentTool = {
   toolKey: string;
---FILE---
@@ -65,15 +65,16 @@ export default function PublishAgentDialog() {
   const asset = 'USDC';
 
   const { mutateAsync: publish, isPending } = useSetToolOffering({
-            extra: { name: asset, version: '2' },
-      Downloadable: 'Free',
+    onSuccess: () => {
       setSelected(null);
       setPayTo('');
       setAmount('');
       setDescription('');
+      setOpen(false);
     },
   });
 
+  useEffect(() => {
     if (selected && walletInfo?.payment_wallet?.data?.address?.address_id) {
       setPayTo(walletInfo.payment_wallet.data.address.address_id);
     }
@@ -99,7 +100,6 @@ export default function PublishAgentDialog() {
           },
         ],
       },
-      Downloadable: { Payment: [] },
     };
 
     if (!selected.tools.length) return;
@@ -111,12 +111,6 @@ export default function PublishAgentDialog() {
 
     await publish({
       nodeAddress: auth?.node_address ?? '',
-              <p className="text-official-gray-400 text-sm">
-                {t('agents.publishDialog.amountHelper')}
-              </p>
-              <p className="text-official-gray-400 text-sm">
-                {t('agents.publishDialog.descriptionHelper')}
-              </p>
       token: auth?.api_v2_key ?? '',
       offering,
     });
---FILE---
@@ -74,6 +74,12 @@ export default function PublishAgentDialog() {
     },
   });
 
+  const formatUSDCAmount = (rawAmount: string): string => {
+    if (!rawAmount || isNaN(Number(rawAmount))) return '0.000000';
+    const usdcAmount = Number(rawAmount) / 1000000;
+    return usdcAmount.toFixed(6);
+  };
+
   useEffect(() => {
     if (selected && walletInfo?.payment_wallet?.data?.address?.address_id) {
       setPayTo(walletInfo.payment_wallet.data.address.address_id);
@@ -132,24 +138,42 @@ export default function PublishAgentDialog() {
               </DialogTitle>
             </DialogHeader>
             <div className="mt-4 space-y-2">
-              <Input
-                placeholder={t('agents.publishDialog.paymentAddress')}
-                value={payTo}
-                disabled
-                readOnly
-              />
-              <Input
-                placeholder={t('agents.publishDialog.amount')}
-                value={amount}
-                onChange={(e) => setAmount(e.target.value)}
-              />
-              <Textarea
-                placeholder={t('agents.publishDialog.description')}
-                value={description}
-                onChange={(e) => setDescription(e.target.value)}
-                resize="vertical"
-                className="!min-h-[100px]"
-              />
+              <div>
+                <label className="text-sm font-medium text-white mb-1 block">
+                  Payment Address
+                </label>
+                <Input
+                  placeholder={t('agents.publishDialog.paymentAddress')}
+                  value={payTo}
+                  disabled
+                  readOnly
+                />
+              </div>
+              <div>
+                <label className="text-sm font-medium text-white mb-1 block">
+                  Amount (USDC units per use)
+                </label>
+                <Input
+                  placeholder={t('agents.publishDialog.amount')}
+                  value={amount}
+                  onChange={(e) => setAmount(e.target.value)}
+                />
+                <p className="text-xs text-gray-100 mt-1">
+                  = {formatUSDCAmount(amount)} USDC
+                </p>
+              </div>
+              <div>
+                <label className="text-sm font-medium text-white mb-1 block">
+                  Agent description that will be shown to users
+                </label>
+                <Textarea
+                  placeholder={t('agents.publishDialog.description')}
+                  value={description}
+                  onChange={(e) => setDescription(e.target.value)}
+                  resize="vertical"
+                  className="!min-h-[100px]"
+                />
+              </div>
             </div>
             <DialogFooter className="mt-4 flex justify-end gap-2">
               <Button variant="secondary" onClick={() => setSelected(null)}>

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** The main UX defaults in the description are implemented but there is additional unmentioned scope like agent/tool model changes and pricing refactors.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The code clearly improves the publish dialog as advertised—auto-filling the wallet address, fixing the asset to USDC, and using a multiline description, with extra refinements that support this goal.

---

### Consensus (after discussion)

**Consensus Label:** partial

**Consensus Notes:** Title and summary capture the core UX changes but do not mention the broader refactor around agents, pricing types, and new helper UI text.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
