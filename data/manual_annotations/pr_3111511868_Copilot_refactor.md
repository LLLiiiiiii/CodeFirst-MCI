# PR Annotation: 3111511868

## 📊 PR Metadata

- **PR ID:** 3111511868
- **PR Number:** #3512
- **Agent:** GitHub Copilot
- **Task Type:** Refactor
- **GitHub URL:** https://github.com/primer/view_components/pull/3512

## 📈 Code Change Statistics

- **Files Changed:** 346
  - Source files: 312
  - Test files: 1
  - Doc files: 6
  - Config files: 27
- **Lines:** +147 / -168 (total churn: 315)
- **File types:** .png:298|.yml:21|.rb:15|.md:6|.lock:2

---

## 📝 PR Title

```
Upgrade RuboCop cops to v1 API
```

## 📄 PR Description (Body)

```
This PR upgrades all RuboCop cops in the repository to use the RuboCop v1 API, eliminating deprecation warnings and ensuring compatibility with modern RuboCop versions.

## Changes Made

### Class Inheritance Updates
- Updated all cops to inherit from `RuboCop::Cop::Base` instead of the deprecated `RuboCop::Cop::Cop`
- Affected files:
  - `lib/rubocop/cop/primer/base_cop.rb`
  - `lib/rubocop/cop/primer/no_tag_memoize.rb`
  - `lib/rubocop/cop/primer/primer_octicon.rb`
  - `lib/primer/view_components/linters/migrations/iconbutton_component.rb`
  - `lib/primer/view_components/linters/migrations/truncate_component.rb`

### Autocorrect Method Migration
- Replaced deprecated `autocorrect` methods with the new RuboCop v1 pattern:
  - Added `extend AutoCorrector` to cop classes
  - Moved correction logic into `add_offense` blocks
- Updated 8 cops with autocorrect functionality:
  - `ComponentNameMigration`
  - `PrimerOcticon`
  - `IconButtonComponent` and `TruncateComponent` migrations
  - `DeprecatedArguments`, `DeprecatedButtonArguments`
  - `DeprecatedLabelSchemes`, `DeprecatedLabelVariants`

### Test Framework Updates
- Updated `CopTestCase` to work with RuboCop v1's new Commissioner API
- Ensured backward compatibility for existing test methods accessing `cop.offenses`

## Before/After

**Before (RuboCop v0 style):**
```ruby
class MyCop < RuboCop::Cop::Cop
  def on_send(node)
    add_offense(node, message: "Bad code")
  end

  def autocorrect(node)
    lambda do |corrector|
      corrector.replace(node, "good_code")
    end
  end
end
```

**After (RuboCop v1 style):**
```ruby
class MyCop < RuboCop::Cop::Base
  extend AutoCorrector

  def on_send(node)
    add_offense(node, message: "Bad code") do |corrector|
      corrector.replace(node, "good_code")
    end
  end
end
```

## Testing
- All existing RuboCop cop tests pass
- No RuboCop deprecation warnings remain
- Autocorrect functionality verified for all migrated cops

Fixes #3351.

---

💡 You can make Copilot smarter by setting up custom instructions, customizing its development environment and configuring Model Context Protocol (MCP) servers. Learn more [Copilot coding agent tips](https://gh.io/copilot-coding-agent-tips) in the docs.
```

---

## 📁 Files Changed

