# PR Annotation: 3091924467

## 📊 PR Metadata

- **PR ID:** 3091924467
- **PR Number:** #13177
- **Agent:** OpenAI Codex
- **Task Type:** Chore
- **GitHub URL:** https://github.com/prebid/Prebid.js/pull/13177

## 📈 Code Change Statistics

- **Files Changed:** 2
  - Source files: 1
  - Test files: 1
  - Doc files: 0
  - Config files: 0
- **Lines:** +13 / -4 (total churn: 17)
- **File types:** .js:2

---

## 📝 PR Title

```
Prebid 10: deprecation warning on getallprebidwinningbids function
```

## 📄 PR Description (Body)

```
proposal 6 on https://github.com/prebid/Prebid.js/issues/12895
```

---

## 📁 Files Changed

src/prebid.js|test/spec/unit/pbjs_api_spec.js

---

## 🔧 Code Patches (Full Diffs)

@@ -922,10 +922,15 @@ pbjsInstance.getAllWinningBids = function () {
 };
 
 /**
- * Get all of the bids that have won their respective auctions.
- * @return {Array<AdapterBidResponse>} A list of bids that have won their respective auctions.
+ * Deprecated. Returns bids that have had targeting set but haven't been rendered yet.
+ * This method does not return all winning bids after auctions complete.
+ * Use `pbjs.getAllWinningBids()` for the complete list of winners.
+ * @deprecated
+ * @return {Array<AdapterBidResponse>} Bids that have had targeting set and not yet rendered.
  */
 pbjsInstance.getAllPrebidWinningBids = function () {
+  logWarn('pbjs.getAllPrebidWinningBids is deprecated and will be removed in a future release. ' +
+    'It returns bids that have had targeting set but not yet rendered. Use pbjs.getAllWinningBids instead.');
   return auctionManager.getBidsReceived()
     .filter(bid => bid.status === BID_STATUS.BID_TARGETING_SET);
 };
---FILE---
@@ -3889,15 +3889,18 @@ describe('Unit: Prebid Module', function () {
 
   describe('getAllPrebidWinningBids', function () {
     let auctionManagerStub;
+    let logWarnSpy;
     beforeEach(function () {
       auctionManagerStub = sinon.stub(auctionManager, 'getBidsReceived');
+      logWarnSpy = sandbox.spy(utils, 'logWarn');
     });
 
     afterEach(function () {
       auctionManagerStub.restore();
+      logWarnSpy.restore();
     });
 
-    it('should return prebid auction winning bids', function () {
+    it('should warn about deprecation and return bids with targeting set', function () {
       let bidsReceived = [
         createBidReceived({bidder: 'appnexus', cpm: 7, auctionId: 1, responseTimestamp: 100, adUnitCode: 'code-0', adId: 'adid-1', status: 'targetingSet', requestId: 'reqid-1'}),
         createBidReceived({bidder: 'rubicon', cpm: 6, auctionId: 1, responseTimestamp: 101, adUnitCode: 'code-1', adId: 'adid-2', requestId: 'reqid-2'}),
@@ -3907,8 +3910,9 @@ describe('Unit: Prebid Module', function () {
       auctionManagerStub.returns(bidsReceived)
       let bids = $$PREBID_GLOBAL$$.getAllPrebidWinningBids();
 
-      expect(bids.length).to.equal(1); sandbox
+      expect(bids.length).to.equal(1);
       expect(bids[0].adId).to.equal('adid-1');
+      sinon.assert.calledOnce(logWarnSpy);
     });
   });
 

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** medium

**Notes (brief reason):** The PR title accurately describes adding a deprecation warning, which matches the code changes, but the description only references a proposal without explaining what was implemented.

---

### Annotator 2

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** The code correctly implements the deprecation warning as stated in the title, but the PR description lacks any explanation of the changes, only referencing an external issue.

---

### Consensus (after discussion)

**Consensus Label:** partial

**Consensus Notes:** Both annotators agree the implementation matches the title but the description is insufficient, making it only partially aligned.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
