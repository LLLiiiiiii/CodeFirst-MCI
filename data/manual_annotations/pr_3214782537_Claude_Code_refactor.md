# PR Annotation: 3214782537

## 📊 PR Metadata

- **PR ID:** 3214782537
- **PR Number:** #1538
- **Agent:** Claude Code
- **Task Type:** Refactor
- **GitHub URL:** https://github.com/onetimesecret/onetimesecret/pull/1538

## 📈 Code Change Statistics

- **Files Changed:** 64
  - Source files: 41
  - Test files: 7
  - Doc files: 3
  - Config files: 15
- **Lines:** +1725 / -1103 (total churn: 2828)
- **File types:** .rb:35|.ts:12|.json:5|.yaml:4|.md:3

---

## 📝 PR Title

```
Major Architecture Refactor - Configuration System Overhaul with RSFC Integration
```

## 📄 PR Description (Body)

```
### **User description**

Resolves #1529 



## Summary



This is a comprehensive architectural refactor spanning **43 days** (June 2 - July 15, 2025) that fundamentally transforms OneTime Secret's configuration architecture and introduces a modern template system. The work represents a complete overhaul of how the application manages configuration, initializes services, and renders templates.



**Development Period**: June 2, 2025 - July 15, 2025 (43 days)  

**Scope**: 750+ commits, ~488 files changed, 26,939 insertions(+), 13,862 deletions(-)



## Major Changes



### 🔧 A Revolution in Configuration System Architecture



The first ~500 commits (representing 2/3 of the total work) focused on an architectural overhaul of the configuration system:



#### **New Configuration Pipeline**

- **Zod-based Schema Validation**: Replaced ad-hoc configuration validation with comprehensive Zod v4 schemas

- **Static vs Runtime Configuration**: Clear separation between immutable boot-time config and dynamic runtime settings

- **Configuration Merging**: Sophisticated merge strategy combining static defaults, environment-specific configs, and runtime overrides

- **JSON Schema Generation**: Automatic schema generation for documentation and validation



#### **Service Provider Architecture**

- **Centralized Service Registry**: New `ServiceRegistry` for managing application services lifecycle

- **Provider Pattern**: Standardized service initialization using provider classes

- **Dependency Management**: Proper service dependency resolution and initialization order

- **Health Checks**: Built-in readiness and health check infrastructure



#### **Configuration Loading Pipeline**

- **Multi-stage Loading**: Static config → Environment config → Runtime config merge

- **Schema Validation**: Every configuration stage validated against Zod schemas

- **Migration Support**: Automatic migration from legacy configuration formats

- **Error Handling**: Comprehensive error reporting for configuration issues



#### **Boot Process Redesign**

- **Init.d Style Scripts**: Modular initialization scripts in `etc/init.d/`

- **Phased Initialization**: Replaced monolithic boot with phases: configure → connect → initialize → ready

- **State Management**: Proper application state tracking throughout boot process

- **Legacy Compatibility**: Maintained backward compatibility during transition



### 🎨 RSFC (Ruby Single File Components) Template System



The latter portion of commits introduced a modern template system:



- **Rhales Integration**: Integrated Rhales gem (v0.4.0) for template processing. Replaces templates with Ruby Single File Components (.rue files)

- **Enhanced Views**: New `StandardView` class with declarative template configuration

- **UI Context**: Extracted business logic from the BaseView into `Manifold::UIContext` for better separation of concerns.



### 📁 Comprehensive Directory Restructuring



- **Service Organization**: Moved from `services/frontend` to `services/ui`

- **Test Co-location**: Migrated tests to be adjacent to source files

- **Configuration Structure**: Organized config files in `etc/` with proper schema validation

- **Namespace Cleanup**: Consistent namespace organization across the codebase



### 🔄 API & Model Modernization



- **Unified Configuration Access**: All services use `ConfigProxy` for configuration access, that abstracts away where the config is loaded from. This is still more complicated than it needs to be so it might be replaced. 

- **String Key Standardization**: Eliminated symbol-based configuration keys for consistency

- **Enhanced Models**: Updated Customer, Metadata, and other models for new architecture

- **Rate Limiting**: Improved rate limiting with proper configuration integration



## Configuration System Details



### Schema-Driven Configuration

```yaml

# Static Configuration (etc/config.yaml)

site:

  host: "localhost"

  port: 7143

  

# Mutable Configuration (loaded from Redis)

ui:

  theme: "default"

  features:

    dark_mode: false

```



### Service Provider Example

```ruby

class DatabaseProvider < ServiceProvider

  def initialize

    @ready = false

  end

  

  def start\!

    connect_database

    @ready = true

  end

  

  def ready?

    @ready

  end

end

```



### Configuration Migration

- **Legacy Format Support**: Automatic detection and migration from old config formats

- **Validation Pipeline**: Multi-step validation ensuring configuration integrity

- **Error Recovery**: Graceful handling of configuration errors with helpful diagnostics



## Known Issues & Current Status



⚠️ **Test Infrastructure**: RSpec loading issues from directory restructuring need resolution  

⚠️ **Service Verification**: Some service provider initialization needs completion  

⚠️ **Configuration TODOs**: Several configuration error handling improvements pending



## Technical Impact



This refactor addresses fundamental technical debt while introducing modern architectural patterns:



- **Scalability**: Configuration system now scales with application complexity

- **Maintainability**: Clear separation of concerns and standardized patterns

- **Reliability**: Comprehensive validation and error handling

- **Performance**: Optimized service initialization and configuration access

- **Developer Experience**: Better tooling, validation, and debugging capabilities



## Migration Strategy



The changes maintain backward compatibility while providing migration paths:



1. **Automatic Migration**: Legacy configurations automatically migrated on first boot

2. **Gradual Rollout**: New systems operate alongside legacy during transition

3. **Validation**: Comprehensive validation ensures no configuration is lost

4. **Documentation**: Updated documentation reflects new configuration structure



## Next Steps



1. **Test Infrastructure**: Resolve RSpec loading issues from directory restructuring

2. **Service Completion**: Complete remaining service provider implementations

3. **Configuration Polish**: Address remaining TODOs in configuration system

4. **Performance Validation**: Ensure new architecture meets performance requirements

5. **Documentation**: Update all configuration documentation for new system



This refactor represents a foundational investment in OneTime Secret's architecture, providing a robust foundation for future development while maintaining operational stability.



---



🤖 Generated with [Claude Code](https://claude.ai/code)



Co-Authored-By: Claude <noreply@anthropic.com>





___



### **PR Type**

Enhancement, Tests





___



### **Description**

• **Revolutionary Configuration System Architecture**: Complete overhaul of configuration management with Zod-based schema validation, static vs runtime configuration separation, and sophisticated merge strategies

• **Service Provider Architecture**: New centralized service registry with provider pattern, dependency management, and health check infrastructure

• **Modular Initialization System**: Replaced monolithic boot process with phased initialization using init.d style scripts

• **Template System Integration**: New UIContext service for template variable generation and business logic with RSFC integration

• **Comprehensive Test Coverage**: Added 2000+ lines of tests covering configuration utilities, time extensions, deep utilities, and system integration

• **Code Modernization**: Updated configuration access patterns from symbol-based to string-based keys across all applications

• **Migration Infrastructure**: Added configuration separation migration with YAML transformation and comment preservation

• **Utility Methods Expansion**: Enhanced Utils module with secure ID generation, deep merge/freeze/clone operations, and helper methods

• **Model Refactoring**: Major updates to Customer, Secret, Session models with improved error handling and formatting

• **Legacy System Cleanup**: Removed old configuration system, initializers, and Core module in favor of new Manifold architecture





___



### **Changes diagram**



```mermaid

flowchart LR

  A["Legacy Config System"] --> B["New Configurator"]

  B --> C["Zod Schema Validation"]

  B --> D["Static/Runtime Separation"]

  E["Old Initializers"] --> F["Init.d Scripts"]

  F --> G["Service Registry"]

  G --> H["Provider Pattern"]

  I["Core Module"] --> J["Manifold Module"]

  J --> K["UIContext Service"]

  K --> L["RSFC Integration"]

  M["Symbol Keys"] --> N["String Keys"]

  O["Monolithic Boot"] --> P["Phased Initialization"]

```





___







### **Changes walkthrough** 📝

<table><thead><tr><th></th><th align="left">Relevant files</th></tr></thead><tbody><tr><td><strong>Tests</strong></td><td><details><summary>9 files</summary><table>

<tr>

  <td>

    <details>

      <summary><strong>time_extensions_spec.rb</strong><dd><code>Complete test suite for time extension refinements</code>&nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; </dd></summary>

<hr>



spec/unit/onetime/refinements/time_extensions_spec.rb



• Comprehensive test suite for time extension refinements with 797 <br>lines of tests<br> • Tests cover numeric time conversions, age <br>calculations, temporal comparisons, and humanization<br> • Includes edge <br>cases, thread safety, and error handling scenarios<br> • Tests demonstrate <br>bugs in months_old and years_old methods that return seconds instead <br>of proper units





</details>





  </td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-150178d32b646f0c0c7377f42e9fc9b1681c50e4c528684f58bce68929aa109f">+797/-0</a>&nbsp; </td>



</tr>



<tr>

  <td>

    <details>

      <summary><strong>then_with_diff_spec.rb</strong><dd><code>Test suite for transformation tracking refinement</code>&nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; </dd></summary>

<hr>



spec/unit/onetime/refinements/then_with_diff_spec.rb



• New test suite for <code>ThenWithDiff</code> refinement with 523 lines covering <br>transformation tracking<br> • Tests basic functionality, cleanup, thread <br>safety, and edge cases<br> • Includes detailed diff verification and <br>concurrent access testing<br> • Comprehensive error handling and <br>configuration verification tests





</details>





  </td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-c37bebd2125bdb9c044989269d8e952814254c0f2e1db5268c0d1a2d8677b7af">+523/-0</a>&nbsp; </td>



</tr>



<tr>

  <td>

    <details>

      <summary><strong>utils_spec.rb</strong><dd><code>Configuration utilities test suite</code>&nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; </dd></summary>

<hr>



spec/unit/onetime/configurator/utils_spec.rb



• New comprehensive test suite for configuration utilities with 647 <br>lines<br> • Tests schema validation, error formatting, path extraction, <br>and key mapping<br> • Includes security tests for frozen constants and <br>integration tests with JSONSchemer<br> • Covers edge cases, multiple <br>validation errors, and immutability concerns





</details>





  </td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-6512d0b817a019a8e98bd5ffea681af01f420bd4961d2eb1dba46320de1eca95">+647/-0</a>&nbsp; </td>



</tr>



<tr>

  <td>

    <details>

      <summary><strong>load_spec.rb</strong><dd><code>Complete test suite for configuration loading system</code>&nbsp; &nbsp; &nbsp; &nbsp; &nbsp; </dd></summary>

<hr>



spec/unit/onetime/configurator/load_spec.rb



• Added comprehensive test suite for <code>Onetime::Configurator</code> class<br> • <br>Tests cover configuration loading, ERB template processing, schema <br>validation, and error handling<br> • Includes integration tests for <br>configuration flow and JSON serialization<br> • Tests both successful and <br>failure scenarios with detailed debugging output





</details>





  </td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-91ef5f4811efd40db49f2df7762c7cb5d5326f9c38cc278ba313da9e5cc2a207">+529/-0</a>&nbsp; </td>



</tr>



<tr>

  <td>

    <details>

      <summary><strong>configuration_manifold_spec.rb</strong><dd><code>Configuration to frontend integration test suite</code>&nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; </dd></summary>

<hr>



spec/unit/configuration_manifold_spec.rb



• Added integration tests for configuration-to-frontend data flow<br> • <br>Tests configuration transformation to UI context format<br> • Validates <br>authentication states, feature flags, and JSON serialization<br> • Ensures <br>sensitive data is not exposed to frontend





</details>





  </td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-e7fa88859f4fbc40146cb74e4f158c390ac93405a0a91b4a0c606f6565f60d42">+438/-0</a>&nbsp; </td>



</tr>



<tr>

  <td>

    <details>

      <summary><strong>puma_multi_process_spec.rb</strong><dd><code>Puma multi-process integration test suite</code>&nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; </dd></summary>

<hr>



spec/unit/puma_multi_process_spec.rb



• Added integration test for Puma multi-process environment<br> • Tests <br><code>OT.instance</code> uniqueness across worker processes<br> • Validates <br>process-level identification and consistency<br> • Includes server <br>startup, health checks, and cleanup procedures





</details>





  </td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-5dd64ef7ec66a0612e1557d2df43b2f23bbfe32902f45de3ab5535a17feaa064">+270/-0</a>&nbsp; </td>



</tr>



<tr>

  <td>

    <details>

      <summary><strong>deep_clone_spec.rb</strong><dd><code>Add comprehensive test suite for deep_clone utility method</code></dd></summary>

<hr>



spec/unit/onetime/utils/deep_clone_spec.rb



• Added comprehensive test suite for <code>deep_clone</code> utility method with <br>445 lines of tests<br> • Tests cover simple objects, nested hashes/arrays, <br>symbol keys, error handling, and edge cases<br> • Includes real-world <br>configuration scenarios demonstrating prevention of mutation <br>propagation<br> • Tests performance considerations and validates YAML <br>serialization error handling





</details>





  </td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-cfd0bc98dd50a3ae9f2d7205bacd877c1a3cb24c734502a34ff0a2cfc46aa110">+445/-0</a>&nbsp; </td>



</tr>



<tr>

  <td>

    <details>

      <summary><strong>window_state_schema_spec.rb</strong><dd><code>Add window state schema validation test suite</code>&nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; </dd></summary>

<hr>



spec/unit/onetime/app/web/window_state_schema_spec.rb



• Added comprehensive test suite for window state schema validation <br>with 381 lines<br> • Tests validate UI context data structure that gets <br>serialized to <code>window.onetime</code><br> • Includes validation for authentication, <br>configuration sections, internationalization, and security<br> • Tests <br>nested object structures, data types, and business logic consistency





</details>





  </td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-3f5a8ff26c24cd2a0fe73521ed36bf904ae83a390d5d32de0607bdca9b03612d">+381/-0</a>&nbsp; </td>



</tr>



<tr>

  <td>

    <details>

      <summary><strong>deep_freeze_spec.rb</strong><dd><code>Add comprehensive test suite for deep_freeze utility method</code></dd></summary>

<hr>



spec/unit/onetime/utils/deep_freeze_spec.rb



• Added comprehensive test suite for <code>deep_freeze</code> utility method with <br>332 lines of tests<br> • Tests cover simple objects, nested structures, <br>arrays, and complex mixed nesting<br> • Validates security benefits by <br>preventing configuration tampering after freezing<br> • Includes edge <br>cases, real-world scenarios, and immutability verification





</details>





  </td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-6a5f3786297c88b759258c30573e9fee8a364d7a6a598464fdf46e8d6aa7043a">+332/-0</a>&nbsp; </td>



</tr>

</table></details></td></tr><tr><td><strong>Enhancement</strong></td><td><details><summary>6 files</summary><table>

<tr>

  <td>

    <details>

      <summary><strong>utils.rb</strong><dd><code>Major utility methods expansion and refactoring</code>&nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; </dd></summary>

<hr>



lib/onetime/utils.rb



• Major refactor expanding from 72 to 283 lines with enhanced utility <br>methods<br> • Added <code>generate_short_id</code>, <code>secure_shorten_id</code>, <code>deep_merge</code>, <br><code>deep_freeze</code>, and <code>deep_clone</code> methods<br> • Improved error handling in <br><code>random_fortune</code> and enhanced <code>strand</code> method<br> • Added <code>pretty_path</code>, <br><code>type_structure</code>, and <code>yes?</code> helper methods with comprehensive <br>documentation





</details>





  </td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-d3b39d484ebea036145dfde45fc94a97d608eed8c90970f9cf0d78a2c2c65845">+351/-122</a></td>



</tr>



<tr>

  <td>

    <details>

      <summary><strong>helpers.rb</strong><dd><code>Refactor Core module to Manifold with configuration updates</code></dd></summary>

<hr>



apps/web/manifold/controllers/helpers.rb



• Changed module namespace from <code>Core</code> to <code>Manifold</code><br> • Updated <br>configuration access from symbol-based to string-based keys (e.g., <br><code>OT.conf[:site][:ssl]</code> to <code>OT.conf['site']['ssl']</code>)<br> • Commented out <code>plan</code> <br>method temporarily<br> • Improved error handling and code formatting <br>throughout





</details>





  </td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-f00daf3947f44c168f5569754134d67193da62fe676b51d193d5f0ad3d130fc6">+87/-81</a>&nbsp; </td>



</tr>



<tr>

  <td>

    <details>

      <summary><strong>customer.rb</strong><dd><code>Major Customer model refactor with user type system</code>&nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; </dd></summary>

<hr>



apps/api/v2/models/customer.rb



• Restructured Customer model initialization with new <code>user_type</code> field <br>for anonymous vs authenticated users<br> • Added comprehensive <br>documentation for API changes and usage patterns<br> • Moved class methods <br>and field definitions to separate files<br> • Updated configuration access <br>patterns to use string keys





</details>





  </td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-834d1612fdd512d35fdc8fb938bbae304de5c2b449411d8984b9c3e50c4cd652">+118/-211</a></td>



</tr>



<tr>

  <td>

    <details>

      <summary><strong>helpers.rb</strong><dd><code>Configuration access modernization in V2 controllers</code>&nbsp; &nbsp; &nbsp; &nbsp; &nbsp; </dd></summary>

<hr>



apps/api/v2/controllers/helpers.rb



• Updated configuration access from symbol-based to string-based keys <br>throughout<br> • Improved error handling and code formatting consistency<br> • <br>Enhanced diagnostics configuration access patterns<br> • Streamlined <br>authentication and locale checking logic





</details>





  </td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-f729a8bf93e3e3027f8d1efcbfdd7f2f174ca7c636755630f290c6fa68ea277c">+66/-74</a>&nbsp; </td>



</tr>



<tr>

  <td>

    <details>

      <summary><strong>configurator.rb</strong><dd><code>New configuration system with validation pipeline</code>&nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; </dd></summary>

<hr>



lib/onetime/configurator.rb



• Implemented new <code>Configurator</code> class with multi-stage validation <br>pipeline<br> • Added ERB template processing, YAML parsing, and schema <br>validation<br> • Includes configuration path discovery and environment <br>context handling<br> • Provides both strict and lenient loading modes with <br>comprehensive error handling





</details>





  </td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-d90a147b5b5cc022c3dd821228d3ece2617e71eb6f78e7942012d158c7f5344b">+373/-0</a>&nbsp; </td>



</tr>



<tr>

  <td>

    <details>

      <summary><strong>ui_context.rb</strong><dd><code>Add UIContext service for template variable generation and business </code><br><code>logic</code></dd></summary>

<hr>



lib/onetime/services/ui/ui_context.rb



• Added new <code>UIContext</code> class extending <code>Rhales::Context</code> with <br>OneTimeSecret-specific business logic<br> • Implements comprehensive <br>template variable generation including authentication, domain <br>strategy, and feature flags<br> • Provides authoritative business logic <br>ported from <code>Core::Views::BaseView#initialize</code><br> • Includes domain <br>branding, internationalization, and diagnostics data handling





</details>





  </td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-1290750ad249ba91be3358db2df5ad04b4b82028b5eab805c8af5f33af0414e8">+415/-0</a>&nbsp; </td>



</tr>

</table></details></td></tr><tr><td><strong>Formatting</strong></td><td><details><summary>4 files</summary><table>

<tr>

  <td>

    <details>

      <summary><strong>secret.rb</strong><dd><code>Secret model code cleanup and modernization</code>&nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; </dd></summary>

<hr>



apps/api/v2/models/secret.rb



• Code cleanup and formatting improvements with consistent spacing and <br>method calls<br> • Replaced <code>has_key?</code> with <code>key?</code> method calls for better <br>Ruby idioms<br> • Updated encryption key handling to use configuration <br>instead of global variables<br> • Minor refactoring of error handling and <br>method organization





</details>





  </td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-25d9b96b1d4f2ec159ab7ebbdde30000948f3d469842efdb829a4129bc5a4913">+61/-59</a>&nbsp; </td>



</tr>



<tr>

  <td>

    <details>

      <summary><strong>session.rb</strong><dd><code>Refactor Session model code formatting and style improvements</code></dd></summary>

<hr>



apps/api/v2/models/session.rb



• Refactored code formatting and style improvements throughout the <br>file<br> • Changed hash syntax from <code>:symbol => value</code> to <code>symbol: value</code> <br>format<br> • Added <code>.freeze</code> to <code>@safe_dump_fields</code> array for immutability<br> • <br>Improved method parameter formatting and spacing consistency





</details>





  </td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-380d0c6cfeccd354b69daaaeb5e1510cb2b52193d85d7a2853145e0953da03fe">+195/-192</a></td>



</tr>



<tr>

  <td>

    <details>

      <summary><strong>change_email.rb</strong><dd><code>Refactor ChangeEmail service formatting and error handling </code><br><code>improvements</code></dd></summary>

<hr>



lib/onetime/services/change_email.rb



• Improved code formatting with consistent spacing and alignment<br> • <br>Changed string literals from double quotes to single quotes where <br>appropriate<br> • Enhanced error handling with <code>StandardError</code> instead of <br>generic rescue<br> • Added line length compliance improvements and better <br>method parameter formatting





</details>





  </td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-79bba053c12d5cb46daaf8576b808c299f6d2e4e9e8e628e1dd511a92427e804">+92/-72</a>&nbsp; </td>



</tr>



<tr>

  <td>

    <details>

      <summary><strong>custom_domain.rb</strong><dd><code>Refactor CustomDomain model formatting and error handling improvements</code></dd></summary>

<hr>



apps/api/v2/models/custom_domain.rb



• Improved code formatting with consistent spacing and variable <br>alignment<br> • Changed hash syntax from <code>:symbol => value</code> to <code>symbol: value</code> <br>format<br> • Enhanced error handling by using <code>StandardError</code> instead of <br>generic rescue<br> • Added <code>.freeze</code> to constants and arrays for <br>immutability





</details>





  </td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-81b6f12a496d781040cbaefd89f2d1a06a2abc36d97e7f97d6ee4b438b8369fa">+76/-75</a>&nbsp; </td>



</tr>

</table></details></td></tr><tr><td><strong>Configuration changes</strong></td><td><details><summary>2 files</summary><table>

<tr>

  <td>

    <details>

      <summary><strong>diagnostics.rb</strong><dd><code>Diagnostics initialization script</code>&nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; </dd></summary>

<hr>



etc/init.d/diagnostics.rb



• New initialization script with single line applying defaults to <br>sentry configuration<br> • Part of the modular initialization system for <br>application boot process





</details>





  </td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-53fe4c38600d8486d8f14f5cec5cd7ba9f4fca0ccaa519d9442943159f2286bd">+5/-0</a>&nbsp; &nbsp; &nbsp; </td>



</tr>



<tr>

  <td>

    <details>

      <summary><strong>1452_separate_config.rb</strong><dd><code>Add configuration separation migration script with YAML transformation</code></dd></summary>

<hr>



migrate/1452_separate_config.rb



• Added new migration script to separate monolithic config into static <br>and mutable parts<br> • Implements configuration mapping system using <code>yq</code> <br>for YAML transformation with comment preservation<br> • Includes <br>comprehensive validation, backup creation, and cleanup functionality<br> • <br>Provides detailed migration reporting and error handling for <br>configuration separation





</details>





  </td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-add729bc46b93a214f69c6e5533ace9d9a4feb4316c13455a481698ebd86af3d">+406/-0</a>&nbsp; </td>



</tr>

</table></details></td></tr><tr><td><strong>Miscellaneous</strong></td><td><details><summary>1 files</summary><table>

<tr>

  <td>

    <details>

      <summary><strong>controllers.rb</strong><dd><code>Update controllers require path for namespace change</code>&nbsp; &nbsp; &nbsp; &nbsp; &nbsp; </dd></summary>

<hr>



lib/onetime/controllers.rb



• Updated require statement from <code>core/controllers</code> to <br><code>manifold/controllers</code><br> • Simple namespace change to align with module <br>restructuring





</details>





  </td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-0a19b0cef123d0babbf4cb66c9eb6551fe9ce48c474155722cb1c1ceef80b9c1">+1/-1</a>&nbsp; &nbsp; &nbsp; </td>



</tr>

</table></details></td></tr><tr><td><strong>Additional files</strong></td><td><details><summary>101 files</summary><table>

<tr>

  <td><strong>.dockerignore</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-2f754321d62f08ba8392b9b168b83e24ea2852bb5d815d63e767f6c3d23c6ac5">+4/-4</a>&nbsp; &nbsp; &nbsp; </td>



</tr>



<tr>

  <td><strong>.env.example</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-a3046da0d15a27e89f2afe639b25748a7ad4d9290af3e7b1b6c1a5533c8f0a8c">+0/-1</a>&nbsp; &nbsp; &nbsp; </td>



</tr>



<tr>

  <td><strong>.build-and-publish-oci-images-reusable.yml</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-2c324e4b4cc1bf17d690e78a1ae5e1f608716a1b6d226f4e6bc163709c9d89eb">+5/-1</a>&nbsp; &nbsp; &nbsp; </td>



</tr>



<tr>

  <td><strong>build-and-publish-oci-images.yml</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-5d720eef28932f44e959acaf580d440c13eecbf83947797ea6ac8b3cf9e81b78">+4/-4</a>&nbsp; &nbsp; &nbsp; </td>



</tr>



<tr>

  <td><strong>ci.yml</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-b803fcb7f17ed9235f1e5cb1fcd2f5d3b2838429d4368ae4c57ce4436577f03f">+49/-34</a>&nbsp; </td>



</tr>



<tr>

  <td><strong>config.yml</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-33cc4c925f7fd36575f5e5b61d1e9c942fea5189e2c67d09720d714e19151404">+0/-51</a>&nbsp; &nbsp; </td>



</tr>



<tr>

  <td><strong>deploy-staging.yml</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-98b468326a86981405fb6e13c66ea8cd0032c4c7e4f2816fbc42a1fa9b32e991">+2/-2</a>&nbsp; &nbsp; &nbsp; </td>



</tr>



<tr>

  <td><strong>harmonize-locales.yml</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-5a397040479b013531458e27018deb2a6d4ac83a5ca84084d27cbcb182ffd6ec">+43/-27</a>&nbsp; </td>



</tr>



<tr>

  <td><strong>housekeeping-github-issues.yml</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-5250f7ae7ae08de47273a4a3aa412ce8bb83079a008049da9711bc89ef6d3e40">+4/-2</a>&nbsp; &nbsp; &nbsp; </td>



</tr>



<tr>

  <td><strong>playwright.yml</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-7afcd2d8f7b49bda74843f209eefb7b2da45f7e7803bf2e4bd636699b76aa2d3">+53/-0</a>&nbsp; &nbsp; </td>



</tr>



<tr>

  <td><strong>ruby-lint.yml</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-d9b1e9426044e1fe3466264cefe8991cbfae33502e166b84665579a46851f830">+78/-0</a>&nbsp; &nbsp; </td>



</tr>



<tr>

  <td><strong>validate-config.yml</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-8d6b3e9fe00bf609851d63dd03c3c1da0c64eaaf0eb588b90ff236a267ebea76">+72/-0</a>&nbsp; &nbsp; </td>



</tr>



<tr>

  <td><strong>vue-tests.yml</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-9c00574dce62c65ce9ad7eb97fbc53c3524bbccc682efbec938a71c14563de05">+9/-16</a>&nbsp; &nbsp; </td>



</tr>



<tr>

  <td><strong>vue-types.yml</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-b25aadfcfde5287492935f4cf5b0540e324faa49b9043b3b4bea9e826428114c">+69/-0</a>&nbsp; &nbsp; </td>



</tr>



<tr>

  <td><strong>.pr_agent.toml</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-356a4c0b1558da9e4be849aa64f19af78488ec6819f379e21ae93c53e750fbe7">+63/-0</a>&nbsp; &nbsp; </td>



</tr>



<tr>

  <td><strong>.pre-commit-config.yaml</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-63a9c44a44acf85fea213a857769990937107cf072831e1a26808cfde9d096b9">+3/-15</a>&nbsp; &nbsp; </td>



</tr>



<tr>

  <td><strong>.pre-push-config.yaml</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-a2f2b696aa4661df6a1942c2b4c265e449fd1aa39646fdb8e03fdac976f9b58f">+0/-12</a>&nbsp; &nbsp; </td>



</tr>



<tr>

  <td><strong>.prettierrc</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-663ade211b3a1552162de21c4031fcd16be99407aae5ceecbb491a2efc43d5d2">+0/-7</a>&nbsp; &nbsp; &nbsp; </td>



</tr>



<tr>

  <td><strong>.rubocop.yml</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-4f894049af3375c2bd4e608f546f8d4a0eed95464efcdea850993200db9fef5c">+337/-15</a></td>



</tr>



<tr>

  <td><strong>.rubocop_todo.yml</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-29beaabe278fd17493296745cecb67919f0906b47b8246ab770f5517615d9ef7">+0/-834</a>&nbsp; </td>



</tr>



<tr>

  <td><strong>CLAUDE.md</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-6ebdb617a8104a7756d0cf36578ab01103dc9f07e4dc6feb751296b9c402faf7">+161/-0</a>&nbsp; </td>



</tr>



<tr>

  <td><strong>Dockerfile</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-dd2c0eb6ea5cfc6c4bd4eac30934e2d5746747af48fef6da689e85b752f39557">+179/-199</a></td>



</tr>



<tr>

  <td><strong>Dockerfile-lite</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-243eac714cadfdb5ff11f1c3e2f29c0066af9f08b0dcdda44bfcac262968eed0">+18/-12</a>&nbsp; </td>



</tr>



<tr>

  <td><strong>Gemfile</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-d09ea66f8227784ff4393d88a19836f321c915ae10031d16c93d67e6283ab55f">+31/-18</a>&nbsp; </td>



</tr>



<tr>

  <td><strong>README.md</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-b335630551682c19a781afebcf4d07bf978fb1f8ac04c6bf87428ed5106870f5">+57/-512</a></td>



</tr>



<tr>

  <td><strong>Rakefile</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-ee98e028c59b193d58fde56ab4daf54d43c486ae674e63d50ddf300b07943e0f">+15/-0</a>&nbsp; &nbsp; </td>



</tr>



<tr>

  <td><strong>application.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-ae74d73d4cab74f5d4f0ea29696dff74f20ba30e45f510a3f9c23cad5c30d888">+25/-35</a>&nbsp; </td>



</tr>



<tr>

  <td><strong>config.ru</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-dce9621dd8c075d30120e98a9de925d27ad312b6abd0c0e7e6ab0833e62476af">+0/-25</a>&nbsp; &nbsp; </td>



</tr>



<tr>

  <td><strong>base.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-05af6f962f5a7729ee3e2648d9111ed07a3e317a50c306acad37a568a898dad9">+1/-1</a>&nbsp; &nbsp; &nbsp; </td>



</tr>



<tr>

  <td><strong>class_methods.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-428b85fea710cf6d4d7d1550aa63d6351ce308b120b5ec0de7d20a39cc4f3335">+1/-1</a>&nbsp; &nbsp; &nbsp; </td>



</tr>



<tr>

  <td><strong>helpers.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-1f76bcb035205d48abfdb80fc1597a0ca1bfe3118a6dcfb1a4c049e023c1c402">+13/-10</a>&nbsp; </td>



</tr>



<tr>

  <td><strong>index.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-33672f76cfbe45c37d37d94297a52dfd6b26dc22634f5a3d438b91bb2ab42bb1">+1/-1</a>&nbsp; &nbsp; &nbsp; </td>



</tr>



<tr>

  <td><strong>settings.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-92a9a50f79c619a225480731c0e603ec05834ffe97ae8633be5259edfbebccae">+1/-1</a>&nbsp; &nbsp; &nbsp; </td>



</tr>



<tr>

  <td><strong>base.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-5dc6b149e9940c81c8e0686130724c821829e1ccaa24efda1ffe13541528d495">+15/-7</a>&nbsp; &nbsp; </td>



</tr>



<tr>

  <td><strong>base_try.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-83ff95506147c060d4fb256b279f4e18c7c693faa8de1f0bae222e214666abff">+2/-2</a>&nbsp; &nbsp; &nbsp; </td>



</tr>



<tr>

  <td><strong>i18n.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-020a63f61ba6bf5dd1a6c21dd72e66e243759aae47a783be9800fc61e559e8e9">+4/-2</a>&nbsp; &nbsp; &nbsp; </td>



</tr>



<tr>

  <td><strong>uris.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-50fce59a0f437649abc565f388a0dd35564fdb53c52eabd657061d80b16ce071">+3/-3</a>&nbsp; &nbsp; &nbsp; </td>



</tr>



<tr>

  <td><strong>base_secret_action.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-30b39b953f21898f45d1d20f9a5c33fd3b198f862fa73da8f00a2c8cee9d6d72">+14/-12</a>&nbsp; </td>



</tr>



<tr>

  <td><strong>burn_secret.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-7221f1cde03d98a42f2ad76a03fb97d10917be04491111e1ee67caff33f70430">+2/-1</a>&nbsp; &nbsp; &nbsp; </td>



</tr>



<tr>

  <td><strong>customer.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-1d288c13a5ee7d387f7282b54d5aa30c2bde80cc6c14411a80bb2a31405f2aa0">+6/-3</a>&nbsp; &nbsp; &nbsp; </td>



</tr>



<tr>

  <td><strong>email_receipt_try.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-f051a26d446fb5dcc04a71c32b8e49e9118b9bdddbc2eed4f03c8f8284690c68">+2/-2</a>&nbsp; &nbsp; &nbsp; </td>



</tr>



<tr>

  <td><strong>metadata.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-bb4d0b3cbe6fde6ae8b55a890f1348eab9ac045496e9f0018b4597f7ff4db517">+1/-1</a>&nbsp; &nbsp; &nbsp; </td>



</tr>



<tr>

  <td><strong>rate_limited.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-740f1f47c930af7a53bef8ebdcf24c975e87b33870437db7bbb008f79ade1af4">+4/-0</a>&nbsp; &nbsp; &nbsp; </td>



</tr>



<tr>

  <td><strong>session_messages.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-c115d81dbaf6e9a844db2f0e92120ad8996e7bed43bf287c37b41fd97abb47ba">+4/-1</a>&nbsp; &nbsp; &nbsp; </td>



</tr>



<tr>

  <td><strong>rate_limit.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-0ac20d1b433ec2b211a42d9b210aea2e326db00ed62d36cb1ba23a8ab253b5a4">+4/-0</a>&nbsp; &nbsp; &nbsp; </td>



</tr>



<tr>

  <td><strong>rate_limit_try.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-97a7c7cb269b9b8e0bac150b193ebc41d22097169656490f16f7614db908d8cd">+2/-2</a>&nbsp; &nbsp; &nbsp; </td>



</tr>



<tr>

  <td><strong>secret.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-0fb04c4da02acfdccfdca2120007c44dc6173bad8be5344bbda576c2e20ee2f6">+2/-1</a>&nbsp; &nbsp; &nbsp; </td>



</tr>



<tr>

  <td><strong>splittest.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-d6bcd889f1bc4162afd2a817823769bd3b46553cda2ecd643b3fdeb348b70663">+7/-1</a>&nbsp; &nbsp; &nbsp; </td>



</tr>



<tr>

  <td><strong>subdomain_try.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-1b1af0100fe3b38c80952561921b8d4f39c3a502ff605cd39d1b52f09e2a1a84">+2/-2</a>&nbsp; &nbsp; &nbsp; </td>



</tr>



<tr>

  <td><strong>plan.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-decf7b3b39dadc8227e14f03664efb528cf00744573030eec1ed17cb60c5f791">+19/-15</a>&nbsp; </td>



</tr>



<tr>

  <td><strong>flexible_hash_access.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-cbcf2a95e32d80de3488f1a222951f1eea5567a5238452e0ac5f4d5c196f7eb8">+83/-0</a>&nbsp; &nbsp; </td>



</tr>



<tr>

  <td><strong>utils.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-d0ccf02b5741505dafac9c8a00623a4ed28513c1c7eb98c2195e16b7fc95898c">+183/-0</a>&nbsp; </td>



</tr>



<tr>

  <td><strong>utils_try.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-56b3e75f9484cb6716265ddac0067d551ee51f722397f57b8ff55a7261068310">+85/-0</a>&nbsp; &nbsp; </td>



</tr>



<tr>

  <td><strong>application.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-0668e83a64363b4a9368caab12ac0c74bb2d5984585b9adddf9a076db34db7c1">+23/-37</a>&nbsp; </td>



</tr>



<tr>

  <td><strong>config.ru</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-eefc4f66eed32520e432aa615e49a092598af1505f0b0af4270c95acba9c9454">+0/-25</a>&nbsp; &nbsp; </td>



</tr>



<tr>

  <td><strong>controllers.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-bb3e15d0c3f81ad3e2eef81390b80b5cca5ab7539892afb5232f03ca2122f3f4">+0/-2</a>&nbsp; &nbsp; &nbsp; </td>



</tr>



<tr>

  <td><strong>account.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-8c0b9bb1d2a39f4380fa9480078e5a49e0033972e1e83e246b8843a147cbb74e">+9/-10</a>&nbsp; &nbsp; </td>



</tr>



<tr>

  <td><strong>base.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-cd5dfed645f1c14fe5e1bf9c4db96790b0a0c0a470139783bb8276f88ba5cf98">+40/-39</a>&nbsp; </td>



</tr>



<tr>

  <td><strong>challenges.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-b72be729ae52e848d8af5831fc5a457f1bd8ff3f677e3dedc37978678847d339">+3/-5</a>&nbsp; &nbsp; &nbsp; </td>



</tr>



<tr>

  <td><strong>class_settings.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-b2f4972c7c43f2b413f93dad36c16bfaa953f215d87accf181b584afd8845fac">+3/-4</a>&nbsp; &nbsp; &nbsp; </td>



</tr>



<tr>

  <td><strong>class_settings_try.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-08ab74a0bd69800907854d287c0148afce445fee8ecc69d2cc4d6f84fe849426">+11/-10</a>&nbsp; </td>



</tr>



<tr>

  <td><strong>colonel.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-8376307a3a8e075b43fa842a659409dbd14be1fc976f144572c835331ea93866">+8/-5</a>&nbsp; &nbsp; &nbsp; </td>



</tr>



<tr>

  <td><strong>domains.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-88fb73c80d663c808a73a3cfa7b2b1c1d23d29fcc3eb10a90c869f8a511824c2">+9/-9</a>&nbsp; &nbsp; &nbsp; </td>



</tr>



<tr>

  <td><strong>meta.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-1e7cf423379a814072eec9c5864b3a4d937b1d7ff2e8cf8ec8cfd78a10c0cf90">+9/-10</a>&nbsp; &nbsp; </td>



</tr>



<tr>

  <td><strong>secrets.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-5623bcacfddd508af22cb8bb18ada51f80de8e21c374a76bb11721e5e2a0a7cf">+13/-15</a>&nbsp; </td>



</tr>



<tr>

  <td><strong>create_account.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-f23f38d4923be2d3c3c9f2d9d6a33d6df5a08ca4e61f0a43e40292e2654bdbc0">+18/-27</a>&nbsp; </td>



</tr>



<tr>

  <td><strong>destroy_account.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-c3bcffc14c1c20b94fea78be76b24f98f384bc93b632b8c0bfe38e666192620c">+38/-43</a>&nbsp; </td>



</tr>



<tr>

  <td><strong>generate_api_token.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-c651bf54a6b46f8f2fa3d7c5cf3ffd255a7dc15ab493480cfb75476dce8b533b">+1/-4</a>&nbsp; &nbsp; &nbsp; </td>



</tr>



<tr>

  <td><strong>get_account.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-09adfbdaee125340d1ce8c04ca592f4ed7ffa8fba90b33a7c0027fd43ef8e457">+39/-40</a>&nbsp; </td>



</tr>



<tr>

  <td><strong>update_account_field.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-0f837dca4ab9e40bde2e1d3bd0749c16d8f447cc8effdd47a1a5bb612759538c">+8/-8</a>&nbsp; &nbsp; &nbsp; </td>



</tr>



<tr>

  <td><strong>update_locale.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-20bbcdc2a4a5a9227ffd685311517340e79e13d0405efad5f3d0cdcb3ccb3c90">+2/-2</a>&nbsp; &nbsp; &nbsp; </td>



</tr>



<tr>

  <td><strong>update_password.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-614d1072527e9a1177266f695951045dd68f4c4e378a5a94c18dc6b079f5f2e7">+8/-8</a>&nbsp; &nbsp; &nbsp; </td>



</tr>



<tr>

  <td><strong>authenticate_session.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-29e7b6ebd5dac1c781afc12a6cd44763a4da4c9fa42835dc9140ce94e9357646">+14/-14</a>&nbsp; </td>



</tr>



<tr>

  <td><strong>destroy_session.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-cda398a89072ccfde9a566e397816ad14da67077820264250cd730f4e63547e5">+3/-2</a>&nbsp; &nbsp; &nbsp; </td>



</tr>



<tr>

  <td><strong>reset_password.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-859bece0c0a8c70705328821d3cd9ff1120b73a78ef2ae887098558ed7e50e41">+10/-11</a>&nbsp; </td>



</tr>



<tr>

  <td><strong>reset_password_request.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-6ee886e3054da2e664a8c701e954b6aeb849bbf86b39a86bca0bbe5499eb365b">+9/-10</a>&nbsp; &nbsp; </td>



</tr>



<tr>

  <td><strong>base.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-e8204a63d459c869567f3a07113bd0eafd8b664519ba9612fa035fe1c825cd4f">+41/-38</a>&nbsp; </td>



</tr>



<tr>

  <td><strong>colonel.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-4267dbbc1c3eca2dc8e51558b068b63f20f534b1909a960ca66a76e10726db63">+2/-2</a>&nbsp; &nbsp; &nbsp; </td>



</tr>



<tr>

  <td><strong>get_colonel_info.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-8624954052091ea2ecfef7783ede59593927afc2f93c42ef54ed18d7465ae3d5">+20/-20</a>&nbsp; </td>



</tr>



<tr>

  <td><strong>get_colonel_stats.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-f4cfc19960199fc4f780fe5a4a4ab9342c83bd284651541dbb606c78a1dc5281">+7/-8</a>&nbsp; &nbsp; &nbsp; </td>



</tr>



<tr>

  <td><strong>get_mutable_config.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-9644fd19f53b575c6236bdbaffb101433346e1b19dc37ed74c8a7639179158e4">+45/-0</a>&nbsp; &nbsp; </td>



</tr>



<tr>

  <td><strong>get_system_settings.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-a800f308575f6958cece225c2e23300da3385b136e3d9ebaa7c64f73557b5b5e">+0/-63</a>&nbsp; &nbsp; </td>



</tr>



<tr>

  <td><strong>update_mutable_config.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-e05a6cd83a0f8b924fd4dd4f809979e8ee75b8757505fa2712939559bad1d869">+117/-0</a>&nbsp; </td>



</tr>



<tr>

  <td><strong>update_system_settings.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-5be547c5db8497925dc0d3c0b67dd6da640558379e8ed4449c53fb6b7700fd0b">+0/-118</a>&nbsp; </td>



</tr>



<tr>

  <td><strong>dashboard.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-12669f6afba8179d9f5d270a7db4d6415ef1ca9dfbaa8bb9372b2e413998e454">+8/-8</a>&nbsp; &nbsp; &nbsp; </td>



</tr>



<tr>

  <td><strong>add_domain.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-20e91b4ad7e9b1b47d22ee506b6805f4b416e73fff837f6a8b90f8d77ceb93c0">+14/-14</a>&nbsp; </td>



</tr>



<tr>

  <td><strong>get_domain.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-292787e6929156f9e59c690e8880497b4f13cbdaec46c8172a87ba9498539b6d">+4/-4</a>&nbsp; &nbsp; &nbsp; </td>



</tr>



<tr>

  <td><strong>get_domain_brand.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-695ea24f9cbcd05848b35b8191f80be58c3d8fe7b97f4de470a973a3a236d587">+3/-4</a>&nbsp; &nbsp; &nbsp; </td>



</tr>



<tr>

  <td><strong>get_domain_image.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-a53f6d2cbf0acd2ef2123daeffa456f1df26a9fd861d60f239f82f142d94c937">+6/-9</a>&nbsp; &nbsp; &nbsp; </td>



</tr>



<tr>

  <td><strong>get_image.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-27e4ff74660d4a4bdb1f1b0e0cac6fd8693064bb6c9f1bccc58d6e436303aefc">+12/-16</a>&nbsp; </td>



</tr>



<tr>

  <td><strong>remove_domain.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-f3cce2863685dceb258d9e6d001f9bf002f045ed7e5958b2b542a1b9e9e1e617">+16/-9</a>&nbsp; &nbsp; </td>



</tr>



<tr>

  <td><strong>remove_domain_image.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-8e16dd8ee58777522f3fea3b95ed8960098396dd7b9531cb7ec1031a09cf6966">+3/-4</a>&nbsp; &nbsp; &nbsp; </td>



</tr>



<tr>

  <td><strong>update_domain_brand.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-3009d06879619d41e9575d1ff69aafd13734e927aaa021aa7abb47bb2b40a506">+9/-9</a>&nbsp; &nbsp; &nbsp; </td>



</tr>



<tr>

  <td><strong>update_domain_image.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-d51039a82d6e3f93907c3d7f73410cd5bdb2b07b685336e83a02b2910c05611c">+21/-24</a>&nbsp; </td>



</tr>



<tr>

  <td><strong>verify_domain.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-938dbc77311b41d42233fc6bc750ca258b6021b1213d5847bf58160d2c7149cc">+13/-13</a>&nbsp; </td>



</tr>



<tr>

  <td><strong>exceptions.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-2abd27343cff666761633a891940fe42f71d1b0bc6d869a3a0ebeeafd9ab0e80">+4/-7</a>&nbsp; &nbsp; &nbsp; </td>



</tr>



<tr>

  <td><strong>feedback.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-1274a5fdce66cf353e4d6f533ccbdbed10451a2d5b92f5c31f78d9b719331355">+15/-19</a>&nbsp; </td>



</tr>



<tr>

  <td><strong>i18n.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-ff6699bd1d65e268b78bb687c3e37c2d1ca68f8a85134d3050901eb2e2917080">+4/-4</a>&nbsp; &nbsp; &nbsp; </td>



</tr>



<tr>

  <td><strong>uris.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-9cc573f76f289a003a3b69526d8e5c78e06bf6df096ed134da84ab94daa80c86">+3/-4</a>&nbsp; &nbsp; &nbsp; </td>



</tr>



<tr>

  <td><strong>incoming.rb</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-2bd553c6b6044088c497952f397a4a878356f30e717655504b34376496ef5f71">+17/-19</a>&nbsp; </td>



</tr>



<tr>

  <td><strong>Additional files not shown</strong></td>

  <td><a href="https://github.com/onetimesecret/onetimesecret/pull/1538/files#diff-2f328e4cd8dbe3ad193e49d92bcf045f47a6b72b1e9487d366f6b8288589b4ca"></a></td>



</tr>

</table></details></td></tr></tr></tbody></table>



___



> <details> <summary>  Need help?</summary><li>Type <code>/help how to ...</code> in the comments thread for any questions about Qodo Merge usage.</li><li>Check out the <a href="https://qodo-merge-docs.qodo.ai/usage-guide/">documentation</a> for more information.</li></details>
```