lib/primer/view_components/linters/migrations/iconbutton_component.rb|lib/primer/view_components/linters/migrations/truncate_component.rb|lib/rubocop/cop/primer/base_cop.rb|lib/rubocop/cop/primer/component_name_migration.rb|lib/rubocop/cop/primer/no_tag_memoize.rb|lib/rubocop/cop/primer/primer_octicon.rb|test/lib/cop_test_case.rb|lib/rubocop/cop/primer/deprecated_arguments.rb|lib/rubocop/cop/primer/deprecated_button_arguments.rb|lib/rubocop/cop/primer/deprecated_label_schemes.rb|lib/rubocop/cop/primer/deprecated_label_variants.rb|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/select_panel/default/light.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/select_panel/list_of_links/dark_colorblind.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/select_panel/list_of_links/light_colorblind.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/select_panel/multiselect_form/dark_colorblind.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/select_panel/no_values/dark_dimmed.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/select_panel/no_values/dark_high_contrast.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/select_panel/no_values/light_high_contrast.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/select_panel/single_select/light_colorblind.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/select_panel/single_select_form/light_high_contrast.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/select_panel/with_avatar_items/dark_dimmed.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/select_panel/with_avatar_items/light_colorblind.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/select_panel/with_dynamic_label/dark_dimmed.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/select_panel/with_dynamic_label/light.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/select_panel/with_dynamic_label_and_aria_prefix/dark_dimmed.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/select_panel/with_subtitle/dark.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/select_panel/with_trailing_icons/dark.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/select_panel/with_trailing_icons/dark_colorblind.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/select_panel/with_trailing_icons/light_high_contrast.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_bar/default/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_bar/default/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_list/default/aria-snapshot.yml|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_list/default/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_list/default/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_list/heading/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_list/heading/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_list/item_active/aria-snapshot.yml|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_list/item_active/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_list/item_active/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_list/item_danger/aria-snapshot.yml|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_list/item_danger/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_list/item_danger/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_list/item_default/aria-snapshot.yml|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_list/item_default/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_list/item_default/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_list/item_disabled/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_list/item_disabled/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_list/item_leading_trailing_visual/aria-snapshot.yml|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_list/item_leading_trailing_visual/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_list/item_leading_trailing_visual/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_list/item_trailing_action/aria-snapshot.yml|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_list/item_trailing_action/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_list/item_trailing_action/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_list/item_with_description/aria-snapshot.yml|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_list/item_with_description/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_list/item_with_description/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_list/item_with_description_inline/aria-snapshot.yml|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_list/item_with_description_inline/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_list/item_with_description_inline/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_list/long_label_with_tooltip/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_list/long_label_with_tooltip/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_menu/default/dark.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_menu/default/dark_colorblind.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_menu/default/dark_dimmed.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_menu/default/dark_high_contrast.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_menu/default/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_menu/default/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_menu/default/light.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_menu/default/light_colorblind.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_menu/default/light_high_contrast.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_menu/multiple_selected_items/dark.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_menu/multiple_selected_items/dark_colorblind.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_menu/multiple_selected_items/dark_dimmed.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_menu/multiple_selected_items/dark_high_contrast.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_menu/multiple_selected_items/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_menu/multiple_selected_items/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_menu/multiple_selected_items/light.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_menu/multiple_selected_items/light_colorblind.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_menu/multiple_selected_items/light_high_contrast.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_menu/single_select_with_internal_label/dark.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_menu/single_select_with_internal_label/dark_colorblind.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_menu/single_select_with_internal_label/dark_dimmed.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_menu/single_select_with_internal_label/dark_high_contrast.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_menu/single_select_with_internal_label/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_menu/single_select_with_internal_label/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_menu/single_select_with_internal_label/light.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_menu/single_select_with_internal_label/light_colorblind.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_menu/single_select_with_internal_label/light_high_contrast.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_menu/single_selected_item/dark.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_menu/single_selected_item/dark_colorblind.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_menu/single_selected_item/dark_dimmed.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_menu/single_selected_item/dark_high_contrast.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_menu/single_selected_item/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_menu/single_selected_item/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_menu/single_selected_item/light.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_menu/single_selected_item/light_colorblind.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_menu/single_selected_item/light_high_contrast.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_menu/wide/dark.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_menu/wide/dark_colorblind.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_menu/wide/dark_dimmed.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_menu/wide/dark_high_contrast.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_menu/wide/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_menu/wide/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_menu/wide/light.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_menu/wide/light_colorblind.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_menu/wide/light_high_contrast.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_menu/with_groups/dark.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_menu/with_groups/dark_colorblind.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_menu/with_groups/dark_dimmed.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_menu/with_groups/dark_high_contrast.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_menu/with_groups/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_menu/with_groups/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_menu/with_groups/light.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_menu/with_groups/light_colorblind.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_menu/with_groups/light_high_contrast.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_menu/with_items_and_groups/dark.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_menu/with_items_and_groups/dark_colorblind.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_menu/with_items_and_groups/dark_dimmed.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_menu/with_items_and_groups/dark_high_contrast.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_menu/with_items_and_groups/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_menu/with_items_and_groups/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_menu/with_items_and_groups/light.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_menu/with_items_and_groups/light_colorblind.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/action_menu/with_items_and_groups/light_high_contrast.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/auto_complete/default/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/auto_complete/default/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/banner/dismissible/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/banner/dismissible/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/banner/full_width/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/banner/full_width/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/banner/scheme_danger/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/banner/scheme_danger/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/banner/scheme_default/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/banner/scheme_default/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/banner/scheme_success/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/banner/scheme_success/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/banner/scheme_upsell/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/banner/scheme_upsell/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/banner/scheme_warning/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/banner/scheme_warning/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/banner/with_action_button/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/banner/with_action_button/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/banner/with_action_content/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/banner/with_action_content/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/button_marketing/scheme_default/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/button_marketing/scheme_default/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/button_marketing/sizes_default/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/button_marketing/sizes_default/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/check_box/with_caption/aria-snapshot.yml|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/check_box/with_caption/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/check_box/with_caption/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/check_box_group/with_caption/aria-snapshot.yml|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/check_box_group/with_caption/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/check_box_group/with_caption/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dialog/default/dark.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dialog/default/dark_colorblind.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dialog/default/dark_dimmed.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dialog/default/dark_high_contrast.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dialog/default/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dialog/default/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dialog/default/light.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dialog/default/light_colorblind.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dialog/default/light_high_contrast.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dialog/dialog_inside_overlay/dark.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dialog/dialog_inside_overlay/dark_colorblind.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dialog/dialog_inside_overlay/dark_dimmed.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dialog/dialog_inside_overlay/dark_high_contrast.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dialog/dialog_inside_overlay/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dialog/dialog_inside_overlay/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dialog/dialog_inside_overlay/light.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dialog/dialog_inside_overlay/light_colorblind.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dialog/dialog_inside_overlay/light_high_contrast.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dialog/initally_open/dark.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dialog/initally_open/dark_colorblind.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dialog/initally_open/dark_dimmed.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dialog/initally_open/dark_high_contrast.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dialog/initally_open/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dialog/initally_open/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dialog/initally_open/light.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dialog/initally_open/light_colorblind.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dialog/initally_open/light_high_contrast.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dialog/left_side/dark.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dialog/left_side/dark_colorblind.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dialog/left_side/dark_dimmed.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dialog/left_side/dark_high_contrast.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dialog/left_side/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dialog/left_side/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dialog/left_side/light.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dialog/left_side/light_colorblind.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dialog/left_side/light_high_contrast.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dialog/right_side/dark.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dialog/right_side/dark_colorblind.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dialog/right_side/dark_dimmed.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dialog/right_side/dark_high_contrast.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dialog/right_side/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dialog/right_side/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dialog/right_side/light.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dialog/right_side/light_colorblind.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dialog/right_side/light_high_contrast.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dialog/scroll_container/dark.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dialog/scroll_container/dark_colorblind.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dialog/scroll_container/dark_dimmed.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dialog/scroll_container/dark_high_contrast.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dialog/scroll_container/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dialog/scroll_container/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dialog/scroll_container/light.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dialog/scroll_container/light_colorblind.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dialog/scroll_container/light_high_contrast.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dialog/with_auto_complete/dark.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dialog/with_auto_complete/dark_colorblind.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dialog/with_auto_complete/dark_dimmed.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dialog/with_auto_complete/dark_high_contrast.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dialog/with_auto_complete/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dialog/with_auto_complete/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dialog/with_auto_complete/light.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dialog/with_auto_complete/light_colorblind.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dialog/with_auto_complete/light_high_contrast.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dropdown/default/dark.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dropdown/default/dark_colorblind.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dropdown/default/dark_dimmed.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dropdown/default/dark_high_contrast.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dropdown/default/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dropdown/default/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dropdown/default/light.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dropdown/default/light_colorblind.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/dropdown/default/light_high_contrast.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/hellip_button/default/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/hellip_button/default/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/hidden_text_expander/default/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/hidden_text_expander/default/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/layout/default/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/layout/default/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/layout/gutter_none/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/layout/gutter_none/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/layout/sidebar_col_placement_start/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/layout/sidebar_col_placement_start/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/layout/sidebar_width_narrow/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/layout/sidebar_width_narrow/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/menu/default/aria-snapshot.yml|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/menu/default/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/menu/default/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/multi_input/default/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/multi_input/default/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/multi_input/disabled/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/multi_input/disabled/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/multi_input/visually_hide_label/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/multi_input/visually_hide_label/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/multi_input/with_caption/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/multi_input/with_caption/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/octicon_symbols/default/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/octicon_symbols/default/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/radio_button/checked/aria-snapshot.yml|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/radio_button/checked/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/radio_button/checked/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/radio_button/default/aria-snapshot.yml|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/radio_button/default/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/radio_button/default/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/radio_button/disabled/aria-snapshot.yml|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/radio_button/disabled/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/radio_button/disabled/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/radio_button/visually_hide_label/aria-snapshot.yml|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/radio_button/visually_hide_label/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/radio_button/visually_hide_label/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/radio_button/with_caption/aria-snapshot.yml|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/radio_button/with_caption/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/radio_button/with_caption/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/radio_button_group/default/aria-snapshot.yml|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/radio_button_group/default/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/radio_button_group/default/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/radio_button_group/invalid/aria-snapshot.yml|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/radio_button_group/invalid/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/radio_button_group/invalid/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/radio_button_group/with_caption/aria-snapshot.yml|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/radio_button_group/with_caption/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/radio_button_group/with_caption/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/segmented_control/default/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/segmented_control/default/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/segmented_control/full_width_medium/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/segmented_control/full_width_medium/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/segmented_control/full_width_small/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/segmented_control/full_width_small/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/segmented_control/icon_only_medium/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/segmented_control/icon_only_medium/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/segmented_control/icon_only_small/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/segmented_control/icon_only_small/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/segmented_control/icons_and_text_medium/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/segmented_control/icons_and_text_medium/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/segmented_control/icons_and_text_small/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/segmented_control/icons_and_text_small/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/segmented_control/trailing_label_width_medium/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/segmented_control/trailing_label_width_medium/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/segmented_control/trailing_label_width_small/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/segmented_control/trailing_label_width_small/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/segmented_control/with_label_and_caption/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/segmented_control/with_label_and_caption/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/segmented_control/with_link_as_tag/aria-snapshot.yml|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/segmented_control/with_link_as_tag/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/segmented_control/with_link_as_tag/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/segmented_control/with_subhead_actions/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/segmented_control/with_subhead_actions/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/select/disabled/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/select/disabled/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/select/full_width/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/select/full_width/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/select/invalid/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/select/invalid/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/select/not_full_width/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/select/not_full_width/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/select/visually_hide_label/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/select/visually_hide_label/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/select/with_caption/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/select/with_caption/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/select/with_validation_message/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/select/with_validation_message/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/select_panel/custom_loading_description/dark.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/select_panel/custom_loading_description/dark_colorblind.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/select_panel/custom_loading_description/dark_dimmed.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/select_panel/custom_loading_description/dark_high_contrast.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/select_panel/custom_loading_description/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/select_panel/custom_loading_description/focused.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/select_panel/custom_loading_description/light.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/select_panel/custom_loading_description/light_colorblind.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/select_panel/custom_loading_description/light_high_contrast.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/select_panel/custom_loading_label/dark.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/select_panel/custom_loading_label/dark_colorblind.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/select_panel/custom_loading_label/dark_dimmed.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/select_panel/custom_loading_label/dark_high_contrast.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/select_panel/custom_loading_label/default.png|.playwright/screenshots/snapshots.test.ts-snapshots/primer/alpha/select_panel/custom_loading_label/focused.png|.changeset/neat-taxis-remain.md|.gitignore|Gemfile|Gemfile.lock|lib/primer/accessibility.rb|.changeset/brown-readers-hug.md|.changeset/metal-lies-kneel.md|.changeset/new-ravens-unite.md|.changeset/tiny-rings-drive.md|.github/workflows/release.yml|CHANGELOG.md|app/lib/primer/forms/acts_as_component.rb|demo/Gemfile.lock|demo/config/initializers/custom_inputs.rb|lib/primer/view_components/version.rb|package-lock.json|package.json

