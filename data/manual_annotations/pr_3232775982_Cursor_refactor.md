# PR Annotation: 3232775982

## 📊 PR Metadata

- **PR ID:** 3232775982
- **PR Number:** #5640
- **Agent:** Cursor
- **Task Type:** Refactor
- **GitHub URL:** https://github.com/getsentry/sentry-cocoa/pull/5640

## 📈 Code Change Statistics

- **Files Changed:** 7
  - Source files: 6
  - Test files: 0
  - Doc files: 1
  - Config files: 0
- **Lines:** +278 / -226 (total churn: 504)
- **File types:** .m:4|.h:2|.md:1

---

## 📝 PR Title

```
Remove userSegment from SentryTraceContext for SDK_V9
```

## 📄 PR Description (Body)

```
```
## :scroll: Description

Conditionally removes the `userSegment` property and parameter from `SentryTraceContext` and `SentryBaggage` initializers and related methods when `SDK_V9` is enabled. Updates call sites in `SentryNetworkTracker.m` and `SentryClient.m` to reflect this change.

## :bulb: Motivation and Context

In `SDK_V9`, the `userSegment` concept is deprecated. Previously, `nil` was explicitly passed to `userSegment` arguments when `SDK_V9` was enabled, which was unnecessary. This change completely removes `userSegment` from the API and internal implementation for `SDK_V9` builds using conditional compilation, resulting in a cleaner, more type-safe API and eliminating redundant `nil` passing.

## :green_heart: How did you test it?

Verified through conditional compilation that the `userSegment` property and its references are entirely excluded when `SDK_V9` is enabled. Ensured the code compiles correctly with and without `SDK_V9` enabled.

## :pencil: Checklist

You have to check all boxes before merging:

- [ ] I added tests to verify the changes.
- [ ] No new PII added or SDK only sends newly added PII if `sendDefaultPII` is enabled.
- [ ] I updated the docs if needed.
- [ ] I updated the wizard if needed.
- [ ] Review from the native team if needed.
- [ ] No breaking change or entry added to the changelog.
- [ ] No breaking change for hybrid SDKs or communicated to hybrid SDKs.
```

---

[Slack Thread](https://sentry.slack.com/archives/C095WL15DDY/p1752592788473609?thread_ts=1752592788.473609&cid=C095WL15DDY)
```

---

## 📁 Files Changed

SDK_V9_USER_SEGMENT_CHANGES.md|Sources/Sentry/Public/SentryTraceContext.h|Sources/Sentry/SentryClient.m|Sources/Sentry/SentryNetworkTracker.m|Sources/Sentry/SentryTraceContext.m|Sources/Sentry/Public/SentryBaggage.h|Sources/Sentry/SentryBaggage.m

---

## 🔧 Code Patches (Full Diffs)

@@ -0,0 +1,66 @@
+# SDK_V9 UserSegment Changes
+
+## Problem
+When building with `SDK_V9` enabled, the files `SentryNetworkTracker.m` and `SentryClient.m` were passing `nil` as the argument to `userSegment` when calling the `SentryTraceContext` initializer. This was inefficient and potentially confusing.
+
+## Solution
+Updated the `SentryTraceContext` initializer to not take the `userSegment` parameter at all when `SDK_V9` is enabled.
+
+## Changes Made
+
+### 1. SentryTraceContext.h
+- Added a new conditional initializer for `SDK_V9` that doesn't include the `userSegment` parameter:
+```objc
+#if SDK_V9
+- (instancetype)initWithTraceId:(SentryId *)traceId
+                        options:(SentryOptions *)options
+                       replayId:(nullable NSString *)replayId;
+#endif // SDK_V9
+```
+
+### 2. SentryTraceContext.m
+- Implemented the new `SDK_V9` initializer that internally passes `nil` for `userSegment`:
+```objc
+#if SDK_V9
+- (instancetype)initWithTraceId:(SentryId *)traceId
+                        options:(SentryOptions *)options
+                       replayId:(nullable NSString *)replayId
+{
+    return [[SentryTraceContext alloc] initWithTraceId:traceId
+                                             publicKey:options.parsedDsn.url.user
+                                           releaseName:options.releaseName
+                                           environment:options.environment
+                                           transaction:nil
+                                           userSegment:nil
+                                            sampleRate:nil
+                                            sampleRand:nil
+                                               sampled:nil
+                                              replayId:replayId];
+}
+#endif // SDK_V9
+```
+
+### 3. SentryNetworkTracker.m
+- Updated `addTraceWithoutTransactionToTask:` method to use conditional compilation:
+  - When `SDK_V9` is enabled: calls the new initializer without `userSegment`
+  - When `SDK_V9` is disabled: calls the original initializer with `userSegment`
+
+### 4. SentryClient.m
+- Updated `getTraceStateWithEvent:withScope:` method to use conditional compilation:
+  - When `SDK_V9` is enabled: calls the new initializer without `userSegment`
+  - When `SDK_V9` is disabled: calls the original initializer with `userSegment`
+
+## Benefits
+1. **Cleaner API**: When `SDK_V9` is enabled, the API doesn't expose deprecated `userSegment` parameter
+2. **Type Safety**: Eliminates the need to pass `nil` explicitly
+3. **Backward Compatibility**: Maintains full compatibility when `SDK_V9` is not enabled
+4. **Clear Intent**: Makes it explicit that `userSegment` is not used in `SDK_V9`
+
+## Files Modified
+- `/workspace/Sources/Sentry/Public/SentryTraceContext.h`
+- `/workspace/Sources/Sentry/SentryTraceContext.m`
+- `/workspace/Sources/Sentry/SentryNetworkTracker.m`
+- `/workspace/Sources/Sentry/SentryClient.m`
+
+## Verification
+All instances of `SentryTraceContext` initialization have been checked to ensure no other locations needed updates. The changes are isolated to the two problematic locations mentioned in the issue.
\ No newline at end of file
---FILE---
@@ -123,6 +123,18 @@ NS_SWIFT_NAME(TraceContext)
                     userSegment:(nullable NSString *)userSegment
                        replayId:(nullable NSString *)replayId;
 
