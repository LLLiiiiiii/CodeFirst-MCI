# PR Annotation: 2916677326

## 📊 PR Metadata

- **PR ID:** 2916677326
- **PR Number:** #11672
- **Agent:** Claude Code
- **Task Type:** Refactor
- **GitHub URL:** https://github.com/artsy/eigen/pull/11672

## 📈 Code Change Statistics

- **Files Changed:** 1
  - Source files: 1
  - Test files: 0
  - Doc files: 0
  - Config files: 0
- **Lines:** +142 / -146 (total churn: 288)
- **File types:** .tsx:1

---

## 📝 PR Title

```
refactor(BidButton): convert class component to functional component
```

## 📄 PR Description (Body)

```
### Description



Refactored BidButton from a class component to a functional component using modern React practices:

- Replace @track decorator with useTracking hook

- Convert class methods to functional component functions

- Use proper tracking patterns

- Simplified component structure



All tests passing, no functionality changes.



🤖 Generated with [Claude Code](https://claude.ai/code)

Co-Authored-By: Claude <noreply@anthropic.com>

Co-Authored-By: George <g.kartalis7@gmail.com>



### PR Checklist



- [x] I have tested my changes on **iOS** and **Android**.

- [x] I hid my changes behind a **[feature flag]**, or they don't need one.

- [x] I have included **screenshots** or **videos**, or I have not changed the UI.

- [x] I have added **tests**, or my changes don't require any.

- [x] I added an **[app state migration]**, or my changes do not require one.

- [x] I have documented any **follow-up work** that this PR will require, or it does not require any.

- [x] I have added a **changelog entry** below, or my changes do not require one.



### To the reviewers 👀



- [x] I would like **at least one** of the reviewers to **run** this PR on the simulator or device.



<details><summary>Changelog updates</summary>



### Changelog updates



<!-- 📝 Please fill out at least one of these sections. -->

<!-- ⓘ 'User-facing' changes will be published as release notes. -->

<!-- ⌫ Feel free to remove sections that don't apply. -->

<!-- • Write a markdown list or just a single paragraph, but stick to plain text. -->

<!-- 📖 eg. `Enable lotsByFollowedArtists` or `Fix phone input misalignment`. -->

<!-- 🤷‍♂️ Replace this entire block with the hashtag `#nochangelog` to avoid updating the changelog. -->

<!-- ⚠️ Prefix with `[NEEDS EXTERNAL QA]` if a change requires external QA -->



#### Cross-platform user-facing changes



-



#### iOS user-facing changes



-



#### Android user-facing changes



-



#### Dev changes



- refactor bid button component - @nickskalkin 



<!-- end_changelog_updates -->



</details>



Need help with something? Have a look at our [docs], or get in touch with us.



[app state migration]: ../blob/main/docs/adding_state_migrations.md

[feature flag]: ../blob/main/docs/developing_a_feature.md

[docs]: ../blob/main/docs/README.md