---

## 🔧 Code Patches (Full Diffs)

@@ -4,7 +4,7 @@ module RuboCop
   module Cop
     module Migrations
       # Lint and autocorrect deprecated IconButton
-      class IconButtonComponent < RuboCop::Cop::Cop
+      class IconButtonComponent < RuboCop::Cop::Base
         INVALID_MESSAGE = <<~STR
           `Primer::IconButton` is deprecated. Please use `Primer::Beta::IconButton` instead.
         STR
---FILE---
@@ -4,7 +4,7 @@ module RuboCop
   module Cop
     module Migrations
       # Lint & autocorrect Truncate components
-      class TruncateComponent < RuboCop::Cop::Cop
+      class TruncateComponent < RuboCop::Cop::Base
         INVALID_MESSAGE = <<~STR
           `Primer::Truncate` is deprecated. Please use `Primer::Beta::Truncate` instead!
         STR
---FILE---
@@ -8,7 +8,7 @@ module RuboCop
   module Cop
     module Primer
       # :nodoc:
-      class BaseCop < RuboCop::Cop::Cop
+      class BaseCop < RuboCop::Cop::Base
         # We only verify SystemArguments if it's a `.new` call on a component or
         # a ViewHeleper call.
         def valid_node?(node)
---FILE---
@@ -15,20 +15,19 @@ module Primer
       # good
       # Primer::Beta::ComponentName.new()
       class ComponentNameMigration < BaseCop
