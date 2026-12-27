# PR Annotation: 2791079062

## 📊 PR Metadata

- **PR ID:** 2791079062
- **PR Number:** #552
- **Agent:** Devin
- **Task Type:** Feature
- **GitHub URL:** https://github.com/reservoirprotocol/marketplace-v2/pull/552

## 📈 Code Change Statistics

- **Files Changed:** 7
  - Source files: 5
  - Test files: 0
  - Doc files: 0
  - Config files: 2
- **Lines:** +63 / -10 (total churn: 73)
- **File types:** .ts:3|.svg:2|.json:1|.lock:1

---

## 📝 PR Title

```
feat: add Ink chain configuration
```

## 📄 PR Description (Body)

```
feat: add Ink chain configuration

- Add Ink chain configuration (Chain ID: 57073)
- Configure ETH and WETH payment tokens
- Add chain icons for light and dark modes
- Upgrade reservoir-kit-ui to latest version

Link to Devin run: https://app.devin.ai/sessions/b9a0896e85bc462cab5e7afe518ba8ff

```

---

## 📁 Files Changed

public/icons/ink-icon-dark.svg|public/icons/ink-icon-light.svg|utils/chains.ts|utils/paymentTokens.ts|package.json|yarn.lock|utils/wrappedContracts.ts

---

## 🔧 Code Patches (Full Diffs)

@@ -0,0 +1,10 @@
+<svg width="24" height="25" viewBox="0 0 24 25" fill="none" xmlns="http://www.w3.org/2000/svg">
+<g clip-path="url(#clip0_5534_9756)">
+<path fill-rule="evenodd" clip-rule="evenodd" d="M24 12.5C24 5.87259 18.6274 0.5 12 0.5C5.37259 0.5 -2.89694e-07 5.87259 0 12.5C2.89694e-07 19.1274 5.37259 24.5 12 24.5C18.6274 24.5 24 19.1274 24 12.5ZM13.7127 21.481C13.7127 22.2951 13.0446 22.9568 12.0962 22.9758C12.0699 22.976 12.0436 22.9761 12.0173 22.9762H11.9827C6.20482 22.9669 1.52381 18.2801 1.52381 12.5C1.52381 6.71418 6.21415 2.02383 12 2.02383C12.0312 2.02383 12.0624 2.02396 12.0935 2.02424C13.1637 2.0433 13.7127 2.70499 13.7127 3.51901C13.7127 4.34751 12.9804 4.95714 12.2045 4.95714C11.4286 4.95716 11.3905 4.95716 10.6478 5.01666C9.90506 5.07618 9.13706 5.68582 9.13706 6.51186C9.13706 7.34281 9.81206 8.01195 10.6478 8.01195H17.2346C18.0679 8.01195 18.7429 8.68112 18.7429 9.50715C18.7429 10.3332 18.0679 11.0024 17.2346 11.0024H7.08914C6.25344 11.0024 5.57844 11.674 5.57844 12.5024C5.57844 13.3285 6.25344 13.9976 7.08914 13.9976H12.2045C13.0377 13.9976 13.7127 14.6668 13.7127 15.4953C13.7127 16.3213 13.0377 16.9905 12.2045 16.9905H10.6478C9.81206 16.9905 9.13706 17.6597 9.13706 18.4857C9.13706 19.3142 9.82886 19.9189 10.6478 19.9809C10.7123 19.9858 10.7713 19.9903 10.8257 19.9944C11.1139 20.0164 11.2714 20.0284 11.4291 20.035C11.619 20.0429 11.8092 20.0429 12.2286 20.0429C13.0618 20.0429 13.7127 20.655 13.7127 21.481Z" fill="#ECEDEE"/>
+</g>
+<defs>
+<clipPath id="clip0_5534_9756">
+<rect y="0.5" width="24" height="24" rx="4" fill="white"/>
+</clipPath>
+</defs>
+</svg>
---FILE---
@@ -0,0 +1,10 @@
+<svg width="24" height="25" viewBox="0 0 24 25" fill="none" xmlns="http://www.w3.org/2000/svg">
+<g clip-path="url(#clip0_5534_9752)">
+<path fill-rule="evenodd" clip-rule="evenodd" d="M24 12.5C24 5.87259 18.6274 0.5 12 0.5C5.37259 0.5 -2.89694e-07 5.87259 0 12.5C2.89694e-07 19.1274 5.37259 24.5 12 24.5C18.6274 24.5 24 19.1274 24 12.5ZM13.7127 21.481C13.7127 22.2951 13.0446 22.9568 12.0962 22.9758C12.0699 22.976 12.0436 22.9761 12.0173 22.9762H11.9827C6.20482 22.9669 1.52381 18.2801 1.52381 12.5C1.52381 6.71418 6.21415 2.02383 12 2.02383C12.0312 2.02383 12.0624 2.02396 12.0935 2.02424C13.1637 2.0433 13.7127 2.70499 13.7127 3.51901C13.7127 4.34751 12.9804 4.95714 12.2045 4.95714C11.4286 4.95716 11.3905 4.95716 10.6478 5.01666C9.90506 5.07618 9.13706 5.68582 9.13706 6.51186C9.13706 7.34281 9.81206 8.01195 10.6478 8.01195H17.2346C18.0679 8.01195 18.7429 8.68112 18.7429 9.50715C18.7429 10.3332 18.0679 11.0024 17.2346 11.0024H7.08914C6.25344 11.0024 5.57844 11.674 5.57844 12.5024C5.57844 13.3285 6.25344 13.9976 7.08914 13.9976H12.2045C13.0377 13.9976 13.7127 14.6668 13.7127 15.4953C13.7127 16.3213 13.0377 16.9905 12.2045 16.9905H10.6478C9.81206 16.9905 9.13706 17.6597 9.13706 18.4857C9.13706 19.3142 9.82886 19.9189 10.6478 19.9809C10.7123 19.9858 10.7713 19.9903 10.8257 19.9944C11.1139 20.0164 11.2714 20.0284 11.4291 20.035C11.619 20.0429 11.8092 20.0429 12.2286 20.0429C13.0618 20.0429 13.7127 20.655 13.7127 21.481Z" fill="#11181C"/>
+</g>
+<defs>
+<clipPath id="clip0_5534_9752">
+<rect y="0.5" width="24" height="24" rx="4" fill="white"/>
+</clipPath>
+</defs>
+</svg>
---FILE---
@@ -661,4 +661,17 @@ export default [
     oracleBidsEnabled: true,
     checkPollingInterval: reservoirChains.soneium.checkPollingInterval,
   },