```

---

## 📁 Files Changed

src/app/Scenes/Artwork/Components/CommercialButtons/BidButton.tsx

---

## 🔧 Code Patches (Full Diffs)

@@ -9,7 +9,7 @@ import { bidderNeedsIdentityVerification } from "app/utils/auction/bidderNeedsId
 import { Schema } from "app/utils/track"
 import React from "react"
 import { createFragmentContainer, graphql, RelayProp } from "react-relay"
-import track from "react-tracking"
+import { useTracking } from "react-tracking"
 
 export const PREDICTION_URL = "https://live.artsy.net"
 
@@ -44,74 +44,84 @@ const IdentityVerificationRequiredMessage: React.FC<TextProps> = ({
   )
 }
 
-@track()
-export class BidButton extends React.Component<BidButtonProps> {
-  @track({
-    action_name: Schema.ActionNames.IdentityVerificationFAQ,
-    action_type: Schema.ActionTypes.Tap,
-  })
-  redirectToIdentityVerificationFAQ() {
+export const BidButton: React.FC<BidButtonProps> = (props) => {
+  const { artwork, me, auctionState, variant } = props
+  const { trackEvent } = useTracking()
+
+  const redirectToIdentityVerificationFAQ = () => {
+    trackEvent({
+      action_name: Schema.ActionNames.IdentityVerificationFAQ,
+      action_type: Schema.ActionTypes.Tap,
+    })
+
     navigate(`/identity-verification-faq`)
   }
 
-  @track({
-    action_name: Schema.ActionNames.RegisterToBid,
-    action_type: Schema.ActionTypes.Tap,
-  })
-  redirectToRegister() {
-    const { sale } = this.props.artwork
-    // @ts-expect-error STRICTNESS_MIGRATION --- 🚨 Unsafe legacy code 🚨 Please delete this and fix any type errors if you have time 🙏
-    navigate(`/auction-registration/${sale.slug}`)
+  const redirectToRegister = () => {
+    trackEvent({
+      action_name: Schema.ActionNames.RegisterToBid,
+      action_type: Schema.ActionTypes.Tap,
+    })
+
+    const { sale } = artwork
+
+    if (sale?.slug) {
+      navigate(`/auction-registration/${sale.slug}`)
+    }
   }
 
-  @track((props) => {
-    const { artwork } = props
-    return {
-      action_name: watchOnly(artwork.sale)
+  const redirectToLiveBidding = () => {
+    const isWatchOnly = watchOnly(artwork.sale)
+    const trackingData = {
+      action_name: isWatchOnly
         ? Schema.ActionNames.EnterLiveBidding
         : Schema.ActionNames.WatchLiveBidding,
       action_type: Schema.ActionTypes.Tap,
     }
-  })
-  redirectToLiveBidding() {
-    // @ts-expect-error STRICTNESS_MIGRATION --- 🚨 Unsafe legacy code 🚨 Please delete this and fix any type errors if you have time 🙏
-    const { slug } = this.props.artwork.sale
-    const liveUrl = `${PREDICTION_URL}/${slug}`
-    navigate(liveUrl)
+
+    trackEvent(trackingData)
+
+    const { sale } = artwork
+
+    if (sale?.slug) {
+      const liveUrl = `${PREDICTION_URL}/${sale.slug}`
+
+      navigate(liveUrl)
+    }
   }
 
-  @track((props): any => {
-    const { artwork } = props
+  const redirectToBid = (firstIncrement: number) => {
     const myLotStanding = getMyLotStanding(artwork)
     const hasBid = getHasBid(myLotStanding)
-    if (hasBid) {
-      return {
-        signal_lot_watcher_count: artwork.collectorSignals?.auction?.lotWatcherCount,
-        signal_bid_count: artwork.collectorSignals?.auction?.bidCount,
-        action_name: Schema.ActionNames.IncreaseMaxBid,
-        action_type: Schema.ActionTypes.Tap,
-      }
-    }
 
-    return {
-      signal_lot_watcher_count: artwork.collectorSignals?.auction?.lotWatcherCount,
-      signal_bid_count: artwork.collectorSignals?.auction?.bidCount,
-      action: ActionType.tappedBid,
-    }
-  })
-  redirectToBid(firstIncrement: number) {
-    const { slug, sale } = this.props.artwork
+    const trackingData = hasBid
+      ? {
+          signal_lot_watcher_count: artwork.collectorSignals?.auction?.lotWatcherCount,
+          signal_bid_count: artwork.collectorSignals?.auction?.bidCount,
+          action_name: Schema.ActionNames.IncreaseMaxBid,
+          action_type: Schema.ActionTypes.Tap,
+        }
+      : {
+          signal_lot_watcher_count: artwork.collectorSignals?.auction?.lotWatcherCount,
+          signal_bid_count: artwork.collectorSignals?.auction?.bidCount,
+          action: ActionType.tappedBid,
+        }
+
+    trackEvent(trackingData)
+
+    const { slug, sale } = artwork
     const bid = firstIncrement
 
-    // @ts-expect-error STRICTNESS_MIGRATION --- 🚨 Unsafe legacy code 🚨 Please delete this and fix any type errors if you have time 🙏
-    navigate(`/auction/${sale.slug}/bid/${slug}?bid=${bid}`)
+    if (sale?.slug) {
+      navigate(`/auction/${sale.slug}/bid/${slug}?bid=${bid}`)
+    }
   }
 
-  renderIsPreview(
+  const renderIsPreview = (
     // @ts-expect-error STRICTNESS_MIGRATION --- 🚨 Unsafe legacy code 🚨 Please delete this and fix any type errors if you have time 🙏
     registrationStatus: BidButton_artwork$data["sale"]["registrationStatus"],
     needsIdentityVerification: boolean
-  ) {
+  ) => {
     return (
       <>
         {!registrationStatus && (
@@ -121,39 +131,39 @@ export class BidButton extends React.Component<BidButtonProps> {
               block
               size="large"
               mt={1}
-              variant={this.props.variant}
-              onPress={() => this.redirectToRegister()}
+              variant={variant}
+              onPress={redirectToRegister}
               haptic
             >
               Register to bid
             </Button>
             {!!needsIdentityVerification && (
-              <IdentityVerificationRequiredMessage
-                onPress={() => this.redirectToIdentityVerificationFAQ()}
-              />
+              <IdentityVerificationRequiredMessage onPress={redirectToIdentityVerificationFAQ} />
             )}
           </>
         )}
+
         {!!registrationStatus && !registrationStatus.qualifiedForBidding && (
           <>
-            <Button width={100} block size="large" mt={1} variant={this.props.variant} disabled>
+            <Button width={100} block size="large" mt={1} variant={variant} disabled>
               Registration Pending
             </Button>
           </>
         )}
+
         {!!registrationStatus?.qualifiedForBidding && (
-          <Button width={100} block size="large" mt={1} variant={this.props.variant} disabled>
+          <Button width={100} block size="large" mt={1} variant={variant} disabled>
             Registration complete
           </Button>
         )}
       </>
     )
   }
 
-  renderIsLiveOpen() {
-    const { variant, artwork } = this.props
+  const renderIsLiveOpen = () => {
     const { sale } = artwork
     const isWatchOnly = watchOnly(sale)
+
     return (
       <>
         {!!isWatchOnly && (
@@ -165,116 +175,102 @@ export class BidButton extends React.Component<BidButtonProps> {
             )}
           </ThemeAwareClassTheme>
         )}
-        <Button
-          width={100}
-          block
-          size="large"
-          variant={variant}
-          onPress={() => this.redirectToLiveBidding()}
-        >
+
+        <Button width={100} block size="large" variant={variant} onPress={redirectToLiveBidding}>
           {isWatchOnly ? "Watch live bidding" : "Enter live bidding"}
         </Button>
       </>
     )
   }
 
-  render() {
-    const { artwork, auctionState, me, variant } = this.props
-    const { sale, saleArtwork } = artwork
-    // @ts-expect-error STRICTNESS_MIGRATION --- 🚨 Unsafe legacy code 🚨 Please delete this and fix any type errors if you have time 🙏
-    const { registrationStatus } = sale
+  const { sale, saleArtwork } = artwork
+  // @ts-expect-error STRICTNESS_MIGRATION --- 🚨 Unsafe legacy code 🚨 Please delete this and fix any type errors if you have time 🙏
+  const { registrationStatus } = sale
 
-    // TODO: Do we need a nil check against +sale+?
-    if (sale?.isClosed) {
-      return null
-    }
+  // TODO: Do we need a nil check against +sale+?
+  if (sale?.isClosed) {
+    return null
+  }
 
-    const qualifiedForBidding = registrationStatus?.qualifiedForBidding
-    const needsIdentityVerification = bidderNeedsIdentityVerification({
-      // @ts-expect-error STRICTNESS_MIGRATION --- 🚨 Unsafe legacy code 🚨 Please delete this and fix any type errors if you have time 🙏
-      sale,
-      // @ts-expect-error STRICTNESS_MIGRATION --- 🚨 Unsafe legacy code 🚨 Please delete this and fix any type errors if you have time 🙏
-      user: me,
-      bidder: registrationStatus,
-    })
+  const qualifiedForBidding = registrationStatus?.qualifiedForBidding
+  const needsIdentityVerification = bidderNeedsIdentityVerification({
+    // @ts-expect-error STRICTNESS_MIGRATION --- 🚨 Unsafe legacy code 🚨 Please delete this and fix any type errors if you have time 🙏
+    sale,
+    // @ts-expect-error STRICTNESS_MIGRATION --- 🚨 Unsafe legacy code 🚨 Please delete this and fix any type errors if you have time 🙏
+    user: me,
+    bidder: registrationStatus,
+  })
 
-    /**
-     * NOTE: This is making an incorrect assumption that there could only ever
-     *       be 1 live sale with this work. When we run into that case, there is
-     *       likely design work to be done too, so we can adjust this then.
-     */
-    const myLotStanding = getMyLotStanding(artwork)
-    const hasBid = getHasBid(myLotStanding)
+  /**
+   * NOTE: This is making an incorrect assumption that there could only ever
+   *       be 1 live sale with this work. When we run into that case, there is
+   *       likely design work to be done too, so we can adjust this then.
+   */
+  const myLotStanding = getMyLotStanding(artwork)
+  const hasBid = getHasBid(myLotStanding)
 
-    if (auctionState === AuctionTimerState.PREVIEW) {
-      return this.renderIsPreview(registrationStatus, needsIdentityVerification)
-    } else if (auctionState === AuctionTimerState.LIVE_INTEGRATION_ONGOING) {
-      return this.renderIsLiveOpen()
-    } else if (registrationStatus && !qualifiedForBidding) {
-      return (
-        <>
-          <Button width={100} block size="large" variant={variant} disabled>
-            Registration Pending
-          </Button>
-        </>
-      )
-      // @ts-expect-error STRICTNESS_MIGRATION --- 🚨 Unsafe legacy code 🚨 Please delete this and fix any type errors if you have time 🙏
-    } else if (sale.isRegistrationClosed && !qualifiedForBidding) {
-      return (
+  if (auctionState === AuctionTimerState.PREVIEW) {
+    return renderIsPreview(registrationStatus, needsIdentityVerification)
+  } else if (auctionState === AuctionTimerState.LIVE_INTEGRATION_ONGOING) {
+    return renderIsLiveOpen()
+  } else if (registrationStatus && !qualifiedForBidding) {
+    return (
+      <>
         <Button width={100} block size="large" variant={variant} disabled>
-          Registration closed
+          Registration Pending
         </Button>
-      )
-    } else if (needsIdentityVerification) {
-      return (
-        <>
-          <Button
-            width={100}
-            block
-            size="large"
-            variant={variant}
-            mt={1}
-            onPress={() => this.redirectToRegister()}
-          >
-            Register to bid
-          </Button>
-          <IdentityVerificationRequiredMessage
-            onPress={() => this.redirectToIdentityVerificationFAQ()}
-          />
-        </>
-      )
-    } else {
-      const myLastMaxBid = hasBid && myLotStanding.mostRecentBid.maxBid.cents
-      // @ts-expect-error STRICTNESS_MIGRATION --- 🚨 Unsafe legacy code 🚨 Please delete this and fix any type errors if you have time 🙏
-      const increments = saleArtwork.increments.filter(
-        // @ts-expect-error STRICTNESS_MIGRATION --- 🚨 Unsafe legacy code 🚨 Please delete this and fix any type errors if you have time 🙏
-        (increment) => increment.cents > (myLastMaxBid || 0)
-      )
-      const firstIncrement = increments && increments.length && increments[0]
-      const incrementCents = firstIncrement && firstIncrement.cents
-
-      return (
+      </>
+    )
+    // @ts-expect-error STRICTNESS_MIGRATION --- 🚨 Unsafe legacy code 🚨 Please delete this and fix any type errors if you have time 🙏
+  } else if (sale.isRegistrationClosed && !qualifiedForBidding) {
+    return (
+      <Button width={100} block size="large" variant={variant} disabled>
+        Registration closed
+      </Button>
+    )
+  } else if (needsIdentityVerification) {
+    return (
+      <>
         <Button
           width={100}
+          block
           size="large"
           variant={variant}
-          block
-          // @ts-expect-error STRICTNESS_MIGRATION --- 🚨 Unsafe legacy code 🚨 Please delete this and fix any type errors if you have time 🙏
-          onPress={() => this.redirectToBid(incrementCents)}
-          haptic
+          mt={1}
+          onPress={redirectToRegister}
         >
-          {hasBid ? "Increase max bid" : "Bid"}
+          Register to bid
         </Button>
-      )
-    }
-  }
-}
+        <IdentityVerificationRequiredMessage onPress={redirectToIdentityVerificationFAQ} />
+      </>
+    )
+  } else {
+    const myLastMaxBid = hasBid && myLotStanding.mostRecentBid.maxBid.cents
+    // @ts-expect-error STRICTNESS_MIGRATION --- 🚨 Unsafe legacy code 🚨 Please delete this and fix any type errors if you have time 🙏
+    const increments = saleArtwork.increments.filter(
+      // @ts-expect-error STRICTNESS_MIGRATION --- 🚨 Unsafe legacy code 🚨 Please delete this and fix any type errors if you have time 🙏
+      (increment) => increment.cents > (myLastMaxBid || 0)
+    )
+    const firstIncrement = increments && increments.length && increments[0]
+    const incrementCents = firstIncrement && firstIncrement.cents
 
-const BidButtonContainer: React.FC<Omit<BidButtonProps, "enableArtworkRedesign">> = (props) => {
-  return <BidButton {...props} />
+    return (
+      <Button
+        width={100}
+        size="large"
+        variant={variant}
+        block
+        // @ts-expect-error STRICTNESS_MIGRATION --- 🚨 Unsafe legacy code 🚨 Please delete this and fix any type errors if you have time 🙏
+        onPress={() => redirectToBid(incrementCents)}
+        haptic
+      >
+        {hasBid ? "Increase max bid" : "Bid"}
+      </Button>
+    )
+  }
 }
 
-export const BidButtonFragmentContainer = createFragmentContainer(BidButtonContainer, {
+export const BidButtonFragmentContainer = createFragmentContainer(BidButton, {
   artwork: graphql`
     fragment BidButton_artwork on Artwork {
       slug

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The PR description accurately describes the class-to-functional component refactor, decorator-to-hook migration, and method conversion, with the code changes matching these stated transformations.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The code implements exactly what's described: class component converted to functional, tracking decorators replaced with hooks, and methods properly refactored, with additional null safety checks that improve code quality without changing behavior.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR description accurately reflects the code changes, with the main refactoring goals (class-to-functional conversion, decorator-to-hook migration) fully implemented as described.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