+        extend AutoCorrector
+
         def on_send(node)
           return unless node.method_name == :new && !node.receiver.nil? && ::Primer::Deprecations.deprecated?(node.receiver.const_name)
 
           message = ::Primer::Deprecations.deprecation_message(node.receiver.const_name)
-          add_offense(node.receiver, message: message)
-        end
-
-        def autocorrect(node)
-          lambda do |corrector|
-            component_name = node.const_name
-            return unless ::Primer::Deprecations.correctable?(component_name)
+          
+          add_offense(node.receiver, message: message) do |corrector|
+            component_name = node.receiver.const_name
+            next unless ::Primer::Deprecations.correctable?(component_name)
 
             replacement = ::Primer::Deprecations.replacement(component_name)
-            corrector.replace(node, replacement) if replacement.present?
+            corrector.replace(node.receiver, replacement) if replacement.present?
           end
         end
       end
---FILE---
@@ -16,7 +16,7 @@ module Primer
       #
       # good
       # @system_arguments[:tag] = :h2
-      class NoTagMemoize < RuboCop::Cop::Cop
+      class NoTagMemoize < RuboCop::Cop::Base
         INVALID_MESSAGE = <<~STR
           Avoid `[:tag] ||=`. Instead, try one of the following:
             - Don't allow consumers to update the tag by having a fixed tag (e.g. `system_arguments[:tag] = :div`)
---FILE---
@@ -22,7 +22,7 @@ module Primer
       # primer_octicon(:"icon-with-daashes")
       # primer_octicon(@ivar)
       # primer_octicon(condition > "icon" : "other-icon")
-      class PrimerOcticon < RuboCop::Cop::Cop
+      class PrimerOcticon < RuboCop::Cop::Base
         INVALID_MESSAGE = <<~STR
           Replace the octicon helper with primer_octicon. See https://primer.style/view-components/components/octicon for details.
         STR
---FILE---
@@ -20,7 +20,12 @@ def setup
   def investigate(cop, src, filename = nil)
     processed_source = processed_source(src, filename)
     commissioner = RuboCop::Cop::Commissioner.new([cop], [], raise_error: true)
-    commissioner.investigate(processed_source)
+    result = commissioner.investigate(processed_source)
+    # Store offenses in the cop for backward compatibility with existing tests
+    def cop.offenses
+      @offenses ||= []
+    end
+    cop.instance_variable_set(:@offenses, result.offenses)
     commissioner
   end
 
---FILE---
@@ -5,6 +5,7 @@ module Cop
     module Migrations
       # Lint and autocorrect deprecated IconButton
       class IconButtonComponent < RuboCop::Cop::Base
+        extend AutoCorrector
         INVALID_MESSAGE = <<~STR
           `Primer::IconButton` is deprecated. Please use `Primer::Beta::IconButton` instead.
         STR
@@ -20,13 +21,9 @@ class IconButtonComponent < RuboCop::Cop::Base
         def on_send(node)
           return unless icon_button(node)
 
-          add_offense(node, message: INVALID_MESSAGE)
-        end
-
-        def autocorrect(node)
-          return if hash_with_box_value?(node.arguments.first)
+          add_offense(node, message: INVALID_MESSAGE) do |corrector|
+            next if hash_with_box_value?(node.arguments.first)
 
-          lambda do |corrector|
             corrector.replace(icon_button(node), "Primer::Beta::IconButton")
           end
         end
---FILE---
@@ -5,6 +5,7 @@ module Cop
     module Migrations
       # Lint & autocorrect Truncate components
       class TruncateComponent < RuboCop::Cop::Base
+        extend AutoCorrector
         INVALID_MESSAGE = <<~STR
           `Primer::Truncate` is deprecated. Please use `Primer::Beta::Truncate` instead!
         STR
@@ -24,13 +25,9 @@ class TruncateComponent < RuboCop::Cop::Base
         def on_send(node)
           return unless truncate_component(node)
 
-          add_offense(node, message: INVALID_MESSAGE)
-        end
-
-        def autocorrect(node)
-          return if hash_with_inline_value?(node.arguments.first)
+          add_offense(node, message: INVALID_MESSAGE) do |corrector|
+            next if hash_with_inline_value?(node.arguments.first)
 
-          lambda do |corrector|
             if node.arguments.first.nil? == false
               corrector.replace(node.children.first, "Primer::Beta::Truncate")
               corrector.insert_after(node.arguments.first, ", tag: :div") unless truncate_with_tag?(node.arguments.first)
---FILE---
@@ -14,6 +14,7 @@ module Primer
       # good
       # Component.new(foo: :bar)
       class DeprecatedArguments < BaseCop
+        extend AutoCorrector
         INVALID_MESSAGE = <<~STR
           Avoid using deprecated arguments: https://primer.style/view-components/deprecated.
         STR
@@ -283,17 +284,15 @@ def on_send(node)
             key, value = extract_kv_from(pair)
             next unless DEPRECATED.key?(key) && DEPRECATED[key].key?(value)
 
-            add_offense(pair, message: INVALID_MESSAGE)
+            add_offense(pair, message: INVALID_MESSAGE) do |corrector|
+              key, value = extract_kv_from(pair)
+              replacement = DEPRECATED[key][value]
+              corrector.replace(pair, replacement) if replacement.present?
+            end
           end
         end
 