+  {
+    ...customChains.ink,
+    name: 'Ink',
+    lightIconUrl: '/icons/ink-icon-light.svg',
+    darkIconUrl: '/icons/ink-icon-dark.svg',
+    reservoirBaseUrl: reservoirChains.ink.baseApiUrl,
+    proxyApi: '/api/reservoir/ink',
+    routePrefix: 'ink',
+    apiKey: process.env.RESERVOIR_API_KEY,
+    coingeckoId: 'ethereum',
+    oracleBidsEnabled: true,
+    checkPollingInterval: reservoirChains.ink.checkPollingInterval,
+  },
 ] as ReservoirChain[]
---FILE---
@@ -638,6 +638,24 @@ export const chainPaymentTokensMap = {
     },
   ],
 
+  // Ink
+  57073: [
+    {
+      chainId: 57073,
+      address: zeroAddress,
+      symbol: 'ETH',
+      name: 'ETH',
+      decimals: 18,
+    },
+    {
+      chainId: 57073,
+      address: '0x4200000000000000000000000000000000000006',
+      symbol: 'WETH',
+      name: 'WETH',
+      decimals: 18,
+    },
+  ],
+
   // xai
   660279: [
     {
---FILE---
@@ -29,7 +29,7 @@
     "@radix-ui/react-toggle-group": "^1.0.1",
     "@radix-ui/react-tooltip": "1.0.6",
     "@rainbow-me/rainbowkit": "2.1.2",
-    "@reservoir0x/reservoir-kit-ui": "^2.7.49",
+    "@reservoir0x/reservoir-kit-ui": "^2.7.52",
     "@sentry/nextjs": "^7.85.0",
     "@tanstack/react-query": "5.20.2",
     "@types/uuid": "^9.0.1",
---FILE---
@@ -1753,10 +1753,10 @@
   dependencies:
     "@react-hookz/deep-equal" "^1.0.3"
 
-"@reservoir0x/reservoir-kit-ui@^2.7.49":
-  version "2.7.49"
-  resolved "https://registry.yarnpkg.com/@reservoir0x/reservoir-kit-ui/-/reservoir-kit-ui-2.7.49.tgz#06ce9d37a324e3e0e8e9ae346ea2ee68d1f1451f"
-  integrity sha512-N3hpJ9Rz07R2RxFi7x2wrRvV0FUm2/kTZDm6qdH2w4IcUzWUEl5g1zo4T+Na9XxKfhZs0e3gU4dcj7XtIB+j3g==
+"@reservoir0x/reservoir-kit-ui@^2.7.52":
+  version "2.7.52"
+  resolved "https://registry.yarnpkg.com/@reservoir0x/reservoir-kit-ui/-/reservoir-kit-ui-2.7.52.tgz#b2b3ee545ceb8a4f841d93b8f0a3fa95ae9ade1d"
+  integrity sha512-C7h4flZW492LrG/Rr+Jz8dewLYxv5JLnjiMtUQQhnRZWw78GC4mRnb6aSW4lysdgMgP6m/OQ+jPHutGVGkDXzA==
   dependencies:
     "@fortawesome/fontawesome-svg-core" "^6.1.1"
     "@fortawesome/free-solid-svg-icons" "^6.1.1"
@@ -1772,18 +1772,18 @@
     "@radix-ui/react-toggle-group" "1.0.4"
     "@radix-ui/react-tooltip" "1.0.6"
     "@react-hookz/web" "^19.2.0"
-    "@reservoir0x/reservoir-sdk" "2.4.39"
+    "@reservoir0x/reservoir-sdk" "2.4.41"
     "@stitches/react" "1.3.1-1"
     dayjs "^1.11.4"
     flatpickr "^4.6.13"
     framer-motion "^6.4.2"
     react-flatpickr "^3.10.13"
     swr "2.0.1"
 
-"@reservoir0x/reservoir-sdk@2.4.39":
-  version "2.4.39"
-  resolved "https://registry.yarnpkg.com/@reservoir0x/reservoir-sdk/-/reservoir-sdk-2.4.39.tgz#0f4a2c188d0cf710ccfe4d700ce4ff917da044ef"
-  integrity sha512-QjOKprMX36NsSgtyMBLjBn6x47I254AcZKFmPdTlpqCPRLvmEUDK9+JRVmvMI16c6QQw4YjNSP29F/chcUBj8g==
+"@reservoir0x/reservoir-sdk@2.4.41":
+  version "2.4.41"
+  resolved "https://registry.yarnpkg.com/@reservoir0x/reservoir-sdk/-/reservoir-sdk-2.4.41.tgz#c254b444e7ba5fcb56add54074c08fc4a5bbe7ce"
+  integrity sha512-mi+hovjT9rnILkgm2p9wYqRkqMIf+cmvuDk1Fq+Qrymf7XF6816iQLUiKSjaxsgSxUa87d79w8x0s0fGwxRyZQ==
   dependencies:
     axios "^1.6.7"
 
---FILE---
@@ -671,6 +671,7 @@ export default [
     routePrefix: 'ink',
     apiKey: process.env.RESERVOIR_API_KEY,
     coingeckoId: 'ethereum',
+    wrappedContract: '0x4200000000000000000000000000000000000006',
     oracleBidsEnabled: true,
     checkPollingInterval: reservoirChains.ink.checkPollingInterval,
   },
---FILE---
@@ -34,6 +34,7 @@ const wrappedContracts: Record<number, string> = {
   543210: '0xac98b49576b1c892ba6bfae08fe1bb0d80cf599c', // zero
   2187: '0xfa3ed70386b9255fC04aA008A8ad1B0CDa816Fac', // game7
   1868: '0x4200000000000000000000000000000000000006', // soneium
+  57073: '0x4200000000000000000000000000000000000006', // ink
 }
 
 export default wrappedContracts

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The PR message accurately describes all implemented changes: Ink chain configuration with correct Chain ID, ETH and WETH payment tokens, chain icons for both themes, and reservoir-kit-ui upgrade are all present in the code.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** All claimed changes match the code: chain configuration added to chains.ts, payment tokens configured in paymentTokens.ts, icon files added, and package upgrade reflected in both package.json and yarn.lock.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR is aligned. The description lists four specific changes and all four are implemented in the code with correct details. The additional wrapped contract configuration is a minor related enhancement that doesn't contradict the description.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