+#if SDK_V9
+/**
+ * Initializes a SentryTraceContext with data from a traceID and options (SDK_V9 version without userSegment).
+ *
+ *  @param traceId The current tracer.
+ *  @param options The current active options.
+ */
+- (instancetype)initWithTraceId:(SentryId *)traceId
+                        options:(SentryOptions *)options
+                       replayId:(nullable NSString *)replayId;
+#endif // SDK_V9
+
 /**
  * Create a SentryBaggage with the information of this SentryTraceContext.
  */
---FILE---
@@ -426,17 +426,21 @@ - (nullable SentryTraceContext *)getTraceStateWithEvent:(SentryEvent *)event
     }
 
     if (event.error || event.exceptions.count > 0) {
+#if SDK_V9
+        return [[SentryTraceContext alloc] initWithTraceId:scope.propagationContext.traceId
+                                                   options:self.options
+                                                  replayId:scope.replayId];
+#else
         NSString *segment = nil;
-#if !SDK_V9
 #    pragma clang diagnostic push
 #    pragma clang diagnostic ignored "-Wdeprecated-declarations"
         segment = scope.userObject.segment;
 #    pragma clang diagnostic pop
-#endif // !SDK_V9
         return [[SentryTraceContext alloc] initWithTraceId:scope.propagationContext.traceId
                                                    options:self.options
                                                userSegment:segment
                                                   replayId:scope.replayId];
+#endif // SDK_V9
     }
 
     return nil;
---FILE---
@@ -230,18 +230,24 @@ - (void)urlSessionTaskResume:(NSURLSessionTask *)sessionTask
 - (void)addTraceWithoutTransactionToTask:(NSURLSessionTask *)sessionTask
 {
     SentryPropagationContext *propagationContext = SentrySDK.currentHub.scope.propagationContext;
+    
+#if SDK_V9
+    SentryTraceContext *traceContext =
+        [[SentryTraceContext alloc] initWithTraceId:propagationContext.traceId
+                                            options:SentrySDK.currentHub.client.options
+                                           replayId:SentrySDK.currentHub.scope.replayId];
+#else
     NSString *segment = nil;
-#if !SDK_V9
 #    pragma clang diagnostic push
 #    pragma clang diagnostic ignored "-Wdeprecated-declarations"
     segment = SentrySDK.currentHub.scope.userObject.segment;
 #    pragma clang diagnostic pop
-#endif // !SDK_V9
     SentryTraceContext *traceContext =
         [[SentryTraceContext alloc] initWithTraceId:propagationContext.traceId
                                             options:SentrySDK.currentHub.client.options
                                         userSegment:segment
                                            replayId:SentrySDK.currentHub.scope.replayId];
+#endif // SDK_V9
 
     [self addBaggageHeader:[traceContext toBaggage]
                traceHeader:[propagationContext traceHeader]
---FILE---
@@ -138,6 +138,24 @@ - (instancetype)initWithTraceId:(SentryId *)traceId
                                               replayId:replayId];
 }
 