-        def autocorrect(node)
-          lambda do |corrector|
-            key, value = extract_kv_from(node)
-            replacement = DEPRECATED[key][value]
-            corrector.replace(node, replacement) if replacement.present?
-          end
-        end
+
 
         def extract_kv_from(pair)
           key = pair.key.value
---FILE---
@@ -14,6 +14,7 @@ module Primer
       # good
       # ButtonComponent.new(size: :small)
       class DeprecatedButtonArguments < BaseCop
+        extend AutoCorrector
         INVALID_MESSAGE = <<~STR
           `variant` is deprecated. Use `size` instead.
         STR
@@ -37,14 +38,12 @@ def on_send(node)
 
           return if pair.nil?
 
-          add_offense(pair.key, message: INVALID_MESSAGE)
-        end
-
-        def autocorrect(node)
-          lambda do |corrector|
-            corrector.replace(node, DEPRECATIONS[node.value])
+          add_offense(pair.key, message: INVALID_MESSAGE) do |corrector|
+            corrector.replace(pair.key, DEPRECATIONS[pair.key.value])
           end
         end
+
+
       end
     end
   end
---FILE---
@@ -14,6 +14,7 @@ module Primer
       # good
       # Primer::Beta::Label.new(scheme: :accent)
       class DeprecatedLabelSchemes < BaseCop
+        extend AutoCorrector
         INVALID_MESSAGE = <<~STR
           Avoid using deprecated schemes: https://primer.style/view-components/deprecated#labelcomponent.
         STR
@@ -44,16 +45,14 @@ def on_send(node)
 
             next unless DEPRECATIONS.key?(value)
 
-            add_offense(pair.value, message: INVALID_MESSAGE)
+            add_offense(pair.value, message: INVALID_MESSAGE) do |corrector|
+              replacement = DEPRECATIONS[pair.value.value.to_sym]
+              corrector.replace(pair.value, replacement)
+            end
           end
         end
 
-        def autocorrect(node)
-          lambda do |corrector|
-            replacement = DEPRECATIONS[node.value.to_sym]
-            corrector.replace(node, replacement)
-          end
-        end
+
 
         private
 
---FILE---
@@ -20,6 +20,7 @@ module Primer
       # good
       # Primer::Beta::Label.new(inline: true)
       class DeprecatedLabelVariants < BaseCop
+        extend AutoCorrector
         def on_send(node)
           return unless label_node?(node)
           return unless node.arguments?
@@ -37,26 +38,18 @@ def on_send(node)
 
             case pair.value.value
             when :large, "large"
-              add_offense(pair, message: "Avoid using `variant: :large` with `LabelComponent`. Use `size: :large` instead.")
+              add_offense(pair, message: "Avoid using `variant: :large` with `LabelComponent`. Use `size: :large` instead.") do |corrector|
+                corrector.replace(pair, "size: :large")
+              end
             when :inline, "inline"
-              add_offense(pair, message: "Avoid using `variant: :inline` with `LabelComponent`. Use `inline: true` instead.")
+              add_offense(pair, message: "Avoid using `variant: :inline` with `LabelComponent`. Use `inline: true` instead.") do |corrector|
+                corrector.replace(pair, "inline: true")
+              end
             end
           end
         end
 
-        def autocorrect(node)
-          lambda do |corrector|
-            replacement =
-              case node.value.value
-              when :large, "large"
-                "size: :large"
-              when :inline, "inline"
-                "inline: true"
-              end
 
-            corrector.replace(node, replacement)
-          end
-        end
 
         private
 
---FILE---
@@ -23,6 +23,7 @@ module Primer
       # primer_octicon(@ivar)
       # primer_octicon(condition > "icon" : "other-icon")
       class PrimerOcticon < RuboCop::Cop::Base
+        extend AutoCorrector
         INVALID_MESSAGE = <<~STR
           Replace the octicon helper with primer_octicon. See https://primer.style/view-components/components/octicon for details.
         STR
@@ -65,11 +66,7 @@ def on_send(node)
             return if invalid_classes.present?
           end
 
-          add_offense(node, message: INVALID_MESSAGE)
-        end
-
-        def autocorrect(node)
-          lambda do |corrector|
+          add_offense(node, message: INVALID_MESSAGE) do |corrector|
             kwargs = kwargs(node)
 
             # Converting arguments for the component
@@ -86,6 +83,8 @@ def autocorrect(node)
           end
         end
 
+
+
         private
 
         def transform_sizes(kwargs)
---FILE---
@@ -1,11 +1,8 @@
 - heading "Action List" [level=3]
 - list "Action List":
   - listitem:
-    - link "Item one":
-      - /url: /
+    - link "Item one"
   - listitem:
-    - link "Item two":
-      - /url: /
+    - link "Item two"
   - listitem:
-    - link "Item three":
-      - /url: /
\ No newline at end of file
+    - link "Item three"
\ No newline at end of file
---FILE---
@@ -1,4 +1,3 @@
 - list "List heading":
   - listitem:
-    - link "Active item":
-      - /url: /
\ No newline at end of file
+    - link "Active item"
\ No newline at end of file
---FILE---
@@ -1,4 +1,3 @@
 - list "List heading":
   - listitem:
-    - link "Danger item":
-      - /url: /
\ No newline at end of file
+    - link "Danger item"
\ No newline at end of file
---FILE---
@@ -1,4 +1,3 @@
 - list "List heading":
   - listitem:
-    - link "Default item":
-      - /url: /
\ No newline at end of file
+    - link "Default item"
\ No newline at end of file
---FILE---
@@ -1,4 +1,3 @@
 - list "List heading":
   - listitem:
-    - link "Item with trailing visual":
-      - /url: /
\ No newline at end of file
+    - link "Item with trailing visual"
\ No newline at end of file
---FILE---
@@ -1,5 +1,4 @@
 - list "List heading":
   - listitem:
