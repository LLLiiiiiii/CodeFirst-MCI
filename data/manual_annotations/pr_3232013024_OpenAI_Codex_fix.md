# PR Annotation: 3232013024

## 📊 PR Metadata

- **PR ID:** 3232013024
- **PR Number:** #13602
- **Agent:** OpenAI Codex
- **Task Type:** Bug Fix
- **GitHub URL:** https://github.com/prebid/Prebid.js/pull/13602

## 📈 Code Change Statistics

- **Files Changed:** 1
  - Source files: 1
  - Test files: 0
  - Doc files: 0
  - Config files: 0
- **Lines:** +1 / -1 (total churn: 2)
- **File types:** .js:1

---

## 📝 PR Title

```
Yieldlab Bid Adapter: ensure netRevenue default
```

## 📄 PR Description (Body)

```
> <!--



Thank you for your pull request! 



Please title your pull request like this: 'Module: Change', eg 'Fraggles Bid Adapter: support fragglerock'



Please make sure this PR is scoped to one change or you may be asked to resubmit. 

 

Please make sure any added or changed code includes tests with greater than 80% code coverage. 



See https://github.com/prebid/Prebid.js/blob/master/CONTRIBUTING.md#testing-prebidjs for documentation on testing Prebid.js.



For any user facing change, submit a link to a PR on the docs repo at https://github.com/prebid/prebid.github.io/

-->



## Type of change

<!-- Remove items that don't apply and/or select an item by changing [ ] to [x] -->

- [ ] Bugfix

- [ ] Feature

- [ ] New bidder adapter  <!--  IMPORTANT: also submit your bidder parameter documentation as noted in https://docs.prebid.org/dev-docs/bidder-adaptor.html#submitting-your-adapter -->

- [ ] Updated bidder adapter  <!--  IMPORTANT: (1) consider whether you need to upgrade your bidder parameter documentation in https://github.com/prebid/prebid.github.io/tree/master/dev-docs/bidders and (2) if you have a Prebid Server adapter, please consider whether that should be updated as well. --> 

- [ ] Code style update (formatting, local variables)

- [ ] Refactoring (no functional changes, no api changes)

- [ ] Build related changes

- [ ] CI related changes



- [ ] Does this change affect user-facing APIs or examples documented on http://prebid.org?

- [ ] Other



## Description of change

<!-- Describe the change proposed in this pull request -->



<!-- For new bidder adapters, please provide the following

- contact email of the adapter’s maintainer

- test parameters for validating bids:

```

{

  bidder: '<bidder name>',

  params: {

    // ...

  }

}

```



Be sure to test the integration with your adserver using the [Hello World](https://github.com/prebid/Prebid.js/blob/master/integrationExamples/gpt/hello_world.html) sample page. -->





## Other information

<!-- References to related PR or issue #s, @mentions of the person or team responsible for reviewing changes, etc. -->


```

---

## 📁 Files Changed

modules/yieldlabBidAdapter.js

---

## 🔧 Code Patches (Full Diffs)

@@ -195,7 +195,7 @@ export const spec = {
           creativeId: '' + matchedBid.id,
           dealId: (matchedBid['c.dealid']) ? matchedBid['c.dealid'] : matchedBid.pid,
           currency: CURRENCY_CODE,
-          netRevenue: matchedBid.netRevenue,
+          netRevenue: matchedBid.netRevenue !== undefined ? matchedBid.netRevenue : false,
           ttl: BID_RESPONSE_TTL_SEC,
           referrer: '',
           ad: `<script src="${ENDPOINT}/d/${matchedBid.id}/${bidRequest.params.supplyId}/?ts=${timestamp}${extId}${gdprApplies}${gdprConsent}${pvId}${iabContent}"></script>`,

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** Title accurately describes ensuring netRevenue default, but description section is empty with no explanation of the bug or fix rationale.

---

### Annotator 2

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** Code change matches title's intent to ensure default, but missing description prevents understanding the bug context or why this fix was needed.

---

### Consensus (after discussion)

**Consensus Label:** partial

**Consensus Notes:** Both agree title aligns with code change, but empty description section limits alignment quality.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