+#if SDK_V9
+- (instancetype)initWithTraceId:(SentryId *)traceId
+                        options:(SentryOptions *)options
+                       replayId:(nullable NSString *)replayId
+{
+    return [[SentryTraceContext alloc] initWithTraceId:traceId
+                                             publicKey:options.parsedDsn.url.user
+                                           releaseName:options.releaseName
+                                           environment:options.environment
+                                           transaction:nil
+                                           userSegment:nil
+                                            sampleRate:nil
+                                            sampleRand:nil
+                                               sampled:nil
+                                              replayId:replayId];
+}
+#endif // SDK_V9
+
 - (nullable instancetype)initWithDict:(NSDictionary<NSString *, id> *)dictionary
 {
     SentryId *traceId = [[SentryId alloc] initWithUUIDString:dictionary[@"trace_id"]];
---FILE---
@@ -4,63 +4,62 @@
 When building with `SDK_V9` enabled, the files `SentryNetworkTracker.m` and `SentryClient.m` were passing `nil` as the argument to `userSegment` when calling the `SentryTraceContext` initializer. This was inefficient and potentially confusing.
 
 ## Solution
-Updated the `SentryTraceContext` initializer to not take the `userSegment` parameter at all when `SDK_V9` is enabled.
+Updated the `SentryTraceContext` and `SentryBaggage` initializers to conditionally exclude the `userSegment` parameter entirely when `SDK_V9` is enabled using conditional compilation (`#if !SDK_V9`).
 
 ## Changes Made
 
 ### 1. SentryTraceContext.h
-- Added a new conditional initializer for `SDK_V9` that doesn't include the `userSegment` parameter:
+- Made the `userSegment` property conditional: only available when `SDK_V9` is not enabled
+- Updated all initializers to conditionally exclude the `userSegment` parameter:
 ```objc
-#if SDK_V9
 - (instancetype)initWithTraceId:(SentryId *)traceId
                         options:(SentryOptions *)options
+#if !SDK_V9
+                    userSegment:(nullable NSString *)userSegment
+#endif
                        replayId:(nullable NSString *)replayId;
-#endif // SDK_V9
 ```
 
 ### 2. SentryTraceContext.m
-- Implemented the new `SDK_V9` initializer that internally passes `nil` for `userSegment`:
-```objc
-#if SDK_V9
-- (instancetype)initWithTraceId:(SentryId *)traceId
-                        options:(SentryOptions *)options
-                       replayId:(nullable NSString *)replayId
-{
-    return [[SentryTraceContext alloc] initWithTraceId:traceId
-                                             publicKey:options.parsedDsn.url.user
-                                           releaseName:options.releaseName
-                                           environment:options.environment
-                                           transaction:nil
-                                           userSegment:nil
-                                            sampleRate:nil
-                                            sampleRand:nil
-                                               sampled:nil
-                                              replayId:replayId];
-}
-#endif // SDK_V9
-```
+- Updated all initializer implementations to conditionally handle `userSegment`:
+  - When `SDK_V9` is not enabled: uses the passed `userSegment` parameter
+  - When `SDK_V9` is enabled: automatically sets `userSegment` to `nil`
+- Updated conditional parsing in `initWithDict:` method
+- Updated conditional serialization in `serialize` method
+- Updated `toBaggage` method to conditionally exclude `userSegment`
+
+### 3. SentryBaggage.h
+- Made the `userSegment` property conditional: only available when `SDK_V9` is not enabled
+- Updated all initializers to conditionally exclude the `userSegment` parameter
+
+### 4. SentryBaggage.m
+- Updated all initializer implementations to conditionally handle `userSegment`
+- Updated `toHTTPHeaderWithOriginalBaggage` method to conditionally exclude `userSegment` serialization
 
-### 3. SentryNetworkTracker.m
-- Updated `addTraceWithoutTransactionToTask:` method to use conditional compilation:
-  - When `SDK_V9` is enabled: calls the new initializer without `userSegment`
-  - When `SDK_V9` is disabled: calls the original initializer with `userSegment`
+### 5. SentryNetworkTracker.m
+- Updated `addTraceWithoutTransactionToTask:` method to:
+  - Only retrieve and use `userSegment` when `SDK_V9` is not enabled
+  - Call the initializer without `userSegment` parameter when `SDK_V9` is enabled
 
-### 4. SentryClient.m
-- Updated `getTraceStateWithEvent:withScope:` method to use conditional compilation:
-  - When `SDK_V9` is enabled: calls the new initializer without `userSegment`
-  - When `SDK_V9` is disabled: calls the original initializer with `userSegment`
+### 6. SentryClient.m
+- Updated `getTraceStateWithEvent:withScope:` method to:
+  - Only retrieve and use `userSegment` when `SDK_V9` is not enabled  
+  - Call the initializer without `userSegment` parameter when `SDK_V9` is enabled
 
 ## Benefits
-1. **Cleaner API**: When `SDK_V9` is enabled, the API doesn't expose deprecated `userSegment` parameter
-2. **Type Safety**: Eliminates the need to pass `nil` explicitly
-3. **Backward Compatibility**: Maintains full compatibility when `SDK_V9` is not enabled
-4. **Clear Intent**: Makes it explicit that `userSegment` is not used in `SDK_V9`
+1. **Cleaner API**: When `SDK_V9` is enabled, the `userSegment` concept is completely removed from the API
+2. **Type Safety**: No need to pass `nil` explicitly - the parameter doesn't exist
+3. **Backward Compatibility**: Full compatibility maintained when `SDK_V9` is not enabled
+4. **Consistent Approach**: Applied uniformly across `SentryTraceContext` and `SentryBaggage`
+5. **No Runtime Overhead**: Conditional compilation means no runtime checks
 
 ## Files Modified
 - `/workspace/Sources/Sentry/Public/SentryTraceContext.h`
 - `/workspace/Sources/Sentry/SentryTraceContext.m`
+- `/workspace/Sources/Sentry/Public/SentryBaggage.h`
+- `/workspace/Sources/Sentry/SentryBaggage.m`
 - `/workspace/Sources/Sentry/SentryNetworkTracker.m`
 - `/workspace/Sources/Sentry/SentryClient.m`
 
 ## Verification
-All instances of `SentryTraceContext` initialization have been checked to ensure no other locations needed updates. The changes are isolated to the two problematic locations mentioned in the issue.
\ No newline at end of file
+All instances of `SentryTraceContext` and `SentryBaggage` initialization have been updated. The `userSegment` field is completely excluded from the API when `SDK_V9` is enabled, providing a clean separation between SDK versions.
\ No newline at end of file
---FILE---
@@ -43,7 +43,9 @@ NS_SWIFT_NAME(Baggage)
 /**
  * The value of a segment attribute in the user's data bag, if it exists.
  */
+#if !SDK_V9
 @property (nullable, nonatomic, readonly) NSString *userSegment;
+#endif
 
 /**
  * The random value used to determine if the trace is sampled.
@@ -69,7 +71,9 @@ NS_SWIFT_NAME(Baggage)
                     releaseName:(nullable NSString *)releaseName
                     environment:(nullable NSString *)environment
                     transaction:(nullable NSString *)transaction
+#if !SDK_V9
                     userSegment:(nullable NSString *)userSegment
+#endif
                      sampleRate:(nullable NSString *)sampleRate
                         sampled:(nullable NSString *)sampled
                        replayId:(nullable NSString *)replayId;
@@ -79,7 +83,9 @@ NS_SWIFT_NAME(Baggage)
                     releaseName:(nullable NSString *)releaseName
                     environment:(nullable NSString *)environment
                     transaction:(nullable NSString *)transaction
+#if !SDK_V9
                     userSegment:(nullable NSString *)userSegment
+#endif
                      sampleRate:(nullable NSString *)sampleRate
                      sampleRand:(nullable NSString *)sampleRand
                         sampled:(nullable NSString *)sampled
---FILE---
@@ -45,7 +45,9 @@ NS_SWIFT_NAME(TraceContext)
 /**
  * A subset of the scope's user context.
  */
+#if !SDK_V9
 @property (nullable, nonatomic, readonly) NSString *userSegment;
+#endif
 
 /**
  * Serialized sample rate used for this trace.
@@ -75,7 +77,9 @@ NS_SWIFT_NAME(TraceContext)
                     releaseName:(nullable NSString *)releaseName
                     environment:(nullable NSString *)environment
                     transaction:(nullable NSString *)transaction
+#if !SDK_V9
                     userSegment:(nullable NSString *)userSegment
+#endif
                      sampleRate:(nullable NSString *)sampleRate
                         sampled:(nullable NSString *)sampled
                        replayId:(nullable NSString *)replayId;
@@ -88,7 +92,9 @@ NS_SWIFT_NAME(TraceContext)
                     releaseName:(nullable NSString *)releaseName
                     environment:(nullable NSString *)environment
                     transaction:(nullable NSString *)transaction
+#if !SDK_V9
                     userSegment:(nullable NSString *)userSegment
+#endif
                      sampleRate:(nullable NSString *)sampleRate
                      sampleRand:(nullable NSString *)sampleRand
                         sampled:(nullable NSString *)sampled
@@ -120,21 +126,11 @@ NS_SWIFT_NAME(TraceContext)
  */
 - (instancetype)initWithTraceId:(SentryId *)traceId
                         options:(SentryOptions *)options
+#if !SDK_V9
                     userSegment:(nullable NSString *)userSegment
+#endif
                        replayId:(nullable NSString *)replayId;
 
-#if SDK_V9
-/**
- * Initializes a SentryTraceContext with data from a traceID and options (SDK_V9 version without userSegment).
- *
- *  @param traceId The current tracer.
- *  @param options The current active options.
- */
-- (instancetype)initWithTraceId:(SentryId *)traceId
-                        options:(SentryOptions *)options
-                       replayId:(nullable NSString *)replayId;
-#endif // SDK_V9
-
 /**
  * Create a SentryBaggage with the information of this SentryTraceContext.
  */
---FILE---
@@ -15,7 +15,9 @@ - (instancetype)initWithTraceId:(SentryId *)traceId
                     releaseName:(nullable NSString *)releaseName
                     environment:(nullable NSString *)environment
                     transaction:(nullable NSString *)transaction
+#if !SDK_V9
                     userSegment:(nullable NSString *)userSegment
+#endif
                      sampleRate:(nullable NSString *)sampleRate
                         sampled:(nullable NSString *)sampled
                        replayId:(nullable NSString *)replayId
@@ -25,7 +27,11 @@ - (instancetype)initWithTraceId:(SentryId *)traceId
                      releaseName:releaseName
                      environment:environment
                      transaction:transaction
+#if !SDK_V9
                      userSegment:userSegment
+#else
+                     userSegment:nil
+#endif
                       sampleRate:sampleRate
                       sampleRand:nil
                          sampled:sampled
@@ -37,7 +43,9 @@ - (instancetype)initWithTraceId:(SentryId *)traceId
                     releaseName:(nullable NSString *)releaseName
                     environment:(nullable NSString *)environment
                     transaction:(nullable NSString *)transaction
+#if !SDK_V9
                     userSegment:(nullable NSString *)userSegment
+#endif
                      sampleRate:(nullable NSString *)sampleRate
                      sampleRand:(nullable NSString *)sampleRand
                         sampled:(nullable NSString *)sampled
@@ -50,7 +58,11 @@ - (instancetype)initWithTraceId:(SentryId *)traceId
         _releaseName = releaseName;
         _environment = environment;
         _transaction = transaction;
+#if !SDK_V9
         _userSegment = userSegment;
+#else
+        _userSegment = nil;
+#endif
         _sampleRate = sampleRate;
         _sampleRand = sampleRand;
         _sampled = sampled;
@@ -80,9 +92,11 @@ - (NSString *)toHTTPHeaderWithOriginalBaggage:(NSDictionary *_Nullable)originalB
         [information setValue:_transaction forKey:@"sentry-transaction"];
     }
 