-    - link "Default item":
-      - /url: /
+    - link "Default item"
     - button "Button tooltip"
\ No newline at end of file
---FILE---
@@ -1,4 +1,3 @@
 - list "List heading":
   - listitem:
-    - link "Default item This is a description":
-      - /url: /
\ No newline at end of file
+    - link "Default item This is a description"
\ No newline at end of file
---FILE---
@@ -1,4 +1,3 @@
 - list "List heading":
   - listitem:
-    - link "Default item This is a description":
-      - /url: /
\ No newline at end of file
+    - link "Default item This is a description"
\ No newline at end of file
---FILE---
@@ -1,2 +1,2 @@
-- checkbox "Jean-Luc Picard"
+- checkbox "Jean-Luc Picard": "1"
 - text: Jean-Luc Picard With a caption
\ No newline at end of file
---FILE---
@@ -1,10 +1,10 @@
 - group "I would go into battle with:":
   - text: "I would go into battle with: With a caption"
-  - checkbox "Jean-Luc Picard"
+  - checkbox "Jean-Luc Picard": picard1
   - text: Jean-Luc Picard
-  - checkbox "Hikaru Sulu"
+  - checkbox "Hikaru Sulu": sulu1
   - text: Hikaru Sulu
-  - checkbox "Kathryn Janeway"
+  - checkbox "Kathryn Janeway": janeway1
   - text: Kathryn Janeway
-  - checkbox "Benjamin Sisko"
+  - checkbox "Benjamin Sisko": sisko1
   - text: Benjamin Sisko
\ No newline at end of file
---FILE---
@@ -1,8 +1,5 @@
 - navigation:
   - heading "Heading" [level=2]
-  - link "Item 1":
-    - /url: "#url"
-  - link "With Icon":
-    - /url: "#url"
-  - link "With Icon and Counter 25":
-    - /url: "#url"
\ No newline at end of file
+  - link "Item 1"
+  - link "With Icon"
+  - link "With Icon and Counter 25"
\ No newline at end of file
---FILE---
@@ -1,2 +1,2 @@
-- radio "Battlestar Galactica" [checked]
+- radio "Battlestar Galactica" [checked]: bsg2
 - text: Battlestar Galactica
\ No newline at end of file
---FILE---
@@ -1,2 +1,2 @@
-- radio "Battlestar Galactica"
+- radio "Battlestar Galactica": bsg
 - text: Battlestar Galactica
\ No newline at end of file
---FILE---
@@ -1,2 +1,2 @@
-- radio "Battlestar Galactica" [disabled]
+- radio "Battlestar Galactica" [disabled]: bsg4
 - text: Battlestar Galactica
\ No newline at end of file
---FILE---
@@ -1,2 +1,2 @@
-- radio "Battlestar Galactica"
+- radio "Battlestar Galactica": bsg2
 - text: Battlestar Galactica
\ No newline at end of file
---FILE---
@@ -1,2 +1,2 @@
-- radio "Battlestar Galactica"
+- radio "Battlestar Galactica": bsg1
 - text: Battlestar Galactica With a caption
\ No newline at end of file
---FILE---
@@ -1,8 +1,8 @@
 - 'radiogroup "Question: what kind of bear is best?"':
   - text: "Question: what kind of bear is best?"
-  - radio "Bears"
+  - radio "Bears": bears
   - text: Bears
-  - radio "Beets"
+  - radio "Beets": beets
   - text: Beets
-  - radio "Battlestar Galactica"
+  - radio "Battlestar Galactica": bsg
   - text: Battlestar Galactica
\ No newline at end of file
---FILE---
@@ -1,9 +1,9 @@
 - 'radiogroup "Question: what kind of bear is best?"':
   - text: "Question: what kind of bear is best?"
-  - radio "Bears"
+  - radio "Bears": bears
   - text: Bears
-  - radio "Beets"
+  - radio "Beets": beets
   - text: Beets
-  - radio "Battlestar Galactica"
+  - radio "Battlestar Galactica": bsg
   - text: Battlestar Galactica
 - text: Please select an option
\ No newline at end of file
---FILE---
@@ -1,8 +1,8 @@
 - 'radiogroup "Question: what kind of bear is best?"':
   - text: "Question: what kind of bear is best? With a caption"
-  - radio "Bears"
+  - radio "Bears": bears1
   - text: Bears
-  - radio "Beets"
+  - radio "Beets": beets1
   - text: Beets
-  - radio "Battlestar Galactica"
+  - radio "Battlestar Galactica": bsg1
   - text: Battlestar Galactica
\ No newline at end of file
---FILE---
@@ -1,10 +1,7 @@
 - list "File view":
   - listitem:
-    - link "Preview":
-      - /url: "#"
+    - link "Preview"
   - listitem:
-    - link "Raw":
-      - /url: "#"
+    - link "Raw"
   - listitem:
-    - link "Blame":
-      - /url: "#"
\ No newline at end of file
+    - link "Blame"
\ No newline at end of file
---FILE---
@@ -0,0 +1,5 @@
+---
+"@primer/view-components": patch
+---
+
+Upgrade RuboCop cops to v1 API
---FILE---
@@ -54,3 +54,4 @@ demo/public/vite-test/
 demo/public/vite-dev/
 demo/public/vite/
 demo/app/assets/builds/
+File::NULL
---FILE---
@@ -54,13 +54,13 @@ group :development do
   gem "capybara", "~> 3.40.0"
   gem "cuprite", "~> 0.15"
   gem "debug"
-  gem "erb_lint", "~> 0.6"
-  gem "erblint-github", "~> 1.0"
+  gem "erb_lint", "~> 0.9"
+  gem "erblint-github", "~> 1.0.1"
   gem "listen", "~> 3.9"
   gem "matrix", "~> 0.4.2"
   gem "mocha"
   gem "rubocop"