---

## 📁 Files Changed

docs/DEVELOPMENT.md|docs/MANUAL_INSTALL.md|package.json|Gemfile|Gemfile.lock|lib/onetime/services/service_provider.rb|lib/onetime/services/system/connect_databases.rb|lib/onetime/services/system.rb|lib/onetime/services/system/print_boot_receipt.rb|.gitignore|apps/api/v2/controllers/colonel.rb|apps/api/v2/logic/colonel.rb|apps/api/v2/logic/colonel/get_mutable_config.rb|apps/api/v2/logic/colonel/update_mutable_config.rb|apps/api/v2/models.rb|apps/api/v2/models/mutable_config.rb|etc/defaults/config.defaults.yaml|etc/defaults/mutable.defaults.yaml|etc/examples/redis-db-zero.yaml|etc/schemas/mutable.schema.json|etc/schemas/runtime.schema.json|lib/onetime/refinements/then_with_diff.rb|lib/onetime/services/README.md|lib/onetime/services/system/first_boot.rb|lib/onetime/services/system/runtime_config_service.rb|lib/onetime/services/system/user_interface.rb|migrate/1452_separate_config.rb|scripts/archive/clean_redis.rb|src/composables/useMutableConfig.ts|src/locales/en.json|src/router/colonel.routes.ts|src/schemas/api/endpoints/colonel.ts|src/schemas/api/responses.ts|src/schemas/config/index.ts|src/schemas/config/mutable.ts|src/schemas/config/runtime.ts|src/schemas/config/section/limits.ts|src/stores/colonelInfoStore.ts|src/stores/index.ts|src/stores/mutableConfigStore.ts|src/types/config.ts|src/views/colonel/ColonelIndex.vue|src/views/colonel/MutableConfig.vue|tests/integration/api/postman/collections/integration-tests.json|tests/unit/ruby/config.test.yaml|tests/unit/ruby/rspec/onetime/services/system/connect_databases_spec.rb|tests/unit/ruby/rspec/onetime/services/system/first_boot_spec.rb|tests/unit/ruby/rspec/onetime/services/system/runtime_config_service_spec.rb|tests/unit/ruby/rspec/support/service_provider_context.rb|tests/unit/ruby/try/20_models/10_mutable_config_class_methods_try.rb|etc/init.d/site.rb|lib/onetime/cli.rb|lib/onetime/cli/migrate_command.rb|migrate/1512_customer_objid.rb|apps/api/v2/models/customer.rb|lib/onetime/refinements/uuidv7_refinements.rb|lib/onetime/utils.rb|lib/onetime/migration.rb|lib/onetime/model_migration.rb|migrate/1512_customer_objid_aspirational.rb|migrate/example_secret_stats_migration.rb|lib/onetime/migration/base_migration.rb|lib/onetime/migration/model_migration.rb|migrate/1512_customer_objid_original.rb

---

## 🔧 Code Patches (Full Diffs)