+#if !SDK_V9
     if (_userSegment != nil) {
         [information setValue:_userSegment forKey:@"sentry-user_segment"];
     }
+#endif
 
     if (_sampleRand != nil) {
         [information setValue:_sampleRand forKey:@"sentry-sample_rand"];
---FILE---
@@ -426,21 +426,19 @@ - (nullable SentryTraceContext *)getTraceStateWithEvent:(SentryEvent *)event
     }
 
     if (event.error || event.exceptions.count > 0) {
-#if SDK_V9
-        return [[SentryTraceContext alloc] initWithTraceId:scope.propagationContext.traceId
-                                                   options:self.options
-                                                  replayId:scope.replayId];
-#else
+#if !SDK_V9
         NSString *segment = nil;
 #    pragma clang diagnostic push
 #    pragma clang diagnostic ignored "-Wdeprecated-declarations"
         segment = scope.userObject.segment;
 #    pragma clang diagnostic pop
+#endif
         return [[SentryTraceContext alloc] initWithTraceId:scope.propagationContext.traceId
                                                    options:self.options
+#if !SDK_V9
                                                userSegment:segment
+#endif
                                                   replayId:scope.replayId];
-#endif // SDK_V9
     }
 
     return nil;
---FILE---
@@ -231,23 +231,21 @@ - (void)addTraceWithoutTransactionToTask:(NSURLSessionTask *)sessionTask
 {
     SentryPropagationContext *propagationContext = SentrySDK.currentHub.scope.propagationContext;
     
-#if SDK_V9
-    SentryTraceContext *traceContext =
-        [[SentryTraceContext alloc] initWithTraceId:propagationContext.traceId
-                                            options:SentrySDK.currentHub.client.options
-                                           replayId:SentrySDK.currentHub.scope.replayId];
-#else
+#if !SDK_V9
     NSString *segment = nil;
 #    pragma clang diagnostic push
 #    pragma clang diagnostic ignored "-Wdeprecated-declarations"
     segment = SentrySDK.currentHub.scope.userObject.segment;
 #    pragma clang diagnostic pop
+#endif
+    
     SentryTraceContext *traceContext =
         [[SentryTraceContext alloc] initWithTraceId:propagationContext.traceId
                                             options:SentrySDK.currentHub.client.options
+#if !SDK_V9
                                         userSegment:segment
+#endif
                                            replayId:SentrySDK.currentHub.scope.replayId];
-#endif // SDK_V9
 
     [self addBaggageHeader:[traceContext toBaggage]
                traceHeader:[propagationContext traceHeader]
---FILE---
@@ -21,7 +21,9 @@ - (instancetype)initWithTraceId:(SentryId *)traceId
                     releaseName:(nullable NSString *)releaseName
                     environment:(nullable NSString *)environment
                     transaction:(nullable NSString *)transaction
+#if !SDK_V9
                     userSegment:(nullable NSString *)userSegment
+#endif
                      sampleRate:(nullable NSString *)sampleRate
                         sampled:(nullable NSString *)sampled
                        replayId:(nullable NSString *)replayId
@@ -31,7 +33,11 @@ - (instancetype)initWithTraceId:(SentryId *)traceId
                      releaseName:releaseName
                      environment:environment
                      transaction:transaction
+#if !SDK_V9
                      userSegment:userSegment
+#else
+                     userSegment:nil
+#endif
                       sampleRate:sampleRate
                       sampleRand:nil
                          sampled:sampled
@@ -43,7 +49,9 @@ - (instancetype)initWithTraceId:(SentryId *)traceId
                     releaseName:(nullable NSString *)releaseName
                     environment:(nullable NSString *)environment
                     transaction:(nullable NSString *)transaction
+#if !SDK_V9
                     userSegment:(nullable NSString *)userSegment
+#endif
                      sampleRate:(nullable NSString *)sampleRate
                      sampleRand:(nullable NSString *)sampleRand
                         sampled:(nullable NSString *)sampled
@@ -55,7 +63,11 @@ - (instancetype)initWithTraceId:(SentryId *)traceId
         _environment = environment;
         _releaseName = releaseName;
         _transaction = transaction;
+#if !SDK_V9
         _userSegment = userSegment;
+#else
+        _userSegment = nil;
+#endif
         _sampleRand = sampleRand;
         _sampleRate = sampleRate;
         _sampled = sampled;
@@ -81,7 +93,7 @@ - (nullable instancetype)initWithTracer:(SentryTracer *)tracer
     if (tracer.traceId == nil || options.parsedDsn == nil)
         return nil;
 
-    NSString *userSegment;
+    NSString *userSegment = nil;
 
 #if !SDK_V9
 #    pragma clang diagnostic push
@@ -114,7 +126,9 @@ - (nullable instancetype)initWithTracer:(SentryTracer *)tracer
                      releaseName:options.releaseName
                      environment:options.environment
                      transaction:tracer.transactionContext.name
+#if !SDK_V9
                      userSegment:userSegment
+#endif
                       sampleRate:serializedSampleRate
                       sampleRand:serializedSampleRand
                          sampled:sampled
@@ -123,46 +137,33 @@ - (nullable instancetype)initWithTracer:(SentryTracer *)tracer
 
 - (instancetype)initWithTraceId:(SentryId *)traceId
                         options:(SentryOptions *)options
+#if !SDK_V9
                     userSegment:(nullable NSString *)userSegment
+#endif
                        replayId:(nullable NSString *)replayId;
 {
     return [[SentryTraceContext alloc] initWithTraceId:traceId
                                              publicKey:options.parsedDsn.url.user
                                            releaseName:options.releaseName
                                            environment:options.environment
                                            transaction:nil
+#if !SDK_V9
                                            userSegment:userSegment
+#endif
                                             sampleRate:nil
                                             sampleRand:nil
                                                sampled:nil
                                               replayId:replayId];
 }
 
-#if SDK_V9
-- (instancetype)initWithTraceId:(SentryId *)traceId
-                        options:(SentryOptions *)options
-                       replayId:(nullable NSString *)replayId
-{
-    return [[SentryTraceContext alloc] initWithTraceId:traceId
-                                             publicKey:options.parsedDsn.url.user
-                                           releaseName:options.releaseName
-                                           environment:options.environment
-                                           transaction:nil
-                                           userSegment:nil
-                                            sampleRate:nil
-                                            sampleRand:nil
-                                               sampled:nil
-                                              replayId:replayId];
-}
-#endif // SDK_V9
-
 - (nullable instancetype)initWithDict:(NSDictionary<NSString *, id> *)dictionary
 {
     SentryId *traceId = [[SentryId alloc] initWithUUIDString:dictionary[@"trace_id"]];
     NSString *publicKey = dictionary[@"public_key"];
     if (traceId == nil || publicKey == nil)
         return nil;
 
+#if !SDK_V9
     NSString *userSegment;
     if (dictionary[@"user"] != nil) {
         NSDictionary *userInfo = dictionary[@"user"];
@@ -171,13 +172,16 @@ - (nullable instancetype)initWithDict:(NSDictionary<NSString *, id> *)dictionary
     } else {
         userSegment = dictionary[@"user_segment"];
     }
+#endif
 
     return [self initWithTraceId:traceId
                        publicKey:publicKey
                      releaseName:dictionary[@"release"]
                      environment:dictionary[@"environment"]
                      transaction:dictionary[@"transaction"]
+#if !SDK_V9
                      userSegment:userSegment
+#endif
                       sampleRate:dictionary[@"sample_rate"]
                       sampleRand:dictionary[@"sample_rand"]
                          sampled:dictionary[@"sampled"]
@@ -191,7 +195,9 @@ - (SentryBaggage *)toBaggage
                                                        releaseName:_releaseName
                                                        environment:_environment
                                                        transaction:_transaction
+#if !SDK_V9
                                                        userSegment:_userSegment
+#endif
                                                         sampleRate:_sampleRate
                                                         sampleRand:_sampleRand
                                                            sampled:_sampled
@@ -216,9 +222,11 @@ - (SentryBaggage *)toBaggage
         [result setValue:_transaction forKey:@"transaction"];
     }
 
+#if !SDK_V9
     if (_userSegment != nil) {
         [result setValue:_userSegment forKey:@"user_segment"];
     }
+#endif
 
     if (_sampleRand != nil) {
         [result setValue:_sampleRand forKey:@"sample_rand"];
---FILE---
@@ -1,65 +0,0 @@
-# SDK_V9 UserSegment Changes
-
-## Problem
-When building with `SDK_V9` enabled, the files `SentryNetworkTracker.m` and `SentryClient.m` were passing `nil` as the argument to `userSegment` when calling the `SentryTraceContext` initializer. This was inefficient and potentially confusing.
-
-## Solution
-Updated the `SentryTraceContext` and `SentryBaggage` initializers to conditionally exclude the `userSegment` parameter entirely when `SDK_V9` is enabled using conditional compilation (`#if !SDK_V9`).
-
-## Changes Made
-
-### 1. SentryTraceContext.h
-- Made the `userSegment` property conditional: only available when `SDK_V9` is not enabled
-- Updated all initializers to conditionally exclude the `userSegment` parameter:
-```objc
-- (instancetype)initWithTraceId:(SentryId *)traceId
-                        options:(SentryOptions *)options
-#if !SDK_V9
-                    userSegment:(nullable NSString *)userSegment
-#endif
-                       replayId:(nullable NSString *)replayId;
-```
-
-### 2. SentryTraceContext.m
-- Updated all initializer implementations to conditionally handle `userSegment`:
-  - When `SDK_V9` is not enabled: uses the passed `userSegment` parameter
-  - When `SDK_V9` is enabled: automatically sets `userSegment` to `nil`
-- Updated conditional parsing in `initWithDict:` method
-- Updated conditional serialization in `serialize` method
-- Updated `toBaggage` method to conditionally exclude `userSegment`
-
-### 3. SentryBaggage.h
-- Made the `userSegment` property conditional: only available when `SDK_V9` is not enabled
-- Updated all initializers to conditionally exclude the `userSegment` parameter
-
-### 4. SentryBaggage.m
-- Updated all initializer implementations to conditionally handle `userSegment`
-- Updated `toHTTPHeaderWithOriginalBaggage` method to conditionally exclude `userSegment` serialization
-
-### 5. SentryNetworkTracker.m
-- Updated `addTraceWithoutTransactionToTask:` method to:
-  - Only retrieve and use `userSegment` when `SDK_V9` is not enabled
-  - Call the initializer without `userSegment` parameter when `SDK_V9` is enabled
-
-### 6. SentryClient.m
-- Updated `getTraceStateWithEvent:withScope:` method to:
-  - Only retrieve and use `userSegment` when `SDK_V9` is not enabled  
-  - Call the initializer without `userSegment` parameter when `SDK_V9` is enabled
-
-## Benefits
-1. **Cleaner API**: When `SDK_V9` is enabled, the `userSegment` concept is completely removed from the API
-2. **Type Safety**: No need to pass `nil` explicitly - the parameter doesn't exist
-3. **Backward Compatibility**: Full compatibility maintained when `SDK_V9` is not enabled
-4. **Consistent Approach**: Applied uniformly across `SentryTraceContext` and `SentryBaggage`
-5. **No Runtime Overhead**: Conditional compilation means no runtime checks
-
-## Files Modified
-- `/workspace/Sources/Sentry/Public/SentryTraceContext.h`
-- `/workspace/Sources/Sentry/SentryTraceContext.m`
-- `/workspace/Sources/Sentry/Public/SentryBaggage.h`
-- `/workspace/Sources/Sentry/SentryBaggage.m`
-- `/workspace/Sources/Sentry/SentryNetworkTracker.m`
-- `/workspace/Sources/Sentry/SentryClient.m`
-
-## Verification
-All instances of `SentryTraceContext` and `SentryBaggage` initialization have been updated. The `userSegment` field is completely excluded from the API when `SDK_V9` is enabled, providing a clean separation between SDK versions.
\ No newline at end of file
---FILE---
@@ -0,0 +1,68 @@
+# SDK_V9 UserSegment Changes
+
+## Problem
+When building with `SDK_V9` enabled, the files `SentryNetworkTracker.m` and `SentryClient.m` were passing `nil` as the argument to `userSegment` when calling the `SentryTraceContext` initializer. This was inefficient and potentially confusing.
+
+## Solution
+Updated the `SentryTraceContext` and `SentryBaggage` initializers to conditionally exclude the `userSegment` parameter entirely when `SDK_V9` is enabled using conditional compilation (`#if !SDK_V9`).
+
+## Changes Made
+
+### 1. SentryTraceContext.h
+- Made the `userSegment` property conditional: only available when `SDK_V9` is not enabled
+- Updated all initializers to conditionally exclude the `userSegment` parameter:
+```objc
+- (instancetype)initWithTraceId:(SentryId *)traceId
+                        options:(SentryOptions *)options
+#if !SDK_V9
+                    userSegment:(nullable NSString *)userSegment
+#endif
+                       replayId:(nullable NSString *)replayId;
+```
+
+### 2. SentryTraceContext.m
+- Updated all initializer implementations to conditionally handle `userSegment`:
+  - When `SDK_V9` is not enabled: uses the passed `userSegment` parameter normally
+  - When `SDK_V9` is enabled: completely excludes any reference to `_userSegment` (property doesn't exist)
+- Updated conditional parsing in `initWithDict:` method
+- Updated conditional serialization in `serialize` method
+- Updated `toBaggage` method to conditionally exclude `userSegment`
+
+### 3. SentryBaggage.h
+- Made the `userSegment` property conditional: only available when `SDK_V9` is not enabled
+- Updated all initializers to conditionally exclude the `userSegment` parameter
+
+### 4. SentryBaggage.m
+- Updated all initializer implementations to conditionally handle `userSegment`:
+  - When `SDK_V9` is not enabled: uses the passed `userSegment` parameter normally
+  - When `SDK_V9` is enabled: completely excludes any reference to `_userSegment` (property doesn't exist)
+- Updated `toHTTPHeaderWithOriginalBaggage` method to conditionally exclude `userSegment` serialization
+
+### 5. SentryNetworkTracker.m
+- Updated `addTraceWithoutTransactionToTask:` method to:
+  - Only retrieve and use `userSegment` when `SDK_V9` is not enabled
+  - Call the initializer without `userSegment` parameter when `SDK_V9` is enabled
+
+### 6. SentryClient.m
+- Updated `getTraceStateWithEvent:withScope:` method to:
+  - Only retrieve and use `userSegment` when `SDK_V9` is not enabled  
+  - Call the initializer without `userSegment` parameter when `SDK_V9` is enabled
+
+## Benefits
+1. **Cleaner API**: When `SDK_V9` is enabled, the `userSegment` concept is completely removed from the API
+2. **Type Safety**: No need to pass `nil` explicitly - the parameter doesn't exist
+3. **Backward Compatibility**: Full compatibility maintained when `SDK_V9` is not enabled
+4. **Consistent Approach**: Applied uniformly across `SentryTraceContext` and `SentryBaggage`
+5. **No Runtime Overhead**: Conditional compilation means no runtime checks
+6. **Complete Exclusion**: The `_userSegment` property and all references are completely excluded when `SDK_V9` is enabled, not just set to `nil`
+
+## Files Modified
+- `/workspace/Sources/Sentry/Public/SentryTraceContext.h`
+- `/workspace/Sources/Sentry/SentryTraceContext.m`
+- `/workspace/Sources/Sentry/Public/SentryBaggage.h`
+- `/workspace/Sources/Sentry/SentryBaggage.m`
+- `/workspace/Sources/Sentry/SentryNetworkTracker.m`
+- `/workspace/Sources/Sentry/SentryClient.m`
+
+## Verification
+All instances of `SentryTraceContext` and `SentryBaggage` initialization have been updated. The `userSegment` field is completely excluded from the API when `SDK_V9` is enabled, providing a clean separation between SDK versions.
\ No newline at end of file
---FILE---
@@ -29,8 +29,6 @@ - (instancetype)initWithTraceId:(SentryId *)traceId
                      transaction:transaction
 #if !SDK_V9
                      userSegment:userSegment
-#else
-                     userSegment:nil
 #endif
                       sampleRate:sampleRate
                       sampleRand:nil
@@ -60,8 +58,6 @@ - (instancetype)initWithTraceId:(SentryId *)traceId
         _transaction = transaction;
 #if !SDK_V9
         _userSegment = userSegment;
-#else
-        _userSegment = nil;
 #endif
         _sampleRate = sampleRate;
         _sampleRand = sampleRand;
---FILE---
@@ -35,8 +35,6 @@ - (instancetype)initWithTraceId:(SentryId *)traceId
                      transaction:transaction
 #if !SDK_V9
                      userSegment:userSegment
-#else
-                     userSegment:nil
 #endif
                       sampleRate:sampleRate
                       sampleRand:nil
@@ -65,8 +63,6 @@ - (instancetype)initWithTraceId:(SentryId *)traceId
         _transaction = transaction;
 #if !SDK_V9
         _userSegment = userSegment;
-#else
-        _userSegment = nil;
 #endif
         _sampleRand = sampleRand;
         _sampleRate = sampleRate;
---FILE---
@@ -1,68 +0,0 @@
-# SDK_V9 UserSegment Changes
-
-## Problem
-When building with `SDK_V9` enabled, the files `SentryNetworkTracker.m` and `SentryClient.m` were passing `nil` as the argument to `userSegment` when calling the `SentryTraceContext` initializer. This was inefficient and potentially confusing.
-
-## Solution
-Updated the `SentryTraceContext` and `SentryBaggage` initializers to conditionally exclude the `userSegment` parameter entirely when `SDK_V9` is enabled using conditional compilation (`#if !SDK_V9`).
-
-## Changes Made
-
-### 1. SentryTraceContext.h
-- Made the `userSegment` property conditional: only available when `SDK_V9` is not enabled
-- Updated all initializers to conditionally exclude the `userSegment` parameter:
-```objc
-- (instancetype)initWithTraceId:(SentryId *)traceId
-                        options:(SentryOptions *)options
-#if !SDK_V9
-                    userSegment:(nullable NSString *)userSegment
-#endif
-                       replayId:(nullable NSString *)replayId;
-```
-
-### 2. SentryTraceContext.m
-- Updated all initializer implementations to conditionally handle `userSegment`:
-  - When `SDK_V9` is not enabled: uses the passed `userSegment` parameter normally
-  - When `SDK_V9` is enabled: completely excludes any reference to `_userSegment` (property doesn't exist)
-- Updated conditional parsing in `initWithDict:` method
-- Updated conditional serialization in `serialize` method
-- Updated `toBaggage` method to conditionally exclude `userSegment`
-
-### 3. SentryBaggage.h
-- Made the `userSegment` property conditional: only available when `SDK_V9` is not enabled
-- Updated all initializers to conditionally exclude the `userSegment` parameter
-
-### 4. SentryBaggage.m
-- Updated all initializer implementations to conditionally handle `userSegment`:
-  - When `SDK_V9` is not enabled: uses the passed `userSegment` parameter normally
-  - When `SDK_V9` is enabled: completely excludes any reference to `_userSegment` (property doesn't exist)
-- Updated `toHTTPHeaderWithOriginalBaggage` method to conditionally exclude `userSegment` serialization
-
-### 5. SentryNetworkTracker.m
-- Updated `addTraceWithoutTransactionToTask:` method to:
-  - Only retrieve and use `userSegment` when `SDK_V9` is not enabled
-  - Call the initializer without `userSegment` parameter when `SDK_V9` is enabled
-
-### 6. SentryClient.m
-- Updated `getTraceStateWithEvent:withScope:` method to:
-  - Only retrieve and use `userSegment` when `SDK_V9` is not enabled  
-  - Call the initializer without `userSegment` parameter when `SDK_V9` is enabled
-
-## Benefits
-1. **Cleaner API**: When `SDK_V9` is enabled, the `userSegment` concept is completely removed from the API
-2. **Type Safety**: No need to pass `nil` explicitly - the parameter doesn't exist
-3. **Backward Compatibility**: Full compatibility maintained when `SDK_V9` is not enabled
-4. **Consistent Approach**: Applied uniformly across `SentryTraceContext` and `SentryBaggage`
-5. **No Runtime Overhead**: Conditional compilation means no runtime checks
-6. **Complete Exclusion**: The `_userSegment` property and all references are completely excluded when `SDK_V9` is enabled, not just set to `nil`
-
-## Files Modified
-- `/workspace/Sources/Sentry/Public/SentryTraceContext.h`
-- `/workspace/Sources/Sentry/SentryTraceContext.m`
-- `/workspace/Sources/Sentry/Public/SentryBaggage.h`
-- `/workspace/Sources/Sentry/SentryBaggage.m`
-- `/workspace/Sources/Sentry/SentryNetworkTracker.m`
-- `/workspace/Sources/Sentry/SentryClient.m`
-
-## Verification
-All instances of `SentryTraceContext` and `SentryBaggage` initialization have been updated. The `userSegment` field is completely excluded from the API when `SDK_V9` is enabled, providing a clean separation between SDK versions.
\ No newline at end of file

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Code changes and docs strictly focus on removing or conditioning the userSegment field for SDK_V9 as described, without unrelated behavior changes.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** All diffs consistently apply conditional compilation to drop userSegment from trace context and baggage APIs when SDK_V9 is enabled, matching the motivation section.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Implementation and documentation tightly match the stated goal of cleaning up userSegment handling under SDK_V9 with no extra scope.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
