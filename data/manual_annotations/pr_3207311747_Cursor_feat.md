# PR Annotation: 3207311747

## 📊 PR Metadata

- **PR ID:** 3207311747
- **PR Number:** #8210
- **Agent:** Cursor
- **Task Type:** Feature
- **GitHub URL:** https://github.com/invoke-ai/InvokeAI/pull/8210

## 📈 Code Change Statistics

- **Files Changed:** 10
  - Source files: 9
  - Test files: 0
  - Doc files: 0
  - Config files: 1
- **Lines:** +144 / -74 (total churn: 218)
- **File types:** .tsx:7|.ts:2|.json:1

---

## 📝 PR Title

```
feat(ui): Add save all staging images setting
```

## 📄 PR Description (Body)

```
## Summary



This PR introduces a new "Save All Staging Images to Gallery" setting for the canvas.



When enabled, all images generated on the canvas (which are typically intermediate and not saved to the gallery) will be saved to the gallery and associated with the active board.



**Changes include:**

- A new `saveAllStagingImagesToGallery` boolean flag added to the canvas settings store.

- The `selectCanvasOutputFields` utility updated to set `is_intermediate: false` when this setting is active.

- A new checkbox component rendered in the Canvas Settings Popover to control the setting.

- An alert component displayed on the canvas when the setting is active, providing visual feedback to the user.

- Corresponding translation keys added.

- 

##  Related Issues / Discussions



User feedback



## QA Instructions



1.  Navigate to the Canvas tab.

2.  Open the Canvas Settings popover (gear icon in the top right).

3.  Locate the new "Save All Staging Images to Gallery" checkbox under "Behavior Settings".

4.  Toggle the checkbox:

    *   **When enabled**: An alert "Saving All Staging Images to Gallery" should appear on the canvas. Generate an image and verify it is saved to your gallery.

    *   **When disabled**: The alert should disappear. Generate an image and verify it is *not* saved to your gallery (it remains an intermediate image).



## Merge Plan



<!-- None -->



## Checklist



- [x] _The PR has a short but descriptive title, suitable for a changelog_

- [ ] _Tests added / updated (if applicable)_

- [ ] _Documentation added / updated (if applicable)_

- [ ] _Updated `What's New` copy (if doing a release after this PR)_
```

---

## 📁 Files Changed

invokeai/frontend/web/public/locales/en.json|invokeai/frontend/web/src/features/controlLayers/components/CanvasAlerts/CanvasAlertsSaveAllStagingImagesToGallery.tsx|invokeai/frontend/web/src/features/controlLayers/components/Settings/CanvasSettingsPopover.tsx|invokeai/frontend/web/src/features/controlLayers/components/Settings/CanvasSettingsSaveAllStagingImagesToGalleryCheckbox.tsx|invokeai/frontend/web/src/features/controlLayers/store/canvasSettingsSlice.ts|invokeai/frontend/web/src/features/modelManagerV2/subpanels/AddModelPanel/ModelInstallQueue/ModelInstallQueue.tsx|invokeai/frontend/web/src/features/nodes/util/graph/graphBuilderUtils.ts|invokeai/frontend/web/src/features/ui/layouts/CanvasWorkspacePanel.tsx|invokeai/frontend/web/src/features/controlLayers/components/CanvasAlerts/CanvasAlertsSaveAllImagesToGallery.tsx|invokeai/frontend/web/src/features/controlLayers/components/Settings/CanvasSettingsSaveAllImagesToGalleryCheckbox.tsx

---

## 🔧 Code Patches (Full Diffs)

@@ -1962,6 +1962,7 @@
         "recalculateRects": "Recalculate Rects",
         "clipToBbox": "Clip Strokes to Bbox",
         "outputOnlyMaskedRegions": "Output Only Generated Regions",
+        "saveAllStagingImagesToGallery": "Save All Staging Images to Gallery",
         "addLayer": "Add Layer",
         "duplicate": "Duplicate",
         "moveToFront": "Move to Front",
@@ -2330,6 +2331,9 @@
                 "label": "Preserve Masked Region",
                 "alert": "Preserving Masked Region"
             },
+            "saveAllStagingImagesToGallery": {
+                "alert": "Saving All Staging Images to Gallery"
+            },
             "isolatedStagingPreview": "Isolated Staging Preview",
             "isolatedPreview": "Isolated Preview",
             "isolatedLayerPreview": "Isolated Layer Preview",
---FILE---
@@ -0,0 +1,23 @@
+import { Alert, AlertIcon, AlertTitle } from '@invoke-ai/ui-library';
+import { useAppSelector } from 'app/store/storeHooks';
+import { selectSaveAllStagingImagesToGallery } from 'features/controlLayers/store/canvasSettingsSlice';
+import { memo } from 'react';
+import { useTranslation } from 'react-i18next';
+
+export const CanvasAlertsSaveAllStagingImagesToGallery = memo(() => {
+  const { t } = useTranslation();
+  const saveAllStagingImagesToGallery = useAppSelector(selectSaveAllStagingImagesToGallery);
+
+  if (!saveAllStagingImagesToGallery) {
+    return null;
+  }
+
+  return (
+    <Alert status="info" borderRadius="base" fontSize="sm" shadow="md" w="fit-content">
+      <AlertIcon />
+      <AlertTitle>{t('controlLayers.settings.saveAllStagingImagesToGallery.alert')}</AlertTitle>
+    </Alert>
+  );
+});
+
+CanvasAlertsSaveAllStagingImagesToGallery.displayName = 'CanvasAlertsSaveAllStagingImagesToGallery';
---FILE---
@@ -26,6 +26,7 @@ import { CanvasSettingsPreserveMaskCheckbox } from 'features/controlLayers/compo
 import { CanvasSettingsPressureSensitivityCheckbox } from 'features/controlLayers/components/Settings/CanvasSettingsPressureSensitivity';
 import { CanvasSettingsRecalculateRectsButton } from 'features/controlLayers/components/Settings/CanvasSettingsRecalculateRectsButton';
 import { CanvasSettingsRuleOfThirdsSwitch } from 'features/controlLayers/components/Settings/CanvasSettingsRuleOfThirdsGuideSwitch';
+import { CanvasSettingsSaveAllStagingImagesToGalleryCheckbox } from 'features/controlLayers/components/Settings/CanvasSettingsSaveAllStagingImagesToGalleryCheckbox';
 import { CanvasSettingsShowHUDSwitch } from 'features/controlLayers/components/Settings/CanvasSettingsShowHUDSwitch';
 import { CanvasSettingsShowProgressOnCanvas } from 'features/controlLayers/components/Settings/CanvasSettingsShowProgressOnCanvasSwitch';
 import { memo } from 'react';
@@ -61,6 +62,7 @@ export const CanvasSettingsPopover = memo(() => {
               <CanvasSettingsPreserveMaskCheckbox />
               <CanvasSettingsClipToBboxCheckbox />
               <CanvasSettingsOutputOnlyMaskedRegionsCheckbox />
+              <CanvasSettingsSaveAllStagingImagesToGalleryCheckbox />
             </Flex>
 
             <Divider />
---FILE---
@@ -0,0 +1,25 @@
+import { Checkbox, FormControl, FormLabel } from '@invoke-ai/ui-library';
+import { useAppDispatch, useAppSelector } from 'app/store/storeHooks';
+import {
+  selectSaveAllStagingImagesToGallery,
+  settingsSaveAllStagingImagesToGalleryToggled,
+} from 'features/controlLayers/store/canvasSettingsSlice';
+import { memo, useCallback } from 'react';
+import { useTranslation } from 'react-i18next';
+
+export const CanvasSettingsSaveAllStagingImagesToGalleryCheckbox = memo(() => {
+  const { t } = useTranslation();
+  const dispatch = useAppDispatch();
+  const saveAllStagingImagesToGallery = useAppSelector(selectSaveAllStagingImagesToGallery);
+  const onChange = useCallback(() => {
+    dispatch(settingsSaveAllStagingImagesToGalleryToggled());
+  }, [dispatch]);
+  return (
+    <FormControl w="full">
+      <FormLabel flexGrow={1}>{t('controlLayers.saveAllStagingImagesToGallery')}</FormLabel>
+      <Checkbox isChecked={saveAllStagingImagesToGallery} onChange={onChange} />
+    </FormControl>
+  );
+});
+
+CanvasSettingsSaveAllStagingImagesToGalleryCheckbox.displayName = 'CanvasSettingsSaveAllStagingImagesToGalleryCheckbox';
---FILE---
@@ -77,6 +77,10 @@ type CanvasSettingsState = {
    * Whether to show the rule of thirds composition guide overlay on the canvas.
    */
   ruleOfThirds: boolean;
+  /**
+   * Whether to save all staging images to the gallery instead of keeping them as intermediate images.
+   */
+  saveAllStagingImagesToGallery: boolean;
 };
 
 const initialState: CanvasSettingsState = {
@@ -97,6 +101,7 @@ const initialState: CanvasSettingsState = {
   isolatedLayerPreview: true,
   pressureSensitivity: true,
   ruleOfThirds: false,
+  saveAllStagingImagesToGallery: false,
 };
 
 export const canvasSettingsSlice = createSlice({
@@ -154,6 +159,9 @@ export const canvasSettingsSlice = createSlice({
     settingsRuleOfThirdsToggled: (state) => {
       state.ruleOfThirds = !state.ruleOfThirds;
     },
+    settingsSaveAllStagingImagesToGalleryToggled: (state) => {
+      state.saveAllStagingImagesToGallery = !state.saveAllStagingImagesToGallery;
+    },
   },
 });
 
@@ -175,6 +183,7 @@ export const {
   settingsIsolatedLayerPreviewToggled,
   settingsPressureSensitivityToggled,
   settingsRuleOfThirdsToggled,
+  settingsSaveAllStagingImagesToGalleryToggled,
 } = canvasSettingsSlice.actions;
 
 /* eslint-disable-next-line @typescript-eslint/no-explicit-any */
@@ -209,3 +218,6 @@ export const selectIsolatedStagingPreview = createCanvasSettingsSelector((settin
 export const selectIsolatedLayerPreview = createCanvasSettingsSelector((settings) => settings.isolatedLayerPreview);
 export const selectPressureSensitivity = createCanvasSettingsSelector((settings) => settings.pressureSensitivity);
 export const selectRuleOfThirds = createCanvasSettingsSelector((settings) => settings.ruleOfThirds);
+export const selectSaveAllStagingImagesToGallery = createCanvasSettingsSelector(
+  (settings) => settings.saveAllStagingImagesToGallery
+);
---FILE---
@@ -55,9 +55,7 @@ export const ModelInstallQueue = memo(() => {
       <Box layerStyle="first" p={3} borderRadius="base" w="full" h="full">
         <ScrollableContent>
           <Flex flexDir="column-reverse" gap="2" w="full">
-            {data?.map((model) => (
-              <ModelInstallQueueItem key={model.id} installJob={model} />
-            ))}
+            {data?.map((model) => <ModelInstallQueueItem key={model.id} installJob={model} />)}
           </Flex>
         </ScrollableContent>
       </Box>
---FILE---
@@ -1,6 +1,7 @@
 import { createSelector } from '@reduxjs/toolkit';
 import type { RootState } from 'app/store/store';
 import { getPrefixedId } from 'features/controlLayers/konva/util';
+import { selectSaveAllStagingImagesToGallery } from 'features/controlLayers/store/canvasSettingsSlice';
 import {
   selectImg2imgStrength,
   selectMainModelConfig,
@@ -44,8 +45,11 @@ export const selectCanvasOutputFields = (state: RootState) => {
   // Advanced session means working on canvas - images are not saved to gallery or added to a board.
   // Simple session means working in YOLO mode - images are saved to gallery & board.
   const tab = selectActiveTab(state);
-  const is_intermediate = tab === 'canvas';
-  const board = tab === 'canvas' ? undefined : getBoardField(state);
+  const saveAllStagingImagesToGallery = selectSaveAllStagingImagesToGallery(state);
+
+  // If we're on canvas and the save all staging images setting is enabled, save to gallery
+  const is_intermediate = tab === 'canvas' && !saveAllStagingImagesToGallery;
+  const board = tab === 'canvas' && !saveAllStagingImagesToGallery ? undefined : getBoardField(state);
 
   return {
     is_intermediate,
---FILE---
@@ -2,6 +2,7 @@ import { ContextMenu, Divider, Flex, IconButton, Menu, MenuButton, MenuList } fr
 import { useAppSelector } from 'app/store/storeHooks';
 import { CanvasAlertsInvocationProgress } from 'features/controlLayers/components/CanvasAlerts/CanvasAlertsInvocationProgress';
 import { CanvasAlertsPreserveMask } from 'features/controlLayers/components/CanvasAlerts/CanvasAlertsPreserveMask';
+import { CanvasAlertsSaveAllStagingImagesToGallery } from 'features/controlLayers/components/CanvasAlerts/CanvasAlertsSaveAllStagingImagesToGallery';
 import { CanvasAlertsSelectedEntityStatus } from 'features/controlLayers/components/CanvasAlerts/CanvasAlertsSelectedEntityStatus';
 import { CanvasBusySpinner } from 'features/controlLayers/components/CanvasBusySpinner';
 import { CanvasContextMenuGlobalMenuItems } from 'features/controlLayers/components/CanvasContextMenu/CanvasContextMenuGlobalMenuItems';
@@ -88,6 +89,7 @@ export const CanvasWorkspacePanel = memo(() => {
                 {showHUD && <CanvasHUD />}
                 <CanvasAlertsSelectedEntityStatus />
                 <CanvasAlertsPreserveMask />
+                <CanvasAlertsSaveAllStagingImagesToGallery />
                 <CanvasAlertsInvocationProgress />
               </Flex>
               <Flex position="absolute" top={1} insetInlineEnd={1}>
---FILE---
@@ -55,7 +55,9 @@ export const ModelInstallQueue = memo(() => {
       <Box layerStyle="first" p={3} borderRadius="base" w="full" h="full">
         <ScrollableContent>
           <Flex flexDir="column-reverse" gap="2" w="full">
-            {data?.map((model) => <ModelInstallQueueItem key={model.id} installJob={model} />)}
+            {data?.map((model) => (
+              <ModelInstallQueueItem key={model.id} installJob={model} />
+            ))}
           </Flex>
         </ScrollableContent>
       </Box>
---FILE---
@@ -1962,7 +1962,7 @@
         "recalculateRects": "Recalculate Rects",
         "clipToBbox": "Clip Strokes to Bbox",
         "outputOnlyMaskedRegions": "Output Only Generated Regions",
-        "saveAllStagingImagesToGallery": "Save All Staging Images to Gallery",
+        "saveAllImagesToGallery": "Save All Images to Gallery",
         "addLayer": "Add Layer",
         "duplicate": "Duplicate",
         "moveToFront": "Move to Front",
@@ -2331,8 +2331,8 @@
                 "label": "Preserve Masked Region",
                 "alert": "Preserving Masked Region"
             },
-            "saveAllStagingImagesToGallery": {
-                "alert": "Saving All Staging Images to Gallery"
+            "saveAllImagesToGallery": {
+                "alert": "Saving All Images to Gallery"
             },
             "isolatedStagingPreview": "Isolated Staging Preview",
             "isolatedPreview": "Isolated Preview",
---FILE---
@@ -0,0 +1,23 @@
+import { Alert, AlertIcon, AlertTitle } from '@invoke-ai/ui-library';
+import { useAppSelector } from 'app/store/storeHooks';
+import { selectSaveAllImagesToGallery } from 'features/controlLayers/store/canvasSettingsSlice';
+import { memo } from 'react';
+import { useTranslation } from 'react-i18next';
+
+export const CanvasAlertsSaveAllImagesToGallery = memo(() => {
+  const { t } = useTranslation();
+  const saveAllImagesToGallery = useAppSelector(selectSaveAllImagesToGallery);
+
+  if (!saveAllImagesToGallery) {
+    return null;
+  }
+
+  return (
+    <Alert status="info" borderRadius="base" fontSize="sm" shadow="md" w="fit-content">
+      <AlertIcon />
+      <AlertTitle>{t('controlLayers.settings.saveAllImagesToGallery.alert')}</AlertTitle>
+    </Alert>
+  );
+});
+
+CanvasAlertsSaveAllImagesToGallery.displayName = 'CanvasAlertsSaveAllImagesToGallery';
---FILE---
@@ -1,23 +0,0 @@
-import { Alert, AlertIcon, AlertTitle } from '@invoke-ai/ui-library';
-import { useAppSelector } from 'app/store/storeHooks';
-import { selectSaveAllStagingImagesToGallery } from 'features/controlLayers/store/canvasSettingsSlice';
-import { memo } from 'react';
-import { useTranslation } from 'react-i18next';
-
-export const CanvasAlertsSaveAllStagingImagesToGallery = memo(() => {
-  const { t } = useTranslation();
-  const saveAllStagingImagesToGallery = useAppSelector(selectSaveAllStagingImagesToGallery);
-
-  if (!saveAllStagingImagesToGallery) {
-    return null;
-  }
-
-  return (
-    <Alert status="info" borderRadius="base" fontSize="sm" shadow="md" w="fit-content">
-      <AlertIcon />
-      <AlertTitle>{t('controlLayers.settings.saveAllStagingImagesToGallery.alert')}</AlertTitle>
-    </Alert>
-  );
-});
-
-CanvasAlertsSaveAllStagingImagesToGallery.displayName = 'CanvasAlertsSaveAllStagingImagesToGallery';
---FILE---
@@ -26,7 +26,7 @@ import { CanvasSettingsPreserveMaskCheckbox } from 'features/controlLayers/compo
 import { CanvasSettingsPressureSensitivityCheckbox } from 'features/controlLayers/components/Settings/CanvasSettingsPressureSensitivity';
 import { CanvasSettingsRecalculateRectsButton } from 'features/controlLayers/components/Settings/CanvasSettingsRecalculateRectsButton';
 import { CanvasSettingsRuleOfThirdsSwitch } from 'features/controlLayers/components/Settings/CanvasSettingsRuleOfThirdsGuideSwitch';
-import { CanvasSettingsSaveAllStagingImagesToGalleryCheckbox } from 'features/controlLayers/components/Settings/CanvasSettingsSaveAllStagingImagesToGalleryCheckbox';
+import { CanvasSettingsSaveAllImagesToGalleryCheckbox } from 'features/controlLayers/components/Settings/CanvasSettingsSaveAllImagesToGalleryCheckbox';
 import { CanvasSettingsShowHUDSwitch } from 'features/controlLayers/components/Settings/CanvasSettingsShowHUDSwitch';
 import { CanvasSettingsShowProgressOnCanvas } from 'features/controlLayers/components/Settings/CanvasSettingsShowProgressOnCanvasSwitch';
 import { memo } from 'react';
@@ -62,7 +62,7 @@ export const CanvasSettingsPopover = memo(() => {
               <CanvasSettingsPreserveMaskCheckbox />
               <CanvasSettingsClipToBboxCheckbox />
               <CanvasSettingsOutputOnlyMaskedRegionsCheckbox />
-              <CanvasSettingsSaveAllStagingImagesToGalleryCheckbox />
+              <CanvasSettingsSaveAllImagesToGalleryCheckbox />
             </Flex>
 
             <Divider />
---FILE---
@@ -0,0 +1,25 @@
+import { Checkbox, FormControl, FormLabel } from '@invoke-ai/ui-library';
+import { useAppDispatch, useAppSelector } from 'app/store/storeHooks';
+import {
+  selectSaveAllImagesToGallery,
+  settingsSaveAllImagesToGalleryToggled,
+} from 'features/controlLayers/store/canvasSettingsSlice';
+import { memo, useCallback } from 'react';
+import { useTranslation } from 'react-i18next';
+
+export const CanvasSettingsSaveAllImagesToGalleryCheckbox = memo(() => {
+  const { t } = useTranslation();
+  const dispatch = useAppDispatch();
+  const saveAllImagesToGallery = useAppSelector(selectSaveAllImagesToGallery);
+  const onChange = useCallback(() => {
+    dispatch(settingsSaveAllImagesToGalleryToggled());
+  }, [dispatch]);
+  return (
+    <FormControl w="full">
+      <FormLabel flexGrow={1}>{t('controlLayers.saveAllImagesToGallery')}</FormLabel>
+      <Checkbox isChecked={saveAllImagesToGallery} onChange={onChange} />
+    </FormControl>
+  );
+});
+
+CanvasSettingsSaveAllImagesToGalleryCheckbox.displayName = 'CanvasSettingsSaveAllImagesToGalleryCheckbox';
---FILE---
@@ -1,25 +0,0 @@
-import { Checkbox, FormControl, FormLabel } from '@invoke-ai/ui-library';
-import { useAppDispatch, useAppSelector } from 'app/store/storeHooks';
-import {
-  selectSaveAllStagingImagesToGallery,
-  settingsSaveAllStagingImagesToGalleryToggled,
-} from 'features/controlLayers/store/canvasSettingsSlice';
-import { memo, useCallback } from 'react';
-import { useTranslation } from 'react-i18next';
-
-export const CanvasSettingsSaveAllStagingImagesToGalleryCheckbox = memo(() => {
-  const { t } = useTranslation();
-  const dispatch = useAppDispatch();
-  const saveAllStagingImagesToGallery = useAppSelector(selectSaveAllStagingImagesToGallery);
-  const onChange = useCallback(() => {
-    dispatch(settingsSaveAllStagingImagesToGalleryToggled());
-  }, [dispatch]);
-  return (
-    <FormControl w="full">
-      <FormLabel flexGrow={1}>{t('controlLayers.saveAllStagingImagesToGallery')}</FormLabel>
-      <Checkbox isChecked={saveAllStagingImagesToGallery} onChange={onChange} />
-    </FormControl>
-  );
-});
-
-CanvasSettingsSaveAllStagingImagesToGalleryCheckbox.displayName = 'CanvasSettingsSaveAllStagingImagesToGalleryCheckbox';
---FILE---
@@ -80,7 +80,7 @@ type CanvasSettingsState = {
   /**
    * Whether to save all staging images to the gallery instead of keeping them as intermediate images.
    */
-  saveAllStagingImagesToGallery: boolean;
+  saveAllImagesToGallery: boolean;
 };
 
 const initialState: CanvasSettingsState = {
@@ -101,7 +101,7 @@ const initialState: CanvasSettingsState = {
   isolatedLayerPreview: true,
   pressureSensitivity: true,
   ruleOfThirds: false,
-  saveAllStagingImagesToGallery: false,
+  saveAllImagesToGallery: false,
 };
 
 export const canvasSettingsSlice = createSlice({
@@ -159,8 +159,8 @@ export const canvasSettingsSlice = createSlice({
     settingsRuleOfThirdsToggled: (state) => {
       state.ruleOfThirds = !state.ruleOfThirds;
     },
-    settingsSaveAllStagingImagesToGalleryToggled: (state) => {
-      state.saveAllStagingImagesToGallery = !state.saveAllStagingImagesToGallery;
+    settingsSaveAllImagesToGalleryToggled: (state) => {
+      state.saveAllImagesToGallery = !state.saveAllImagesToGallery;
     },
   },
 });
@@ -183,7 +183,7 @@ export const {
   settingsIsolatedLayerPreviewToggled,
   settingsPressureSensitivityToggled,
   settingsRuleOfThirdsToggled,
-  settingsSaveAllStagingImagesToGalleryToggled,
+  settingsSaveAllImagesToGalleryToggled,
 } = canvasSettingsSlice.actions;
 
 /* eslint-disable-next-line @typescript-eslint/no-explicit-any */
@@ -218,6 +218,4 @@ export const selectIsolatedStagingPreview = createCanvasSettingsSelector((settin
 export const selectIsolatedLayerPreview = createCanvasSettingsSelector((settings) => settings.isolatedLayerPreview);
 export const selectPressureSensitivity = createCanvasSettingsSelector((settings) => settings.pressureSensitivity);
 export const selectRuleOfThirds = createCanvasSettingsSelector((settings) => settings.ruleOfThirds);
-export const selectSaveAllStagingImagesToGallery = createCanvasSettingsSelector(
-  (settings) => settings.saveAllStagingImagesToGallery
-);
+export const selectSaveAllImagesToGallery = createCanvasSettingsSelector((settings) => settings.saveAllImagesToGallery);
---FILE---
@@ -1,7 +1,7 @@
 import { createSelector } from '@reduxjs/toolkit';
 import type { RootState } from 'app/store/store';
 import { getPrefixedId } from 'features/controlLayers/konva/util';
-import { selectSaveAllStagingImagesToGallery } from 'features/controlLayers/store/canvasSettingsSlice';
+import { selectSaveAllImagesToGallery } from 'features/controlLayers/store/canvasSettingsSlice';
 import {
   selectImg2imgStrength,
   selectMainModelConfig,
@@ -45,11 +45,11 @@ export const selectCanvasOutputFields = (state: RootState) => {
   // Advanced session means working on canvas - images are not saved to gallery or added to a board.
   // Simple session means working in YOLO mode - images are saved to gallery & board.
   const tab = selectActiveTab(state);
-  const saveAllStagingImagesToGallery = selectSaveAllStagingImagesToGallery(state);
+  const saveAllImagesToGallery = selectSaveAllImagesToGallery(state);
 
-  // If we're on canvas and the save all staging images setting is enabled, save to gallery
-  const is_intermediate = tab === 'canvas' && !saveAllStagingImagesToGallery;
-  const board = tab === 'canvas' && !saveAllStagingImagesToGallery ? undefined : getBoardField(state);
+  // If we're on canvas and the save all images setting is enabled, save to gallery
+  const is_intermediate = tab === 'canvas' && !saveAllImagesToGallery;
+  const board = tab === 'canvas' && !saveAllImagesToGallery ? undefined : getBoardField(state);
 
   return {
     is_intermediate,
---FILE---
@@ -2,7 +2,7 @@ import { ContextMenu, Divider, Flex, IconButton, Menu, MenuButton, MenuList } fr
 import { useAppSelector } from 'app/store/storeHooks';
 import { CanvasAlertsInvocationProgress } from 'features/controlLayers/components/CanvasAlerts/CanvasAlertsInvocationProgress';
 import { CanvasAlertsPreserveMask } from 'features/controlLayers/components/CanvasAlerts/CanvasAlertsPreserveMask';
-import { CanvasAlertsSaveAllStagingImagesToGallery } from 'features/controlLayers/components/CanvasAlerts/CanvasAlertsSaveAllStagingImagesToGallery';
+import { CanvasAlertsSaveAllImagesToGallery } from 'features/controlLayers/components/CanvasAlerts/CanvasAlertsSaveAllImagesToGallery';
 import { CanvasAlertsSelectedEntityStatus } from 'features/controlLayers/components/CanvasAlerts/CanvasAlertsSelectedEntityStatus';
 import { CanvasBusySpinner } from 'features/controlLayers/components/CanvasBusySpinner';
 import { CanvasContextMenuGlobalMenuItems } from 'features/controlLayers/components/CanvasContextMenu/CanvasContextMenuGlobalMenuItems';
@@ -89,7 +89,7 @@ export const CanvasWorkspacePanel = memo(() => {
                 {showHUD && <CanvasHUD />}
                 <CanvasAlertsSelectedEntityStatus />
                 <CanvasAlertsPreserveMask />
-                <CanvasAlertsSaveAllStagingImagesToGallery />
+                <CanvasAlertsSaveAllImagesToGallery />
                 <CanvasAlertsInvocationProgress />
               </Flex>
               <Flex position="absolute" top={1} insetInlineEnd={1}>

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** While the UI and state wiring for the save-all-images setting match the description, the diffs rename it from staging images to all images so the wording no longer precisely reflects the implemented behavior.

---

### Annotator 2

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** Code now uses a generic saveAllImagesToGallery flag and copy, which is close in intent but diverges from the canvas-only staging terminology emphasized in the PR text.

---

### Consensus (after discussion)

**Consensus Label:** partial

**Consensus Notes:** Implementation delivers the described toggle and alert but broadens the naming from staging images to all images, so the messaging is somewhat but not fully aligned.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