@@ -51,6 +51,27 @@ export default defineConfig({
 
 > **Security Warning:** Never set `server.hmr.host` to a public IP or expose the Vite dev server to the internet, as this can create security vulnerabilities.
 
+## Redis/Valkey Setup
+
+The application supports both Redis and Valkey servers. Use environment variables to specify which server and CLI tools to use:
+
+```bash
+# Set these in your shell profile or .env file
+export REDIS_SERVER=redis-server  # or valkey-server
+export REDIS_CLI=redis-cli        # or valkey-cli
+```
+
+If not set, defaults to `valkey-server` and `valkey-cli`.
+
+**Package.json scripts:**
+```bash
+pnpm run redis:start     # Start server in daemon mode
+pnpm run redis:start:fg  # Start server in foreground
+pnpm run redis:stop      # Stop server
+pnpm run redis:status    # Check if server is running
+pnpm run redis:clean     # Clean Redis data
+```
+
 ## Setting up Pre-commit Hooks
 
 We use the `pre-commit` framework to maintain code quality and consistency.
---FILE---
@@ -6,7 +6,7 @@ This guide covers installing OnetimeSecret manually, whether you're working with
 
 Required components:
 - [Redis Server](https://redis.io/download) (version 5 or higher)
-- [Ruby](https://www.ruby-lang.org/en/downloads/) (version 3.1 or higher)
+- [Ruby](https://www.ruby-lang.org/en/downloads/) (version 3.1 or higher, ideally 3.4)
 - [Bundler](https://bundler.io/) (version 2.5.x)
 - [Node.js](https://nodejs.org/en/download/) (version 20 or higher)
 - [pnpm](https://pnpm.io/installation) (version 9.2 or higher)
---FILE---
@@ -31,11 +31,11 @@
     "podman:run": "podman run --rm -it onetimesecret",
     "preview": "vite preview",
     "preview:local": "vite preview --config vite.config.local.ts",
-    "redis:start": "redis-server --port 2121 --save \"\" --appendonly no --daemonize yes",
-    "redis:start:fg": "redis-server --port 2121 --save \"\" --appendonly no",
-    "redis:stop": "redis-cli -p 2121 shutdown",
     "redis:clean": "REDIS_URL='redis://127.0.0.1:2121/0' ruby support/clean_redis.rb --all",
-    "redis:status": "redis-cli -p 2121 ping",
+    "redis:start": "${REDIS_SERVER:-valkey-server}  --port 2121 --save \"\" --appendonly no --daemonize yes",
+    "redis:start:fg": "${REDIS_SERVER:-valkey-server}  --port 2121 --save \"\" --appendonly no",
+    "redis:stop": "${REDIS_CLI:-valkey-cli} -p 2121 shutdown",
+    "redis:status": "${REDIS_CLI:-valkey-cli} -p 2121 ping",
     "rubocop": "bundle exec rubocop --config .rubocop.yml --fail-level warning",
     "rubocop:version": "bundle exec rubocop --config .rubocop.yml --verbose_version",
     "rubocop:version:pnpm": "pnpm run rubocop:version",
---FILE---
@@ -51,6 +51,27 @@ export default defineConfig({
 
 > **Security Warning:** Never set `server.hmr.host` to a public IP or expose the Vite dev server to the internet, as this can create security vulnerabilities.
 
+## Redis/Valkey Setup
+
+The application supports both Redis and Valkey servers. Use environment variables to specify which server and CLI tools to use:
+
+```bash
+# Set these in your shell profile or .env file
+export REDIS_SERVER=redis-server  # or valkey-server
+export REDIS_CLI=redis-cli        # or valkey-cli
+```
+
+If not set, defaults to `valkey-server` and `valkey-cli`.
+
+**Package.json scripts:**
+```bash
+pnpm run redis:start     # Start server in daemon mode
+pnpm run redis:start:fg  # Start server in foreground
+pnpm run redis:stop      # Stop server
+pnpm run redis:status    # Check if server is running
+pnpm run redis:clean     # Clean Redis data
+```
+
 ## Setting up Pre-commit Hooks
 
 We use the `pre-commit` framework to maintain code quality and consistency.
---FILE---
@@ -6,7 +6,7 @@ This guide covers installing OnetimeSecret manually, whether you're working with
 
 Required components:
 - [Redis Server](https://redis.io/download) (version 5 or higher)
-- [Ruby](https://www.ruby-lang.org/en/downloads/) (version 3.1 or higher)
+- [Ruby](https://www.ruby-lang.org/en/downloads/) (version 3.1 or higher, ideally 3.4)
 - [Bundler](https://bundler.io/) (version 2.5.x)
 - [Node.js](https://nodejs.org/en/download/) (version 20 or higher)
 - [pnpm](https://pnpm.io/installation) (version 9.2 or higher)
---FILE---
@@ -31,11 +31,11 @@
     "podman:run": "podman run --rm -it onetimesecret",
     "preview": "vite preview",
     "preview:local": "vite preview --config vite.config.local.ts",
-    "redis:start": "redis-server --port 2121 --save \"\" --appendonly no --daemonize yes",
-    "redis:start:fg": "redis-server --port 2121 --save \"\" --appendonly no",
-    "redis:stop": "redis-cli -p 2121 shutdown",
     "redis:clean": "REDIS_URL='redis://127.0.0.1:2121/0' ruby support/clean_redis.rb --all",
-    "redis:status": "redis-cli -p 2121 ping",
+    "redis:start": "${REDIS_SERVER:-valkey-server}  --port 2121 --save \"\" --appendonly no --daemonize yes",
+    "redis:start:fg": "${REDIS_SERVER:-valkey-server}  --port 2121 --save \"\" --appendonly no",
+    "redis:stop": "${REDIS_CLI:-valkey-cli} -p 2121 shutdown",
+    "redis:status": "${REDIS_CLI:-valkey-cli} -p 2121 ping",
     "rubocop": "bundle exec rubocop --config .rubocop.yml --fail-level warning",
     "rubocop:version": "bundle exec rubocop --config .rubocop.yml --verbose_version",
     "rubocop:version:pnpm": "pnpm run rubocop:version",
---FILE---
@@ -11,7 +11,7 @@
 #
 # We support versions of Ruby that are still in normal maintenance.
 #
-ruby '>= 3.1.5'
+ruby '>= 3.4'
 
 source 'https://rubygems.org/'
 
---FILE---
@@ -317,7 +317,7 @@ DEPENDENCIES
   xdg
 
 RUBY VERSION
-   ruby 3.3.5p100
+   ruby 3.4.4p34
 
 BUNDLED WITH
    2.6.6
---FILE---
@@ -19,11 +19,11 @@ Required components:
 First, verify if you have the required dependencies:
 
 ```bash
-ruby --version       # Should be 3.1+
-bundler --version    # Should be 2.5.x
-node --version       # Should be 20+
-pnpm --version       # Should be 9.2+
-redis-server -v      # Should be 5+
+ruby --version       # Ideally 3.4+
+bundler --version    # Ideally 2.6.x
+node --version       # Ideally 22+
+pnpm --version       # Ideally 10.11+
+valkey-server -v     # Ideally 5+, or redis-server
 ```
 
 For a fresh system installation, follow these steps:
@@ -41,7 +41,7 @@ Install system dependencies:
 ```bash
 # For Debian/Ubuntu systems:
 sudo apt update
-sudo apt install -y git curl build-essential libyaml-dev libffi-dev redis-server ruby3.1 ruby3.1-dev
+sudo apt install -y git curl build-essential libyaml-dev libffi-dev valkey-server ruby3.1 ruby3.1-dev
 
 # Install package managers
 sudo gem install bundler
@@ -50,10 +50,13 @@ sudo apt install -y nodejs
 sudo npm install -g pnpm@latest
 
 # Start Redis server
-sudo service redis-server start
+sudo service valkey-server start
 ```
+> [!WARNING]
+> Ruby 3.4 is probably not available via the Debian package manager. Keep 3.1 as the system version and use [rbenv](https://github.com/rbenv/rbenv) or [asdf](https://asdf-vm.com/) to install Ruby 3.4.
 
-> **Note:** If you see audit-related errors when installing pnpm with sudo, this is normal in containers or minimal systems where audit capabilities are limited.
+> [!INFO]
+> If you see audit-related errors when installing pnpm with sudo, this is normal in containers or minimal systems where audit capabilities are limited.
 
 ### 2. Get the Source Code
 
---FILE---
@@ -11,7 +11,7 @@
 #
 # We support versions of Ruby that are still in normal maintenance.
 #
-ruby '>= 3.1.5'
+ruby '>= 3.4'
 
 source 'https://rubygems.org/'
 
---FILE---
@@ -317,7 +317,7 @@ DEPENDENCIES
   xdg
 
 RUBY VERSION
-   ruby 3.3.5p100
+   ruby 3.4.4p34
 
 BUNDLED WITH
    2.6.6
---FILE---
@@ -19,11 +19,11 @@ Required components:
 First, verify if you have the required dependencies:
 
 ```bash
-ruby --version       # Should be 3.1+
-bundler --version    # Should be 2.5.x
-node --version       # Should be 20+
-pnpm --version       # Should be 9.2+
-redis-server -v      # Should be 5+
+ruby --version       # Ideally 3.4+
+bundler --version    # Ideally 2.6.x
+node --version       # Ideally 22+
+pnpm --version       # Ideally 10.11+
+valkey-server -v     # Ideally 5+, or redis-server
 ```
 
 For a fresh system installation, follow these steps:
@@ -41,7 +41,7 @@ Install system dependencies:
 ```bash
 # For Debian/Ubuntu systems:
 sudo apt update
-sudo apt install -y git curl build-essential libyaml-dev libffi-dev redis-server ruby3.1 ruby3.1-dev
+sudo apt install -y git curl build-essential libyaml-dev libffi-dev valkey-server ruby3.1 ruby3.1-dev
 
 # Install package managers
 sudo gem install bundler
@@ -50,10 +50,13 @@ sudo apt install -y nodejs
 sudo npm install -g pnpm@latest
 
 # Start Redis server
-sudo service redis-server start
+sudo service valkey-server start
 ```
+> [!WARNING]
+> Ruby 3.4 is probably not available via the Debian package manager. Keep 3.1 as the system version and use [rbenv](https://github.com/rbenv/rbenv) or [asdf](https://asdf-vm.com/) to install Ruby 3.4.
 
-> **Note:** If you see audit-related errors when installing pnpm with sudo, this is normal in containers or minimal systems where audit capabilities are limited.
+> [!INFO]
+> If you see audit-related errors when installing pnpm with sudo, this is normal in containers or minimal systems where audit capabilities are limited.
 
 ### 2. Get the Source Code
 
---FILE---
@@ -11,7 +11,7 @@
 #
 # We support versions of Ruby that are still in normal maintenance.
 #
-ruby '>= 3.1.5'
+ruby '>= 3.4'
 
 source 'https://rubygems.org/'
 
---FILE---
@@ -317,7 +317,7 @@ DEPENDENCIES
   xdg
 
 RUBY VERSION
-   ruby 3.3.5p100
+   ruby 3.4.4p34
 
 BUNDLED WITH
    2.6.6
---FILE---
@@ -51,6 +51,27 @@ export default defineConfig({
 
 > **Security Warning:** Never set `server.hmr.host` to a public IP or expose the Vite dev server to the internet, as this can create security vulnerabilities.
 
+## Redis/Valkey Setup
+
+The application supports both Redis and Valkey servers. Use environment variables to specify which server and CLI tools to use:
+
+```bash
+# Set these in your shell profile or .env file
+export REDIS_SERVER=redis-server  # or valkey-server
+export REDIS_CLI=redis-cli        # or valkey-cli
+```
+
+If not set, defaults to `valkey-server` and `valkey-cli`.
+
+**Package.json scripts:**
+```bash
+pnpm run redis:start     # Start server in daemon mode
+pnpm run redis:start:fg  # Start server in foreground
+pnpm run redis:stop      # Stop server
+pnpm run redis:status    # Check if server is running
+pnpm run redis:clean     # Clean Redis data
+```
+
 ## Setting up Pre-commit Hooks
 
 We use the `pre-commit` framework to maintain code quality and consistency.
---FILE---
@@ -6,7 +6,7 @@ This guide covers installing OnetimeSecret manually, whether you're working with
 
 Required components:
 - [Redis Server](https://redis.io/download) (version 5 or higher)
-- [Ruby](https://www.ruby-lang.org/en/downloads/) (version 3.1 or higher)
+- [Ruby](https://www.ruby-lang.org/en/downloads/) (version 3.1 or higher, ideally 3.4)
 - [Bundler](https://bundler.io/) (version 2.5.x)
 - [Node.js](https://nodejs.org/en/download/) (version 20 or higher)
 - [pnpm](https://pnpm.io/installation) (version 9.2 or higher)
@@ -19,11 +19,11 @@ Required components:
 First, verify if you have the required dependencies:
 
 ```bash
-ruby --version       # Should be 3.1+
-bundler --version    # Should be 2.5.x
-node --version       # Should be 20+
-pnpm --version       # Should be 9.2+
-redis-server -v      # Should be 5+
+ruby --version       # Ideally 3.4+
+bundler --version    # Ideally 2.6.x
+node --version       # Ideally 22+
+pnpm --version       # Ideally 10.11+
+valkey-server -v     # Ideally 5+, or redis-server
 ```
 
 For a fresh system installation, follow these steps:
@@ -41,7 +41,7 @@ Install system dependencies:
 ```bash
 # For Debian/Ubuntu systems:
 sudo apt update
-sudo apt install -y git curl build-essential libyaml-dev libffi-dev redis-server ruby3.1 ruby3.1-dev
+sudo apt install -y git curl build-essential libyaml-dev libffi-dev valkey-server ruby3.1 ruby3.1-dev
 
 # Install package managers
 sudo gem install bundler
@@ -50,10 +50,13 @@ sudo apt install -y nodejs
 sudo npm install -g pnpm@latest
 
 # Start Redis server
-sudo service redis-server start
+sudo service valkey-server start
 ```
+> [!WARNING]
+> Ruby 3.4 is probably not available via the Debian package manager. Keep 3.1 as the system version and use [rbenv](https://github.com/rbenv/rbenv) or [asdf](https://asdf-vm.com/) to install Ruby 3.4.
 
-> **Note:** If you see audit-related errors when installing pnpm with sudo, this is normal in containers or minimal systems where audit capabilities are limited.
+> [!INFO]
+> If you see audit-related errors when installing pnpm with sudo, this is normal in containers or minimal systems where audit capabilities are limited.
 
 ### 2. Get the Source Code
 
---FILE---
@@ -31,11 +31,11 @@
     "podman:run": "podman run --rm -it onetimesecret",
     "preview": "vite preview",
     "preview:local": "vite preview --config vite.config.local.ts",
-    "redis:start": "redis-server --port 2121 --save \"\" --appendonly no --daemonize yes",
-    "redis:start:fg": "redis-server --port 2121 --save \"\" --appendonly no",
-    "redis:stop": "redis-cli -p 2121 shutdown",
     "redis:clean": "REDIS_URL='redis://127.0.0.1:2121/0' ruby support/clean_redis.rb --all",
-    "redis:status": "redis-cli -p 2121 ping",
+    "redis:start": "${REDIS_SERVER:-valkey-server}  --port 2121 --save \"\" --appendonly no --daemonize yes",
+    "redis:start:fg": "${REDIS_SERVER:-valkey-server}  --port 2121 --save \"\" --appendonly no",
+    "redis:stop": "${REDIS_CLI:-valkey-cli} -p 2121 shutdown",
+    "redis:status": "${REDIS_CLI:-valkey-cli} -p 2121 ping",
     "rubocop": "bundle exec rubocop --config .rubocop.yml --fail-level warning",
     "rubocop:version": "bundle exec rubocop --config .rubocop.yml --verbose_version",
     "rubocop:version:pnpm": "pnpm run rubocop:version",
---FILE---
@@ -134,9 +134,9 @@ def start_internal(config)
           @error  = nil
 
           begin
+            OT.li "[ServiceProvider] Started #{@name} (#{@type})"
             start(config)
             @status = STATUS_RUNNING
-            OT.li "[ServiceProvider] Started #{@name} (#{@type})"
           rescue StandardError => ex
             @status = STATUS_ERROR
             @error  = ex
---FILE---
@@ -52,7 +52,7 @@ def start(config)
             model_class.redis = Familia.redis(db_index)
             ping_result       = model_class.redis.ping
 
-            log "Connected #{model_sym} to DB #{db_index} (#{ping_result})"
+            debug "Connected #{model_sym} to DB #{db_index} (#{ping_result})"
           end
 
           # Register successful connection
---FILE---
@@ -46,7 +46,7 @@ def start_all(config, connect_to_db: true)
         providers << System::PrepareEmailers.new
         providers << System::LocaleProvider.new
         providers << System::AuthenticationProvider.new
-        providers << System::PrintLogBanner.new
+        providers << System::PrintBootReceipt.new
 
         # Start providers in priority order
         allsorts_and_start(providers, config)
---FILE---
@@ -1,4 +1,4 @@
-# lib/onetime/services/system/print_log_banner.rb
+# lib/onetime/services/system/print_boot_receipt.rb
 
 require 'json'
 
@@ -45,12 +45,12 @@ def render
       end
 
       ##
-      # LogBannerProvider
+      # PrintBootReceipt
       #
       # Prints a formatted banner with system and configuration information at startup.
       # Now uses ReceiptGenerator for consistent formatting.
       #
-      class PrintLogBanner < ServiceProvider
+      class PrintBootReceipt < ServiceProvider
         using IndifferentHashAccess
 
         def initialize
@@ -210,7 +210,8 @@ def print_enhanced_log_banner(config)
           generator.add_section(FooterSection.new(generator,
             messages: [
               'Thank you for using ONETIME APP',
-              'Secure secret sharing service',
+              # 'Secure secret sharing service',
+              'Your own private secret service',
               'https://github.com/onetimesecret',
             ],
           ),
---FILE---
@@ -50,8 +50,6 @@ public/web/dist/
 etc/config*
 etc/*.yaml
 support/schemas/
-etc/mutable_settings*
-!etc/mutable_settings.example.yaml
 !fly.toml
 .github/*md
 .eslintcache
---FILE---
@@ -21,14 +21,14 @@ def get_stats
       end
 
       def get_config
-        retrieve_records(V2::Logic::Colonel::GetMutableSettings, auth_type: :colonels)
+        retrieve_records(V2::Logic::Colonel::GetMutableConfig, auth_type: :colonels)
       end
 
       def update_config
         process_action(
-          V2::Logic::Colonel::UpdateMutableSettings,
-          'Mutable settings updated successfully.',
-          'Mutable settings could not be updated.',
+          V2::Logic::Colonel::UpdateMutableConfig,
+          'Mutable Config updated successfully.',
+          'Mutable Config could not be updated.',
           auth_type: :colonels,
         )
       end
---FILE---
@@ -11,5 +11,5 @@ module Colonel
 
 require_relative 'colonel/get_colonel_info'
 require_relative 'colonel/get_colonel_stats'
-require_relative 'colonel/get_mutable_settings'
-require_relative 'colonel/update_mutable_settings'
+require_relative 'colonel/get_mutable_config'
+require_relative 'colonel/update_mutable_config'
---FILE---
@@ -1,11 +1,11 @@
-# apps/api/v2/logic/colonel/get_mutable_settings.rb
+# apps/api/v2/logic/colonel/get_mutable_config.rb
 
 require_relative '../base'
 
 module V2
   module Logic
     module Colonel
-      class GetMutableSettings < V2::Logic::Base
+      class GetMutableConfig < V2::Logic::Base
         attr_reader :current_record, :runtime_config
 
         def process_params
@@ -17,10 +17,10 @@ def raise_concerns
         end
 
         def process
-          @current_record = fetch_current_mutable_settings
+          @current_record = fetch_current_mutable_config
           @runtime_config  = build_runtime_configuration
 
-          OT.ld "[GetMutableSettings#process] Retrieved mutable settings with #{@runtime_config.keys.size} sections"
+          OT.ld "[GetMutableConfig#process] Retrieved mutable config with #{@runtime_config.keys.size} sections"
         end
 
         def success_data
@@ -32,28 +32,28 @@ def success_data
 
         private
 
-        # Safely fetch the current mutable settings, handling the case where none exists
-        def fetch_current_mutable_settings
-          MutableSettings.current
+        # Safely fetch the current mutable config, handling the case where none exists
+        def fetch_current_mutable_config
+          MutableConfig.current
         rescue Onetime::RecordNotFound
-          OT.ld '[GetMutableSettings#fetch_current_mutable_settings] No mutable settings found, using base config only'
+          OT.ld '[GetMutableConfig#fetch_current_mutable_config] No mutable config found, using base config only'
           nil
         end
 
         # Build configuration by directly merging colonel overrides with base sections
         def build_runtime_configuration
-          base_sections = MutableSettings.extract_mutable_settings(OT.conf)
-          OT.ld "[GetMutableSettings#build_runtime_configuration] Base sections: #{base_sections.keys}"
+          base_sections = MutableConfig.extract_mutable_config(OT.conf)
+          OT.ld "[GetMutableConfig#build_runtime_configuration] Base sections: #{base_sections.keys}"
 
           return base_sections unless current_record
 
           # Get the colonel overrides directly (with proper deserialization)
           colonel_overrides = current_record.filtered
-          OT.ld "[GetMutableSettings#build_runtime_configuration] Colonel overrides (raw): #{colonel_overrides}"
+          OT.ld "[GetMutableConfig#build_runtime_configuration] Colonel overrides (raw): #{colonel_overrides}"
 
           # Merge colonel overrides directly into base sections
           merged = OT::Configurator.deep_merge(base_sections, colonel_overrides)
-          OT.ld "[GetMutableSettings#build_runtime_configuration] Final merged result: #{merged}"
+          OT.ld "[GetMutableConfig#build_runtime_configuration] Final merged result: #{merged}"
 
           merged
         end
---FILE---
@@ -1,19 +1,19 @@
-# apps/api/v2/logic/colonel/update_mutable_settings.rb
+# apps/api/v2/logic/colonel/update_mutable_config.rb
 
 require_relative '../base'
 
 module V2
   module Logic
     module Colonel
-      class UpdateMutableSettings < V2::Logic::Base
+      class UpdateMutableConfig < V2::Logic::Base
         @safe_fields = [:interface, :secret_options, :mail, :limits,
                         :diagnostics].freeze
 
         attr_reader :config, :interface, :secret_options, :mail, :limits,
           :diagnostics, :greenlighted, :record
 
         def process_params
-          OT.ld "[UpdateMutableSettings#process_params] params: #{params.inspect}"
+          OT.ld "[UpdateMutableConfig#process_params] params: #{params.inspect}"
           # Accept config either directly or wrapped in a :config key
           @config = params[:config]
 
@@ -33,7 +33,7 @@ def process_params
             diagnostics: diagnostics,
           }
 
-          OT.ld '[UpdateMutableSettings#process_params] Extracted config sections: ' +
+          OT.ld '[UpdateMutableConfig#process_params] Extracted config sections: ' +
                 config_sections.map { |name, value| "#{name}=#{!!value}" }.join(', ')
         end
 
@@ -47,40 +47,40 @@ def raise_concerns
           # Ensure at least one valid field is present (not requiring all sections)
           present_fields = self.class.safe_fields & config_keys
 
-          OT.ld "[UpdateMutableSettings#raise_concerns] Present fields: #{present_fields.join(', ')}"
+          OT.ld "[UpdateMutableConfig#raise_concerns] Present fields: #{present_fields.join(', ')}"
           raise_form_error 'No valid configuration sections found' if present_fields.empty?
 
           # Log unsupported fields but don't error
           unsupported_fields = config_keys - self.class.safe_fields
-          OT.ld "[UpdateMutableSettings#raise_concerns] Ignoring unsupported fields: #{unsupported_fields.join(', ')}" unless unsupported_fields.empty?
+          OT.ld "[UpdateMutableConfig#raise_concerns] Ignoring unsupported fields: #{unsupported_fields.join(', ')}" unless unsupported_fields.empty?
         end
 
         def process
-          OT.ld '[UpdateMutableSettings#process] Persisting mutable settings'
+          OT.ld '[UpdateMutableConfig#process] Persisting mutable config'
 
-          OT.li "[UpdateMutableSettings#process] Interface: #{interface.inspect}" if interface
-          OT.li "[UpdateMutableSettings#process] Secret Options: #{secret_options.inspect}" if secret_options
-          OT.li "[UpdateMutableSettings#process] Mail: #{mail.inspect}" if mail
-          OT.li "[UpdateMutableSettings#process] Limits: #{limits.inspect}" if limits
-          OT.li "[UpdateMutableSettings#process] Diagnostics: #{diagnostics.inspect}" if diagnostics
+          OT.li "[UpdateMutableConfig#process] Interface: #{interface.inspect}" if interface
+          OT.li "[UpdateMutableConfig#process] Secret Options: #{secret_options.inspect}" if secret_options
+          OT.li "[UpdateMutableConfig#process] Mail: #{mail.inspect}" if mail
+          OT.li "[UpdateMutableConfig#process] Limits: #{limits.inspect}" if limits
+          OT.li "[UpdateMutableConfig#process] Diagnostics: #{diagnostics.inspect}" if diagnostics
 
           begin
             # Build the update fields - only include non-nil values
             update_fields = build_update_fields
 
-            # Create a new MutableSettings record with the updated values
-            @record = MutableSettings.create(**update_fields)
+            # Create a new MutableConfig record with the updated values
+            @record = MutableConfig.create(**update_fields)
 
             @greenlighted = true
-            OT.ld '[UpdateMutableSettings#process] Mutable settings persisted successfully'
+            OT.ld '[UpdateMutableConfig#process] Mutable Config persisted successfully'
           rescue StandardError => ex
-            OT.le "[UpdateMutableSettings#process] Failed to persist mutable settings: #{ex.message}"
+            OT.le "[UpdateMutableConfig#process] Failed to persist mutable config: #{ex.message}"
             raise_form_error "Failed to update configuration: #{ex.message}"
           end
         end
 
         def success_data
-          OT.ld '[UpdateMutableSettings#success_data] Returning updated mutable settings'
+          OT.ld '[UpdateMutableConfig#success_data] Returning updated mutable config'
 
           # Return the record and the sections that were provided
           {
---FILE---
@@ -1,7 +1,7 @@
 # apps/api/v2/models.rb
 
 require_relative 'models/mixins'
-require_relative 'models/mutable_settings'
+require_relative 'models/mutable_config'
 require_relative 'models/metadata'
 require_relative 'models/secret'
 require_relative 'models/session'
---FILE---
@@ -1,15 +1,15 @@
-# apps/api/v2/models/mutable_settings.rb
+# apps/api/v2/models/mutable_config.rb
 
-# Mutable Settings
+# Mutable Configuration
 #
 # Representation of the subset of the full YAML configuration that we
-# make available to be modified in the colonel. The mutable settings
+# make available to be modified in the colonel. The mutable config
 # saved in Redis then supercedes the equivalent YAML configuration.
 module V2
-  class MutableSettings < Familia::Horreum
+  class MutableConfig < Familia::Horreum
     include Gibbler::Complex
 
-    # The top-level mutable settings mapped to their equivalents in
+    # The top-level mutable config mapped to their equivalents in
     # the old YAML format (<v0.23.0).
     unless defined?(FIELD_MAPPINGS)
       FIELD_MAPPINGS = {
@@ -64,7 +64,7 @@ class MutableSettings < Familia::Horreum
     def init
       @configid ||= generate_id
 
-      OT.ld "[MutableSettings.init] #{configid} #{rediskey}"
+      OT.ld "[MutableConfig.init] #{configid} #{rediskey}"
     end
 
     # Serialize complex data to JSON when setting fields
@@ -166,28 +166,28 @@ def filtered
     # end
 
     class << self
-      # Extracts the sections that mutable settings manages from the full
+      # Extracts the sections that mutable config manages from the full
       # single-file config (i.e. old format). this can still be useful in
       # future if we want to have a convertor around for a while to allow
       # for migrations to v0.23+.
-      def extract_mutable_settings(config)
+      def extract_mutable_config(config)
         FIELD_MAPPINGS.transform_values do |path|
           path.length == 1 ? config[path[0]] : config.dig(*path)
         end
       end
 
-      # Takes a mutable settings hash or instance and constructs a new hash
+      # Takes a mutable config hash or instance and constructs a new hash
       # with the same structure as the Onetime YAML configuration.
       #
       # TODO: Remove on account of having the new config operational
       def construct_onetime_config(config)
-        mutable_settings_hash = config.is_a?(Hash) ? config : config.to_h
-        mutable_settings_hash.transform_keys!(&:to_sym)
+        mutable_config_hash = config.is_a?(Hash) ? config : config.to_h
+        mutable_config_hash.transform_keys!(&:to_sym)
 
         result = {}
 
         FIELD_MAPPINGS.each do |field, path|
-          value = mutable_settings_hash[field]
+          value = mutable_config_hash[field]
           # Skip empty/nil values to allow fallback to base config
           next unless value && !value.empty?
 
@@ -241,21 +241,21 @@ def create(**kwargs)
 
         obj  # Return the created object
       rescue Redis::BaseError => ex
-        OT.le "[MutableSettings.create] Redis error: #{ex.message}"
+        OT.le "[MutableConfig.create] Redis error: #{ex.message}"
         raise Onetime::Problem, 'Unable to create custom domain'
       end
 
-      # Simply instatiates a new MutableSettings object and checks if it exists.
+      # Simply instatiates a new MutableConfig object and checks if it exists.
       def exists?(identifier)
-        # The `parse`` method instantiates a new MutableSettings object but does
+        # The `parse`` method instantiates a new MutableConfig object but does
         # not save it to Redis. We do that here to piggyback on the inital
         # validation and parsing. We use the derived identifier to load
         # the object from Redis using
         obj = load(identifier)
-        OT.ld "[MutableSettings.exists?] Got #{obj} for #{identifier}"
+        OT.ld "[MutableConfig.exists?] Got #{obj} for #{identifier}"
         obj.exists?
       rescue Onetime::Problem => ex
-        OT.le "[MutableSettings.exists?] #{ex.message}"
+        OT.le "[MutableConfig.exists?] #{ex.message}"
         OT.ld ex.backtrace.join("\n")
         false
       end
---FILE---
@@ -65,7 +65,7 @@ storage:
       rate_limit: <%= ENV['REDIS_DBS_RATE_LIMIT'] || 2 %>
       feedback: <%= ENV['REDIS_DBS_FEEDBACK'] || 11 %>
       exception_info: <%= ENV['REDIS_DBS_EXCEPTION_INFO'] || 12 %>
-      mutable_settings: <%= ENV['REDIS_DBS_MUTABLE_SETTINGS'] || 15 %>
+      mutable_config: <%= ENV['REDIS_DBS_MUTABLE_CONFIG'] || 15 %>
 mail:
   connection:
     # Local Development with Mailpit
---FILE---
@@ -124,7 +124,7 @@ limits:
   update_domain_brand: 50
   view_colonel: 100
   external_redirect: 100
-  update_mutable_settings: 50
+  update_mutable_config: 50
 mail:
   validation:
     recipients:
---FILE---
@@ -26,4 +26,4 @@ storage:
       rate_limit: 0
       feedback: 0
       exception_info: 0
-      mutable_settings: 0
+      mutable_config: 0
---FILE---
@@ -725,7 +725,7 @@
         "update_branding": {
           "type": "number"
         },
-        "update_mutable_settings": {
+        "update_mutable_config": {
           "type": "number"
         },
         "view_colonel": {
---FILE---
@@ -675,7 +675,7 @@
         "update_branding": {
           "type": "number"
         },
-        "update_mutable_settings": {
+        "update_mutable_config": {
           "type": "number"
         },
         "view_colonel": {
---FILE---
@@ -37,7 +37,7 @@ module ThenWithDiff
     # diffs to be useful. Consider sorting them prior to diffing.
   }.freeze
 
-  # NOTE: We recently added a valkey-backed settings model V2::MutableSettings
+  # NOTE: We recently added a valkey-backed settings model V2::MutableConfig
   # which may seen at odds with this approach or potentially overlap. They
   # use valkey for different purposes though: the settings model represents
   # a timeline of settings objects including the current state; here we are
@@ -47,7 +47,7 @@ module ThenWithDiff
   # The URL for this key: redis://host/2/system:then_with_diff:history
   #
   # Other differences:
-  # * MutableSettings:
+  # * MutableConfig:
   #   * modified manually in the colonel UI.
   #   * keeps track of every version of the settings object
   # * Core configuration:
---FILE---
@@ -50,7 +50,7 @@ end
 
 ### Dynamic Configuration
 - **Static config**: YAML file (database URLs, core settings)
-- **Dynamic config**: Redis-stored config sections (interface, mail, limits, etc.) via MutableSettings
+- **Dynamic config**: Redis-stored config sections (interface, mail, limits, etc.) via MutableConfig
 - **Merged config**: Combined static + dynamic loaded into ServiceRegistry
 - **Unified access**: `OT.conf[:key]` or `Onetime.conf[:key]` for all configuration
 
@@ -78,8 +78,8 @@ end
 
 def merge_static_and_dynamic_config
   base_config = @static_config.dup
-  # MutableSettings.current handles versioning/rollback internally
-  dynamic_config = MutableSettings.current.to_h
+  # MutableConfig.current handles versioning/rollback internally
+  dynamic_config = MutableConfig.current.to_h
   base_config.deep_merge(dynamic_config)
 rescue Onetime::RecordNotFound
   base_config  # No dynamic config exists yet
@@ -154,7 +154,7 @@ Service providers are categorized by their primary role in initializing parts of
 
 -   **Instance Providers (`TYPE_INSTANCE`)**: These providers are responsible for creating an instance of a service object (e.g., a `LocaleService` object) and then registering that *object* with the `ServiceRegistry`. The application later retrieves this service object to interact with it.
 -   **Connection Providers (`TYPE_CONNECTION`)**: These providers focus on configuring external libraries, shared modules, or establishing connections to external systems (e.g., configuring an SMTP mailer library, setting up the primary database connection). They typically register the configured module/class itself or a status indicating its readiness.
--   **Config Providers (`TYPE_CONFIG`)**: These providers process, load, or compute configuration and runtime state, making it available through `ServiceRegistry.set_state(key, value)`. This includes merging dynamic settings (like those from `MutableSettings` in Redis) with static configuration, or deriving application state like feature flags or authentication parameters.
+-   **Config Providers (`TYPE_CONFIG`)**: These providers process, load, or compute configuration and runtime state, making it available through `ServiceRegistry.set_state(key, value)`. This includes merging dynamic settings (like those from `MutableConfig` in Redis) with static configuration, or deriving application state like feature flags or authentication parameters.
 
 Regardless of type, all providers leverage the `ServiceRegistry` to make their resulting services or state accessible system-wide, avoiding the need for global variables.
 
@@ -254,7 +254,7 @@ end
 ```ruby
 # All config accessed via unified interface:
 OT.conf[:storage]                    # From static YAML
-OT.conf[:user_interface]             # Merged static + dynamic (MutableSettings)
+OT.conf[:user_interface]             # Merged static + dynamic (MutableConfig)
 OT.conf[:mail]                       # Merged configuration for email settings
 
 # Runtime state and service access:
@@ -315,7 +315,7 @@ OT.state[:locales]                   # Clean state access
 Onetime::Services::ServiceRegistry.state[:runtime_config][:mail][:provider]
 ```
 
-This architecture enables config reloading without restart while maintaining cleaner boundaries than Rails' single-phase approach. Dynamic configuration integrates seamlessly through the existing ServiceRegistry pattern, with MutableSettings handling versioning complexity internally. The two-phase initialization and service provider pattern provides better error handling, debugging capabilities, and operational visibility than traditional Rails initializers.
+This architecture enables config reloading without restart while maintaining cleaner boundaries than Rails' single-phase approach. Dynamic configuration integrates seamlessly through the existing ServiceRegistry pattern, with MutableConfig handling versioning complexity internally. The two-phase initialization and service provider pattern provides better error handling, debugging capabilities, and operational visibility than traditional Rails initializers.
 
 ### Migration from 1000-Line YAML
 
---FILE---
@@ -97,7 +97,7 @@ def healthy?
           secret: 8,
           feedback: 11,
           exception_info: 12,
-          mutable_settings: 15,
+          mutable_config: 15,
         }
       end
 
---FILE---
@@ -8,62 +8,62 @@ module System
       #
       # Responsible for detecting whether this is the first time this
       # app is booting up with an empty database. Or if not, but there
-      # is no existing MutableSettings record in redis, it will read the
-      # defaults from etc/mutable_settings.yaml and create one.
+      # is no existing MutableConfig record in redis, it will read the
+      # defaults from etc/mutable_config.yaml and create one.
       #
       # If it is the first boot, it will print out some helpful information
       # to the user if there is any sort of error starting up.
       #
-      # After that it simply checks that MutableSettings.current record
+      # After that it simply checks that MutableConfig.current record
       # exists and is not empty. This provider is transitional and can
       # eventually be removed once there is a low chance any installs
       # still need to upgrade. Or after a sufficiently long time.
       class FirstBoot < ServiceProvider
         @base_path                     = ENV.fetch('ONETIME_HOME').freeze
-        @mutable_settings_defaults_path = File.join(@base_path, 'etc', 'mutable_settings.yaml').freeze
+        @mutable_config_defaults_path = File.join(@base_path, 'etc', 'mutable_config.yaml').freeze
 
         class << self
-          attr_reader :base_path, :mutable_settings_defaults_path
+          attr_reader :base_path, :mutable_config_defaults_path
         end
 
         def initialize
           super(:first_boot, type: TYPE_CONFIG, priority: 20)
           @first_boot = nil
         end
 
-        # Sets up mutable settings by checking for existing override
+        # Sets up mutable config by checking for existing override
         # configuration in Redis and merging it with YAML configuration.
-        # Creates initial mutable settings record on first boot.
+        # Creates initial mutable config record on first boot.
         #
         def start(config)
-          OT.ld '[BOOT.first_boot] Setting up mutable settings...'
+          OT.ld '[BOOT.first_boot] Setting up mutable config...'
 
           # Check if this is the first boot by looking for existing data
           is_first_boot = detect_first_boot
           OT.ld "[BOOT.first_boot] First boot detected: #{is_first_boot}"
 
-          # Check for existing mutable settings
+          # Check for existing mutable config
           dynamic_config = begin
-            V2::MutableSettings.current
+            V2::MutableConfig.current
           rescue OT::RecordNotFound => ex
-            OT.ld "[BOOT.first_boot] No existing mutable settings found: #{ex.message}"
+            OT.ld "[BOOT.first_boot] No existing mutable config found: #{ex.message}"
             nil
           end
 
           if dynamic_config
-            OT.li "[BOOT.first_boot] Found existing mutable settings: #{dynamic_config.rediskey}"
-            # Merge existing mutable settings with YAML configuration
-            # merge_mutable_settings(dynamic_config)
+            OT.li "[BOOT.first_boot] Found existing mutable config: #{dynamic_config.rediskey}"
+            # Merge existing mutable config with YAML configuration
+            # merge_mutable_config(dynamic_config)
 
           else
-            # Create initial mutable settings from current YAML configuration
-            create_initial_mutable_settings(config)
+            # Create initial mutable config from current YAML configuration
+            create_initial_mutable_config(config)
           end
         rescue Redis::CannotConnectError => ex
-          OT.lw "[BOOT.first_boot] Cannot connect to Redis for mutable settings setup: #{ex.message}"
+          OT.lw "[BOOT.first_boot] Cannot connect to Redis for mutable config setup: #{ex.message}"
           OT.lw '[BOOT.first_boot] Falling back to YAML configuration only'
         rescue StandardError => ex
-          OT.le "[BOOT.first_boot] Error during mutable settings setup: #{ex.message}"
+          OT.le "[BOOT.first_boot] Error during mutable config setup: #{ex.message}"
           OT.ld ex.backtrace.join("\n")
           OT.lw '[BOOT.first_boot] Falling back to YAML configuration only'
         ensure
@@ -72,7 +72,7 @@ def start(config)
               Have you run the 1452 migration yet? Run:
                     `bundle exec bin/ots migrate --run 1452`
 
-              If you have, make sure etc/config.yaml and mutable_settings.yaml
+              If you have, make sure etc/config.yaml and mutable_config.yaml
               files exist. In a pinch you can copy the files from etc/defaults
               to etc/ (just remove the "defaults." in the name).
             BOOT
@@ -95,21 +95,21 @@ def detect_first_boot
           end
         end
 
-        # Creates initial mutable settings record from current YAML configuration
-        def create_initial_mutable_settings(_config)
-          OT.ld '[BOOT.first_boot] Creating initial mutable settings from YAML...'
+        # Creates initial mutable config record from current YAML configuration
+        def create_initial_mutable_config(_config)
+          OT.ld '[BOOT.first_boot] Creating initial mutable config from YAML...'
 
-          path             = self.class.mutable_settings_defaults_path
+          path             = self.class.mutable_config_defaults_path
           default_settings = OT::Configurator.load_with_impunity!(path)
 
           raise 'Missing required settings' if (default_settings || {}).empty?
 
-          # mutable_settings_data           = V2::MutableSettings.extract_mutable_settings(OT.conf)
+          # mutable_config_data           = V2::MutableConfig.extract_mutable_config(OT.conf)
           default_settings[:comment] = "Initial configuration via #{path}"
           default_settings[:custid]  = nil # No customer owner for initial config
 
-          new_config = V2::MutableSettings.create(**default_settings)
-          OT.ld "[BOOT.first_boot] Created initial mutable settings: #{new_config.rediskey}"
+          new_config = V2::MutableConfig.create(**default_settings)
+          OT.ld "[BOOT.first_boot] Created initial mutable config: #{new_config.rediskey}"
         end
 
       end
---FILE---
@@ -2,29 +2,29 @@
 
 require_relative '../service_provider'
 
-# Load MutableSettings model for dynamic configuration
-require 'v2/models/mutable_settings'
+# Load MutableConfig model for dynamic configuration
+require 'v2/models/mutable_config'
 
 module Onetime
   module Services
     module System
       ##
       # Runtime Configuration Service Provider
       #
-      # Merges static configuration with dynamic MutableSettings from Redis
+      # Merges static configuration with dynamic MutableConfig from Redis
       # and makes the merged result available through ServiceRegistry.
       # This provider runs early in the service startup sequence so other
       # providers can access the unified configuration.
       #
-      # Dynamic settings managed by MutableSettings:
+      # Dynamic settings managed by MutableConfig:
       # - Interface configuration (branding, footer links)
       # - Secret options (TTL settings)
       # - Mail configuration
       # - Rate limits
       # - Diagnostics settings
       #
       class RuntimeConfigService < ServiceProvider
-        # No default config needed - MutableSettings handles defaults internally
+        # No default config needed - MutableConfig handles defaults internally
 
         def initialize
           # High priority - load early
@@ -45,8 +45,8 @@ def start(config)
             return warn('Existing merged configuration found, exiting early')
           end
 
-          log('Fetching MutableSettings from Redis.')
-          # Merge static config with dynamic MutableSettings
+          log('Fetching MutableConfig from Redis.')
+          # Merge static config with dynamic MutableConfig
           runtime_config = merge_static_and_dynamic_config(config)
 
           # TOOD: Anything going in to set_state should be deep frozen
@@ -70,25 +70,25 @@ def reload(new_config)
         end
 
         ##
-        # Health check - verify MutableSettings accessibility
+        # Health check - verify MutableConfig accessibility
         #
-        # @return [Boolean] true if MutableSettings is accessible
+        # @return [Boolean] true if MutableConfig is accessible
         def healthy?
           super && redis_available?
         end
 
         private
 
         ##
-        # Merge static configuration with dynamic MutableSettings
+        # Merge static configuration with dynamic MutableConfig
         #
         # @param static_config [Hash] Static configuration from YAML
         # @return [Hash] Merged configuration
         def merge_static_and_dynamic_config(static_config)
           base_config = static_config.dup
 
-          # Load current MutableSettings and convert to Onetime config format
-          current_settings = V2::MutableSettings.current
+          # Load current MutableConfig and convert to Onetime config format
+          current_settings = V2::MutableConfig.current
           dynamic_config   = current_settings.safe_dump
 
           # Deep merge dynamic config over static config
@@ -97,31 +97,31 @@ def merge_static_and_dynamic_config(static_config)
           debug("Merged #{dynamic_config.keys.size} dynamic config sections")
           merged
         rescue Onetime::RecordNotFound
-          log('No MutableSettings found, using static configuration only')
+          log('No MutableConfig found, using static configuration only')
           base_config
         rescue StandardError => ex
-          error("Failed to load MutableSettings: #{ex.message}")
+          error("Failed to load MutableConfig: #{ex.message}")
           log('Falling back to static configuration only')
           base_config
         end
 
         ##
-        # Check if MutableSettings is available
+        # Check if MutableConfig is available
         #
-        # @return [Boolean] true if MutableSettings is accessible
-        def mutable_settings_available?
-          defined?(V2::MutableSettings) && V2::MutableSettings.respond_to?(:current)
+        # @return [Boolean] true if MutableConfig is accessible
+        def mutable_config_available?
+          defined?(V2::MutableConfig) && V2::MutableConfig.respond_to?(:current)
         end
 
         ##
-        # Check if Redis is available for MutableSettings operations
+        # Check if Redis is available for MutableConfig operations
         #
         # @return [Boolean] true if Redis is accessible
         def redis_available?
-          return false unless mutable_settings_available?
+          return false unless mutable_config_available?
 
-          # Try to access MutableSettings to test Redis connectivity
-          V2::MutableSettings.current
+          # Try to access MutableConfig to test Redis connectivity
+          V2::MutableConfig.current
           true
         rescue Onetime::RecordNotFound
           # No current settings is fine - Redis is available
---FILE---
@@ -28,7 +28,7 @@ def initialize
         end
 
         def start(*)
-          # Need to grab from MutableSettings
+          # Need to grab from MutableConfig
           set_state(:user_interface, {})
         end
 
---FILE---
@@ -4,7 +4,7 @@
 # Configuration Separation Migration Script
 #
 # Purpose: Separates monolithic config.example.yaml into static and mutable configuration files.
-# Static config goes to etc/config.yaml, mutable config gets loaded into V2::MutableSettings.
+# Static config goes to etc/config.yaml, mutable config gets loaded into V2::MutableConfig.
 #
 # **NOTE**: The reason we use `yq` even though it adds a system dependency is that
 # it can transform YAML _with_ comments and preserve their structure.
---FILE---
@@ -30,7 +30,7 @@
 #   # Clear only OneTimeSecret keys
 #   $ ruby support/clean_redis.rb --pattern "onetime:*" --force
 #
-#   # Clear mutable settings keys only
+#   # Clear mutable config keys only
 #   $ ruby support/clean_redis.rb --pattern "*colonelconfig*" --force
 #
 #   # Clear test environment
---FILE---
@@ -1,23 +1,19 @@
-// src/composables/useMutableSettings.ts
-
-import {
-  mutableSettingsSchema,
-  type MutableSettingsDetails,
-} from '@/schemas/api/endpoints/colonel';
-import { useNotificationsStore } from '@/stores';
-import { useMutableSettingsStore } from '@/stores/mutableSettingsStore';
+// src/composables/useMutableConfig.ts
+
+import { mutableConfigSchema, type MutableConfigDetails } from '@/schemas/api/endpoints/colonel';
+import { useNotificationsStore, useMutableConfigStore } from '@/stores';
 import { computed, nextTick, ref } from 'vue';
 import { useI18n } from 'vue-i18n';
 import { z } from 'zod/v4';
 import { useAsyncHandler, type AsyncHandlerOptions } from './useAsyncHandler';
 
-// Use the keys of the mutableSettingsSchema.shape as ConfigSectionKey
-export type ConfigSectionKey = keyof typeof mutableSettingsSchema.shape;
+// Use the keys of the mutableConfigSchema.shape as ConfigSectionKey
+export type ConfigSectionKey = keyof typeof mutableConfigSchema.shape;
 
 /* eslint-disable max-lines-per-function */
-export function useMutableSettings() {
+export function useMutableConfig() {
   const { t } = useI18n();
-  const store = useMutableSettingsStore();
+  const store = useMutableConfigStore();
   const notifications = useNotificationsStore();
 
   // State
@@ -46,7 +42,7 @@ export function useMutableSettings() {
     setLoading: (loading) => (isSaving.value = loading),
     onError: (err) => {
       errorMessage.value = err.message || t('web.colonel.errorSavingConfig');
-      console.error('Error in mutable settings:', err);
+      console.error('Error in mutable config:', err);
     },
   };
 
@@ -62,7 +58,7 @@ export function useMutableSettings() {
         parsedJsonForZod = JSON.parse(content);
       }
 
-      const sectionSchema = mutableSettingsSchema.shape[section];
+      const sectionSchema = mutableConfigSchema.shape[section];
       const validationResult = sectionSchema.safeParse(parsedJsonForZod);
 
       if (validationResult.success) {
@@ -140,7 +136,7 @@ export function useMutableSettings() {
 
   // Initialize section editors
   const initializeSectionEditors = (
-    configData: MutableSettingsDetails | null,
+    configData: MutableConfigDetails | null,
     configSections: Array<{ key: ConfigSectionKey }>
   ) => {
     isProgrammaticChange.value = true; // <-- Set flag before programmatic changes
@@ -235,12 +231,12 @@ export function useMutableSettings() {
       }
 
       // Create a payload with only the current section's data
-      const payload: Partial<MutableSettingsDetails> = {};
+      const payload: Partial<MutableConfigDetails> = {};
       payload[currentSection] = JSON.parse(sectionEditors.value[currentSection]);
 
       try {
         // Send only the current section for update
-        await store.update(payload as MutableSettingsDetails);
+        await store.update(payload as MutableConfigDetails);
 
         // Remove from modified sections
         modifiedSections.value.delete(currentSection);
@@ -299,7 +295,7 @@ export function useMutableSettings() {
       }
 
       // Combine all section editors into a single config object
-      const combinedConfig: Partial<MutableSettingsDetails> = {};
+      const combinedConfig: Partial<MutableConfigDetails> = {};
 
       for (const section of configSections) {
         const sectionContent = sectionEditors.value[section.key];
@@ -310,7 +306,7 @@ export function useMutableSettings() {
 
       // Validate the combined config against the schema
       try {
-        mutableSettingsSchema.parse(combinedConfig);
+        mutableConfigSchema.parse(combinedConfig);
       } catch (validationError) {
         if (validationError instanceof z.ZodError) {
           const firstError = validationError.issues[0];
@@ -323,7 +319,7 @@ export function useMutableSettings() {
       }
 
       // Update config and refetch
-      await store.update(combinedConfig as MutableSettingsDetails);
+      await store.update(combinedConfig as MutableConfigDetails);
       // await store.fetch();
 
       // Clear all modified sections
---FILE---
@@ -427,8 +427,8 @@
         "manageAccountsDesc": "User account administration",
         "configureDomains": "Configure Domains",
         "configureDomainsDesc": "Domain and DNS settings",
-        "mutableSettings": "Mutable Settings",
-        "mutableSettingsDesc": "Application configuration"
+        "mutableConfig": "Mutable Configuration",
+        "mutableConfigDesc": "Application configuration"
       }
     },
     "feedback": {
---FILE---
@@ -31,8 +31,8 @@ const routes: Array<RouteRecordRaw> = [
   },
   {
     path: '/colonel/settings',
-    name: 'MutableSettings',
-    component: () => import('@/views/colonel/MutableSettings.vue'),
+    name: 'MutableConfig',
+    component: () => import('@/views/colonel/MutableConfig.vue'),
     meta: defaultMeta,
     props: true,
   },
---FILE---
@@ -160,15 +160,15 @@ const limitsSchema = z.object({
   update_domain_brand: z.number().optional(),
   view_colonel: z.number().optional(),
   external_redirect: z.number().optional(),
-  update_mutable_settings: z.number().optional(),
+  update_mutable_config: z.number().optional(),
 });
 
 /**
- * MutableSettingsSchema defines the top-level structure of the settings.
+ * MutableConfigSchema defines the top-level structure of the settings.
  * Each section references deeper schemas defined elsewhere.
  * Using .optional() to handle partial settings data during initialization.
  */
-export const mutableSettingsSchema = z.object({
+export const mutableConfigSchema = z.object({
   interface: interfaceSchema.optional(),
   secret_options: secretOptionsSchema.optional(),
   mail: mailSchema.optional(),
@@ -183,7 +183,7 @@ export const mutableSettingsSchema = z.object({
   // internationalization: z.record(z.any()).optional(),
 });
 
-export const mutableSettingsDetailsSchema = mutableSettingsSchema.extend({
+export const mutableConfigDetailsSchema = mutableConfigSchema.extend({
   // This extension allows for additional fields in the future without breaking changes
   // All fields are optional with defaults to handle missing data
 });
@@ -247,5 +247,5 @@ export const colonelInfoDetailsSchema = z.object({
 // Export types
 export type ColonelStatsDetails = z.infer<typeof colonelStatsDetailsSchema>;
 export type ColonelInfoDetails = z.infer<typeof colonelInfoDetailsSchema>;
-export type MutableSettingsDetails = z.infer<typeof mutableSettingsDetailsSchema>;
+export type MutableConfigDetails = z.infer<typeof mutableConfigDetailsSchema>;
 export type RecentCustomer = z.infer<typeof recentCustomerSchema>;
---FILE---
@@ -5,7 +5,7 @@ import {
   checkAuthDetailsSchema,
 } from '@/schemas/api/endpoints/account';
 import {
-  mutableSettingsDetailsSchema,
+  mutableConfigDetailsSchema,
   colonelInfoDetailsSchema,
   colonelStatsDetailsSchema,
 } from '@/schemas/api/endpoints/colonel';
@@ -43,7 +43,7 @@ export const responseSchemas = {
   checkAuth: createApiResponseSchema(customerSchema, checkAuthDetailsSchema),
   colonelInfo: createApiResponseSchema(z.object({}), colonelInfoDetailsSchema),
   colonelStats: createApiResponseSchema(z.object({}), colonelStatsDetailsSchema),
-  mutableSettings: createApiResponseSchema(z.object({}), mutableSettingsDetailsSchema),
+  mutableConfig: createApiResponseSchema(z.object({}), mutableConfigDetailsSchema),
   concealData: createApiResponseSchema(concealDataSchema),
   customDomain: createApiResponseSchema(customDomainSchema, customDomainDetailsSchema),
   customer: createApiResponseSchema(customerSchema, checkAuthDetailsSchema),
@@ -77,7 +77,7 @@ export type BrandSettingsResponse = ResponseTypes['brandSettings'];
 export type CheckAuthResponse = ResponseTypes['checkAuth'];
 export type ColonelInfoResponse = ResponseTypes['colonelInfo'];
 export type ColonelStatsResponse = ResponseTypes['colonelStats'];
-export type MutableSettingsResponse = ResponseTypes['mutableSettings'];
+export type MutableConfigResponse = ResponseTypes['mutableConfig'];
 export type ConcealDataResponse = ResponseTypes['concealData'];
 export type CsrfResponse = ResponseTypes['csrf'];
 export type CustomDomainListResponse = ResponseTypes['customDomainList'];
---FILE---
@@ -10,7 +10,7 @@
  * - Decides what features are available and how things connect
  * - Gets loaded when the app starts up and doesn't change until restarted
  *
- * Mutable Config Schema (mutableSettingsSchema):
+ * Mutable Config Schema (mutableConfigSchema):
  * - Controls how the application behaves and what rules it follows
  * - Works within the limits set by the static config
  * - Can be changed while the app is running (without restarting)
@@ -20,9 +20,9 @@
  *    Static + Mutable → (merge) → Runtime Config → (filter) → Client Config
  *
  * Design Principle:
- * The configuration system keeps static and mutable settings separate,
+ * The configuration system keeps static and mutable config separate,
  * then combines them when the app runs. Static settings always win if
- * there's a conflict - mutable settings can't override them. The final
+ * there's a conflict - mutable config can't override them. The final
  * combined configuration becomes the single source of truth that contains
  * both what the system can do and how it should behave.
  *
---FILE---
@@ -46,8 +46,8 @@ const configSchema = z.object({
   limits: limitsSchema.optional(),
 });
 
-export const mutableSettingsDetailsSchema = configSchema.extend({}); // TODO: Revisit and remove
-export type MutableSettingsDetails = z.infer<typeof mutableSettingsDetailsSchema>;
+export const mutableConfigDetailsSchema = configSchema.extend({}); // TODO: Revisit and remove
+export type MutableConfigDetails = z.infer<typeof mutableConfigDetailsSchema>;
 
 export type Config = z.infer<typeof configSchema>;
 
---FILE---
@@ -4,7 +4,7 @@
  * Runtime Configuration Schema
  *
  * The runtime configuration combines static settings that define the application's
- * structure and capabilities with mutable settings that control behavior and rules.
+ * structure and capabilities with mutable config that control behavior and rules.
  * Static settings take precedence in conflicts, creating a unified configuration
  * that serves as the single source of truth for both what the system can do and
  * how it should operate.
---FILE---
@@ -61,7 +61,7 @@ const RATE_LIMIT_KEYS = [
   'check_status',
   'report_exception',
   'update_branding',
-  'update_mutable_settings',
+  'update_mutable_config',
   'view_colonel',
   'external_redirect',
 
---FILE---
@@ -2,7 +2,7 @@
 
 import { responseSchemas, type ColonelInfoDetails } from '@/schemas/api';
 import {
-  type MutableSettingsDetails,
+  type MutableConfigDetails,
   type ColonelStatsDetails,
 } from '@/schemas/api/endpoints/colonel';
 import { AxiosInstance } from 'axios';
@@ -21,13 +21,13 @@ export type ColonelInfoStore = {
   record: {} | null; // response is empty object
   details: ColonelInfoDetails;
   stats: ColonelStats | null;
-  config: MutableSettingsDetails | null;
+  config: MutableConfigDetails | null;
 
   // Actions
   fetchInfo: () => Promise<ColonelInfoDetails>;
   fetchStats: () => Promise<ColonelStats>;
-  fetchConfig: () => Promise<MutableSettingsDetails>;
-  updateConfig: (config: MutableSettingsDetails) => Promise<void>;
+  fetchConfig: () => Promise<MutableConfigDetails>;
+  updateConfig: (config: MutableConfigDetails) => Promise<void>;
   dispose: () => void;
   $reset: () => void;
 } & PiniaCustomProperties;
---FILE---
@@ -5,7 +5,7 @@
 export { useAccountStore } from './accountStore';
 export { useAuthStore } from './authStore';
 export { useBrandStore } from './brandStore';
-export { useMutableSettingsStore } from './mutableSettingsStore';
+export { useMutableConfigStore } from './mutableConfigStore';
 export { useColonelInfoStore } from './colonelInfoStore';
 export { useCsrfStore } from './csrfStore';
 export { useCustomerStore } from './customerStore';
---FILE---
@@ -1,68 +1,65 @@
-// stores/mutableSettingsStore.ts
+// stores/mutableConfigStore.ts
 
 import { responseSchemas } from '@/schemas/api';
-import {
-  mutableSettingsSchema,
-  type MutableSettingsDetails,
-} from '@/schemas/api/endpoints/colonel';
+import { mutableConfigSchema, type MutableConfigDetails } from '@/schemas/api/endpoints/colonel';
 import { AxiosInstance } from 'axios';
 import { defineStore, PiniaCustomProperties } from 'pinia';
 import { inject, ref } from 'vue';
 import { z } from 'zod/v4';
 
 /**
- * Type definition for MutableSettingsStore.
+ * Type definition for MutableConfigStore.
  */
-export type MutableSettingsStore = {
+export type MutableConfigStore = {
   // State
   _initialized: boolean;
   record: {} | null; // response is empty object
-  details: MutableSettingsDetails;
+  details: MutableConfigDetails;
 
   // Actions
-  fetch: () => Promise<MutableSettingsDetails>;
-  update: (config: MutableSettingsDetails) => Promise<void>;
+  fetch: () => Promise<MutableConfigDetails>;
+  update: (config: MutableConfigDetails) => Promise<void>;
   dispose: () => void;
   $reset: () => void;
 } & PiniaCustomProperties;
 
-export const useMutableSettingsStore = defineStore('colonel', () => {
+export const useMutableConfigStore = defineStore('colonel', () => {
   const $api = inject('api') as AxiosInstance;
 
   // State
   const record = ref<{} | null>(null);
-  const details = ref<MutableSettingsDetails | null>(null);
+  const details = ref<MutableConfigDetails | null>(null);
   const _initialized = ref(false);
 
   /**
-   * Fetch mutable settings from the API
+   * Fetch mutable config from the API
    * @returns Validated configuration object
    */
   async function fetch() {
     const response = await $api.get('/api/v2/colonel/config');
 
     try {
-      const validated = responseSchemas.mutableSettings.parse(response.data);
-      details.value = validated.details as MutableSettingsDetails | null;
+      const validated = responseSchemas.mutableConfig.parse(response.data);
+      details.value = validated.details as MutableConfigDetails | null;
     } catch (validationError) {
-      console.warn('Mutable settings validation warning:', validationError);
+      console.warn('Mutable Config validation warning:', validationError);
       // Gracefully handle validation errors by using response data directly
       // This allows for partial configurations and new fields not yet in schema
-      details.value = (response.data.details || null) as MutableSettingsDetails | null;
+      details.value = (response.data.details || null) as MutableConfigDetails | null;
     }
 
     return response.data;
   }
 
   /**
-   * Update mutable settings
+   * Update mutable config
    * @param newConfig Updated configuration object
    */
-  async function update(newConfig: MutableSettingsDetails) {
+  async function update(newConfig: MutableConfigDetails) {
     // Validate the config before sending to API, but allow partial configurations
     try {
       // Use partial validation to allow incomplete config objects
-      mutableSettingsSchema.partial().parse(newConfig);
+      mutableConfigSchema.partial().parse(newConfig);
     } catch (validationError) {
       if (validationError instanceof z.ZodError) {
         const firstError = validationError.issues[0];
@@ -74,15 +71,15 @@ export const useMutableSettingsStore = defineStore('colonel', () => {
     const response = await $api.post('/api/v2/colonel/config', { config: newConfig });
 
     try {
-      const validated = responseSchemas.mutableSettings.parse(response.data);
+      const validated = responseSchemas.mutableConfig.parse(response.data);
       record.value = validated.record;
-      details.value = validated.details as MutableSettingsDetails | null;
+      details.value = validated.details as MutableConfigDetails | null;
       return validated;
     } catch (validationError) {
       console.warn('Response validation warning:', validationError);
       // Fallback to using response data directly if validation fails
       record.value = response.data.record || {};
-      details.value = (response.data.details || null) as MutableSettingsDetails | null;
+      details.value = (response.data.details || null) as MutableConfigDetails | null;
       return response.data;
     }
   }
---FILE---
@@ -4,14 +4,15 @@
  */
 
 import { z } from 'zod/v4';
-import { mutableSettingsSchema, staticConfigSchema } from '@/schemas/config/settings';
+import { configSchema as mutableConfigSchema } from '@/schemas/config/mutable';
+import { configSchema as staticConfigSchema } from '@/schemas/config/static';
 
-export type MutableSettings = z.infer<typeof mutableSettingsSchema>;
+export type MutableConfig = z.infer<typeof mutableConfigSchema>;
 export type StaticConfig = z.infer<typeof staticConfigSchema>;
 
 export type ApplicationConfig = {
   static?: StaticConfig;
-  dynamic?: MutableSettings;
+  dynamic?: MutableConfig;
 };
 
-export { mutableSettingsSchema, staticConfigSchema };
+export { mutableConfigSchema, staticConfigSchema };
---FILE---
@@ -71,8 +71,8 @@
       color: 'bg-blue-500',
     },
     {
-      name: t('web.colonel.actions.mutableSettings'),
-      description: t('web.colonel.actions.mutableSettingsDesc'),
+      name: t('web.colonel.actions.mutableConfig'),
+      description: t('web.colonel.actions.mutableConfigDesc'),
       href: '/colonel/settings',
       icon: { collection: 'material-symbols', name: 'settings-outline' },
       color: 'bg-orange-500',
---FILE---
@@ -1,11 +1,11 @@
-<!-- src/views/colonel/MutableSettings.vue -->
+<!-- src/views/colonel/MutableConfig.vue -->
 
 <script setup lang="ts">
   import OIcon from '@/components/icons/OIcon.vue';
-  import { useMutableSettings, type ConfigSectionKey } from '@/composables/useMutableSettings';
+  import { useMutableConfig, type ConfigSectionKey } from '@/composables/useMutableConfig';
   import { useTheme } from '@/composables/useTheme';
-  import { type MutableSettingsDetails } from '@/schemas/api/endpoints/colonel';
-  import { useMutableSettingsStore } from '@/stores/mutableSettingsStore';
+  import { type MutableConfigDetails } from '@/schemas/api/endpoints/colonel';
+  import { useMutableConfigStore } from '@/stores/mutableConfigStore';
   import { json } from '@codemirror/lang-json';
   import { oneDark } from '@codemirror/theme-one-dark';
   import { EditorView } from '@codemirror/view';
@@ -27,11 +27,11 @@
     { key: 'limits' as ConfigSectionKey, label: 'Limits' },
   ];
 
-  const store = useMutableSettingsStore();
+  const store = useMutableConfigStore();
   const { details: config } = storeToRefs(store);
   const { fetch } = store;
 
-  // Use the mutable settings composable
+  // Use the mutable config composable
   const {
     activeSection,
     sectionEditors,
@@ -52,7 +52,7 @@
     switchToSection,
     isProgrammaticChange,
     setInitialActiveSection,
-  } = useMutableSettings();
+  } = useMutableConfig();
 
   // Editor configuration
   const lang = json();
@@ -87,7 +87,7 @@
         initializeSectionEditors(config.value, configSections);
       } else {
         // Only initialize with empty if no config was returned
-        initializeSectionEditors({} as MutableSettingsDetails, configSections);
+        initializeSectionEditors({} as MutableConfigDetails, configSections);
       }
 
       // Set active section after initialization using the programmatic method
---FILE---
@@ -2514,7 +2514,7 @@
       "name": "Admins Only (keep out)",
       "item": [
         {
-          "name": "Mutable Settings Copy",
+          "name": "Mutable Configuration Copy",
           "item": [
             {
               "name": "/v2/colonel",
---FILE---
@@ -31,7 +31,7 @@ storage:
       feedback: 11
       rate_limit: 2
       exception_info: 12
-      mutable_settings: 15
+      mutable_config: 15
 features:
   incoming:
     enabled: true
---FILE---
@@ -213,7 +213,7 @@
           secret: 8,
           feedback: 11,
           exception_info: 12,
-          mutable_settings: 15,
+          mutable_config: 15,
         }
 
         expect(described_class::DATABASE_IDS).to eq(expected_mappings)
---FILE---
@@ -10,7 +10,7 @@
 RSpec.describe 'Service Provider System' do
   include_context "service_provider_context"
   include_context "first_boot_stubs"
-  include_context "mutable_settings_stubs"
+  include_context "mutable_config_stubs"
 
   describe OT::Services::System::FirstBoot do
     subject(:provider) { described_class.new }
@@ -31,62 +31,62 @@
         expect(described_class.base_path).to eq(ENV.fetch('ONETIME_HOME'))
       end
 
-      it 'sets correct mutable settings defaults path' do
-        expected_path = File.join(ENV.fetch('ONETIME_HOME'), 'etc', 'mutable_settings.yaml')
-        expect(described_class.mutable_settings_defaults_path).to eq(expected_path)
+      it 'sets correct mutable config defaults path' do
+        expected_path = File.join(ENV.fetch('ONETIME_HOME'), 'etc', 'mutable_config.yaml')
+        expect(described_class.mutable_config_defaults_path).to eq(expected_path)
       end
     end
 
     describe '#start' do
-      let(:mock_existing_settings) { double('MutableSettings', rediskey: 'mutable_settings:abc123') }
+      let(:mock_existing_settings) { double('MutableConfig', rediskey: 'mutable_config:abc123') }
 
 
 
-      context 'when existing mutable settings are found' do
+      context 'when existing mutable config are found' do
         before do
-          allow(V2::MutableSettings).to receive(:current).and_return(mock_existing_settings)
+          allow(V2::MutableConfig).to receive(:current).and_return(mock_existing_settings)
         end
 
-        it 'uses existing mutable settings and skips creation' do
+        it 'uses existing mutable config and skips creation' do
           provider.start(base_service_config)
 
-          expect(V2::MutableSettings).to have_received(:current).once
-          expect(V2::MutableSettings).not_to have_received(:create)
+          expect(V2::MutableConfig).to have_received(:current).once
+          expect(V2::MutableConfig).not_to have_received(:create)
           expect(OT::Configurator::Load).not_to have_received(:yaml_load_file)
         end
 
         it 'logs found existing settings' do
-          expect(OT).to receive(:li).with("[BOOT.first_boot] Found existing mutable settings: mutable_settings:abc123")
+          expect(OT).to receive(:li).with("[BOOT.first_boot] Found existing mutable config: mutable_config:abc123")
 
           provider.start(base_service_config)
         end
       end
 
-      context 'when no existing mutable settings are found (first boot)' do
-        let(:mock_created_settings) { double('CreatedSettings', rediskey: 'mutable_settings:xyz789') }
+      context 'when no existing mutable config are found (first boot)' do
+        let(:mock_created_settings) { double('CreatedSettings', rediskey: 'mutable_config:xyz789') }
 
         before do
-          allow(V2::MutableSettings).to receive(:current).and_raise(OT::RecordNotFound, 'No config stack found')
-          allow(V2::MutableSettings).to receive(:create).and_return(mock_created_settings)
+          allow(V2::MutableConfig).to receive(:current).and_raise(OT::RecordNotFound, 'No config stack found')
+          allow(V2::MutableConfig).to receive(:create).and_return(mock_created_settings)
         end
 
-        it 'creates initial mutable settings from YAML defaults' do
+        it 'creates initial mutable config from YAML defaults' do
           provider.start(base_service_config)
 
-          expect(V2::MutableSettings).to have_received(:current).once
-          expected_path = File.join(ENV.fetch('ONETIME_HOME'), 'etc', 'mutable_settings.yaml')
+          expect(V2::MutableConfig).to have_received(:current).once
+          expected_path = File.join(ENV.fetch('ONETIME_HOME'), 'etc', 'mutable_config.yaml')
           expect(OT::Configurator::Load).to have_received(:yaml_load_file).with(expected_path)
 
-          expected_create_args = default_mutable_settings.merge(
+          expected_create_args = default_mutable_config.merge(
             comment: "Initial configuration via #{expected_path}",
             custid: nil
           )
-          expect(V2::MutableSettings).to have_received(:create).with(**expected_create_args)
+          expect(V2::MutableConfig).to have_received(:create).with(**expected_create_args)
         end
 
         it 'logs creation of initial settings' do
-          expect(OT).to receive(:ld).with('[BOOT.first_boot] Creating initial mutable settings from YAML...')
-          expect(OT).to receive(:ld).with('[BOOT.first_boot] Created initial mutable settings: mutable_settings:xyz789')
+          expect(OT).to receive(:ld).with('[BOOT.first_boot] Creating initial mutable config from YAML...')
+          expect(OT).to receive(:ld).with('[BOOT.first_boot] Created initial mutable config: mutable_config:xyz789')
 
           provider.start(base_service_config)
         end
@@ -106,7 +106,7 @@
             Have you run the 1452 migration yet? Run:
                   `bundle exec bin/ots migrate --run 1452`
 
-            If you have, make sure etc/config.yaml and mutable_settings.yaml
+            If you have, make sure etc/config.yaml and mutable_config.yaml
             files exist. In a pinch you can copy the files from etc/defaults
             to etc/ (just remove the "defaults." in the name).
           BOOT
@@ -117,32 +117,32 @@
         end
       end
 
-      context 'when not first boot but no mutable settings exist' do
+      context 'when not first boot but no mutable config exist' do
         before do
           # Simulate existing data (not first boot)
           allow(V2::Customer).to receive(:values).and_return(double(element_count: 5))
-          allow(V2::MutableSettings).to receive(:current).and_raise(OT::RecordNotFound, 'No config stack found')
-          allow(V2::MutableSettings).to receive(:create).and_return(double(rediskey: 'mutable_settings:new123'))
+          allow(V2::MutableConfig).to receive(:current).and_raise(OT::RecordNotFound, 'No config stack found')
+          allow(V2::MutableConfig).to receive(:create).and_return(double(rediskey: 'mutable_config:new123'))
         end
 
-        it 'creates mutable settings without showing first boot warning' do
+        it 'creates mutable config without showing first boot warning' do
           provider.start(base_service_config)
 
-          expect(V2::MutableSettings).to have_received(:create)
+          expect(V2::MutableConfig).to have_received(:create)
           # Should not show the first boot warning since existing data was found
         end
       end
 
       context 'error handling' do
         before do
-          allow(V2::MutableSettings).to receive(:current).and_raise(OT::RecordNotFound, 'No config stack found')
+          allow(V2::MutableConfig).to receive(:current).and_raise(OT::RecordNotFound, 'No config stack found')
         end
 
         it 'handles Redis connection errors gracefully' do
           redis_error = Redis::CannotConnectError.new('Connection refused')
-          allow(V2::MutableSettings).to receive(:create).and_raise(redis_error)
+          allow(V2::MutableConfig).to receive(:create).and_raise(redis_error)
 
-          expect(OT).to receive(:lw).with('[BOOT.first_boot] Cannot connect to Redis for mutable settings setup: Connection refused')
+          expect(OT).to receive(:lw).with('[BOOT.first_boot] Cannot connect to Redis for mutable config setup: Connection refused')
           expect(OT).to receive(:lw).with('[BOOT.first_boot] Falling back to YAML configuration only')
           expect(OT).to receive(:lw).with(kind_of(String)) # First boot warning message
 
@@ -153,7 +153,7 @@
           yaml_error = Errno::ENOENT.new('No such file')
           allow(OT::Configurator::Load).to receive(:yaml_load_file).and_raise(yaml_error)
 
-          expect(OT).to receive(:le).with(match(/\[BOOT\.first_boot\] Error during mutable settings setup: No such file/))
+          expect(OT).to receive(:le).with(match(/\[BOOT\.first_boot\] Error during mutable config setup: No such file/))
           expect(OT).to receive(:lw).with('[BOOT.first_boot] Falling back to YAML configuration only')
           expect(OT).to receive(:lw).with(kind_of(String)) # First boot warning message
 
@@ -163,7 +163,7 @@
         it 'handles empty default settings' do
           allow(OT::Configurator::Load).to receive(:yaml_load_file).and_return({})
 
-          expect(OT).to receive(:le).with('[BOOT.first_boot] Error during mutable settings setup: Missing required settings')
+          expect(OT).to receive(:le).with('[BOOT.first_boot] Error during mutable config setup: Missing required settings')
           expect(OT).to receive(:lw).with('[BOOT.first_boot] Falling back to YAML configuration only')
           expect(OT).to receive(:lw).with(kind_of(String)) # First boot warning message
 
@@ -173,18 +173,18 @@
         it 'handles nil default settings' do
           allow(OT::Configurator::Load).to receive(:yaml_load_file).and_return(nil)
 
-          expect(OT).to receive(:le).with('[BOOT.first_boot] Error during mutable settings setup: Missing required settings')
+          expect(OT).to receive(:le).with('[BOOT.first_boot] Error during mutable config setup: Missing required settings')
           expect(OT).to receive(:lw).with('[BOOT.first_boot] Falling back to YAML configuration only')
           expect(OT).to receive(:lw).with(kind_of(String)) # First boot warning message
 
           expect { provider.start(base_service_config) }.not_to raise_error
         end
 
-        it 'handles MutableSettings creation errors' do
+        it 'handles MutableConfig creation errors' do
           creation_error = StandardError.new('Creation failed')
-          allow(V2::MutableSettings).to receive(:create).and_raise(creation_error)
+          allow(V2::MutableConfig).to receive(:create).and_raise(creation_error)
 
-          expect(OT).to receive(:le).with('[BOOT.first_boot] Error during mutable settings setup: Creation failed')
+          expect(OT).to receive(:le).with('[BOOT.first_boot] Error during mutable config setup: Creation failed')
           expect(OT).to receive(:lw).with('[BOOT.first_boot] Falling back to YAML configuration only')
           expect(OT).to receive(:lw).with(kind_of(String)) # First boot warning message
 
@@ -195,8 +195,8 @@
 
     describe '#detect_first_boot (tested indirectly)' do
       before do
-        allow(V2::MutableSettings).to receive(:current).and_raise(OT::RecordNotFound, 'No config stack found')
-        allow(V2::MutableSettings).to receive(:create).and_return(double(rediskey: 'test'))
+        allow(V2::MutableConfig).to receive(:current).and_raise(OT::RecordNotFound, 'No config stack found')
+        allow(V2::MutableConfig).to receive(:create).and_return(double(rediskey: 'test'))
       end
 
       it 'detects first boot when no existing data found' do
@@ -243,36 +243,36 @@
 
     describe 'integration scenarios' do
       before do
-        allow(V2::MutableSettings).to receive(:create).and_return(double(rediskey: 'mutable_settings:test'))
+        allow(V2::MutableConfig).to receive(:create).and_return(double(rediskey: 'mutable_config:test'))
       end
 
       it 'handles complete successful first boot flow' do
         # Setup first boot scenario
-        allow(V2::MutableSettings).to receive(:current).and_raise(OT::RecordNotFound, 'No config stack found')
+        allow(V2::MutableConfig).to receive(:current).and_raise(OT::RecordNotFound, 'No config stack found')
 
         # Expect first boot warning
         expect(OT).to receive(:lw).with(kind_of(String))
 
         provider.start(base_service_config)
 
         # Verify complete flow
-        expect(V2::MutableSettings).to have_received(:current).once
+        expect(V2::MutableConfig).to have_received(:current).once
         expect(OT::Configurator::Load).to have_received(:yaml_load_file).once
-        expect(V2::MutableSettings).to have_received(:create).once
+        expect(V2::MutableConfig).to have_received(:create).once
       end
 
-      it 'handles existing installation with mutable settings' do
+      it 'handles existing installation with mutable config' do
         # Setup existing installation
         allow(V2::Customer).to receive(:values).and_return(double(element_count: 10))
-        existing_settings = double('ExistingSettings', rediskey: 'mutable_settings:existing_456')
-        allow(V2::MutableSettings).to receive(:current).and_return(existing_settings)
+        existing_settings = double('ExistingSettings', rediskey: 'mutable_config:existing_456')
+        allow(V2::MutableConfig).to receive(:current).and_return(existing_settings)
 
         provider.start(base_service_config)
 
         # Should skip creation entirely
-        expect(V2::MutableSettings).to have_received(:current).once
+        expect(V2::MutableConfig).to have_received(:current).once
         expect(OT::Configurator::Load).not_to have_received(:yaml_load_file)
-        expect(V2::MutableSettings).not_to have_received(:create)
+        expect(V2::MutableConfig).not_to have_received(:create)
       end
     end
   end
---FILE---
@@ -9,7 +9,7 @@
 RSpec.describe 'Service Provider System' do
   include_context "service_provider_context"
   include_context "service_provider_registry_stubs"
-  include_context "mutable_settings_stubs"
+  include_context "mutable_config_stubs"
 
   describe OT::Services::System::RuntimeConfigService do
     subject(:provider) { described_class.new }
@@ -29,7 +29,7 @@
       before do
         # Stub registry methods specifically for runtime_config
         allow(registry_klass).to receive(:get_state).with(:runtime_config).and_return(nil)
-        allow(mock_mutable_settings).to receive(:safe_dump).and_return(runtime_mutable_settings)
+        allow(mock_mutable_config).to receive(:safe_dump).and_return(runtime_mutable_config)
       end
 
       it 'accepts the config and starts the provider' do
@@ -41,9 +41,9 @@
         expect(provider.config['storage']).to be_a(Hash)
         expect(provider.config).to include('site', 'storage')
 
-        # Verify V2::MutableSettings.current was called to fetch dynamic config
-        expect(V2::MutableSettings).to have_received(:current).once
-        expect(mock_mutable_settings).to have_received(:safe_dump).once
+        # Verify V2::MutableConfig.current was called to fetch dynamic config
+        expect(V2::MutableConfig).to have_received(:current).once
+        expect(mock_mutable_config).to have_received(:safe_dump).once
 
         # Verify merged config was stored in registry with frozen hash
         expect(registry_klass).to have_received(:set_state).with(:runtime_config, kind_of(Hash)).once
@@ -53,9 +53,9 @@
       end
 
       it 'handles Redis connection errors gracefully' do
-        # Stub MutableSettings.current to raise error
+        # Stub MutableConfig.current to raise error
         redis_error = StandardError.new('Redis connection failed')
-        allow(V2::MutableSettings).to receive(:current).and_raise(redis_error)
+        allow(V2::MutableConfig).to receive(:current).and_raise(redis_error)
 
         expect { provider.start(base_service_config) }.not_to raise_error
 
@@ -66,7 +66,7 @@
         expect(provider.config).to eq(base_service_config)
 
         # Verify Redis error was attempted but handled gracefully
-        expect(V2::MutableSettings).to have_received(:current).once
+        expect(V2::MutableConfig).to have_received(:current).once
       end
 
       it 'exits early if runtime config already exists' do
@@ -76,8 +76,8 @@
 
         provider.start(base_service_config)
 
-        # Should not call MutableSettings or set_state again
-        expect(V2::MutableSettings).not_to have_received(:current)
+        # Should not call MutableConfig or set_state again
+        expect(V2::MutableConfig).not_to have_received(:current)
         expect(registry_klass).not_to have_received(:set_state)
 
         # Should still store the static config in provider
@@ -87,10 +87,10 @@
         expect(registry_klass).to have_received(:get_state).with(:runtime_config).once
       end
 
-      it 'handles missing MutableSettings gracefully' do
-        # Stub MutableSettings.current to raise RecordNotFound
+      it 'handles missing MutableConfig gracefully' do
+        # Stub MutableConfig.current to raise RecordNotFound
         record_not_found_error = Onetime::RecordNotFound.new('No config stack found')
-        allow(V2::MutableSettings).to receive(:current).and_raise(record_not_found_error)
+        allow(V2::MutableConfig).to receive(:current).and_raise(record_not_found_error)
 
         expect { provider.start(base_service_config) }.not_to raise_error
 
@@ -100,8 +100,8 @@
         # Verify provider stores the static config
         expect(provider.config).to eq(base_service_config)
 
-        # Should have attempted to load MutableSettings
-        expect(V2::MutableSettings).to have_received(:current).once
+        # Should have attempted to load MutableConfig
+        expect(V2::MutableConfig).to have_received(:current).once
       end
     end
 
---FILE---
@@ -33,15 +33,15 @@
             'subdomain' => 6,
             'email_receipt' => 8,
             'exception_info' => 12,
-            'mutable_settings' => 15,
+            'mutable_config' => 15,
             'splittest' => 1
           }
         }
       }
     }
   end
 
-  let(:default_mutable_settings) do
+  let(:default_mutable_config) do
     {
       'user_interface' => {
         'enabled' => true,
@@ -71,7 +71,7 @@
     }
   end
 
-  let(:runtime_mutable_settings) do
+  let(:runtime_mutable_config) do
     {
       'user_interface' => {
         'enabled' => true,
@@ -118,11 +118,11 @@
   # Mock Redis connection for database tests
   let(:mock_redis_connection) { double('Redis', ping: 'PONG') }
 
-  # Mock MutableSettings for runtime config tests
-  let(:mock_mutable_settings) do
-    double('MutableSettings',
-      rediskey: 'mutable_settings:test123',
-      safe_dump: runtime_mutable_settings
+  # Mock MutableConfig for runtime config tests
+  let(:mock_mutable_config) do
+    double('MutableConfig',
+      rediskey: 'mutable_config:test123',
+      safe_dump: runtime_mutable_config
     )
   end
 
@@ -153,18 +153,18 @@
   end
 end
 
-RSpec.shared_context "mutable_settings_stubs" do
+RSpec.shared_context "mutable_config_stubs" do
   before do
-    # Default stubbing for V2::MutableSettings
-    allow(V2::MutableSettings).to receive(:current).and_return(mock_mutable_settings)
-    allow(V2::MutableSettings).to receive(:create).and_return(mock_mutable_settings)
+    # Default stubbing for V2::MutableConfig
+    allow(V2::MutableConfig).to receive(:current).and_return(mock_mutable_config)
+    allow(V2::MutableConfig).to receive(:create).and_return(mock_mutable_config)
   end
 end
 
 RSpec.shared_context "first_boot_stubs" do
   before do
     # Stub file loading for first boot tests
-    allow(OT::Configurator::Load).to receive(:yaml_load_file).and_return(default_mutable_settings)
+    allow(OT::Configurator::Load).to receive(:yaml_load_file).and_return(default_mutable_config)
 
     # Stub model checking methods for detect_first_boot
     allow(V2::Metadata).to receive(:redis).and_return(double(scan_each: double(first: nil)))
---FILE---
@@ -1,11 +1,11 @@
-# tests/unit/ruby/try/20_models/10_mutable_settings_class_methods_try.rb
+# tests/unit/ruby/try/20_models/10_mutable_config_class_methods_try.rb
 
 # redis-server --port 2121 --save "" --appendonly no
-# clear && ONETIME_DEBUG=1 REDIS_URL='redis://127.0.0.1:2121/0' bundle exec try -vf tests/unit/ruby/try/20_models/10_mutable_settings_class_methods_try.rb
+# clear && ONETIME_DEBUG=1 REDIS_URL='redis://127.0.0.1:2121/0' bundle exec try -vf tests/unit/ruby/try/20_models/10_mutable_config_class_methods_try.rb
 # REDIS_URL='redis://127.0.0.1:2121/0' ruby support/clear_redis.rb --all --force
 
 # Testing race condition with sorted sets using low precision now:
-# while true; do pnpm run redis:clean --force && pnpm run test:tryouts tests/unit/ruby/try/20_models/10_mutable_settings_class_methods_try.rb || break; done
+# while true; do pnpm run redis:clean --force && pnpm run test:tryouts tests/unit/ruby/try/20_models/10_mutable_config_class_methods_try.rb || break; done
 
 require 'securerandom'
 require 'fakeredis'
@@ -19,9 +19,9 @@
 # Load the app
 OT.boot! :test, true
 
-# Clear any existing mutable settings to start fresh
-V2::MutableSettings.values.clear
-V2::MutableSettings.stack.clear
+# Clear any existing mutable config to start fresh
+V2::MutableConfig.values.clear
+V2::MutableConfig.stack.clear
 
 @test_config = {
   site: {
@@ -65,7 +65,7 @@
   }
 }
 
-@mutable_settings_hash = {
+@mutable_config_hash = {
   ui: {
     enabled: true,
     signup: {
@@ -112,52 +112,52 @@
 }
 
 ## Can extract settings sections from full config using FIELD_MAPPINGS
-V2::MutableSettings.extract_mutable_settings(@test_config)
+V2::MutableConfig.extract_mutable_config(@test_config)
 #=> {:ui=>{:enabled=>true}, :secret_options=>{:max_size=>1024, :default_ttl=>3600}, :mail=>{:from=>"noreply@example.com", :truemail=>{:validation=>true}, :smtp=>{:host=>"smtp.example.com", :port=>587}}, :limits=>{:create_secret=>250, :send_feedback=>10}, :api=>{:enabled=>true}}
 
-## Can construct onetime config structure from mutable settings hash
-V2::MutableSettings.construct_onetime_config(@mutable_settings_hash)
+## Can construct onetime config structure from mutable config hash
+V2::MutableConfig.construct_onetime_config(@mutable_config_hash)
 #=> {:site=>{:interface=>{:ui=>{:enabled=>true, :signup=>{:enabled=>false}, :signin=>{:enabled=>true}}, :api=>{:enabled=>true}}, :secret_options=>{:anonymous=>{:max_size=>1024}, :standard=>{:max_size=>2048}, :enhanced=>{:max_size=>4096}}}, :mail=>{:validation=>{:recipients=>true, :accounts=>true}}, :limits=>{:create_secret=>500}}
 
-## Can construct onetime config from partial mutable settings hash
+## Can construct onetime config from partial mutable config hash
 partial_config = { ui: { enabled: false }, mail: { validation: { recipients: false } } }
-V2::MutableSettings.construct_onetime_config(partial_config)
+V2::MutableConfig.construct_onetime_config(partial_config)
 #=> {:site=>{:interface=>{:ui=>{:enabled=>false}}}, :mail=>{:validation=>{:recipients=>false}}}
 
-## Can handle empty mutable settings hash
-V2::MutableSettings.construct_onetime_config({})
+## Can handle empty mutable config hash
+V2::MutableConfig.construct_onetime_config({})
 #=> {}
 
-## Can handle nil values in mutable settings
+## Can handle nil values in mutable config
 nil_config = { ui: { enabled: nil }, mail: nil }
-result = V2::MutableSettings.construct_onetime_config(nil_config)
+result = V2::MutableConfig.construct_onetime_config(nil_config)
 result.has_key?(:mail)
 #=> false
 
-## Can create a new mutable settings record
-@obj = V2::MutableSettings.create(**@obj_config_data)
+## Can create a new mutable config record
+@obj = V2::MutableConfig.create(**@obj_config_data)
 @obj.class
-#=> V2::MutableSettings
+#=> V2::MutableConfig
 
-## Created mutable settings has proper identifier
+## Created mutable config has proper identifier
 @obj.identifier.length
 #=> 31
 
-## Created mutable settings exists in Redis
-V2::MutableSettings.exists?(@obj.identifier)
+## Created mutable config exists in Redis
+V2::MutableConfig.exists?(@obj.identifier)
 #=> true
 
-## Cannot create duplicate mutable settings with same identifier
+## Cannot create duplicate mutable config with same identifier
 begin
-  duplicate = V2::MutableSettings.new
+  duplicate = V2::MutableConfig.new
   duplicate.instance_variable_set(:@configid, @obj.identifier)
   duplicate.save
 rescue OT::Problem => e
-  e.message.include?("Cannot clobber V2::MutableSettings")
+  e.message.include?("Cannot clobber V2::MutableConfig")
 end
 #=> true
 
-## Can check if customer owns a mutable settings
+## Can check if customer owns a mutable config
 p [:owner, @obj.owner, @customer.custid]
 @obj.owner?(@customer)
 #=> true
@@ -172,45 +172,45 @@
 @obj.owner?(@other_customer)
 #=> false
 
-## Can add mutable settings to tracking sets
-V2::MutableSettings.add(@obj)
-V2::MutableSettings.values.member?(@obj.identifier)
+## Can add mutable config to tracking sets
+V2::MutableConfig.add(@obj)
+V2::MutableConfig.values.member?(@obj.identifier)
 #=> true
 
-## Can retrieve all mutable settings
-all_configs = V2::MutableSettings.all
+## Can retrieve all mutable config
+all_configs = V2::MutableConfig.all
 all_configs.any? { |c| c.identifier == @obj.identifier }
 #=> true
 
-## Can get current mutable settings from stack
-V2::MutableSettings.current.identifier
+## Can get current mutable config from stack
+V2::MutableConfig.current.identifier
 #=> @obj.identifier
 
-## Can create second mutable settings and it becomes current
+## Can create second mutable config and it becomes current
 @obj_config_data2 = {
   ui: { enabled: false },
   api: { enabled: false },
   mail: { validation: { accounts: false } },
   custid: @customer.custid,
   comment: 'Second test config'
 }
-@obj2 = V2::MutableSettings.create(**@obj_config_data2)
-p [@obj2.identifier, V2::MutableSettings.current.identifier]
-V2::MutableSettings.current.identifier
+@obj2 = V2::MutableConfig.create(**@obj_config_data2)
+p [@obj2.identifier, V2::MutableConfig.current.identifier]
+V2::MutableConfig.current.identifier
 #=> @obj2.identifier
 
-## Can get previous mutable settings from stack
-V2::MutableSettings.previous.identifier
+## Can get previous mutable config from stack
+V2::MutableConfig.previous.identifier
 #=> @obj.identifier
 
-## Can retrieve recent mutable settings within time window
-recent_configs = V2::MutableSettings.recent(1.hour)
+## Can retrieve recent mutable config within time window
+recent_configs = V2::MutableConfig.recent(1.hour)
 recent_configs.length >= 2
 #=> true
 
-## Can remove mutable settings from values set
-V2::MutableSettings.rem(@obj2)
-V2::MutableSettings.values.member?(@obj2.identifier)
+## Can remove mutable config from values set
+V2::MutableConfig.rem(@obj2)
+V2::MutableConfig.values.member?(@obj2.identifier)
 #=> false
 
 ## Removed config still exists in Redis but not in values set
@@ -219,46 +219,46 @@
 
 ## Can remove bad config from both values and stack
 p [:working_on, @obj2.identifier]
-p [:before, V2::MutableSettings.stack.all]
-V2::MutableSettings.remove_bad_config(@obj2)
-p [:after, V2::MutableSettings.stack.all]
-V2::MutableSettings.stack.member?(@obj2.identifier)
+p [:before, V2::MutableConfig.stack.all]
+V2::MutableConfig.remove_bad_config(@obj2)
+p [:after, V2::MutableConfig.stack.all]
+V2::MutableConfig.stack.member?(@obj2.identifier)
 #=> false
 
 ## Extract settings sections handles missing nested keys gracefully
 incomplete_config = { site: { interface: { ui: { enabled: true } } } }
-result = V2::MutableSettings.extract_mutable_settings(incomplete_config)
+result = V2::MutableConfig.extract_mutable_config(incomplete_config)
 result[:secret_options]
 #=> nil
 
 ## Extract settings sections handles completely missing sections
 minimal_config = { other_section: { value: 'test' } }
-result = V2::MutableSettings.extract_mutable_settings(minimal_config)
+result = V2::MutableConfig.extract_mutable_config(minimal_config)
 [result[:ui], result[:mail], result[:limits]]
 #=> [nil, nil, nil]
 
 ## Construct onetime config skips nil values appropriately
 config_with_nils = { ui: nil, mail: { validation: { recipients: true } } }
-result = V2::MutableSettings.construct_onetime_config(config_with_nils)
+result = V2::MutableConfig.construct_onetime_config(config_with_nils)
 p [:plop, result]
 [result.has_key?(:site), result.dig(:site, :interface).nil?]
 #=> [false, true]
 
 ## FIELD_MAPPINGS constant is properly defined
-V2::MutableSettings::FIELD_MAPPINGS.keys.sort
+V2::MutableConfig::FIELD_MAPPINGS.keys.sort
 #=> [:api, :limits, :mail, :secret_options, :ui]
 
 ## FIELD_MAPPINGS has correct paths for nested site sections
 [
-  V2::MutableSettings::FIELD_MAPPINGS[:ui],
-  V2::MutableSettings::FIELD_MAPPINGS[:secret_options]
+  V2::MutableConfig::FIELD_MAPPINGS[:ui],
+  V2::MutableConfig::FIELD_MAPPINGS[:secret_options]
 ]
 #=> [[:site, :interface, :ui], [:site, :secret_options]]
 
 ## FIELD_MAPPINGS has correct paths for top-level sections
 [
-  V2::MutableSettings::FIELD_MAPPINGS[:mail],
-  V2::MutableSettings::FIELD_MAPPINGS[:limits]
+  V2::MutableConfig::FIELD_MAPPINGS[:mail],
+  V2::MutableConfig::FIELD_MAPPINGS[:limits]
 ]
 #=> [[:mail], [:limits]]
 
---FILE---
@@ -9,7 +9,7 @@
 global_secret = nil if global_secret.to_s.strip == 'CHANGEME'
 
 if global_secret.nil?
-  unless allow_nil
+  unless allow_nil || OT.mode?(:cli)
     # Fast fail when global secret is nil and not explicitly allowed
     # This is a critical security check that prevents running without encryption
     abort 'Global secret cannot be nil - set SECRET env var or site.secret in config'
---FILE---
@@ -31,11 +31,13 @@
     "podman:run": "podman run --rm -it onetimesecret",
     "preview": "vite preview",
     "preview:local": "vite preview --config vite.config.local.ts",
-    "redis:clean": "REDIS_URL='redis://127.0.0.1:2121/0' ruby support/clean_redis.rb --all",
-    "redis:start": "${REDIS_SERVER:-valkey-server}  --port 2121 --save \"\" --appendonly no --daemonize yes",
-    "redis:start:fg": "${REDIS_SERVER:-valkey-server}  --port 2121 --save \"\" --appendonly no",
-    "redis:stop": "${REDIS_CLI:-valkey-cli} -p 2121 shutdown",
-    "redis:status": "${REDIS_CLI:-valkey-cli} -p 2121 ping",
+    "test:redis:clean": "REDIS_URL='redis://127.0.0.1:2121/0' ruby support/clean_redis.rb --all",
+    "test:redis:start": "${REDIS_SERVER:-valkey-server}  --port 2121 --save \"\" --appendonly no --daemonize yes",
+    "test:redis:start:fg": "${REDIS_SERVER:-valkey-server}  --port 2121 --save \"\" --appendonly no",
+    "test:redis:stop": "${REDIS_CLI:-valkey-cli} -p 2121 shutdown",
+    "test:redis:status": "${REDIS_CLI:-valkey-cli} -p 2121 ping",
+    "redis": "${REDIS_CLI:-valkey-cli}",
+    "redis:status": "${REDIS_CLI:-valkey-cli} ping",
     "rubocop": "bundle exec rubocop --config .rubocop.yml --fail-level warning",
     "rubocop:version": "bundle exec rubocop --config .rubocop.yml --verbose_version",
     "rubocop:version:pnpm": "pnpm run rubocop:version",
---FILE---
@@ -8,16 +8,6 @@
 require 'v2/models'
 require 'v2/logic'
 
-# Load CLI commands
-require_relative 'cli/migrate_command'
-require_relative 'cli/move_keys_command'
-require_relative 'cli/customers_command'
-require_relative 'cli/domains_command'
-require_relative 'cli/change_email_command'
-require_relative 'cli/initializers_command'
-require_relative 'cli/validate_command'
-require_relative 'cli/config_command'
-
 module Onetime
   class CLI < Drydock::Command
     def init
@@ -34,3 +24,13 @@ def require_sudo
     end
   end
 end
+
+# Load CLI commands
+require_relative 'cli/migrate_command'
+require_relative 'cli/move_keys_command'
+require_relative 'cli/customers_command'
+require_relative 'cli/domains_command'
+require_relative 'cli/change_email_command'
+require_relative 'cli/initializers_command'
+require_relative 'cli/validate_command'
+require_relative 'cli/config_command'
---FILE---
@@ -1,7 +1,14 @@
 # lib/onetime/cli/migrate_command.rb
 
 module Onetime
-  class MigrateCommand < Drydock::Command
+
+  # Migrate Command
+  #
+  # NOTE: It's important to subclass Onetime::CLI in order to call OT.boot!
+  # automatically. Unless you're writing a command that does not want to
+  # boot right away, then use Drydock::Command.
+  #
+  class MigrateCommand < Onetime::CLI
     def migrate
       migration_file = argv.first
 
---FILE---
@@ -0,0 +1,212 @@
+#!/usr/bin/env ruby
+# migrate/1512_customer_objid.rb
+#
+# Customer Object ID and User Type Migration
+#
+# Purpose: Populates objid and user_type fields for all existing Customer records.
+# - objid: Set to the customer's custid value
+# - user_type: Set to 'authenticated' (default user type)
+#
+# Usage:
+#   ruby migrate/1512_customer_objid.rb --dry-run  # Preview changes
+#   ruby migrate/1512_customer_objid.rb --run      # Execute migration
+#
+#   bin/ots migrate 1512_customer_objid.rb
+
+base_path = File.expand_path File.join(File.dirname(__FILE__), '..')
+$:.unshift File.join(base_path, 'lib')
+
+require 'onetime'
+require 'onetime/migration'
+
+MODEL_KLASS = V2::Customer
+
+module Onetime
+  class Migration < BaseMigration
+
+    def prepare
+      info("[1512_customer_objid] Preparing customer objid and user_type migration")
+
+      # Get total customer count using Familia::SortedSet
+      @total_customers = MODEL_KLASS.values.size
+      @redis_client = MODEL_KLASS.redis
+      @scan_pattern = "#{MODEL_KLASS.prefix}:*:object"
+      @batch_size = 1000
+
+      # Initialize counters
+      @total_scanned = 0
+      @customers_needing_update = 0
+      @customers_updated = 0
+      @error_count = 0
+
+      info("Redis connection: #{@redis_client.connection[:id]}")
+      info("Scan pattern: #{@scan_pattern}")
+      info("Total customers in system: #{@total_customers}")
+      info("Batch size: #{@batch_size}")
+
+      # Test Redis connection
+      begin
+        @redis_client.ping
+        debug("Redis connection verified")
+      rescue => ex
+        error("Cannot connect to Redis: #{ex.message}")
+        raise ex
+      end
+    end
+
+    def migration_needed?
+      info("[1512_customer_objid] Checking if migration is needed...")
+
+      # Quick scan to see if any customers are missing objid or user_type
+      cursor = "0"
+      sample_size = 100
+      missing_fields = 0
+
+      loop do
+        cursor, keys = @redis_client.scan(cursor, match: @scan_pattern, count: sample_size)
+
+        keys.each do |key|
+          record_data = @redis_client.hgetall(key)
+          custid = record_data['custid']
+
+          next if custid.to_s.empty?
+
+          objid = record_data['objid']
+          user_type = record_data['user_type']
+
+          if objid.to_s.empty? || user_type.to_s.empty?
+            missing_fields += 1
+          end
+        end
+
+        break if cursor == "0" || missing_fields > 0 # Early exit!
+      end
+
+      needed = missing_fields > 0
+      info("Migration needed: #{needed} (found #{missing_fields} customers with missing fields)")
+      needed
+    end
+
+    def migration_not_needed_banner
+      info <<~HEREDOC
+
+        #{separator}
+        Migration not needed. This usually means:
+
+          1. All customer records already have objid and user_type fields
+          2. The migration has already been successfully applied
+          3. There are no customer records in the system
+
+        To verify customer record status:
+          $ bin/ots console
+          > MODEL_KLASS.values.size
+          > customer = MODEL_KLASS.load('some_customer_id')
+          > customer.objid
+          > customer.user_type
+
+        #{separator}
+      HEREDOC
+    end
+
+    def migrate
+      run_mode_banner
+
+      info("[1512_customer_objid] Starting customer objid and user_type migration")
+      info("Processing up to #{@total_customers} customer records")
+
+      cursor = "0"
+
+      loop do
+        cursor, keys = @redis_client.scan(cursor, match: @scan_pattern, count: @batch_size)
+        @total_scanned += keys.size
+
+        progress(@total_scanned, @total_customers, "Scanning customers") if @total_scanned % 500 == 0
+
+        keys.each do |key|
+          process_customer_record(key)
+        end
+
+        break if cursor == "0"
+      end
+
+      print_summary do
+        info("Total customers scanned: #{@total_scanned}")
+        info("Customers needing update: #{@customers_needing_update}")
+        info("Customers updated: #{@customers_updated}")
+        info("Errors encountered: #{@error_count}")
+
+        if @error_count > 0
+          info("Check logs for error details")
+        end
+
+        if dry_run? && @customers_needing_update > 0
+          info("Run with --run to apply these updates")
+        end
+      end
+
+      @error_count == 0
+    end
+
+    private
+
+    def process_customer_record(key)
+      begin
+        record_data = @redis_client.hgetall(key)
+        custid = record_data['custid']
+
+        if custid.to_s.empty?
+          debug("Skipping #{key} (empty custid)")
+          track_stat(:skipped_empty_custid)
+          return
+        end
+
+        # Check current field values
+        current_objid = record_data['objid']
+        current_user_type = record_data['user_type']
+        email = record_data['email']
+
+        needs_objid = current_objid.to_s.empty?
+        needs_user_type = current_user_type.to_s.empty?
+
+        return unless needs_objid || needs_user_type
+
+        @customers_needing_update += 1
+
+        # Log what we're about to update
+        updates = []
+        updates << "objid=#{custid}" if needs_objid
+        updates << "user_type=authenticated" if needs_user_type
+
+        info("Customer #{custid}: #{updates.join(', ')}")
+
+        # Apply updates if in actual run mode
+        for_realsies_this_time? do
+          update_fields = {}
+          update_fields['objid'] = MODEL_KLASS.generate_id if needs_objid
+          update_fields['user_type'] = 'authenticated' if needs_user_type
+
+          @redis_client.hmset(key, *update_fields.to_a.flatten)
+          @customers_updated += 1
+          track_stat(:customers_updated)
+          track_stat(:objid_set) if needs_objid
+          track_stat(:user_type_set) if needs_user_type
+        end
+
+      rescue => ex
+        @error_count += 1
+        error("Error processing #{key}: #{ex.message}")
+        track_stat(:errors)
+      end
+    end
+
+    def separator
+      '-' * 60
+    end
+  end
+end
+
+# If this script is run directly
+if __FILE__ == $0
+  OT.boot! :cli
+  exit(Onetime::Migration.run(run: ARGV.include?('--run')) ? 0 : 1)
+end
---FILE---
@@ -22,6 +22,7 @@ class Customer < Familia::Horreum
     sorted_set :metadata
 
     hashkey :feature_flags # To turn on allow_public_homepage column in domains table
+    hashkey :feature_flags # e.g. isBetaEnabled
 
     # Used to track the current and most recently created password reset secret.
     string :reset_secret, ttl: 24.hours
@@ -32,6 +33,7 @@ class Customer < Familia::Horreum
     field :email
 
     field :objid
+    field :objid # uuid v7
 
     field :role # customer, colonel
     field :user_type # 'anonymous', 'authenticated', 'standard', 'enhanced'
@@ -429,6 +431,8 @@ module ClassMethods
 
       def generate_objid
         ['c', Familia.generate_id(length: 16, encoding: 36)].join
+        [SecureRandom.uuid_v7, 'c2'].join
+      end
       end
 
       def add(cust)
---FILE---
@@ -171,18 +171,21 @@ def process_customer_record(key)
         return unless needs_objid || needs_user_type
 
         @customers_needing_update += 1
+        unique_objid = MODEL_KLASS.generate_objid
 
         # Log what we're about to update
         updates = []
-        updates << "objid=#{custid}" if needs_objid
+        if needs_objid
+          updates << "custid=#{custid} objid:#{unique_objid}"
+        end
         updates << "user_type=authenticated" if needs_user_type
 
         info("Customer #{custid}: #{updates.join(', ')}")
 
         # Apply updates if in actual run mode
         for_realsies_this_time? do
           update_fields = {}
-          update_fields['objid'] = MODEL_KLASS.generate_id if needs_objid
+          update_fields['objid'] = unique_objid if needs_objid
           update_fields['user_type'] = 'authenticated' if needs_user_type
 
           @redis_client.hmset(key, *update_fields.to_a.flatten)
---FILE---
@@ -21,7 +21,6 @@ class Customer < Familia::Horreum
     sorted_set :custom_domains, suffix: 'custom_domain'
     sorted_set :metadata
 
-    hashkey :feature_flags # To turn on allow_public_homepage column in domains table
     hashkey :feature_flags # e.g. isBetaEnabled
 
     # Used to track the current and most recently created password reset secret.
@@ -32,8 +31,8 @@ class Customer < Familia::Horreum
     field :custid
     field :email
 
-    field :objid
     field :objid # uuid v7
+    field :extid # sha256(objid)
 
     field :role # customer, colonel
     field :user_type # 'anonymous', 'authenticated', 'standard', 'enhanced'
@@ -103,6 +102,7 @@ class Customer < Familia::Horreum
     def init
       self.custid      ||= 'anon'
       self.objid       ||= self.class.generate_objid
+      self.extid       ||= derive_extid
       self.api_version ||= 'v2'
 
       self.role        ||= 'customer'
@@ -426,13 +426,21 @@ def increment_field(field)
       self.class.increment_field(self, field)
     end
 
+    def derive_extid
+      raise ArgumentError, 'objid cannot be nil' if objid.nil?
+
+      Digest::SHA256.hexdigest(objid)
+    end
+
     module ClassMethods
       attr_reader :values
 
       def generate_objid
-        ['c', Familia.generate_id(length: 16, encoding: 36)].join
         [SecureRandom.uuid_v7, 'c2'].join
       end
+
+      def derive_extid(objid)
+        Digest::SHA256.hexdigest(objid)
       end
 
       def add(cust)
---FILE---
@@ -0,0 +1,46 @@
+# lib/onetime/refinements/uuidv7_refinements.rb
+
+module Onetime
+  # UUIDv7 Refinements for SecureRandom, String, and Time
+  #
+  # Usage:
+  #
+  #   using Onetime::UUIDv7Refinements
+  #
+  #   uuid = SecureRandom.uuid_v7
+  #   time = SecureRandom.extract_time_from_uuid_v7(uuid)
+  #   timestamp = SecureRandom.time_to_uuid_v7_timestamp(time)
+  #
+  module UUIDv7Refinements
+    refine SecureRandom.singleton_class do
+      def uuid_v7_from(time)
+        # Generate UUID v7 from specific time
+        timestamp_ms   = (time.to_f * 1000).to_i
+        hex            = timestamp_ms.to_s(16).rjust(12, '0')
+        timestamp_part = "#{hex[0, 8]}-#{hex[8, 4]}-7"
+        random_part    = SecureRandom.hex(9)
+        "#{timestamp_part}#{random_part[0, 3]}-#{random_part[3, 4]}-#{random_part[7, 12]}"
+      end
+    end
+
+    refine String do
+      def uuid_v7_time
+        return nil unless uuid_v7?
+
+        timestamp_hex = delete('-')[0, 12]
+        timestamp_ms  = timestamp_hex.to_i(16)
+        Time.at(timestamp_ms / 1000.0)
+      end
+
+      def uuid_v7?
+        match?(/\A[0-9a-f]{8}-[0-9a-f]{4}-7[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}\z/i)
+      end
+    end
+
+    refine Time do
+      def to_uuid_v7
+        SecureRandom.uuid_v7_from(self)
+      end
+    end
+  end
+end
---FILE---
@@ -304,6 +304,24 @@ def https?(str)
   module TimeUtils
     extend self
 
+    def extract_time_from_uuid_v7(uuid)
+      # Remove hyphens and take first 12 hex characters
+      timestamp_hex = uuid.delete('-')[0, 12]
+      # Convert to milliseconds since Unix epoch
+      timestamp_ms  = timestamp_hex.to_i(16)
+      # Convert to Time object
+      Time.at(timestamp_ms / 1000.0)
+    end
+
+    def time_to_uuid_v7_timestamp(time)
+      # Convert to milliseconds since Unix epoch
+      timestamp_ms = (time.to_f * 1000).to_i
+      # Convert to 12-character hex string
+      hex = timestamp_ms.to_s(16).rjust(12, '0')
+      # Format with hyphen after 8 characters
+      "#{hex[0, 8]}-#{hex[8, 4]}"
+    end
+
     def epochdate(time_in_s)
       time_parsed = Time.at time_in_s.to_i
       dformat time_parsed.utc
---FILE---
@@ -436,7 +436,7 @@ module ClassMethods
       attr_reader :values
 
       def generate_objid
-        [SecureRandom.uuid_v7, 'c2'].join
+        SecureRandom.uuid_v7
       end
 
       def derive_extid(objid)
---FILE---
@@ -19,10 +19,13 @@
 require 'onetime'
 require 'onetime/migration'
 
+require 'onetime/refinements/uuidv7_refinements'
+
 MODEL_KLASS = V2::Customer
 
 module Onetime
   class Migration < BaseMigration
+    using Onetime::UUIDv7Refinements
 
     def prepare
       info("[1512_customer_objid] Preparing customer objid and user_type migration")
@@ -57,34 +60,11 @@ def prepare
     def migration_needed?
       info("[1512_customer_objid] Checking if migration is needed...")
 
-      # Quick scan to see if any customers are missing objid or user_type
-      cursor = "0"
-      sample_size = 100
-      missing_fields = 0
-
-      loop do
-        cursor, keys = @redis_client.scan(cursor, match: @scan_pattern, count: sample_size)
-
-        keys.each do |key|
-          record_data = @redis_client.hgetall(key)
-          custid = record_data['custid']
-
-          next if custid.to_s.empty?
-
-          objid = record_data['objid']
-          user_type = record_data['user_type']
-
-          if objid.to_s.empty? || user_type.to_s.empty?
-            missing_fields += 1
-          end
-        end
-
-        break if cursor == "0" || missing_fields > 0 # Early exit!
-      end
-
-      needed = missing_fields > 0
-      info("Migration needed: #{needed} (found #{missing_fields} customers with missing fields)")
-      needed
+      # We want to run always so that if there is an error or issue we can run
+      # again. NOTE: B/c of the idempotent expectation, we are careful to not
+      # re-generate objid values. If there is one set, we will use that
+      # otherwise each run, each customer would have a different ID.
+      true
     end
 
     def migration_not_needed_banner
@@ -161,31 +141,34 @@ def process_customer_record(key)
         end
 
         # Check current field values
+        current_created = record_data['created']
         current_objid = record_data['objid']
         current_user_type = record_data['user_type']
         email = record_data['email']
 
-        needs_objid = current_objid.to_s.empty?
+        needs_objid = current_objid.to_s.empty? || true
         needs_user_type = current_user_type.to_s.empty?
 
         return unless needs_objid || needs_user_type
 
         @customers_needing_update += 1
-        unique_objid = MODEL_KLASS.generate_objid
+        unique_objid = current_objid || SecureRandom.uuid_v7_from(current_created)
+        unique_extid = OT::Utils.secure_shorten_id(Digest::SHA256.hexdigest(unique_objid))
 
         # Log what we're about to update
         updates = []
         if needs_objid
-          updates << "custid=#{custid} objid:#{unique_objid}"
+          updates << "objid:#{unique_objid} extid: #{unique_extid} custid=#{custid}"
         end
         updates << "user_type=authenticated" if needs_user_type
 
-        info("Customer #{custid}: #{updates.join(', ')}")
+        info("Customer (#{current_created}): #{updates.join(', ')}")
 
         # Apply updates if in actual run mode
         for_realsies_this_time? do
           update_fields = {}
           update_fields['objid'] = unique_objid if needs_objid
+          update_fields['extid'] = unique_extid if needs_objid
           update_fields['user_type'] = 'authenticated' if needs_user_type
 
           @redis_client.hmset(key, *update_fields.to_a.flatten)
---FILE---
@@ -18,8 +18,10 @@ def uuid_v7_from(time)
         timestamp_ms   = (time.to_f * 1000).to_i
         hex            = timestamp_ms.to_s(16).rjust(12, '0')
         timestamp_part = "#{hex[0, 8]}-#{hex[8, 4]}-7"
-        random_part    = SecureRandom.hex(9)
-        "#{timestamp_part}#{random_part[0, 3]}-#{random_part[3, 4]}-#{random_part[7, 12]}"
+        # random_part    = SecureRandom.hex(9)
+        base_uuid      = SecureRandom.uuid_v7
+        base_parts     = base_uuid.split('-')
+        "#{timestamp_part}#{base_parts[2][1..]}-#{base_parts[3]}-#{base_parts[4]}"
       end
     end
 
---FILE---
@@ -56,6 +56,19 @@ def random_fortune
       'A house is full of games and puzzles.'
     end
 
+    def generate_short_id(*)
+      input = SecureRandom.hex(32) # generate with all 256 bits
+      hash  = Digest::SHA256.hexdigest(input)
+
+      secure_shorten_id(hash, *)
+    end
+
+    def secure_shorten_id(hash, bits: 192, encoding: 36)
+      # Truncate to desired bit length
+      truncated = hash.to_i(16) >> (256 - bits)
+      truncated.to_s(encoding)
+    end
+
     # Generates a random string of specified length using predefined
     # character sets. Offers both safe and standard character sets for
     # different use cases, with the safe set excluding visually similar
@@ -298,6 +311,7 @@ def https?(str)
       rescue URI::InvalidURIError
         false
       end
+
     end
   end
 
---FILE---
@@ -1,5 +1,13 @@
 # lib/onetime/migration.rb
 
+require 'onetime'
+
+APPS_ROOT = File.join(OT::HOME, 'apps').freeze
+$LOAD_PATH.unshift(File.join(APPS_ROOT, 'api'))
+$LOAD_PATH.unshift(File.join(APPS_ROOT, 'web'))
+
+require 'onetime/models'
+
 module Onetime
   # Base class for OneTimeSecret data migrations
   #
@@ -26,6 +34,8 @@ class BaseMigration
     def initialize
       @options = {}
       @stats   = Hash.new(0)  # Auto-incrementing counter for tracking migration stats
+
+      OT.boot! unless OT.ready?
     end
 
     # Main entry point - orchestrates the full migration process
@@ -130,9 +140,9 @@ def debug(message)
       OT.ld(message)
     end
 
-    # Print visual separator line
+    # Add a visual separator line
     def separator
-      OT.li('------------------------------------------------------------')
+      '-' * 60
     end
 
     # Show progress for long-running operations
@@ -149,7 +159,7 @@ def progress(current, total, message = 'Processing', step = 100)
     # Display final migration summary
     # Yields to block for custom summary content
     def print_summary
-      separator
+      OT.li separator
       if dry_run?
         header('DRY RUN SUMMARY')
         yield(:dry_run) if block_given?
---FILE---
@@ -19,7 +19,7 @@ module System
       # eventually be removed once there is a low chance any installs
       # still need to upgrade. Or after a sufficiently long time.
       class FirstBoot < ServiceProvider
-        @base_path                     = ENV.fetch('ONETIME_HOME').freeze
+        @base_path                     = OT::HOME.freeze
         @mutable_config_defaults_path = File.join(@base_path, 'etc', 'mutable_config.yaml').freeze
 
         class << self
---FILE---
@@ -216,10 +216,6 @@ def migrate
 
     private
 
-    def separator
-      '-' * 60
-    end
-
     def get_nested_value(hash, keys)
       keys.reduce(hash) { |h, key| h&.dig(key) }
     end
---FILE---
@@ -8,17 +8,12 @@
 # - user_type: Set to 'authenticated' (default user type)
 #
 # Usage:
-#   ruby migrate/1512_customer_objid.rb --dry-run  # Preview changes
-#   ruby migrate/1512_customer_objid.rb --run      # Execute migration
+#   ruby -I./lib migrate/1512_customer_objid.rb --dry-run  # Preview changes
+#   ruby -I./lib migrate/1512_customer_objid.rb --run      # Execute migration
 #
 #   bin/ots migrate 1512_customer_objid.rb
 
-base_path = File.expand_path File.join(File.dirname(__FILE__), '..')
-$:.unshift File.join(base_path, 'lib')
-
-require 'onetime'
 require 'onetime/migration'
-
 require 'onetime/refinements/uuidv7_refinements'
 
 MODEL_KLASS = V2::Customer
@@ -57,37 +52,6 @@ def prepare
       end
     end
 
-    def migration_needed?
-      info("[1512_customer_objid] Checking if migration is needed...")
-
-      # We want to run always so that if there is an error or issue we can run
-      # again. NOTE: B/c of the idempotent expectation, we are careful to not
-      # re-generate objid values. If there is one set, we will use that
-      # otherwise each run, each customer would have a different ID.
-      true
-    end
-
-    def migration_not_needed_banner
-      info <<~HEREDOC
-
-        #{separator}
-        Migration not needed. This usually means:
-
-          1. All customer records already have objid and user_type fields
-          2. The migration has already been successfully applied
-          3. There are no customer records in the system
-
-        To verify customer record status:
-          $ bin/ots console
-          > MODEL_KLASS.values.size
-          > customer = MODEL_KLASS.load('some_customer_id')
-          > customer.objid
-          > customer.user_type
-
-        #{separator}
-      HEREDOC
-    end
-
     def migrate
       run_mode_banner
 
@@ -103,7 +67,8 @@ def migrate
         progress(@total_scanned, @total_customers, "Scanning customers") if @total_scanned % 500 == 0
 
         keys.each do |key|
-          process_customer_record(key)
+          obj = MODEL_KLASS.from_key(key)
+          process_record(obj)
         end
 
         break if cursor == "0"
@@ -127,9 +92,40 @@ def migrate
       @error_count == 0
     end
 
+    def migration_needed?
+      info("[1512_customer_objid] Checking if migration is needed...")
+
+      # We want to run always so that if there is an error or issue we can run
+      # again. NOTE: B/c of the idempotent expectation, we are careful to not
+      # re-generate objid values. If there is one set, we will use that
+      # otherwise each run, each customer would have a different ID.
+      true
+    end
+
+    def migration_not_needed_banner
+      info <<~HEREDOC
+
+        #{separator}
+        Migration not needed. This usually means:
+
+          1. All customer records already have objid and user_type fields
+          2. The migration has already been successfully applied
+          3. There are no customer records in the system
+
+        To verify customer record status:
+          $ bin/ots console
+          > #{MODEL_KLASS}.values.size
+          > customer = #{MODEL_KLASS}.load('some_customer_id')
+          > customer.objid
+          > customer.user_type
+
+        #{separator}
+      HEREDOC
+    end
+
     private
 
-    def process_customer_record(key)
+    def process_record(key)
       begin
         record_data = @redis_client.hgetall(key)
         custid = record_data['custid']
@@ -185,9 +181,6 @@ def process_customer_record(key)
       end
     end
 
-    def separator
-      '-' * 60
-    end
   end
 end
 
---FILE---
@@ -54,21 +54,21 @@ class PrintBootReceipt < ServiceProvider
         using IndifferentHashAccess
 
         def initialize
-          super(:log_banner, type: TYPE_INFO, priority: 90)
+          super(:boot_receipt, type: TYPE_INFO, priority: 90)
         end
 
         ##
         # Print the system banner with configuration and status information
         #
         # @param config [Hash] Frozen application configuration
         def start(config)
-          log('Printing system banner...')
-          print_enhanced_log_banner(config)
+          log('Printing boot receipt...')
+          print_enhanced_boot_receipt(config)
         end
 
         private
 
-        def print_enhanced_log_banner(config)
+        def print_enhanced_boot_receipt(config)
           site_config  = config.fetch(:site)
           email_config = config.fetch(:emailer, {})
           redis_info   = Familia.redis.info
---FILE---
@@ -24,7 +24,7 @@ class UserInterface < ServiceProvider
         # be set to false if authentication is disabled.
 
         def initialize
-          super(:log_banner, type: TYPE_CONFIG, priority: 20)
+          super(:boot_receipt, type: TYPE_CONFIG, priority: 20)
         end
 
         def start(*)
---FILE---
@@ -0,0 +1,213 @@
+# lib/onetime/model_migration.rb
+
+require 'onetime/migration'
+
+module Onetime
+  # Base class for migrations that operate on Familia::Horreum models
+  #
+  # Provides standardized patterns for:
+  # - Redis SCAN-based iteration over model records
+  # - Progress tracking and reporting
+  # - Error handling and recovery
+  # - Dry-run/actual-run modes
+  #
+  # Usage:
+  #   class MyModelMigration < ModelMigration
+  #     def prepare
+  #       @model_class = V2::Customer
+  #       @batch_size = 1000  # optional, defaults to 1000
+  #     end
+  #
+  #     def process_record(obj)
+  #       # Implement record processing logic
+  #       # Use track_stat() to count operations
+  #       # Wrap updates in for_realsies_this_time? block
+  #     end
+  #   end
+  class ModelMigration < BaseMigration
+    attr_reader :model_class, :batch_size, :total_records, :total_scanned,
+      :records_needing_update, :records_updated, :error_count
+
+    def initialize
+      super
+      @batch_size             = 1000
+      @total_scanned          = 0
+      @records_needing_update = 0
+      @records_updated        = 0
+      @error_count            = 0
+    end
+
+    # Override to set @model_class and optionally @batch_size
+    def prepare
+      raise NotImplementedError, "#{self.class} must set @model_class in #prepare"
+    end
+
+    # Process a single record. Must be implemented by subclasses.
+    # @param obj [Familia::Horreum] The model instance to process
+    def process_record(obj)
+      raise NotImplementedError, "#{self.class} must implement #process_record"
+    end
+
+    # Main migration implementation - handles the Redis SCAN loop
+    def migrate # rubocop:disable Naming/PredicateMethod
+      validate_model_class!
+
+      run_mode_banner
+
+      info("[#{self.class.name.split('::').last}] Starting #{model_class.name} migration")
+      info("Processing up to #{total_records} records")
+      info("Will show progress every 100 records and log each update")
+
+      scan_and_process_records
+
+      print_migration_summary
+
+      @error_count == 0
+    end
+
+    # Default implementation - always returns true
+    # Override if you need conditional migration logic
+    def migration_needed?
+      info("[#{self.class.name.split('::').last}] Checking if migration is needed...")
+      true
+    end
+
+    private
+
+    def validate_model_class!
+      unless defined?(@model_class) && @model_class
+        raise 'Model class not set. Define @model_class in your #prepare method'
+      end
+
+      unless @model_class.respond_to?(:redis) && @model_class.respond_to?(:prefix)
+        raise 'Model class must be a Familia::Horreum subclass'
+      end
+
+      @total_records = @model_class.values.size
+      @redis_client  = @model_class.redis
+      @scan_pattern  = "#{@model_class.prefix}:*:object"
+
+      info("Model class: #{@model_class.name}")
+      info("Redis connection: #{@redis_client.connection[:id]}")
+      info("Scan pattern: #{@scan_pattern}")
+      info("Total records: #{@total_records}")
+      info("Batch size: #{@batch_size}")
+
+      # Test Redis connection
+      begin
+        @redis_client.ping
+        debug('Redis connection verified')
+      rescue StandardError => ex
+        error("Cannot connect to Redis: #{ex.message}")
+        raise ex
+      end
+    end
+
+    def scan_and_process_records
+      cursor = '0'
+
+      loop do
+        cursor, keys    = @redis_client.scan(cursor, match: @scan_pattern, count: @batch_size)
+        @total_scanned += keys.size
+
+        # Always show progress for first few batches, then every 100 records
+        if @total_scanned <= 500 || @total_scanned % 100 == 0
+          progress(@total_scanned, @total_records, "Scanning #{model_class.name.split('::').last} records")
+        end
+
+        # Show batch info for debugging
+        info("Processing batch of #{keys.size} keys...") if keys.size > 0
+
+        keys.each do |key|
+          process_single_record(key)
+        end
+
+        break if cursor == '0'
+      end
+    end
+
+    def process_single_record(key)
+      begin
+        # Load the model instance
+        obj = model_class.find_by_key(key)
+
+        # Track if this record needed processing
+        records_updated_before = @records_updated
+        would_update_before = @stats[:records_would_update] || 0
+
+        # Call the subclass implementation
+        process_record(obj)
+
+        # Check if record was processed (either updated or would be updated in dry-run)
+        records_actually_updated = @records_updated > records_updated_before
+        records_would_be_updated = (@stats[:records_would_update] || 0) > would_update_before
+
+        if records_actually_updated || records_would_be_updated
+          @records_needing_update += 1
+          # Reset the would-update counter after using it
+          @stats[:records_would_update] = would_update_before if records_would_be_updated
+        end
+
+      rescue => ex
+        @error_count += 1
+        error("Error processing #{key}: #{ex.message}")
+        debug("Stack trace: #{ex.backtrace.first(3).join('; ')}")
+        track_stat(:errors)
+      end
+    end
+
+    def print_migration_summary
+      print_summary do
+        info("Total #{model_class.name.split('::').last} records scanned: #{@total_scanned}")
+        info("Records needing update: #{@records_needing_update}")
+        info("Records #{actual_run? ? 'updated' : 'that would be updated'}: #{@records_updated}")
+        info("Errors encountered: #{@error_count}")
+
+        # Print any custom stats
+        if @stats.any?
+          info("")
+          info("Additional statistics:")
+          @stats.each do |key, value|
+            next if [:errors, :records_updated, :records_would_update].include?(key)
+            info("  #{key}: #{value}")
+          end
+        end
+
+        if @error_count > 0
+          info("")
+          info("Check logs for error details")
+        end
+
+        if dry_run? && @records_needing_update > 0
+          info("")
+          info("Run with --run to apply these updates")
+        end
+      end
+    end
+
+    # Override to track record updates automatically
+    def track_stat(key, increment = 1)
+      super
+      @records_updated += increment if key == :records_updated
+    end
+
+    # Helper method for migrations to indicate a record would be updated in dry-run
+    def would_update_record
+      track_stat(:records_would_update) if dry_run?
+      track_stat(:records_updated) if actual_run?
+    end
+
+    # Helper method to get record data from Redis
+    # Useful when you need raw hash access
+    def get_record_data(key)
+      @redis_client.hgetall(key)
+    end
+
+    # Helper to update multiple fields atomically
+    def update_record_fields(key, fields)
+      return if fields.empty?
+
+      @redis_client.hmset(key, *fields.to_a.flatten)
+    end
+  end
+end
---FILE---
@@ -67,7 +67,6 @@ def migrate
         progress(@total_scanned, @total_customers, "Scanning customers") if @total_scanned % 500 == 0
 
         keys.each do |key|
-          obj = MODEL_KLASS.from_key(key)
           process_record(obj)
         end
 
---FILE---
@@ -0,0 +1,88 @@
+#!/usr/bin/env ruby
+# migrate/1512_customer_objid_aspirational.rb
+#
+# Customer Object ID and User Type Migration
+#
+# Purpose: Populates objid and user_type fields for all existing Customer records.
+# - objid: Set to a UUIDv7 based on the customer's created timestamp
+# - extid: Set to a shortened hash of the objid
+# - user_type: Set to 'authenticated' (default user type)
+#
+# Usage:
+#   ruby -I./lib migrate/1512_customer_objid_aspirational.rb --dry-run  # Preview changes
+#   ruby -I./lib migrate/1512_customer_objid_aspirational.rb --run      # Execute migration
+#
+#   bin/ots migrate 1512_customer_objid_aspirational.rb
+
+
+require 'onetime/model_migration'
+require 'onetime/refinements/uuidv7_refinements'
+
+module Onetime
+  class Migration < ModelMigration
+    using Onetime::UUIDv7Refinements
+
+    def prepare
+      @model_class = V2::Customer
+      @batch_size = 1000
+    end
+
+    def process_record(obj)
+      # Skip records with empty custid
+      if obj.custid.to_s.empty?
+        track_stat(:skipped_empty_custid)
+        return
+      end
+
+      # Check if updates are needed
+      needs_objid = obj.objid.to_s.empty?
+      needs_extid = obj.extid.to_s.empty?
+      needs_user_type = obj.user_type.to_s.empty?
+
+      return unless needs_objid || needs_extid || needs_user_type
+
+      # Log what we're updating
+      updates = []
+      updates << "objid" if needs_objid
+      updates << "extid" if needs_extid
+      updates << "user_type" if needs_user_type
+
+      info("Updating record #{obj.custid}: #{updates.join(', ')}")
+
+      # Track that this record will be updated
+      would_update_record
+
+      # Apply updates if in actual run mode
+      for_realsies_this_time? do
+        if needs_objid
+          obj.objid = SecureRandom.uuid_v7_from(obj.created)
+          track_stat(:objid_set)
+        end
+
+        if needs_extid
+          obj.extid = OT::Utils.secure_shorten_id(Digest::SHA256.hexdigest(obj.objid))
+          track_stat(:extid_set)
+        end
+
+        if needs_user_type
+          obj.user_type = 'authenticated'
+          track_stat(:user_type_set)
+        end
+
+        obj.save
+      end
+    end
+
+    def migration_needed?
+      # Always return true to allow re-running for error recovery
+      # The migration is idempotent - it won't overwrite existing values
+      true
+    end
+  end
+end
+
+# If this script is run directly
+if __FILE__ == $0
+  OT.boot! :cli
+  exit(Onetime::Migration.run(run: ARGV.include?('--run')) ? 0 : 1)
+end
---FILE---
@@ -0,0 +1,85 @@
+#!/usr/bin/env ruby
+# migrate/example_secret_stats_migration.rb
+#
+# Secret Statistics Migration Example
+#
+# Purpose: Demonstrates ModelMigration usage by adding view_count field to secrets
+# This is an example migration showing how to use the ModelMigration base class
+#
+# Usage:
+#   ruby -I./lib migrate/example_secret_stats_migration.rb --dry-run  # Preview changes
+#   ruby -I./lib migrate/example_secret_stats_migration.rb --run      # Execute migration
+#
+#   bin/ots migrate example_secret_stats_migration.rb
+
+require 'onetime/model_migration'
+
+module Onetime
+  class Migration < ModelMigration
+    def prepare
+      @model_class = V2::Secret
+      @batch_size = 2000  # Secrets might be more numerous than customers
+    end
+
+    def process_record(obj)
+      # Skip expired or burned secrets
+      if obj.state == 'burned'
+        track_stat(:skipped_burned)
+        return
+      end
+
+      # Check if migration is needed for this record
+      needs_view_count = obj.view_count.to_s.empty?
+      needs_last_viewed = obj.last_viewed.to_s.empty? && obj.viewed?
+
+      return unless needs_view_count || needs_last_viewed
+
+      # Log what we're updating
+      updates = []
+      updates << "view_count=0" if needs_view_count
+      updates << "last_viewed" if needs_last_viewed
+
+      debug("Updating secret #{obj.key}: #{updates.join(', ')}")
+
+      # Apply updates if in actual run mode
+      for_realsies_this_time? do
+        if needs_view_count
+          obj.view_count = 0
+          track_stat(:view_count_initialized)
+        end
+
+        if needs_last_viewed && obj.viewed?
+          # Set to updated time if we don't have better data
+          obj.last_viewed = obj.updated || obj.created
+          track_stat(:last_viewed_set)
+        end
+
+        obj.save
+        track_stat(:records_updated)
+      end
+    end
+
+    def migration_needed?
+      # Check a sample of records to see if migration is needed
+      sample_size = 10
+      sample_keys = @redis_client.scan(0, match: @scan_pattern, count: sample_size)[1]
+
+      sample_keys.each do |key|
+        record_data = get_record_data(key)
+        if record_data['view_count'].to_s.empty?
+          info("Found records missing view_count field")
+          return true
+        end
+      end
+
+      info("Sample check shows all records have required fields")
+      false
+    end
+  end
+end
+
+# If this script is run directly
+if __FILE__ == $0
+  OT.boot! :cli
+  exit(Onetime::Migration.run(run: ARGV.include?('--run')) ? 0 : 1)
+end
---FILE---
@@ -12,7 +12,7 @@ module Onetime
   class CLI < Drydock::Command
     def init
       # Make sure all the models are loaded before calling boot
-      OT.boot! :cli
+      OT.boot! :cli unless OT.ready?
     end
 
     private
---FILE---
@@ -56,7 +56,7 @@ def migrate # rubocop:disable Naming/PredicateMethod
 
       info("[#{self.class.name.split('::').last}] Starting #{model_class.name} migration")
       info("Processing up to #{total_records} records")
-      info("Will show progress every 100 records and log each update")
+      info('Will show progress every 100 records and log each update')
 
       scan_and_process_records
 
@@ -66,6 +66,8 @@ def migrate # rubocop:disable Naming/PredicateMethod
     end
 
     # Default implementation - always returns true
+    # Always return true to allow re-running for error recovery
+    # The migration is idempotent - it won't overwrite existing values
     # Override if you need conditional migration logic
     def migration_needed?
       info("[#{self.class.name.split('::').last}] Checking if migration is needed...")
@@ -116,7 +118,7 @@ def scan_and_process_records
         end
 
         # Show batch info for debugging
-        info("Processing batch of #{keys.size} keys...") if keys.size > 0
+        info("Processing batch of #{keys.size} keys...") unless keys.empty?
 
         keys.each do |key|
           process_single_record(key)
@@ -127,13 +129,12 @@ def scan_and_process_records
     end
 
     def process_single_record(key)
-      begin
         # Load the model instance
         obj = model_class.find_by_key(key)
 
         # Track if this record needed processing
         records_updated_before = @records_updated
-        would_update_before = @stats[:records_would_update] || 0
+        would_update_before    = @stats[:records_would_update] || 0
 
         # Call the subclass implementation
         process_record(obj)
@@ -143,17 +144,15 @@ def process_single_record(key)
         records_would_be_updated = (@stats[:records_would_update] || 0) > would_update_before
 
         if records_actually_updated || records_would_be_updated
-          @records_needing_update += 1
+          @records_needing_update      += 1
           # Reset the would-update counter after using it
           @stats[:records_would_update] = would_update_before if records_would_be_updated
         end
-
-      rescue => ex
+    rescue StandardError => ex
         @error_count += 1
         error("Error processing #{key}: #{ex.message}")
         debug("Stack trace: #{ex.backtrace.first(3).join('; ')}")
         track_stat(:errors)
-      end
     end
 
     def print_migration_summary
@@ -165,22 +164,23 @@ def print_migration_summary
 
         # Print any custom stats
         if @stats.any?
-          info("")
-          info("Additional statistics:")
+          info('')
+          info('Additional statistics:')
           @stats.each do |key, value|
             next if [:errors, :records_updated, :records_would_update].include?(key)
+
             info("  #{key}: #{value}")
           end
         end
 
         if @error_count > 0
-          info("")
-          info("Check logs for error details")
+          info('')
+          info('Check logs for error details')
         end
 
         if dry_run? && @records_needing_update > 0
-          info("")
-          info("Run with --run to apply these updates")
+          info('')
+          info('Run with --run to apply these updates')
         end
       end
     end
---FILE---
@@ -28,56 +28,20 @@ def prepare
     end
 
     def process_record(obj)
-      # Skip records with empty custid
-      if obj.custid.to_s.empty?
-        track_stat(:skipped_empty_custid)
-        return
-      end
-
-      # Check if updates are needed
-      needs_objid = obj.objid.to_s.empty?
-      needs_extid = obj.extid.to_s.empty?
-      needs_user_type = obj.user_type.to_s.empty?
-
-      return unless needs_objid || needs_extid || needs_user_type
-
-      # Log what we're updating
-      updates = []
-      updates << "objid" if needs_objid
-      updates << "extid" if needs_extid
-      updates << "user_type" if needs_user_type
+      return track_stat(:skipped_empty_custid) if obj.custid.to_s.empty?
 
-      info("Updating record #{obj.custid}: #{updates.join(', ')}")
-
-      # Track that this record will be updated
       would_update_record
 
-      # Apply updates if in actual run mode
       for_realsies_this_time? do
-        if needs_objid
-          obj.objid = SecureRandom.uuid_v7_from(obj.created)
-          track_stat(:objid_set)
-        end
-
-        if needs_extid
-          obj.extid = OT::Utils.secure_shorten_id(Digest::SHA256.hexdigest(obj.objid))
-          track_stat(:extid_set)
-        end
-
-        if needs_user_type
-          obj.user_type = 'authenticated'
-          track_stat(:user_type_set)
-        end
+        obj.objid = obj.objid || SecureRandom.uuid_v7_from(obj.created)
+        obj.extid = obj.extid || OT::Utils.secure_shorten_id(Digest::SHA256.hexdigest(obj.objid))
+        obj.user_type = obj.user_type || 'authenticated'
 
         obj.save
+        track_stat(:customers_updated)
       end
     end
 
-    def migration_needed?
-      # Always return true to allow re-running for error recovery
-      # The migration is idempotent - it won't overwrite existing values
-      true
-    end
   end
 end
 
---FILE---
@@ -393,7 +393,7 @@ def destroy_requested
     # This method overrides the default save behavior to prevent
     # anonymous customers from being persisted to the database.
     def save **kwargs
-      raise Onetime::Problem, "Anonymous cannot be saved #{self.class} #{rediskey}" if anonymous?
+      raise Onetime::Problem, "Cannot save anonymous #{self.class} #{identifier}" if anonymous?
 
       super
     end
---FILE---
@@ -1,191 +1,4 @@
 # lib/onetime/migration.rb
 
-require 'onetime'
-
-APPS_ROOT = File.join(OT::HOME, 'apps').freeze
-$LOAD_PATH.unshift(File.join(APPS_ROOT, 'api'))
-$LOAD_PATH.unshift(File.join(APPS_ROOT, 'web'))
-
-require 'onetime/models'
-
-module Onetime
-  # Base class for OneTimeSecret data migrations
-  #
-  # Migrations are idempotent scripts that modify application data or configuration.
-  # Unlike traditional database migrations, these don't track execution state -
-  # instead they detect if changes are needed via migration_needed?.
-  #
-  # Usage:
-  #   class MyMigration < BaseMigration
-  #     def migration_needed?
-  #       # Return true if migration should run
-  #     end
-  #
-  #     def migrate
-  #       # Perform the actual migration work
-  #     end
-  #   end
-  #
-  # Run via CLI: `bin/ots migrate [--run] my_migration.rb`
-  class BaseMigration
-    attr_accessor :options
-    attr_reader :stats
-
-    def initialize
-      @options = {}
-      @stats   = Hash.new(0)  # Auto-incrementing counter for tracking migration stats
-
-      OT.boot! unless OT.ready?
-    end
-
-    # Main entry point - orchestrates the full migration process
-    # @param options [Hash] CLI options, typically { run: true/false }
-    # @return [Boolean] true if migration completed successfully
-    def self.run(options = {})
-      migration         = new
-      migration.options = options
-      migration.prepare
-
-      is_needed = migration.migration_needed?
-      migration.info ''
-      migration.info("Migration needed? #{is_needed}.")
-      unless is_needed
-        migration.info ''
-        migration.migration_not_needed_banner
-        return false
-      end
-
-      migration.migrate
-    end
-
-    # Hook for subclasses to initialize instance variables and validate preconditions
-    # Called before migration_needed? check
-    def prepare
-      debug('Preparing migration - default implementation')
-    end
-
-    # Perform the actual migration work
-    # Must be implemented by subclasses
-    # @return [Boolean] true if migration succeeded
-    def migrate
-      raise NotImplementedError, "#{self.class} must implement #migrate"
-    end
-
-    # Detect if this migration needs to run
-    # Should return false if migration has already been applied
-    # Must be implemented by subclasses
-    # @return [Boolean] true if migration should proceed
-    def migration_needed?
-      raise NotImplementedError, "#{self.class} must implement #migration_needed?"
-    end
-
-    # === Run Mode Control ===
-    # Migrations support dry-run mode (default) and actual-run mode (--run flag)
-
-    # @return [Boolean] true if running in preview mode (no changes made)
-    def dry_run?
-      !options[:run]
-    end
-
-    # @return [Boolean] true if changes will actually be applied
-    def actual_run?
-      options[:run]
-    end
-
-    # Display banner indicating current run mode
-    def run_mode_banner
-      header("Running in #{dry_run? ? 'DRY RUN' : 'ACTUAL RUN'} mode")
-      info("#{dry_run? ? 'No changes will be made' : 'Changes WILL be applied to the database'}")
-      separator
-    end
-
-    # Execute block only if in actual run mode
-    # Use this to wrap destructive operations
-    # @yield Block to execute if in actual run mode
-    # @return [Boolean] true if block was executed
-    def for_realsies_this_time?
-      if actual_run?
-        yield
-        true
-      else
-        false
-      end
-    end
-
-    # Increment a named counter for migration statistics
-    # @param key [Symbol] stat name to increment
-    # @param increment [Integer] amount to add (default 1)
-    def track_stat(key, increment = 1)
-      @stats[key] += increment
-    end
-
-    # === Logging Methods ===
-    # Consistent output formatting for migration scripts
-
-    # Print prominent header message
-    # @param message [String] text to display as header
-    def header(message)
-      OT.li(message.upcase)
-    end
-
-    # Print informational message
-    # @param message [String] text to display
-    def info(message)
-      OT.li(message)
-    end
-
-    # Print debug message (only shown in debug mode)
-    # @param message [String] text to display
-    def debug(message)
-      OT.ld(message)
-    end
-
-    # Add a visual separator line
-    def separator
-      '-' * 60
-    end
-
-    # Show progress for long-running operations
-    # @param current [Integer] current item number
-    # @param total [Integer] total items to process
-    # @param message [String] operation description
-    # @param step [Integer] how often to show progress (every N items)
-    def progress(current, total, message = 'Processing', step = 100)
-      if current % step == 0 || current == total
-        OT.li "#{message} #{current}/#{total}..."
-      end
-    end
-
-    # Display final migration summary
-    # Yields to block for custom summary content
-    def print_summary
-      OT.li separator
-      if dry_run?
-        header('DRY RUN SUMMARY')
-        yield(:dry_run) if block_given?
-        info('To make actual changes, run with the --run option')
-      else
-        header('ACTUAL RUN SUMMARY')
-        yield(:actual_run) if block_given?
-      end
-    end
-
-    def migration_not_needed_banner
-      info 'This usually means that the migration has already been applied.'
-    end
-
-    protected
-
-    # Access to Redis database (defaults to DB 6)
-    # @return [Redis] configured Redis connection
-    def redis
-      @redis ||= Familia.redis(6)
-    end
-
-    # Standard error logging for migrations
-    # @param message [String] error description
-    def error(message)
-      OT.le(message)
-    end
-  end
-end
+require_relative 'migration/base_migration'
+require_relative 'migration/model_migration'
---FILE---
@@ -0,0 +1,192 @@
+# lib/onetime/migration.rb
+
+require 'onetime'
+
+APPS_ROOT = File.join(OT::HOME, 'apps').freeze
+$LOAD_PATH.unshift(File.join(APPS_ROOT, 'api'))
+$LOAD_PATH.unshift(File.join(APPS_ROOT, 'web'))
+
+require 'onetime/models'
+
+module Onetime
+  # Base class for OneTimeSecret data migrations
+  #
+  # Migrations are idempotent scripts that modify application data or configuration.
+  # Unlike traditional database migrations, these don't track execution state -
+  # instead they detect if changes are needed via migration_needed?.
+  #
+  # Usage:
+  #   class MyMigration < BaseMigration
+  #     def migration_needed?
+  #       # Return true if migration should run
+  #     end
+  #
+  #     def migrate
+  #       # Perform the actual migration work
+  #     end
+  #   end
+  #
+  # Run via CLI: `bin/ots migrate [--run] my_migration.rb`
+  class BaseMigration
+    attr_accessor :options
+    attr_reader :stats
+
+    def initialize
+      @options = {}
+      @stats   = Hash.new(0)  # Auto-incrementing counter for tracking migration stats
+    end
+
+    # Main entry point - orchestrates the full migration process
+    # @param options [Hash] CLI options, typically { run: true/false }
+    # @return [Boolean] true if migration completed successfully
+    def self.run(options = {})
+      migration         = new
+      migration.options = options
+      migration.prepare
+
+      is_needed = migration.migration_needed?
+      migration.info ''
+      migration.info("Migration needed? #{is_needed}.")
+      unless is_needed
+        migration.info ''
+        migration.migration_not_needed_banner
+        return false
+      end
+
+      migration.migrate
+    end
+
+    # Hook for subclasses to initialize instance variables and validate preconditions
+    # Called before migration_needed? check
+    def prepare
+      debug('Preparing migration - default implementation')
+    end
+
+    # Perform the actual migration work
+    # Must be implemented by subclasses
+    # @return [Boolean] true if migration succeeded
+    def migrate
+      raise NotImplementedError, "#{self.class} must implement #migrate"
+    end
+
+    # Detect if this migration needs to run
+    # Should return false if migration has already been applied
+    # Must be implemented by subclasses
+    # @return [Boolean] true if migration should proceed
+    def migration_needed?
+      raise NotImplementedError, "#{self.class} must implement #migration_needed?"
+    end
+
+    # === Run Mode Control ===
+    # Migrations support dry-run mode (default) and actual-run mode (--run flag)
+
+    # @return [Boolean] true if running in preview mode (no changes made)
+    def dry_run?
+      !options[:run]
+    end
+
+    # @return [Boolean] true if changes will actually be applied
+    def actual_run?
+      options[:run]
+    end
+
+    # Display banner indicating current run mode
+    def run_mode_banner
+      header("Running in #{dry_run? ? 'DRY RUN' : 'ACTUAL RUN'} mode")
+      info("#{dry_run? ? 'No changes will be made' : 'Changes WILL be applied to the database'}")
+      separator
+    end
+
+    # Execute block only if in actual run mode
+    # Use this to wrap destructive operations
+    # @yield Block to execute if in actual run mode
+    # @return [Boolean] true if block was executed
+    def for_realsies_this_time?
+      if actual_run?
+        yield
+        true
+      else
+        false
+      end
+    # rescue StandardError => e
+    #   error("[MIGRATE] #{e.class}: #{e.message}")
+    #   false
+    end
+
+    # Increment a named counter for migration statistics
+    # @param key [Symbol] stat name to increment
+    # @param increment [Integer] amount to add (default 1)
+    def track_stat(key, increment = 1)
+      @stats[key] += increment
+    end
+
+    # === Logging Methods ===
+    # Consistent output formatting for migration scripts
+
+    # Print prominent header message
+    # @param message [String] text to display as header
+    def header(message)
+      OT.li(message.upcase)
+    end
+
+    # Print informational message
+    # @param message [String] text to display
+    def info(message)
+      OT.li(message)
+    end
+
+    # Print debug message (only shown in debug mode)
+    # @param message [String] text to display
+    def debug(message)
+      OT.ld(message)
+    end
+
+    # Add a visual separator line
+    def separator
+      '-' * 60
+    end
+
+    # Show progress for long-running operations
+    # @param current [Integer] current item number
+    # @param total [Integer] total items to process
+    # @param message [String] operation description
+    # @param step [Integer] how often to show progress (every N items)
+    def progress(current, total, message = 'Processing', step = 100)
+      if current % step == 0 || current == total
+        OT.li "#{message} #{current}/#{total}..."
+      end
+    end
+
+    # Display final migration summary
+    # Yields to block for custom summary content
+    def print_summary
+      OT.li separator
+      if dry_run?
+        header('DRY RUN SUMMARY')
+        yield(:dry_run) if block_given?
+        info('To make actual changes, run with the --run option')
+      else
+        header('ACTUAL RUN SUMMARY')
+        yield(:actual_run) if block_given?
+      end
+    end
+
+    def migration_not_needed_banner
+      info 'This usually means that the migration has already been applied.'
+    end
+
+    protected
+
+    # Access to Redis database (defaults to DB 6)
+    # @return [Redis] configured Redis connection
+    def redis
+      @redis ||= Familia.redis(6)
+    end
+
+    # Standard error logging for migrations
+    # @param message [String] error description
+    def error(message)
+      OT.le(message)
+    end
+  end
+end
---FILE---
@@ -1,6 +1,6 @@
-# lib/onetime/model_migration.rb
+# lib/onetime/migration/model_migration.rb
 
-require 'onetime/migration'
+require_relative 'base_migration'
 
 module Onetime
   # Base class for migrations that operate on Familia::Horreum models
@@ -26,7 +26,7 @@ module Onetime
   #   end
   class ModelMigration < BaseMigration
     attr_reader :model_class, :batch_size, :total_records, :total_scanned,
-      :records_needing_update, :records_updated, :error_count
+      :records_needing_update, :records_updated, :error_count, :interactive
 
     def initialize
       super
@@ -52,6 +52,10 @@ def process_record(obj)
     def migrate # rubocop:disable Naming/PredicateMethod
       validate_model_class!
 
+      # Set `@interactive = true` in the implementing migration class
+      # for an interactive debug session on a per-record basis.
+      require 'pry-byebug' if interactive
+
       run_mode_banner
 
       info("[#{self.class.name.split('::').last}] Starting #{model_class.name} migration")
@@ -151,7 +155,10 @@ def process_single_record(key)
     rescue StandardError => ex
         @error_count += 1
         error("Error processing #{key}: #{ex.message}")
-        debug("Stack trace: #{ex.backtrace.first(3).join('; ')}")
+        debug(%(Stack trace: #{ex.backtrace.first(5).join("\n")}))
+
+        binding.pry if interactive # rubocop:disable Lint/Debugger
+
         track_stat(:errors)
     end
 
---FILE---
@@ -1,182 +1,47 @@
-#!/usr/bin/env ruby
 # migrate/1512_customer_objid.rb
 #
 # Customer Object ID and User Type Migration
 #
 # Purpose: Populates objid and user_type fields for all existing Customer records.
-# - objid: Set to the customer's custid value
+# - objid: Set to a UUIDv7 based on the customer's created timestamp
+# - extid: Set to a shortened hash of the objid
 # - user_type: Set to 'authenticated' (default user type)
 #
 # Usage:
-#   ruby -I./lib migrate/1512_customer_objid.rb --dry-run  # Preview changes
-#   ruby -I./lib migrate/1512_customer_objid.rb --run      # Execute migration
+#   bin/ots migrate 1512_customer_objid_aspirational.rb # Preview changes
+#   bin/ots migrate --run 1512_customer_objid_aspirational.rb
 #
-#   bin/ots migrate 1512_customer_objid.rb
+#   ruby -I./lib migrate/1512_customer_objid_aspirational.rb --dry-run  # Preview changes
+#   ruby -I./lib migrate/1512_customer_objid_aspirational.rb --run
+#
+
 
 require 'onetime/migration'
 require 'onetime/refinements/uuidv7_refinements'
 
-MODEL_KLASS = V2::Customer
-
 module Onetime
-  class Migration < BaseMigration
+  class Migration < ModelMigration
     using Onetime::UUIDv7Refinements
 
     def prepare
-      info("[1512_customer_objid] Preparing customer objid and user_type migration")
-
-      # Get total customer count using Familia::SortedSet
-      @total_customers = MODEL_KLASS.values.size
-      @redis_client = MODEL_KLASS.redis
-      @scan_pattern = "#{MODEL_KLASS.prefix}:*:object"
+      @model_class = V2::Customer
       @batch_size = 1000
 
-      # Initialize counters
-      @total_scanned = 0
-      @customers_needing_update = 0
-      @customers_updated = 0
-      @error_count = 0
-
-      info("Redis connection: #{@redis_client.connection[:id]}")
-      info("Scan pattern: #{@scan_pattern}")
-      info("Total customers in system: #{@total_customers}")
-      info("Batch size: #{@batch_size}")
-
-      # Test Redis connection
-      begin
-        @redis_client.ping
-        debug("Redis connection verified")
-      rescue => ex
-        error("Cannot connect to Redis: #{ex.message}")
-        raise ex
-      end
-    end
-
-    def migrate
-      run_mode_banner
-
-      info("[1512_customer_objid] Starting customer objid and user_type migration")
-      info("Processing up to #{@total_customers} customer records")
-
-      cursor = "0"
-
-      loop do
-        cursor, keys = @redis_client.scan(cursor, match: @scan_pattern, count: @batch_size)
-        @total_scanned += keys.size
-
-        progress(@total_scanned, @total_customers, "Scanning customers") if @total_scanned % 500 == 0
-
-        keys.each do |key|
-          process_record(obj)
-        end
-
-        break if cursor == "0"
-      end
-
-      print_summary do
-        info("Total customers scanned: #{@total_scanned}")
-        info("Customers needing update: #{@customers_needing_update}")
-        info("Customers updated: #{@customers_updated}")
-        info("Errors encountered: #{@error_count}")
-
-        if @error_count > 0
-          info("Check logs for error details")
-        end
-
-        if dry_run? && @customers_needing_update > 0
-          info("Run with --run to apply these updates")
-        end
-      end
-
-      @error_count == 0
-    end
-
-    def migration_needed?
-      info("[1512_customer_objid] Checking if migration is needed...")
-
-      # We want to run always so that if there is an error or issue we can run
-      # again. NOTE: B/c of the idempotent expectation, we are careful to not
-      # re-generate objid values. If there is one set, we will use that
-      # otherwise each run, each customer would have a different ID.
-      true
+      @interactive = true
     end
 
-    def migration_not_needed_banner
-      info <<~HEREDOC
-
-        #{separator}
-        Migration not needed. This usually means:
-
-          1. All customer records already have objid and user_type fields
-          2. The migration has already been successfully applied
-          3. There are no customer records in the system
-
-        To verify customer record status:
-          $ bin/ots console
-          > #{MODEL_KLASS}.values.size
-          > customer = #{MODEL_KLASS}.load('some_customer_id')
-          > customer.objid
-          > customer.user_type
-
-        #{separator}
-      HEREDOC
-    end
-
-    private
-
-    def process_record(key)
-      begin
-        record_data = @redis_client.hgetall(key)
-        custid = record_data['custid']
-
-        if custid.to_s.empty?
-          debug("Skipping #{key} (empty custid)")
-          track_stat(:skipped_empty_custid)
-          return
-        end
-
-        # Check current field values
-        current_created = record_data['created']
-        current_objid = record_data['objid']
-        current_user_type = record_data['user_type']
-        email = record_data['email']
-
-        needs_objid = current_objid.to_s.empty? || true
-        needs_user_type = current_user_type.to_s.empty?
-
-        return unless needs_objid || needs_user_type
-
-        @customers_needing_update += 1
-        unique_objid = current_objid || SecureRandom.uuid_v7_from(current_created)
-        unique_extid = OT::Utils.secure_shorten_id(Digest::SHA256.hexdigest(unique_objid))
-
-        # Log what we're about to update
-        updates = []
-        if needs_objid
-          updates << "objid:#{unique_objid} extid: #{unique_extid} custid=#{custid}"
-        end
-        updates << "user_type=authenticated" if needs_user_type
-
-        info("Customer (#{current_created}): #{updates.join(', ')}")
+    def process_record(obj)
+      return track_stat(:skipped_empty_custid) if obj.custid.to_s.empty?
 
-        # Apply updates if in actual run mode
-        for_realsies_this_time? do
-          update_fields = {}
-          update_fields['objid'] = unique_objid if needs_objid
-          update_fields['extid'] = unique_extid if needs_objid
-          update_fields['user_type'] = 'authenticated' if needs_user_type
+      would_update_record
 
-          @redis_client.hmset(key, *update_fields.to_a.flatten)
-          @customers_updated += 1
-          track_stat(:customers_updated)
-          track_stat(:objid_set) if needs_objid
-          track_stat(:user_type_set) if needs_user_type
-        end
+      for_realsies_this_time? do
+        obj.objid = obj.objid || SecureRandom.uuid_v7_from(obj.created)
+        obj.extid = obj.extid || OT::Utils.secure_shorten_id(Digest::SHA256.hexdigest(obj.objid))
+        obj.user_type = 'authenticated'
 
-      rescue => ex
-        @error_count += 1
-        error("Error processing #{key}: #{ex.message}")
-        track_stat(:errors)
+        obj.save
+        track_stat(:customers_updated)
       end
     end
 
---FILE---
@@ -1,52 +0,0 @@
-#!/usr/bin/env ruby
-# migrate/1512_customer_objid_aspirational.rb
-#
-# Customer Object ID and User Type Migration
-#
-# Purpose: Populates objid and user_type fields for all existing Customer records.
-# - objid: Set to a UUIDv7 based on the customer's created timestamp
-# - extid: Set to a shortened hash of the objid
-# - user_type: Set to 'authenticated' (default user type)
-#
-# Usage:
-#   ruby -I./lib migrate/1512_customer_objid_aspirational.rb --dry-run  # Preview changes
-#   ruby -I./lib migrate/1512_customer_objid_aspirational.rb --run      # Execute migration
-#
-#   bin/ots migrate 1512_customer_objid_aspirational.rb
-
-
-require 'onetime/model_migration'
-require 'onetime/refinements/uuidv7_refinements'
-
-module Onetime
-  class Migration < ModelMigration
-    using Onetime::UUIDv7Refinements
-
-    def prepare
-      @model_class = V2::Customer
-      @batch_size = 1000
-    end
-
-    def process_record(obj)
-      return track_stat(:skipped_empty_custid) if obj.custid.to_s.empty?
-
-      would_update_record
-
-      for_realsies_this_time? do
-        obj.objid = obj.objid || SecureRandom.uuid_v7_from(obj.created)
-        obj.extid = obj.extid || OT::Utils.secure_shorten_id(Digest::SHA256.hexdigest(obj.objid))
-        obj.user_type = obj.user_type || 'authenticated'
-
-        obj.save
-        track_stat(:customers_updated)
-      end
-    end
-
-  end
-end
-
-# If this script is run directly
-if __FILE__ == $0
-  OT.boot! :cli
-  exit(Onetime::Migration.run(run: ARGV.include?('--run')) ? 0 : 1)
-end
---FILE---
@@ -0,0 +1,190 @@
+#!/usr/bin/env ruby
+# migrate/1512_customer_objid_original.rb
+#
+# Customer Object ID and User Type Migration
+#
+# Purpose: Populates objid and user_type fields for all existing Customer records.
+# - objid: Set to the customer's custid value
+# - user_type: Set to 'authenticated' (default user type)
+#
+# Usage:
+#   ruby -I./lib migrate/1512_customer_objid.rb --dry-run  # Preview changes
+#   ruby -I./lib migrate/1512_customer_objid.rb --run      # Execute migration
+#
+#   bin/ots migrate 1512_customer_objid.rb
+
+require 'onetime/migration'
+require 'onetime/refinements/uuidv7_refinements'
+
+MODEL_KLASS = V2::Customer
+
+module Onetime
+  class Migration < BaseMigration
+    using Onetime::UUIDv7Refinements
+
+    def prepare
+      info("[1512_customer_objid] Preparing customer objid and user_type migration")
+
+      # Get total customer count using Familia::SortedSet
+      @total_customers = MODEL_KLASS.values.size
+      @redis_client = MODEL_KLASS.redis
+      @scan_pattern = "#{MODEL_KLASS.prefix}:*:object"
+      @batch_size = 1000
+
+      # Initialize counters
+      @total_scanned = 0
+      @customers_needing_update = 0
+      @customers_updated = 0
+      @error_count = 0
+
+      info("Redis connection: #{@redis_client.connection[:id]}")
+      info("Scan pattern: #{@scan_pattern}")
+      info("Total customers in system: #{@total_customers}")
+      info("Batch size: #{@batch_size}")
+
+      # Test Redis connection
+      begin
+        @redis_client.ping
+        debug("Redis connection verified")
+      rescue => ex
+        error("Cannot connect to Redis: #{ex.message}")
+        raise ex
+      end
+    end
+
+    def migrate
+      run_mode_banner
+
+      info("[1512_customer_objid] Starting customer objid and user_type migration")
+      info("Processing up to #{@total_customers} customer records")
+
+      cursor = "0"
+
+      loop do
+        cursor, keys = @redis_client.scan(cursor, match: @scan_pattern, count: @batch_size)
+        @total_scanned += keys.size
+
+        progress(@total_scanned, @total_customers, "Scanning customers") if @total_scanned % 500 == 0
+
+        keys.each do |key|
+          process_record(key)
+        end
+
+        break if cursor == "0"
+      end
+
+      print_summary do
+        info("Total customers scanned: #{@total_scanned}")
+        info("Customers needing update: #{@customers_needing_update}")
+        info("Customers updated: #{@customers_updated}")
+        info("Errors encountered: #{@error_count}")
+
+        if @error_count > 0
+          info("Check logs for error details")
+        end
+
+        if dry_run? && @customers_needing_update > 0
+          info("Run with --run to apply these updates")
+        end
+      end
+
+      @error_count == 0
+    end
+
+    def migration_needed?
+      info("[1512_customer_objid] Checking if migration is needed...")
+
+      # We want to run always so that if there is an error or issue we can run
+      # again. NOTE: B/c of the idempotent expectation, we are careful to not
+      # re-generate objid values. If there is one set, we will use that
+      # otherwise each run, each customer would have a different ID.
+      true
+    end
+
+    def migration_not_needed_banner
+      info <<~HEREDOC
+
+        #{separator}
+        Migration not needed. This usually means:
+
+          1. All customer records already have objid and user_type fields
+          2. The migration has already been successfully applied
+          3. There are no customer records in the system
+
+        To verify customer record status:
+          $ bin/ots console
+          > #{MODEL_KLASS}.values.size
+          > customer = #{MODEL_KLASS}.load('some_customer_id')
+          > customer.objid
+          > customer.user_type
+
+        #{separator}
+      HEREDOC
+    end
+
+    private
+
+    def process_record(key)
+      begin
+        record_data = @redis_client.hgetall(key)
+        custid = record_data['custid']
+
+        if custid.to_s.empty?
+          debug("Skipping #{key} (empty custid)")
+          track_stat(:skipped_empty_custid)
+          return
+        end
+
+        # Check current field values
+        current_created = record_data['created']
+        current_objid = record_data['objid']
+        current_user_type = record_data['user_type']
+        email = record_data['email']
+
+        needs_objid = current_objid.to_s.empty? || true
+        needs_user_type = current_user_type.to_s.empty?
+
+        return unless needs_objid || needs_user_type
+
+        @customers_needing_update += 1
+        unique_objid = current_objid || SecureRandom.uuid_v7_from(current_created)
+        unique_extid = OT::Utils.secure_shorten_id(Digest::SHA256.hexdigest(unique_objid))
+
+        # Log what we're about to update
+        updates = []
+        if needs_objid
+          updates << "objid:#{unique_objid} extid: #{unique_extid} custid=#{custid}"
+        end
+        updates << "user_type=authenticated" if needs_user_type
+
+        info("Customer (#{current_created}): #{updates.join(', ')}")
+
+        # Apply updates if in actual run mode
+        for_realsies_this_time? do
+          update_fields = {}
+          update_fields['objid'] = unique_objid if needs_objid
+          update_fields['extid'] = unique_extid if needs_objid
+          update_fields['user_type'] = 'authenticated' if needs_user_type
+
+          @redis_client.hmset(key, *update_fields.to_a.flatten)
+          @customers_updated += 1
+          track_stat(:customers_updated)
+          track_stat(:objid_set) if needs_objid
+          track_stat(:user_type_set) if needs_user_type
+        end
+
+      rescue => ex
+        @error_count += 1
+        error("Error processing #{key}: #{ex.message}")
+        track_stat(:errors)
+      end
+    end
+
+  end
+end
+
+# If this script is run directly
+if __FILE__ == $0
+  OT.boot! :cli
+  exit(Onetime::Migration.run(run: ARGV.include?('--run')) ? 0 : 1)
+end
---FILE---
@@ -26,7 +26,7 @@ module Onetime
   #   end
   class ModelMigration < BaseMigration
     attr_reader :model_class, :batch_size, :total_records, :total_scanned,
-      :records_needing_update, :records_updated, :error_count, :interactive
+      :records_needing_update, :records_updated, :error_count
 
     def initialize
       super
@@ -52,10 +52,6 @@ def process_record(obj)
     def migrate # rubocop:disable Naming/PredicateMethod
       validate_model_class!
 
-      # Set `@interactive = true` in the implementing migration class
-      # for an interactive debug session on a per-record basis.
-      require 'pry-byebug' if interactive
-
       run_mode_banner
 
       info("[#{self.class.name.split('::').last}] Starting #{model_class.name} migration")
@@ -136,29 +132,17 @@ def process_single_record(key)
         # Load the model instance
         obj = model_class.find_by_key(key)
 
-        # Track if this record needed processing
-        records_updated_before = @records_updated
-        would_update_before    = @stats[:records_would_update] || 0
+        # Every record that gets processed is considered as needing update
+        # The idempotent operations in process_record will handle whether changes are actually made
+        @records_needing_update += 1
 
         # Call the subclass implementation
         process_record(obj)
 
-        # Check if record was processed (either updated or would be updated in dry-run)
-        records_actually_updated = @records_updated > records_updated_before
-        records_would_be_updated = (@stats[:records_would_update] || 0) > would_update_before
-
-        if records_actually_updated || records_would_be_updated
-          @records_needing_update      += 1
-          # Reset the would-update counter after using it
-          @stats[:records_would_update] = would_update_before if records_would_be_updated
-        end
     rescue StandardError => ex
         @error_count += 1
         error("Error processing #{key}: #{ex.message}")
-        debug(%(Stack trace: #{ex.backtrace.first(5).join("\n")}))
-
-        binding.pry if interactive # rubocop:disable Lint/Debugger
-
+        debug("Stack trace: #{ex.backtrace.first(3).join('; ')}")
         track_stat(:errors)
     end
 
@@ -174,7 +158,7 @@ def print_migration_summary
           info('')
           info('Additional statistics:')
           @stats.each do |key, value|
-            next if [:errors, :records_updated, :records_would_update].include?(key)
+            next if [:errors, :records_updated].include?(key)
 
             info("  #{key}: #{value}")
           end
@@ -197,24 +181,5 @@ def track_stat(key, increment = 1)
       super
       @records_updated += increment if key == :records_updated
     end
-
-    # Helper method for migrations to indicate a record would be updated in dry-run
-    def would_update_record
-      track_stat(:records_would_update) if dry_run?
-      track_stat(:records_updated) if actual_run?
-    end
-
-    # Helper method to get record data from Redis
-    # Useful when you need raw hash access
-    def get_record_data(key)
-      @redis_client.hgetall(key)
-    end
-
-    # Helper to update multiple fields atomically
-    def update_record_fields(key, fields)
-      return if fields.empty?
-
-      @redis_client.hmset(key, *fields.to_a.flatten)
-    end
   end
 end
---FILE---
@@ -33,18 +33,15 @@ def prepare
     def process_record(obj)
       return track_stat(:skipped_empty_custid) if obj.custid.to_s.empty?
 
-      would_update_record
-
       for_realsies_this_time? do
         obj.objid = obj.objid || SecureRandom.uuid_v7_from(obj.created)
         obj.extid = obj.extid || OT::Utils.secure_shorten_id(Digest::SHA256.hexdigest(obj.objid))
-        obj.user_type = 'authenticated'
+        obj.user_type = obj.user_type || 'authenticated'
 
         obj.save
         track_stat(:customers_updated)
       end
     end
-
   end
 end
 
---FILE---
@@ -26,7 +26,7 @@ module Onetime
   #   end
   class ModelMigration < BaseMigration
     attr_reader :model_class, :batch_size, :total_records, :total_scanned,
-      :records_needing_update, :records_updated, :error_count
+      :records_needing_update, :records_updated, :error_count, :interactive
 
     def initialize
       super
@@ -52,6 +52,10 @@ def process_record(obj)
     def migrate # rubocop:disable Naming/PredicateMethod
       validate_model_class!
 
+      # Set `@interactive = true` in the implementing migration class
+      # for an interactive debug session on a per-record basis.
+      require 'pry-byebug' if interactive
+
       run_mode_banner
 
       info("[#{self.class.name.split('::').last}] Starting #{model_class.name} migration")
@@ -140,10 +144,12 @@ def process_single_record(key)
         process_record(obj)
 
     rescue StandardError => ex
-        @error_count += 1
-        error("Error processing #{key}: #{ex.message}")
-        debug("Stack trace: #{ex.backtrace.first(3).join('; ')}")
-        track_stat(:errors)
+      @error_count += 1
+      error("Error processing #{key}: #{ex.message}")
+      debug("Stack trace: #{ex.backtrace.first(3).join('; ')}")
+      track_stat(:errors)
+
+      binding.pry if interactive # rubocop:disable Lint/Debugger
     end
 
     def print_migration_summary
---FILE---
@@ -27,11 +27,13 @@ def prepare
       @model_class = V2::Customer
       @batch_size = 1000
 
-      @interactive = true
+      # @interactive = true
     end
 
     def process_record(obj)
       return track_stat(:skipped_empty_custid) if obj.custid.to_s.empty?
+      return track_stat(:skipped_anonymous) if obj.anonymous?
+      return track_stat(:skipped_empty_email) if obj.email.to_s.empty?
 
       for_realsies_this_time? do
         obj.objid = obj.objid || SecureRandom.uuid_v7_from(obj.created)
@@ -42,6 +44,7 @@ def process_record(obj)
         track_stat(:customers_updated)
       end
     end
+
   end
 end
 
---FILE---
@@ -133,15 +133,15 @@ def scan_and_process_records
     end
 
     def process_single_record(key)
-        # Load the model instance
-        obj = model_class.find_by_key(key)
+      # Load the model instance
+      obj = model_class.find_by_key(key)
 
-        # Every record that gets processed is considered as needing update
-        # The idempotent operations in process_record will handle whether changes are actually made
-        @records_needing_update += 1
+      # Every record that gets processed is considered as needing update
+      # The idempotent operations in process_record will handle whether changes are actually made
+      @records_needing_update += 1
 
-        # Call the subclass implementation
-        process_record(obj)
+      # Call the subclass implementation
+      process_record(obj)
 
     rescue StandardError => ex
       @error_count += 1
---FILE---
@@ -34,14 +34,15 @@ def process_record(obj)
       return track_stat(:skipped_empty_custid) if obj.custid.to_s.empty?
       return track_stat(:skipped_anonymous) if obj.anonymous?
       return track_stat(:skipped_empty_email) if obj.email.to_s.empty?
+      return track_stat(:skipped_empty_created) if obj.created.to_s.empty?
 
       for_realsies_this_time? do
         obj.objid = obj.objid || SecureRandom.uuid_v7_from(obj.created)
         obj.extid = obj.extid || OT::Utils.secure_shorten_id(Digest::SHA256.hexdigest(obj.objid))
         obj.user_type = obj.user_type || 'authenticated'
 
         obj.save
-        track_stat(:customers_updated)
+        track_stat(:records_updated)
       end
     end
 
---FILE---
@@ -366,6 +366,10 @@ def destroy_requested!
       save
     end
 
+    def user_deleted_self?
+      role?('user_deleted_self')
+    end
+
     def destroy_requested
       # NOTE: we don't use cust.destroy! here since we want to keep the
       # customer record around for a grace period to take care of any
---FILE---
@@ -37,6 +37,9 @@
     "test:redis:stop": "${REDIS_CLI:-valkey-cli} -p 2121 shutdown",
     "test:redis:status": "${REDIS_CLI:-valkey-cli} -p 2121 ping",
     "redis": "${REDIS_CLI:-valkey-cli}",
+    "redis:start": "${REDIS_SERVER:-valkey-server} --save \"\" --appendonly no --daemonize yes",
+    "redis:start:fg": "${REDIS_SERVER:-valkey-server} --save \"\" --appendonly no",
+    "redis:stop": "${REDIS_CLI:-valkey-cli} shutdown",
     "redis:status": "${REDIS_CLI:-valkey-cli} ping",
     "rubocop": "bundle exec rubocop --config .rubocop.yml --fail-level warning",
     "rubocop:version": "bundle exec rubocop --config .rubocop.yml --verbose_version",
---FILE---
@@ -1,85 +0,0 @@
-#!/usr/bin/env ruby
-# migrate/example_secret_stats_migration.rb
-#
-# Secret Statistics Migration Example
-#
-# Purpose: Demonstrates ModelMigration usage by adding view_count field to secrets
-# This is an example migration showing how to use the ModelMigration base class
-#
-# Usage:
-#   ruby -I./lib migrate/example_secret_stats_migration.rb --dry-run  # Preview changes
-#   ruby -I./lib migrate/example_secret_stats_migration.rb --run      # Execute migration
-#
-#   bin/ots migrate example_secret_stats_migration.rb
-
-require 'onetime/model_migration'
-
-module Onetime
-  class Migration < ModelMigration
-    def prepare
-      @model_class = V2::Secret
-      @batch_size = 2000  # Secrets might be more numerous than customers
-    end
-
-    def process_record(obj)
-      # Skip expired or burned secrets
-      if obj.state == 'burned'
-        track_stat(:skipped_burned)
-        return
-      end
-
-      # Check if migration is needed for this record
-      needs_view_count = obj.view_count.to_s.empty?
-      needs_last_viewed = obj.last_viewed.to_s.empty? && obj.viewed?
-
-      return unless needs_view_count || needs_last_viewed
-
-      # Log what we're updating
-      updates = []
-      updates << "view_count=0" if needs_view_count
-      updates << "last_viewed" if needs_last_viewed
-
-      debug("Updating secret #{obj.key}: #{updates.join(', ')}")
-
-      # Apply updates if in actual run mode
-      for_realsies_this_time? do
-        if needs_view_count
-          obj.view_count = 0
-          track_stat(:view_count_initialized)
-        end
-
-        if needs_last_viewed && obj.viewed?
-          # Set to updated time if we don't have better data
-          obj.last_viewed = obj.updated || obj.created
-          track_stat(:last_viewed_set)
-        end
-
-        obj.save
-        track_stat(:records_updated)
-      end
-    end
-
-    def migration_needed?
-      # Check a sample of records to see if migration is needed
-      sample_size = 10
-      sample_keys = @redis_client.scan(0, match: @scan_pattern, count: sample_size)[1]
-
-      sample_keys.each do |key|
-        record_data = get_record_data(key)
-        if record_data['view_count'].to_s.empty?
-          info("Found records missing view_count field")
-          return true
-        end
-      end
-
-      info("Sample check shows all records have required fields")
-      false
-    end
-  end
-end
-
-# If this script is run directly
-if __FILE__ == $0
-  OT.boot! :cli
-  exit(Onetime::Migration.run(run: ARGV.include?('--run')) ? 0 : 1)
-end
---FILE---
@@ -23,6 +23,7 @@ class Migration < BaseMigration
     using Onetime::UUIDv7Refinements
 
     def prepare
+      raise "Use the cleaner, meaner 1512_customer_objid.rb migration. This is for reference only."
       info("[1512_customer_objid] Preparing customer objid and user_type migration")
 
       # Get total customer count using Familia::SortedSet

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** medium

**Notes (brief reason):** The extensive changes to configuration, services, templates, directory structure, and tests match the large-scale architecture and RSFC refactor described in the PR text.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** medium

**Notes (brief reason):** File types and touched areas (Ruby services, TS, configs, templates, docs, tests) reflect the configuration pipeline and RSFC integration work outlined in the narrative.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both perspectives see the PR body as a high-level but accurate summary of a large architecture refactor whose scope and components match the code changes.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