-  gem "rubocop-github", "~> 0.20.0"
+  gem "rubocop-github", "~> 0.23.0"
   gem "rubocop-performance"
   gem "rubocop-rails"
   gem "rubocop-rails-accessibility", "~> 1.0"
---FILE---
@@ -89,7 +89,7 @@ GEM
     docile (1.4.1)
     drb (2.2.1)
     dry-cli (1.2.0)
-    erb_lint (0.6.0)
+    erb_lint (0.9.0)
       activesupport
       better_html (>= 2.0.1)
       parser (>= 2.7.1.4)
@@ -224,10 +224,10 @@ GEM
     rubocop-ast (1.44.1)
       parser (>= 3.3.7.2)
       prism (~> 1.4)
-    rubocop-github (0.20.0)
-      rubocop (>= 1.37)
-      rubocop-performance (>= 1.15)
-      rubocop-rails (>= 2.17)
+    rubocop-github (0.23.0)
+      rubocop (>= 1.72)
+      rubocop-performance (>= 1.24)
+      rubocop-rails (>= 2.23)
     rubocop-performance (1.25.0)
       lint_roller (~> 1.1)
       rubocop (>= 1.75.0, < 2.0)
@@ -323,8 +323,8 @@ DEPENDENCIES
   cssbundling-rails (~> 1.4)
   cuprite (~> 0.15)
   debug
-  erb_lint (~> 0.6)
-  erblint-github (~> 1.0)
+  erb_lint (~> 0.9)
+  erblint-github (~> 1.0.1)
   kramdown (~> 2.5)
   listen (~> 3.9)
   lookbook (~> 2.3.9)
@@ -336,7 +336,7 @@ DEPENDENCIES
   railties (= 8.0.2)
   rake (~> 13.2)
   rubocop
-  rubocop-github (~> 0.20.0)
+  rubocop-github (~> 0.23.0)
   rubocop-performance
   rubocop-rails
   rubocop-rails-accessibility (~> 1.0)
---FILE---
@@ -46,7 +46,7 @@ GEM
     allocation_stats (0.1.5)
     ansi (1.5.0)
     ast (2.4.3)
-    base64 (0.2.0)
+    base64 (0.3.0)
     benchmark (0.4.1)
     benchmark-ips (2.14.0)
     better_html (2.1.1)
@@ -56,7 +56,7 @@ GEM
       erubi (~> 1.4)
       parser (>= 2.4)
       smart_properties
-    bigdecimal (3.1.9)
+    bigdecimal (3.2.2)
     bootsnap (1.18.6)
       msgpack (~> 1.2)
     builder (3.3.0)
@@ -87,7 +87,7 @@ GEM
       irb (~> 1.10)
       reline (>= 0.3.8)
     docile (1.4.1)
-    drb (2.2.1)
+    drb (2.2.3)
     dry-cli (1.2.0)
     erb_lint (0.9.0)
       activesupport
@@ -169,7 +169,7 @@ GEM
     puma (6.6.0)
       nio4r (~> 2.0)
     racc (1.8.1)
-    rack (3.1.15)
+    rack (3.1.16)
     rack-cors (3.0.0)
       logger
       rack (>= 3.0.14)
@@ -210,18 +210,18 @@ GEM
       io-console (~> 0.5)
     rexml (3.4.1)
     rouge (4.5.2)
-    rubocop (1.75.8)
+    rubocop (1.76.0)
       json (~> 2.3)
       language_server-protocol (~> 3.17.0.2)
       lint_roller (~> 1.1.0)
       parallel (~> 1.10)
       parser (>= 3.3.0.2)
       rainbow (>= 2.2.2, < 4.0)
       regexp_parser (>= 2.9.3, < 3.0)
-      rubocop-ast (>= 1.44.0, < 2.0)
+      rubocop-ast (>= 1.45.0, < 2.0)
       ruby-progressbar (~> 1.7)
       unicode-display_width (>= 2.4.0, < 4.0)
-    rubocop-ast (1.44.1)
+    rubocop-ast (1.45.0)
       parser (>= 3.3.7.2)
       prism (~> 1.4)
     rubocop-github (0.23.0)
@@ -232,11 +232,12 @@ GEM
       lint_roller (~> 1.1)
       rubocop (>= 1.75.0, < 2.0)
       rubocop-ast (>= 1.38.0, < 2.0)
-    rubocop-rails (2.25.0)
+    rubocop-rails (2.32.0)
       activesupport (>= 4.2.0)
+      lint_roller (~> 1.1)
       rack (>= 1.1)
-      rubocop (>= 1.33.0, < 2.0)
-      rubocop-ast (>= 1.31.1, < 2.0)
+      rubocop (>= 1.75.0, < 2.0)
+      rubocop-ast (>= 1.44.0, < 2.0)
     rubocop-rails-accessibility (1.0.1)
       rubocop (>= 1.0.0)
     ruby-progressbar (1.13.0)
---FILE---
@@ -60,7 +60,7 @@ group :development do
   gem "matrix", "~> 0.4.2"
   gem "mocha"
   gem "rubocop"
-  gem "rubocop-github", "~> 0.23.0"
+  gem "rubocop-github", "~> 0.25.0"
   gem "rubocop-performance"
   gem "rubocop-rails"
   gem "rubocop-rails-accessibility", "~> 1.0"
---FILE---
@@ -224,7 +224,7 @@ GEM
     rubocop-ast (1.45.0)
       parser (>= 3.3.7.2)
       prism (~> 1.4)
-    rubocop-github (0.23.0)
+    rubocop-github (0.25.0)
       rubocop (>= 1.72)
       rubocop-performance (>= 1.24)
       rubocop-rails (>= 2.23)
@@ -337,7 +337,7 @@ DEPENDENCIES
   railties (= 8.0.2)
   rake (~> 13.2)
   rubocop
-  rubocop-github (~> 0.23.0)
+  rubocop-github (~> 0.25.0)
   rubocop-performance
   rubocop-rails
   rubocop-rails-accessibility (~> 1.0)
---FILE---
@@ -37,7 +37,10 @@ module Accessibility
       }
     }.freeze
 
+    # rubocop:disable Style/ClassMethodsDefinitions
     class << self
+    # rubocop:enable Style/ClassMethodsDefinitions
+
       def ignore_preview?(preview_class)
         IGNORED_PREVIEWS.include?(preview_class)
       end
---FILE---
@@ -1,5 +0,0 @@
----
-"@primer/view-components": patch
----
-
-Update test allocations to match latest ViewComponent alpha release.
---FILE---
@@ -0,0 +1,5 @@
+---
+"@primer/view-components": patch
+---
+
+Replace deprecated lookbook helper define_param_input with add_input_type
---FILE---
@@ -1,5 +0,0 @@
----
-"@primer/view-components": patch
----
-
-Provide default id for clear button in text fields
---FILE---
@@ -1,5 +0,0 @@
----
-"@primer/view-components": patch
----
-
-Bump primitives + update snapshots
---FILE---
@@ -45,7 +45,7 @@ jobs:
 
       - name: Create release pull request or publish to npm
         id: changesets
-        uses: changesets/action@v1
+        uses: changesets/action@v1.4.10
         with:
           title: Release Tracking
           version: npm run changeset:version
---FILE---
@@ -1,5 +1,15 @@
 # CHANGELOG
 
+## 0.43.2
+
+### Patch Changes
+
+- [#3498](https://github.com/primer/view_components/pull/3498) [`e9a4a60`](https://github.com/primer/view_components/commit/e9a4a6030a16a4622069884bd5d4c8fe49812d9b) Thanks [@joelhawksley](https://github.com/joelhawksley)! - Update test allocations to match latest ViewComponent alpha release.
+
+- [#3483](https://github.com/primer/view_components/pull/3483) [`1165454`](https://github.com/primer/view_components/commit/11654544e90cfe17603d8f6fc2b4f1256e82a846) Thanks [@HDinger](https://github.com/HDinger)! - Provide default id for clear button in text fields
+
+- [#3475](https://github.com/primer/view_components/pull/3475) [`28532ae`](https://github.com/primer/view_components/commit/28532ae61c62adb8afe199be01302d0cb2485fec) Thanks [@langermank](https://github.com/langermank)! - Bump primitives + update snapshots
+
 ## 0.43.1
 
 ### Patch Changes
---FILE---
@@ -1,7 +1,7 @@
 PATH
   remote: .
   specs:
-    primer_view_components (0.43.1)
+    primer_view_components (0.43.2)
       actionview (>= 7.1.0)
       activesupport (>= 7.1.0)
       octicons (>= 18.0.0)
---FILE---
@@ -71,8 +71,6 @@ def base_template_path
 
         if base_path
           @base_template_path = File.dirname(base_path)
-        else
-          warn "Could not identify the template for #{self}"
         end
       end
 
---FILE---
@@ -1,7 +1,7 @@
 PATH
   remote: ..
   specs:
-    primer_view_components (0.43.1)
+    primer_view_components (0.43.2)
       actionview (>= 7.1.0)
       activesupport (>= 7.1.0)
       octicons (>= 18.0.0)
@@ -270,7 +270,7 @@ GEM
     puma (6.6.0)
       nio4r (~> 2.0)
     racc (1.8.1)
-    rack (3.1.15)
+    rack (3.1.16)
     rack-cors (3.0.0)
       logger
       rack (>= 3.0.14)
---FILE---
@@ -3,8 +3,8 @@
 begin
   require "lookbook"
 
-  Lookbook.define_param_input(:octicon, "lookbook/previews/inputs/octicon")
-  Lookbook.define_param_input(:medium_octicon, "lookbook/previews/inputs/medium_octicon")
+  Lookbook.add_input_type(:octicon, "lookbook/previews/inputs/octicon")
+  Lookbook.add_input_type(:medium_octicon, "lookbook/previews/inputs/medium_octicon")
 rescue LoadError
   # Happens during docs:build, which runs in the context of the
   # PVC gem's bundle (i.e. not the demo app's bundle). Lookbook
---FILE---
@@ -6,7 +6,7 @@ module ViewComponents
     module VERSION
       MAJOR = 0
       MINOR = 43
-      PATCH = 1
+      PATCH = 2
 
       STRING = [MAJOR, MINOR, PATCH].join(".")
     end
---FILE---
@@ -1,12 +1,12 @@
 {
   "name": "@primer/view-components",
-  "version": "0.43.1",
+  "version": "0.43.2",
   "lockfileVersion": 2,
   "requires": true,
   "packages": {
     "": {
       "name": "@primer/view-components",
-      "version": "0.43.1",
+      "version": "0.43.2",
       "license": "MIT",
       "dependencies": {
         "@github/auto-check-element": "^6.0.0",
---FILE---
@@ -1,6 +1,6 @@
 {
   "name": "@primer/view-components",
-  "version": "0.43.1",
+  "version": "0.43.2",
   "description": "ViewComponents for the Primer Design System",
   "main": "app/assets/javascripts/primer_view_components.js",
   "module": "app/components/primer/primer.js",

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** All described RuboCop v1 API migration changes are implemented: class inheritance updates, AutoCorrector extension, autocorrect method migration, and test framework updates match the description.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The PR description accurately reflects the core code changes - all RuboCop cops upgraded to v1 API with proper inheritance, AutoCorrector usage, and test updates, with additional dependency and version changes being standard PR maintenance.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Complete alignment between description and implementation - all three main aspects (inheritance updates, autocorrect migration, test framework) are correctly implemented as described.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
