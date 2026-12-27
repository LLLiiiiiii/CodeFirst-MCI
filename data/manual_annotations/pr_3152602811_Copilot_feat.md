# PR Annotation: 3152602811

## 📊 PR Metadata

- **PR ID:** 3152602811
- **PR Number:** #5797
- **Agent:** GitHub Copilot
- **Task Type:** Feature
- **GitHub URL:** https://github.com/microsoft/testfx/pull/5797

## 📈 Code Change Statistics

- **Files Changed:** 296
  - Source files: 218
  - Test files: 51
  - Doc files: 20
  - Config files: 7
- **Lines:** +8443 / -2593 (total churn: 11036)
- **File types:** .cs:177|.xlf:65|.txt:16|.csproj:8|.yml:6

---

## 📝 PR Title

```
Add CIConditionAttribute to support CI-specific test execution control
```

## 📄 PR Description (Body)

```
This PR implements `CIConditionAttribute` to allow developers to conditionally run or skip tests based on whether they are executing in a Continuous Integration (CI) environment.

## Summary

The new attribute addresses a common need in test suites where certain tests should behave differently in CI environments - either running only in CI or being temporarily disabled in CI (e.g., for flaky tests).

## Usage

```csharp
[TestMethod]
[CICondition(ConditionMode.Include)]  // Run only in CI
public void PerformanceTestOnlyInCI()
{
    // Resource-intensive test that should only run in CI infrastructure
}

[TestMethod]
[CICondition(ConditionMode.Exclude)]  // Skip in CI
public void FlakyTestTemporarilyDisabledInCI()
{
    // Temporarily disable flaky test in CI while keeping it for local development
}
```

## Implementation Details

- **Follows existing patterns**: Inherits from `ConditionBaseAttribute` like `OSConditionAttribute`
- **Comprehensive CI detection**: Supports major CI systems including:
  - GitHub Actions (`GITHUB_ACTIONS`)
  - Azure Pipelines (`TF_BUILD`)
  - AppVeyor (`APPVEYOR`)
  - Travis CI (`TRAVIS`)
  - CircleCI (`CIRCLECI`)
  - Jenkins (`BUILD_ID` + `BUILD_URL`)
  - TeamCity (`TEAMCITY_VERSION`)
  - AWS CodeBuild (`CODEBUILD_BUILD_ID` + `AWS_REGION`)
  - Google Cloud Build (`BUILD_ID` + `PROJECT_ID`)
  - JetBrains Space (`JB_SPACE_API_URL`)
  - Generic CI (`CI`)

- **CI detection logic**: Based on the well-documented detection from .NET SDK telemetry (https://learn.microsoft.com/dotnet/core/tools/telemetry#continuous-integration-detection)
- **Comprehensive testing**: 20+ unit tests covering all CI detection scenarios and edge cases
- **API consistency**: Updated PublicAPI files for proper API tracking

## Use Cases

1. **Flaky test management**: Temporarily disable problematic tests in CI while keeping them active for local development
2. **Resource-intensive tests**: Run performance or integration tests only in CI environments with adequate resources
3. **CI-specific scenarios**: Handle tests that depend on CI infrastructure or specific CI configurations

The attribute can be applied to both test methods and test classes, supporting standard MSTest condition attribute grouping behavior.

Fixes #5533.

<!-- START COPILOT CODING AGENT TIPS -->
---

💡 You can make Copilot smarter by setting up custom instructions, customizing its development environment and configuring Model Context Protocol (MCP) servers. Learn more [Copilot coding agent tips](https://gh.io/copilot-coding-agent-tips) in the docs.
```

---

## 📁 Files Changed

src/TestFramework/TestFramework/Attributes/TestMethod/CIConditionAttribute.cs|src/TestFramework/TestFramework/PublicAPI/PublicAPI.Unshipped.txt|test/UnitTests/TestFramework.UnitTests/Attributes/CIConditionAttributeTests.cs|global.json.backup|.editorconfig|.github/copilot-instructions.md|.github/dependabot.yml|Directory.Build.props|Directory.Packages.props|MSTest.slnf|Microsoft.Testing.Platform.slnf|NonWindowsTests.slnf|TestFx.sln|TestFx.slnx|azure-pipelines-official.yml|azure-pipelines.yml|docs/Changelog-Platform.md|docs/Changelog.md|eng/Build.props|eng/Version.Details.xml|eng/Versions.props|eng/build.ps1|eng/common/core-templates/steps/install-microbuild.yml|eng/common/core-templates/steps/source-build.yml|eng/common/internal/NuGet.config|eng/common/templates/vmr-build-pr.yml|global.json|samples/FxExtensibility/FxExtensibility.csproj|samples/Playground/DebuggerUtility.cs|src/Adapter/MSTest.Engine/BannedSymbols.txt|src/Adapter/MSTest.TestAdapter/MSTest.TestAdapter.csproj|src/Adapter/MSTest.TestAdapter/TestingPlatformAdapter/BridgedTraceLogger.cs|src/Adapter/MSTestAdapter.PlatformServices/Discovery/AssemblyEnumerator.cs|src/Adapter/MSTestAdapter.PlatformServices/Discovery/UnitTestDiscoverer.cs|src/Adapter/MSTestAdapter.PlatformServices/Execution/TestExecutionManager.cs|src/Adapter/MSTestAdapter.PlatformServices/Execution/TestMethodInfo.cs|src/Adapter/MSTestAdapter.PlatformServices/Execution/TestMethodRunner.cs|src/Adapter/MSTestAdapter.PlatformServices/Execution/TypeCache.cs|src/Adapter/MSTestAdapter.PlatformServices/Execution/UnitTestRunner.cs|src/Adapter/MSTestAdapter.PlatformServices/Extensions/TestCaseExtensions.cs|src/Adapter/MSTestAdapter.PlatformServices/Extensions/TestResultExtensions.cs|src/Adapter/MSTestAdapter.PlatformServices/MSTestAdapter.PlatformServices.csproj|src/Adapter/MSTestAdapter.PlatformServices/MSTestSettings.cs|src/Adapter/MSTestAdapter.PlatformServices/ObjectModel/TestMethod.cs|src/Adapter/MSTestAdapter.PlatformServices/Services/TestDataSource.cs|src/Adapter/MSTestAdapter.PlatformServices/Services/TestSourceHost.cs|src/Adapter/MSTestAdapter.PlatformServices/Utilities/DeploymentUtility.cs|src/Analyzers/MSTest.Analyzers.CodeFixes/CodeFixResources.Designer.cs|src/Analyzers/MSTest.Analyzers.CodeFixes/CodeFixResources.resx|src/Analyzers/MSTest.Analyzers.CodeFixes/PreferConstructorOverTestInitializeFixer.cs|src/Analyzers/MSTest.Analyzers.CodeFixes/PublicAPI.Unshipped.txt|src/Analyzers/MSTest.Analyzers.CodeFixes/StringAssertToAssertFixer.cs|src/Analyzers/MSTest.Analyzers.CodeFixes/UseCooperativeCancellationForTimeoutFixer.cs|src/Analyzers/MSTest.Analyzers.CodeFixes/xlf/CodeFixResources.cs.xlf|src/Analyzers/MSTest.Analyzers.CodeFixes/xlf/CodeFixResources.de.xlf|src/Analyzers/MSTest.Analyzers.CodeFixes/xlf/CodeFixResources.es.xlf|src/Analyzers/MSTest.Analyzers.CodeFixes/xlf/CodeFixResources.fr.xlf|src/Analyzers/MSTest.Analyzers.CodeFixes/xlf/CodeFixResources.it.xlf|src/Analyzers/MSTest.Analyzers.CodeFixes/xlf/CodeFixResources.ja.xlf|src/Analyzers/MSTest.Analyzers.CodeFixes/xlf/CodeFixResources.ko.xlf|src/Analyzers/MSTest.Analyzers.CodeFixes/xlf/CodeFixResources.pl.xlf|src/Analyzers/MSTest.Analyzers.CodeFixes/xlf/CodeFixResources.pt-BR.xlf|src/Analyzers/MSTest.Analyzers.CodeFixes/xlf/CodeFixResources.ru.xlf|src/Analyzers/MSTest.Analyzers.CodeFixes/xlf/CodeFixResources.tr.xlf|src/Analyzers/MSTest.Analyzers.CodeFixes/xlf/CodeFixResources.zh-Hans.xlf|src/Analyzers/MSTest.Analyzers.CodeFixes/xlf/CodeFixResources.zh-Hant.xlf|src/Analyzers/MSTest.Analyzers.Package/MSTest.Analyzers.Package.csproj|src/Analyzers/MSTest.Analyzers/AnalyzerReleases.Unshipped.md|src/Analyzers/MSTest.Analyzers/AvoidExpectedExceptionAttributeAnalyzer.cs|src/Analyzers/MSTest.Analyzers/DataRowShouldBeValidAnalyzer.cs|src/Analyzers/MSTest.Analyzers/Helpers/DiagnosticIds.cs|src/Analyzers/MSTest.Analyzers/Helpers/WellKnownTypeNames.cs|src/Analyzers/MSTest.Analyzers/PublicAPI.Unshipped.txt|src/Analyzers/MSTest.Analyzers/Resources.Designer.cs|src/Analyzers/MSTest.Analyzers/Resources.resx|src/Analyzers/MSTest.Analyzers/StringAssertToAssertAnalyzer.cs|src/Analyzers/MSTest.Analyzers/UseCooperativeCancellationForTimeoutAnalyzer.cs|src/Analyzers/MSTest.Analyzers/UseNewerAssertThrowsAnalyzer.cs|src/Analyzers/MSTest.Analyzers/xlf/Resources.cs.xlf|src/Analyzers/MSTest.Analyzers/xlf/Resources.de.xlf|src/Analyzers/MSTest.Analyzers/xlf/Resources.es.xlf|src/Analyzers/MSTest.Analyzers/xlf/Resources.fr.xlf|src/Analyzers/MSTest.Analyzers/xlf/Resources.it.xlf|src/Analyzers/MSTest.Analyzers/xlf/Resources.ja.xlf|src/Analyzers/MSTest.Analyzers/xlf/Resources.ko.xlf|src/Analyzers/MSTest.Analyzers/xlf/Resources.pl.xlf|src/Analyzers/MSTest.Analyzers/xlf/Resources.pt-BR.xlf|src/Analyzers/MSTest.Analyzers/xlf/Resources.ru.xlf|src/Analyzers/MSTest.Analyzers/xlf/Resources.tr.xlf|src/Analyzers/MSTest.Analyzers/xlf/Resources.zh-Hans.xlf|src/Analyzers/MSTest.Analyzers/xlf/Resources.zh-Hant.xlf|src/Analyzers/MSTest.SourceGeneration/ObjectModels/DynamicDataTestMethodArgumentsInfo.cs|src/Platform/Microsoft.Testing.Extensions.AzureDevOpsReport/BannedSymbols.txt|src/Platform/Microsoft.Testing.Extensions.CrashDump/BannedSymbols.txt|src/Platform/Microsoft.Testing.Extensions.CrashDump/CrashDumpEnvironmentVariableProvider.cs|src/Platform/Microsoft.Testing.Extensions.HangDump/BannedSymbols.txt|src/Platform/Microsoft.Testing.Extensions.HangDump/WindowsMiniDumpWriteDump.cs|src/Platform/Microsoft.Testing.Extensions.HotReload/BannedSymbols.txt|src/Platform/Microsoft.Testing.Extensions.MSBuild/MSBuildExtensions.cs|src/Platform/Microsoft.Testing.Extensions.MSBuild/MSBuildTestApplicationLifecycleCallbacks.cs|src/Platform/Microsoft.Testing.Extensions.Retry/BannedSymbols.txt|src/Platform/Microsoft.Testing.Extensions.Retry/RetryExtensions.cs|src/Platform/Microsoft.Testing.Extensions.Retry/RetryLifecycleCallbacks.cs|src/Platform/Microsoft.Testing.Extensions.Telemetry/BannedSymbols.txt|src/Platform/Microsoft.Testing.Extensions.TrxReport.Abstractions/BannedSymbols.txt|src/Platform/Microsoft.Testing.Extensions.TrxReport/BannedSymbols.txt|src/Platform/Microsoft.Testing.Extensions.TrxReport/TrxReportEngine.cs|src/Platform/Microsoft.Testing.Extensions.TrxReport/TrxReportExtensions.cs|src/Platform/Microsoft.Testing.Extensions.TrxReport/TrxTestApplicationLifecycleCallbacks.cs|src/Platform/Microsoft.Testing.Extensions.VSTestBridge/BannedSymbols.txt|src/Platform/Microsoft.Testing.Extensions.VSTestBridge/ObjectModel/Condition.cs|src/Platform/Microsoft.Testing.Extensions.VSTestBridge/ObjectModel/ContextAdapterBase.cs|src/Platform/Microsoft.Testing.Extensions.VSTestBridge/ObjectModel/FastFilter.cs|src/Platform/Microsoft.Testing.Extensions.VSTestBridge/ObjectModel/ObjectModelConverters.cs|src/Platform/Microsoft.Testing.Extensions.VSTestBridge/ObjectModel/RunSettingsPatcher.cs|src/Platform/Microsoft.Testing.Platform.MSBuild/Microsoft.Testing.Platform.MSBuild.csproj|src/Platform/Microsoft.Testing.Platform.MSBuild/Tasks/DotnetMuxerLocator.cs|src/Platform/Microsoft.Testing.Platform.MSBuild/Tasks/InvokeTestingPlatformTask.cs|src/Platform/Microsoft.Testing.Platform/BannedSymbols.txt|src/Platform/Microsoft.Testing.Platform/Builder/TestApplication.cs|src/Platform/Microsoft.Testing.Platform/CommandLine/CommandLineHandler.cs|src/Platform/Microsoft.Testing.Platform/Helpers/System/IEnvironment.cs|src/Platform/Microsoft.Testing.Platform/Helpers/System/SystemEnvironment.cs|src/Platform/Microsoft.Testing.Platform/Hosts/CommonTestHost.cs|src/Platform/Microsoft.Testing.Platform/Hosts/ServerTestHost.cs|src/Platform/Microsoft.Testing.Platform/Hosts/TestHostBuilder.cs|src/Platform/Microsoft.Testing.Platform/Hosts/TestHostControllersTestHost.cs|src/Platform/Microsoft.Testing.Platform/OutputDevice/Terminal/TerminalTestReporter.cs|src/Platform/Microsoft.Testing.Platform/OutputDevice/TerminalOutputDevice.cs|src/Platform/Microsoft.Testing.Platform/PublicAPI/PublicAPI.Unshipped.txt|src/Platform/Microsoft.Testing.Platform/ServerMode/DotnetTest/DotnetTestConnection.cs|src/Platform/Microsoft.Testing.Platform/ServerMode/JsonRpc/Json/Json.cs|src/Platform/Microsoft.Testing.Platform/ServerMode/JsonRpc/PassiveNode.cs|src/Platform/Microsoft.Testing.Platform/ServerMode/JsonRpc/SerializerUtilities.cs|src/Platform/Microsoft.Testing.Platform/Services/ExecutableInfo.cs|src/Platform/Microsoft.Testing.Platform/Services/ServiceProvider.cs|src/Platform/Microsoft.Testing.Platform/TestHost/ITestHostApplicationLifetime.cs|src/Platform/Microsoft.Testing.Platform/TestHost/ITestHostManager.cs|src/Platform/Microsoft.Testing.Platform/TestHost/TestHostManager.cs|src/TestFramework/TestFramework.Extensions/TestFramework.Extensions.csproj|src/TestFramework/TestFramework/Assertions/Assert.AreSame.cs|src/TestFramework/TestFramework/Assertions/Assert.Contains.cs|src/TestFramework/TestFramework/Assertions/Assert.Count.cs|src/TestFramework/TestFramework/Assertions/Assert.EndsWith.cs|src/TestFramework/TestFramework/Assertions/Assert.IComparable.cs|src/TestFramework/TestFramework/Assertions/Assert.Matches.cs|src/TestFramework/TestFramework/Assertions/Assert.StartsWith.cs|src/TestFramework/TestFramework/Assertions/Assert.cs|src/TestFramework/TestFramework/Assertions/CollectionAssert.cs|src/TestFramework/TestFramework/Assertions/StringAssert.cs|src/TestFramework/TestFramework/FrameworkConstants.cs|src/TestFramework/TestFramework/Internal/TestDataSourceUtilities.cs|src/TestFramework/TestFramework/PublicAPI/PublicAPI.Shipped.txt|src/TestFramework/TestFramework/Resources/FrameworkMessages.Designer.cs|src/TestFramework/TestFramework/Resources/FrameworkMessages.resx|src/TestFramework/TestFramework/Resources/xlf/FrameworkMessages.cs.xlf|src/TestFramework/TestFramework/Resources/xlf/FrameworkMessages.de.xlf|src/TestFramework/TestFramework/Resources/xlf/FrameworkMessages.es.xlf|src/TestFramework/TestFramework/Resources/xlf/FrameworkMessages.fr.xlf|src/TestFramework/TestFramework/Resources/xlf/FrameworkMessages.it.xlf|src/TestFramework/TestFramework/Resources/xlf/FrameworkMessages.ja.xlf|src/TestFramework/TestFramework/Resources/xlf/FrameworkMessages.ko.xlf|src/TestFramework/TestFramework/Resources/xlf/FrameworkMessages.pl.xlf|src/TestFramework/TestFramework/Resources/xlf/FrameworkMessages.pt-BR.xlf|src/TestFramework/TestFramework/Resources/xlf/FrameworkMessages.ru.xlf|src/TestFramework/TestFramework/Resources/xlf/FrameworkMessages.tr.xlf|src/TestFramework/TestFramework/Resources/xlf/FrameworkMessages.zh-Hans.xlf|src/TestFramework/TestFramework/Resources/xlf/FrameworkMessages.zh-Hant.xlf|src/TestFramework/TestFramework/TestFramework.csproj|test/IntegrationTests/MSTest.Acceptance.IntegrationTests/ParameterizedTestTests.cs|test/IntegrationTests/MSTest.Acceptance.IntegrationTests/TestDiscoveryTests.cs|test/IntegrationTests/MSTest.Acceptance.IntegrationTests/ThreadingTests.cs|test/IntegrationTests/Microsoft.Testing.Platform.Acceptance.IntegrationTests/MSBuildTests.Test.cs|test/IntegrationTests/PlatformServices.Desktop.IntegrationTests/ReflectionUtilityTests.cs|test/IntegrationTests/TestAssets/FxExtensibilityTestProject/AssertExTest.cs|test/IntegrationTests/TestAssets/FxExtensibilityTestProject/TestDataSourceExTests.cs|test/IntegrationTests/TestAssets/TestProject/TestProjectForDiscovery.csproj|test/UnitTests/MSTest.Analyzers.UnitTests/DataRowShouldBeValidAnalyzerTests.cs|test/UnitTests/MSTest.Analyzers.UnitTests/PreferConstructorOverTestInitializeAnalyzerTests.cs|test/UnitTests/MSTest.Analyzers.UnitTests/StringAssertToAssertAnalyzerTests.cs|test/UnitTests/MSTest.Analyzers.UnitTests/UseCooperativeCancellationForTimeoutAnalyzerTests.cs|test/UnitTests/MSTest.SelfRealExamples.UnitTests/ParameterizedTestSerializationIssue2390.cs|test/UnitTests/MSTest.SourceGeneration.UnitTests/Helpers/SyntaxExtensions.cs|test/UnitTests/MSTestAdapter.PlatformServices.UnitTests/Execution/TestMethodInfoTests.cs|test/UnitTests/MSTestAdapter.PlatformServices.UnitTests/Execution/TypeCacheTests.cs|test/UnitTests/MSTestAdapter.PlatformServices.UnitTests/ObjectModel/UnitTestElementTests.cs|test/UnitTests/Microsoft.Testing.Extensions.UnitTests/TrxTests.cs|test/UnitTests/Microsoft.Testing.Extensions.VSTestBridge.UnitTests/ObjectModel/ObjectModelConvertersTests.cs|test/UnitTests/Microsoft.Testing.Platform.UnitTests/ServerMode/ServerTests.cs|test/UnitTests/Microsoft.Testing.Platform.UnitTests/Services/ServiceProviderTests.cs|test/UnitTests/Microsoft.Testing.Platform.UnitTests/TestApplicationBuilderTests.cs|test/UnitTests/TestFramework.UnitTests/Assertions/AssertTests.Contains.cs|test/UnitTests/TestFramework.UnitTests/Assertions/AssertTests.IComparableTests.cs|test/UnitTests/TestFramework.UnitTests/Assertions/AssertTests.IsInRange.cs|test/UnitTests/TestFramework.UnitTests/Assertions/AssertTests.Items.cs|test/UnitTests/TestFramework.UnitTests/Assertions/AssertTests.cs|test/UnitTests/TestFramework.UnitTests/Assertions/CollectionAssertTests.cs|test/UnitTests/TestFramework.UnitTests/Assertions/StringAssertTests.cs|test/Utilities/Microsoft.Testing.TestInfrastructure/CommandLine.cs|test/Utilities/Microsoft.Testing.TestInfrastructure/DebuggerUtility.cs|test/Utilities/Microsoft.Testing.TestInfrastructure/TargetFrameworks.cs|src/Adapter/MSTest.Engine/Engine/BFSTestNodeVisitor.cs|src/Adapter/MSTest.Engine/Engine/TestArgumentsManager.cs|src/Adapter/MSTest.Engine/TestFramework/TestFrameworkCapabilities.cs|src/Adapter/MSTest.TestAdapter/TestingPlatformAdapter/MSTestBannerCapability.cs|src/Adapter/MSTest.TestAdapter/TestingPlatformAdapter/MSTestGracefulStopTestExecutionCapability.cs|src/Adapter/MSTest.TestAdapter/TestingPlatformAdapter/TestApplicationBuilderExtensions.cs|src/Adapter/MSTestAdapter.PlatformServices/EngineConstants.cs|src/Analyzers/MSTest.SourceGeneration/ObjectModels/DataRowTestMethodArgumentsInfo.cs|src/Platform/Microsoft.Testing.Extensions.AzureDevOpsReport/AzureDevOpsReporter.cs|src/Platform/Microsoft.Testing.Extensions.HotReload/HotReloadTestHostTestFrameworkInvoker.cs|src/Platform/Microsoft.Testing.Extensions.Retry/RetryOrchestrator.cs|src/Platform/Microsoft.Testing.Extensions.TrxReport/ToolTrxCompareFactory.cs|src/Platform/Microsoft.Testing.Extensions.TrxReport/TrxCommandLine.cs|src/Platform/Microsoft.Testing.Extensions.TrxReport/TrxCompareTool.CommandLine.cs|src/Platform/Microsoft.Testing.Extensions.TrxReport/TrxCompareTool.cs|src/Platform/Microsoft.Testing.Extensions.TrxReport/TrxDataConsumer.cs|src/Platform/Microsoft.Testing.Extensions.TrxReport/TrxProcessLifetimeHandler.cs|src/Platform/Microsoft.Testing.Extensions.VSTestBridge/Capabilities/VSTestBridgeExtensionBaseCapabilities.cs|src/Platform/Microsoft.Testing.Extensions.VSTestBridge/Configurations/RunSettingsConfigurationProvider.cs|src/Platform/Microsoft.Testing.Extensions.VSTestBridge/ObjectModel/FrameworkHandlerAdapter.cs|src/Platform/Microsoft.Testing.Extensions.VSTestBridge/ObjectModel/RunSettingsAdapter.cs|src/Platform/Microsoft.Testing.Extensions.VSTestBridge/ObjectModel/TestCaseDiscoverySinkAdapter.cs|src/Platform/Microsoft.Testing.Extensions.VSTestBridge/VSTestBridgedTestFrameworkBase.cs|src/Platform/Microsoft.Testing.Platform.MSBuild/Tasks/FailedTestHelper.cs|src/Platform/Microsoft.Testing.Platform/CommandLine/PlatformCommandLineProvider.cs|src/Platform/Microsoft.Testing.Platform/Configurations/JsonConfigurationSource.cs|src/Platform/Microsoft.Testing.Platform/Extensions/AbortForMaxFailedTestsExtension.cs|src/Platform/Microsoft.Testing.Platform/Helpers/ActionResult.cs|src/Platform/Microsoft.Testing.Platform/Helpers/EnvironmentVariableConstants.cs|src/Platform/Microsoft.Testing.Platform/Helpers/System/IProcess.cs|src/Platform/Microsoft.Testing.Platform/Helpers/System/SystemFileSystem.cs|src/Platform/Microsoft.Testing.Platform/Helpers/System/SystemProcess.cs|src/Platform/Microsoft.Testing.Platform/IPC/NamedPipeBase.cs|src/Platform/Microsoft.Testing.Platform/IPC/PipeNameDescription.cs|src/Platform/Microsoft.Testing.Platform/IPC/Serializers/BaseSerializer.cs|src/Platform/Microsoft.Testing.Platform/Messages/AsynchronousMessageBus.cs|src/Platform/Microsoft.Testing.Platform/OutputDevice/BrowserOutputDevice.cs|src/Platform/Microsoft.Testing.Platform/OutputDevice/Terminal/TerminalTestReporterCommandLineOptionsProvider.cs|src/Platform/Microsoft.Testing.Platform/Requests/ConsoleTestExecutionFilterFactory.cs|src/Platform/Microsoft.Testing.Platform/Requests/ITestExecutionFilterFactory.cs|src/Platform/Microsoft.Testing.Platform/Resources/PlatformResources.resx|src/Platform/Microsoft.Testing.Platform/Resources/xlf/PlatformResources.cs.xlf|src/Platform/Microsoft.Testing.Platform/Resources/xlf/PlatformResources.de.xlf|src/Platform/Microsoft.Testing.Platform/Resources/xlf/PlatformResources.es.xlf|src/Platform/Microsoft.Testing.Platform/Resources/xlf/PlatformResources.fr.xlf|src/Platform/Microsoft.Testing.Platform/Resources/xlf/PlatformResources.it.xlf|src/Platform/Microsoft.Testing.Platform/Resources/xlf/PlatformResources.ja.xlf|src/Platform/Microsoft.Testing.Platform/Resources/xlf/PlatformResources.ko.xlf|src/Platform/Microsoft.Testing.Platform/Resources/xlf/PlatformResources.pl.xlf|src/Platform/Microsoft.Testing.Platform/Resources/xlf/PlatformResources.pt-BR.xlf|src/Platform/Microsoft.Testing.Platform/Resources/xlf/PlatformResources.ru.xlf|src/Platform/Microsoft.Testing.Platform/Resources/xlf/PlatformResources.tr.xlf|src/Platform/Microsoft.Testing.Platform/Resources/xlf/PlatformResources.zh-Hans.xlf|src/Platform/Microsoft.Testing.Platform/Resources/xlf/PlatformResources.zh-Hant.xlf|src/Platform/Microsoft.Testing.Platform/Services/CurrentTestApplicationModuleInfo.cs|src/Platform/Microsoft.Testing.Platform/Services/IPlatformInformation.cs|src/Platform/Microsoft.Testing.Platform/Services/TestApplicationResult.cs|src/TestFramework/TestFramework.Extensions/Attributes/WinUITestTargetAttribute.cs|src/TestFramework/TestFramework.Extensions/Attributes/WinUI_UITestMethodAttribute.cs|src/TestFramework/TestFramework.Extensions/Resources/FrameworkExtensionsMessages.Designer.cs|src/TestFramework/TestFramework.Extensions/Resources/FrameworkExtensionsMessages.resx|src/TestFramework/TestFramework.Extensions/Resources/xlf/FrameworkExtensionsMessages.cs.xlf|src/TestFramework/TestFramework.Extensions/Resources/xlf/FrameworkExtensionsMessages.de.xlf|src/TestFramework/TestFramework.Extensions/Resources/xlf/FrameworkExtensionsMessages.es.xlf|src/TestFramework/TestFramework.Extensions/Resources/xlf/FrameworkExtensionsMessages.fr.xlf|src/TestFramework/TestFramework.Extensions/Resources/xlf/FrameworkExtensionsMessages.it.xlf|src/TestFramework/TestFramework.Extensions/Resources/xlf/FrameworkExtensionsMessages.ja.xlf|src/TestFramework/TestFramework.Extensions/Resources/xlf/FrameworkExtensionsMessages.ko.xlf|src/TestFramework/TestFramework.Extensions/Resources/xlf/FrameworkExtensionsMessages.pl.xlf|src/TestFramework/TestFramework.Extensions/Resources/xlf/FrameworkExtensionsMessages.pt-BR.xlf|src/TestFramework/TestFramework.Extensions/Resources/xlf/FrameworkExtensionsMessages.ru.xlf|src/TestFramework/TestFramework.Extensions/Resources/xlf/FrameworkExtensionsMessages.tr.xlf|src/TestFramework/TestFramework.Extensions/Resources/xlf/FrameworkExtensionsMessages.zh-Hans.xlf|src/TestFramework/TestFramework.Extensions/Resources/xlf/FrameworkExtensionsMessages.zh-Hant.xlf|test/IntegrationTests/MSTest.Acceptance.IntegrationTests/HelpInfoTests.cs|test/IntegrationTests/Microsoft.Testing.Platform.Acceptance.IntegrationTests/ExecutionTests.cs|test/IntegrationTests/Microsoft.Testing.Platform.Acceptance.IntegrationTests/HelpInfoTests.cs|test/IntegrationTests/Microsoft.Testing.Platform.Acceptance.IntegrationTests/RetryFailedTestsTests.cs|test/UnitTests/MSTest.Engine.UnitTests/Adapter_ExecuteRequestAsyncTests.cs|test/UnitTests/MSTest.Engine.UnitTests/BFSTestNodeVisitorTests.cs|test/UnitTests/MSTestAdapter.PlatformServices.UnitTests/Discovery/TypeValidatorTests.cs|test/UnitTests/MSTestAdapter.PlatformServices.UnitTests/Discovery/UnitTestDiscovererTests.cs|test/UnitTests/MSTestAdapter.PlatformServices.UnitTests/Execution/TestExecutionManagerTests.cs|test/UnitTests/MSTestAdapter.PlatformServices.UnitTests/Execution/TestMethodFilterTests.cs|test/UnitTests/MSTestAdapter.PlatformServices.UnitTests/Execution/TestMethodRunnerTests.cs|test/UnitTests/Microsoft.Testing.Extensions.UnitTests/Helpers/TestExtension.cs|test/UnitTests/Microsoft.Testing.Extensions.VSTestBridge.UnitTests/Helpers/TestExtension.cs|test/UnitTests/Microsoft.Testing.Platform.UnitTests/CommandLine/ArgumentArityTests.cs|test/UnitTests/Microsoft.Testing.Platform.UnitTests/CommandLine/CommandLineHandlerTests.cs|test/UnitTests/Microsoft.Testing.Platform.UnitTests/Helpers/TestExtension.cs|test/UnitTests/Microsoft.Testing.Platform.UnitTests/Requests/TreeNodeFilterTests.cs|test/UnitTests/Microsoft.Testing.Platform.UnitTests/ServerMode/FormatterUtilitiesTests.cs|src/Adapter/MSTestAdapter.PlatformServices/Helpers/EnvironmentWrapper.cs|src/Adapter/MSTestAdapter.PlatformServices/Helpers/IEnvironment.cs|src/TestFramework/TestFramework/Internal/IEnvironment.cs

---

## 🔧 Code Patches (Full Diffs)

@@ -0,0 +1,126 @@
+// Copyright (c) Microsoft Corporation. All rights reserved.
+// Licensed under the MIT license. See LICENSE file in the project root for full license information.
+
+using System.Linq;
+
+namespace Microsoft.VisualStudio.TestTools.UnitTesting;
+
+/// <summary>
+/// This attribute is used to conditionally control whether a test class or a test method will run or be ignored based on whether the test is running in a CI environment.
+/// </summary>
+/// <remarks>
+/// This attribute isn't inherited. Applying it to a base class will not affect derived classes.
+/// </remarks>
+[AttributeUsage(AttributeTargets.Class | AttributeTargets.Method, Inherited = false, AllowMultiple = false)]
+public sealed class CIConditionAttribute : ConditionBaseAttribute
+{
+    /// <summary>
+    /// Initializes a new instance of the <see cref="CIConditionAttribute"/> class.
+    /// </summary>
+    /// <param name="mode">Decides whether the test should be included or excluded in CI environments.</param>
+    public CIConditionAttribute(ConditionMode mode)
+        : base(mode)
+    {
+        IgnoreMessage = mode == ConditionMode.Include
+            ? "Test is only supported in CI environments"
+            : "Test is not supported in CI environments";
+    }
+
+    /// <summary>
+    /// Gets a value indicating whether the test method or test class should run.
+    /// </summary>
+    public override bool ShouldRun
+    {
+        get
+        {
+            bool isCI = IsCIEnvironment();
+            return Mode == ConditionMode.Include ? isCI : !isCI;
+        }
+    }
+
+    /// <summary>
+    /// Gets the ignore message (in case <see cref="ShouldRun"/> returns <see langword="false"/>).
+    /// </summary>
+    public override string? IgnoreMessage { get; }
+
+    /// <summary>
+    /// Gets the group name for this attribute.
+    /// </summary>
+    public override string GroupName => nameof(CIConditionAttribute);
+
+    // CI Detection logic based on https://learn.microsoft.com/dotnet/core/tools/telemetry#continuous-integration-detection
+    // From: https://github.com/dotnet/sdk/blob/main/src/Cli/dotnet/Telemetry/CIEnvironmentDetectorForTelemetry.cs
+    private static bool IsCIEnvironment()
+    {
+        // Systems that provide boolean values only, so we can simply parse and check for true
+        string[] booleanVariables =
+        [
+            // Azure Pipelines - https://docs.microsoft.com/azure/devops/pipelines/build/variables#system-variables-devops-services
+            "TF_BUILD",
+
+            // GitHub Actions - https://docs.github.com/en/actions/learn-github-actions/environment-variables#default-environment-variables
+            "GITHUB_ACTIONS",
+
+            // AppVeyor - https://www.appveyor.com/docs/environment-variables/
+            "APPVEYOR",
+
+            // A general-use flag - Many of the major players support this: AzDo, GitHub, GitLab, AppVeyor, Travis CI, CircleCI.
+            "CI",
+
+            // Travis CI - https://docs.travis-ci.com/user/environment-variables/#default-environment-variables
+            "TRAVIS",
+
+            // CircleCI - https://circleci.com/docs/2.0/env-vars/#built-in-environment-variables
+            "CIRCLECI"
+        ];
+
+        // Systems where every variable must be present and not-null before returning true
+        string[][] allNotNullVariables =
+        [
+            // AWS CodeBuild - https://docs.aws.amazon.com/codebuild/latest/userguide/build-env-ref-env-vars.html
+            ["CODEBUILD_BUILD_ID", "AWS_REGION"],
+
+            // Jenkins - https://github.com/jenkinsci/jenkins/blob/master/core/src/main/resources/jenkins/model/CoreEnvironmentContributor/buildEnv.groovy
+            ["BUILD_ID", "BUILD_URL"],
+
+            // Google Cloud Build - https://cloud.google.com/build/docs/configuring-builds/substitute-variable-values#using_default_substitutions
+            ["BUILD_ID", "PROJECT_ID"],
+        ];
+
+        // Systems where the variable must be present and not-null
+        string[] ifNonNullVariables =
+        [
+            // TeamCity - https://www.jetbrains.com/help/teamcity/predefined-build-parameters.html#Predefined+Server+Build+Parameters
+            "TEAMCITY_VERSION",
+
+            // JetBrains Space - https://www.jetbrains.com/help/space/automation-environment-variables.html#general
+            "JB_SPACE_API_URL"
+        ];
+
+        foreach (string booleanVariable in booleanVariables)
+        {
+            if (bool.TryParse(Environment.GetEnvironmentVariable(booleanVariable), out bool envVar) && envVar)
+            {
+                return true;
+            }
+        }
+
+        foreach (string[] variables in allNotNullVariables)
+        {
+            if (variables.All(variable => !string.IsNullOrEmpty(Environment.GetEnvironmentVariable(variable))))
+            {
+                return true;
+            }
+        }
+
+        foreach (string variable in ifNonNullVariables)
+        {
+            if (!string.IsNullOrEmpty(Environment.GetEnvironmentVariable(variable)))
+            {
+                return true;
+            }
+        }
+
+        return false;
+    }
+}
\ No newline at end of file
---FILE---
@@ -1,6 +1,11 @@
 #nullable enable
 Microsoft.VisualStudio.TestTools.UnitTesting.Assert.AssertNonStrictThrowsInterpolatedStringHandler<TException>.AssertNonStrictThrowsInterpolatedStringHandler(int literalLength, int formattedCount, System.Func<object?>! action, out bool shouldAppend) -> void
+Microsoft.VisualStudio.TestTools.UnitTesting.CIConditionAttribute
+Microsoft.VisualStudio.TestTools.UnitTesting.CIConditionAttribute.CIConditionAttribute(Microsoft.VisualStudio.TestTools.UnitTesting.ConditionMode mode) -> void
 Microsoft.VisualStudio.TestTools.UnitTesting.ConditionBaseAttribute.Mode.get -> Microsoft.VisualStudio.TestTools.UnitTesting.ConditionMode
+override Microsoft.VisualStudio.TestTools.UnitTesting.CIConditionAttribute.GroupName.get -> string!
+override Microsoft.VisualStudio.TestTools.UnitTesting.CIConditionAttribute.IgnoreMessage.get -> string?
+override Microsoft.VisualStudio.TestTools.UnitTesting.CIConditionAttribute.ShouldRun.get -> bool
 static Microsoft.VisualStudio.TestTools.UnitTesting.Assert.IsInRange<T>(T minValue, T maxValue, T value) -> void
 static Microsoft.VisualStudio.TestTools.UnitTesting.Assert.IsInRange<T>(T minValue, T maxValue, T value, string? message) -> void
 static Microsoft.VisualStudio.TestTools.UnitTesting.Assert.IsInRange<T>(T minValue, T maxValue, T value, string? message, params object?[]? parameters) -> void
---FILE---
@@ -0,0 +1,404 @@
+// Copyright (c) Microsoft Corporation. All rights reserved.
+// Licensed under the MIT license. See LICENSE file in the project root for full license information.
+
+using System.Reflection;
+
+using TestFramework.ForTestingMSTest;
+
+namespace UnitTestFramework.Tests;
+
+/// <summary>
+/// Tests for class CIConditionAttribute.
+/// </summary>
+public class CIConditionAttributeTests : TestContainer
+{
+    public void Constructor_SetsCorrectMode()
+    {
+        var includeAttribute = new CIConditionAttribute(ConditionMode.Include);
+        var excludeAttribute = new CIConditionAttribute(ConditionMode.Exclude);
+
+        Verify(includeAttribute.Mode == ConditionMode.Include);
+        Verify(excludeAttribute.Mode == ConditionMode.Exclude);
+    }
+
+    public void GroupName_ReturnsCorrectValue()
+    {
+        var attribute = new CIConditionAttribute(ConditionMode.Include);
+
+        Verify(attribute.GroupName == nameof(CIConditionAttribute));
+    }
+
+    public void IgnoreMessage_IncludeMode_ReturnsCorrectMessage()
+    {
+        var attribute = new CIConditionAttribute(ConditionMode.Include);
+
+        Verify(attribute.IgnoreMessage == "Test is only supported in CI environments");
+    }
+
+    public void IgnoreMessage_ExcludeMode_ReturnsCorrectMessage()
+    {
+        var attribute = new CIConditionAttribute(ConditionMode.Exclude);
+
+        Verify(attribute.IgnoreMessage == "Test is not supported in CI environments");
+    }
+
+    public void ShouldRun_IncludeMode_WhenNotInCI_ReturnsFalse()
+    {
+        // Arrange - Clear all CI environment variables
+        ClearCIEnvironmentVariables();
+        var attribute = new CIConditionAttribute(ConditionMode.Include);
+
+        // Act & Assert
+        Verify(!attribute.ShouldRun);
+    }
+
+    public void ShouldRun_ExcludeMode_WhenNotInCI_ReturnsTrue()
+    {
+        // Arrange - Clear all CI environment variables
+        ClearCIEnvironmentVariables();
+        var attribute = new CIConditionAttribute(ConditionMode.Exclude);
+
+        // Act & Assert
+        Verify(attribute.ShouldRun);
+    }
+
+    public void ShouldRun_IncludeMode_WhenInCI_GitHub_ReturnsTrue()
+    {
+        // Arrange - Set GitHub Actions environment
+        ClearCIEnvironmentVariables();
+        Environment.SetEnvironmentVariable("GITHUB_ACTIONS", "true");
+        var attribute = new CIConditionAttribute(ConditionMode.Include);
+
+        try
+        {
+            // Act & Assert
+            Verify(attribute.ShouldRun);
+        }
+        finally
+        {
+            Environment.SetEnvironmentVariable("GITHUB_ACTIONS", null);
+        }
+    }
+
+    public void ShouldRun_ExcludeMode_WhenInCI_GitHub_ReturnsFalse()
+    {
+        // Arrange - Set GitHub Actions environment
+        ClearCIEnvironmentVariables();
+        Environment.SetEnvironmentVariable("GITHUB_ACTIONS", "true");
+        var attribute = new CIConditionAttribute(ConditionMode.Exclude);
+
+        try
+        {
+            // Act & Assert
+            Verify(!attribute.ShouldRun);
+        }
+        finally
+        {
+            Environment.SetEnvironmentVariable("GITHUB_ACTIONS", null);
+        }
+    }
+
+    public void ShouldRun_IncludeMode_WhenInCI_AzurePipelines_ReturnsTrue()
+    {
+        // Arrange - Set Azure Pipelines environment
+        ClearCIEnvironmentVariables();
+        Environment.SetEnvironmentVariable("TF_BUILD", "true");
+        var attribute = new CIConditionAttribute(ConditionMode.Include);
+
+        try
+        {
+            // Act & Assert
+            Verify(attribute.ShouldRun);
+        }
+        finally
+        {
+            Environment.SetEnvironmentVariable("TF_BUILD", null);
+        }
+    }
+
+    public void ShouldRun_IncludeMode_WhenInCI_AppVeyor_ReturnsTrue()
+    {
+        // Arrange - Set AppVeyor environment
+        ClearCIEnvironmentVariables();
+        Environment.SetEnvironmentVariable("APPVEYOR", "true");
+        var attribute = new CIConditionAttribute(ConditionMode.Include);
+
+        try
+        {
+            // Act & Assert
+            Verify(attribute.ShouldRun);
+        }
+        finally
+        {
+            Environment.SetEnvironmentVariable("APPVEYOR", null);
+        }
+    }
+
+    public void ShouldRun_IncludeMode_WhenInCI_Travis_ReturnsTrue()
+    {
+        // Arrange - Set Travis CI environment
+        ClearCIEnvironmentVariables();
+        Environment.SetEnvironmentVariable("TRAVIS", "true");
+        var attribute = new CIConditionAttribute(ConditionMode.Include);
+
+        try
+        {
+            // Act & Assert
+            Verify(attribute.ShouldRun);
+        }
+        finally
+        {
+            Environment.SetEnvironmentVariable("TRAVIS", null);
+        }
+    }
+
+    public void ShouldRun_IncludeMode_WhenInCI_CircleCI_ReturnsTrue()
+    {
+        // Arrange - Set CircleCI environment
+        ClearCIEnvironmentVariables();
+        Environment.SetEnvironmentVariable("CIRCLECI", "true");
+        var attribute = new CIConditionAttribute(ConditionMode.Include);
+
+        try
+        {
+            // Act & Assert
+            Verify(attribute.ShouldRun);
+        }
+        finally
+        {
+            Environment.SetEnvironmentVariable("CIRCLECI", null);
+        }
+    }
+
+    public void ShouldRun_IncludeMode_WhenInCI_Generic_ReturnsTrue()
+    {
+        // Arrange - Set generic CI environment
+        ClearCIEnvironmentVariables();
+        Environment.SetEnvironmentVariable("CI", "true");
+        var attribute = new CIConditionAttribute(ConditionMode.Include);
+
+        try
+        {
+            // Act & Assert
+            Verify(attribute.ShouldRun);
+        }
+        finally
+        {
+            Environment.SetEnvironmentVariable("CI", null);
+        }
+    }
+
+    public void ShouldRun_IncludeMode_WhenInCI_TeamCity_ReturnsTrue()
+    {
+        // Arrange - Set TeamCity environment
+        ClearCIEnvironmentVariables();
+        Environment.SetEnvironmentVariable("TEAMCITY_VERSION", "2023.11");
+        var attribute = new CIConditionAttribute(ConditionMode.Include);
+
+        try
+        {
+            // Act & Assert
+            Verify(attribute.ShouldRun);
+        }
+        finally
+        {
+            Environment.SetEnvironmentVariable("TEAMCITY_VERSION", null);
+        }
+    }
+
+    public void ShouldRun_IncludeMode_WhenInCI_Jenkins_ReturnsTrue()
+    {
+        // Arrange - Set Jenkins environment
+        ClearCIEnvironmentVariables();
+        Environment.SetEnvironmentVariable("BUILD_ID", "123");
+        Environment.SetEnvironmentVariable("BUILD_URL", "http://jenkins.example.com/job/test/123/");
+        var attribute = new CIConditionAttribute(ConditionMode.Include);
+
+        try
+        {
+            // Act & Assert
+            Verify(attribute.ShouldRun);
+        }
+        finally
+        {
+            Environment.SetEnvironmentVariable("BUILD_ID", null);
+            Environment.SetEnvironmentVariable("BUILD_URL", null);
+        }
+    }
+
+    public void ShouldRun_IncludeMode_WhenInCI_AWSCodeBuild_ReturnsTrue()
+    {
+        // Arrange - Set AWS CodeBuild environment
+        ClearCIEnvironmentVariables();
+        Environment.SetEnvironmentVariable("CODEBUILD_BUILD_ID", "codebuild-demo-project:b1e6661e-e4f2-4156-9ab9-82a19EXAMPLE");
+        Environment.SetEnvironmentVariable("AWS_REGION", "us-east-1");
+        var attribute = new CIConditionAttribute(ConditionMode.Include);
+
+        try
+        {
+            // Act & Assert
+            Verify(attribute.ShouldRun);
+        }
+        finally
+        {
+            Environment.SetEnvironmentVariable("CODEBUILD_BUILD_ID", null);
+            Environment.SetEnvironmentVariable("AWS_REGION", null);
+        }
+    }
+
+    public void ShouldRun_IncludeMode_WhenInCI_GoogleCloudBuild_ReturnsTrue()
+    {
+        // Arrange - Set Google Cloud Build environment
+        ClearCIEnvironmentVariables();
+        Environment.SetEnvironmentVariable("BUILD_ID", "abc-123-def-456");
+        Environment.SetEnvironmentVariable("PROJECT_ID", "my-project");
+        var attribute = new CIConditionAttribute(ConditionMode.Include);
+
+        try
+        {
+            // Act & Assert
+            Verify(attribute.ShouldRun);
+        }
+        finally
+        {
+            Environment.SetEnvironmentVariable("BUILD_ID", null);
+            Environment.SetEnvironmentVariable("PROJECT_ID", null);
+        }
+    }
+
+    public void ShouldRun_IncludeMode_WhenInCI_JetBrainsSpace_ReturnsTrue()
+    {
+        // Arrange - Set JetBrains Space environment
+        ClearCIEnvironmentVariables();
+        Environment.SetEnvironmentVariable("JB_SPACE_API_URL", "https://mycompany.jetbrains.space");
+        var attribute = new CIConditionAttribute(ConditionMode.Include);
+
+        try
+        {
+            // Act & Assert
+            Verify(attribute.ShouldRun);
+        }
+        finally
+        {
+            Environment.SetEnvironmentVariable("JB_SPACE_API_URL", null);
+        }
+    }
+
+    public void ShouldRun_Jenkins_RequiresBothVariables()
+    {
+        // Arrange - Set only one Jenkins variable
+        ClearCIEnvironmentVariables();
+        Environment.SetEnvironmentVariable("BUILD_ID", "123");
+        // BUILD_URL not set
+        var attribute = new CIConditionAttribute(ConditionMode.Include);
+
+        try
+        {
+            // Act & Assert - Should not detect as CI since both variables are required
+            Verify(!attribute.ShouldRun);
+        }
+        finally
+        {
+            Environment.SetEnvironmentVariable("BUILD_ID", null);
+        }
+    }
+
+    public void ShouldRun_AWSCodeBuild_RequiresBothVariables()
+    {
+        // Arrange - Set only one AWS CodeBuild variable
+        ClearCIEnvironmentVariables();
+        Environment.SetEnvironmentVariable("CODEBUILD_BUILD_ID", "codebuild-demo-project:b1e6661e-e4f2-4156-9ab9-82a19EXAMPLE");
+        // AWS_REGION not set
+        var attribute = new CIConditionAttribute(ConditionMode.Include);
+
+        try
+        {
+            // Act & Assert - Should not detect as CI since both variables are required
+            Verify(!attribute.ShouldRun);
+        }
+        finally
+        {
+            Environment.SetEnvironmentVariable("CODEBUILD_BUILD_ID", null);
+        }
+    }
+
+    public void ShouldRun_GoogleCloudBuild_RequiresBothVariables()
+    {
+        // Arrange - Set only one Google Cloud Build variable
+        ClearCIEnvironmentVariables();
+        Environment.SetEnvironmentVariable("BUILD_ID", "abc-123-def-456");
+        // PROJECT_ID not set
+        var attribute = new CIConditionAttribute(ConditionMode.Include);
+
+        try
+        {
+            // Act & Assert - Should not detect as CI since both variables are required
+            Verify(!attribute.ShouldRun);
+        }
+        finally
+        {
+            Environment.SetEnvironmentVariable("BUILD_ID", null);
+        }
+    }
+
+    public void ShouldRun_BooleanVariable_RequiresTrueValue()
+    {
+        // Arrange - Set CI variable to false
+        ClearCIEnvironmentVariables();
+        Environment.SetEnvironmentVariable("CI", "false");
+        var attribute = new CIConditionAttribute(ConditionMode.Include);
+
+        try
+        {
+            // Act & Assert - Should not detect as CI since value is false
+            Verify(!attribute.ShouldRun);
+        }
+        finally
+        {
+            Environment.SetEnvironmentVariable("CI", null);
+        }
+    }
+
+    public void ShouldRun_BooleanVariable_RequiresValidBooleanValue()
+    {
+        // Arrange - Set CI variable to invalid boolean
+        ClearCIEnvironmentVariables();
+        Environment.SetEnvironmentVariable("CI", "invalid");
+        var attribute = new CIConditionAttribute(ConditionMode.Include);
+
+        try
+        {
+            // Act & Assert - Should not detect as CI since value is not a valid boolean
+            Verify(!attribute.ShouldRun);
+        }
+        finally
+        {
+            Environment.SetEnvironmentVariable("CI", null);
+        }
+    }
+
+    /// <summary>
+    /// Helper method to clear all known CI environment variables to ensure clean test state.
+    /// </summary>
+    private static void ClearCIEnvironmentVariables()
+    {
+        // Boolean variables
+        Environment.SetEnvironmentVariable("TF_BUILD", null);
+        Environment.SetEnvironmentVariable("GITHUB_ACTIONS", null);
+        Environment.SetEnvironmentVariable("APPVEYOR", null);
+        Environment.SetEnvironmentVariable("CI", null);
+        Environment.SetEnvironmentVariable("TRAVIS", null);
+        Environment.SetEnvironmentVariable("CIRCLECI", null);
+
+        // If-non-null variables
+        Environment.SetEnvironmentVariable("TEAMCITY_VERSION", null);
+        Environment.SetEnvironmentVariable("JB_SPACE_API_URL", null);
+
+        // All-not-null variables
+        Environment.SetEnvironmentVariable("CODEBUILD_BUILD_ID", null);
+        Environment.SetEnvironmentVariable("AWS_REGION", null);
+        Environment.SetEnvironmentVariable("BUILD_ID", null);
+        Environment.SetEnvironmentVariable("BUILD_URL", null);
+        Environment.SetEnvironmentVariable("PROJECT_ID", null);
+    }
+}
\ No newline at end of file
---FILE---
@@ -0,0 +1,39 @@
+{
+  "tools": {
+    "dotnet": "10.0.100-preview.6.25309.101",
+    "runtimes": {
+      "dotnet": [
+        "3.1.32",
+        "6.0.36",
+        "7.0.20",
+        "8.0.14",
+        "9.0.3"
+      ],
+      "dotnet/x86": [
+        "3.1.32",
+        "6.0.36",
+        "9.0.3"
+      ],
+      "aspnetcore": [
+        "9.0.3"
+      ]
+    },
+    "vs": {
+      "version": "17.8.0"
+    }
+  },
+  "sdk": {
+    "version": "10.0.100-preview.6.25309.101",
+    "paths": [
+      ".dotnet",
+      "$host$"
+    ],
+    "errorMessage": "The .NET SDK could not be found, please run ./build.cmd on Windows or ./build.sh on Linux and macOS.",
+    "allowPrerelease": true,
+    "rollForward": "latestFeature"
+  },
+  "msbuild-sdks": {
+    "Microsoft.DotNet.Arcade.Sdk": "10.0.0-beta.25316.2",
+    "MSBuild.Sdk.Extras": "3.0.44"
+  }
+}
---FILE---
@@ -1,39 +0,0 @@
-{
-  "tools": {
-    "dotnet": "10.0.100-preview.6.25309.101",
-    "runtimes": {
-      "dotnet": [
-        "3.1.32",
-        "6.0.36",
-        "7.0.20",
-        "8.0.14",
-        "9.0.3"
-      ],
-      "dotnet/x86": [
-        "3.1.32",
-        "6.0.36",
-        "9.0.3"
-      ],
-      "aspnetcore": [
-        "9.0.3"
-      ]
-    },
-    "vs": {
-      "version": "17.8.0"
-    }
-  },
-  "sdk": {
-    "version": "10.0.100-preview.6.25309.101",
-    "paths": [
-      ".dotnet",
-      "$host$"
-    ],
-    "errorMessage": "The .NET SDK could not be found, please run ./build.cmd on Windows or ./build.sh on Linux and macOS.",
-    "allowPrerelease": true,
-    "rollForward": "latestFeature"
-  },
-  "msbuild-sdks": {
-    "Microsoft.DotNet.Arcade.Sdk": "10.0.0-beta.25316.2",
-    "MSBuild.Sdk.Extras": "3.0.44"
-  }
-}
---FILE---
@@ -29,14 +29,7 @@ public CIConditionAttribute(ConditionMode mode)
     /// <summary>
     /// Gets a value indicating whether the test method or test class should run.
     /// </summary>
-    public override bool ShouldRun
-    {
-        get
-        {
-            bool isCI = IsCIEnvironment();
-            return Mode == ConditionMode.Include ? isCI : !isCI;
-        }
-    }
+    public override bool ShouldRun => IsCIEnvironment();
 
     /// <summary>
     /// Gets the ignore message (in case <see cref="ShouldRun"/> returns <see langword="false"/>).
---FILE---
@@ -1,8 +1,6 @@
 // Copyright (c) Microsoft Corporation. All rights reserved.
 // Licensed under the MIT license. See LICENSE file in the project root for full license information.
 
-using System.Linq;
-
 namespace Microsoft.VisualStudio.TestTools.UnitTesting;
 
 /// <summary>
@@ -100,7 +98,17 @@ private static bool IsCIEnvironment()
 
         foreach (string[] variables in allNotNullVariables)
         {
-            if (variables.All(variable => !string.IsNullOrEmpty(Environment.GetEnvironmentVariable(variable))))
+            bool allVariablesPresent = true;
+            foreach (string variable in variables)
+            {
+                if (string.IsNullOrEmpty(Environment.GetEnvironmentVariable(variable)))
+                {
+                    allVariablesPresent = false;
+                    break;
+                }
+            }
+
+            if (allVariablesPresent)
             {
                 return true;
             }
---FILE---
@@ -124,4 +124,4 @@ private static bool IsCIEnvironment()
 
         return false;
     }
-}
\ No newline at end of file
+}
---FILE---
@@ -1,8 +1,6 @@
 // Copyright (c) Microsoft Corporation. All rights reserved.
 // Licensed under the MIT license. See LICENSE file in the project root for full license information.
 
-using System.Reflection;
-
 using TestFramework.ForTestingMSTest;
 
 namespace UnitTestFramework.Tests;
@@ -401,4 +399,4 @@ private static void ClearCIEnvironmentVariables()
         Environment.SetEnvironmentVariable("BUILD_URL", null);
         Environment.SetEnvironmentVariable("PROJECT_ID", null);
     }
-}
\ No newline at end of file
+}
---FILE---
@@ -27,7 +27,7 @@ public CIConditionAttribute(ConditionMode mode)
     /// <summary>
     /// Gets a value indicating whether the test method or test class should run.
     /// </summary>
-    public override bool ShouldRun => IsCIEnvironment();
+    public override bool ShouldRun => Mode == ConditionMode.Include ? IsCIEnvironment() : !IsCIEnvironment();
 
     /// <summary>
     /// Gets the ignore message (in case <see cref="ShouldRun"/> returns <see langword="false"/>).
---FILE---
@@ -27,7 +27,7 @@ public CIConditionAttribute(ConditionMode mode)
     /// <summary>
     /// Gets a value indicating whether the test method or test class should run.
     /// </summary>
-    public override bool ShouldRun => Mode == ConditionMode.Include ? IsCIEnvironment() : !IsCIEnvironment();
+    public override bool ShouldRun => IsCIEnvironment();
 
     /// <summary>
     /// Gets the ignore message (in case <see cref="ShouldRun"/> returns <see langword="false"/>).
---FILE---
@@ -78,7 +78,7 @@ public void ShouldRun_IncludeMode_WhenInCI_GitHub_ReturnsTrue()
         }
     }
 
-    public void ShouldRun_ExcludeMode_WhenInCI_GitHub_ReturnsFalse()
+    public void ShouldRun_ExcludeMode_WhenInCI_GitHub_ReturnsTrue()
     {
         // Arrange - Set GitHub Actions environment
         ClearCIEnvironmentVariables();
@@ -88,7 +88,7 @@ public void ShouldRun_ExcludeMode_WhenInCI_GitHub_ReturnsFalse()
         try
         {
             // Act & Assert
-            Verify(!attribute.ShouldRun);
+            Verify(attribute.ShouldRun);
         }
         finally
         {
---FILE---
@@ -35,7 +35,11 @@ charset = utf-8
 indent_size = 2
 
 # Xml files
-[*.{xml}]
+[*.xml]
+indent_size = 2
+
+# Xlf files
+[*.xlf]
 indent_size = 2
 
 # YAML files
@@ -832,4 +836,4 @@ resharper_replace_with_single_call_to_first_or_default_highlighting = warning
 resharper_replace_conditional_expression_with_null_coalescing_highlighting = warning
 
 # Redundant cast
-resharper_redundant_cast_highlighting = warning
\ No newline at end of file
+resharper_redundant_cast_highlighting = warning
---FILE---
@@ -0,0 +1,31 @@
+This is a .NET based repository that contains the MSTest testing framework and Microsoft.Testing.Platform (aka MTP) testing platform. Please follow these guidelines when contributing:
+
+## Code Standards
+
+You MUST follow all code-formatting and naming conventions defined in [`.editorconfig`](./.editorconfig).
+
+In addition to the rules enforced by `.editorconfig`, you SHOULD:
+
+- Prefer file-scoped namespace declarations and single-line using directives.
+- Ensure that the final return statement of a method is on its own line.
+- Use pattern matching and switch expressions wherever possible.
+- Use `nameof` instead of string literals when referring to member names.
+- Always use `is null` or `is not null` instead of `== null` or `!= null`.
+- Trust the C# null annotations and don't add null checks when the type system says a value cannot be null.
+- Prefer `?.` if applicable (e.g. `scope?.Dispose()`).
+- Use `ObjectDisposedException.ThrowIf` where applicable.
+- Respect StyleCop.Analyzers rules.
+
+You MUST minimize adding public API surface area but any newly added public API MUST be declared in the related `PublicAPI.Unshipped.txt` file.
+
+## Localization Guidelines
+
+Anytime you add a new localization resource, you MUST:
+- Add a corresponding entry in the localization resource file.
+- Add an entry in all `*.xlf` files related to the modified `.resx` file.
+
+## Testing Guidelines
+
+- Tests for MTP and MSTest analyzers MUST use MSTest.
+- Unit tests for MSTest MUST use the internal test framework defined in [`TestFramework.ForTestingMSTest`](./test/Utilities/TestFramework.ForTestingMSTest).
+- All assertions must be written using FluentAssertions style of assertion.
---FILE---
@@ -10,4 +10,14 @@ updates:
       - dependency-name: "Microsoft.DotNet.Arcade.Sdk"
       - dependency-name: Moq
     commit-message:
-      prefix: '[main] '
\ No newline at end of file
+      prefix: '[main] '
+  - package-ecosystem: dotnet-sdk
+    directory: /
+    schedule:
+      interval: weekly
+      day: wednesday
+    ignore:
+      - dependency-name: '*'
+        update-types:
+          - version-update:semver-major
+          - version-update:semver-minor
---FILE---
@@ -68,6 +68,7 @@
   <!-- Polyfill config -->
   <PropertyGroup>
     <PolyGuard>true</PolyGuard>
+    <PolyStringInterpolation>true</PolyStringInterpolation>
   </PropertyGroup>
 
   <ItemGroup>
---FILE---
@@ -54,7 +54,7 @@
     <PackageVersion Include="Microsoft.TestPlatform.TranslationLayer" Version="$(MicrosoftNETTestSdkVersion)" />
     <PackageVersion Include="Microsoft.Win32.Registry" Version="5.0.0" />
     <PackageVersion Include="Microsoft.WindowsAppSDK" Version="1.0.0" />
-    <PackageVersion Include="Polyfill" Version="7.32.0" />
+    <PackageVersion Include="Polyfill" Version="9.0.0-beta.4" />
     <PackageVersion Include="System.Threading.Tasks.Extensions" Version="$(SystemThreadingTasksExtensionsVersion)" />
   </ItemGroup>
   <ItemGroup Label="Test dependencies">
---FILE---
@@ -1,6 +1,6 @@
 {
   "solution": {
-    "path": "TestFx.sln",
+    "path": "TestFx.slnx",
     "projects": [
       "samples\\FxExtensibility\\FxExtensibility.csproj",
       "samples\\Playground\\Playground.csproj",
---FILE---
@@ -1,6 +1,6 @@
 {
   "solution": {
-    "path": "TestFx.sln",
+    "path": "TestFx.slnx",
     "projects": [
       "samples\\Playground\\Playground.csproj",
       "src\\Platform\\Microsoft.Testing.Extensions.CrashDump\\Microsoft.Testing.Extensions.CrashDump.csproj",
---FILE---
@@ -1,14 +1,40 @@
 {
   "solution": {
-    "path": "TestFx.sln",
+    "path": "TestFx.slnx",
     "projects": [
-      "test/IntegrationTests/Microsoft.Testing.Platform.Acceptance.IntegrationTests/Microsoft.Testing.Platform.Acceptance.IntegrationTests.csproj",
-      "test/IntegrationTests/MSTest.Acceptance.IntegrationTests/MSTest.Acceptance.IntegrationTests.csproj",
-      "test/UnitTests/Microsoft.Testing.Extensions.UnitTests/Microsoft.Testing.Extensions.UnitTests.csproj",
-      "test/UnitTests/Microsoft.Testing.Extensions.VSTestBridge.UnitTests/Microsoft.Testing.Extensions.VSTestBridge.UnitTests.csproj",
-      "test/UnitTests/Microsoft.Testing.Platform.UnitTests/Microsoft.Testing.Platform.UnitTests.csproj",
-      "test/UnitTests/Microsoft.Testing.Platform.MSBuild.UnitTests/Microsoft.Testing.Platform.MSBuild.UnitTests.csproj",
-      "test/UnitTests/MSTest.Analyzers.UnitTests/MSTest.Analyzers.UnitTests.csproj"
+      "src\\Adapter\\MSTest.Engine\\MSTest.Engine.csproj",
+      "src\\Adapter\\MSTest.TestAdapter\\MSTest.TestAdapter.csproj",
+      "src\\Adapter\\MSTestAdapter.PlatformServices\\MSTestAdapter.PlatformServices.csproj",
+      "src\\Analyzers\\MSTest.Analyzers.CodeFixes\\MSTest.Analyzers.CodeFixes.csproj",
+      "src\\Analyzers\\MSTest.Analyzers.Package\\MSTest.Analyzers.Package.csproj",
+      "src\\Analyzers\\MSTest.Analyzers\\MSTest.Analyzers.csproj",
+      "src\\Analyzers\\MSTest.GlobalConfigsGenerator\\MSTest.GlobalConfigsGenerator.csproj",
+      "src\\Analyzers\\MSTest.Internal.Analyzers\\MSTest.Internal.Analyzers.csproj",
+      "src\\Analyzers\\MSTest.SourceGeneration\\MSTest.SourceGeneration.csproj",
+      "src\\Package\\MSTest.Sdk\\MSTest.Sdk.csproj",
+      "src\\Package\\MSTest\\MSTest.csproj",
+      "src\\Platform\\Microsoft.Testing.Extensions.AzureDevOpsReport\\Microsoft.Testing.Extensions.AzureDevOpsReport.csproj",
+      "src\\Platform\\Microsoft.Testing.Extensions.CrashDump\\Microsoft.Testing.Extensions.CrashDump.csproj",
+      "src\\Platform\\Microsoft.Testing.Extensions.HangDump\\Microsoft.Testing.Extensions.HangDump.csproj",
+      "src\\Platform\\Microsoft.Testing.Extensions.HotReload\\Microsoft.Testing.Extensions.HotReload.csproj",
+      "src\\Platform\\Microsoft.Testing.Extensions.MSBuild\\Microsoft.Testing.Extensions.MSBuild.csproj",
+      "src\\Platform\\Microsoft.Testing.Extensions.Retry\\Microsoft.Testing.Extensions.Retry.csproj",
+      "src\\Platform\\Microsoft.Testing.Extensions.Telemetry\\Microsoft.Testing.Extensions.Telemetry.csproj",
+      "src\\Platform\\Microsoft.Testing.Extensions.TrxReport.Abstractions\\Microsoft.Testing.Extensions.TrxReport.Abstractions.csproj",
+      "src\\Platform\\Microsoft.Testing.Extensions.TrxReport\\Microsoft.Testing.Extensions.TrxReport.csproj",
+      "src\\Platform\\Microsoft.Testing.Extensions.VSTestBridge\\Microsoft.Testing.Extensions.VSTestBridge.csproj",
+      "src\\Platform\\Microsoft.Testing.Platform.MSBuild\\Microsoft.Testing.Platform.MSBuild.csproj",
+      "src\\Platform\\Microsoft.Testing.Platform\\Microsoft.Testing.Platform.csproj",
+      "src\\TestFramework\\TestFramework.Extensions\\TestFramework.Extensions.csproj",
+      "src\\TestFramework\\TestFramework\\TestFramework.csproj",
+      "test\\IntegrationTests\\MSTest.Acceptance.IntegrationTests\\MSTest.Acceptance.IntegrationTests.csproj",
+      "test\\IntegrationTests\\Microsoft.Testing.Platform.Acceptance.IntegrationTests\\Microsoft.Testing.Platform.Acceptance.IntegrationTests.csproj",
+      "test\\UnitTests\\MSTest.Analyzers.UnitTests\\MSTest.Analyzers.UnitTests.csproj",
+      "test\\UnitTests\\Microsoft.Testing.Extensions.UnitTests\\Microsoft.Testing.Extensions.UnitTests.csproj",
+      "test\\UnitTests\\Microsoft.Testing.Extensions.VSTestBridge.UnitTests\\Microsoft.Testing.Extensions.VSTestBridge.UnitTests.csproj",
+      "test\\UnitTests\\Microsoft.Testing.Platform.MSBuild.UnitTests\\Microsoft.Testing.Platform.MSBuild.UnitTests.csproj",
+      "test\\UnitTests\\Microsoft.Testing.Platform.UnitTests\\Microsoft.Testing.Platform.UnitTests.csproj",
+      "test\\Utilities\\Microsoft.Testing.TestInfrastructure\\Microsoft.Testing.TestInfrastructure.csproj"
     ]
   }
 }
\ No newline at end of file
---FILE---
@@ -1,636 +0,0 @@
-﻿
-Microsoft Visual Studio Solution File, Format Version 12.00
-# Visual Studio Version 17
-VisualStudioVersion = 17.1.31910.343
-MinimumVisualStudioVersion = 10.0.40219.1
-Project("{2150E333-8FDC-42A3-9474-1A3956D46DE8}") = "src", "src", "{FF8B1B72-55A1-4FFE-809E-7B79323ED8D0}"
-	ProjectSection(SolutionItems) = preProject
-		src\.editorconfig = src\.editorconfig
-		src\Directory.Build.props = src\Directory.Build.props
-	EndProjectSection
-EndProject
-Project("{2150E333-8FDC-42A3-9474-1A3956D46DE8}") = "2 - Adapter", "2 - Adapter", "{24088844-2107-4DB2-8F3F-CBCA94FC4B28}"
-EndProject
-Project("{9A19103F-16F7-4668-BE54-9A1E7A4F7556}") = "MSTest.TestAdapter", "src\Adapter\MSTest.TestAdapter\MSTest.TestAdapter.csproj", "{98BA6D2C-1F3D-4636-8E1D-D4932B7A253D}"
-EndProject
-Project("{9A19103F-16F7-4668-BE54-9A1E7A4F7556}") = "MSTestAdapter.PlatformServices", "src\Adapter\MSTestAdapter.PlatformServices\MSTestAdapter.PlatformServices.csproj", "{5D153CAA-80C2-4551-9549-6C406FCEEFB1}"
-EndProject
-Project("{2150E333-8FDC-42A3-9474-1A3956D46DE8}") = "3 - TestFramework", "3 - TestFramework", "{E48AC786-E150-4F41-9A16-32F02E4493D8}"
-EndProject
-Project("{9A19103F-16F7-4668-BE54-9A1E7A4F7556}") = "TestFramework", "src\TestFramework\TestFramework\TestFramework.csproj", "{7252D9E3-267D-442C-96BC-C73AEF3241D6}"
-EndProject
-Project("{2150E333-8FDC-42A3-9474-1A3956D46DE8}") = "test", "test", "{A9596292-7E67-4566-9096-143DDAA4E8D8}"
-	ProjectSection(SolutionItems) = preProject
-		test\.editorconfig = test\.editorconfig
-		test\Directory.Build.props = test\Directory.Build.props
-		test\Directory.Build.targets = test\Directory.Build.targets
-	EndProjectSection
-EndProject
-Project("{9A19103F-16F7-4668-BE54-9A1E7A4F7556}") = "TestFramework.Extensions", "src\TestFramework\TestFramework.Extensions\TestFramework.Extensions.csproj", "{DF131865-84EE-4540-8112-E88ACEBDEA09}"
-EndProject
-Project("{2150E333-8FDC-42A3-9474-1A3956D46DE8}") = "TestUtilities", "TestUtilities", "{33D3029D-E653-4929-BB31-C714178C4BEE}"
-EndProject
-Project("{2150E333-8FDC-42A3-9474-1A3956D46DE8}") = "Solution Items", "Solution Items", "{929A3EDE-893B-4801-82BA-01FD947291CB}"
-	ProjectSection(SolutionItems) = preProject
-		.editorconfig = .editorconfig
-		.gitignore = .gitignore
-		Directory.Build.props = Directory.Build.props
-		Directory.Build.targets = Directory.Build.targets
-		Directory.Packages.props = Directory.Packages.props
-		global.json = global.json
-		Nuget.config = Nuget.config
-	EndProjectSection
-EndProject
-Project("{2150E333-8FDC-42A3-9474-1A3956D46DE8}") = "5 - Package", "5 - Package", "{E374A3A6-C364-4890-B315-D60F5C682B6E}"
-EndProject
-Project("{9A19103F-16F7-4668-BE54-9A1E7A4F7556}") = "MSTestAdapter.UnitTests", "test\UnitTests\MSTestAdapter.UnitTests\MSTestAdapter.UnitTests.csproj", "{1CEB5743-70BF-475E-91BC-0AEBD63835B7}"
-EndProject
-Project("{9A19103F-16F7-4668-BE54-9A1E7A4F7556}") = "MSTestAdapter.PlatformServices.UnitTests", "test\UnitTests\MSTestAdapter.PlatformServices.UnitTests\MSTestAdapter.PlatformServices.UnitTests.csproj", "{599833DC-EC5A-40CA-B5CF-DEF719548EEF}"
-EndProject
-Project("{9A19103F-16F7-4668-BE54-9A1E7A4F7556}") = "TestFramework.UnitTests", "test\UnitTests\TestFramework.UnitTests\TestFramework.UnitTests.csproj", "{0A4A76DD-FEE1-4D04-926B-38E1A24A7ED2}"
-EndProject
-Project("{2150E333-8FDC-42A3-9474-1A3956D46DE8}") = "eng", "eng", "{FE0DF239-0D81-46CA-9277-3342009E83F9}"
-	ProjectSection(SolutionItems) = preProject
-		eng\AfterSolutionBuild.targets = eng\AfterSolutionBuild.targets
-		eng\Analyzers.props = eng\Analyzers.props
-		eng\Build.props = eng\Build.props
-		eng\coverage.config = eng\coverage.config
-		eng\install-windows-sdk.ps1 = eng\install-windows-sdk.ps1
-		eng\verify-nupkgs.ps1 = eng\verify-nupkgs.ps1
-		eng\Version.Details.xml = eng\Version.Details.xml
-		eng\Versions.props = eng\Versions.props
-		eng\write-release-notes.ps1 = eng\write-release-notes.ps1
-	EndProjectSection
-EndProject
-Project("{2150E333-8FDC-42A3-9474-1A3956D46DE8}") = "samples", "samples", "{92F8E9A2-903E-4025-99BC-7DC478D5466D}"
-EndProject
-Project("{9A19103F-16F7-4668-BE54-9A1E7A4F7556}") = "FxExtensibility", "samples\FxExtensibility\FxExtensibility.csproj", "{A82770C0-1FF5-43C7-8790-471D5E4F8D6E}"
-EndProject
-Project("{2150E333-8FDC-42A3-9474-1A3956D46DE8}") = "UnitTests", "UnitTests", "{BB874DF1-44FE-415A-B634-A6B829107890}"
-EndProject
-Project("{2150E333-8FDC-42A3-9474-1A3956D46DE8}") = "IntegrationTests", "IntegrationTests", "{FF69998C-C661-4EF0-804B-845675B3602E}"
-EndProject
-Project("{2150E333-8FDC-42A3-9474-1A3956D46DE8}") = "TestAssets", "TestAssets", "{C9F82701-0E0F-4E61-B05B-AE387E7631F6}"
-	ProjectSection(SolutionItems) = preProject
-		test\IntegrationTests\TestAssets\Directory.Build.targets = test\IntegrationTests\TestAssets\Directory.Build.targets
-	EndProjectSection
-EndProject
-Project("{9A19103F-16F7-4668-BE54-9A1E7A4F7556}") = "MSTest.IntegrationTests", "test\IntegrationTests\MSTest.IntegrationTests\MSTest.IntegrationTests.csproj", "{6359B7FD-5C63-487A-9467-99323C17AA10}"
-EndProject
-Project("{9A19103F-16F7-4668-BE54-9A1E7A4F7556}") = "MSTest.VstestConsoleWrapper.IntegrationTests", "test\IntegrationTests\MSTest.VstestConsoleWrapper.IntegrationTests\MSTest.VstestConsoleWrapper.IntegrationTests.csproj", "{FE2A0AE6-835E-4603-9CE9-C8E25D14C4A0}"
-EndProject
-Project("{9A19103F-16F7-4668-BE54-9A1E7A4F7556}") = "PlatformServices.Desktop.IntegrationTests", "test\IntegrationTests\PlatformServices.Desktop.IntegrationTests\PlatformServices.Desktop.IntegrationTests.csproj", "{93D3B3B5-6850-461C-9A08-A78D2921F86F}"
-EndProject
-Project("{9A19103F-16F7-4668-BE54-9A1E7A4F7556}") = "DataRowTestProject", "test\IntegrationTests\TestAssets\DataRowTestProject\DataRowTestProject.csproj", "{2833FDA8-ECA0-439C-97E4-620AB9EC45AA}"
-EndProject
-Project("{9A19103F-16F7-4668-BE54-9A1E7A4F7556}") = "DataSourceTestProject", "test\IntegrationTests\TestAssets\DataSourceTestProject\DataSourceTestProject.csproj", "{60116E14-11A3-47DF-B730-8A28ABD9B7AF}"
-EndProject
-Project("{9A19103F-16F7-4668-BE54-9A1E7A4F7556}") = "DeploymentTestProject.Never", "test\IntegrationTests\TestAssets\DeploymentTestProject.Never\DeploymentTestProject.Never.csproj", "{CA6A4A5A-CFDE-440B-898E-FF6FBA405540}"
-EndProject
-Project("{9A19103F-16F7-4668-BE54-9A1E7A4F7556}") = "DeploymentTestProject.PreserveNewest", "test\IntegrationTests\TestAssets\DeploymentTestProject.PreserveNewest\DeploymentTestProject.PreserveNewest.csproj", "{9C81E66B-5DFE-4130-982E-64EF8D7F6A60}"
-EndProject
-Project("{9A19103F-16F7-4668-BE54-9A1E7A4F7556}") = "DesktopTestProjectx64Debug", "test\IntegrationTests\TestAssets\DesktopTestProjectx64Debug\DesktopTestProjectx64Debug.csproj", "{BE21907B-A4C1-41D7-A2EF-5C73A33090A0}"
-EndProject
-Project("{9A19103F-16F7-4668-BE54-9A1E7A4F7556}") = "DesktopTestProjectx64Release", "test\IntegrationTests\TestAssets\DesktopTestProjectx64Release\DesktopTestProjectx64Release.csproj", "{F6AD3FE2-3C82-44E8-A694-C4C447EB2F10}"
-EndProject
-Project("{9A19103F-16F7-4668-BE54-9A1E7A4F7556}") = "DesktopTestProjectx86Debug", "test\IntegrationTests\TestAssets\DesktopTestProjectx86Debug\DesktopTestProjectx86Debug.csproj", "{41DD903C-CA88-4761-831B-978EC793508F}"
-EndProject
-Project("{9A19103F-16F7-4668-BE54-9A1E7A4F7556}") = "DesktopTestProjectx86Release", "test\IntegrationTests\TestAssets\DesktopTestProjectx86Release\DesktopTestProjectx86Release.csproj", "{93B2E07F-A41D-42DC-AF5D-47048761DFA9}"
-EndProject
-Project("{9A19103F-16F7-4668-BE54-9A1E7A4F7556}") = "DiscoverInternalsProject", "test\IntegrationTests\TestAssets\DiscoverInternalsProject\DiscoverInternalsProject.csproj", "{48A0431B-9EFA-46DA-9AA9-D6552A7DA109}"
-EndProject
-Project("{9A19103F-16F7-4668-BE54-9A1E7A4F7556}") = "DoNotParallelizeTestProject", "test\IntegrationTests\TestAssets\DoNotParallelizeTestProject\DoNotParallelizeTestProject.csproj", "{A2C5B6FE-A5B4-4419-A1FC-3F977DE24D2B}"
-EndProject
-Project("{9A19103F-16F7-4668-BE54-9A1E7A4F7556}") = "DynamicDataTestProject", "test\IntegrationTests\TestAssets\DynamicDataTestProject\DynamicDataTestProject.csproj", "{D11D17B0-74DB-43B2-B5AC-7F86E0ACEFCD}"
-EndProject
-Project("{6EC3EE1D-3C4E-46DD-8F32-0CC8E7565705}") = "FSharpTestProject", "test\IntegrationTests\TestAssets\FSharpTestProject\FSharpTestProject.fsproj", "{C37026D9-6525-4128-A4A1-9E3E2C195737}"
-EndProject
-Project("{9A19103F-16F7-4668-BE54-9A1E7A4F7556}") = "FxExtensibilityTestProject", "test\IntegrationTests\TestAssets\FxExtensibilityTestProject\FxExtensibilityTestProject.csproj", "{2F4DFABA-B031-4164-A178-25F0753C9971}"
-EndProject
-Project("{9A19103F-16F7-4668-BE54-9A1E7A4F7556}") = "HierarchyProject", "test\IntegrationTests\TestAssets\HierarchyProject\HierarchyProject.csproj", "{77CDBBF7-895B-44E1-8C86-05D81286BC3A}"
-EndProject
-Project("{9A19103F-16F7-4668-BE54-9A1E7A4F7556}") = "LibProjectReferencedByDataSourceTest", "test\IntegrationTests\TestAssets\LibProjectReferencedByDataSourceTest\LibProjectReferencedByDataSourceTest.csproj", "{DBE6C4AF-4D79-44BB-94B5-C57FEC8B4E69}"
-EndProject
-Project("{9A19103F-16F7-4668-BE54-9A1E7A4F7556}") = "OutputTestProject", "test\IntegrationTests\TestAssets\OutputTestProject\OutputTestProject.csproj", "{2607F3CC-3AFE-4968-B028-4F502B9F6A28}"
-EndProject
-Project("{9A19103F-16F7-4668-BE54-9A1E7A4F7556}") = "ParallelClassesTestProject", "test\IntegrationTests\TestAssets\ParallelTestClass\ParallelClassesTestProject.csproj", "{60AE14C4-C54C-419D-AFF8-D7E49901D42B}"
-EndProject
-Project("{9A19103F-16F7-4668-BE54-9A1E7A4F7556}") = "SampleFrameworkExtensions", "test\IntegrationTests\TestAssets\SampleFrameworkExtensions\SampleFrameworkExtensions.csproj", "{17025461-E4B9-4D4A-AD74-AF1C355E61BC}"
-EndProject
-Project("{9A19103F-16F7-4668-BE54-9A1E7A4F7556}") = "SampleProjectForAssemblyResolution", "test\IntegrationTests\TestAssets\SampleProjectForAssemblyResolution\SampleProjectForAssemblyResolution.csproj", "{279E5DCA-3CD6-4C66-9D5F-475FDE96F3B8}"
-EndProject
-Project("{9A19103F-16F7-4668-BE54-9A1E7A4F7556}") = "SuiteLifeCycleTestProject", "test\IntegrationTests\TestAssets\SuiteLifeCycleTestProject\SuiteLifeCycleTestProject.csproj", "{CAA66039-6747-4516-ADBA-F3D4C349E9EA}"
-EndProject
-Project("{9A19103F-16F7-4668-BE54-9A1E7A4F7556}") = "TestIdProject.DefaultStrategy", "test\IntegrationTests\TestAssets\TestIdProject.DefaultStrategy\TestIdProject.DefaultStrategy.csproj", "{8BCC6F49-CF4F-40DA-8EFC-D232C7984ABC}"
-EndProject
-Project("{9A19103F-16F7-4668-BE54-9A1E7A4F7556}") = "TestIdProject.DisplayNameStrategy", "test\IntegrationTests\TestAssets\TestIdProject.DisplayNameStrategy\TestIdProject.DisplayNameStrategy.csproj", "{34714FAD-A226-432E-9083-6BCF79D71873}"
-EndProject
-Project("{9A19103F-16F7-4668-BE54-9A1E7A4F7556}") = "TestIdProject.FullyQualifiedStrategy", "test\IntegrationTests\TestAssets\TestIdProject.FullyQualifiedTestStrategy\TestIdProject.FullyQualifiedStrategy.csproj", "{27CFE39F-3F60-47E0-9281-12CB13C7B91E}"
-EndProject
-Project("{9A19103F-16F7-4668-BE54-9A1E7A4F7556}") = "TestIdProject.LegacyStrategy", "test\IntegrationTests\TestAssets\TestIdProject.LegacyStrategy\TestIdProject.LegacyStrategy.csproj", "{DBA74878-65BF-4EE7-925A-67AF395F7D11}"
-EndProject
-Project("{9A19103F-16F7-4668-BE54-9A1E7A4F7556}") = "TestProjectForDiscovery", "test\IntegrationTests\TestAssets\TestProject\TestProjectForDiscovery.csproj", "{B3419F35-A31F-4CAA-A606-034D5DB669A2}"
-EndProject
-Project("{9A19103F-16F7-4668-BE54-9A1E7A4F7556}") = "TimeoutTestProject", "test\IntegrationTests\TestAssets\TimeoutTestProject\TimeoutTestProject.csproj", "{4A184EC4-8BAB-498F-ABC6-300C70BF8240}"
-EndProject
-Project("{9A19103F-16F7-4668-BE54-9A1E7A4F7556}") = "ParallelMethodsTestProject", "test\IntegrationTests\TestAssets\ParallelTestMethods\ParallelMethodsTestProject.csproj", "{CA5D66E2-7244-4E72-AFB6-58A826A30B74}"
-EndProject
-Project("{9A19103F-16F7-4668-BE54-9A1E7A4F7556}") = "Automation.CLI", "test\Utilities\Automation.CLI\Automation.CLI.csproj", "{35E90097-976B-4FF5-B55F-2F51561D7A33}"
-EndProject
-Project("{9A19103F-16F7-4668-BE54-9A1E7A4F7556}") = "TestFramework.ForTestingMSTest", "test\Utilities\TestFramework.ForTestingMSTest\TestFramework.ForTestingMSTest.csproj", "{17CE999F-F3D1-48B4-A18F-8BA050C3A4AD}"
-EndProject
-Project("{9A19103F-16F7-4668-BE54-9A1E7A4F7556}") = "MSTest", "src\Package\MSTest\MSTest.csproj", "{ED8534D1-3136-4915-8071-5547E8D84DC3}"
-EndProject
-Project("{2150E333-8FDC-42A3-9474-1A3956D46DE8}") = "TestingPlatformRunner", "TestingPlatformRunner", "{A9F9C49E-3CDA-4207-AA53-CC80AF1798FE}"
-	ProjectSection(SolutionItems) = preProject
-		eng\TestingPlatformRunner\TestingPlatform.Runner.targets = eng\TestingPlatformRunner\TestingPlatform.Runner.targets
-		eng\TestingPlatformRunner\TestingPlatformRunner.targets = eng\TestingPlatformRunner\TestingPlatformRunner.targets
-	EndProjectSection
-EndProject
-Project("{2150E333-8FDC-42A3-9474-1A3956D46DE8}") = "1 - Platform and Extensions", "1 - Platform and Extensions", "{6AEE1440-FDF0-4729-8196-B24D0E333550}"
-	ProjectSection(SolutionItems) = preProject
-		src\Platform\Directory.Build.props = src\Platform\Directory.Build.props
-	EndProjectSection
-EndProject
-Project("{9A19103F-16F7-4668-BE54-9A1E7A4F7556}") = "Microsoft.Testing.Platform", "src\Platform\Microsoft.Testing.Platform\Microsoft.Testing.Platform.csproj", "{48FAB979-8DA5-492E-8B3F-5DBBE82F659A}"
-EndProject
-Project("{9A19103F-16F7-4668-BE54-9A1E7A4F7556}") = "Microsoft.Testing.Platform.UnitTests", "test\UnitTests\Microsoft.Testing.Platform.UnitTests\Microsoft.Testing.Platform.UnitTests.csproj", "{0F1BB08E-BB6C-43E0-A7DF-1D6A03DA5DC7}"
-EndProject
-Project("{2150E333-8FDC-42A3-9474-1A3956D46DE8}") = "4 - Analyzers", "4 - Analyzers", "{E7F15C9C-3928-47AD-8462-64FD29FFCA54}"
-EndProject
-Project("{9A19103F-16F7-4668-BE54-9A1E7A4F7556}") = "MSTest.Analyzers", "src\Analyzers\MSTest.Analyzers\MSTest.Analyzers.csproj", "{72C4FA49-E553-4B39-825A-8C4EA6CE93E2}"
-EndProject
-Project("{9A19103F-16F7-4668-BE54-9A1E7A4F7556}") = "MSTest.Analyzers.CodeFixes", "src\Analyzers\MSTest.Analyzers.CodeFixes\MSTest.Analyzers.CodeFixes.csproj", "{462B0201-1C26-4951-97C9-722C2A58EF8C}"
-EndProject
-Project("{9A19103F-16F7-4668-BE54-9A1E7A4F7556}") = "MSTest.Analyzers.Package", "src\Analyzers\MSTest.Analyzers.Package\MSTest.Analyzers.Package.csproj", "{DC068986-7549-4B75-8EFC-A9958FD5CF88}"
-EndProject
-Project("{9A19103F-16F7-4668-BE54-9A1E7A4F7556}") = "MSTest.Analyzers.UnitTests", "test\UnitTests\MSTest.Analyzers.UnitTests\MSTest.Analyzers.UnitTests.csproj", "{1FF35C23-C128-4C95-B3F8-67B1B4C51E4D}"
-EndProject
-Project("{9A19103F-16F7-4668-BE54-9A1E7A4F7556}") = "MSTest.Sdk", "src\Package\MSTest.Sdk\MSTest.Sdk.csproj", "{10930CFD-EDF9-4486-B0A3-49230B5A6798}"
-EndProject
-Project("{9A19103F-16F7-4668-BE54-9A1E7A4F7556}") = "ClsTestProject", "test\IntegrationTests\TestAssets\ClsTestProject\ClsTestProject.csproj", "{100CF515-8291-45FF-9FFD-2A9064FECC72}"
-EndProject
-Project("{9A19103F-16F7-4668-BE54-9A1E7A4F7556}") = "Microsoft.Testing.TestInfrastructure", "test\Utilities\Microsoft.Testing.TestInfrastructure\Microsoft.Testing.TestInfrastructure.csproj", "{9DCE14DA-3DFB-48DE-A3CC-A02C3465973C}"
-EndProject
-Project("{9A19103F-16F7-4668-BE54-9A1E7A4F7556}") = "Microsoft.Testing.Platform.Acceptance.IntegrationTests", "test\IntegrationTests\Microsoft.Testing.Platform.Acceptance.IntegrationTests\Microsoft.Testing.Platform.Acceptance.IntegrationTests.csproj", "{3CF3861E-EB1B-4FA6-9355-372A9816DF6B}"
-EndProject
-Project("{2150E333-8FDC-42A3-9474-1A3956D46DE8}") = "Performance", "Performance", "{CB0CC552-2017-40C0-934A-C8A3B00EF650}"
-EndProject
-Project("{9A19103F-16F7-4668-BE54-9A1E7A4F7556}") = "MSTest.Performance.Runner", "test\Performance\MSTest.Performance.Runner\MSTest.Performance.Runner.csproj", "{7E9D98E7-733C-4D6B-A5AC-087D588A40ED}"
-EndProject
-Project("{9A19103F-16F7-4668-BE54-9A1E7A4F7556}") = "Playground", "samples\Playground\Playground.csproj", "{8A41B37E-0732-4F28-B214-A44233B447FE}"
-EndProject
-Project("{9A19103F-16F7-4668-BE54-9A1E7A4F7556}") = "MSTest.Acceptance.IntegrationTests", "test\IntegrationTests\MSTest.Acceptance.IntegrationTests\MSTest.Acceptance.IntegrationTests.csproj", "{BCB42780-C559-40B6-8C4A-85EBC464AAA8}"
-EndProject
-Project("{9A19103F-16F7-4668-BE54-9A1E7A4F7556}") = "FixturesTestProject", "test\IntegrationTests\TestAssets\FixturesTestProject\FixturesTestProject.csproj", "{A7D0995D-0516-4975-ABBD-EB93E1B79292}"
-EndProject
-Project("{9A19103F-16F7-4668-BE54-9A1E7A4F7556}") = "Microsoft.Testing.Extensions.TrxReport.Abstractions", "src\Platform\Microsoft.Testing.Extensions.TrxReport.Abstractions\Microsoft.Testing.Extensions.TrxReport.Abstractions.csproj", "{9164E0BA-0846-4839-BA0F-C25F5FBE056C}"
-EndProject
-Project("{9A19103F-16F7-4668-BE54-9A1E7A4F7556}") = "Microsoft.Testing.Extensions.TrxReport", "src\Platform\Microsoft.Testing.Extensions.TrxReport\Microsoft.Testing.Extensions.TrxReport.csproj", "{29B9F157-3733-471E-A11E-A5FF3C6D1348}"
-EndProject
-Project("{9A19103F-16F7-4668-BE54-9A1E7A4F7556}") = "Microsoft.Testing.Extensions.VSTestBridge", "src\Platform\Microsoft.Testing.Extensions.VSTestBridge\Microsoft.Testing.Extensions.VSTestBridge.csproj", "{60763BAA-C963-4858-8DA1-78DB92428865}"
-EndProject
-Project("{9A19103F-16F7-4668-BE54-9A1E7A4F7556}") = "Microsoft.Testing.Platform.MSBuild", "src\Platform\Microsoft.Testing.Platform.MSBuild\Microsoft.Testing.Platform.MSBuild.csproj", "{1B30B69C-A4E3-4660-9CA8-140D0C34B4A5}"
-EndProject
-Project("{9A19103F-16F7-4668-BE54-9A1E7A4F7556}") = "Microsoft.Testing.Extensions.Telemetry", "src\Platform\Microsoft.Testing.Extensions.Telemetry\Microsoft.Testing.Extensions.Telemetry.csproj", "{BCA498E6-22C7-4E3F-8862-A7FAA06652D1}"
-EndProject
-Project("{9A19103F-16F7-4668-BE54-9A1E7A4F7556}") = "Microsoft.Testing.Extensions.CrashDump", "src\Platform\Microsoft.Testing.Extensions.CrashDump\Microsoft.Testing.Extensions.CrashDump.csproj", "{DFC9B46A-BFA7-407D-B872-7104C78A0787}"
-EndProject
-Project("{9A19103F-16F7-4668-BE54-9A1E7A4F7556}") = "Microsoft.Testing.Extensions.HangDump", "src\Platform\Microsoft.Testing.Extensions.HangDump\Microsoft.Testing.Extensions.HangDump.csproj", "{8C743361-B796-4A92-BD69-3B5DD734BA6F}"
-EndProject
-Project("{9A19103F-16F7-4668-BE54-9A1E7A4F7556}") = "Microsoft.Testing.Extensions.UnitTests", "test\UnitTests\Microsoft.Testing.Extensions.UnitTests\Microsoft.Testing.Extensions.UnitTests.csproj", "{16FEFD31-B0D6-4291-B620-F902A16F39DC}"
-EndProject
-Project("{9A19103F-16F7-4668-BE54-9A1E7A4F7556}") = "Microsoft.Testing.Extensions.VSTestBridge.UnitTests", "test\UnitTests\Microsoft.Testing.Extensions.VSTestBridge.UnitTests\Microsoft.Testing.Extensions.VSTestBridge.UnitTests.csproj", "{573C617F-6BB2-403A-AD87-E00A7FD537F0}"
-EndProject
-Project("{9A19103F-16F7-4668-BE54-9A1E7A4F7556}") = "Microsoft.Testing.Platform.MSBuild.UnitTests", "test\UnitTests\Microsoft.Testing.Platform.MSBuild.UnitTests\Microsoft.Testing.Platform.MSBuild.UnitTests.csproj", "{F422398C-72CD-43EA-AC8E-E0DBD08E5563}"
-EndProject
-Project("{FAE04EC0-301F-11D3-BF4B-00C04F79EFBC}") = "Microsoft.Testing.Extensions.MSBuild", "src\Platform\Microsoft.Testing.Extensions.MSBuild\Microsoft.Testing.Extensions.MSBuild.csproj", "{8CE782A2-7374-4916-9C69-1F87E51A64A9}"
-EndProject
-Project("{FAE04EC0-301F-11D3-BF4B-00C04F79EFBC}") = "MSTest.Internal.Analyzers", "src\Analyzers\MSTest.Internal.Analyzers\MSTest.Internal.Analyzers.csproj", "{4A93E1A2-B61E-31B2-33F2-478156A9B5E7}"
-EndProject
-Project("{FAE04EC0-301F-11D3-BF4B-00C04F79EFBC}") = "Microsoft.Testing.Extensions.HotReload", "src\Platform\Microsoft.Testing.Extensions.HotReload\Microsoft.Testing.Extensions.HotReload.csproj", "{53EBA540-F6CF-0715-1F62-241A53F537EC}"
-EndProject
-Project("{FAE04EC0-301F-11D3-BF4B-00C04F79EFBC}") = "Microsoft.Testing.Extensions.Retry", "src\Platform\Microsoft.Testing.Extensions.Retry\Microsoft.Testing.Extensions.Retry.csproj", "{FB4ED3AA-A12E-4192-861F-4B025876AA0F}"
-EndProject
-Project("{FAE04EC0-301F-11D3-BF4B-00C04F79EFBC}") = "MSTest.GlobalConfigsGenerator", "src\Analyzers\MSTest.GlobalConfigsGenerator\MSTest.GlobalConfigsGenerator.csproj", "{A85AA656-6DB6-4A0B-AA80-CBB4058B3DDB}"
-EndProject
-Project("{FAE04EC0-301F-11D3-BF4B-00C04F79EFBC}") = "MSTest.Engine", "src\Adapter\MSTest.Engine\MSTest.Engine.csproj", "{82881535-7E40-80D9-F086-A3847775F2E7}"
-EndProject
-Project("{FAE04EC0-301F-11D3-BF4B-00C04F79EFBC}") = "MSTest.SourceGeneration", "src\Analyzers\MSTest.SourceGeneration\MSTest.SourceGeneration.csproj", "{7BA0E74E-798E-4399-2EDE-A23BD5DA78CA}"
-EndProject
-Project("{FAE04EC0-301F-11D3-BF4B-00C04F79EFBC}") = "MSTest.Engine.UnitTests", "test\UnitTests\MSTest.Engine.UnitTests\MSTest.Engine.UnitTests.csproj", "{2C0DFAC0-5D58-D172-ECE4-CBB78AD03435}"
-EndProject
-Project("{FAE04EC0-301F-11D3-BF4B-00C04F79EFBC}") = "MSTest.SourceGeneration.UnitTests", "test\UnitTests\MSTest.SourceGeneration.UnitTests\MSTest.SourceGeneration.UnitTests.csproj", "{E6C0466E-BE8D-C04F-149A-FD98438F1413}"
-EndProject
-Project("{FAE04EC0-301F-11D3-BF4B-00C04F79EFBC}") = "Microsoft.Testing.Extensions.AzureDevOpsReport", "src\Platform\Microsoft.Testing.Extensions.AzureDevOpsReport\Microsoft.Testing.Extensions.AzureDevOpsReport.csproj", "{F608D3A3-125B-CD88-1D51-8714ED142029}"
-EndProject
-Project("{FAE04EC0-301F-11D3-BF4B-00C04F79EFBC}") = "MSTest.SelfRealExamples.UnitTests", "test\UnitTests\MSTest.SelfRealExamples.UnitTests\MSTest.SelfRealExamples.UnitTests.csproj", "{E5DE7057-7304-439A-94D7-D1609CC40631}"
-EndProject
-Global
-	GlobalSection(SolutionConfigurationPlatforms) = preSolution
-		Debug|Any CPU = Debug|Any CPU
-		Release|Any CPU = Release|Any CPU
-	EndGlobalSection
-	GlobalSection(ProjectConfigurationPlatforms) = postSolution
-		{98BA6D2C-1F3D-4636-8E1D-D4932B7A253D}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{98BA6D2C-1F3D-4636-8E1D-D4932B7A253D}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{98BA6D2C-1F3D-4636-8E1D-D4932B7A253D}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{98BA6D2C-1F3D-4636-8E1D-D4932B7A253D}.Release|Any CPU.Build.0 = Release|Any CPU
-		{5D153CAA-80C2-4551-9549-6C406FCEEFB1}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{5D153CAA-80C2-4551-9549-6C406FCEEFB1}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{5D153CAA-80C2-4551-9549-6C406FCEEFB1}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{5D153CAA-80C2-4551-9549-6C406FCEEFB1}.Release|Any CPU.Build.0 = Release|Any CPU
-		{7252D9E3-267D-442C-96BC-C73AEF3241D6}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{7252D9E3-267D-442C-96BC-C73AEF3241D6}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{7252D9E3-267D-442C-96BC-C73AEF3241D6}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{7252D9E3-267D-442C-96BC-C73AEF3241D6}.Release|Any CPU.Build.0 = Release|Any CPU
-		{DF131865-84EE-4540-8112-E88ACEBDEA09}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{DF131865-84EE-4540-8112-E88ACEBDEA09}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{DF131865-84EE-4540-8112-E88ACEBDEA09}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{DF131865-84EE-4540-8112-E88ACEBDEA09}.Release|Any CPU.Build.0 = Release|Any CPU
-		{1CEB5743-70BF-475E-91BC-0AEBD63835B7}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{1CEB5743-70BF-475E-91BC-0AEBD63835B7}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{1CEB5743-70BF-475E-91BC-0AEBD63835B7}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{1CEB5743-70BF-475E-91BC-0AEBD63835B7}.Release|Any CPU.Build.0 = Release|Any CPU
-		{599833DC-EC5A-40CA-B5CF-DEF719548EEF}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{599833DC-EC5A-40CA-B5CF-DEF719548EEF}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{599833DC-EC5A-40CA-B5CF-DEF719548EEF}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{599833DC-EC5A-40CA-B5CF-DEF719548EEF}.Release|Any CPU.Build.0 = Release|Any CPU
-		{0A4A76DD-FEE1-4D04-926B-38E1A24A7ED2}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{0A4A76DD-FEE1-4D04-926B-38E1A24A7ED2}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{0A4A76DD-FEE1-4D04-926B-38E1A24A7ED2}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{0A4A76DD-FEE1-4D04-926B-38E1A24A7ED2}.Release|Any CPU.Build.0 = Release|Any CPU
-		{A82770C0-1FF5-43C7-8790-471D5E4F8D6E}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{A82770C0-1FF5-43C7-8790-471D5E4F8D6E}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{A82770C0-1FF5-43C7-8790-471D5E4F8D6E}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{A82770C0-1FF5-43C7-8790-471D5E4F8D6E}.Release|Any CPU.Build.0 = Release|Any CPU
-		{6359B7FD-5C63-487A-9467-99323C17AA10}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{6359B7FD-5C63-487A-9467-99323C17AA10}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{6359B7FD-5C63-487A-9467-99323C17AA10}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{6359B7FD-5C63-487A-9467-99323C17AA10}.Release|Any CPU.Build.0 = Release|Any CPU
-		{FE2A0AE6-835E-4603-9CE9-C8E25D14C4A0}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{FE2A0AE6-835E-4603-9CE9-C8E25D14C4A0}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{FE2A0AE6-835E-4603-9CE9-C8E25D14C4A0}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{FE2A0AE6-835E-4603-9CE9-C8E25D14C4A0}.Release|Any CPU.Build.0 = Release|Any CPU
-		{93D3B3B5-6850-461C-9A08-A78D2921F86F}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{93D3B3B5-6850-461C-9A08-A78D2921F86F}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{93D3B3B5-6850-461C-9A08-A78D2921F86F}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{93D3B3B5-6850-461C-9A08-A78D2921F86F}.Release|Any CPU.Build.0 = Release|Any CPU
-		{2833FDA8-ECA0-439C-97E4-620AB9EC45AA}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{2833FDA8-ECA0-439C-97E4-620AB9EC45AA}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{2833FDA8-ECA0-439C-97E4-620AB9EC45AA}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{2833FDA8-ECA0-439C-97E4-620AB9EC45AA}.Release|Any CPU.Build.0 = Release|Any CPU
-		{60116E14-11A3-47DF-B730-8A28ABD9B7AF}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{60116E14-11A3-47DF-B730-8A28ABD9B7AF}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{60116E14-11A3-47DF-B730-8A28ABD9B7AF}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{60116E14-11A3-47DF-B730-8A28ABD9B7AF}.Release|Any CPU.Build.0 = Release|Any CPU
-		{CA6A4A5A-CFDE-440B-898E-FF6FBA405540}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{CA6A4A5A-CFDE-440B-898E-FF6FBA405540}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{CA6A4A5A-CFDE-440B-898E-FF6FBA405540}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{CA6A4A5A-CFDE-440B-898E-FF6FBA405540}.Release|Any CPU.Build.0 = Release|Any CPU
-		{9C81E66B-5DFE-4130-982E-64EF8D7F6A60}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{9C81E66B-5DFE-4130-982E-64EF8D7F6A60}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{9C81E66B-5DFE-4130-982E-64EF8D7F6A60}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{9C81E66B-5DFE-4130-982E-64EF8D7F6A60}.Release|Any CPU.Build.0 = Release|Any CPU
-		{BE21907B-A4C1-41D7-A2EF-5C73A33090A0}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{BE21907B-A4C1-41D7-A2EF-5C73A33090A0}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{BE21907B-A4C1-41D7-A2EF-5C73A33090A0}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{BE21907B-A4C1-41D7-A2EF-5C73A33090A0}.Release|Any CPU.Build.0 = Release|Any CPU
-		{F6AD3FE2-3C82-44E8-A694-C4C447EB2F10}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{F6AD3FE2-3C82-44E8-A694-C4C447EB2F10}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{F6AD3FE2-3C82-44E8-A694-C4C447EB2F10}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{F6AD3FE2-3C82-44E8-A694-C4C447EB2F10}.Release|Any CPU.Build.0 = Release|Any CPU
-		{41DD903C-CA88-4761-831B-978EC793508F}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{41DD903C-CA88-4761-831B-978EC793508F}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{41DD903C-CA88-4761-831B-978EC793508F}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{41DD903C-CA88-4761-831B-978EC793508F}.Release|Any CPU.Build.0 = Release|Any CPU
-		{93B2E07F-A41D-42DC-AF5D-47048761DFA9}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{93B2E07F-A41D-42DC-AF5D-47048761DFA9}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{93B2E07F-A41D-42DC-AF5D-47048761DFA9}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{93B2E07F-A41D-42DC-AF5D-47048761DFA9}.Release|Any CPU.Build.0 = Release|Any CPU
-		{48A0431B-9EFA-46DA-9AA9-D6552A7DA109}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{48A0431B-9EFA-46DA-9AA9-D6552A7DA109}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{48A0431B-9EFA-46DA-9AA9-D6552A7DA109}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{48A0431B-9EFA-46DA-9AA9-D6552A7DA109}.Release|Any CPU.Build.0 = Release|Any CPU
-		{A2C5B6FE-A5B4-4419-A1FC-3F977DE24D2B}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{A2C5B6FE-A5B4-4419-A1FC-3F977DE24D2B}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{A2C5B6FE-A5B4-4419-A1FC-3F977DE24D2B}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{A2C5B6FE-A5B4-4419-A1FC-3F977DE24D2B}.Release|Any CPU.Build.0 = Release|Any CPU
-		{D11D17B0-74DB-43B2-B5AC-7F86E0ACEFCD}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{D11D17B0-74DB-43B2-B5AC-7F86E0ACEFCD}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{D11D17B0-74DB-43B2-B5AC-7F86E0ACEFCD}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{D11D17B0-74DB-43B2-B5AC-7F86E0ACEFCD}.Release|Any CPU.Build.0 = Release|Any CPU
-		{C37026D9-6525-4128-A4A1-9E3E2C195737}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{C37026D9-6525-4128-A4A1-9E3E2C195737}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{C37026D9-6525-4128-A4A1-9E3E2C195737}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{C37026D9-6525-4128-A4A1-9E3E2C195737}.Release|Any CPU.Build.0 = Release|Any CPU
-		{2F4DFABA-B031-4164-A178-25F0753C9971}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{2F4DFABA-B031-4164-A178-25F0753C9971}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{2F4DFABA-B031-4164-A178-25F0753C9971}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{2F4DFABA-B031-4164-A178-25F0753C9971}.Release|Any CPU.Build.0 = Release|Any CPU
-		{77CDBBF7-895B-44E1-8C86-05D81286BC3A}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{77CDBBF7-895B-44E1-8C86-05D81286BC3A}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{77CDBBF7-895B-44E1-8C86-05D81286BC3A}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{77CDBBF7-895B-44E1-8C86-05D81286BC3A}.Release|Any CPU.Build.0 = Release|Any CPU
-		{DBE6C4AF-4D79-44BB-94B5-C57FEC8B4E69}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{DBE6C4AF-4D79-44BB-94B5-C57FEC8B4E69}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{DBE6C4AF-4D79-44BB-94B5-C57FEC8B4E69}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{DBE6C4AF-4D79-44BB-94B5-C57FEC8B4E69}.Release|Any CPU.Build.0 = Release|Any CPU
-		{2607F3CC-3AFE-4968-B028-4F502B9F6A28}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{2607F3CC-3AFE-4968-B028-4F502B9F6A28}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{2607F3CC-3AFE-4968-B028-4F502B9F6A28}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{2607F3CC-3AFE-4968-B028-4F502B9F6A28}.Release|Any CPU.Build.0 = Release|Any CPU
-		{60AE14C4-C54C-419D-AFF8-D7E49901D42B}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{60AE14C4-C54C-419D-AFF8-D7E49901D42B}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{60AE14C4-C54C-419D-AFF8-D7E49901D42B}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{60AE14C4-C54C-419D-AFF8-D7E49901D42B}.Release|Any CPU.Build.0 = Release|Any CPU
-		{17025461-E4B9-4D4A-AD74-AF1C355E61BC}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{17025461-E4B9-4D4A-AD74-AF1C355E61BC}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{17025461-E4B9-4D4A-AD74-AF1C355E61BC}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{17025461-E4B9-4D4A-AD74-AF1C355E61BC}.Release|Any CPU.Build.0 = Release|Any CPU
-		{279E5DCA-3CD6-4C66-9D5F-475FDE96F3B8}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{279E5DCA-3CD6-4C66-9D5F-475FDE96F3B8}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{279E5DCA-3CD6-4C66-9D5F-475FDE96F3B8}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{279E5DCA-3CD6-4C66-9D5F-475FDE96F3B8}.Release|Any CPU.Build.0 = Release|Any CPU
-		{CAA66039-6747-4516-ADBA-F3D4C349E9EA}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{CAA66039-6747-4516-ADBA-F3D4C349E9EA}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{CAA66039-6747-4516-ADBA-F3D4C349E9EA}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{CAA66039-6747-4516-ADBA-F3D4C349E9EA}.Release|Any CPU.Build.0 = Release|Any CPU
-		{8BCC6F49-CF4F-40DA-8EFC-D232C7984ABC}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{8BCC6F49-CF4F-40DA-8EFC-D232C7984ABC}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{8BCC6F49-CF4F-40DA-8EFC-D232C7984ABC}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{8BCC6F49-CF4F-40DA-8EFC-D232C7984ABC}.Release|Any CPU.Build.0 = Release|Any CPU
-		{34714FAD-A226-432E-9083-6BCF79D71873}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{34714FAD-A226-432E-9083-6BCF79D71873}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{34714FAD-A226-432E-9083-6BCF79D71873}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{34714FAD-A226-432E-9083-6BCF79D71873}.Release|Any CPU.Build.0 = Release|Any CPU
-		{27CFE39F-3F60-47E0-9281-12CB13C7B91E}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{27CFE39F-3F60-47E0-9281-12CB13C7B91E}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{27CFE39F-3F60-47E0-9281-12CB13C7B91E}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{27CFE39F-3F60-47E0-9281-12CB13C7B91E}.Release|Any CPU.Build.0 = Release|Any CPU
-		{DBA74878-65BF-4EE7-925A-67AF395F7D11}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{DBA74878-65BF-4EE7-925A-67AF395F7D11}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{DBA74878-65BF-4EE7-925A-67AF395F7D11}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{DBA74878-65BF-4EE7-925A-67AF395F7D11}.Release|Any CPU.Build.0 = Release|Any CPU
-		{B3419F35-A31F-4CAA-A606-034D5DB669A2}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{B3419F35-A31F-4CAA-A606-034D5DB669A2}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{B3419F35-A31F-4CAA-A606-034D5DB669A2}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{B3419F35-A31F-4CAA-A606-034D5DB669A2}.Release|Any CPU.Build.0 = Release|Any CPU
-		{4A184EC4-8BAB-498F-ABC6-300C70BF8240}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{4A184EC4-8BAB-498F-ABC6-300C70BF8240}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{4A184EC4-8BAB-498F-ABC6-300C70BF8240}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{4A184EC4-8BAB-498F-ABC6-300C70BF8240}.Release|Any CPU.Build.0 = Release|Any CPU
-		{CA5D66E2-7244-4E72-AFB6-58A826A30B74}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{CA5D66E2-7244-4E72-AFB6-58A826A30B74}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{CA5D66E2-7244-4E72-AFB6-58A826A30B74}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{CA5D66E2-7244-4E72-AFB6-58A826A30B74}.Release|Any CPU.Build.0 = Release|Any CPU
-		{35E90097-976B-4FF5-B55F-2F51561D7A33}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{35E90097-976B-4FF5-B55F-2F51561D7A33}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{35E90097-976B-4FF5-B55F-2F51561D7A33}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{35E90097-976B-4FF5-B55F-2F51561D7A33}.Release|Any CPU.Build.0 = Release|Any CPU
-		{17CE999F-F3D1-48B4-A18F-8BA050C3A4AD}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{17CE999F-F3D1-48B4-A18F-8BA050C3A4AD}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{17CE999F-F3D1-48B4-A18F-8BA050C3A4AD}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{17CE999F-F3D1-48B4-A18F-8BA050C3A4AD}.Release|Any CPU.Build.0 = Release|Any CPU
-		{ED8534D1-3136-4915-8071-5547E8D84DC3}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{ED8534D1-3136-4915-8071-5547E8D84DC3}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{ED8534D1-3136-4915-8071-5547E8D84DC3}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{ED8534D1-3136-4915-8071-5547E8D84DC3}.Release|Any CPU.Build.0 = Release|Any CPU
-		{48FAB979-8DA5-492E-8B3F-5DBBE82F659A}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{48FAB979-8DA5-492E-8B3F-5DBBE82F659A}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{48FAB979-8DA5-492E-8B3F-5DBBE82F659A}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{48FAB979-8DA5-492E-8B3F-5DBBE82F659A}.Release|Any CPU.Build.0 = Release|Any CPU
-		{0F1BB08E-BB6C-43E0-A7DF-1D6A03DA5DC7}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{0F1BB08E-BB6C-43E0-A7DF-1D6A03DA5DC7}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{0F1BB08E-BB6C-43E0-A7DF-1D6A03DA5DC7}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{0F1BB08E-BB6C-43E0-A7DF-1D6A03DA5DC7}.Release|Any CPU.Build.0 = Release|Any CPU
-		{72C4FA49-E553-4B39-825A-8C4EA6CE93E2}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{72C4FA49-E553-4B39-825A-8C4EA6CE93E2}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{72C4FA49-E553-4B39-825A-8C4EA6CE93E2}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{72C4FA49-E553-4B39-825A-8C4EA6CE93E2}.Release|Any CPU.Build.0 = Release|Any CPU
-		{462B0201-1C26-4951-97C9-722C2A58EF8C}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{462B0201-1C26-4951-97C9-722C2A58EF8C}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{462B0201-1C26-4951-97C9-722C2A58EF8C}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{462B0201-1C26-4951-97C9-722C2A58EF8C}.Release|Any CPU.Build.0 = Release|Any CPU
-		{DC068986-7549-4B75-8EFC-A9958FD5CF88}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{DC068986-7549-4B75-8EFC-A9958FD5CF88}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{DC068986-7549-4B75-8EFC-A9958FD5CF88}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{DC068986-7549-4B75-8EFC-A9958FD5CF88}.Release|Any CPU.Build.0 = Release|Any CPU
-		{1FF35C23-C128-4C95-B3F8-67B1B4C51E4D}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{1FF35C23-C128-4C95-B3F8-67B1B4C51E4D}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{1FF35C23-C128-4C95-B3F8-67B1B4C51E4D}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{1FF35C23-C128-4C95-B3F8-67B1B4C51E4D}.Release|Any CPU.Build.0 = Release|Any CPU
-		{10930CFD-EDF9-4486-B0A3-49230B5A6798}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{10930CFD-EDF9-4486-B0A3-49230B5A6798}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{10930CFD-EDF9-4486-B0A3-49230B5A6798}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{10930CFD-EDF9-4486-B0A3-49230B5A6798}.Release|Any CPU.Build.0 = Release|Any CPU
-		{100CF515-8291-45FF-9FFD-2A9064FECC72}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{100CF515-8291-45FF-9FFD-2A9064FECC72}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{100CF515-8291-45FF-9FFD-2A9064FECC72}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{100CF515-8291-45FF-9FFD-2A9064FECC72}.Release|Any CPU.Build.0 = Release|Any CPU
-		{9DCE14DA-3DFB-48DE-A3CC-A02C3465973C}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{9DCE14DA-3DFB-48DE-A3CC-A02C3465973C}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{9DCE14DA-3DFB-48DE-A3CC-A02C3465973C}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{9DCE14DA-3DFB-48DE-A3CC-A02C3465973C}.Release|Any CPU.Build.0 = Release|Any CPU
-		{3CF3861E-EB1B-4FA6-9355-372A9816DF6B}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{3CF3861E-EB1B-4FA6-9355-372A9816DF6B}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{3CF3861E-EB1B-4FA6-9355-372A9816DF6B}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{3CF3861E-EB1B-4FA6-9355-372A9816DF6B}.Release|Any CPU.Build.0 = Release|Any CPU
-		{7E9D98E7-733C-4D6B-A5AC-087D588A40ED}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{7E9D98E7-733C-4D6B-A5AC-087D588A40ED}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{7E9D98E7-733C-4D6B-A5AC-087D588A40ED}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{7E9D98E7-733C-4D6B-A5AC-087D588A40ED}.Release|Any CPU.Build.0 = Release|Any CPU
-		{8A41B37E-0732-4F28-B214-A44233B447FE}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{8A41B37E-0732-4F28-B214-A44233B447FE}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{8A41B37E-0732-4F28-B214-A44233B447FE}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{8A41B37E-0732-4F28-B214-A44233B447FE}.Release|Any CPU.Build.0 = Release|Any CPU
-		{BCB42780-C559-40B6-8C4A-85EBC464AAA8}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{BCB42780-C559-40B6-8C4A-85EBC464AAA8}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{BCB42780-C559-40B6-8C4A-85EBC464AAA8}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{BCB42780-C559-40B6-8C4A-85EBC464AAA8}.Release|Any CPU.Build.0 = Release|Any CPU
-		{A7D0995D-0516-4975-ABBD-EB93E1B79292}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{A7D0995D-0516-4975-ABBD-EB93E1B79292}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{A7D0995D-0516-4975-ABBD-EB93E1B79292}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{A7D0995D-0516-4975-ABBD-EB93E1B79292}.Release|Any CPU.Build.0 = Release|Any CPU
-		{9164E0BA-0846-4839-BA0F-C25F5FBE056C}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{9164E0BA-0846-4839-BA0F-C25F5FBE056C}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{9164E0BA-0846-4839-BA0F-C25F5FBE056C}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{9164E0BA-0846-4839-BA0F-C25F5FBE056C}.Release|Any CPU.Build.0 = Release|Any CPU
-		{29B9F157-3733-471E-A11E-A5FF3C6D1348}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{29B9F157-3733-471E-A11E-A5FF3C6D1348}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{29B9F157-3733-471E-A11E-A5FF3C6D1348}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{29B9F157-3733-471E-A11E-A5FF3C6D1348}.Release|Any CPU.Build.0 = Release|Any CPU
-		{60763BAA-C963-4858-8DA1-78DB92428865}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{60763BAA-C963-4858-8DA1-78DB92428865}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{60763BAA-C963-4858-8DA1-78DB92428865}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{60763BAA-C963-4858-8DA1-78DB92428865}.Release|Any CPU.Build.0 = Release|Any CPU
-		{1B30B69C-A4E3-4660-9CA8-140D0C34B4A5}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{1B30B69C-A4E3-4660-9CA8-140D0C34B4A5}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{1B30B69C-A4E3-4660-9CA8-140D0C34B4A5}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{1B30B69C-A4E3-4660-9CA8-140D0C34B4A5}.Release|Any CPU.Build.0 = Release|Any CPU
-		{BCA498E6-22C7-4E3F-8862-A7FAA06652D1}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{BCA498E6-22C7-4E3F-8862-A7FAA06652D1}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{BCA498E6-22C7-4E3F-8862-A7FAA06652D1}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{BCA498E6-22C7-4E3F-8862-A7FAA06652D1}.Release|Any CPU.Build.0 = Release|Any CPU
-		{DFC9B46A-BFA7-407D-B872-7104C78A0787}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{DFC9B46A-BFA7-407D-B872-7104C78A0787}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{DFC9B46A-BFA7-407D-B872-7104C78A0787}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{DFC9B46A-BFA7-407D-B872-7104C78A0787}.Release|Any CPU.Build.0 = Release|Any CPU
-		{8C743361-B796-4A92-BD69-3B5DD734BA6F}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{8C743361-B796-4A92-BD69-3B5DD734BA6F}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{8C743361-B796-4A92-BD69-3B5DD734BA6F}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{8C743361-B796-4A92-BD69-3B5DD734BA6F}.Release|Any CPU.Build.0 = Release|Any CPU
-		{16FEFD31-B0D6-4291-B620-F902A16F39DC}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{16FEFD31-B0D6-4291-B620-F902A16F39DC}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{16FEFD31-B0D6-4291-B620-F902A16F39DC}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{16FEFD31-B0D6-4291-B620-F902A16F39DC}.Release|Any CPU.Build.0 = Release|Any CPU
-		{573C617F-6BB2-403A-AD87-E00A7FD537F0}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{573C617F-6BB2-403A-AD87-E00A7FD537F0}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{573C617F-6BB2-403A-AD87-E00A7FD537F0}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{573C617F-6BB2-403A-AD87-E00A7FD537F0}.Release|Any CPU.Build.0 = Release|Any CPU
-		{F422398C-72CD-43EA-AC8E-E0DBD08E5563}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{F422398C-72CD-43EA-AC8E-E0DBD08E5563}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{F422398C-72CD-43EA-AC8E-E0DBD08E5563}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{F422398C-72CD-43EA-AC8E-E0DBD08E5563}.Release|Any CPU.Build.0 = Release|Any CPU
-		{8CE782A2-7374-4916-9C69-1F87E51A64A9}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{8CE782A2-7374-4916-9C69-1F87E51A64A9}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{8CE782A2-7374-4916-9C69-1F87E51A64A9}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{8CE782A2-7374-4916-9C69-1F87E51A64A9}.Release|Any CPU.Build.0 = Release|Any CPU
-		{4A93E1A2-B61E-31B2-33F2-478156A9B5E7}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{4A93E1A2-B61E-31B2-33F2-478156A9B5E7}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{4A93E1A2-B61E-31B2-33F2-478156A9B5E7}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{4A93E1A2-B61E-31B2-33F2-478156A9B5E7}.Release|Any CPU.Build.0 = Release|Any CPU
-		{53EBA540-F6CF-0715-1F62-241A53F537EC}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{53EBA540-F6CF-0715-1F62-241A53F537EC}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{53EBA540-F6CF-0715-1F62-241A53F537EC}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{53EBA540-F6CF-0715-1F62-241A53F537EC}.Release|Any CPU.Build.0 = Release|Any CPU
-		{FB4ED3AA-A12E-4192-861F-4B025876AA0F}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{FB4ED3AA-A12E-4192-861F-4B025876AA0F}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{FB4ED3AA-A12E-4192-861F-4B025876AA0F}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{FB4ED3AA-A12E-4192-861F-4B025876AA0F}.Release|Any CPU.Build.0 = Release|Any CPU
-		{A85AA656-6DB6-4A0B-AA80-CBB4058B3DDB}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{A85AA656-6DB6-4A0B-AA80-CBB4058B3DDB}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{A85AA656-6DB6-4A0B-AA80-CBB4058B3DDB}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{A85AA656-6DB6-4A0B-AA80-CBB4058B3DDB}.Release|Any CPU.Build.0 = Release|Any CPU
-		{82881535-7E40-80D9-F086-A3847775F2E7}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{82881535-7E40-80D9-F086-A3847775F2E7}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{82881535-7E40-80D9-F086-A3847775F2E7}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{82881535-7E40-80D9-F086-A3847775F2E7}.Release|Any CPU.Build.0 = Release|Any CPU
-		{7BA0E74E-798E-4399-2EDE-A23BD5DA78CA}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{7BA0E74E-798E-4399-2EDE-A23BD5DA78CA}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{7BA0E74E-798E-4399-2EDE-A23BD5DA78CA}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{7BA0E74E-798E-4399-2EDE-A23BD5DA78CA}.Release|Any CPU.Build.0 = Release|Any CPU
-		{2C0DFAC0-5D58-D172-ECE4-CBB78AD03435}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{2C0DFAC0-5D58-D172-ECE4-CBB78AD03435}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{2C0DFAC0-5D58-D172-ECE4-CBB78AD03435}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{2C0DFAC0-5D58-D172-ECE4-CBB78AD03435}.Release|Any CPU.Build.0 = Release|Any CPU
-		{E6C0466E-BE8D-C04F-149A-FD98438F1413}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{E6C0466E-BE8D-C04F-149A-FD98438F1413}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{E6C0466E-BE8D-C04F-149A-FD98438F1413}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{E6C0466E-BE8D-C04F-149A-FD98438F1413}.Release|Any CPU.Build.0 = Release|Any CPU
-		{F608D3A3-125B-CD88-1D51-8714ED142029}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{F608D3A3-125B-CD88-1D51-8714ED142029}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{F608D3A3-125B-CD88-1D51-8714ED142029}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{F608D3A3-125B-CD88-1D51-8714ED142029}.Release|Any CPU.Build.0 = Release|Any CPU
-		{E5DE7057-7304-439A-94D7-D1609CC40631}.Debug|Any CPU.ActiveCfg = Debug|Any CPU
-		{E5DE7057-7304-439A-94D7-D1609CC40631}.Debug|Any CPU.Build.0 = Debug|Any CPU
-		{E5DE7057-7304-439A-94D7-D1609CC40631}.Release|Any CPU.ActiveCfg = Release|Any CPU
-		{E5DE7057-7304-439A-94D7-D1609CC40631}.Release|Any CPU.Build.0 = Release|Any CPU
-	EndGlobalSection
-	GlobalSection(SolutionProperties) = preSolution
-		HideSolutionNode = FALSE
-	EndGlobalSection
-	GlobalSection(NestedProjects) = preSolution
-		{24088844-2107-4DB2-8F3F-CBCA94FC4B28} = {FF8B1B72-55A1-4FFE-809E-7B79323ED8D0}
-		{98BA6D2C-1F3D-4636-8E1D-D4932B7A253D} = {24088844-2107-4DB2-8F3F-CBCA94FC4B28}
-		{5D153CAA-80C2-4551-9549-6C406FCEEFB1} = {24088844-2107-4DB2-8F3F-CBCA94FC4B28}
-		{E48AC786-E150-4F41-9A16-32F02E4493D8} = {FF8B1B72-55A1-4FFE-809E-7B79323ED8D0}
-		{7252D9E3-267D-442C-96BC-C73AEF3241D6} = {E48AC786-E150-4F41-9A16-32F02E4493D8}
-		{DF131865-84EE-4540-8112-E88ACEBDEA09} = {E48AC786-E150-4F41-9A16-32F02E4493D8}
-		{33D3029D-E653-4929-BB31-C714178C4BEE} = {A9596292-7E67-4566-9096-143DDAA4E8D8}
-		{E374A3A6-C364-4890-B315-D60F5C682B6E} = {FF8B1B72-55A1-4FFE-809E-7B79323ED8D0}
-		{1CEB5743-70BF-475E-91BC-0AEBD63835B7} = {BB874DF1-44FE-415A-B634-A6B829107890}
-		{599833DC-EC5A-40CA-B5CF-DEF719548EEF} = {BB874DF1-44FE-415A-B634-A6B829107890}
-		{0A4A76DD-FEE1-4D04-926B-38E1A24A7ED2} = {BB874DF1-44FE-415A-B634-A6B829107890}
-		{FE0DF239-0D81-46CA-9277-3342009E83F9} = {929A3EDE-893B-4801-82BA-01FD947291CB}
-		{A82770C0-1FF5-43C7-8790-471D5E4F8D6E} = {92F8E9A2-903E-4025-99BC-7DC478D5466D}
-		{BB874DF1-44FE-415A-B634-A6B829107890} = {A9596292-7E67-4566-9096-143DDAA4E8D8}
-		{FF69998C-C661-4EF0-804B-845675B3602E} = {A9596292-7E67-4566-9096-143DDAA4E8D8}
-		{C9F82701-0E0F-4E61-B05B-AE387E7631F6} = {FF69998C-C661-4EF0-804B-845675B3602E}
-		{6359B7FD-5C63-487A-9467-99323C17AA10} = {FF69998C-C661-4EF0-804B-845675B3602E}
-		{FE2A0AE6-835E-4603-9CE9-C8E25D14C4A0} = {FF69998C-C661-4EF0-804B-845675B3602E}
-		{93D3B3B5-6850-461C-9A08-A78D2921F86F} = {FF69998C-C661-4EF0-804B-845675B3602E}
-		{2833FDA8-ECA0-439C-97E4-620AB9EC45AA} = {C9F82701-0E0F-4E61-B05B-AE387E7631F6}
-		{60116E14-11A3-47DF-B730-8A28ABD9B7AF} = {C9F82701-0E0F-4E61-B05B-AE387E7631F6}
-		{CA6A4A5A-CFDE-440B-898E-FF6FBA405540} = {C9F82701-0E0F-4E61-B05B-AE387E7631F6}
-		{9C81E66B-5DFE-4130-982E-64EF8D7F6A60} = {C9F82701-0E0F-4E61-B05B-AE387E7631F6}
-		{BE21907B-A4C1-41D7-A2EF-5C73A33090A0} = {C9F82701-0E0F-4E61-B05B-AE387E7631F6}
-		{F6AD3FE2-3C82-44E8-A694-C4C447EB2F10} = {C9F82701-0E0F-4E61-B05B-AE387E7631F6}
-		{41DD903C-CA88-4761-831B-978EC793508F} = {C9F82701-0E0F-4E61-B05B-AE387E7631F6}
-		{93B2E07F-A41D-42DC-AF5D-47048761DFA9} = {C9F82701-0E0F-4E61-B05B-AE387E7631F6}
-		{48A0431B-9EFA-46DA-9AA9-D6552A7DA109} = {C9F82701-0E0F-4E61-B05B-AE387E7631F6}
-		{A2C5B6FE-A5B4-4419-A1FC-3F977DE24D2B} = {C9F82701-0E0F-4E61-B05B-AE387E7631F6}
-		{D11D17B0-74DB-43B2-B5AC-7F86E0ACEFCD} = {C9F82701-0E0F-4E61-B05B-AE387E7631F6}
-		{C37026D9-6525-4128-A4A1-9E3E2C195737} = {C9F82701-0E0F-4E61-B05B-AE387E7631F6}
-		{2F4DFABA-B031-4164-A178-25F0753C9971} = {C9F82701-0E0F-4E61-B05B-AE387E7631F6}
-		{77CDBBF7-895B-44E1-8C86-05D81286BC3A} = {C9F82701-0E0F-4E61-B05B-AE387E7631F6}
-		{DBE6C4AF-4D79-44BB-94B5-C57FEC8B4E69} = {C9F82701-0E0F-4E61-B05B-AE387E7631F6}
-		{2607F3CC-3AFE-4968-B028-4F502B9F6A28} = {C9F82701-0E0F-4E61-B05B-AE387E7631F6}
-		{60AE14C4-C54C-419D-AFF8-D7E49901D42B} = {C9F82701-0E0F-4E61-B05B-AE387E7631F6}
-		{17025461-E4B9-4D4A-AD74-AF1C355E61BC} = {C9F82701-0E0F-4E61-B05B-AE387E7631F6}
-		{279E5DCA-3CD6-4C66-9D5F-475FDE96F3B8} = {C9F82701-0E0F-4E61-B05B-AE387E7631F6}
-		{CAA66039-6747-4516-ADBA-F3D4C349E9EA} = {C9F82701-0E0F-4E61-B05B-AE387E7631F6}
-		{8BCC6F49-CF4F-40DA-8EFC-D232C7984ABC} = {C9F82701-0E0F-4E61-B05B-AE387E7631F6}
-		{34714FAD-A226-432E-9083-6BCF79D71873} = {C9F82701-0E0F-4E61-B05B-AE387E7631F6}
-		{27CFE39F-3F60-47E0-9281-12CB13C7B91E} = {C9F82701-0E0F-4E61-B05B-AE387E7631F6}
-		{DBA74878-65BF-4EE7-925A-67AF395F7D11} = {C9F82701-0E0F-4E61-B05B-AE387E7631F6}
-		{B3419F35-A31F-4CAA-A606-034D5DB669A2} = {C9F82701-0E0F-4E61-B05B-AE387E7631F6}
-		{4A184EC4-8BAB-498F-ABC6-300C70BF8240} = {C9F82701-0E0F-4E61-B05B-AE387E7631F6}
-		{CA5D66E2-7244-4E72-AFB6-58A826A30B74} = {C9F82701-0E0F-4E61-B05B-AE387E7631F6}
-		{35E90097-976B-4FF5-B55F-2F51561D7A33} = {33D3029D-E653-4929-BB31-C714178C4BEE}
-		{17CE999F-F3D1-48B4-A18F-8BA050C3A4AD} = {33D3029D-E653-4929-BB31-C714178C4BEE}
-		{ED8534D1-3136-4915-8071-5547E8D84DC3} = {E374A3A6-C364-4890-B315-D60F5C682B6E}
-		{A9F9C49E-3CDA-4207-AA53-CC80AF1798FE} = {FE0DF239-0D81-46CA-9277-3342009E83F9}
-		{6AEE1440-FDF0-4729-8196-B24D0E333550} = {FF8B1B72-55A1-4FFE-809E-7B79323ED8D0}
-		{48FAB979-8DA5-492E-8B3F-5DBBE82F659A} = {6AEE1440-FDF0-4729-8196-B24D0E333550}
-		{0F1BB08E-BB6C-43E0-A7DF-1D6A03DA5DC7} = {BB874DF1-44FE-415A-B634-A6B829107890}
-		{E7F15C9C-3928-47AD-8462-64FD29FFCA54} = {FF8B1B72-55A1-4FFE-809E-7B79323ED8D0}
-		{72C4FA49-E553-4B39-825A-8C4EA6CE93E2} = {E7F15C9C-3928-47AD-8462-64FD29FFCA54}
-		{462B0201-1C26-4951-97C9-722C2A58EF8C} = {E7F15C9C-3928-47AD-8462-64FD29FFCA54}
-		{DC068986-7549-4B75-8EFC-A9958FD5CF88} = {E7F15C9C-3928-47AD-8462-64FD29FFCA54}
-		{1FF35C23-C128-4C95-B3F8-67B1B4C51E4D} = {BB874DF1-44FE-415A-B634-A6B829107890}
-		{10930CFD-EDF9-4486-B0A3-49230B5A6798} = {E374A3A6-C364-4890-B315-D60F5C682B6E}
-		{100CF515-8291-45FF-9FFD-2A9064FECC72} = {C9F82701-0E0F-4E61-B05B-AE387E7631F6}
-		{9DCE14DA-3DFB-48DE-A3CC-A02C3465973C} = {33D3029D-E653-4929-BB31-C714178C4BEE}
-		{3CF3861E-EB1B-4FA6-9355-372A9816DF6B} = {FF69998C-C661-4EF0-804B-845675B3602E}
-		{CB0CC552-2017-40C0-934A-C8A3B00EF650} = {A9596292-7E67-4566-9096-143DDAA4E8D8}
-		{7E9D98E7-733C-4D6B-A5AC-087D588A40ED} = {CB0CC552-2017-40C0-934A-C8A3B00EF650}
-		{8A41B37E-0732-4F28-B214-A44233B447FE} = {92F8E9A2-903E-4025-99BC-7DC478D5466D}
-		{BCB42780-C559-40B6-8C4A-85EBC464AAA8} = {FF69998C-C661-4EF0-804B-845675B3602E}
-		{A7D0995D-0516-4975-ABBD-EB93E1B79292} = {C9F82701-0E0F-4E61-B05B-AE387E7631F6}
-		{9164E0BA-0846-4839-BA0F-C25F5FBE056C} = {6AEE1440-FDF0-4729-8196-B24D0E333550}
-		{29B9F157-3733-471E-A11E-A5FF3C6D1348} = {6AEE1440-FDF0-4729-8196-B24D0E333550}
-		{60763BAA-C963-4858-8DA1-78DB92428865} = {6AEE1440-FDF0-4729-8196-B24D0E333550}
-		{1B30B69C-A4E3-4660-9CA8-140D0C34B4A5} = {6AEE1440-FDF0-4729-8196-B24D0E333550}
-		{BCA498E6-22C7-4E3F-8862-A7FAA06652D1} = {6AEE1440-FDF0-4729-8196-B24D0E333550}
-		{DFC9B46A-BFA7-407D-B872-7104C78A0787} = {6AEE1440-FDF0-4729-8196-B24D0E333550}
-		{8C743361-B796-4A92-BD69-3B5DD734BA6F} = {6AEE1440-FDF0-4729-8196-B24D0E333550}
-		{16FEFD31-B0D6-4291-B620-F902A16F39DC} = {BB874DF1-44FE-415A-B634-A6B829107890}
-		{573C617F-6BB2-403A-AD87-E00A7FD537F0} = {BB874DF1-44FE-415A-B634-A6B829107890}
-		{F422398C-72CD-43EA-AC8E-E0DBD08E5563} = {BB874DF1-44FE-415A-B634-A6B829107890}
-		{8CE782A2-7374-4916-9C69-1F87E51A64A9} = {6AEE1440-FDF0-4729-8196-B24D0E333550}
-		{4A93E1A2-B61E-31B2-33F2-478156A9B5E7} = {E7F15C9C-3928-47AD-8462-64FD29FFCA54}
-		{53EBA540-F6CF-0715-1F62-241A53F537EC} = {6AEE1440-FDF0-4729-8196-B24D0E333550}
-		{FB4ED3AA-A12E-4192-861F-4B025876AA0F} = {6AEE1440-FDF0-4729-8196-B24D0E333550}
-		{A85AA656-6DB6-4A0B-AA80-CBB4058B3DDB} = {E7F15C9C-3928-47AD-8462-64FD29FFCA54}
-		{82881535-7E40-80D9-F086-A3847775F2E7} = {24088844-2107-4DB2-8F3F-CBCA94FC4B28}
-		{7BA0E74E-798E-4399-2EDE-A23BD5DA78CA} = {E7F15C9C-3928-47AD-8462-64FD29FFCA54}
-		{2C0DFAC0-5D58-D172-ECE4-CBB78AD03435} = {BB874DF1-44FE-415A-B634-A6B829107890}
-		{E6C0466E-BE8D-C04F-149A-FD98438F1413} = {BB874DF1-44FE-415A-B634-A6B829107890}
-		{F608D3A3-125B-CD88-1D51-8714ED142029} = {6AEE1440-FDF0-4729-8196-B24D0E333550}
-		{E5DE7057-7304-439A-94D7-D1609CC40631} = {BB874DF1-44FE-415A-B634-A6B829107890}
-	EndGlobalSection
-	GlobalSection(ExtensibilityGlobals) = postSolution
-		SolutionGuid = {31E0F4D5-975A-41CC-933E-545B2201FAF9}
-	EndGlobalSection
-EndGlobal
---FILE---
@@ -0,0 +1,137 @@
+<Solution>
+  <Folder Name="/samples/">
+    <Project Path="samples/FxExtensibility/FxExtensibility.csproj" />
+    <Project Path="samples/Playground/Playground.csproj" />
+  </Folder>
+  <Folder Name="/Solution Items/">
+    <File Path=".editorconfig" />
+    <File Path=".gitignore" />
+    <File Path="Directory.Build.props" />
+    <File Path="Directory.Build.targets" />
+    <File Path="Directory.Packages.props" />
+    <File Path="global.json" />
+    <File Path="Nuget.config" />
+  </Folder>
+  <Folder Name="/Solution Items/eng/">
+    <File Path="eng/AfterSolutionBuild.targets" />
+    <File Path="eng/Analyzers.props" />
+    <File Path="eng/Build.props" />
+    <File Path="eng/coverage.config" />
+    <File Path="eng/install-windows-sdk.ps1" />
+    <File Path="eng/verify-nupkgs.ps1" />
+    <File Path="eng/Version.Details.xml" />
+    <File Path="eng/Versions.props" />
+    <File Path="eng/write-release-notes.ps1" />
+  </Folder>
+  <Folder Name="/Solution Items/eng/TestingPlatformRunner/">
+    <File Path="eng/TestingPlatformRunner/TestingPlatform.Runner.targets" />
+    <File Path="eng/TestingPlatformRunner/TestingPlatformRunner.targets" />
+  </Folder>
+  <Folder Name="/src/">
+    <File Path="src/.editorconfig" />
+    <File Path="src/Directory.Build.props" />
+  </Folder>
+  <Folder Name="/src/1 - Platform and Extensions/">
+    <File Path="src/Platform/Directory.Build.props" />
+    <Project Path="src/Platform/Microsoft.Testing.Extensions.AzureDevOpsReport/Microsoft.Testing.Extensions.AzureDevOpsReport.csproj" />
+    <Project Path="src/Platform/Microsoft.Testing.Extensions.CrashDump/Microsoft.Testing.Extensions.CrashDump.csproj" />
+    <Project Path="src/Platform/Microsoft.Testing.Extensions.HangDump/Microsoft.Testing.Extensions.HangDump.csproj" />
+    <Project Path="src/Platform/Microsoft.Testing.Extensions.HotReload/Microsoft.Testing.Extensions.HotReload.csproj" />
+    <Project Path="src/Platform/Microsoft.Testing.Extensions.MSBuild/Microsoft.Testing.Extensions.MSBuild.csproj" />
+    <Project Path="src/Platform/Microsoft.Testing.Extensions.Retry/Microsoft.Testing.Extensions.Retry.csproj" />
+    <Project Path="src/Platform/Microsoft.Testing.Extensions.Telemetry/Microsoft.Testing.Extensions.Telemetry.csproj" />
+    <Project Path="src/Platform/Microsoft.Testing.Extensions.TrxReport.Abstractions/Microsoft.Testing.Extensions.TrxReport.Abstractions.csproj" />
+    <Project Path="src/Platform/Microsoft.Testing.Extensions.TrxReport/Microsoft.Testing.Extensions.TrxReport.csproj" />
+    <Project Path="src/Platform/Microsoft.Testing.Extensions.VSTestBridge/Microsoft.Testing.Extensions.VSTestBridge.csproj" />
+    <Project Path="src/Platform/Microsoft.Testing.Platform.MSBuild/Microsoft.Testing.Platform.MSBuild.csproj" />
+    <Project Path="src/Platform/Microsoft.Testing.Platform/Microsoft.Testing.Platform.csproj" />
+  </Folder>
+  <Folder Name="/src/2 - Adapter/">
+    <Project Path="src/Adapter/MSTest.Engine/MSTest.Engine.csproj" />
+    <Project Path="src/Adapter/MSTest.TestAdapter/MSTest.TestAdapter.csproj" />
+    <Project Path="src/Adapter/MSTestAdapter.PlatformServices/MSTestAdapter.PlatformServices.csproj" />
+  </Folder>
+  <Folder Name="/src/3 - TestFramework/">
+    <Project Path="src/TestFramework/TestFramework.Extensions/TestFramework.Extensions.csproj" />
+    <Project Path="src/TestFramework/TestFramework/TestFramework.csproj" />
+  </Folder>
+  <Folder Name="/src/4 - Analyzers/">
+    <Project Path="src/Analyzers/MSTest.Analyzers.CodeFixes/MSTest.Analyzers.CodeFixes.csproj" />
+    <Project Path="src/Analyzers/MSTest.Analyzers.Package/MSTest.Analyzers.Package.csproj">
+      <BuildDependency Project="src/Analyzers/MSTest.GlobalConfigsGenerator/MSTest.GlobalConfigsGenerator.csproj" />
+    </Project>
+    <Project Path="src/Analyzers/MSTest.Analyzers/MSTest.Analyzers.csproj" />
+    <Project Path="src/Analyzers/MSTest.GlobalConfigsGenerator/MSTest.GlobalConfigsGenerator.csproj" />
+    <Project Path="src/Analyzers/MSTest.Internal.Analyzers/MSTest.Internal.Analyzers.csproj" />
+    <Project Path="src/Analyzers/MSTest.SourceGeneration/MSTest.SourceGeneration.csproj" />
+  </Folder>
+  <Folder Name="/src/5 - Package/">
+    <Project Path="src/Package/MSTest.Sdk/MSTest.Sdk.csproj" />
+    <Project Path="src/Package/MSTest/MSTest.csproj" />
+  </Folder>
+  <Folder Name="/test/">
+    <File Path="test/.editorconfig" />
+    <File Path="test/Directory.Build.props" />
+    <File Path="test/Directory.Build.targets" />
+  </Folder>
+  <Folder Name="/test/IntegrationTests/">
+    <Project Path="test/IntegrationTests/Microsoft.Testing.Platform.Acceptance.IntegrationTests/Microsoft.Testing.Platform.Acceptance.IntegrationTests.csproj" />
+    <Project Path="test/IntegrationTests/MSTest.Acceptance.IntegrationTests/MSTest.Acceptance.IntegrationTests.csproj" />
+    <Project Path="test/IntegrationTests/MSTest.IntegrationTests/MSTest.IntegrationTests.csproj" />
+    <Project Path="test/IntegrationTests/MSTest.VstestConsoleWrapper.IntegrationTests/MSTest.VstestConsoleWrapper.IntegrationTests.csproj" />
+    <Project Path="test/IntegrationTests/PlatformServices.Desktop.IntegrationTests/PlatformServices.Desktop.IntegrationTests.csproj" />
+  </Folder>
+  <Folder Name="/test/IntegrationTests/TestAssets/">
+    <File Path="test/IntegrationTests/TestAssets/Directory.Build.targets" />
+    <Project Path="test/IntegrationTests/TestAssets/ClsTestProject/ClsTestProject.csproj" />
+    <Project Path="test/IntegrationTests/TestAssets/DataRowTestProject/DataRowTestProject.csproj" />
+    <Project Path="test/IntegrationTests/TestAssets/DataSourceTestProject/DataSourceTestProject.csproj" />
+    <Project Path="test/IntegrationTests/TestAssets/DeploymentTestProject.Never/DeploymentTestProject.Never.csproj" />
+    <Project Path="test/IntegrationTests/TestAssets/DeploymentTestProject.PreserveNewest/DeploymentTestProject.PreserveNewest.csproj" />
+    <Project Path="test/IntegrationTests/TestAssets/DesktopTestProjectx64Debug/DesktopTestProjectx64Debug.csproj" />
+    <Project Path="test/IntegrationTests/TestAssets/DesktopTestProjectx64Release/DesktopTestProjectx64Release.csproj" />
+    <Project Path="test/IntegrationTests/TestAssets/DesktopTestProjectx86Debug/DesktopTestProjectx86Debug.csproj" />
+    <Project Path="test/IntegrationTests/TestAssets/DesktopTestProjectx86Release/DesktopTestProjectx86Release.csproj" />
+    <Project Path="test/IntegrationTests/TestAssets/DiscoverInternalsProject/DiscoverInternalsProject.csproj" />
+    <Project Path="test/IntegrationTests/TestAssets/DoNotParallelizeTestProject/DoNotParallelizeTestProject.csproj" />
+    <Project Path="test/IntegrationTests/TestAssets/DynamicDataTestProject/DynamicDataTestProject.csproj" />
+    <Project Path="test/IntegrationTests/TestAssets/FixturesTestProject/FixturesTestProject.csproj" />
+    <Project Path="test/IntegrationTests/TestAssets/FSharpTestProject/FSharpTestProject.fsproj" />
+    <Project Path="test/IntegrationTests/TestAssets/FxExtensibilityTestProject/FxExtensibilityTestProject.csproj" />
+    <Project Path="test/IntegrationTests/TestAssets/HierarchyProject/HierarchyProject.csproj" />
+    <Project Path="test/IntegrationTests/TestAssets/LibProjectReferencedByDataSourceTest/LibProjectReferencedByDataSourceTest.csproj" />
+    <Project Path="test/IntegrationTests/TestAssets/OutputTestProject/OutputTestProject.csproj" />
+    <Project Path="test/IntegrationTests/TestAssets/ParallelTestClass/ParallelClassesTestProject.csproj" />
+    <Project Path="test/IntegrationTests/TestAssets/ParallelTestMethods/ParallelMethodsTestProject.csproj" />
+    <Project Path="test/IntegrationTests/TestAssets/SampleFrameworkExtensions/SampleFrameworkExtensions.csproj" />
+    <Project Path="test/IntegrationTests/TestAssets/SampleProjectForAssemblyResolution/SampleProjectForAssemblyResolution.csproj" />
+    <Project Path="test/IntegrationTests/TestAssets/SuiteLifeCycleTestProject/SuiteLifeCycleTestProject.csproj" />
+    <Project Path="test/IntegrationTests/TestAssets/TestIdProject.DefaultStrategy/TestIdProject.DefaultStrategy.csproj" />
+    <Project Path="test/IntegrationTests/TestAssets/TestIdProject.DisplayNameStrategy/TestIdProject.DisplayNameStrategy.csproj" />
+    <Project Path="test/IntegrationTests/TestAssets/TestIdProject.FullyQualifiedTestStrategy/TestIdProject.FullyQualifiedStrategy.csproj" />
+    <Project Path="test/IntegrationTests/TestAssets/TestIdProject.LegacyStrategy/TestIdProject.LegacyStrategy.csproj" />
+    <Project Path="test/IntegrationTests/TestAssets/TestProject/TestProjectForDiscovery.csproj" />
+    <Project Path="test/IntegrationTests/TestAssets/TimeoutTestProject/TimeoutTestProject.csproj" />
+  </Folder>
+  <Folder Name="/test/Performance/">
+    <Project Path="test/Performance/MSTest.Performance.Runner/MSTest.Performance.Runner.csproj" />
+  </Folder>
+  <Folder Name="/test/TestUtilities/">
+    <Project Path="test/Utilities/Automation.CLI/Automation.CLI.csproj" />
+    <Project Path="test/Utilities/Microsoft.Testing.TestInfrastructure/Microsoft.Testing.TestInfrastructure.csproj" />
+    <Project Path="test/Utilities/TestFramework.ForTestingMSTest/TestFramework.ForTestingMSTest.csproj" />
+  </Folder>
+  <Folder Name="/test/UnitTests/">
+    <Project Path="test/UnitTests/Microsoft.Testing.Extensions.UnitTests/Microsoft.Testing.Extensions.UnitTests.csproj" />
+    <Project Path="test/UnitTests/Microsoft.Testing.Extensions.VSTestBridge.UnitTests/Microsoft.Testing.Extensions.VSTestBridge.UnitTests.csproj" />
+    <Project Path="test/UnitTests/Microsoft.Testing.Platform.MSBuild.UnitTests/Microsoft.Testing.Platform.MSBuild.UnitTests.csproj" />
+    <Project Path="test/UnitTests/Microsoft.Testing.Platform.UnitTests/Microsoft.Testing.Platform.UnitTests.csproj" />
+    <Project Path="test/UnitTests/MSTest.Analyzers.UnitTests/MSTest.Analyzers.UnitTests.csproj" />
+    <Project Path="test/UnitTests/MSTest.Engine.UnitTests/MSTest.Engine.UnitTests.csproj" />
+    <Project Path="test/UnitTests/MSTest.SelfRealExamples.UnitTests/MSTest.SelfRealExamples.UnitTests.csproj" />
+    <Project Path="test/UnitTests/MSTest.SourceGeneration.UnitTests/MSTest.SourceGeneration.UnitTests.csproj" />
+    <Project Path="test/UnitTests/MSTestAdapter.PlatformServices.UnitTests/MSTestAdapter.PlatformServices.UnitTests.csproj" />
+    <Project Path="test/UnitTests/MSTestAdapter.UnitTests/MSTestAdapter.UnitTests.csproj" />
+    <Project Path="test/UnitTests/TestFramework.UnitTests/TestFramework.UnitTests.csproj" />
+  </Folder>
+</Solution>
---FILE---
@@ -4,6 +4,7 @@ trigger:
     include:
     - main
     - rel/*
+    - dev/v4
     exclude:
     - rel/2.*
     - rel/3.0.*
---FILE---
@@ -4,6 +4,7 @@ pr:
     include:
     - main
     - rel/*
+    - dev/v4
   paths:
     exclude:
       - .github/*
@@ -76,7 +77,15 @@ stages:
             filePath: ./eng/install-procdump.ps1
             failOnStderr: true
             showWarnings: true
-
+        - task: PowerShell@2
+          displayName: 'Enable local dumps'
+          inputs:
+            targetType: 'inline'
+            script: |
+              New-Item -Path $(Build.SourcesDirectory)\artifacts\CrashDumps -ItemType Directory -Force
+              Get-ChildItem "HKLM:\SOFTWARE\Microsoft\Windows\Windows Error Reporting\LocalDumps"
+              New-ItemProperty -Path "HKLM:\SOFTWARE\Microsoft\Windows\Windows Error Reporting\LocalDumps" -Name "DumpFolder" -Value "$(Build.SourcesDirectory)\artifacts\CrashDumps" -PropertyType ExpandString -Force
+              New-ItemProperty -Path "HKLM:\SOFTWARE\Microsoft\Windows\Windows Error Reporting\LocalDumps" -Name "DumpCount" -Value 10 -PropertyType DWord -Force
         - task: PowerShell@2
           displayName: 'Install Access Database Engine'
           inputs:
@@ -88,11 +97,19 @@ stages:
         - script: eng\common\CIBuild.cmd
             -configuration $(_BuildConfig)
             -prepareMachine
+            /p:Publish=false
             /p:Test=false
             /p:FastAcceptanceTest=true
           name: Build
           displayName: Build
 
+        - task: PublishBuildArtifacts@1
+          displayName: 'Publish NuGet packages'
+          inputs:
+            PathtoPublish: '$(Build.SourcesDirectory)/artifacts/packages/$(_BuildConfig)/Shipping'
+            ArtifactName: '$(Agent.Os)_$(Agent.JobName)_Attempt$(System.JobAttempt)'
+          condition: always()
+
         - ${{ if eq(parameters.SkipTests, False) }}:
 
           # Because the build step is using -ci flag, restore is done in a local .packages directory.
@@ -104,6 +121,7 @@ stages:
             env:
               DOTNET_ROOT: $(Build.SourcesDirectory)/.dotnet
               NUGET_PACKAGES: $(Build.SourcesDirectory)/.packages
+              DOTNET_CLI_CONTEXT_VERBOSE: 1
 
           # This step is only helpful for diagnosing some issues with vstest/test host that would not appear
           # through the console or trx
@@ -138,6 +156,13 @@ stages:
             displayName: Upload coverage to codecov.io
             condition: and(succeeded(), eq(variables._BuildConfig, 'Debug'))
 
+          - task: PublishBuildArtifacts@1
+            displayName: 'Publish local dumps'
+            inputs:
+              PathtoPublish: '$(Build.SourcesDirectory)/artifacts/CrashDumps'
+              ArtifactName: TestResults_Windows_$(_BuildConfig)
+            condition: failed()
+
       - job: Linux
         timeoutInMinutes: 90
         pool:
@@ -154,10 +179,18 @@ stages:
             -configuration $(_BuildConfig)
             -prepareMachine
             /p:Test=false
+            /p:Publish=false
             /p:NonWindowsBuild=true
             /p:FastAcceptanceTest=true
           displayName: Build
 
+        - task: PublishBuildArtifacts@1
+          displayName: 'Publish NuGet packages'
+          inputs:
+            PathtoPublish: '$(Build.SourcesDirectory)/artifacts/packages/$(_BuildConfig)/Shipping'
+            ArtifactName: '$(Agent.Os)_$(Agent.JobName)_Attempt$(System.JobAttempt)'
+          condition: always()
+
         - ${{ if eq(parameters.SkipTests, False) }}:
           # Because the build step is using -ci flag, restore is done in a local .packages directory.
           # We need to pass NUGET_PACKAGES so that when dotnet test is doing evaluation phase on the projects, it can resolve .props/.targets from packages and import them.
@@ -168,6 +201,7 @@ stages:
             env:
               DOTNET_ROOT: $(Build.SourcesDirectory)/.dotnet
               NUGET_PACKAGES: $(Build.SourcesDirectory)/.packages
+              DOTNET_CLI_CONTEXT_VERBOSE: 1
 
           # This step is only helpful for diagnosing some issues with vstest/test host that would not appear
           # through the console or trx
@@ -211,10 +245,18 @@ stages:
             -configuration $(_BuildConfig)
             -prepareMachine
             /p:Test=false
+            /p:Publish=false
             /p:NonWindowsBuild=true
             /p:FastAcceptanceTest=true
           displayName: Build
 
+        - task: PublishBuildArtifacts@1
+          displayName: 'Publish NuGet packages'
+          inputs:
+            PathtoPublish: '$(Build.SourcesDirectory)/artifacts/packages/$(_BuildConfig)/Shipping'
+            ArtifactName: '$(Agent.Os)_$(Agent.JobName)_Attempt$(System.JobAttempt)'
+          condition: always()
+
         - ${{ if eq(parameters.SkipTests, False) }}:
           # Because the build step is using -ci flag, restore is done in a local .packages directory.
           # We need to pass NUGET_PACKAGES so that when dotnet test is doing evaluation phase on the projects, it can resolve .props/.targets from packages and import them.
@@ -225,6 +267,7 @@ stages:
             env:
               DOTNET_ROOT: $(Build.SourcesDirectory)/.dotnet
               NUGET_PACKAGES: $(Build.SourcesDirectory)/.packages
+              DOTNET_CLI_CONTEXT_VERBOSE: 1
 
           # This step is only helpful for diagnosing some issues with vstest/test host that would not appear
           # through the console or trx
---FILE---
@@ -4,7 +4,24 @@ All notable changes to this project will be documented in this file.
 
 The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)
 
-## <a name="1.7.2" />[3.9.2] - 2025-06-10
+## <a name="1.7.3" />[1.7.3] - 2025-06-17
+
+See full log [of v3.9.2...v3.9.3](https://github.com/microsoft/testfx/compare/v3.9.2...v3.9.3)
+
+### Fixed
+
+* Simpler fix for dotnet test when using retry by @Youssef1313 in [#5731](https://github.com/microsoft/testfx/pull/5684)
+
+### Artifacts
+
+* Microsoft.Testing.Extensions.CrashDump: [1.7.3](https://www.nuget.org/packages/Microsoft.Testing.Extensions.CrashDump/1.7.3)
+* Microsoft.Testing.Extensions.HangDump: [1.7.3](https://www.nuget.org/packages/Microsoft.Testing.Extensions.HangDump/1.7.3)
+* Microsoft.Testing.Extensions.HotReload: [1.7.3](https://www.nuget.org/packages/Microsoft.Testing.Extensions.HotReload/1.7.3)
+* Microsoft.Testing.Extensions.Retry: [1.7.3](https://www.nuget.org/packages/Microsoft.Testing.Extensions.Retry/1.7.3)
+* Microsoft.Testing.Extensions.TrxReport: [1.7.3](https://www.nuget.org/packages/Microsoft.Testing.Extensions.TrxReport/1.7.3)
+* Microsoft.Testing.Extensions.AzureDevOpsReport [1.0.0-alpha.25317.1](https://www.nuget.org/packages/Microsoft.Testing.Extensions.AzureDevOpsReport/1.0.0-alpha.25317.1)
+
+## <a name="1.7.2" />[1.7.2] - 2025-06-10
 
 See full log [of v3.9.1...v3.9.2](https://github.com/microsoft/testfx/compare/v3.9.1...v3.9.2)
 
---FILE---
@@ -4,6 +4,30 @@ All notable changes to this project will be documented in this file.
 
 The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)
 
+## <a name="3.9.3" />[3.9.3] - 2025-06-17
+
+See full log [of v3.9.2...v3.9.3](https://github.com/microsoft/testfx/compare/v3.9.2...v3.9.3)
+
+### Fixed
+
+* No change, released to keep version aligned with Microsoft.Testing.Platform.
+
+### Artifacts
+
+* MSTest: [3.9.3](https://www.nuget.org/packages/MSTest/3.9.3)
+* MSTest.TestFramework: [3.9.3](https://www.nuget.org/packages/MSTest.TestFramework/3.9.3)
+* MSTest.TestAdapter: [3.9.3](https://www.nuget.org/packages/MSTest.TestAdapter/3.9.3)
+* MSTest.Analyzers: [3.9.3](https://www.nuget.org/packages/MSTest.Analyzers/3.9.3)
+* MSTest.Sdk: [3.9.3](https://www.nuget.org/packages/MSTest.Sdk/3.9.3)
+* Microsoft.Testing.Extensions.CrashDump: [1.7.3](https://www.nuget.org/packages/Microsoft.Testing.Extensions.CrashDump/1.7.3)
+* Microsoft.Testing.Extensions.HangDump: [1.7.3](https://www.nuget.org/packages/Microsoft.Testing.Extensions.HangDump/1.7.3)
+* Microsoft.Testing.Extensions.HotReload: [1.7.3](https://www.nuget.org/packages/Microsoft.Testing.Extensions.HotReload/1.7.3)
+* Microsoft.Testing.Extensions.Retry: [1.7.3](https://www.nuget.org/packages/Microsoft.Testing.Extensions.Retry/1.7.3)
+* Microsoft.Testing.Extensions.TrxReport: [1.7.3](https://www.nuget.org/packages/Microsoft.Testing.Extensions.TrxReport/1.7.3)
+* Microsoft.Testing.Extensions.AzureDevOpsReport [1.0.0-alpha.25317.1](https://www.nuget.org/packages/Microsoft.Testing.Extensions.AzureDevOpsReport/1.0.0-alpha.25317.1)
+* MSTest.SourceGeneration: [1.0.0-alpha.25317.1](https://www.nuget.org/packages/MSTest.SourceGeneration/1.0.0-alpha.25317.1)
+* MSTest.Engine: [1.0.0-alpha.25317.1](https://www.nuget.org/packages/MSTest.Engine/1.0.0-alpha.25317.1)
+
 ## <a name="3.9.2" />[3.9.2] - 2025-06-10
 
 See full log [of v3.9.1...v3.9.2](https://github.com/microsoft/testfx/compare/v3.9.1...v3.9.2)
---FILE---
@@ -6,16 +6,12 @@
 
   <!-- When building all products on windows OS -->
   <ItemGroup Condition=" '$(ProductsToBuild)' == 'all' AND '$(OS)' == 'Windows_NT' ">
-    <ProjectToBuild  Include="$(RepoRoot)TestFx.sln" />
+    <ProjectToBuild  Include="$(RepoRoot)TestFx.slnx" />
   </ItemGroup>
 
   <!-- When building all products on non-windows OSes -->
   <ItemGroup Condition=" '$(ProductsToBuild)' == 'all' AND '$(OS)' != 'Windows_NT' ">
-    <ProjectToBuild Include="$(RepoRoot)src/**/*.csproj" />
-    <ProjectToBuild Include="$(RepoRoot)test/UnitTests/MSTest.Analyzers.UnitTests/MSTest.Analyzers.UnitTests.csproj" />
-    <ProjectToBuild Include="$(RepoRoot)test/UnitTests/Microsoft.Testing.*/Microsoft.Testing.*.csproj" />
-    <ProjectToBuild Include="$(RepoRoot)test/IntegrationTests/Microsoft.Testing.Platform.Acceptance.IntegrationTests/Microsoft.Testing.Platform.Acceptance.IntegrationTests.csproj" />
-    <ProjectToBuild Include="$(RepoRoot)test/IntegrationTests/MSTest.Acceptance.IntegrationTests/MSTest.Acceptance.IntegrationTests.csproj" />
+    <ProjectToBuild  Include="$(RepoRoot)NonWindowsTests.slnf" />
   </ItemGroup>
 
   <!-- When building MSTest only on windows OS -->
---FILE---
@@ -1,21 +1,21 @@
 <?xml version="1.0" encoding="utf-8"?>
 <Dependencies>
   <ToolsetDependencies>
-    <Dependency Name="Microsoft.DotNet.Arcade.Sdk" Version="10.0.0-beta.25316.2">
+    <Dependency Name="Microsoft.DotNet.Arcade.Sdk" Version="10.0.0-beta.25353.1">
       <Uri>https://github.com/dotnet/arcade</Uri>
-      <Sha>d9d02d858b71562509f72ea84409853e4deffc8f</Sha>
+      <Sha>aea743edf7c9345cfdbdf9593756973baadc6b37</Sha>
     </Dependency>
-    <Dependency Name="Microsoft.DotNet.Build.Tasks.Templating" Version="10.0.0-beta.25316.2">
+    <Dependency Name="Microsoft.DotNet.Build.Tasks.Templating" Version="10.0.0-beta.25353.1">
       <Uri>https://github.com/dotnet/arcade</Uri>
-      <Sha>d9d02d858b71562509f72ea84409853e4deffc8f</Sha>
+      <Sha>aea743edf7c9345cfdbdf9593756973baadc6b37</Sha>
     </Dependency>
-    <Dependency Name="Microsoft.DotNet.XliffTasks" Version="10.0.0-beta.25316.2">
+    <Dependency Name="Microsoft.DotNet.XliffTasks" Version="10.0.0-beta.25353.1">
       <Uri>https://github.com/dotnet/arcade</Uri>
-      <Sha>d9d02d858b71562509f72ea84409853e4deffc8f</Sha>
+      <Sha>aea743edf7c9345cfdbdf9593756973baadc6b37</Sha>
     </Dependency>
-    <Dependency Name="Microsoft.Testing.Extensions.CodeCoverage" Version="17.15.0-preview.25313.3">
+    <Dependency Name="Microsoft.Testing.Extensions.CodeCoverage" Version="17.15.0-preview.25352.2">
       <Uri>https://dev.azure.com/devdiv/DevDiv/_git/vs-code-coverage</Uri>
-      <Sha>d895947216a71972ae98f3e88bd8c6e113f04d7a</Sha>
+      <Sha>910a5566a1c5a9d179c58b3497e763aa888a1b1c</Sha>
     </Dependency>
   </ToolsetDependencies>
 </Dependencies>
---FILE---
@@ -7,7 +7,7 @@
     <PreReleaseVersionLabel>preview</PreReleaseVersionLabel>
   </PropertyGroup>
   <PropertyGroup Label="MSTest prod dependencies - darc updated">
-    <MicrosoftDotNetBuildTasksTemplatingPackageVersion>10.0.0-beta.25316.2</MicrosoftDotNetBuildTasksTemplatingPackageVersion>
-    <MicrosoftTestingExtensionsCodeCoverageVersion>17.15.0-preview.25313.3</MicrosoftTestingExtensionsCodeCoverageVersion>
+    <MicrosoftDotNetBuildTasksTemplatingPackageVersion>10.0.0-beta.25353.1</MicrosoftDotNetBuildTasksTemplatingPackageVersion>
+    <MicrosoftTestingExtensionsCodeCoverageVersion>17.15.0-preview.25352.2</MicrosoftTestingExtensionsCodeCoverageVersion>
   </PropertyGroup>
 </Project>
---FILE---
@@ -57,7 +57,7 @@ if ($vs -or $vscode) {
 
     if ($vs) {
         # Launch Visual Studio with the locally defined environment variables
-        & "$PSScriptRoot\..\TestFx.sln"
+        & "$PSScriptRoot\..\TestFx.slnx"
     } else {
         if (Get-Command code -ErrorAction Ignore) {
             & code "$PSScriptRoot\.."
---FILE---
@@ -30,6 +30,10 @@ steps:
         ${{ if and(eq(parameters.enableMicrobuildForMacAndLinux, 'true'), ne(variables['Agent.Os'], 'Windows_NT')) }}:
           azureSubscription: 'MicroBuild Signing Task (DevDiv)'
           useEsrpCli: true
+        ${{ elseif eq(variables['System.TeamProject'], 'DevDiv') }}:
+          ConnectedPMEServiceName: 6cc74545-d7b9-4050-9dfa-ebefcc8961ea
+        ${{ else }}:
+          ConnectedPMEServiceName: 248d384a-b39b-46e3-8ad5-c2c210d5e7ca
       env:
         TeamName: $(_TeamName)
         MicroBuildOutputFolderOverride: ${{ parameters.microBuildOutputFolder }}
---FILE---
@@ -38,11 +38,6 @@ steps:
       targetRidArgs='/p:TargetRid=${{ parameters.platform.targetRID }}'
     fi
 
-    baseRidArgs=
-    if [ '${{ parameters.platform.baseRID }}' != '' ]; then
-      baseRidArgs='/p:BaseRid=${{ parameters.platform.baseRID }}'
-    fi
-
     portableBuildArgs=
     if [ '${{ parameters.platform.portableBuild }}' != '' ]; then
       portableBuildArgs='/p:PortableBuild=${{ parameters.platform.portableBuild }}'
@@ -55,7 +50,6 @@ steps:
       ${{ parameters.platform.buildArguments }} \
       $internalRuntimeDownloadArgs \
       $targetRidArgs \
-      $baseRidArgs \
       $portableBuildArgs \
   displayName: Build
 
---FILE---
@@ -4,4 +4,7 @@
     <clear />
     <add key="dotnet-core-internal-tooling" value="https://pkgs.dev.azure.com/devdiv/_packaging/dotnet-core-internal-tooling/nuget/v3/index.json" />
   </packageSources>
+  <packageSourceMapping>
+    <clear />
+  </packageSourceMapping>
 </configuration>
---FILE---
@@ -1,3 +1,21 @@
+# This pipeline is used for running the VMR verification of the PR changes in repo-level PRs.
+#
+# It will run a full set of verification jobs defined in:
+# https://github.com/dotnet/dotnet/blob/10060d128e3f470e77265f8490f5e4f72dae738e/eng/pipelines/templates/stages/vmr-build.yml#L27-L38
+#
+# For repos that do not need to run the full set, you would do the following:
+#
+# 1. Copy this YML file to a repo-specific location, i.e. outside of eng/common.
+#
+# 2. Add `verifications` parameter to VMR template reference
+#
+#    Examples:
+#    - For source-build stage 1 verification, add the following:
+#        verifications: [ "source-build-stage1" ]
+#
+#    - For Windows only verifications, add the following:
+#        verifications: [ "unified-build-windows-x64", "unified-build-windows-x86" ]
+
 trigger: none
 pr: none
 
---FILE---
@@ -1,6 +1,6 @@
 {
   "tools": {
-    "dotnet": "10.0.100-preview.6.25309.101",
+    "dotnet": "10.0.100-preview.6.25315.102",
     "runtimes": {
       "dotnet": [
         "3.1.32",
@@ -23,7 +23,7 @@
     }
   },
   "sdk": {
-    "version": "10.0.100-preview.6.25309.101",
+    "version": "10.0.100-preview.6.25315.102",
     "paths": [
       ".dotnet",
       "$host$"
@@ -33,7 +33,7 @@
     "rollForward": "latestFeature"
   },
   "msbuild-sdks": {
-    "Microsoft.DotNet.Arcade.Sdk": "10.0.0-beta.25316.2",
+    "Microsoft.DotNet.Arcade.Sdk": "10.0.0-beta.25353.1",
     "MSBuild.Sdk.Extras": "3.0.44"
   }
 }
---FILE---
@@ -8,7 +8,7 @@
   <PropertyGroup>
     <RootNamespace>MSTest.Extensibility.Samples</RootNamespace>
     <AssemblyName>MSTest.Extensibility.Samples</AssemblyName>
-    <DefineConstants>TRACE</DefineConstants>
+    <DefineConstants>$(DefineConstants);TRACE</DefineConstants>
     <ErrorReport>prompt</ErrorReport>
     <WarningLevel>4</WarningLevel>
   </PropertyGroup>
---FILE---
@@ -28,7 +28,7 @@ private static bool AttachVSToProcess(int? pid, int? vsPid, bool enableLog = fal
             using var process = Process.GetProcessById(pid.Value);
             Trace($"Starting with pid '{pid}({process.ProcessName})', and vsPid '{vsPid}'", enabled: enableLog);
             Trace($"Using pid: {pid} to get parent VS.", enabled: enableLog);
-            Process? vs = GetVsFromPid(Process.GetProcessById(vsPid ?? process.Id));
+            using Process? vs = GetVsFromPid(Process.GetProcessById(vsPid ?? process.Id));
 
             if (vs != null)
             {
@@ -38,7 +38,7 @@ private static bool AttachVSToProcess(int? pid, int? vsPid, bool enableLog = fal
             }
 
             Trace("Parent VS not found, finding the first VS that started.", enabled: enableLog);
-            Process? firstVsProcess = GetFirstVsProcess();
+            using Process? firstVsProcess = GetFirstVsProcess();
 
             if (firstVsProcess != null)
             {
---FILE---
@@ -2,5 +2,5 @@
 M:System.Threading.Tasks.Task.Run(System.Func{System.Threading.Tasks.Task},System.Threading.CancellationToken); Use 'ITask' instead
 M:System.String.IsNullOrEmpty(System.String); Use 'RoslynString.IsNullOrEmpty' instead
 M:System.String.IsNullOrWhiteSpace(System.String); Use 'RoslynString.IsNullOrWhiteSpace' instead
-﻿﻿M:System.Diagnostics.Debug.Assert(System.Boolean); Use 'RoslynDebug.Assert' instead
+M:System.Diagnostics.Debug.Assert(System.Boolean); Use 'RoslynDebug.Assert' instead
 M:System.Diagnostics.Debug.Assert(System.Boolean,System.String); Use 'RoslynDebug.Assert' instead
---FILE---
@@ -42,7 +42,7 @@
   <PropertyGroup>
     <RootNamespace>Microsoft.VisualStudio.TestPlatform.MSTest.TestAdapter</RootNamespace>
     <AssemblyName>Microsoft.VisualStudio.TestPlatform.MSTest.TestAdapter</AssemblyName>
-    <DefineConstants>TRACE</DefineConstants>
+    <DefineConstants>$(DefineConstants);TRACE</DefineConstants>
     <!-- Force NuGet package dependencies to be copied to the output directory so we can embed AdapterUtilities in our NuGet. -->
     <CopyLocalLockFileAssemblies>true</CopyLocalLockFileAssemblies>
   </PropertyGroup>
---FILE---
@@ -16,12 +16,27 @@ public BridgedTraceLogger(ILogger logger)
         => _logger = logger;
 
     public void LogError(string format, params object?[] args)
-        => _logger.LogError(string.Format(CultureInfo.CurrentCulture, format, args));
+    {
+        if (_logger.IsEnabled(LogLevel.Error))
+        {
+            _logger.LogError(string.Format(CultureInfo.CurrentCulture, format, args));
+        }
+    }
 
     public void LogInfo(string format, params object?[] args)
-        => _logger.LogInformation(string.Format(CultureInfo.CurrentCulture, format, args));
+    {
+        if (_logger.IsEnabled(LogLevel.Information))
+        {
+            _logger.LogInformation(string.Format(CultureInfo.CurrentCulture, format, args));
+        }
+    }
 
     public void LogWarning(string format, params object?[] args)
-        => _logger.LogWarning(string.Format(CultureInfo.CurrentCulture, format, args));
+    {
+        if (_logger.IsEnabled(LogLevel.Warning))
+        {
+            _logger.LogWarning(string.Format(CultureInfo.CurrentCulture, format, args));
+        }
+    }
 }
 #endif
---FILE---
@@ -321,7 +321,7 @@ static string GetMethodName(MethodInfo methodInfo)
         {
             ParameterInfo[] args = methodInfo.GetParameters();
             return args.Length > 0
-                ? $"{methodInfo.Name}({string.Join(",", args.Select(a => a.ParameterType.FullName))})"
+                ? $"{methodInfo.Name}({string.Join(',', args.Select(a => a.ParameterType.FullName))})"
                 : methodInfo.Name;
         }
 
@@ -439,10 +439,31 @@ private static bool TryUnfoldITestDataSource(ITestDataSource dataSource, TestDat
         foreach (object?[] dataOrTestDataRow in data)
         {
             object?[] d = dataOrTestDataRow;
-            if (TestDataSourceHelpers.TryHandleITestDataRow(d, methodInfo.GetParameters(), out d, out string? ignoreMessageFromTestDataRow, out string? displayNameFromTestDataRow))
+            ParameterInfo[] parameters = methodInfo.GetParameters();
+            if (TestDataSourceHelpers.TryHandleITestDataRow(d, parameters, out d, out string? ignoreMessageFromTestDataRow, out string? displayNameFromTestDataRow))
             {
                 testDataSourceIgnoreMessage = ignoreMessageFromTestDataRow ?? testDataSourceIgnoreMessage;
             }
+            else if (TestDataSourceHelpers.IsDataConsideredSingleArgumentValue(d, parameters))
+            {
+                // SPECIAL CASE:
+                // This condition is a duplicate of the condition in InvokeAsSynchronousTask.
+                //
+                // The known scenario we know of that shows importance of that check is if we have DynamicData using this member
+                //
+                // public static IEnumerable<object[]> GetData()
+                // {
+                //     yield return new object[] { ("Hello", "World") };
+                // }
+                //
+                // If the test method has a single parameter which is 'object[]', then we should pass the tuple array as is.
+                // Note that normally, the array in this code path represents the arguments of the test method.
+                // However, InvokeAsSynchronousTask uses the above check to mean "the whole array is the single argument to the test method"
+            }
+            else if (d?.Length == 1 && TestDataSourceHelpers.TryHandleTupleDataSource(d[0], parameters, out object?[] tupleExpandedToArray))
+            {
+                d = tupleExpandedToArray;
+            }
 
             UnitTestElement discoveredTest = test.Clone();
             discoveredTest.DisplayName = displayNameFromTestDataRow ?? dataSource.GetDisplayName(methodInfo, d) ?? discoveredTest.DisplayName;
@@ -464,6 +485,7 @@ private static bool TryUnfoldITestDataSource(ITestDataSource dataSource, TestDat
             try
             {
                 discoveredTest.TestMethod.SerializedData = DataSerializationHelper.Serialize(d);
+                discoveredTest.TestMethod.ActualData = d;
                 discoveredTest.TestMethod.TestDataSourceIgnoreMessage = testDataSourceIgnoreMessage;
                 discoveredTest.TestMethod.DataType = DynamicDataType.ITestDataSource;
             }
---FILE---
@@ -85,6 +85,13 @@ internal virtual void DiscoverTestsInSource(
         SendTestCases(source, testElements, discoverySink, discoveryContext, logger);
     }
 
+#pragma warning disable IDE0028 // Collection initialization can be simplified - cannot be done for all TFMs. So suppressing.
+    private static readonly ConditionalWeakTable<TestCase, object?[]> TestCaseToDataDictionary = new();
+#pragma warning restore IDE0028 // Collection initialization can be simplified
+
+    internal static bool TryGetActualData(TestCase testCase, [NotNullWhen(true)] out object?[]? actualData)
+        => TestCaseToDataDictionary.TryGetValue(testCase, out actualData);
+
     internal void SendTestCases(string source, IEnumerable<UnitTestElement> testElements, ITestCaseDiscoverySink discoverySink, IDiscoveryContext? discoveryContext, IMessageLogger logger)
     {
         bool shouldCollectSourceInformation = MSTestSettings.RunConfigurationSettings.CollectSourceInformation;
@@ -123,6 +130,11 @@ internal void SendTestCases(string source, IEnumerable<UnitTestElement> testElem
                     continue;
                 }
 
+                if (testElement.TestMethod.ActualData is { } actualData)
+                {
+                    TestCaseToDataDictionary.Add(testCase, actualData);
+                }
+
                 if (!hasAnyRunnableTests)
                 {
                     hasAnyRunnableTests = !hasFixtureTraits;
---FILE---
@@ -553,10 +553,15 @@ private async Task ExecuteTestsWithTestRunnerAsync(
             Dictionary<string, object?> testContextProperties = GetTestContextProperties(tcmProperties, sourceLevelParameters);
 
             TestTools.UnitTesting.TestResult[] unitTestResult;
-            if (usesAppDomains)
+            if (usesAppDomains || Thread.CurrentThread.GetApartmentState() == ApartmentState.STA)
             {
 #pragma warning disable VSTHRD103 // Call async methods when in an async method - We cannot do right now because we are crossing app domains.
                 // TODO: When app domains support is dropped, we can finally always be calling the async version.
+                // In addition to app domains, if we are STA thread (e.g, because runsettings setting ExecutionApartmentState to STA), we want to preserve that.
+                // If we await, we could end up in a thread pool thread, which is not what we want.
+                // Alternatively, if we want to use RunSingleTestAsync for the case of STA, we should have:
+                // 1. A custom single threaded synchronization context that keeps us in STA.
+                // 2. Use ConfigureAwait(true).
                 unitTestResult = testRunner.RunSingleTest(unitTestElement.TestMethod, testContextProperties, remotingMessageLogger);
 #pragma warning restore VSTHRD103 // Call async methods when in an async method
             }
---FILE---
@@ -523,7 +523,7 @@ private async Task<TestResult> ExecuteInternalAsync(object?[]? arguments, Cancel
         // Pulling it out so extension writers can abort custom cleanups if need be. Having this in a finally block
         // does not allow a thread abort exception to be raised within the block but throws one after finally is executed
         // crashing the process. This was blocking writing an extension for Dynamic Timeout in VSO.
-        RunTestCleanupMethod(result, executionContext, timeoutTokenSource);
+        await RunTestCleanupMethodAsync(result, executionContext, timeoutTokenSource).ConfigureAwait(false);
 
         return testRunnerException != null ? throw testRunnerException : result;
     }
@@ -671,13 +671,22 @@ private static TestFailedException HandleMethodException(Exception ex, Exception
     /// <param name="executionContext">The execution context to run on.</param>
     /// <param name="timeoutTokenSource">The timeout token source.</param>
     [SuppressMessage("Microsoft.Design", "CA1031:DoNotCatchGeneralExceptionTypes", Justification = "Requirement is to handle all kinds of user exceptions and message appropriately.")]
-    private void RunTestCleanupMethod(TestResult result, ExecutionContext? executionContext, CancellationTokenSource? timeoutTokenSource)
+    private
+#if NET6_0_OR_GREATER
+        async
+#endif
+        Task
+        RunTestCleanupMethodAsync(TestResult result, ExecutionContext? executionContext, CancellationTokenSource? timeoutTokenSource)
     {
         DebugEx.Assert(result != null, "result != null");
 
         if (_classInstance is null || !_isTestContextSet || _isTestCleanupInvoked)
         {
+#if NET6_0_OR_GREATER
             return;
+#else
+            return Task.CompletedTask;
+#endif
         }
 
         _isTestCleanupInvoked = true;
@@ -714,7 +723,7 @@ private void RunTestCleanupMethod(TestResult result, ExecutionContext? execution
                 if (_classInstance is IAsyncDisposable classInstanceAsAsyncDisposable)
                 {
                     // If you implement IAsyncDisposable without calling the DisposeAsync this would result a resource leak.
-                    classInstanceAsAsyncDisposable.DisposeAsync().AsTask().Wait();
+                    await classInstanceAsAsyncDisposable.DisposeAsync().ConfigureAwait(false);
                 }
 #endif
                 if (_classInstance is IDisposable classInstanceAsDisposable)
@@ -731,7 +740,11 @@ private void RunTestCleanupMethod(TestResult result, ExecutionContext? execution
         // If testCleanup was successful, then don't do anything
         if (testCleanupException == null)
         {
+#if NET6_0_OR_GREATER
             return;
+#else
+            return Task.CompletedTask;
+#endif
         }
 
         Exception realException = testCleanupException.GetRealException();
@@ -751,6 +764,10 @@ private void RunTestCleanupMethod(TestResult result, ExecutionContext? execution
                 realException);
 
         result.TestFailureException = realException;
+
+#if !NET6_0_OR_GREATER
+        return Task.CompletedTask;
+#endif
     }
 
     /// <summary>
@@ -1114,7 +1131,7 @@ private async Task<TestResult> ExecuteInternalWithTimeoutAsync(object?[]? argume
 
         // We don't know when the cancellation happened so it's possible that the cleanup wasn't executed, so we need to run it here.
         // The method already checks if the cleanup was already executed.
-        RunTestCleanupMethod(timeoutResult, executionContext, null);
+        await RunTestCleanupMethodAsync(timeoutResult, executionContext, null).ConfigureAwait(false);
         return timeoutResult;
 
         // Local functions
---FILE---
@@ -179,8 +179,8 @@ internal async Task<TestResult[]> RunTestMethodAsync()
                 return [TestResult.CreateIgnoredResult(_test.TestDataSourceIgnoreMessage)];
             }
 
-            object?[]? data = DataSerializationHelper.Deserialize(_test.SerializedData);
-            TestResult[] testResults = await ExecuteTestWithDataSourceAsync(null, data).ConfigureAwait(false);
+            object?[]? data = _test.ActualData ?? DataSerializationHelper.Deserialize(_test.SerializedData);
+            TestResult[] testResults = await ExecuteTestWithDataSourceAsync(null, data, actualDataAlreadyHandledDuringDiscovery: true).ConfigureAwait(false);
             results.AddRange(testResults);
         }
         else if (await TryExecuteDataSourceBasedTestsAsync(results).ConfigureAwait(false))
@@ -303,7 +303,7 @@ private async Task<bool> TryExecuteFoldedDataDrivenTestsAsync(List<TestResult> r
             {
                 try
                 {
-                    TestResult[] testResults = await ExecuteTestWithDataSourceAsync(testDataSource, data).ConfigureAwait(false);
+                    TestResult[] testResults = await ExecuteTestWithDataSourceAsync(testDataSource, data, actualDataAlreadyHandledDuringDiscovery: false).ConfigureAwait(false);
 
                     results.AddRange(testResults);
                 }
@@ -364,20 +364,20 @@ private async Task ExecuteTestFromDataSourceAttributeAsync(List<TestResult> resu
         }
     }
 
-    private async Task<TestResult[]> ExecuteTestWithDataSourceAsync(UTF.ITestDataSource? testDataSource, object?[]? data)
+    private async Task<TestResult[]> ExecuteTestWithDataSourceAsync(UTF.ITestDataSource? testDataSource, object?[]? data, bool actualDataAlreadyHandledDuringDiscovery)
     {
         string? displayName = StringEx.IsNullOrWhiteSpace(_test.DisplayName)
             ? _test.Name
             : _test.DisplayName;
 
         string? displayNameFromTestDataRow = null;
         string? ignoreFromTestDataRow = null;
-        if (data is not null &&
+        if (!actualDataAlreadyHandledDuringDiscovery && data is not null &&
             TestDataSourceHelpers.TryHandleITestDataRow(data, _testMethodInfo.ParameterTypes, out data, out ignoreFromTestDataRow, out displayNameFromTestDataRow))
         {
             // Handled already.
         }
-        else if (TestDataSourceHelpers.IsDataConsideredSingleArgumentValue(data, _testMethodInfo.ParameterTypes))
+        else if (!actualDataAlreadyHandledDuringDiscovery && TestDataSourceHelpers.IsDataConsideredSingleArgumentValue(data, _testMethodInfo.ParameterTypes))
         {
             // SPECIAL CASE:
             // This condition is a duplicate of the condition in InvokeAsSynchronousTask.
@@ -393,16 +393,14 @@ private async Task<TestResult[]> ExecuteTestWithDataSourceAsync(UTF.ITestDataSou
             // Note that normally, the array in this code path represents the arguments of the test method.
             // However, InvokeAsSynchronousTask uses the above check to mean "the whole array is the single argument to the test method"
         }
-        else if (data?.Length == 1 && TestDataSourceHelpers.TryHandleTupleDataSource(data[0], _testMethodInfo.ParameterTypes, out object?[] tupleExpandedToArray))
+        else if (!actualDataAlreadyHandledDuringDiscovery && data?.Length == 1 && TestDataSourceHelpers.TryHandleTupleDataSource(data[0], _testMethodInfo.ParameterTypes, out object?[] tupleExpandedToArray))
         {
             data = tupleExpandedToArray;
         }
 
-        displayName = testDataSource != null
-            ? displayNameFromTestDataRow
-                ?? testDataSource.GetDisplayName(new ReflectionTestMethodInfo(_testMethodInfo.MethodInfo, _test.DisplayName), data)
-                ?? displayName
-            : displayNameFromTestDataRow ?? displayName;
+        displayName = displayNameFromTestDataRow
+            ?? testDataSource?.GetDisplayName(new ReflectionTestMethodInfo(_testMethodInfo.MethodInfo, _test.DisplayName), data)
+            ?? displayName;
 
         var stopwatch = Stopwatch.StartNew();
         _testMethodInfo.SetArguments(data);
---FILE---
@@ -786,7 +786,7 @@ private void SetCustomProperties(TestMethodInfo testMethodInfo, ITestContext tes
 
         foreach (TestPropertyAttribute attribute in attributes)
         {
-            if (!ValidateAndAssignTestProperty(testMethodInfo, testContext, attribute.Name, attribute.Value))
+            if (!ValidateAndAssignTestProperty(testMethodInfo, testContext, attribute.Name, attribute.Value, isPredefinedAttribute: attribute is OwnerAttribute or PriorityAttribute))
             {
                 break;
             }
@@ -800,14 +800,16 @@ private void SetCustomProperties(TestMethodInfo testMethodInfo, ITestContext tes
     /// <param name="testContext"> The test context. </param>
     /// <param name="propertyName"> The property name. </param>
     /// <param name="propertyValue"> The property value. </param>
+    /// <param name="isPredefinedAttribute"> If the property originates from a predefined attribute. </param>
     /// <returns> True if its a valid Test Property. </returns>
     private static bool ValidateAndAssignTestProperty(
         TestMethodInfo testMethodInfo,
         ITestContext testContext,
         string propertyName,
-        string propertyValue)
+        string propertyValue,
+        bool isPredefinedAttribute)
     {
-        if (PredefinedNames.Any(predefinedProp => predefinedProp == propertyName))
+        if (!isPredefinedAttribute && PredefinedNames.Any(predefinedProp => predefinedProp == propertyName))
         {
             testMethodInfo.NotRunnableReason = string.Format(
                 CultureInfo.CurrentCulture,
---FILE---
@@ -12,6 +12,7 @@
 using Microsoft.VisualStudio.TestPlatform.MSTestAdapter.PlatformServices.Interface;
 using Microsoft.VisualStudio.TestPlatform.ObjectModel.Logging;
 using Microsoft.VisualStudio.TestTools.UnitTesting;
+using Microsoft.VisualStudio.TestTools.UnitTesting.Logging;
 
 using UnitTestOutcome = Microsoft.VisualStudio.TestTools.UnitTesting.UnitTestOutcome;
 using UTF = Microsoft.VisualStudio.TestTools.UnitTesting;
@@ -52,6 +53,7 @@ internal UnitTestRunner(MSTestSettings settings, UnitTestElement[] testsToRun, i
         // This would just be resetting the settings to itself in non desktop workflows.
         MSTestSettings.PopulateSettings(settings);
 
+        Logger.OnLogMessage += message => TestContextImplementation.CurrentTestContext?.WriteConsoleOut(message);
         if (MSTestSettings.CurrentSettings.CaptureDebugTraces)
         {
             Console.SetOut(new ConsoleOutRouter(Console.Out));
---FILE---
@@ -86,6 +86,11 @@ internal static UnitTestElement ToUnitTestElement(this TestCase testCase, string
 
             testMethod.DataType = dataType;
             testMethod.SerializedData = data;
+            if (UnitTestDiscoverer.TryGetActualData(testCase, out object?[]? actualData))
+            {
+                testMethod.ActualData = actualData;
+            }
+
             testMethod.TestDataSourceIgnoreMessage = testCase.GetPropertyValue(EngineConstants.TestDataSourceIgnoreMessageProperty) as string;
         }
 
@@ -147,8 +152,6 @@ internal static UnitTestElement ToUnitTestElement(this TestCase testCase, string
 
     internal static string? GetManagedMethod(this TestCase testCase) => testCase.GetPropertyValue<string>(ManagedMethodProperty, null);
 
-    internal static void SetManagedMethod(this TestCase testCase, string value) => testCase.SetPropertyValue(ManagedMethodProperty, value);
-
     internal static bool ContainsManagedMethodAndType(this TestCase testCase) => !StringEx.IsNullOrWhiteSpace(testCase.GetManagedMethod()) && !StringEx.IsNullOrWhiteSpace(testCase.GetManagedType());
 
     internal static string[]? GetHierarchy(this TestCase testCase) => testCase.GetPropertyValue<string[]>(HierarchyProperty, null);
---FILE---
@@ -70,14 +70,26 @@ internal static VSTestTestResult ToTestResult(this TestResult frameworkTestResul
 
         if (!StringEx.IsNullOrEmpty(frameworkTestResult.DebugTrace))
         {
-            string debugTraceMessagesInStdOut = string.Format(CultureInfo.CurrentCulture, "{2}{2}{0}{2}{1}", Resource.DebugTraceBanner, frameworkTestResult.DebugTrace, Environment.NewLine);
+            string debugTraceMessagesInStdOut =
+                $"""
+
+
+                 {Resource.DebugTraceBanner}
+                 {frameworkTestResult.DebugTrace}
+                 """;
             VSTestTestResultMessage debugTraceMessage = new(VSTestTestResultMessage.StandardOutCategory, debugTraceMessagesInStdOut);
             testResult.Messages.Add(debugTraceMessage);
         }
 
         if (!StringEx.IsNullOrEmpty(frameworkTestResult.TestContextMessages))
         {
-            string testContextMessagesInStdOut = string.Format(CultureInfo.InvariantCulture, "{2}{2}{0}{2}{1}", Resource.TestContextMessageBanner, frameworkTestResult.TestContextMessages, Environment.NewLine);
+            string testContextMessagesInStdOut =
+                $"""
+
+
+                 {Resource.TestContextMessageBanner}
+                 {frameworkTestResult.TestContextMessages}
+                 """;
             VSTestTestResultMessage testContextMessage = new(VSTestTestResultMessage.StandardOutCategory, testContextMessagesInStdOut);
             testResult.Messages.Add(testContextMessage);
         }
---FILE---
@@ -13,7 +13,7 @@
   <PropertyGroup>
     <RootNamespace>Microsoft.VisualStudio.TestPlatform.MSTestAdapter.PlatformServices</RootNamespace>
     <AssemblyName>Microsoft.VisualStudio.TestPlatform.MSTestAdapter.PlatformServices</AssemblyName>
-    <DefineConstants>TRACE</DefineConstants>
+    <DefineConstants>$(DefineConstants);TRACE</DefineConstants>
   </PropertyGroup>
 
   <!-- Properties specific to UWP -->
---FILE---
@@ -495,7 +495,7 @@ private static MSTestSettings ToSettings(XmlReader reader, IMessageLogger? logge
                                         CultureInfo.CurrentCulture,
                                         Resource.InvalidClassCleanupLifecycleValue,
                                         value,
-                                        string.Join(", ", EnumPolyfill.GetNames<ClassCleanupBehavior>())));
+                                        string.Join(", ", Enum.GetNames<ClassCleanupBehavior>())));
 
                             break;
                         }
@@ -822,7 +822,7 @@ private static void SetParallelSettings(XmlReader reader, MSTestSettings setting
                                         CultureInfo.CurrentCulture,
                                         Resource.InvalidParallelScopeValue,
                                         value,
-                                        string.Join(", ", EnumPolyfill.GetNames<ExecutionScope>())));
+                                        string.Join(", ", Enum.GetNames<ExecutionScope>())));
 
                             break;
                         }
@@ -849,7 +849,7 @@ private static void SetParallelSettings(XmlReader reader, MSTestSettings setting
     private static bool TryParseEnum<T>(string value, out T result)
         where T : struct, Enum
         => Enum.TryParse(value, true, out result)
-        && EnumPolyfill.IsDefined(result);
+        && Enum.IsDefined(result);
 
     private static void SetGlobalSettings(
         [StringSyntax(StringSyntaxAttribute.Xml, nameof(runsettingsXml))] string runsettingsXml,
@@ -978,7 +978,7 @@ internal static void SetSettingsFromConfig(IConfiguration configuration, IMessag
                     CultureInfo.CurrentCulture,
                     Resource.InvalidClassCleanupLifecycleValue,
                     classCleanupLifecycle,
-                    string.Join(", ", EnumPolyfill.GetNames<ClassCleanupBehavior>())));
+                    string.Join(", ", Enum.GetNames<ClassCleanupBehavior>())));
             }
 
             settings.ClassCleanupLifecycle = lifecycle;
@@ -1011,7 +1011,7 @@ internal static void SetSettingsFromConfig(IConfiguration configuration, IMessag
                     CultureInfo.CurrentCulture,
                     Resource.InvalidParallelScopeValue,
                     value,
-                    string.Join(", ", EnumPolyfill.GetNames<ExecutionScope>())));
+                    string.Join(", ", Enum.GetNames<ExecutionScope>())));
             }
 
             settings.ParallelizationScope = scope;
---FILE---
@@ -147,6 +147,12 @@ public string? DeclaringClassFullName
     /// </summary>
     internal string?[]? SerializedData { get; set; }
 
+    // This holds user types that may not be serializable.
+    // If app domains are enabled, we have no choice other than losing the original data.
+    // In that case, we fallback to deserializing the SerializedData.
+    [field: NonSerialized]
+    internal object?[]? ActualData { get; set; }
+
     /// <summary>
     /// Gets or sets the test data source ignore message.
     /// </summary>
@@ -165,10 +171,5 @@ public string? DeclaringClassFullName
     /// </summary>
     internal string DisplayName { get; }
 
-    internal string UniqueName
-        => HasManagedMethodAndTypeProperties
-        ? $"{ManagedTypeName}.{ManagedMethodName}->{string.Join(", ", SerializedData ?? [])}"
-        : $"{FullClassName}.{Name}->{string.Join(", ", SerializedData ?? [])}";
-
     internal TestMethod Clone() => (TestMethod)MemberwiseClone();
 }
---FILE---
@@ -147,7 +147,7 @@ private static void GetConnectionProperties(DataSourceAttribute dataSourceAttrib
         providerNameInvariant = ConfigurationManager.ConnectionStrings[element.ConnectionString].ProviderName;
         connectionString = ConfigurationManager.ConnectionStrings[element.ConnectionString].ConnectionString;
         tableName = element.DataTableName;
-        dataAccessMethod = EnumPolyfill.Parse<DataAccessMethod>(element.DataAccessMethod);
+        dataAccessMethod = Enum.Parse<DataAccessMethod>(element.DataAccessMethod);
     }
 #endif
 }
---FILE---
@@ -120,7 +120,7 @@ public void SetupHost()
 
         if (EqtTrace.IsInfoEnabled)
         {
-            EqtTrace.Info("DesktopTestSourceHost.SetupHost(): Creating assembly resolver with resolution paths {0}.", string.Join(",", resolutionPaths));
+            EqtTrace.Info("DesktopTestSourceHost.SetupHost(): Creating assembly resolver with resolution paths {0}.", string.Join(',', resolutionPaths));
         }
 
         var assemblyResolver = new AssemblyResolver(resolutionPaths);
@@ -137,7 +137,7 @@ public void SetupHost()
 
         if (EqtTrace.IsInfoEnabled)
         {
-            EqtTrace.Info("DesktopTestSourceHost.SetupHost(): Creating assembly resolver with resolution paths {0}.", string.Join(",", resolutionPaths));
+            EqtTrace.Info("DesktopTestSourceHost.SetupHost(): Creating assembly resolver with resolution paths {0}.", string.Join(',', resolutionPaths));
         }
 
         // NOTE: These 2 lines are super important, see https://github.com/microsoft/testfx/issues/2922
---FILE---
@@ -62,11 +62,7 @@ public override void AddDeploymentItemsBasedOnMsTestSetting(string testSource, I
     /// <returns>Root deployment directory.</returns>
     public override string GetRootDeploymentDirectory(string baseDirectory)
     {
-#if NETFRAMEWORK || NETSTANDARD || NETCOREAPP3_1
-        string dateTimeSuffix = $"{DateTime.Now.ToString("yyyyMMddTHHmmss", DateTimeFormatInfo.InvariantInfo)}_{Process.GetCurrentProcess().Id}";
-#else
         string dateTimeSuffix = $"{DateTime.Now.ToString("yyyyMMddTHHmmss", DateTimeFormatInfo.InvariantInfo)}_{Environment.ProcessId}";
-#endif
         string directoryName = string.Format(CultureInfo.InvariantCulture, Resource.TestRunName, DeploymentFolderPrefix,
 #if NETFRAMEWORK
             Environment.UserName,
---FILE---
@@ -248,5 +248,23 @@ internal static string UseProperAssertMethodsFix {
                 return ResourceManager.GetString("UseProperAssertMethodsFix", resourceCulture);
             }
         }
+        
+        /// <summary>
+        ///   Looks up a localized string similar to Use &apos;CooperativeCancellation = true&apos;.
+        /// </summary>
+        internal static string UseCooperativeCancellationForTimeoutFix {
+            get {
+                return ResourceManager.GetString("UseCooperativeCancellationForTimeoutFix", resourceCulture);
+            }
+        }
+        
+        /// <summary>
+        ///   Looks up a localized string similar to Use &apos;Assert.{0}&apos; instead of &apos;StringAssert&apos;.
+        /// </summary>
+        internal static string StringAssertToAssertTitle {
+            get {
+                return ResourceManager.GetString("StringAssertToAssertTitle", resourceCulture);
+            }
+        }
     }
 }
---FILE---
@@ -180,4 +180,10 @@
   <data name="ReplaceDataTestMethodWithTestMethodTitle" xml:space="preserve">
     <value>Replace 'DataTestMethod' with 'TestMethod'</value>
   </data>
+  <data name="UseCooperativeCancellationForTimeoutFix" xml:space="preserve">
+    <value>Use 'CooperativeCancellation = true'</value>
+  </data>
+  <data name="StringAssertToAssertTitle" xml:space="preserve">
+    <value>Use 'Assert.{0}' instead of 'StringAssert'</value>
+  </data>
 </root>
---FILE---
@@ -68,7 +68,7 @@ private static async Task<Document> ReplaceTestInitializeWithConstructorAsync(Do
         {
             ConstructorDeclarationSyntax? existingConstructor = containingClass.Members
                  .OfType<ConstructorDeclarationSyntax>()
-                 .FirstOrDefault();
+                 .FirstOrDefault(c => !c.Modifiers.Any(SyntaxKind.StaticKeyword));
 
             // Move the body of the TestInitialize method
             BlockSyntax? testInitializeBody = testInitializeMethod.Body;
---FILE---
@@ -1,6 +1,16 @@
 #nullable enable
+MSTest.Analyzers.CodeFixes.StringAssertToAssertFixer
+MSTest.Analyzers.CodeFixes.StringAssertToAssertFixer.StringAssertToAssertFixer() -> void
 MSTest.Analyzers.PreferTestMethodOverDataTestMethodFixer
 MSTest.Analyzers.PreferTestMethodOverDataTestMethodFixer.PreferTestMethodOverDataTestMethodFixer() -> void
+override MSTest.Analyzers.CodeFixes.StringAssertToAssertFixer.FixableDiagnosticIds.get -> System.Collections.Immutable.ImmutableArray<string!>
+override MSTest.Analyzers.CodeFixes.StringAssertToAssertFixer.RegisterCodeFixesAsync(Microsoft.CodeAnalysis.CodeFixes.CodeFixContext context) -> System.Threading.Tasks.Task!
 override MSTest.Analyzers.PreferTestMethodOverDataTestMethodFixer.FixableDiagnosticIds.get -> System.Collections.Immutable.ImmutableArray<string!>
 override MSTest.Analyzers.PreferTestMethodOverDataTestMethodFixer.GetFixAllProvider() -> Microsoft.CodeAnalysis.CodeFixes.FixAllProvider!
 override MSTest.Analyzers.PreferTestMethodOverDataTestMethodFixer.RegisterCodeFixesAsync(Microsoft.CodeAnalysis.CodeFixes.CodeFixContext context) -> System.Threading.Tasks.Task!
+MSTest.Analyzers.UseCooperativeCancellationForTimeoutFixer
+MSTest.Analyzers.UseCooperativeCancellationForTimeoutFixer.UseCooperativeCancellationForTimeoutFixer() -> void
+override MSTest.Analyzers.UseCooperativeCancellationForTimeoutFixer.GetFixAllProvider() -> Microsoft.CodeAnalysis.CodeFixes.FixAllProvider!
+override sealed MSTest.Analyzers.UseCooperativeCancellationForTimeoutFixer.FixableDiagnosticIds.get -> System.Collections.Immutable.ImmutableArray<string!>
+override sealed MSTest.Analyzers.UseCooperativeCancellationForTimeoutFixer.RegisterCodeFixesAsync(Microsoft.CodeAnalysis.CodeFixes.CodeFixContext context) -> System.Threading.Tasks.Task!
+override sealed MSTest.Analyzers.CodeFixes.StringAssertToAssertFixer.GetFixAllProvider() -> Microsoft.CodeAnalysis.CodeFixes.FixAllProvider!
---FILE---
@@ -0,0 +1,99 @@
+﻿// Copyright (c) Microsoft Corporation. All rights reserved.
+// Licensed under the MIT license. See LICENSE file in the project root for full license information.
+
+using System.Collections.Immutable;
+using System.Composition;
+
+using Analyzer.Utilities;
+
+using Microsoft.CodeAnalysis;
+using Microsoft.CodeAnalysis.CodeActions;
+using Microsoft.CodeAnalysis.CodeFixes;
+using Microsoft.CodeAnalysis.CSharp;
+using Microsoft.CodeAnalysis.CSharp.Syntax;
+using Microsoft.CodeAnalysis.Editing;
+
+using MSTest.Analyzers.Helpers;
+
+namespace MSTest.Analyzers.CodeFixes;
+
+/// <summary>
+/// Code fixer for <see cref="StringAssertToAssertAnalyzer"/>.
+/// </summary>
+[ExportCodeFixProvider(LanguageNames.CSharp, Name = nameof(StringAssertToAssertFixer))]
+[Shared]
+public sealed class StringAssertToAssertFixer : CodeFixProvider
+{
+    /// <inheritdoc />
+    public override ImmutableArray<string> FixableDiagnosticIds { get; }
+        = ImmutableArray.Create(DiagnosticIds.StringAssertToAssertRuleId);
+
+    /// <inheritdoc />
+    public sealed override FixAllProvider GetFixAllProvider()
+        // See https://github.com/dotnet/roslyn/blob/main/docs/analyzers/FixAllProvider.md for more information on Fix All Providers
+        => WellKnownFixAllProviders.BatchFixer;
+
+    /// <inheritdoc />
+    public override async Task RegisterCodeFixesAsync(CodeFixContext context)
+    {
+        SyntaxNode? root = await context.Document.GetRequiredSyntaxRootAsync(context.CancellationToken).ConfigureAwait(false);
+
+        Diagnostic diagnostic = context.Diagnostics[0];
+        if (!diagnostic.Properties.TryGetValue(StringAssertToAssertAnalyzer.ProperAssertMethodNameKey, out string? properAssertMethodName)
+            || properAssertMethodName == null)
+        {
+            return;
+        }
+
+        if (root.FindNode(diagnostic.Location.SourceSpan, getInnermostNodeForTie: true) is not InvocationExpressionSyntax invocationExpressionSyntax)
+        {
+            return;
+        }
+
+        // Register a code fix that will invoke the fix operation.
+        string title = string.Format(CultureInfo.InvariantCulture, CodeFixResources.StringAssertToAssertTitle, properAssertMethodName);
+        var action = CodeAction.Create(
+            title: title,
+            createChangedDocument: ct => FixStringAssertAsync(context.Document, invocationExpressionSyntax, properAssertMethodName, ct),
+            equivalenceKey: title);
+
+        context.RegisterCodeFix(action, diagnostic);
+    }
+
+    private static async Task<Document> FixStringAssertAsync(
+        Document document,
+        InvocationExpressionSyntax invocationExpr,
+        string properAssertMethodName,
+        CancellationToken cancellationToken)
+    {
+        // Check if the invocation expression has a member access expression
+        if (invocationExpr.Expression is not MemberAccessExpressionSyntax memberAccessExpr)
+        {
+            return document;
+        }
+
+        SeparatedSyntaxList<ArgumentSyntax> arguments = invocationExpr.ArgumentList.Arguments;
+        if (arguments.Count < 2)
+        {
+            return document;
+        }
+
+        DocumentEditor editor = await DocumentEditor.CreateAsync(document, cancellationToken).ConfigureAwait(false);
+
+        // Create new argument list with swapped first two arguments
+        ArgumentSyntax[] newArguments = [.. arguments];
+        (newArguments[0], newArguments[1]) = (newArguments[1], newArguments[0]);
+
+        ArgumentListSyntax newArgumentList = SyntaxFactory.ArgumentList(SyntaxFactory.SeparatedList(newArguments));
+        InvocationExpressionSyntax newInvocationExpr = invocationExpr.WithArgumentList(newArgumentList);
+
+        // Replace StringAssert with Assert in the member access expression
+        // Change StringAssert.MethodName to Assert.ProperMethodName
+        MemberAccessExpressionSyntax newMemberAccess = memberAccessExpr.WithExpression(SyntaxFactory.IdentifierName("Assert"))
+            .WithName(SyntaxFactory.IdentifierName(properAssertMethodName));
+        newInvocationExpr = newInvocationExpr.WithExpression(newMemberAccess);
+
+        editor.ReplaceNode(invocationExpr, newInvocationExpr);
+        return editor.GetChangedDocument();
+    }
+}
---FILE---
@@ -0,0 +1,121 @@
+﻿// Copyright (c) Microsoft Corporation. All rights reserved.
+// Licensed under the MIT license. See LICENSE file in the project root for full license information.
+
+using System.Collections.Immutable;
+using System.Composition;
+
+using Analyzer.Utilities;
+
+using Microsoft.CodeAnalysis;
+using Microsoft.CodeAnalysis.CodeActions;
+using Microsoft.CodeAnalysis.CodeFixes;
+using Microsoft.CodeAnalysis.CSharp;
+using Microsoft.CodeAnalysis.CSharp.Syntax;
+using Microsoft.CodeAnalysis.Editing;
+using Microsoft.CodeAnalysis.Text;
+
+using MSTest.Analyzers.Helpers;
+
+namespace MSTest.Analyzers;
+
+/// <summary>
+/// Code fixer for <see cref="UseCooperativeCancellationForTimeoutAnalyzer"/>.
+/// </summary>
+[ExportCodeFixProvider(LanguageNames.CSharp, Name = nameof(UseCooperativeCancellationForTimeoutFixer))]
+[Shared]
+public sealed class UseCooperativeCancellationForTimeoutFixer : CodeFixProvider
+{
+    /// <inheritdoc />
+    public sealed override ImmutableArray<string> FixableDiagnosticIds { get; }
+        = ImmutableArray.Create(DiagnosticIds.UseCooperativeCancellationForTimeoutRuleId);
+
+    /// <inheritdoc />
+    public override FixAllProvider GetFixAllProvider()
+        // See https://github.com/dotnet/roslyn/blob/main/docs/analyzers/FixAllProvider.md for more information on Fix All Providers
+        => WellKnownFixAllProviders.BatchFixer;
+
+    /// <inheritdoc />
+    public sealed override async Task RegisterCodeFixesAsync(CodeFixContext context)
+    {
+        SyntaxNode root = await context.Document.GetRequiredSyntaxRootAsync(context.CancellationToken).ConfigureAwait(false);
+        Diagnostic diagnostic = context.Diagnostics[0];
+        TextSpan diagnosticSpan = diagnostic.Location.SourceSpan;
+
+        // Find the attribute syntax node identified by the diagnostic
+        SyntaxNode attributeNode = root.FindNode(diagnosticSpan, getInnermostNodeForTie: true);
+        if (attributeNode is not AttributeSyntax attributeSyntax)
+        {
+            return;
+        }
+
+        // Register a code action that will invoke the fix
+        context.RegisterCodeFix(
+            CodeAction.Create(
+                title: CodeFixResources.UseCooperativeCancellationForTimeoutFix,
+                createChangedDocument: c => AddCooperativeCancellationAsync(context.Document, attributeSyntax, c),
+                equivalenceKey: nameof(UseCooperativeCancellationForTimeoutFixer)),
+            diagnostic);
+    }
+
+    private static async Task<Document> AddCooperativeCancellationAsync(Document document, AttributeSyntax attributeSyntax, CancellationToken cancellationToken)
+    {
+        DocumentEditor editor = await DocumentEditor.CreateAsync(document, cancellationToken).ConfigureAwait(false);
+
+        AttributeSyntax newAttributeSyntax;
+
+        if (attributeSyntax.ArgumentList == null)
+        {
+            // No argument list exists, create one with CooperativeCancellation = true
+            AttributeArgumentSyntax cooperativeCancellationArg = SyntaxFactory.AttributeArgument(
+                SyntaxFactory.NameEquals("CooperativeCancellation"),
+                null,
+                SyntaxFactory.LiteralExpression(SyntaxKind.TrueLiteralExpression));
+
+            newAttributeSyntax = attributeSyntax.WithArgumentList(
+                SyntaxFactory.AttributeArgumentList(
+                    SyntaxFactory.SingletonSeparatedList(cooperativeCancellationArg)));
+        }
+        else
+        {
+            // Argument list exists, check if CooperativeCancellation is already specified
+            bool hasCooperativeCancellation = false;
+            List<AttributeArgumentSyntax> newArguments = [];
+
+            foreach (AttributeArgumentSyntax arg in attributeSyntax.ArgumentList.Arguments)
+            {
+                if (arg.NameEquals?.Name.Identifier.ValueText == "CooperativeCancellation")
+                {
+                    // Replace existing CooperativeCancellation = false with true
+                    hasCooperativeCancellation = true;
+                    AttributeArgumentSyntax newArg = arg.WithExpression(
+                        SyntaxFactory.LiteralExpression(SyntaxKind.TrueLiteralExpression));
+                    newArguments.Add(newArg);
+                }
+                else
+                {
+                    newArguments.Add(arg);
+                }
+            }
+
+            if (!hasCooperativeCancellation)
+            {
+                // Add CooperativeCancellation = true to existing arguments
+                AttributeArgumentSyntax cooperativeCancellationArg = SyntaxFactory.AttributeArgument(
+                    SyntaxFactory.NameEquals("CooperativeCancellation"),
+                    null,
+                    SyntaxFactory.LiteralExpression(SyntaxKind.TrueLiteralExpression));
+
+                newArguments.Add(cooperativeCancellationArg);
+            }
+
+            newAttributeSyntax = attributeSyntax.WithArgumentList(
+                attributeSyntax.ArgumentList.WithArguments(
+                    SyntaxFactory.SeparatedList(newArguments)));
+        }
+
+        // Replace the old attribute with the new one
+        editor.ReplaceNode(attributeSyntax, newAttributeSyntax);
+
+        return editor.GetChangedDocument();
+    }
+}
---FILE---
@@ -72,6 +72,11 @@
         <target state="translated">Nahradit konstruktor metodou TestInitialize</target>
         <note />
       </trans-unit>
+      <trans-unit id="StringAssertToAssertTitle">
+        <source>Use 'Assert.{0}' instead of 'StringAssert'</source>
+        <target state="new">Use 'Assert.{0}' instead of 'StringAssert'</target>
+        <note />
+      </trans-unit>
       <trans-unit id="TestClassShouldBeValidFix">
         <source>Fix test class signature</source>
         <target state="translated">Oprava podpisu testovací třídy</target>
@@ -97,6 +102,11 @@
         <target state="translated">Přidat [TestMethod]</target>
         <note />
       </trans-unit>
+      <trans-unit id="UseCooperativeCancellationForTimeoutFix">
+        <source>Use 'CooperativeCancellation = true'</source>
+        <target state="translated">Použijte „CooperativeCancellation = true“</target>
+        <note />
+      </trans-unit>
       <trans-unit id="UseNewerAssertThrows">
         <source>Use '{0}'</source>
         <target state="translated">Použít {0}</target>
---FILE---
@@ -72,6 +72,11 @@
         <target state="translated">Konstruktor durch TestInitialize-Methode ersetzen</target>
         <note />
       </trans-unit>
+      <trans-unit id="StringAssertToAssertTitle">
+        <source>Use 'Assert.{0}' instead of 'StringAssert'</source>
+        <target state="new">Use 'Assert.{0}' instead of 'StringAssert'</target>
+        <note />
+      </trans-unit>
       <trans-unit id="TestClassShouldBeValidFix">
         <source>Fix test class signature</source>
         <target state="translated">Testklassensignatur korrigieren</target>
@@ -97,6 +102,11 @@
         <target state="translated">„[TestMethod]“ hinzufügen</target>
         <note />
       </trans-unit>
+      <trans-unit id="UseCooperativeCancellationForTimeoutFix">
+        <source>Use 'CooperativeCancellation = true'</source>
+        <target state="translated">Verwenden Sie „CooperativeCancellation = true“.</target>
+        <note />
+      </trans-unit>
       <trans-unit id="UseNewerAssertThrows">
         <source>Use '{0}'</source>
         <target state="translated">„{0}“ verwenden</target>
---FILE---
@@ -72,6 +72,11 @@
         <target state="translated">Reemplazar constructor por el método TestInitialize</target>
         <note />
       </trans-unit>
+      <trans-unit id="StringAssertToAssertTitle">
+        <source>Use 'Assert.{0}' instead of 'StringAssert'</source>
+        <target state="new">Use 'Assert.{0}' instead of 'StringAssert'</target>
+        <note />
+      </trans-unit>
       <trans-unit id="TestClassShouldBeValidFix">
         <source>Fix test class signature</source>
         <target state="translated">Corregir firma de clase de prueba</target>
@@ -97,6 +102,11 @@
         <target state="translated">Agregar '[TestMethod]'</target>
         <note />
       </trans-unit>
+      <trans-unit id="UseCooperativeCancellationForTimeoutFix">
+        <source>Use 'CooperativeCancellation = true'</source>
+        <target state="translated">Usa "CooperativeCancellation = true"</target>
+        <note />
+      </trans-unit>
       <trans-unit id="UseNewerAssertThrows">
         <source>Use '{0}'</source>
         <target state="translated">Usar "{0}"</target>
---FILE---
@@ -72,6 +72,11 @@
         <target state="translated">Remplacer le constructeur par la méthode TestInitialize</target>
         <note />
       </trans-unit>
+      <trans-unit id="StringAssertToAssertTitle">
+        <source>Use 'Assert.{0}' instead of 'StringAssert'</source>
+        <target state="new">Use 'Assert.{0}' instead of 'StringAssert'</target>
+        <note />
+      </trans-unit>
       <trans-unit id="TestClassShouldBeValidFix">
         <source>Fix test class signature</source>
         <target state="translated">Correction de la signature de classe de test</target>
@@ -97,6 +102,11 @@
         <target state="translated">Ajouter « [TestMethod] »</target>
         <note />
       </trans-unit>
+      <trans-unit id="UseCooperativeCancellationForTimeoutFix">
+        <source>Use 'CooperativeCancellation = true'</source>
+        <target state="translated">Utilisez 'CooperativeCancellation = true'</target>
+        <note />
+      </trans-unit>
       <trans-unit id="UseNewerAssertThrows">
         <source>Use '{0}'</source>
         <target state="translated">Utiliser « {0} »</target>
---FILE---
@@ -72,6 +72,11 @@
         <target state="translated">Sostituisci costruttore con metodo TestInitialize</target>
         <note />
       </trans-unit>
+      <trans-unit id="StringAssertToAssertTitle">
+        <source>Use 'Assert.{0}' instead of 'StringAssert'</source>
+        <target state="new">Use 'Assert.{0}' instead of 'StringAssert'</target>
+        <note />
+      </trans-unit>
       <trans-unit id="TestClassShouldBeValidFix">
         <source>Fix test class signature</source>
         <target state="translated">Correggi la firma della classe di test</target>
@@ -97,6 +102,11 @@
         <target state="translated">Aggiungi '[TestMethod]'</target>
         <note />
       </trans-unit>
+      <trans-unit id="UseCooperativeCancellationForTimeoutFix">
+        <source>Use 'CooperativeCancellation = true'</source>
+        <target state="translated">Usa "CooperativeCancellation = true"</target>
+        <note />
+      </trans-unit>
       <trans-unit id="UseNewerAssertThrows">
         <source>Use '{0}'</source>
         <target state="translated">Usare ‘{0}’</target>
---FILE---
@@ -72,6 +72,11 @@
         <target state="translated">コンストラクターを TestInitialize メソッドに置き換える</target>
         <note />
       </trans-unit>
+      <trans-unit id="StringAssertToAssertTitle">
+        <source>Use 'Assert.{0}' instead of 'StringAssert'</source>
+        <target state="new">Use 'Assert.{0}' instead of 'StringAssert'</target>
+        <note />
+      </trans-unit>
       <trans-unit id="TestClassShouldBeValidFix">
         <source>Fix test class signature</source>
         <target state="translated">テスト クラスのシグネチャの修正</target>
@@ -97,6 +102,11 @@
         <target state="translated">'[TestMethod]' の追加</target>
         <note />
       </trans-unit>
+      <trans-unit id="UseCooperativeCancellationForTimeoutFix">
+        <source>Use 'CooperativeCancellation = true'</source>
+        <target state="translated">'CooperativeCancellation = true' を使用する</target>
+        <note />
+      </trans-unit>
       <trans-unit id="UseNewerAssertThrows">
         <source>Use '{0}'</source>
         <target state="translated">'{0}' を使用する</target>
---FILE---
@@ -72,6 +72,11 @@
         <target state="translated">생성자를 TestInitialize 메서드로 바꾸기</target>
         <note />
       </trans-unit>
+      <trans-unit id="StringAssertToAssertTitle">
+        <source>Use 'Assert.{0}' instead of 'StringAssert'</source>
+        <target state="new">Use 'Assert.{0}' instead of 'StringAssert'</target>
+        <note />
+      </trans-unit>
       <trans-unit id="TestClassShouldBeValidFix">
         <source>Fix test class signature</source>
         <target state="translated">테스트 클래스 서명 수정</target>
@@ -97,6 +102,11 @@
         <target state="translated">'[TestMethod]' 추가</target>
         <note />
       </trans-unit>
+      <trans-unit id="UseCooperativeCancellationForTimeoutFix">
+        <source>Use 'CooperativeCancellation = true'</source>
+        <target state="translated">'CooperativeCancellation = true'를 사용하세요.</target>
+        <note />
+      </trans-unit>
       <trans-unit id="UseNewerAssertThrows">
         <source>Use '{0}'</source>
         <target state="translated">'{0}' 사용</target>
---FILE---
@@ -72,6 +72,11 @@
         <target state="translated">Zastąp konstruktor metodą TestInitialize</target>
         <note />
       </trans-unit>
+      <trans-unit id="StringAssertToAssertTitle">
+        <source>Use 'Assert.{0}' instead of 'StringAssert'</source>
+        <target state="new">Use 'Assert.{0}' instead of 'StringAssert'</target>
+        <note />
+      </trans-unit>
       <trans-unit id="TestClassShouldBeValidFix">
         <source>Fix test class signature</source>
         <target state="translated">Napraw podpis klasy testowej</target>
@@ -97,6 +102,11 @@
         <target state="translated">Dodaj „[TestMethod]”</target>
         <note />
       </trans-unit>
+      <trans-unit id="UseCooperativeCancellationForTimeoutFix">
+        <source>Use 'CooperativeCancellation = true'</source>
+        <target state="translated">Użyj opcji „CooperativeCancellation = true”</target>
+        <note />
+      </trans-unit>
       <trans-unit id="UseNewerAssertThrows">
         <source>Use '{0}'</source>
         <target state="translated">Użyj „{0}”</target>
---FILE---
@@ -72,6 +72,11 @@
         <target state="translated">Substitua o construtor pelo método TestInitialize.</target>
         <note />
       </trans-unit>
+      <trans-unit id="StringAssertToAssertTitle">
+        <source>Use 'Assert.{0}' instead of 'StringAssert'</source>
+        <target state="new">Use 'Assert.{0}' instead of 'StringAssert'</target>
+        <note />
+      </trans-unit>
       <trans-unit id="TestClassShouldBeValidFix">
         <source>Fix test class signature</source>
         <target state="translated">Correção da assinatura de classe do teste</target>
@@ -97,6 +102,11 @@
         <target state="translated">Adicionar ''[TestMethod]"</target>
         <note />
       </trans-unit>
+      <trans-unit id="UseCooperativeCancellationForTimeoutFix">
+        <source>Use 'CooperativeCancellation = true'</source>
+        <target state="translated">Usar “CooperativoCancellation = true”</target>
+        <note />
+      </trans-unit>
       <trans-unit id="UseNewerAssertThrows">
         <source>Use '{0}'</source>
         <target state="translated">Usar "{0}"</target>
---FILE---
@@ -72,6 +72,11 @@
         <target state="translated">Заменить конструктор на метод TestInitialize</target>
         <note />
       </trans-unit>
+      <trans-unit id="StringAssertToAssertTitle">
+        <source>Use 'Assert.{0}' instead of 'StringAssert'</source>
+        <target state="new">Use 'Assert.{0}' instead of 'StringAssert'</target>
+        <note />
+      </trans-unit>
       <trans-unit id="TestClassShouldBeValidFix">
         <source>Fix test class signature</source>
         <target state="translated">Исправить подпись класса теста</target>
@@ -97,6 +102,11 @@
         <target state="translated">Добавить "[TestMethod]"</target>
         <note />
       </trans-unit>
+      <trans-unit id="UseCooperativeCancellationForTimeoutFix">
+        <source>Use 'CooperativeCancellation = true'</source>
+        <target state="translated">Использовать "CooperativeCancellation = true"</target>
+        <note />
+      </trans-unit>
       <trans-unit id="UseNewerAssertThrows">
         <source>Use '{0}'</source>
         <target state="translated">Использовать "{0}"</target>
---FILE---
@@ -72,6 +72,11 @@
         <target state="translated">Oluşturucuyu TestInitialize yöntemiyle değiştir</target>
         <note />
       </trans-unit>
+      <trans-unit id="StringAssertToAssertTitle">
+        <source>Use 'Assert.{0}' instead of 'StringAssert'</source>
+        <target state="new">Use 'Assert.{0}' instead of 'StringAssert'</target>
+        <note />
+      </trans-unit>
       <trans-unit id="TestClassShouldBeValidFix">
         <source>Fix test class signature</source>
         <target state="translated">Test sınıfı imzasını düzeltme</target>
@@ -97,6 +102,11 @@
         <target state="translated">'[TestMethod]' ekle</target>
         <note />
       </trans-unit>
+      <trans-unit id="UseCooperativeCancellationForTimeoutFix">
+        <source>Use 'CooperativeCancellation = true'</source>
+        <target state="translated">'CooperativeCancellation = true' kullanın</target>
+        <note />
+      </trans-unit>
       <trans-unit id="UseNewerAssertThrows">
         <source>Use '{0}'</source>
         <target state="translated">'{0}' kullan</target>
---FILE---
@@ -72,6 +72,11 @@
         <target state="translated">将构造函数替换为 TestInitialize 方法</target>
         <note />
       </trans-unit>
+      <trans-unit id="StringAssertToAssertTitle">
+        <source>Use 'Assert.{0}' instead of 'StringAssert'</source>
+        <target state="new">Use 'Assert.{0}' instead of 'StringAssert'</target>
+        <note />
+      </trans-unit>
       <trans-unit id="TestClassShouldBeValidFix">
         <source>Fix test class signature</source>
         <target state="translated">修复测试类签名</target>
@@ -97,6 +102,11 @@
         <target state="translated">添加“[TestMethod]”</target>
         <note />
       </trans-unit>
+      <trans-unit id="UseCooperativeCancellationForTimeoutFix">
+        <source>Use 'CooperativeCancellation = true'</source>
+        <target state="translated">使用 'CooperativeCancellation = true'</target>
+        <note />
+      </trans-unit>
       <trans-unit id="UseNewerAssertThrows">
         <source>Use '{0}'</source>
         <target state="translated">使用“{0}”</target>
---FILE---
@@ -72,6 +72,11 @@
         <target state="translated">使用 TestInitialize 方法取代建構函式</target>
         <note />
       </trans-unit>
+      <trans-unit id="StringAssertToAssertTitle">
+        <source>Use 'Assert.{0}' instead of 'StringAssert'</source>
+        <target state="new">Use 'Assert.{0}' instead of 'StringAssert'</target>
+        <note />
+      </trans-unit>
       <trans-unit id="TestClassShouldBeValidFix">
         <source>Fix test class signature</source>
         <target state="translated">修正測試類別簽章</target>
@@ -97,6 +102,11 @@
         <target state="translated">新增 '[TestMethod]'</target>
         <note />
       </trans-unit>
+      <trans-unit id="UseCooperativeCancellationForTimeoutFix">
+        <source>Use 'CooperativeCancellation = true'</source>
+        <target state="translated">使用 'CooperativeCancellation = true'</target>
+        <note />
+      </trans-unit>
       <trans-unit id="UseNewerAssertThrows">
         <source>Use '{0}'</source>
         <target state="translated">使用 '{0}'</target>
---FILE---
@@ -40,7 +40,7 @@
       <DotNetExecutable Condition="'$(OS)' == 'Windows_NT'">$(DotNetRoot)dotnet.exe</DotNetExecutable>
       <DotNetExecutable Condition="'$(DotNetExecutable)' == ''">$(DotNetRoot)dotnet</DotNetExecutable>
     </PropertyGroup>
-    <Exec Command="$(DotNetExecutable) run" WorkingDirectory="$(RepoRoot)src\Analyzers\MSTest.GlobalConfigsGenerator" EnvironmentVariables="OUTPUT_PATH=$(OutputPath)" />
+    <Exec Command="$(DotNetExecutable) run --no-build -c $(Configuration)" WorkingDirectory="$(RepoRoot)src\Analyzers\MSTest.GlobalConfigsGenerator" EnvironmentVariables="OUTPUT_PATH=$(OutputPath)" />
   </Target>
 
   <Target Name="_AddAnalyzersToOutput" DependsOnTargets="_GenerateGlobalConfigs">
---FILE---
@@ -6,3 +6,12 @@
 Rule ID | Category | Severity | Notes
 --------|----------|----------|-------
 MSTEST0044 | Design | Warning | PreferTestMethodOverDataTestMethodAnalyzer, [Documentation](https://learn.microsoft.com/dotnet/core/testing/mstest-analyzers/mstest0044)
+MSTEST0045 | Usage | Info | UseCooperativeCancellationForTimeoutAnalyzer, [Documentation](https://learn.microsoft.com/dotnet/core/testing/mstest-analyzers/mstest0045)
+MSTEST0046 | Usage | Info | StringAssertToAssertAnalyzer, [Documentation](https://learn.microsoft.com/dotnet/core/testing/mstest-analyzers/mstest0046)
+
+### Changed Rules
+
+Rule ID | New Category | New Severity | Old Category | Old Severity | Notes
+--------|--------------|--------------|--------------|--------------|-------
+MSTEST0006 | Design | Warning | Design | Info | AvoidExpectedExceptionAttributeAnalyzer
+MSTEST0039 | Usage | Warning | Usage | Info | UseNewerAssertThrowsAnalyzer
---FILE---
@@ -30,7 +30,7 @@ public sealed class AvoidExpectedExceptionAttributeAnalyzer : DiagnosticAnalyzer
         MessageFormat,
         Description,
         Category.Design,
-        DiagnosticSeverity.Info,
+        DiagnosticSeverity.Warning,
         isEnabledByDefault: true);
 
     /// <inheritdoc />
---FILE---
@@ -184,7 +184,7 @@ private static void AnalyzeAttribute(SymbolAnalysisContext context, AttributeDat
         AnalyzeGenericMethod(context, dataRowSyntax, methodSymbol, constructorArguments);
 
         // Check constructor argument types match method parameter types.
-        List<(int ConstructorArgumentIndex, int MethodParameterIndex)> typeMismatchIndices = [];
+        List<(string ParameterName, string ExpectedType, string ActualType)> typeMismatches = [];
         for (int currentArgumentIndex = 0; currentArgumentIndex < constructorArguments.Length; currentArgumentIndex++)
         {
             // Null is considered as default for non-nullable types.
@@ -205,16 +205,34 @@ private static void AnalyzeAttribute(SymbolAnalysisContext context, AttributeDat
 
             if (argumentType is not null && !argumentType.IsAssignableTo(paramType, context.Compilation))
             {
-                typeMismatchIndices.Add((currentArgumentIndex, Math.Min(currentArgumentIndex, methodSymbol.Parameters.Length - 1)));
+                int parameterIndex = Math.Min(currentArgumentIndex, methodSymbol.Parameters.Length - 1);
+                string parameterName = methodSymbol.Parameters[parameterIndex].Name;
+                string expectedType = paramType.ToDisplayString();
+                string actualType = argumentType.ToDisplayString();
+                typeMismatches.Add((parameterName, expectedType, actualType));
             }
         }
 
         // Report diagnostics if there's any type mismatch.
-        if (typeMismatchIndices.Count > 0)
+        if (typeMismatches.Count > 0)
         {
+            // Format all mismatches into a single message
+            string mismatchMessage;
+            if (typeMismatches.Count == 1)
+            {
+                (string parameterName, string expectedType, string actualType) = typeMismatches[0];
+                mismatchMessage = string.Format(CultureInfo.InvariantCulture, Resources.DataRowShouldBeValidMessageFormat_ParameterMismatch, parameterName, expectedType, actualType);
+            }
+            else
+            {
+                IEnumerable<string> mismatchDescriptions = typeMismatches.Select(m =>
+                    string.Format(CultureInfo.InvariantCulture, Resources.DataRowShouldBeValidMessageFormat_ParameterMismatch, m.ParameterName, m.ExpectedType, m.ActualType));
+                mismatchMessage = string.Join("; ", mismatchDescriptions);
+            }
+
             context.ReportDiagnostic(dataRowSyntax.CreateDiagnostic(
                 ArgumentTypeMismatchRule,
-                string.Join(", ", typeMismatchIndices)));
+                mismatchMessage));
         }
     }
 
---FILE---
@@ -49,4 +49,6 @@ internal static class DiagnosticIds
     public const string DuplicateDataRowRuleId = "MSTEST0042";
     public const string UseRetryWithTestMethodRuleId = "MSTEST0043";
     public const string PreferTestMethodOverDataTestMethodRuleId = "MSTEST0044";
+    public const string UseCooperativeCancellationForTimeoutRuleId = "MSTEST0045";
+    public const string StringAssertToAssertRuleId = "MSTEST0046";
 }
---FILE---
@@ -40,6 +40,7 @@ internal static class WellKnownTypeNames
     public const string MicrosoftVisualStudioTestToolsUnitTestingTestInitializeAttribute = "Microsoft.VisualStudio.TestTools.UnitTesting.TestInitializeAttribute";
     public const string MicrosoftVisualStudioTestToolsUnitTestingTestMethodAttribute = "Microsoft.VisualStudio.TestTools.UnitTesting.TestMethodAttribute";
     public const string MicrosoftVisualStudioTestToolsUnitTestingTestPropertyAttribute = "Microsoft.VisualStudio.TestTools.UnitTesting.TestPropertyAttribute";
+    public const string MicrosoftVisualStudioTestToolsUnitTestingTimeoutAttribute = "Microsoft.VisualStudio.TestTools.UnitTesting.TimeoutAttribute";
     public const string MicrosoftVisualStudioTestToolsUnitTestingWorkItemAttribute = "Microsoft.VisualStudio.TestTools.UnitTesting.WorkItemAttribute";
 
     public const string System = "System";
---FILE---
@@ -3,3 +3,7 @@ MSTest.Analyzers.PreferTestMethodOverDataTestMethodAnalyzer
 MSTest.Analyzers.PreferTestMethodOverDataTestMethodAnalyzer.PreferTestMethodOverDataTestMethodAnalyzer() -> void
 override MSTest.Analyzers.PreferTestMethodOverDataTestMethodAnalyzer.Initialize(Microsoft.CodeAnalysis.Diagnostics.AnalysisContext! context) -> void
 override MSTest.Analyzers.PreferTestMethodOverDataTestMethodAnalyzer.SupportedDiagnostics.get -> System.Collections.Immutable.ImmutableArray<Microsoft.CodeAnalysis.DiagnosticDescriptor!>
+MSTest.Analyzers.UseCooperativeCancellationForTimeoutAnalyzer
+MSTest.Analyzers.UseCooperativeCancellationForTimeoutAnalyzer.UseCooperativeCancellationForTimeoutAnalyzer() -> void
+override MSTest.Analyzers.UseCooperativeCancellationForTimeoutAnalyzer.Initialize(Microsoft.CodeAnalysis.Diagnostics.AnalysisContext! context) -> void
+override MSTest.Analyzers.UseCooperativeCancellationForTimeoutAnalyzer.SupportedDiagnostics.get -> System.Collections.Immutable.ImmutableArray<Microsoft.CodeAnalysis.DiagnosticDescriptor!>
---FILE---
@@ -355,14 +355,23 @@ internal static string DataRowShouldBeValidMessageFormat_ArgumentCountMismatch {
         }
         
         /// <summary>
-        ///   Looks up a localized string similar to DataRow argument type should match method parameter type. Mismatches occur at indices: {0}.
+        ///   Looks up a localized string similar to DataRow argument types do not match method parameter types. {0}.
         /// </summary>
         internal static string DataRowShouldBeValidMessageFormat_ArgumentTypeMismatch {
             get {
                 return ResourceManager.GetString("DataRowShouldBeValidMessageFormat_ArgumentTypeMismatch", resourceCulture);
             }
         }
         
+        /// <summary>
+        ///   Looks up a localized string similar to Parameter '{0}' expects type '{1}', but the provided value has type '{2}'.
+        /// </summary>
+        internal static string DataRowShouldBeValidMessageFormat_ParameterMismatch {
+            get {
+                return ResourceManager.GetString("DataRowShouldBeValidMessageFormat_ParameterMismatch", resourceCulture);
+            }
+        }
+        
         /// <summary>
         ///   Looks up a localized string similar to Found two conflicting types for generic parameter &apos;{0}&apos;. The conflicting types are &apos;{1}&apos; and &apos;{2}&apos;..
         /// </summary>
@@ -1239,5 +1248,50 @@ internal static string UseRetryWithTestMethodTitle {
                 return ResourceManager.GetString("UseRetryWithTestMethodTitle", resourceCulture);
             }
         }
+        
+        /// <summary>
+        ///   Looks up a localized string similar to Using '[Timeout]' without explicitly setting 'CooperativeCancellation = true' is discouraged. In a future version, cooperative cancellation will become the default behavior. Set 'CooperativeCancellation = true' to opt into the recommended behavior and avoid breaking changes..
+        /// </summary>
+        internal static string UseCooperativeCancellationForTimeoutDescription {
+            get {
+                return ResourceManager.GetString("UseCooperativeCancellationForTimeoutDescription", resourceCulture);
+            }
+        }
+        
+        /// <summary>
+        ///   Looks up a localized string similar to Use 'CooperativeCancellation = true' with '[Timeout]' to enable cooperative cancellation behavior.
+        /// </summary>
+        internal static string UseCooperativeCancellationForTimeoutMessageFormat {
+            get {
+                return ResourceManager.GetString("UseCooperativeCancellationForTimeoutMessageFormat", resourceCulture);
+            }
+        }
+        
+        /// <summary>
+        ///   Looks up a localized string similar to Use 'CooperativeCancellation = true' with '[Timeout]'.
+        /// </summary>
+        internal static string UseCooperativeCancellationForTimeoutTitle {
+            get {
+                return ResourceManager.GetString("UseCooperativeCancellationForTimeoutTitle", resourceCulture);
+            }
+        }
+        
+        /// <summary>
+        ///   Looks up a localized string similar to Use 'Assert.{0}' instead of 'StringAssert.{1}'.
+        /// </summary>
+        internal static string StringAssertToAssertMessageFormat {
+            get {
+                return ResourceManager.GetString("StringAssertToAssertMessageFormat", resourceCulture);
+            }
+        }
+        
+        /// <summary>
+        ///   Looks up a localized string similar to Use 'Assert' instead of 'StringAssert'.
+        /// </summary>
+        internal static string StringAssertToAssertTitle {
+            get {
+                return ResourceManager.GetString("StringAssertToAssertTitle", resourceCulture);
+            }
+        }
     }
 }
---FILE---
@@ -251,7 +251,10 @@ The type declaring these methods should also respect the following rules:
     <value>DataRow argument count should match method parameter count (constructor arguments: {0}, method parameters: {1})</value>
   </data>
   <data name="DataRowShouldBeValidMessageFormat_ArgumentTypeMismatch" xml:space="preserve">
-    <value>DataRow argument type should match method parameter type. Mismatches occur at indices: {0}</value>
+    <value>DataRow argument types do not match method parameter types. {0}</value>
+  </data>
+  <data name="DataRowShouldBeValidMessageFormat_ParameterMismatch" xml:space="preserve">
+    <value>Parameter '{0}' expects type '{1}', but the provided value has type '{2}'</value>
   </data>
   <data name="DataRowShouldBeValidMessageFormat_OnTestMethod" xml:space="preserve">
     <value>DataRow should only be set on a test method</value>
@@ -534,6 +537,12 @@ The type declaring these methods should also respect the following rules:
   <data name="UseProperAssertMethodsMessageFormat" xml:space="preserve">
     <value>Use 'Assert.{0}' instead of 'Assert.{1}'</value>
   </data>
+  <data name="StringAssertToAssertTitle" xml:space="preserve">
+    <value>Use 'Assert' instead of 'StringAssert'</value>
+  </data>
+  <data name="StringAssertToAssertMessageFormat" xml:space="preserve">
+    <value>Use 'Assert.{0}' instead of 'StringAssert.{1}'</value>
+  </data>
   <data name="DataRowShouldBeValidMessageFormat_GenericTypeArgumentNotResolved" xml:space="preserve">
     <value>The type of the generic parameter '{0}' could not be inferred.</value>
   </data>
@@ -594,4 +603,13 @@ The type declaring these methods should also respect the following rules:
   <data name="PreferTestMethodOverDataTestMethodAnalyzerDescription" xml:space="preserve">
     <value>'DataTestMethodAttribute' is obsolete and provides no additional functionality over 'TestMethodAttribute'. Use 'TestMethodAttribute' for all test methods, including parameterized tests.</value>
   </data>
+  <data name="UseCooperativeCancellationForTimeoutTitle" xml:space="preserve">
+    <value>Use 'CooperativeCancellation = true' with '[Timeout]'</value>
+  </data>
+  <data name="UseCooperativeCancellationForTimeoutMessageFormat" xml:space="preserve">
+    <value>Use 'CooperativeCancellation = true' with '[Timeout]' to enable cooperative cancellation behavior</value>
+  </data>
+  <data name="UseCooperativeCancellationForTimeoutDescription" xml:space="preserve">
+    <value>Using '[Timeout]' without explicitly setting 'CooperativeCancellation = true' is discouraged. In a future version, cooperative cancellation will become the default behavior. Set 'CooperativeCancellation = true' to opt into the recommended behavior and avoid breaking changes.</value>
+  </data>
 </root>
---FILE---
@@ -0,0 +1,128 @@
+﻿// Copyright (c) Microsoft Corporation. All rights reserved.
+// Licensed under the MIT license. See LICENSE file in the project root for full license information.
+
+using System.Collections.Immutable;
+
+using Analyzer.Utilities.Extensions;
+
+using Microsoft.CodeAnalysis;
+using Microsoft.CodeAnalysis.Diagnostics;
+using Microsoft.CodeAnalysis.Operations;
+
+using MSTest.Analyzers.Helpers;
+
+namespace MSTest.Analyzers;
+
+/// <summary>
+/// MSTEST0045: Use 'Assert' instead of 'StringAssert'.
+/// </summary>
+/// <remarks>
+/// The analyzer captures StringAssert method calls and suggests using equivalent Assert methods:
+/// <list type="bullet">
+/// <item>
+/// <description>
+/// <code>StringAssert.Contains(value, substring)</code> → <code>Assert.Contains(substring, value)</code>
+/// </description>
+/// </item>
+/// <item>
+/// <description>
+/// <code>StringAssert.StartsWith(value, substring)</code> → <code>Assert.StartsWith(substring, value)</code>
+/// </description>
+/// </item>
+/// <item>
+/// <description>
+/// <code>StringAssert.EndsWith(value, substring)</code> → <code>Assert.EndsWith(substring, value)</code>
+/// </description>
+/// </item>
+/// <item>
+/// <description>
+/// <code>StringAssert.Matches(value, pattern)</code> → <code>Assert.Matches(pattern, value)</code>
+/// </description>
+/// </item>
+/// <item>
+/// <description>
+/// <code>StringAssert.DoesNotMatch(value, pattern)</code> → <code>Assert.DoesNotMatch(pattern, value)</code>
+/// </description>
+/// </item>
+/// </list>
+/// </remarks>
+[DiagnosticAnalyzer(LanguageNames.CSharp, LanguageNames.VisualBasic)]
+internal sealed class StringAssertToAssertAnalyzer : DiagnosticAnalyzer
+{
+    /// <summary>
+    /// Key to retrieve the proper assert method name from the properties bag.
+    /// </summary>
+    internal const string ProperAssertMethodNameKey = nameof(ProperAssertMethodNameKey);
+
+    private static readonly LocalizableResourceString Title = new(nameof(Resources.StringAssertToAssertTitle), Resources.ResourceManager, typeof(Resources));
+    private static readonly LocalizableResourceString MessageFormat = new(nameof(Resources.StringAssertToAssertMessageFormat), Resources.ResourceManager, typeof(Resources));
+
+    internal static readonly DiagnosticDescriptor Rule = DiagnosticDescriptorHelper.Create(
+        DiagnosticIds.StringAssertToAssertRuleId,
+        Title,
+        MessageFormat,
+        null,
+        Category.Usage,
+        DiagnosticSeverity.Info,
+        isEnabledByDefault: true);
+
+    public override ImmutableArray<DiagnosticDescriptor> SupportedDiagnostics { get; }
+        = ImmutableArray.Create(Rule);
+
+    public override void Initialize(AnalysisContext context)
+    {
+        context.ConfigureGeneratedCodeAnalysis(GeneratedCodeAnalysisFlags.None);
+        context.EnableConcurrentExecution();
+
+        context.RegisterCompilationStartAction(context =>
+        {
+            if (!context.Compilation.TryGetOrCreateTypeByMetadataName(WellKnownTypeNames.MicrosoftVisualStudioTestToolsUnitTestingStringAssert, out INamedTypeSymbol? stringAssertTypeSymbol))
+            {
+                return;
+            }
+
+            context.RegisterOperationAction(context => AnalyzeInvocationOperation(context, stringAssertTypeSymbol), OperationKind.Invocation);
+        });
+    }
+
+    private static void AnalyzeInvocationOperation(OperationAnalysisContext context, INamedTypeSymbol stringAssertTypeSymbol)
+    {
+        var operation = (IInvocationOperation)context.Operation;
+        IMethodSymbol targetMethod = operation.TargetMethod;
+
+        if (!SymbolEqualityComparer.Default.Equals(targetMethod.ContainingType, stringAssertTypeSymbol))
+        {
+            return;
+        }
+
+        // Map StringAssert methods to their equivalent Assert methods
+        string? assertMethodName = targetMethod.Name switch
+        {
+            "Contains" => "Contains",
+            "StartsWith" => "StartsWith",
+            "EndsWith" => "EndsWith",
+            "Matches" => "MatchesRegex",
+            "DoesNotMatch" => "DoesNotMatchRegex",
+            _ => null,
+        };
+
+        if (assertMethodName == null)
+        {
+            return;
+        }
+
+        // StringAssert methods all have at least 2 arguments that need to be swapped
+        if (operation.Arguments.Length < 2)
+        {
+            return;
+        }
+
+        ImmutableDictionary<string, string?> properties = ImmutableDictionary<string, string?>.Empty.Add(ProperAssertMethodNameKey, assertMethodName);
+
+        context.ReportDiagnostic(context.Operation.CreateDiagnostic(
+            Rule,
+            properties: properties,
+            assertMethodName,
+            targetMethod.Name));
+    }
+}
---FILE---
@@ -0,0 +1,79 @@
+﻿// Copyright (c) Microsoft Corporation. All rights reserved.
+// Licensed under the MIT license. See LICENSE file in the project root for full license information.
+
+using System.Collections.Immutable;
+
+using Analyzer.Utilities.Extensions;
+
+using Microsoft.CodeAnalysis;
+using Microsoft.CodeAnalysis.Diagnostics;
+
+using MSTest.Analyzers.Helpers;
+
+namespace MSTest.Analyzers;
+
+/// <summary>
+/// MSTEST0045: <inheritdoc cref="Resources.UseCooperativeCancellationForTimeoutTitle"/>.
+/// </summary>
+[DiagnosticAnalyzer(LanguageNames.CSharp, LanguageNames.VisualBasic)]
+public sealed class UseCooperativeCancellationForTimeoutAnalyzer : DiagnosticAnalyzer
+{
+    private static readonly LocalizableResourceString Title = new(nameof(Resources.UseCooperativeCancellationForTimeoutTitle), Resources.ResourceManager, typeof(Resources));
+    private static readonly LocalizableResourceString Description = new(nameof(Resources.UseCooperativeCancellationForTimeoutDescription), Resources.ResourceManager, typeof(Resources));
+    private static readonly LocalizableResourceString MessageFormat = new(nameof(Resources.UseCooperativeCancellationForTimeoutMessageFormat), Resources.ResourceManager, typeof(Resources));
+
+    internal static readonly DiagnosticDescriptor UseCooperativeCancellationForTimeoutRule = DiagnosticDescriptorHelper.Create(
+        DiagnosticIds.UseCooperativeCancellationForTimeoutRuleId,
+        Title,
+        MessageFormat,
+        Description,
+        Category.Design,
+        DiagnosticSeverity.Info,
+        isEnabledByDefault: true);
+
+    /// <inheritdoc />
+    public override ImmutableArray<DiagnosticDescriptor> SupportedDiagnostics { get; }
+        = ImmutableArray.Create(UseCooperativeCancellationForTimeoutRule);
+
+    /// <inheritdoc />
+    public override void Initialize(AnalysisContext context)
+    {
+        context.ConfigureGeneratedCodeAnalysis(GeneratedCodeAnalysisFlags.None);
+        context.EnableConcurrentExecution();
+
+        context.RegisterCompilationStartAction(context =>
+        {
+            if (context.Compilation.TryGetOrCreateTypeByMetadataName(WellKnownTypeNames.MicrosoftVisualStudioTestToolsUnitTestingTimeoutAttribute, out INamedTypeSymbol? timeoutAttributeSymbol))
+            {
+                context.RegisterSymbolAction(
+                    context => AnalyzeSymbol(context, timeoutAttributeSymbol),
+                    SymbolKind.Method);
+            }
+        });
+    }
+
+    private static void AnalyzeSymbol(SymbolAnalysisContext context, INamedTypeSymbol timeoutAttributeSymbol)
+    {
+        var methodSymbol = (IMethodSymbol)context.Symbol;
+
+        AttributeData? timeoutAttribute = null;
+        foreach (AttributeData attribute in methodSymbol.GetAttributes())
+        {
+            if (SymbolEqualityComparer.Default.Equals(attribute.AttributeClass, timeoutAttributeSymbol))
+            {
+                timeoutAttribute = attribute;
+                break;
+            }
+        }
+
+        // Report diagnostic if CooperativeCancellation is not explicitly set to true
+        if (timeoutAttribute is not null
+            && !timeoutAttribute.NamedArguments.Any(x => x.Key == "CooperativeCancellation" && x.Value.Value is bool boolValue && boolValue))
+        {
+            if (timeoutAttribute.ApplicationSyntaxReference?.GetSyntax() is { } syntax)
+            {
+                context.ReportDiagnostic(syntax.CreateDiagnostic(UseCooperativeCancellationForTimeoutRule));
+            }
+        }
+    }
+}
---FILE---
@@ -28,7 +28,7 @@ internal sealed class UseNewerAssertThrowsAnalyzer : DiagnosticAnalyzer
         MessageFormat,
         null,
         Category.Usage,
-        DiagnosticSeverity.Info,
+        DiagnosticSeverity.Warning,
         isEnabledByDefault: true);
 
     public override ImmutableArray<DiagnosticDescriptor> SupportedDiagnostics { get; }
---FILE---
@@ -277,8 +277,13 @@ Typ deklarující tyto metody by měl také respektovat následující pravidla:
         <note />
       </trans-unit>
       <trans-unit id="DataRowShouldBeValidMessageFormat_ArgumentTypeMismatch">
-        <source>DataRow argument type should match method parameter type. Mismatches occur at indices: {0}</source>
-        <target state="translated">Typ argumentu DataRow by měl odpovídat typu parametru metody. V indexech dochází k neshodě: {0}</target>
+        <source>DataRow argument types do not match method parameter types. {0}</source>
+        <target state="new">DataRow argument types do not match method parameter types. {0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="DataRowShouldBeValidMessageFormat_ParameterMismatch">
+        <source>Parameter '{0}' expects type '{1}', but the provided value has type '{2}'</source>
+        <target state="new">Parameter '{0}' expects type '{1}', but the provided value has type '{2}'</target>
         <note />
       </trans-unit>
       <trans-unit id="DataRowShouldBeValidMessageFormat_GenericTypeArgumentConflictingTypes">
@@ -532,6 +537,16 @@ Typ deklarující tyto metody by měl také respektovat následující pravidla:
         <target state="translated">Veřejné typy by měly být testovací třídy.</target>
         <note />
       </trans-unit>
+      <trans-unit id="StringAssertToAssertMessageFormat">
+        <source>Use 'Assert.{0}' instead of 'StringAssert.{1}'</source>
+        <target state="new">Use 'Assert.{0}' instead of 'StringAssert.{1}'</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="StringAssertToAssertTitle">
+        <source>Use 'Assert' instead of 'StringAssert'</source>
+        <target state="new">Use 'Assert' instead of 'StringAssert'</target>
+        <note />
+      </trans-unit>
       <trans-unit id="TestClassShouldBeValidMessageFormat">
         <source>Test class '{0}' should be valid</source>
         <target state="translated">Testovací třída {0} by měla být platná.</target>
@@ -779,6 +794,21 @@ Typ deklarující tyto metody by měl také respektovat následující pravidla:
         <target state="translated">Použít ConditionBaseAttribute u testovacích tříd</target>
         <note />
       </trans-unit>
+      <trans-unit id="UseCooperativeCancellationForTimeoutDescription">
+        <source>Using '[Timeout]' without explicitly setting 'CooperativeCancellation = true' is discouraged. In a future version, cooperative cancellation will become the default behavior. Set 'CooperativeCancellation = true' to opt into the recommended behavior and avoid breaking changes.</source>
+        <target state="translated">Použití „[Timeout]“ bez explicitního nastavení „CooperativeCancellation = true“ se nedoporučuje. V budoucí verzi se kooperativní zrušení stane výchozím chováním. Nastavte „CooperativeCancellation = true“, abyste zapnuli doporučené chování a vyhnuli se změnám, které by mohly způsobit problémy.</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="UseCooperativeCancellationForTimeoutMessageFormat">
+        <source>Use 'CooperativeCancellation = true' with '[Timeout]' to enable cooperative cancellation behavior</source>
+        <target state="translated">Použijte „CooperativeCancellation = true“ s „[Timeout]“, abyste povolili chování kooperativního zrušení</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="UseCooperativeCancellationForTimeoutTitle">
+        <source>Use 'CooperativeCancellation = true' with '[Timeout]'</source>
+        <target state="translated">Použijte „CooperativeCancellation = true“ s „[Timeout]“</target>
+        <note />
+      </trans-unit>
       <trans-unit id="UseDeploymentItemWithTestMethodOrTestClassMessageFormat">
         <source>'[DeploymentItem]' can be specified only on test class or test method</source>
         <target state="translated">[DeploymentItem] se dá zadat jenom pro testovací třídu nebo testovací metodu.</target>
---FILE---
@@ -278,8 +278,13 @@ Der Typ, der diese Methoden deklariert, sollte auch die folgenden Regeln beachte
         <note />
       </trans-unit>
       <trans-unit id="DataRowShouldBeValidMessageFormat_ArgumentTypeMismatch">
-        <source>DataRow argument type should match method parameter type. Mismatches occur at indices: {0}</source>
-        <target state="translated">Der DataRow-Argumenttyp muss mit dem Methodenparametertyp übereinstimmen. Nichtübereinstimmungen treten bei Indizes auf: {0}</target>
+        <source>DataRow argument types do not match method parameter types. {0}</source>
+        <target state="new">DataRow argument types do not match method parameter types. {0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="DataRowShouldBeValidMessageFormat_ParameterMismatch">
+        <source>Parameter '{0}' expects type '{1}', but the provided value has type '{2}'</source>
+        <target state="new">Parameter '{0}' expects type '{1}', but the provided value has type '{2}'</target>
         <note />
       </trans-unit>
       <trans-unit id="DataRowShouldBeValidMessageFormat_GenericTypeArgumentConflictingTypes">
@@ -533,6 +538,16 @@ Der Typ, der diese Methoden deklariert, sollte auch die folgenden Regeln beachte
         <target state="translated">Öffentliche Typen sollten Testklassen sein.</target>
         <note />
       </trans-unit>
+      <trans-unit id="StringAssertToAssertMessageFormat">
+        <source>Use 'Assert.{0}' instead of 'StringAssert.{1}'</source>
+        <target state="new">Use 'Assert.{0}' instead of 'StringAssert.{1}'</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="StringAssertToAssertTitle">
+        <source>Use 'Assert' instead of 'StringAssert'</source>
+        <target state="new">Use 'Assert' instead of 'StringAssert'</target>
+        <note />
+      </trans-unit>
       <trans-unit id="TestClassShouldBeValidMessageFormat">
         <source>Test class '{0}' should be valid</source>
         <target state="translated">Die Testklasse „{0}“ muss gültig sein</target>
@@ -780,6 +795,21 @@ Der Typ, der diese Methoden deklariert, sollte auch die folgenden Regeln beachte
         <target state="translated">"ConditionBaseAttribute" für Testklassen verwenden</target>
         <note />
       </trans-unit>
+      <trans-unit id="UseCooperativeCancellationForTimeoutDescription">
+        <source>Using '[Timeout]' without explicitly setting 'CooperativeCancellation = true' is discouraged. In a future version, cooperative cancellation will become the default behavior. Set 'CooperativeCancellation = true' to opt into the recommended behavior and avoid breaking changes.</source>
+        <target state="translated">Es wird davon abgeraten, „[Timeout]“ ohne die explizite Festlegung von „CooperativeCancellation = true“ zu verwenden. In einer zukünftigen Version wird der kooperative Abbruch das Standardverhalten sein. Legen Sie „CooperativeCancellation = true“ fest, um das empfohlene Verhalten zu aktivieren und Breaking Changes zu vermeiden.</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="UseCooperativeCancellationForTimeoutMessageFormat">
+        <source>Use 'CooperativeCancellation = true' with '[Timeout]' to enable cooperative cancellation behavior</source>
+        <target state="translated">Verwenden Sie „CooperativeCancellation = true“ mit „[Timeout]“, um das kooperative Abbruchverhalten zu aktivieren.</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="UseCooperativeCancellationForTimeoutTitle">
+        <source>Use 'CooperativeCancellation = true' with '[Timeout]'</source>
+        <target state="translated">Verwenden Sie „CooperativeCancellation = true“ mit „[Timeout]“.</target>
+        <note />
+      </trans-unit>
       <trans-unit id="UseDeploymentItemWithTestMethodOrTestClassMessageFormat">
         <source>'[DeploymentItem]' can be specified only on test class or test method</source>
         <target state="translated">„[DeploymentItem]“ kann nur für die Testklasse oder Testmethode angegeben werden.</target>
---FILE---
@@ -277,8 +277,13 @@ El tipo que declara estos métodos también debe respetar las reglas siguientes:
         <note />
       </trans-unit>
       <trans-unit id="DataRowShouldBeValidMessageFormat_ArgumentTypeMismatch">
-        <source>DataRow argument type should match method parameter type. Mismatches occur at indices: {0}</source>
-        <target state="translated">El tipo de argumento DataRow debe coincidir con el tipo de parámetro de método. Se producen errores de coincidencia en los índices: {0}</target>
+        <source>DataRow argument types do not match method parameter types. {0}</source>
+        <target state="new">DataRow argument types do not match method parameter types. {0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="DataRowShouldBeValidMessageFormat_ParameterMismatch">
+        <source>Parameter '{0}' expects type '{1}', but the provided value has type '{2}'</source>
+        <target state="new">Parameter '{0}' expects type '{1}', but the provided value has type '{2}'</target>
         <note />
       </trans-unit>
       <trans-unit id="DataRowShouldBeValidMessageFormat_GenericTypeArgumentConflictingTypes">
@@ -532,6 +537,16 @@ El tipo que declara estos métodos también debe respetar las reglas siguientes:
         <target state="translated">Los tipos públicos deben ser clases de prueba</target>
         <note />
       </trans-unit>
+      <trans-unit id="StringAssertToAssertMessageFormat">
+        <source>Use 'Assert.{0}' instead of 'StringAssert.{1}'</source>
+        <target state="new">Use 'Assert.{0}' instead of 'StringAssert.{1}'</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="StringAssertToAssertTitle">
+        <source>Use 'Assert' instead of 'StringAssert'</source>
+        <target state="new">Use 'Assert' instead of 'StringAssert'</target>
+        <note />
+      </trans-unit>
       <trans-unit id="TestClassShouldBeValidMessageFormat">
         <source>Test class '{0}' should be valid</source>
         <target state="translated">La clase de prueba '{0}' debe ser válida</target>
@@ -779,6 +794,21 @@ El tipo que declara estos métodos también debe respetar las reglas siguientes:
         <target state="translated">Usar 'ConditionBaseAttribute' en clases de prueba</target>
         <note />
       </trans-unit>
+      <trans-unit id="UseCooperativeCancellationForTimeoutDescription">
+        <source>Using '[Timeout]' without explicitly setting 'CooperativeCancellation = true' is discouraged. In a future version, cooperative cancellation will become the default behavior. Set 'CooperativeCancellation = true' to opt into the recommended behavior and avoid breaking changes.</source>
+        <target state="translated">No se recomienda usar "[Timeout]" sin establecer explícitamente "CooperativeCancellation = true". En una versión futura, la cancelación cooperativa se convertirá en el comportamiento predeterminado. Establece "CooperativeCancellation = true" para participar en el comportamiento recomendado y evitar cambios importantes.</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="UseCooperativeCancellationForTimeoutMessageFormat">
+        <source>Use 'CooperativeCancellation = true' with '[Timeout]' to enable cooperative cancellation behavior</source>
+        <target state="translated">Usa "CooperativeCancellation = true" con "[Timeout]" para habilitar el comportamiento de cancelación cooperativa.</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="UseCooperativeCancellationForTimeoutTitle">
+        <source>Use 'CooperativeCancellation = true' with '[Timeout]'</source>
+        <target state="translated">Usa "CooperativeCancellation = true" con "[Timeout]"</target>
+        <note />
+      </trans-unit>
       <trans-unit id="UseDeploymentItemWithTestMethodOrTestClassMessageFormat">
         <source>'[DeploymentItem]' can be specified only on test class or test method</source>
         <target state="translated">'[DeploymentItem]' solo se puede especificar en la clase de prueba o el método de prueba</target>
---FILE---
@@ -277,8 +277,13 @@ Le type doit être une classe
         <note />
       </trans-unit>
       <trans-unit id="DataRowShouldBeValidMessageFormat_ArgumentTypeMismatch">
-        <source>DataRow argument type should match method parameter type. Mismatches occur at indices: {0}</source>
-        <target state="translated">Le type d’argument DataRow doit correspondre au type de paramètre de la méthode. Des incompatibilités se produisent aux index :{0}</target>
+        <source>DataRow argument types do not match method parameter types. {0}</source>
+        <target state="new">DataRow argument types do not match method parameter types. {0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="DataRowShouldBeValidMessageFormat_ParameterMismatch">
+        <source>Parameter '{0}' expects type '{1}', but the provided value has type '{2}'</source>
+        <target state="new">Parameter '{0}' expects type '{1}', but the provided value has type '{2}'</target>
         <note />
       </trans-unit>
       <trans-unit id="DataRowShouldBeValidMessageFormat_GenericTypeArgumentConflictingTypes">
@@ -532,6 +537,16 @@ Le type doit être une classe
         <target state="translated">Les types publics doivent être des classes de test</target>
         <note />
       </trans-unit>
+      <trans-unit id="StringAssertToAssertMessageFormat">
+        <source>Use 'Assert.{0}' instead of 'StringAssert.{1}'</source>
+        <target state="new">Use 'Assert.{0}' instead of 'StringAssert.{1}'</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="StringAssertToAssertTitle">
+        <source>Use 'Assert' instead of 'StringAssert'</source>
+        <target state="new">Use 'Assert' instead of 'StringAssert'</target>
+        <note />
+      </trans-unit>
       <trans-unit id="TestClassShouldBeValidMessageFormat">
         <source>Test class '{0}' should be valid</source>
         <target state="translated">La classe de test « {0} » doit être valide</target>
@@ -779,6 +794,21 @@ Le type doit être une classe
         <target state="translated">Utiliser 'ConditionBaseAttribute' sur les classes de test</target>
         <note />
       </trans-unit>
+      <trans-unit id="UseCooperativeCancellationForTimeoutDescription">
+        <source>Using '[Timeout]' without explicitly setting 'CooperativeCancellation = true' is discouraged. In a future version, cooperative cancellation will become the default behavior. Set 'CooperativeCancellation = true' to opt into the recommended behavior and avoid breaking changes.</source>
+        <target state="translated">L’utilisation de '[Timeout]' sans définir explicitement 'CooperativeCancellation = true' est déconseillée. Dans une future version, l’annulation coopérative deviendra le comportement par défaut. Définissez 'CooperativeCancellation = true' pour adopter le comportement recommandé et éviter les changements incompatibles.</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="UseCooperativeCancellationForTimeoutMessageFormat">
+        <source>Use 'CooperativeCancellation = true' with '[Timeout]' to enable cooperative cancellation behavior</source>
+        <target state="translated">Utilisez 'CooperativeCancellation = true' avec '[Timeout]' pour activer le comportement d’annulation coopératif</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="UseCooperativeCancellationForTimeoutTitle">
+        <source>Use 'CooperativeCancellation = true' with '[Timeout]'</source>
+        <target state="translated">Utiliser 'CooperativeCancellation = true' avec '[Timeout]'</target>
+        <note />
+      </trans-unit>
       <trans-unit id="UseDeploymentItemWithTestMethodOrTestClassMessageFormat">
         <source>'[DeploymentItem]' can be specified only on test class or test method</source>
         <target state="translated">« [DeploymentItem] » ne peut être spécifié que sur une classe de test ou une méthode de test</target>
---FILE---
@@ -277,8 +277,13 @@ Anche il tipo che dichiara questi metodi deve rispettare le regole seguenti:
         <note />
       </trans-unit>
       <trans-unit id="DataRowShouldBeValidMessageFormat_ArgumentTypeMismatch">
-        <source>DataRow argument type should match method parameter type. Mismatches occur at indices: {0}</source>
-        <target state="translated">Il tipo di argomento di DataRow deve corrispondere al tipo di parametro del metodo. Errori di corrispondenza in corrispondenza degli indici: {0}</target>
+        <source>DataRow argument types do not match method parameter types. {0}</source>
+        <target state="new">DataRow argument types do not match method parameter types. {0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="DataRowShouldBeValidMessageFormat_ParameterMismatch">
+        <source>Parameter '{0}' expects type '{1}', but the provided value has type '{2}'</source>
+        <target state="new">Parameter '{0}' expects type '{1}', but the provided value has type '{2}'</target>
         <note />
       </trans-unit>
       <trans-unit id="DataRowShouldBeValidMessageFormat_GenericTypeArgumentConflictingTypes">
@@ -532,6 +537,16 @@ Anche il tipo che dichiara questi metodi deve rispettare le regole seguenti:
         <target state="translated">I tipi di pubblico dovrebbero essere classi di test</target>
         <note />
       </trans-unit>
+      <trans-unit id="StringAssertToAssertMessageFormat">
+        <source>Use 'Assert.{0}' instead of 'StringAssert.{1}'</source>
+        <target state="new">Use 'Assert.{0}' instead of 'StringAssert.{1}'</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="StringAssertToAssertTitle">
+        <source>Use 'Assert' instead of 'StringAssert'</source>
+        <target state="new">Use 'Assert' instead of 'StringAssert'</target>
+        <note />
+      </trans-unit>
       <trans-unit id="TestClassShouldBeValidMessageFormat">
         <source>Test class '{0}' should be valid</source>
         <target state="translated">La classe di test '{0}' deve essere valida</target>
@@ -779,6 +794,21 @@ Anche il tipo che dichiara questi metodi deve rispettare le regole seguenti:
         <target state="translated">Usa 'ConditionBaseAttribute' nelle classi di test</target>
         <note />
       </trans-unit>
+      <trans-unit id="UseCooperativeCancellationForTimeoutDescription">
+        <source>Using '[Timeout]' without explicitly setting 'CooperativeCancellation = true' is discouraged. In a future version, cooperative cancellation will become the default behavior. Set 'CooperativeCancellation = true' to opt into the recommended behavior and avoid breaking changes.</source>
+        <target state="translated">L'uso di "[Timeout]" senza impostare esplicitamente "CooperativeCancellation = true" è sconsigliato. In una versione futura l'annullamento cooperativo diventerà il comportamento predefinito. Impostare "CooperativeCancellation = true" per acconsentire esplicitamente al comportamento consigliato ed evitare modifiche che causano un'interruzione.</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="UseCooperativeCancellationForTimeoutMessageFormat">
+        <source>Use 'CooperativeCancellation = true' with '[Timeout]' to enable cooperative cancellation behavior</source>
+        <target state="translated">Usare "CooperativeCancellation = true" con "[Timeout]" per abilitare il comportamento di annullamento cooperativo</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="UseCooperativeCancellationForTimeoutTitle">
+        <source>Use 'CooperativeCancellation = true' with '[Timeout]'</source>
+        <target state="translated">Usa "CooperativeCancellation = true" con "[Timeout]"</target>
+        <note />
+      </trans-unit>
       <trans-unit id="UseDeploymentItemWithTestMethodOrTestClassMessageFormat">
         <source>'[DeploymentItem]' can be specified only on test class or test method</source>
         <target state="translated">'[DeploymentItem]' può essere specificato solo per la classe di test o il metodo di test</target>
---FILE---
@@ -277,8 +277,13 @@ The type declaring these methods should also respect the following rules:
         <note />
       </trans-unit>
       <trans-unit id="DataRowShouldBeValidMessageFormat_ArgumentTypeMismatch">
-        <source>DataRow argument type should match method parameter type. Mismatches occur at indices: {0}</source>
-        <target state="translated">DataRow 引数の型は、メソッド パラメーターの型と一致させる必要があります。インデックスで不一致が発生しました: {0}</target>
+        <source>DataRow argument types do not match method parameter types. {0}</source>
+        <target state="new">DataRow argument types do not match method parameter types. {0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="DataRowShouldBeValidMessageFormat_ParameterMismatch">
+        <source>Parameter '{0}' expects type '{1}', but the provided value has type '{2}'</source>
+        <target state="new">Parameter '{0}' expects type '{1}', but the provided value has type '{2}'</target>
         <note />
       </trans-unit>
       <trans-unit id="DataRowShouldBeValidMessageFormat_GenericTypeArgumentConflictingTypes">
@@ -532,6 +537,16 @@ The type declaring these methods should also respect the following rules:
         <target state="translated">パブリック型はテスト クラスである必要があります</target>
         <note />
       </trans-unit>
+      <trans-unit id="StringAssertToAssertMessageFormat">
+        <source>Use 'Assert.{0}' instead of 'StringAssert.{1}'</source>
+        <target state="new">Use 'Assert.{0}' instead of 'StringAssert.{1}'</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="StringAssertToAssertTitle">
+        <source>Use 'Assert' instead of 'StringAssert'</source>
+        <target state="new">Use 'Assert' instead of 'StringAssert'</target>
+        <note />
+      </trans-unit>
       <trans-unit id="TestClassShouldBeValidMessageFormat">
         <source>Test class '{0}' should be valid</source>
         <target state="translated">テスト クラス '{0}' は有効である必要があります</target>
@@ -779,6 +794,21 @@ The type declaring these methods should also respect the following rules:
         <target state="translated">テスト クラスで 'ConditionBaseAttribute' を使用する</target>
         <note />
       </trans-unit>
+      <trans-unit id="UseCooperativeCancellationForTimeoutDescription">
+        <source>Using '[Timeout]' without explicitly setting 'CooperativeCancellation = true' is discouraged. In a future version, cooperative cancellation will become the default behavior. Set 'CooperativeCancellation = true' to opt into the recommended behavior and avoid breaking changes.</source>
+        <target state="translated">'CooperativeCancellation = true' を明示的にを設定せずに '[Timeout]' を使用することは推奨されません。将来のバージョンでは、協調的キャンセルが既定の動作になります。推奨される動作をオプトインし、破壊的な変更を避けるために、'CooperativeCancellation = true' を設定します。</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="UseCooperativeCancellationForTimeoutMessageFormat">
+        <source>Use 'CooperativeCancellation = true' with '[Timeout]' to enable cooperative cancellation behavior</source>
+        <target state="translated">'[Timeout]' と共に 'CooperativeCancellation = true' を使用して、協調的キャンセルの動作を有効にします</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="UseCooperativeCancellationForTimeoutTitle">
+        <source>Use 'CooperativeCancellation = true' with '[Timeout]'</source>
+        <target state="translated">'[Timeout]' と共に 'CooperativeCancellation = true' を使用する</target>
+        <note />
+      </trans-unit>
       <trans-unit id="UseDeploymentItemWithTestMethodOrTestClassMessageFormat">
         <source>'[DeploymentItem]' can be specified only on test class or test method</source>
         <target state="translated">'[DeploymentItem]' は、テスト クラスまたはテスト メソッドでのみ指定できます</target>
---FILE---
@@ -277,8 +277,13 @@ The type declaring these methods should also respect the following rules:
         <note />
       </trans-unit>
       <trans-unit id="DataRowShouldBeValidMessageFormat_ArgumentTypeMismatch">
-        <source>DataRow argument type should match method parameter type. Mismatches occur at indices: {0}</source>
-        <target state="translated">DataRow 인수 형식은 메서드 매개 변수 형식과 일치해야 합니다. 인덱스에서 불일치 발생: {0}</target>
+        <source>DataRow argument types do not match method parameter types. {0}</source>
+        <target state="new">DataRow argument types do not match method parameter types. {0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="DataRowShouldBeValidMessageFormat_ParameterMismatch">
+        <source>Parameter '{0}' expects type '{1}', but the provided value has type '{2}'</source>
+        <target state="new">Parameter '{0}' expects type '{1}', but the provided value has type '{2}'</target>
         <note />
       </trans-unit>
       <trans-unit id="DataRowShouldBeValidMessageFormat_GenericTypeArgumentConflictingTypes">
@@ -532,6 +537,16 @@ The type declaring these methods should also respect the following rules:
         <target state="translated">공용 형식은 테스트 클래스여야 합니다.</target>
         <note />
       </trans-unit>
+      <trans-unit id="StringAssertToAssertMessageFormat">
+        <source>Use 'Assert.{0}' instead of 'StringAssert.{1}'</source>
+        <target state="new">Use 'Assert.{0}' instead of 'StringAssert.{1}'</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="StringAssertToAssertTitle">
+        <source>Use 'Assert' instead of 'StringAssert'</source>
+        <target state="new">Use 'Assert' instead of 'StringAssert'</target>
+        <note />
+      </trans-unit>
       <trans-unit id="TestClassShouldBeValidMessageFormat">
         <source>Test class '{0}' should be valid</source>
         <target state="translated">테스트 클래스 '{0}'은(는) 유효해야 합니다.</target>
@@ -779,6 +794,21 @@ The type declaring these methods should also respect the following rules:
         <target state="translated">테스트 클래스에 'ConditionBaseAttribute' 사용</target>
         <note />
       </trans-unit>
+      <trans-unit id="UseCooperativeCancellationForTimeoutDescription">
+        <source>Using '[Timeout]' without explicitly setting 'CooperativeCancellation = true' is discouraged. In a future version, cooperative cancellation will become the default behavior. Set 'CooperativeCancellation = true' to opt into the recommended behavior and avoid breaking changes.</source>
+        <target state="translated">'CooperativeCancellation = true'를 명시적으로 설정하지 않고 '[Timeout]'을 사용하는 것은 권장되지 않습니다. 향후 버전에서는 협동 취소가 기본 동작으로 설정될 것입니다. 권장 동작을 선택하고 변경 사항으로 인한 문제를 피하려면 'CooperativeCancellation = true'를 설정하세요.</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="UseCooperativeCancellationForTimeoutMessageFormat">
+        <source>Use 'CooperativeCancellation = true' with '[Timeout]' to enable cooperative cancellation behavior</source>
+        <target state="translated">'[Timeout]'와 함께 'CooperativeCancellation = true'를 사용하여 협동 취소 동작을 활성화하세요.</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="UseCooperativeCancellationForTimeoutTitle">
+        <source>Use 'CooperativeCancellation = true' with '[Timeout]'</source>
+        <target state="translated">'[Timeout]'와 함께 'CooperativeCancellation = true'를 사용하세요.</target>
+        <note />
+      </trans-unit>
       <trans-unit id="UseDeploymentItemWithTestMethodOrTestClassMessageFormat">
         <source>'[DeploymentItem]' can be specified only on test class or test method</source>
         <target state="translated">'[DeploymentItem]'은(는) 테스트 클래스 또는 테스트 메서드에만 지정할 수 있습니다.</target>
---FILE---
@@ -277,8 +277,13 @@ Typ deklarujący te metody powinien również przestrzegać następujących regu
         <note />
       </trans-unit>
       <trans-unit id="DataRowShouldBeValidMessageFormat_ArgumentTypeMismatch">
-        <source>DataRow argument type should match method parameter type. Mismatches occur at indices: {0}</source>
-        <target state="translated">Typ argumentu DataRow powinien być zgodny z typem parametru metody. W indeksach występują niezgodności: {0}</target>
+        <source>DataRow argument types do not match method parameter types. {0}</source>
+        <target state="new">DataRow argument types do not match method parameter types. {0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="DataRowShouldBeValidMessageFormat_ParameterMismatch">
+        <source>Parameter '{0}' expects type '{1}', but the provided value has type '{2}'</source>
+        <target state="new">Parameter '{0}' expects type '{1}', but the provided value has type '{2}'</target>
         <note />
       </trans-unit>
       <trans-unit id="DataRowShouldBeValidMessageFormat_GenericTypeArgumentConflictingTypes">
@@ -532,6 +537,16 @@ Typ deklarujący te metody powinien również przestrzegać następujących regu
         <target state="translated">Typy publiczne powinny być klasami testowymi</target>
         <note />
       </trans-unit>
+      <trans-unit id="StringAssertToAssertMessageFormat">
+        <source>Use 'Assert.{0}' instead of 'StringAssert.{1}'</source>
+        <target state="new">Use 'Assert.{0}' instead of 'StringAssert.{1}'</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="StringAssertToAssertTitle">
+        <source>Use 'Assert' instead of 'StringAssert'</source>
+        <target state="new">Use 'Assert' instead of 'StringAssert'</target>
+        <note />
+      </trans-unit>
       <trans-unit id="TestClassShouldBeValidMessageFormat">
         <source>Test class '{0}' should be valid</source>
         <target state="translated">Klasa testowa „{0}” powinna być prawidłowa</target>
@@ -779,6 +794,21 @@ Typ deklarujący te metody powinien również przestrzegać następujących regu
         <target state="translated">Użyj atrybutu "ConditionBaseAttribute" w klasach testu</target>
         <note />
       </trans-unit>
+      <trans-unit id="UseCooperativeCancellationForTimeoutDescription">
+        <source>Using '[Timeout]' without explicitly setting 'CooperativeCancellation = true' is discouraged. In a future version, cooperative cancellation will become the default behavior. Set 'CooperativeCancellation = true' to opt into the recommended behavior and avoid breaking changes.</source>
+        <target state="translated">Nie rekomenduje się używania elementu „[Timeout]” bez jawnego ustawiania wartości „CooperativeCancellation = true”. W przyszłej wersji anulowanie trybu współpracy będzie zachowaniem domyślnym. Ustaw opcję „CooperativeCancellation = true”, aby włączyć rekomendowane zachowanie i uniknąć zmian powodujących niezgodność.</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="UseCooperativeCancellationForTimeoutMessageFormat">
+        <source>Use 'CooperativeCancellation = true' with '[Timeout]' to enable cooperative cancellation behavior</source>
+        <target state="translated">Użyj opcji „CooperativeCancellation = true” z limitem czasu „[Timeout]”, aby włączyć zachowanie anulowania trybu współpracy</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="UseCooperativeCancellationForTimeoutTitle">
+        <source>Use 'CooperativeCancellation = true' with '[Timeout]'</source>
+        <target state="translated">Użyj opcji „CooperativeCancellation = true” w limitem czasu „[Timeout]”</target>
+        <note />
+      </trans-unit>
       <trans-unit id="UseDeploymentItemWithTestMethodOrTestClassMessageFormat">
         <source>'[DeploymentItem]' can be specified only on test class or test method</source>
         <target state="translated">Element „[DeploymentItem]” można określić tylko dla klasy testowej lub metody testowej</target>
---FILE---
@@ -277,8 +277,13 @@ O tipo que declara esses métodos também deve respeitar as seguintes regras:
         <note />
       </trans-unit>
       <trans-unit id="DataRowShouldBeValidMessageFormat_ArgumentTypeMismatch">
-        <source>DataRow argument type should match method parameter type. Mismatches occur at indices: {0}</source>
-        <target state="translated">O tipo de argumento DataRow deve corresponder ao tipo de parâmetro do método. Incompatibilidades ocorrem nos índices: {0}</target>
+        <source>DataRow argument types do not match method parameter types. {0}</source>
+        <target state="new">DataRow argument types do not match method parameter types. {0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="DataRowShouldBeValidMessageFormat_ParameterMismatch">
+        <source>Parameter '{0}' expects type '{1}', but the provided value has type '{2}'</source>
+        <target state="new">Parameter '{0}' expects type '{1}', but the provided value has type '{2}'</target>
         <note />
       </trans-unit>
       <trans-unit id="DataRowShouldBeValidMessageFormat_GenericTypeArgumentConflictingTypes">
@@ -532,6 +537,16 @@ O tipo que declara esses métodos também deve respeitar as seguintes regras:
         <target state="translated">Os tipos públicos devem ser classes de teste</target>
         <note />
       </trans-unit>
+      <trans-unit id="StringAssertToAssertMessageFormat">
+        <source>Use 'Assert.{0}' instead of 'StringAssert.{1}'</source>
+        <target state="new">Use 'Assert.{0}' instead of 'StringAssert.{1}'</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="StringAssertToAssertTitle">
+        <source>Use 'Assert' instead of 'StringAssert'</source>
+        <target state="new">Use 'Assert' instead of 'StringAssert'</target>
+        <note />
+      </trans-unit>
       <trans-unit id="TestClassShouldBeValidMessageFormat">
         <source>Test class '{0}' should be valid</source>
         <target state="translated">A classe de teste ''{0}'' deve ser válida</target>
@@ -779,6 +794,21 @@ O tipo que declara esses métodos também deve respeitar as seguintes regras:
         <target state="translated">Usar 'ConditionBaseAttribute' em classes de teste</target>
         <note />
       </trans-unit>
+      <trans-unit id="UseCooperativeCancellationForTimeoutDescription">
+        <source>Using '[Timeout]' without explicitly setting 'CooperativeCancellation = true' is discouraged. In a future version, cooperative cancellation will become the default behavior. Set 'CooperativeCancellation = true' to opt into the recommended behavior and avoid breaking changes.</source>
+        <target state="translated">Usar '\[Timeout]' sem definir explicitamente 'CooperativeCancellation = true' não é recomendado. Em uma versão futura, o cancelamento cooperativo se tornará o comportamento padrão. Defina 'CooperativeCancellation = true' para optar pelo comportamento recomendado e evitar quebras.</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="UseCooperativeCancellationForTimeoutMessageFormat">
+        <source>Use 'CooperativeCancellation = true' with '[Timeout]' to enable cooperative cancellation behavior</source>
+        <target state="translated">Use 'CooperativeCancellation = true' com '\[Timeout]' para habilitar o comportamento de cancelamento cooperativo</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="UseCooperativeCancellationForTimeoutTitle">
+        <source>Use 'CooperativeCancellation = true' with '[Timeout]'</source>
+        <target state="translated">Use 'CooperativeCancellation = true' com '\[Timeout]'</target>
+        <note />
+      </trans-unit>
       <trans-unit id="UseDeploymentItemWithTestMethodOrTestClassMessageFormat">
         <source>'[DeploymentItem]' can be specified only on test class or test method</source>
         <target state="translated">'[DeploymentItem]' pode ser especificado apenas na classe de teste ou método de teste</target>
---FILE---
@@ -283,8 +283,13 @@ The type declaring these methods should also respect the following rules:
         <note />
       </trans-unit>
       <trans-unit id="DataRowShouldBeValidMessageFormat_ArgumentTypeMismatch">
-        <source>DataRow argument type should match method parameter type. Mismatches occur at indices: {0}</source>
-        <target state="translated">Тип аргумента DataRow должен соответствовать типу параметра метода. Обнаружены несовпадения в следующих индексах: {0}</target>
+        <source>DataRow argument types do not match method parameter types. {0}</source>
+        <target state="new">DataRow argument types do not match method parameter types. {0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="DataRowShouldBeValidMessageFormat_ParameterMismatch">
+        <source>Parameter '{0}' expects type '{1}', but the provided value has type '{2}'</source>
+        <target state="new">Parameter '{0}' expects type '{1}', but the provided value has type '{2}'</target>
         <note />
       </trans-unit>
       <trans-unit id="DataRowShouldBeValidMessageFormat_GenericTypeArgumentConflictingTypes">
@@ -538,6 +543,16 @@ The type declaring these methods should also respect the following rules:
         <target state="translated">Общедоступные типы должны быть тестовыми классами</target>
         <note />
       </trans-unit>
+      <trans-unit id="StringAssertToAssertMessageFormat">
+        <source>Use 'Assert.{0}' instead of 'StringAssert.{1}'</source>
+        <target state="new">Use 'Assert.{0}' instead of 'StringAssert.{1}'</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="StringAssertToAssertTitle">
+        <source>Use 'Assert' instead of 'StringAssert'</source>
+        <target state="new">Use 'Assert' instead of 'StringAssert'</target>
+        <note />
+      </trans-unit>
       <trans-unit id="TestClassShouldBeValidMessageFormat">
         <source>Test class '{0}' should be valid</source>
         <target state="translated">Тестовый класс "{0}" должен быть допустимым</target>
@@ -791,6 +806,21 @@ The type declaring these methods should also respect the following rules:
         <target state="translated">Использовать ConditionBaseAttribute для тестовых классов</target>
         <note />
       </trans-unit>
+      <trans-unit id="UseCooperativeCancellationForTimeoutDescription">
+        <source>Using '[Timeout]' without explicitly setting 'CooperativeCancellation = true' is discouraged. In a future version, cooperative cancellation will become the default behavior. Set 'CooperativeCancellation = true' to opt into the recommended behavior and avoid breaking changes.</source>
+        <target state="translated">Использование "[Timeout]" без явной настройки "CooperativeCancellation = true" не рекомендуется. В будущей версии кооперативная отмена станет поведением по умолчанию. Настройте "CooperativeCancellation = true", чтобы согласиться с рекомендуемым поведением и избежать критических изменений.</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="UseCooperativeCancellationForTimeoutMessageFormat">
+        <source>Use 'CooperativeCancellation = true' with '[Timeout]' to enable cooperative cancellation behavior</source>
+        <target state="translated">Используйте "CooperativeCancellation = true" с "[Timeout]", чтобы включить поведение кооперативной отмены</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="UseCooperativeCancellationForTimeoutTitle">
+        <source>Use 'CooperativeCancellation = true' with '[Timeout]'</source>
+        <target state="translated">Использовать "CooperativeCancellation = true" с "[Timeout]"</target>
+        <note />
+      </trans-unit>
       <trans-unit id="UseDeploymentItemWithTestMethodOrTestClassMessageFormat">
         <source>'[DeploymentItem]' can be specified only on test class or test method</source>
         <target state="translated">Указать "[DeploymentItem]" можно только для тестового класса или метода.</target>
---FILE---
@@ -277,8 +277,13 @@ Bu yöntemleri bildiren tipin ayrıca aşağıdaki kurallara uyması gerekir:
         <note />
       </trans-unit>
       <trans-unit id="DataRowShouldBeValidMessageFormat_ArgumentTypeMismatch">
-        <source>DataRow argument type should match method parameter type. Mismatches occur at indices: {0}</source>
-        <target state="translated">DataRow bağımsız değişken türü, yöntem parametresinin türüyle eşleşmelidir. Dizinler sırasında uyuşmazlıklar oluştu: {0}</target>
+        <source>DataRow argument types do not match method parameter types. {0}</source>
+        <target state="new">DataRow argument types do not match method parameter types. {0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="DataRowShouldBeValidMessageFormat_ParameterMismatch">
+        <source>Parameter '{0}' expects type '{1}', but the provided value has type '{2}'</source>
+        <target state="new">Parameter '{0}' expects type '{1}', but the provided value has type '{2}'</target>
         <note />
       </trans-unit>
       <trans-unit id="DataRowShouldBeValidMessageFormat_GenericTypeArgumentConflictingTypes">
@@ -532,6 +537,16 @@ Bu yöntemleri bildiren tipin ayrıca aşağıdaki kurallara uyması gerekir:
         <target state="translated">Genel türler test sınıfları olmalıdır</target>
         <note />
       </trans-unit>
+      <trans-unit id="StringAssertToAssertMessageFormat">
+        <source>Use 'Assert.{0}' instead of 'StringAssert.{1}'</source>
+        <target state="new">Use 'Assert.{0}' instead of 'StringAssert.{1}'</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="StringAssertToAssertTitle">
+        <source>Use 'Assert' instead of 'StringAssert'</source>
+        <target state="new">Use 'Assert' instead of 'StringAssert'</target>
+        <note />
+      </trans-unit>
       <trans-unit id="TestClassShouldBeValidMessageFormat">
         <source>Test class '{0}' should be valid</source>
         <target state="translated">'{0}' test sınıfı geçerli olmalıdır</target>
@@ -781,6 +796,21 @@ Bu yöntemleri bildiren tipin ayrıca aşağıdaki kurallara uyması gerekir:
         <target state="translated">Test sınıflarda 'ConditionBaseAttribute' kullanın</target>
         <note />
       </trans-unit>
+      <trans-unit id="UseCooperativeCancellationForTimeoutDescription">
+        <source>Using '[Timeout]' without explicitly setting 'CooperativeCancellation = true' is discouraged. In a future version, cooperative cancellation will become the default behavior. Set 'CooperativeCancellation = true' to opt into the recommended behavior and avoid breaking changes.</source>
+        <target state="translated">'[Timeout]' ayarını 'CooperativeCancellation = true' olarak açıkça ayarlamadan kullanmak önerilmez. Gelecek bir sürümde, birlikte iptal etme varsayılan davranış haline gelecektir. Önerilen davranışı kabul etmek ve uyumsuzlukları önlemek için 'CooperativeCancellation = true' değerini ayarlayın.</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="UseCooperativeCancellationForTimeoutMessageFormat">
+        <source>Use 'CooperativeCancellation = true' with '[Timeout]' to enable cooperative cancellation behavior</source>
+        <target state="translated">'[Timeout]' ile 'CooperativeCancellation = true' kullanarak birlikte iptal etme davranışını etkinleştirin</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="UseCooperativeCancellationForTimeoutTitle">
+        <source>Use 'CooperativeCancellation = true' with '[Timeout]'</source>
+        <target state="translated">'[Timeout]' ile 'CooperativeCancellation = true' kullanın</target>
+        <note />
+      </trans-unit>
       <trans-unit id="UseDeploymentItemWithTestMethodOrTestClassMessageFormat">
         <source>'[DeploymentItem]' can be specified only on test class or test method</source>
         <target state="translated">'[DeploymentItem]' yalnızca test sınıfında veya test yönteminde belirtilebilir</target>
---FILE---
@@ -277,8 +277,13 @@ The type declaring these methods should also respect the following rules:
         <note />
       </trans-unit>
       <trans-unit id="DataRowShouldBeValidMessageFormat_ArgumentTypeMismatch">
-        <source>DataRow argument type should match method parameter type. Mismatches occur at indices: {0}</source>
-        <target state="translated">DataRow 参数类型应与方法参数类型匹配。索引处出现不匹配: {0}</target>
+        <source>DataRow argument types do not match method parameter types. {0}</source>
+        <target state="new">DataRow argument types do not match method parameter types. {0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="DataRowShouldBeValidMessageFormat_ParameterMismatch">
+        <source>Parameter '{0}' expects type '{1}', but the provided value has type '{2}'</source>
+        <target state="new">Parameter '{0}' expects type '{1}', but the provided value has type '{2}'</target>
         <note />
       </trans-unit>
       <trans-unit id="DataRowShouldBeValidMessageFormat_GenericTypeArgumentConflictingTypes">
@@ -532,6 +537,16 @@ The type declaring these methods should also respect the following rules:
         <target state="translated">公共类型应为测试类</target>
         <note />
       </trans-unit>
+      <trans-unit id="StringAssertToAssertMessageFormat">
+        <source>Use 'Assert.{0}' instead of 'StringAssert.{1}'</source>
+        <target state="new">Use 'Assert.{0}' instead of 'StringAssert.{1}'</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="StringAssertToAssertTitle">
+        <source>Use 'Assert' instead of 'StringAssert'</source>
+        <target state="new">Use 'Assert' instead of 'StringAssert'</target>
+        <note />
+      </trans-unit>
       <trans-unit id="TestClassShouldBeValidMessageFormat">
         <source>Test class '{0}' should be valid</source>
         <target state="translated">测试类“{0}”应该有效</target>
@@ -779,6 +794,21 @@ The type declaring these methods should also respect the following rules:
         <target state="translated">对测试类使用 “ConditionBaseAttribute”</target>
         <note />
       </trans-unit>
+      <trans-unit id="UseCooperativeCancellationForTimeoutDescription">
+        <source>Using '[Timeout]' without explicitly setting 'CooperativeCancellation = true' is discouraged. In a future version, cooperative cancellation will become the default behavior. Set 'CooperativeCancellation = true' to opt into the recommended behavior and avoid breaking changes.</source>
+        <target state="translated">不建议在不显式设置 'CooperativeCancellation = true' 的情况下使用 '[Timeout]'。在将来的版本中，协作取消将成为默认行为。设置 'CooperativeCancellation = true' 以选择加入建议的行为，并避免中断性变更。</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="UseCooperativeCancellationForTimeoutMessageFormat">
+        <source>Use 'CooperativeCancellation = true' with '[Timeout]' to enable cooperative cancellation behavior</source>
+        <target state="translated">将 'CooperativeCancellation = true' 与 '[Timeout]' 配合使用以启用协作取消行为</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="UseCooperativeCancellationForTimeoutTitle">
+        <source>Use 'CooperativeCancellation = true' with '[Timeout]'</source>
+        <target state="translated">将 'CooperativeCancellation = true' 与 '[Timeout]' 配合使用</target>
+        <note />
+      </trans-unit>
       <trans-unit id="UseDeploymentItemWithTestMethodOrTestClassMessageFormat">
         <source>'[DeploymentItem]' can be specified only on test class or test method</source>
         <target state="translated">只能对测试类或测试方法指定 "[DeploymentItem]"</target>
---FILE---
@@ -277,8 +277,13 @@ The type declaring these methods should also respect the following rules:
         <note />
       </trans-unit>
       <trans-unit id="DataRowShouldBeValidMessageFormat_ArgumentTypeMismatch">
-        <source>DataRow argument type should match method parameter type. Mismatches occur at indices: {0}</source>
-        <target state="translated">DataRow 引數類型應符合方法參數類型。索引發生不符: {0}</target>
+        <source>DataRow argument types do not match method parameter types. {0}</source>
+        <target state="new">DataRow argument types do not match method parameter types. {0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="DataRowShouldBeValidMessageFormat_ParameterMismatch">
+        <source>Parameter '{0}' expects type '{1}', but the provided value has type '{2}'</source>
+        <target state="new">Parameter '{0}' expects type '{1}', but the provided value has type '{2}'</target>
         <note />
       </trans-unit>
       <trans-unit id="DataRowShouldBeValidMessageFormat_GenericTypeArgumentConflictingTypes">
@@ -532,6 +537,16 @@ The type declaring these methods should also respect the following rules:
         <target state="translated">公用類型應為測試類別</target>
         <note />
       </trans-unit>
+      <trans-unit id="StringAssertToAssertMessageFormat">
+        <source>Use 'Assert.{0}' instead of 'StringAssert.{1}'</source>
+        <target state="new">Use 'Assert.{0}' instead of 'StringAssert.{1}'</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="StringAssertToAssertTitle">
+        <source>Use 'Assert' instead of 'StringAssert'</source>
+        <target state="new">Use 'Assert' instead of 'StringAssert'</target>
+        <note />
+      </trans-unit>
       <trans-unit id="TestClassShouldBeValidMessageFormat">
         <source>Test class '{0}' should be valid</source>
         <target state="translated">測試類別 '{0}' 應為有效</target>
@@ -779,6 +794,21 @@ The type declaring these methods should also respect the following rules:
         <target state="translated">在測試類別上使用 'ConditionBaseAttribute'</target>
         <note />
       </trans-unit>
+      <trans-unit id="UseCooperativeCancellationForTimeoutDescription">
+        <source>Using '[Timeout]' without explicitly setting 'CooperativeCancellation = true' is discouraged. In a future version, cooperative cancellation will become the default behavior. Set 'CooperativeCancellation = true' to opt into the recommended behavior and avoid breaking changes.</source>
+        <target state="translated">在未明確設定 'CooperativeCancellation = true' 的情況下，不建議使用 '[Timeout]'。在未來的版本中，合作取消將成為預設行為。請設定 'CooperativeCancellation = true' 以選擇加入推薦的行為，並避免破壞性變更。</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="UseCooperativeCancellationForTimeoutMessageFormat">
+        <source>Use 'CooperativeCancellation = true' with '[Timeout]' to enable cooperative cancellation behavior</source>
+        <target state="translated">使用 'CooperativeCancellation = true' 搭配 '[Timeout]' 以啟用合作取消行為</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="UseCooperativeCancellationForTimeoutTitle">
+        <source>Use 'CooperativeCancellation = true' with '[Timeout]'</source>
+        <target state="translated">使用 'CellCancellation = true' 搭配 '[Timeout]'</target>
+        <note />
+      </trans-unit>
       <trans-unit id="UseDeploymentItemWithTestMethodOrTestClassMessageFormat">
         <source>'[DeploymentItem]' can be specified only on test class or test method</source>
         <target state="translated">'[DeploymentItem]' 只能在測試類或測試方法上指定</target>
---FILE---
@@ -205,7 +205,7 @@ public void AppendArguments(IndentedStringBuilder nodeBuilder)
                 nodeBuilder.Append("()");
             }
 
-            nodeBuilder.AppendLine(";");
+            nodeBuilder.AppendLine(';');
 
             if (!_targetMethodReturnsCollectionOfTestArgumentsEntry)
             {
@@ -225,6 +225,6 @@ public void AppendArguments(IndentedStringBuilder nodeBuilder)
             }
         }
 
-        nodeBuilder.AppendLine(",");
+        nodeBuilder.AppendLine(',');
     }
 }
---FILE---
@@ -6,5 +6,5 @@ M:System.Threading.Tasks.Task.WhenAll(System.Threading.Tasks.Task[]); Use 'ITask
 M:System.Threading.Tasks.Task.WhenAll(System.Collections.Generic.IEnumerable{System.Threading.Tasks.Task}); Use 'ITask' instead
 M:System.String.IsNullOrEmpty(System.String); Use 'RoslynString.IsNullOrEmpty' instead
 M:System.String.IsNullOrWhiteSpace(System.String); Use 'RoslynString.IsNullOrWhiteSpace' instead
-﻿﻿M:System.Diagnostics.Debug.Assert(System.Boolean); Use 'RoslynDebug.Assert' instead
+M:System.Diagnostics.Debug.Assert(System.Boolean); Use 'RoslynDebug.Assert' instead
 M:System.Diagnostics.Debug.Assert(System.Boolean,System.String); Use 'RoslynDebug.Assert' instead
---FILE---
@@ -6,5 +6,5 @@ M:System.Threading.Tasks.Task.WhenAll(System.Threading.Tasks.Task[]); Use 'ITask
 M:System.Threading.Tasks.Task.WhenAll(System.Collections.Generic.IEnumerable{System.Threading.Tasks.Task}); Use 'ITask' instead
 M:System.String.IsNullOrEmpty(System.String); Use 'RoslynString.IsNullOrEmpty' instead
 M:System.String.IsNullOrWhiteSpace(System.String); Use 'RoslynString.IsNullOrWhiteSpace' instead
-﻿﻿M:System.Diagnostics.Debug.Assert(System.Boolean); Use 'RoslynDebug.Assert' instead
+M:System.Diagnostics.Debug.Assert(System.Boolean); Use 'RoslynDebug.Assert' instead
 M:System.Diagnostics.Debug.Assert(System.Boolean,System.String); Use 'RoslynDebug.Assert' instead
---FILE---
@@ -21,7 +21,7 @@ internal sealed class CrashDumpEnvironmentVariableProvider : ITestHostEnvironmen
     private const string CreateDumpVerboseDiagnosticsVariable = "CreateDumpVerboseDiagnostics";
     private const string EnableMiniDumpValue = "1";
 
-    private readonly string[] _prefixes = ["DOTNET_", "COMPlus_"];
+    private static readonly string[] Prefixes = ["DOTNET_", "COMPlus_"];
     private readonly IConfiguration _configuration;
     private readonly ICommandLineOptions _commandLineOptions;
     private readonly ITestApplicationModuleInfo _testApplicationModuleInfo;
@@ -62,7 +62,7 @@ public Task<bool> IsEnabledAsync()
 
     public Task UpdateAsync(IEnvironmentVariables environmentVariables)
     {
-        foreach (string prefix in _prefixes)
+        foreach (string prefix in Prefixes)
         {
             environmentVariables.SetVariable(new($"{prefix}{EnableMiniDumpVariable}", EnableMiniDumpValue, false, true));
             environmentVariables.SetVariable(new($"{prefix}{CreateDumpDiagnosticsVariable}", EnableMiniDumpValue, false, true));
@@ -107,7 +107,7 @@ public Task UpdateAsync(IEnvironmentVariables environmentVariables)
             }
         }
 
-        foreach (string prefix in _prefixes)
+        foreach (string prefix in Prefixes)
         {
             environmentVariables.SetVariable(new($"{prefix}{MiniDumpTypeVariable}", miniDumpTypeValue, false, true));
         }
@@ -116,7 +116,7 @@ public Task UpdateAsync(IEnvironmentVariables environmentVariables)
             ? Path.Combine(_configuration.GetTestResultDirectory(), dumpFileName[0])
             : Path.Combine(_configuration.GetTestResultDirectory(), $"{Path.GetFileNameWithoutExtension(_testApplicationModuleInfo.GetCurrentTestApplicationFullPath())}_%p_crash.dmp");
         _crashDumpGeneratorConfiguration.DumpFileNamePattern = _miniDumpNameValue;
-        foreach (string prefix in _prefixes)
+        foreach (string prefix in Prefixes)
         {
             environmentVariables.SetVariable(new($"{prefix}{MiniDumpNameVariable}", _miniDumpNameValue, false, true));
         }
@@ -132,12 +132,11 @@ public Task UpdateAsync(IEnvironmentVariables environmentVariables)
 
     public Task<ValidationResult> ValidateTestHostEnvironmentVariablesAsync(IReadOnlyEnvironmentVariables environmentVariables)
     {
-        StringBuilder errors = new();
-
 #if !NETCOREAPP
         return ValidationResult.InvalidTask(CrashDumpResources.CrashDumpNotSupportedInNonNetCoreErrorMessage);
 #else
-        foreach (string prefix in _prefixes)
+        StringBuilder errors = new();
+        foreach (string prefix in Prefixes)
         {
             if (!environmentVariables.TryGetVariable($"{prefix}{EnableMiniDumpVariable}", out OwnedEnvironmentVariable? enableMiniDump)
             || enableMiniDump.Value != EnableMiniDumpValue)
@@ -146,7 +145,7 @@ public Task<ValidationResult> ValidateTestHostEnvironmentVariablesAsync(IReadOnl
             }
         }
 
-        foreach (string prefix in _prefixes)
+        foreach (string prefix in Prefixes)
         {
             if (!environmentVariables.TryGetVariable($"{prefix}{CreateDumpDiagnosticsVariable}", out OwnedEnvironmentVariable? enableMiniDump)
             || enableMiniDump.Value != EnableMiniDumpValue)
@@ -155,7 +154,7 @@ public Task<ValidationResult> ValidateTestHostEnvironmentVariablesAsync(IReadOnl
             }
         }
 
-        foreach (string prefix in _prefixes)
+        foreach (string prefix in Prefixes)
         {
             if (!environmentVariables.TryGetVariable($"{prefix}{CreateDumpVerboseDiagnosticsVariable}", out OwnedEnvironmentVariable? enableMiniDump)
             || enableMiniDump.Value != EnableMiniDumpValue)
@@ -164,7 +163,7 @@ public Task<ValidationResult> ValidateTestHostEnvironmentVariablesAsync(IReadOnl
             }
         }
 
-        foreach (string prefix in _prefixes)
+        foreach (string prefix in Prefixes)
         {
             if (!environmentVariables.TryGetVariable($"{prefix}{MiniDumpTypeVariable}", out OwnedEnvironmentVariable? miniDumpType))
             {
@@ -187,7 +186,7 @@ public Task<ValidationResult> ValidateTestHostEnvironmentVariablesAsync(IReadOnl
             }
         }
 
-        foreach (string prefix in _prefixes)
+        foreach (string prefix in Prefixes)
         {
             if (!environmentVariables.TryGetVariable($"{prefix}{MiniDumpNameVariable}", out OwnedEnvironmentVariable? miniDumpName)
             || miniDumpName.Value != _miniDumpNameValue)
---FILE---
@@ -6,5 +6,5 @@ M:System.Threading.Tasks.Task.WhenAll(System.Threading.Tasks.Task[]); Use 'ITask
 M:System.Threading.Tasks.Task.WhenAll(System.Collections.Generic.IEnumerable{System.Threading.Tasks.Task}); Use 'ITask' instead
 M:System.String.IsNullOrEmpty(System.String); Use 'RoslynString.IsNullOrEmpty' instead
 M:System.String.IsNullOrWhiteSpace(System.String); Use 'RoslynString.IsNullOrWhiteSpace' instead
-﻿﻿M:System.Diagnostics.Debug.Assert(System.Boolean); Use 'RoslynDebug.Assert' instead
+M:System.Diagnostics.Debug.Assert(System.Boolean); Use 'RoslynDebug.Assert' instead
 M:System.Diagnostics.Debug.Assert(System.Boolean,System.String); Use 'RoslynDebug.Assert' instead
---FILE---
@@ -9,7 +9,7 @@ internal static class MiniDumpWriteDump
 {
     public static void CollectDumpUsingMiniDumpWriteDump(int pid, string outputFile, MiniDumpTypeOption type)
     {
-        var process = Process.GetProcessById(pid);
+        using var process = Process.GetProcessById(pid);
 
         // Open the file for writing
         using var stream = new FileStream(outputFile, FileMode.Create, FileAccess.ReadWrite, FileShare.None);
---FILE---
@@ -6,5 +6,5 @@ M:System.Threading.Tasks.Task.WhenAll(System.Threading.Tasks.Task[]); Use 'ITask
 M:System.Threading.Tasks.Task.WhenAll(System.Collections.Generic.IEnumerable{System.Threading.Tasks.Task}); Use 'ITask' instead
 M:System.String.IsNullOrEmpty(System.String); Use 'RoslynString.IsNullOrEmpty' instead
 M:System.String.IsNullOrWhiteSpace(System.String); Use 'RoslynString.IsNullOrWhiteSpace' instead
-﻿﻿M:System.Diagnostics.Debug.Assert(System.Boolean); Use 'RoslynDebug.Assert' instead
+M:System.Diagnostics.Debug.Assert(System.Boolean); Use 'RoslynDebug.Assert' instead
 M:System.Diagnostics.Debug.Assert(System.Boolean,System.String); Use 'RoslynDebug.Assert' instead
---FILE---
@@ -20,7 +20,7 @@ public static class MSBuildExtensions
     public static void AddMSBuild(this ITestApplicationBuilder builder)
     {
         builder.CommandLine.AddProvider(() => new MSBuildCommandLineProvider());
-        builder.TestHost.AddTestApplicationLifecycleCallbacks(
+        builder.TestHost.AddTestHostApplicationLifetime(
             serviceProvider => new MSBuildTestApplicationLifecycleCallbacks(
                 serviceProvider.GetConfiguration(),
                 serviceProvider.GetCommandLineOptions(),
---FILE---
@@ -13,7 +13,7 @@
 
 namespace Microsoft.Testing.Extensions.MSBuild;
 
-internal sealed class MSBuildTestApplicationLifecycleCallbacks : ITestApplicationLifecycleCallbacks, IDisposable
+internal sealed class MSBuildTestApplicationLifecycleCallbacks : ITestHostApplicationLifetime, IDisposable
 {
     private readonly IConfiguration _configuration;
     private readonly ICommandLineOptions _commandLineOptions;
---FILE---
@@ -6,5 +6,5 @@ M:System.Threading.Tasks.Task.WhenAll(System.Threading.Tasks.Task[]); Use 'ITask
 M:System.Threading.Tasks.Task.WhenAll(System.Collections.Generic.IEnumerable{System.Threading.Tasks.Task}); Use 'ITask' instead
 M:System.String.IsNullOrEmpty(System.String); Use 'RoslynString.IsNullOrEmpty' instead
 M:System.String.IsNullOrWhiteSpace(System.String); Use 'RoslynString.IsNullOrWhiteSpace' instead
-﻿﻿M:System.Diagnostics.Debug.Assert(System.Boolean); Use 'RoslynDebug.Assert' instead
+M:System.Diagnostics.Debug.Assert(System.Boolean); Use 'RoslynDebug.Assert' instead
 M:System.Diagnostics.Debug.Assert(System.Boolean,System.String); Use 'RoslynDebug.Assert' instead
---FILE---
@@ -23,7 +23,7 @@ public static void AddRetryProvider(this ITestApplicationBuilder builder)
     {
         builder.CommandLine.AddProvider(() => new RetryCommandLineOptionsProvider());
 
-        builder.TestHost.AddTestApplicationLifecycleCallbacks(serviceProvider
+        builder.TestHost.AddTestHostApplicationLifetime(serviceProvider
             => new RetryLifecycleCallbacks(serviceProvider));
 
         CompositeExtensionFactory<RetryDataConsumer> compositeExtensionFactory
---FILE---
@@ -16,7 +16,7 @@
 
 namespace Microsoft.Testing.Extensions.Policy;
 
-internal sealed class RetryLifecycleCallbacks : ITestApplicationLifecycleCallbacks,
+internal sealed class RetryLifecycleCallbacks : ITestHostApplicationLifetime,
 #if NETCOREAPP
     IAsyncDisposable
 #else
---FILE---
@@ -1,4 +1,4 @@
 ﻿M:System.String.IsNullOrEmpty(System.String); Use 'TAString.IsNullOrEmpty' instead
 M:System.String.IsNullOrWhiteSpace(System.String); Use 'TAString.IsNullOrWhiteSpace' instead
-﻿﻿﻿M:System.Diagnostics.Debug.Assert(System.Boolean); Use 'RoslynDebug.Assert' instead
+M:System.Diagnostics.Debug.Assert(System.Boolean); Use 'RoslynDebug.Assert' instead
 M:System.Diagnostics.Debug.Assert(System.Boolean,System.String); Use 'RoslynDebug.Assert' instead
---FILE---
@@ -6,5 +6,5 @@ M:System.Threading.Tasks.Task.WhenAll(System.Threading.Tasks.Task[]); Use 'ITask
 M:System.Threading.Tasks.Task.WhenAll(System.Collections.Generic.IEnumerable{System.Threading.Tasks.Task}); Use 'ITask' instead
 M:System.String.IsNullOrEmpty(System.String); Use 'RoslynString.IsNullOrEmpty' instead
 M:System.String.IsNullOrWhiteSpace(System.String); Use 'RoslynString.IsNullOrWhiteSpace' instead
-﻿﻿M:System.Diagnostics.Debug.Assert(System.Boolean); Use 'RoslynDebug.Assert' instead
+M:System.Diagnostics.Debug.Assert(System.Boolean); Use 'RoslynDebug.Assert' instead
 M:System.Diagnostics.Debug.Assert(System.Boolean,System.String); Use 'RoslynDebug.Assert' instead
---FILE---
@@ -6,5 +6,5 @@ M:System.Threading.Tasks.Task.WhenAll(System.Threading.Tasks.Task[]); Use 'ITask
 M:System.Threading.Tasks.Task.WhenAll(System.Collections.Generic.IEnumerable{System.Threading.Tasks.Task}); Use 'ITask' instead
 M:System.String.IsNullOrEmpty(System.String); Use 'RoslynString.IsNullOrEmpty' instead
 M:System.String.IsNullOrWhiteSpace(System.String); Use 'RoslynString.IsNullOrWhiteSpace' instead
-﻿﻿M:System.Diagnostics.Debug.Assert(System.Boolean); Use 'RoslynDebug.Assert' instead
+M:System.Diagnostics.Debug.Assert(System.Boolean); Use 'RoslynDebug.Assert' instead
 M:System.Diagnostics.Debug.Assert(System.Boolean,System.String); Use 'RoslynDebug.Assert' instead
---FILE---
@@ -518,8 +518,7 @@ private void AddResults(string testAppModule, XElement testRun, out XElement tes
                 output.Add(errorInfoElement);
             }
 
-            // add collectorDataEntries details
-            if (output.HasElements && outcome != "NotExecuted")
+            if (output.HasElements)
             {
                 unitTestResult.Add(output);
             }
@@ -555,6 +554,66 @@ private void AddResults(string testAppModule, XElement testRun, out XElement tes
 
             unitTest.Add(new XElement("Execution", new XAttribute("id", executionId)));
 
+            XElement? properties = null;
+            XElement? owners = null;
+            foreach (TestMetadataProperty property in testNode.Properties.OfType<TestMetadataProperty>())
+            {
+                switch (property.Key)
+                {
+                    case "Owner":
+                        owners ??= new XElement("Owners", new XElement("Owner", new XAttribute("name", property.Value)));
+                        break;
+
+                    case "Priority":
+                        if (int.TryParse(property.Value, out _))
+                        {
+                            unitTest.SetAttributeValue("priority", property.Value);
+                        }
+
+                        break;
+
+                    default:
+                        // NOTE: VSTest doesn't produce Properties as of writing this.
+                        // It was historically fixed, but the fix wasn't correct and the fix was reverted and never revisited to be properly fixed.
+                        // Revert PR: https://github.com/microsoft/vstest/pull/15080
+                        // The original implementation (buggy) was setting "Key" and "Value" as attributes on "Property" element.
+                        // However, Visual Studio will validate the TRX file against vstst.xsd file in
+                        //  C:\Program Files\Microsoft Visual Studio\2022\Enterprise\Xml\Schemas\vstst.xsd
+                        // In xsd, "Properties" element is defined as:
+                        // <xs:element name="Properties" minOccurs="0">
+                        //   <xs:complexType>
+                        //     <xs:sequence>
+                        //       <xs:element name="Property" minOccurs="0" maxOccurs="unbounded">
+                        //         <xs:complexType>
+                        //           <xs:sequence>
+                        //             <xs:element name="Key" />
+                        //             <xs:element name="Value" />
+                        //           </xs:sequence>
+                        //         </xs:complexType>
+                        //       </xs:element>
+                        //     </xs:sequence>
+                        //   </xs:complexType>
+                        // </xs:element>
+                        // So, Key and Value are **elements**, not attributes.
+                        // In MTP, we do the right thing and follow the XSD definition.
+                        properties ??= new XElement("Properties");
+                        properties.Add(new XElement(
+                            "Property",
+                            new XElement("Key", property.Key), new XElement("Value", property.Value)));
+                        break;
+                }
+            }
+
+            if (owners is not null)
+            {
+                unitTest.Add(owners);
+            }
+
+            if (properties is not null)
+            {
+                unitTest.Add(properties);
+            }
+
             var testMethod = new XElement(
                 "TestMethod",
                 new XAttribute("codeBase", testAppModule),
@@ -619,7 +678,7 @@ private static string FormatDateTimeForRunName(DateTimeOffset date) =>
 
         // We use custom format string to make sure that runs are sorted in the same way on all intl machines.
         // This is both for directory names and for Data Warehouse.
-        date.ToString("yyyy-MM-dd HH:mm:ss.fff", DateTimeFormatInfo.InvariantInfo);
+        date.ToString("yyyy-MM-dd HH:mm:ss.fffffff", DateTimeFormatInfo.InvariantInfo);
 
     private static string ReplaceInvalidFileNameChars(string fileName)
     {
---FILE---
@@ -47,7 +47,7 @@ public static void AddTrxReportProvider(this ITestApplicationBuilder builder)
                 serviceProvider.GetService<TrxTestApplicationLifecycleCallbacks>(),
                 serviceProvider.GetLoggerFactory().CreateLogger<TrxReportGenerator>()));
 
-        builder.TestHost.AddTestApplicationLifecycleCallbacks(serviceProvider =>
+        builder.TestHost.AddTestHostApplicationLifetime(serviceProvider =>
             new TrxTestApplicationLifecycleCallbacks(
                 serviceProvider.GetCommandLineOptions(),
                 serviceProvider.GetEnvironment()));
---FILE---
@@ -12,7 +12,7 @@
 
 namespace Microsoft.Testing.Extensions.TrxReport.Abstractions;
 
-internal sealed class TrxTestApplicationLifecycleCallbacks : ITestApplicationLifecycleCallbacks, IDisposable
+internal sealed class TrxTestApplicationLifecycleCallbacks : ITestHostApplicationLifetime, IDisposable
 {
     private readonly bool _isEnabled;
     private readonly IEnvironment _environment;
---FILE---
@@ -1,5 +1,5 @@
 ﻿T:System.ArgumentNullException; Use 'ArgumentGuard' class instead
 M:System.String.IsNullOrEmpty(System.String); Use 'RoslynString.IsNullOrEmpty' instead
 M:System.String.IsNullOrWhiteSpace(System.String); Use 'RoslynString.IsNullOrWhiteSpace' instead
-﻿﻿M:System.Diagnostics.Debug.Assert(System.Boolean); Use 'RoslynDebug.Assert' instead
+M:System.Diagnostics.Debug.Assert(System.Boolean); Use 'RoslynDebug.Assert' instead
 M:System.Diagnostics.Debug.Assert(System.Boolean,System.String); Use 'RoslynDebug.Assert' instead
---FILE---
@@ -193,9 +193,9 @@ internal static Condition Parse(string? conditionString)
     }
 
     [DoesNotReturn]
-    private static void ThrownFormatExceptionForInvalidCondition(string? conditionString) => throw new FormatException(
-            string.Format(CultureInfo.CurrentCulture, "Incorrect format for TestCaseFilter {0}. Specify the correct format and try again. Note that the incorrect format can lead to no test getting executed..",
-            string.Format(CultureInfo.CurrentCulture, "Error: Invalid Condition '{0}'", conditionString)));
+    private static void ThrownFormatExceptionForInvalidCondition(string? conditionString) =>
+        throw new FormatException(
+            $"Incorrect format for TestCaseFilter Error: Invalid Condition '{conditionString}'. Specify the correct format and try again. Note that the incorrect format can lead to no test getting executed..");
 
     /// <summary>
     /// Check if condition validates any property in properties.
@@ -247,8 +247,7 @@ private bool ValidForContainsOperation(Func<string, TestProperty?>? propertyProv
         "~" => Operation.Contains,
         "!~" => Operation.NotContains,
         _ => throw new FormatException(
-            string.Format(CultureInfo.CurrentCulture, "Incorrect format for TestCaseFilter {0}. Specify the correct format and try again. Note that the incorrect format can lead to no test getting executed..",
-                string.Format(CultureInfo.CurrentCulture, "Error: Invalid operator '{0}'", operationString))),
+            $"Incorrect format for TestCaseFilter Error: Invalid operator '{operationString}'. Specify the correct format and try again. Note that the incorrect format can lead to no test getting executed.."),
     };
 
     /// <summary>
---FILE---
@@ -61,14 +61,9 @@ protected ContextAdapterBase(ICommandLineOptions commandLineOptions, IRunSetting
             string validPropertiesString = supportedProperties == null
                 ? string.Empty
                 : string.Join(", ", supportedProperties);
-            string errorMessage = string.Format(
-                CultureInfo.CurrentCulture,
-                "No tests matched the filter because it contains one or more properties that are not valid ({0}). Specify filter expression containing valid properties ({1}).",
-                string.Join(", ", invalidProperties),
-                validPropertiesString);
 
             // For unsupported property don’t throw exception, just log the message. Later it is going to handle properly with TestCaseFilterExpression.MatchTestCase().
-            EqtTrace.Info(errorMessage);
+            EqtTrace.Info($"No tests matched the filter because it contains one or more properties that are not valid ({string.Join(", ", invalidProperties)}). Specify filter expression containing valid properties ({validPropertiesString}).");
         }
 
         return adapterSpecificTestCaseFilter;
---FILE---
@@ -21,7 +21,7 @@ internal FastFilter(ImmutableDictionary<string, ISet<string>> filterProperties,
             (filterOperation != Operation.Equal || (filterOperator != Operator.Or && filterOperator != Operator.None))
             && (filterOperation == Operation.NotEqual && (filterOperator == Operator.And || filterOperator == Operator.None)
                 ? true
-                : throw new ArgumentException(string.Format(CultureInfo.CurrentCulture, "An error occurred while creating Fast filter.")));
+                : throw new ArgumentException("An error occurred while creating Fast filter."));
     }
 
     internal ImmutableDictionary<string, ISet<string>> FilterProperties { get; }
---FILE---
@@ -154,7 +154,10 @@ public static TestNode ToTestNode(
 
         if (isTrxEnabled)
         {
-            testNode.Properties.Add(new TrxExceptionProperty(testResult.ErrorMessage, testResult.ErrorStackTrace));
+            if (!RoslynString.IsNullOrEmpty(testResult.ErrorMessage) || !RoslynString.IsNullOrEmpty(testResult.ErrorStackTrace))
+            {
+                testNode.Properties.Add(new TrxExceptionProperty(testResult.ErrorMessage, testResult.ErrorStackTrace));
+            }
 
             if (TryParseFullyQualifiedType(testResult.TestCase.FullyQualifiedName, out string? fullyQualifiedType))
             {
---FILE---
@@ -49,12 +49,6 @@ private static XDocument PatchSettingsWithDefaults(string? runSettingsXml, bool
             runSettingsElement.AddFirst(runConfigurationElement);
         }
 
-        if (runConfigurationElement.Element("DisableAppDomain") is null)
-        {
-            AddPatchingCommentIfNeeded(runConfigurationElement, ref isPatchingCommentAdded);
-            runConfigurationElement.Add(new XElement("DisableAppDomain", false));
-        }
-
         if (runConfigurationElement.Element("DesignMode") is null)
         {
             AddPatchingCommentIfNeeded(runConfigurationElement, ref isPatchingCommentAdded);
---FILE---
@@ -1,7 +1,7 @@
 ﻿<Project Sdk="Microsoft.NET.Sdk">
   <PropertyGroup>
     <TargetFrameworks>$(MicrosoftTestingTargetFrameworks);netstandard2.0</TargetFrameworks>
-    <DefineConstants>PLATFORM_MSBUILD</DefineConstants>
+    <DefineConstants>$(DefineConstants);PLATFORM_MSBUILD</DefineConstants>
     <NoWarn>$(NoWarn);NU5100</NoWarn>
   </PropertyGroup>
 
---FILE---
@@ -9,13 +9,14 @@ namespace Microsoft.Testing.Platform.MSBuild.Tasks;
 internal sealed class DotnetMuxerLocator
 {
     private readonly string _muxerName;
-    private readonly Process _currentProcess;
     private readonly Action<string> _resolutionLog;
+    private readonly string _currentProcessFileName;
 
     internal DotnetMuxerLocator(Action<string> resolutionLog)
     {
         _muxerName = RuntimeInformation.IsOSPlatform(OSPlatform.Windows) ? "dotnet.exe" : "dotnet";
-        _currentProcess = Process.GetCurrentProcess();
+        using var currentProcess = Process.GetCurrentProcess();
+        _currentProcessFileName = currentProcess.MainModule!.FileName!;
         _resolutionLog = resolutionLog;
     }
 
@@ -52,15 +53,14 @@ public bool TryGetDotnetPathByArchitecture(
         // If current process is the same as the target architecture we return the current process filename.
         if (GetCurrentProcessArchitecture() == targetArchitecture)
         {
-            string currentProcessFileName = _currentProcess.MainModule!.FileName!;
-            if (Path.GetFileName(currentProcessFileName) == _muxerName)
+            if (Path.GetFileName(_currentProcessFileName) == _muxerName)
             {
-                muxerPath = currentProcessFileName;
+                muxerPath = _currentProcessFileName;
                 _resolutionLog($"DotnetHostHelper.TryGetDotnetPathByArchitecture: Target architecture is the same as the current process architecture '{targetArchitecture}', and the current process is a muxer, using that: '{muxerPath}'");
                 return true;
             }
 
-            _resolutionLog($"DotnetHostHelper.TryGetDotnetPathByArchitecture: Target architecture is the same as the current process architecture '{targetArchitecture}', but the current process is not a muxer: '{currentProcessFileName}'");
+            _resolutionLog($"DotnetHostHelper.TryGetDotnetPathByArchitecture: Target architecture is the same as the current process architecture '{targetArchitecture}', but the current process is not a muxer: '{_currentProcessFileName}'");
         }
 
         // We used similar approach as the runtime resolver.
---FILE---
@@ -207,7 +207,7 @@ protected override string ToolName
             }
 
             Log.LogMessage(MessageImportance.Low, $"Current process architecture '{_currentProcessArchitecture}'. Requested test architecture '{TestArchitecture.ItemSpec}'");
-            PlatformArchitecture targetArchitecture = EnumPolyfill.Parse<PlatformArchitecture>(TestArchitecture.ItemSpec, ignoreCase: true);
+            PlatformArchitecture targetArchitecture = Enum.Parse<PlatformArchitecture>(TestArchitecture.ItemSpec, ignoreCase: true);
             StringBuilder resolutionLog = new();
             DotnetMuxerLocator dotnetMuxerLocator = new(log => resolutionLog.AppendLine(log));
             if (dotnetMuxerLocator.TryGetDotnetPathByArchitecture(targetArchitecture, out string? dotnetPath))
@@ -241,7 +241,7 @@ protected override string ToolName
     }
 
     private bool IsCurrentProcessArchitectureCompatible() =>
-        _currentProcessArchitecture == EnumPolyfill.Parse<Architecture>(TestArchitecture.ItemSpec, ignoreCase: true);
+        _currentProcessArchitecture == Enum.Parse<Architecture>(TestArchitecture.ItemSpec, ignoreCase: true);
 
     private string? TryGetRunCommand()
     {
---FILE---
@@ -7,5 +7,5 @@ M:System.Diagnostics.Process.GetCurrentProcess(); Use 'IProcess' instead
 M:System.Diagnostics.Process.Start(System.Diagnostics.ProcessStartInfo); Use 'IProcess' instead
 M:System.String.IsNullOrEmpty(System.String); Use 'RoslynString.IsNullOrEmpty' instead
 M:System.String.IsNullOrWhiteSpace(System.String); Use 'RoslynString.IsNullOrWhiteSpace' instead
-﻿﻿M:System.Diagnostics.Debug.Assert(System.Boolean); Use 'RoslynDebug.Assert' instead
+M:System.Diagnostics.Debug.Assert(System.Boolean); Use 'RoslynDebug.Assert' instead
 M:System.Diagnostics.Debug.Assert(System.Boolean,System.String); Use 'RoslynDebug.Assert' instead
---FILE---
@@ -93,7 +93,7 @@ public static async Task<ITestApplicationBuilder> CreateBuilderAsync(string[] ar
         {
             ILogger logger = loggingState.FileLoggerProvider.CreateLogger(typeof(TestApplication).ToString());
             s_unhandledExceptionHandler.SetLogger(logger);
-            await LogInformationAsync(logger, testApplicationModuleInfo, testHostControllerInfo, systemProcess, systemEnvironment, createBuilderEntryTime, loggingState.IsSynchronousWrite, loggingState.LogLevel, args).ConfigureAwait(false);
+            await LogInformationAsync(logger, testApplicationModuleInfo, testHostControllerInfo, systemEnvironment, createBuilderEntryTime, loggingState.IsSynchronousWrite, loggingState.LogLevel, args).ConfigureAwait(false);
         }
 
         // All checks are fine, create the TestApplication.
@@ -104,7 +104,6 @@ private static async Task LogInformationAsync(
         ILogger logger,
         CurrentTestApplicationModuleInfo testApplicationModuleInfo,
         TestHostControllerInfo testHostControllerInfo,
-        SystemProcessHandler processHandler,
         SystemEnvironment environment,
         string createBuilderEntryTime,
         bool syncWrite,
@@ -125,8 +124,7 @@ private static async Task LogInformationAsync(
         await logger.LogInformationAsync("Logging mode: " + (syncWrite ? "synchronous" : "asynchronous")).ConfigureAwait(false);
         await logger.LogInformationAsync($"Logging level: {loggerLevel}").ConfigureAwait(false);
         await logger.LogInformationAsync($"CreateBuilderAsync entry time: {createBuilderEntryTime}").ConfigureAwait(false);
-        using IProcess currentProcess = processHandler.GetCurrentProcess();
-        await logger.LogInformationAsync($"PID: {currentProcess.Id}").ConfigureAwait(false);
+        await logger.LogInformationAsync($"PID: {environment.ProcessId}").ConfigureAwait(false);
 
 #if NETCOREAPP
         string runtimeInformation = $"{RuntimeInformation.RuntimeIdentifier} - {RuntimeInformation.FrameworkDescription}";
@@ -236,8 +234,8 @@ private static void AttachDebuggerIfNeeded(SystemEnvironment environment, System
 
         if (environment.GetEnvironmentVariable(EnvironmentVariableConstants.TESTINGPLATFORM_WAIT_ATTACH_DEBUGGER) == "1")
         {
-            IProcess currentProcess = systemProcess.GetCurrentProcess();
-            console.WriteLine($"Waiting for debugger to attach... Process Id: {currentProcess.Id}, Name: {currentProcess.Name}");
+            using IProcess currentProcess = systemProcess.GetCurrentProcess();
+            console.WriteLine($"Waiting for debugger to attach... Process Id: {environment.ProcessId}, Name: {currentProcess.Name}");
 
             while (!Debugger.IsAttached)
             {
@@ -286,7 +284,7 @@ private static ApplicationLoggingState CreateFileLoggerIfDiagnosticIsEnabled(
 
         if (result.TryGetOptionArgumentList(PlatformCommandLineProvider.DiagnosticVerbosityOptionKey, out string[]? verbosity))
         {
-            logLevel = EnumPolyfill.Parse<LogLevel>(verbosity[0], true);
+            logLevel = Enum.Parse<LogLevel>(verbosity[0], true);
         }
 
         // Override the log level if the environment variable is set
---FILE---
@@ -212,11 +212,8 @@ async Task DisplayRegisteredToolsInfoAsync(IOutputDevice outputDevice, IReadOnly
     public bool IsOptionSet(string optionName)
         => ParseResult.IsOptionSet(optionName);
 
-    public bool TryGetOptionArgumentList(string optionName, [NotNullWhen(true)] out string[]? arguments)
-    {
-        arguments = null;
-        return ParseResult is not null && ParseResult.TryGetOptionArgumentList(optionName, out arguments);
-    }
+    public bool TryGetOptionArgumentList(string optionName, [NotNullWhen(true)] out string[]? arguments) =>
+        ParseResult.TryGetOptionArgumentList(optionName, out arguments);
 
     public Task<bool> IsEnabledAsync() => Task.FromResult(false);
 
---FILE---
@@ -11,6 +11,8 @@ internal interface IEnvironment
 
     string NewLine { get; }
 
+    int ProcessId { get; }
+
     string OsVersion { get; }
 
 #if NETCOREAPP
---FILE---
@@ -12,6 +12,8 @@ internal sealed class SystemEnvironment : IEnvironment
 
     public string NewLine => Environment.NewLine;
 
+    public int ProcessId => Environment.ProcessId;
+
     public string OsVersion => Environment.OSVersion.ToString();
 
 #if NETCOREAPP
---FILE---
@@ -101,21 +101,25 @@ private async Task<int> RunTestAppAsync(CancellationToken testApplicationCancell
         if (RunTestApplicationLifeCycleCallbacks)
         {
             // Get the test application lifecycle callbacks to be able to call the before run
+#pragma warning disable CS0618 // Type or member is obsolete
             foreach (ITestApplicationLifecycleCallbacks testApplicationLifecycleCallbacks in ServiceProvider.GetServicesInternal<ITestApplicationLifecycleCallbacks>())
             {
                 await testApplicationLifecycleCallbacks.BeforeRunAsync(testApplicationCancellationToken).ConfigureAwait(false);
             }
+#pragma warning restore CS0618 // Type or member is obsolete
         }
 
         int exitCode = await InternalRunAsync().ConfigureAwait(false);
 
         if (RunTestApplicationLifeCycleCallbacks)
         {
+#pragma warning disable CS0618 // Type or member is obsolete
             foreach (ITestApplicationLifecycleCallbacks testApplicationLifecycleCallbacks in ServiceProvider.GetServicesInternal<ITestApplicationLifecycleCallbacks>())
             {
                 await testApplicationLifecycleCallbacks.AfterRunAsync(exitCode, testApplicationCancellationToken).ConfigureAwait(false);
                 await DisposeHelper.DisposeAsync(testApplicationLifecycleCallbacks).ConfigureAwait(false);
             }
+#pragma warning restore CS0618 // Type or member is obsolete
         }
 
         return exitCode;
@@ -239,13 +243,16 @@ protected static async Task DisposeServiceProviderAsync(ServiceProvider serviceP
             }
 
             // We need to ensure that we won't dispose special services till the shutdown
+#pragma warning disable CS0618 // Type or member is obsolete
             if (!isProcessShutdown &&
                 service is ITelemetryCollector or
                  ITestApplicationLifecycleCallbacks or
+                 ITestHostApplicationLifetime or
                  IPushOnlyProtocol)
             {
                 continue;
             }
+#pragma warning restore CS0618 // Type or member is obsolete
 
             if (!alreadyDisposed.Contains(service))
             {
---FILE---
@@ -405,7 +405,7 @@ private async Task<object> HandleRequestCoreAsync(RequestMessage message, RpcInv
 
                     INamedFeatureCapability? namedFeatureCapability = ServiceProvider.GetTestFrameworkCapabilities().GetCapability<INamedFeatureCapability>();
                     return new InitializeResponseArgs(
-                        ProcessId: ServiceProvider.GetProcessHandler().GetCurrentProcess().Id,
+                        ProcessId: ServiceProvider.GetEnvironment().ProcessId,
                         ServerInfo: new ServerInfo("test-anywhere", Version: ProtocolVersion),
                         Capabilities: new ServerCapabilities(
                             new ServerTestingCapabilities(
---FILE---
@@ -134,7 +134,6 @@ public async Task<ITestHost> BuildAsync(
         // Current test platform is picky on unhandled exception, we will tear down the process in that case.
         // This mode can be too aggressive especially compared to the old framework, so we allow the user to disable it if their suite
         // relies on unhandled exception.
-        IEnvironment environment = serviceProvider.GetEnvironment();
 
         // Check the config file, by default is not specified the policy is false.
         _ = bool.TryParse(configuration[PlatformConfigurationConstants.PlatformExitProcessOnUnhandledException]!, out bool isFileConfiguredToFailFast);
@@ -329,7 +328,7 @@ await LogTestHostCreatedAsync(
             return toolsTestHost;
         }
 
-        var pushOnlyProtocol = new DotnetTestConnection(commandLineHandler, processHandler, environment, _testApplicationModuleInfo, testApplicationCancellationTokenSource);
+        var pushOnlyProtocol = new DotnetTestConnection(commandLineHandler, environment, _testApplicationModuleInfo, testApplicationCancellationTokenSource);
         await pushOnlyProtocol.AfterCommonServiceSetupAsync().ConfigureAwait(false);
         if (pushOnlyProtocol.IsServerMode)
         {
@@ -388,7 +387,7 @@ await LogTestHostCreatedAsync(
                 passiveNode = new PassiveNode(
                     messageHandlerFactory,
                     testApplicationCancellationTokenSource,
-                    processHandler,
+                    systemEnvironment,
                     systemMonitorAsyncFactory,
                     loggerFactory.CreateLogger<PassiveNode>());
             }
@@ -433,16 +432,17 @@ await LogTestHostCreatedAsync(
         // If we're under test controllers and currently we're inside the started test host we connect to the out of process
         // test controller manager.
         NamedPipeClient? testControllerConnection = await ConnectToTestHostProcessMonitorIfAvailableAsync(
-            processHandler,
             testApplicationCancellationTokenSource,
             loggerFactory.CreateLogger(nameof(ConnectToTestHostProcessMonitorIfAvailableAsync)),
             testHostControllerInfo,
             configuration,
             systemEnvironment).ConfigureAwait(false);
 
         // Build and register the test application lifecycle callbacks.
+#pragma warning disable CS0618 // Type or member is obsolete
         ITestApplicationLifecycleCallbacks[] testApplicationLifecycleCallback =
             await ((TestHostManager)TestHost).BuildTestApplicationLifecycleCallbackAsync(serviceProvider).ConfigureAwait(false);
+#pragma warning restore CS0618 // Type or member is obsolete
         serviceProvider.AddServices(testApplicationLifecycleCallback);
 
         // ServerMode and Console mode uses different host
@@ -520,7 +520,6 @@ await LogTestHostCreatedAsync(
     }
 
     private static async Task<NamedPipeClient?> ConnectToTestHostProcessMonitorIfAvailableAsync(
-        IProcessHandler processHandler,
         CTRLPlusCCancellationTokenSource testApplicationCancellationTokenSource,
         ILogger logger,
         TestHostControllerInfo testHostControllerInfo,
@@ -554,9 +553,8 @@ await LogTestHostCreatedAsync(
         await logger.LogDebugAsync($"Connected to named pipe '{pipeName}'").ConfigureAwait(false);
 
         // Send the PID
-        using IProcess currentProcess = processHandler.GetCurrentProcess();
         await client.RequestReplyAsync<TestHostProcessPIDRequest, VoidResponse>(
-            new TestHostProcessPIDRequest(currentProcess.Id),
+            new TestHostProcessPIDRequest(environment.ProcessId),
             testApplicationCancellationTokenSource.CancellationToken).ConfigureAwait(false);
         return client;
     }
---FILE---
@@ -76,9 +76,8 @@ protected override async Task<int> InternalRunAsync()
         IConfiguration configuration = ServiceProvider.GetConfiguration();
         try
         {
-            using IProcess currentProcess = process.GetCurrentProcess();
-            int currentPID = currentProcess.Id;
-            string processIdString = currentPID.ToString(CultureInfo.InvariantCulture);
+            int currentPid = environment.ProcessId;
+            string processIdString = currentPid.ToString(CultureInfo.InvariantCulture);
 
             ExecutableInfo executableInfo = testApplicationModuleInfo.GetCurrentExecutableInfo();
             await _logger.LogDebugAsync($"Test host controller process info: {executableInfo}").ConfigureAwait(false);
@@ -92,7 +91,7 @@ protected override async Task<int> InternalRunAsync()
 
             // Prepare the environment variables used by the test host
             string processCorrelationId = Guid.NewGuid().ToString("N");
-            await _logger.LogDebugAsync($"{EnvironmentVariableConstants.TESTINGPLATFORM_TESTHOSTCONTROLLER_CORRELATIONID}_{currentPID} '{processCorrelationId}'").ConfigureAwait(false);
+            await _logger.LogDebugAsync($"{EnvironmentVariableConstants.TESTINGPLATFORM_TESTHOSTCONTROLLER_CORRELATIONID}_{currentPid} '{processCorrelationId}'").ConfigureAwait(false);
 
             NamedPipeServer testHostControllerIpc = new(
                 $"MONITORTOHOST_{Guid.NewGuid():N}",
@@ -105,7 +104,7 @@ protected override async Task<int> InternalRunAsync()
 #if NET8_0_OR_GREATER
             IEnumerable<string> arguments = partialCommandLine;
 #else
-            string arguments = string.Join(" ", partialCommandLine);
+            string arguments = string.Join(' ', partialCommandLine);
 #endif
 
 #pragma warning disable CA1416 // Validate platform compatibility
@@ -115,10 +114,10 @@ protected override async Task<int> InternalRunAsync()
             {
                 EnvironmentVariables =
                 {
-                    { $"{EnvironmentVariableConstants.TESTINGPLATFORM_TESTHOSTCONTROLLER_CORRELATIONID}_{currentPID}", processCorrelationId },
-                    { $"{EnvironmentVariableConstants.TESTINGPLATFORM_TESTHOSTCONTROLLER_PARENTPID}_{currentPID}", processIdString },
-                    { $"{EnvironmentVariableConstants.TESTINGPLATFORM_TESTHOSTCONTROLLER_SKIPEXTENSION}_{currentPID}", "1" },
-                    { $"{EnvironmentVariableConstants.TESTINGPLATFORM_TESTHOSTCONTROLLER_PIPENAME}_{currentPID}", testHostControllerIpc.PipeName.Name },
+                    { $"{EnvironmentVariableConstants.TESTINGPLATFORM_TESTHOSTCONTROLLER_CORRELATIONID}_{currentPid}", processCorrelationId },
+                    { $"{EnvironmentVariableConstants.TESTINGPLATFORM_TESTHOSTCONTROLLER_PARENTPID}_{currentPid}", processIdString },
+                    { $"{EnvironmentVariableConstants.TESTINGPLATFORM_TESTHOSTCONTROLLER_SKIPEXTENSION}_{currentPid}", "1" },
+                    { $"{EnvironmentVariableConstants.TESTINGPLATFORM_TESTHOSTCONTROLLER_PIPENAME}_{currentPid}", testHostControllerIpc.PipeName.Name },
                 },
 #if !NETCOREAPP
                 UseShellExecute = false,
@@ -230,9 +229,9 @@ protected override async Task<int> InternalRunAsync()
             // Launch the test host process
             string testHostProcessStartupTime = _clock.UtcNow.ToString("HH:mm:ss.fff", CultureInfo.InvariantCulture);
 #pragma warning disable CA1416 // Validate platform compatibility
-            processStartInfo.EnvironmentVariables.Add($"{EnvironmentVariableConstants.TESTINGPLATFORM_TESTHOSTCONTROLLER_TESTHOSTPROCESSSTARTTIME}_{currentPID}", testHostProcessStartupTime);
+            processStartInfo.EnvironmentVariables.Add($"{EnvironmentVariableConstants.TESTINGPLATFORM_TESTHOSTCONTROLLER_TESTHOSTPROCESSSTARTTIME}_{currentPid}", testHostProcessStartupTime);
 #pragma warning restore CA1416
-            await _logger.LogDebugAsync($"{EnvironmentVariableConstants.TESTINGPLATFORM_TESTHOSTCONTROLLER_TESTHOSTPROCESSSTARTTIME}_{currentPID} '{testHostProcessStartupTime}'").ConfigureAwait(false);
+            await _logger.LogDebugAsync($"{EnvironmentVariableConstants.TESTINGPLATFORM_TESTHOSTCONTROLLER_TESTHOSTPROCESSSTARTTIME}_{currentPid} '{testHostProcessStartupTime}'").ConfigureAwait(false);
 #pragma warning disable CA1416 // Validate platform compatibility
             await _logger.LogDebugAsync($"Starting test host process '{processStartInfo.FileName}' with args '{processStartInfo.Arguments}'").ConfigureAwait(false);
 #pragma warning restore CA1416
@@ -290,7 +289,7 @@ protected override async Task<int> InternalRunAsync()
                 if (_testHostsInformation.LifetimeHandlers.Length > 0)
                 {
                     // We don't block the host during the 'OnTestHostProcessStartedAsync' by-design, if 'ITestHostProcessLifetimeHandler' extensions needs
-                    // to block the execution of the test host should add an in-process extension like an 'ITestApplicationLifecycleCallbacks' and
+                    // to block the execution of the test host should add an in-process extension like an 'ITestHostApplicationLifetime' and
                     // wait for a connection/signal to return.
                     TestHostProcessInformation testHostProcessInformation = new(_testHostPID.Value);
                     foreach (ITestHostProcessLifetimeHandler lifetimeHandler in _testHostsInformation.LifetimeHandlers)
---FILE---
@@ -206,11 +206,11 @@ private void AppendTestRunSummary(ITerminal terminal)
         }
         else if (anyTestFailed)
         {
-            terminal.Append(string.Format(CultureInfo.CurrentCulture, "{0}!", PlatformResources.Failed));
+            terminal.Append($"{PlatformResources.Failed}!");
         }
         else
         {
-            terminal.Append(string.Format(CultureInfo.CurrentCulture, "{0}!", PlatformResources.Passed));
+            terminal.Append($"{PlatformResources.Passed}!");
         }
 
         if (!_options.ShowAssembly && _assemblies.Count == 1)
---FILE---
@@ -31,6 +31,8 @@ internal sealed partial class TerminalOutputDevice : IHotReloadPlatformOutputDev
     private const string TESTINGPLATFORM_CONSOLEOUTPUTDEVICE_SKIP_BANNER = nameof(TESTINGPLATFORM_CONSOLEOUTPUTDEVICE_SKIP_BANNER);
 #pragma warning restore SA1310 // Field names should not contain underscore
 
+    private const char Dash = '-';
+
     private readonly IConsole _console;
     private readonly ITestHostControllerInfo _testHostControllerInfo;
     private readonly IAsyncMonitor _asyncMonitor;
@@ -51,7 +53,6 @@ internal sealed partial class TerminalOutputDevice : IHotReloadPlatformOutputDev
     // The targeted framework, .NET 8 when application specifies <TargetFramework>net8.0</TargetFramework>
     private readonly string? _targetFramework;
     private readonly string _assemblyName;
-    private readonly char[] _dash = ['-'];
 
     private TerminalTestReporter? _terminalTestReporter;
     private bool _firstCallTo_OnSessionStartingAsync = true;
@@ -87,7 +88,7 @@ public TerminalOutputDevice(
 #else
             // RID has the operating system, we want to see that in the banner, but not next to every dll.
             _longArchitecture = RuntimeInformation.RuntimeIdentifier;
-            _shortArchitecture = GetShortArchitecture(RuntimeInformation.RuntimeIdentifier);
+            _shortArchitecture = TerminalOutputDevice.GetShortArchitecture(RuntimeInformation.RuntimeIdentifier);
 #endif
             _runtimeFramework = TargetFrameworkParser.GetShortTargetFramework(RuntimeInformation.FrameworkDescription);
             _targetFramework = TargetFrameworkParser.GetShortTargetFramework(Assembly.GetEntryAssembly()?.GetCustomAttribute<TargetFrameworkAttribute>()?.FrameworkDisplayName) ?? _runtimeFramework;
@@ -164,9 +165,9 @@ await _policiesService.RegisterOnAbortCallbackAsync(
         });
     }
 
-    private string GetShortArchitecture(string runtimeIdentifier)
-        => runtimeIdentifier.Contains('-')
-            ? runtimeIdentifier.Split(_dash, 2)[1]
+    private static string GetShortArchitecture(string runtimeIdentifier)
+        => runtimeIdentifier.Contains(Dash)
+            ? runtimeIdentifier.Split(Dash, 2)[1]
             : runtimeIdentifier;
 
     public Type[] DataTypesConsumed { get; } =
---FILE---
@@ -1,3 +1,5 @@
 #nullable enable
 Microsoft.Testing.Platform.Builder.ITestApplicationBuilder.RegisterTestFramework(System.Func<System.IServiceProvider!, Microsoft.Testing.Platform.Capabilities.TestFramework.ITestFrameworkCapabilities!>! capabilitiesFactory, System.Func<Microsoft.Testing.Platform.Capabilities.TestFramework.ITestFrameworkCapabilities!, System.IServiceProvider!, Microsoft.Testing.Platform.Extensions.TestFramework.ITestFramework!>! frameworkFactory) -> Microsoft.Testing.Platform.Builder.ITestApplicationBuilder!
 *REMOVED*Microsoft.Testing.Platform.Builder.ITestApplicationBuilder.RegisterTestFramework(System.Func<System.IServiceProvider!, Microsoft.Testing.Platform.Capabilities.TestFramework.ITestFrameworkCapabilities!>! capabilitiesFactory, System.Func<Microsoft.Testing.Platform.Capabilities.TestFramework.ITestFrameworkCapabilities!, System.IServiceProvider!, Microsoft.Testing.Platform.Extensions.TestFramework.ITestFramework!>! adapterFactory) -> Microsoft.Testing.Platform.Builder.ITestApplicationBuilder!
+Microsoft.Testing.Platform.Extensions.TestHost.ITestHostApplicationLifetime
+Microsoft.Testing.Platform.TestHost.ITestHostManager.AddTestHostApplicationLifetime(System.Func<System.IServiceProvider!, Microsoft.Testing.Platform.Extensions.TestHost.ITestHostApplicationLifetime!>! testHostApplicationLifetimeFactory) -> void
---FILE---
@@ -20,7 +20,6 @@ internal sealed class DotnetTestConnection : IPushOnlyProtocol,
     IDisposable
 {
     private readonly CommandLineHandler _commandLineHandler;
-    private readonly IProcessHandler _processHandler;
     private readonly IEnvironment _environment;
     private readonly ITestApplicationModuleInfo _testApplicationModuleInfo;
     private readonly ITestApplicationCancellationTokenSource _cancellationTokenSource;
@@ -29,10 +28,9 @@ internal sealed class DotnetTestConnection : IPushOnlyProtocol,
 
     public static string InstanceId { get; } = Guid.NewGuid().ToString("N");
 
-    public DotnetTestConnection(CommandLineHandler commandLineHandler, IProcessHandler processHandler, IEnvironment environment, ITestApplicationModuleInfo testApplicationModuleInfo, ITestApplicationCancellationTokenSource cancellationTokenSource)
+    public DotnetTestConnection(CommandLineHandler commandLineHandler, IEnvironment environment, ITestApplicationModuleInfo testApplicationModuleInfo, ITestApplicationCancellationTokenSource cancellationTokenSource)
     {
         _commandLineHandler = commandLineHandler;
-        _processHandler = processHandler;
         _environment = environment;
         _testApplicationModuleInfo = testApplicationModuleInfo;
         _cancellationTokenSource = cancellationTokenSource;
@@ -97,7 +95,7 @@ public async Task<bool> IsCompatibleProtocolAsync(string hostType)
         string supportedProtocolVersions = ProtocolConstants.Version;
         HandshakeMessage handshakeMessage = new(new Dictionary<byte, string>
         {
-            { HandshakeMessagePropertyNames.PID, _processHandler.GetCurrentProcess().Id.ToString(CultureInfo.InvariantCulture) },
+            { HandshakeMessagePropertyNames.PID, _environment.ProcessId.ToString(CultureInfo.InvariantCulture) },
             { HandshakeMessagePropertyNames.Architecture, RuntimeInformation.ProcessArchitecture.ToString() },
             { HandshakeMessagePropertyNames.Framework, RuntimeInformation.FrameworkDescription },
             { HandshakeMessagePropertyNames.OS, RuntimeInformation.OSDescription },
---FILE---
@@ -154,7 +154,7 @@ public Json(Dictionary<Type, JsonSerializer>? serializers = null, Dictionary<Typ
                         : $"{testMethodIdentifierProperty.Namespace}.{testMethodIdentifierProperty.TypeName}"));
 
                     properties.Add(("location.method", testMethodIdentifierProperty.ParameterTypeFullNames.Length > 0
-                        ? $"{testMethodIdentifierProperty.MethodName}({string.Join(",", testMethodIdentifierProperty.ParameterTypeFullNames)})"
+                        ? $"{testMethodIdentifierProperty.MethodName}({string.Join(',', testMethodIdentifierProperty.ParameterTypeFullNames)})"
                         : testMethodIdentifierProperty.MethodName));
 
                     properties.Add(("location.method-arity", testMethodIdentifierProperty.MethodArity));
---FILE---
@@ -11,21 +11,21 @@ internal sealed class PassiveNode : IDisposable
 {
     private readonly IMessageHandlerFactory _messageHandlerFactory;
     private readonly ITestApplicationCancellationTokenSource _testApplicationCancellationTokenSource;
-    private readonly IProcessHandler _processHandler;
+    private readonly IEnvironment _environment;
     private readonly ILogger<PassiveNode> _logger;
     private readonly IAsyncMonitor _messageMonitor;
     private IMessageHandler? _messageHandler;
 
     public PassiveNode(
         IMessageHandlerFactory messageHandlerFactory,
         ITestApplicationCancellationTokenSource testApplicationCancellationTokenSource,
-        IProcessHandler processHandler,
+        IEnvironment environment,
         IAsyncMonitorFactory asyncMonitorFactory,
         ILogger<PassiveNode> logger)
     {
         _messageHandlerFactory = messageHandlerFactory;
         _testApplicationCancellationTokenSource = testApplicationCancellationTokenSource;
-        _processHandler = processHandler;
+        _environment = environment;
         _messageMonitor = asyncMonitorFactory.Create();
         _logger = logger;
     }
@@ -61,7 +61,7 @@ public async Task<bool> ConnectAsync()
 
         var requestMessage = (RequestMessage)message;
         var responseObject = new InitializeResponseArgs(
-                        ProcessId: _processHandler.GetCurrentProcess().Id,
+                        ProcessId: _environment.ProcessId,
                         ServerInfo: new ServerInfo("test-anywhere", Version: PlatformVersion.Version),
                         Capabilities: new ServerCapabilities(
                             new ServerTestingCapabilities(
---FILE---
@@ -224,7 +224,7 @@ static SerializerUtilities()
                             : $"{testMethodIdentifierProperty.Namespace}.{testMethodIdentifierProperty.TypeName}";
 
                         properties["location.method"] = testMethodIdentifierProperty.ParameterTypeFullNames.Length > 0
-                            ? $"{testMethodIdentifierProperty.MethodName}({string.Join(",", testMethodIdentifierProperty.ParameterTypeFullNames)})"
+                            ? $"{testMethodIdentifierProperty.MethodName}({string.Join(',', testMethodIdentifierProperty.ParameterTypeFullNames)})"
                             : testMethodIdentifierProperty.MethodName;
 
                         properties["location.method-arity"] = testMethodIdentifierProperty.MethodArity;
---FILE---
@@ -12,5 +12,5 @@ internal sealed class ExecutableInfo(string filePath, IEnumerable<string> argume
     public string Workspace { get; } = workspace;
 
     public override string ToString()
-        => $"Process: {FilePath}, Arguments: {string.Join(" ", Arguments)}, Workspace: {Workspace}";
+        => $"Process: {FilePath}, Arguments: {string.Join(' ', Arguments)}, Workspace: {Workspace}";
 }
---FILE---
@@ -17,17 +17,20 @@ internal sealed class ServiceProvider : IServiceProvider, ICloneable
 
     public bool AllowTestAdapterFrameworkRegistration { get; set; }
 
+#pragma warning disable CS0618 // Type or member is obsolete
     private static Type[] InternalOnlyExtensions =>
     [
         // TestHost
         typeof(ITestApplicationLifecycleCallbacks),
+        typeof(ITestHostApplicationLifetime),
         typeof(IDataConsumer),
         typeof(ITestSessionLifetimeHandler),
 
         // TestHostControllers
         typeof(ITestHostEnvironmentVariableProvider),
         typeof(ITestHostProcessLifetimeHandler)
     ];
+#pragma warning restore CS0618 // Type or member is obsolete
 
     public void AddService(object service, bool throwIfSameInstanceExit = true)
     {
---FILE---
@@ -6,6 +6,7 @@ namespace Microsoft.Testing.Platform.Extensions.TestHost;
 /// <summary>
 /// Represents the interface for test application lifecycle callbacks.
 /// </summary>
+[Obsolete("Use ITestHostApplicationLifetime instead. This interface will be removed in v2.")]
 public interface ITestApplicationLifecycleCallbacks : ITestHostExtension
 {
     /// <summary>
@@ -23,3 +24,13 @@ public interface ITestApplicationLifecycleCallbacks : ITestHostExtension
     /// <returns>A task representing the asynchronous operation.</returns>
     Task AfterRunAsync(int exitCode, CancellationToken cancellation);
 }
+
+/// <summary>
+/// Represents the interface for test application lifecycle callbacks.
+/// </summary>
+#pragma warning disable CS0618 // Type or member is obsolete
+public interface ITestHostApplicationLifetime : ITestHostExtension, ITestApplicationLifecycleCallbacks
+#pragma warning restore CS0618 // Type or member is obsolete
+{
+    // In v2, move BeforeRunAsync and AfterRunAsync to ITestHostApplicationLifetime directly
+}
---FILE---
@@ -15,8 +15,15 @@ public interface ITestHostManager
     /// Adds a test application lifecycle callbacks.
     /// </summary>
     /// <param name="testApplicationLifecycleCallbacks">The factory method for creating the test application lifecycle callbacks.</param>
+    [Obsolete("Use 'AddTestHostApplicationLifetime' instead.")]
     void AddTestApplicationLifecycleCallbacks(Func<IServiceProvider, ITestApplicationLifecycleCallbacks> testApplicationLifecycleCallbacks);
 
+    /// <summary>
+    /// Adds a test application lifecycle callbacks.
+    /// </summary>
+    /// <param name="testHostApplicationLifetimeFactory">The factory method for creating the test host application lifetime callbacks.</param>
+    void AddTestHostApplicationLifetime(Func<IServiceProvider, ITestHostApplicationLifetime> testHostApplicationLifetimeFactory);
+
     /// <summary>
     /// Adds a data consumer.
     /// </summary>
---FILE---
@@ -16,7 +16,9 @@ internal sealed class TestHostManager : ITestHostManager
     private readonly List<object> _factoryOrdering = [];
 
     // Exposed extension points
+#pragma warning disable CS0618 // Type or member is obsolete
     private readonly List<Func<IServiceProvider, ITestApplicationLifecycleCallbacks>> _testApplicationLifecycleCallbacksFactories = [];
+#pragma warning restore CS0618 // Type or member is obsolete
     private readonly List<Func<IServiceProvider, IDataConsumer>> _dataConsumerFactories = [];
     private readonly List<Func<IServiceProvider, ITestSessionLifetimeHandler>> _testSessionLifetimeHandlerFactories = [];
     private readonly List<ICompositeExtensionFactory> _dataConsumersCompositeServiceFactories = [];
@@ -88,12 +90,22 @@ internal async Task<ActionResult<ITestExecutionFilterFactory>> TryBuildTestExecu
         return ActionResult.Fail<ITestExecutionFilterFactory>();
     }
 
+    [Obsolete]
     public void AddTestApplicationLifecycleCallbacks(Func<IServiceProvider, ITestApplicationLifecycleCallbacks> testApplicationLifecycleCallbacks)
     {
         Guard.NotNull(testApplicationLifecycleCallbacks);
         _testApplicationLifecycleCallbacksFactories.Add(testApplicationLifecycleCallbacks);
     }
 
+    public void AddTestHostApplicationLifetime(Func<IServiceProvider, ITestHostApplicationLifetime> testHostApplicationLifetime)
+    {
+        Guard.NotNull(testHostApplicationLifetime);
+#pragma warning disable CS0612 // Type or member is obsolete
+        _testApplicationLifecycleCallbacksFactories.Add(testHostApplicationLifetime);
+#pragma warning restore CS0612 // Type or member is obsolete
+    }
+
+#pragma warning disable CS0618 // Type or member is obsolete
     internal async Task<ITestApplicationLifecycleCallbacks[]> BuildTestApplicationLifecycleCallbackAsync(ServiceProvider serviceProvider)
     {
         List<ITestApplicationLifecycleCallbacks> testApplicationLifecycleCallbacks = [];
@@ -120,6 +132,7 @@ internal async Task<ITestApplicationLifecycleCallbacks[]> BuildTestApplicationLi
 
         return [.. testApplicationLifecycleCallbacks];
     }
+#pragma warning restore CS0618 // Type or member is obsolete
 
     public void AddDataConsumer(Func<IServiceProvider, IDataConsumer> dataConsumerFactory)
     {
---FILE---
@@ -36,7 +36,7 @@
   <PropertyGroup>
     <RootNamespace>Microsoft.VisualStudio.TestTools.UnitTesting</RootNamespace>
     <AssemblyName>Microsoft.VisualStudio.TestPlatform.TestFramework.Extensions</AssemblyName>
-    <DefineConstants>TRACE</DefineConstants>
+    <DefineConstants>$(DefineConstants);TRACE</DefineConstants>
   </PropertyGroup>
 
   <!-- WinUI specific properties -->
---FILE---
@@ -220,7 +220,7 @@ public static void AreSame<T>(T? expected, T? actual, [StringSyntax(StringSyntax
     }
 
     private static bool IsAreSameFailing<T>(T? expected, T? actual)
-        => !ReferenceEquals(expected, actual);
+        => !object.ReferenceEquals(expected, actual);
 
     [DoesNotReturn]
     private static void ThrowAssertAreSameFailed<T>(T? expected, T? actual, string userMessage)
@@ -325,7 +325,7 @@ public static void AreNotSame<T>(T? notExpected, T? actual, [StringSyntax(String
     }
 
     private static bool IsAreNotSameFailing<T>(T? notExpected, T? actual)
-        => ReferenceEquals(notExpected, actual);
+        => object.ReferenceEquals(notExpected, actual);
 
     [DoesNotReturn]
     private static void ThrowAssertAreNotSameFailed(string userMessage)
---FILE---
@@ -5,6 +5,8 @@
 
 namespace Microsoft.VisualStudio.TestTools.UnitTesting;
 
+#pragma warning disable RS0027 // API with optional parameter(s) should have the most parameters amongst its public overloads
+
 /// <summary>
 /// A collection of helper classes to test various conditions within
 /// unit tests. If the condition being tested is not met, an exception
@@ -35,11 +37,11 @@ public AssertSingleInterpolatedStringHandler(int literalLength, int formattedCou
             }
         }
 
-        internal TItem ComputeAssertion(string assertionName)
+        internal TItem ComputeAssertion()
         {
             if (_builder is not null)
             {
-                ThrowAssertCountFailed(assertionName, 1, _actualCount, _builder.ToString());
+                ThrowAssertContainsSingleFailed(_actualCount, _builder.ToString());
             }
 
             return _item!;
@@ -55,10 +57,8 @@ public void AppendFormatted<T>(T value)
         public void AppendFormatted(ReadOnlySpan<char> value)
             => _builder!.Append(value);
 
-#pragma warning disable RS0027 // API with optional parameter(s) should have the most parameters amongst its public overloads
         public void AppendFormatted(ReadOnlySpan<char> value, int alignment = 0, string? format = null)
             => AppendFormatted(value.ToString(), alignment, format);
-#pragma warning restore RS0027 // API with optional parameter(s) should have the most parameters amongst its public overloads
 #endif
 
         // NOTE: All the overloads involving format and/or alignment are not super efficient.
@@ -79,14 +79,12 @@ public void AppendFormatted(string? value)
             => _builder!.Append(value);
 
 #pragma warning disable RS0026 // Do not add multiple public overloads with optional parameters
-#pragma warning disable RS0027 // API with optional parameter(s) should have the most parameters amongst its public overloads
         public void AppendFormatted(string? value, int alignment = 0, string? format = null)
             => _builder!.AppendFormat(null, $"{{0,{alignment}:{format}}}", value);
 
         public void AppendFormatted(object? value, int alignment = 0, string? format = null)
             => _builder!.AppendFormat(null, $"{{0,{alignment}:{format}}}", value);
 #pragma warning restore RS0026 // Do not add multiple public overloads with optional parameters
-#pragma warning restore RS0027 // API with optional parameter(s) should have the most parameters amongst its public overloads
     }
 #pragma warning restore CS1591 // Missing XML comment for publicly visible type or member
 
@@ -119,7 +117,7 @@ public static T ContainsSingle<T>(IEnumerable<T> collection, string? message)
 #pragma warning disable IDE0060 // Remove unused parameter
     public static T ContainsSingle<T>(IEnumerable<T> collection, [InterpolatedStringHandlerArgument(nameof(collection))] ref AssertSingleInterpolatedStringHandler<T> message)
 #pragma warning restore IDE0060 // Remove unused parameter
-        => message.ComputeAssertion("ContainsSingle");
+        => message.ComputeAssertion();
 
     /// <summary>
     /// Tests whether the specified collection contains exactly one element.
@@ -138,43 +136,21 @@ public static T ContainsSingle<T>(IEnumerable<T> collection, [StringSyntax(Strin
         }
 
         string userMessage = BuildUserMessage(message, parameters);
-        ThrowAssertCountFailed("ContainsSingle", 1, actualCount, userMessage);
+        ThrowAssertContainsSingleFailed(actualCount, userMessage);
 
         // Unreachable code but compiler cannot work it out
         return default;
     }
 
-    /// <summary>
-    /// Tests whether the specified collection contains exactly one element that matches the given predicate.
-    /// </summary>
-    /// <typeparam name="T">The type of the collection items.</typeparam>
-    /// <param name="predicate">A function to test each element for a condition.</param>
-    /// <param name="collection">The collection.</param>
-    /// <returns>The item that matches the predicate.</returns>
-    public static T ContainsSingle<T>(Func<T, bool> predicate, IEnumerable<T> collection)
-        => ContainsSingle(predicate, collection, string.Empty, null);
-
-    /// <summary>
-    /// Tests whether the specified collection contains exactly one element that matches the given predicate.
-    /// </summary>
-    /// <typeparam name="T">The type of the collection items.</typeparam>
-    /// <param name="predicate">A function to test each element for a condition.</param>
-    /// <param name="collection">The collection.</param>
-    /// <param name="message">The message to display when the assertion fails.</param>
-    /// <returns>The item that matches the predicate.</returns>
-    public static T ContainsSingle<T>(Func<T, bool> predicate, IEnumerable<T> collection, string? message)
-        => ContainsSingle(predicate, collection, message, null);
-
     /// <summary>
     /// Tests whether the specified collection contains exactly one element that matches the given predicate.
     /// </summary>
     /// <typeparam name="T">The type of the collection items.</typeparam>
     /// <param name="predicate">A function to test each element for a condition.</param>
     /// <param name="collection">The collection.</param>
     /// <param name="message">The message format to display when the assertion fails.</param>
-    /// <param name="parameters">The parameters to format the message.</param>
     /// <returns>The item that matches the predicate.</returns>
-    public static T ContainsSingle<T>(Func<T, bool> predicate, IEnumerable<T> collection, [StringSyntax(StringSyntaxAttribute.CompositeFormat)] string? message, params object?[]? parameters)
+    public static T ContainsSingle<T>(Func<T, bool> predicate, IEnumerable<T> collection, string message = "")
     {
         var matchingElements = collection.Where(predicate).ToList();
         int actualCount = matchingElements.Count;
@@ -184,8 +160,8 @@ public static T ContainsSingle<T>(Func<T, bool> predicate, IEnumerable<T> collec
             return matchingElements[0];
         }
 
-        string userMessage = BuildUserMessage(message, parameters);
-        ThrowAssertCountFailed("ContainsSingle", 1, actualCount, userMessage);
+        string userMessage = BuildUserMessage(message);
+        ThrowAssertSingleMatchFailed(actualCount, userMessage);
 
         // Unreachable code but compiler cannot work it out
         return default;
@@ -225,7 +201,7 @@ public static void Contains<T>(T expected, IEnumerable<T> collection, string? me
         if (!collection.Contains(expected))
         {
             string userMessage = BuildUserMessage(message, parameters);
-            ThrowAssertFailed("Contains", userMessage);
+            ThrowAssertContainsItemFailed(userMessage);
         }
     }
 
@@ -264,7 +240,7 @@ public static void Contains<T>(T expected, IEnumerable<T> collection, IEqualityC
         if (!collection.Contains(expected, comparer))
         {
             string userMessage = BuildUserMessage(message, parameters);
-            ThrowAssertFailed("Contains", userMessage);
+            ThrowAssertContainsItemFailed(userMessage);
         }
     }
 
@@ -281,10 +257,10 @@ public static void Contains<T>(Func<T, bool> predicate, IEnumerable<T> collectio
     /// Tests whether the specified collection contains the given element.
     /// </summary>
     /// <typeparam name="T">The type of the collection items.</typeparam>
-    /// <param name="collection">The collection.</param>
     /// <param name="predicate">A function to test each element for a condition.</param>
+    /// <param name="collection">The collection.</param>
     /// <param name="message">The message to display when the assertion fails.</param>
-    public static void Contains<T>(IEnumerable<T> collection, Func<T, bool> predicate, string? message)
+    public static void Contains<T>(Func<T, bool> predicate, IEnumerable<T> collection, string? message)
         => Contains(predicate, collection, message, null);
 
     /// <summary>
@@ -300,7 +276,7 @@ public static void Contains<T>(Func<T, bool> predicate, IEnumerable<T> collectio
         if (!collection.Any(predicate))
         {
             string userMessage = BuildUserMessage(message, parameters);
-            ThrowAssertFailed("Contains", userMessage);
+            ThrowAssertContainsPredicateFailed(userMessage);
         }
     }
 
@@ -456,7 +432,7 @@ public static void Contains(string substring, string value, StringComparison com
         {
             string userMessage = BuildUserMessage(message, parameters);
             string finalMessage = string.Format(CultureInfo.CurrentCulture, FrameworkMessages.ContainsFail, value, substring, userMessage);
-            ThrowAssertFailed("StringAssert.Contains", finalMessage);
+            ThrowAssertFailed("Assert.Contains", finalMessage);
         }
     }
 
@@ -496,7 +472,7 @@ public static void DoesNotContain<T>(T expected, IEnumerable<T> collection, stri
         if (collection.Contains(expected))
         {
             string userMessage = BuildUserMessage(message, parameters);
-            ThrowAssertFailed("DoesNotContain", userMessage);
+            ThrowAssertDoesNotContainItemFailed(userMessage);
         }
     }
 
@@ -535,7 +511,7 @@ public static void DoesNotContain<T>(T expected, IEnumerable<T> collection, IEqu
         if (collection.Contains(expected, comparer))
         {
             string userMessage = BuildUserMessage(message, parameters);
-            ThrowAssertFailed("DoesNotContain", userMessage);
+            ThrowAssertDoesNotContainItemFailed(userMessage);
         }
     }
 
@@ -571,150 +547,150 @@ public static void DoesNotContain<T>(Func<T, bool> predicate, IEnumerable<T> col
         if (collection.Any(predicate))
         {
             string userMessage = BuildUserMessage(message, parameters);
-            ThrowAssertFailed("DoesNotContain", userMessage);
+            ThrowAssertDoesNotContainPredicateFailed(userMessage);
         }
     }
 
     /// <summary>
-    /// Tests whether the specified string contains the specified substring
-    /// and throws an exception if the substring does not occur within the
+    /// Tests whether the specified string does not contain the specified substring
+    /// and throws an exception if the substring occurs within the
     /// test string.
     /// </summary>
     /// <param name="substring">
-    /// The string expected to occur within <paramref name="value"/>.
+    /// The string expected to not occur within <paramref name="value"/>.
     /// </param>
     /// <param name="value">
-    /// The string that is expected to contain <paramref name="substring"/>.
+    /// The string that is expected to not contain <paramref name="substring"/>.
     /// </param>
     /// <exception cref="AssertFailedException">
     /// <paramref name="value"/> is null, or <paramref name="substring"/> is null,
-    /// or <paramref name="value"/> does not contain <paramref name="substring"/>.
+    /// or <paramref name="value"/> contains <paramref name="substring"/>.
     /// </exception>
     public static void DoesNotContain(string substring, string value)
         => DoesNotContain(substring, value, StringComparison.Ordinal, string.Empty);
 
     /// <summary>
-    /// Tests whether the specified string contains the specified substring
-    /// and throws an exception if the substring does not occur within the
+    /// Tests whether the specified string does not contain the specified substring
+    /// and throws an exception if the substring occurs within the
     /// test string.
     /// </summary>
     /// <param name="substring">
-    /// The string expected to occur within <paramref name="value"/>.
+    /// The string expected to not occur within <paramref name="value"/>.
     /// </param>
     /// <param name="value">
-    /// The string that is expected to contain <paramref name="substring"/>.
+    /// The string that is expected to not contain <paramref name="substring"/>.
     /// </param>
     /// <param name="message">
     /// The message to include in the exception when <paramref name="substring"/>
-    /// is not in <paramref name="value"/>. The message is shown in
+    /// is in <paramref name="value"/>. The message is shown in
     /// test results.
     /// </param>
     /// <exception cref="AssertFailedException">
     /// <paramref name="value"/> is null, or <paramref name="substring"/> is null,
-    /// or <paramref name="value"/> does not contain <paramref name="substring"/>.
+    /// or <paramref name="value"/> contains <paramref name="substring"/>.
     /// </exception>
     public static void DoesNotContain(string substring, string value, string? message)
         => DoesNotContain(substring, value, StringComparison.Ordinal, message);
 
     /// <summary>
-    /// Tests whether the specified string contains the specified substring
-    /// and throws an exception if the substring does not occur within the
+    /// Tests whether the specified string does not contain the specified substring
+    /// and throws an exception if the substring occurs within the
     /// test string.
     /// </summary>
     /// <param name="substring">
-    /// The string expected to occur within <paramref name="value"/>.
+    /// The string expected to not occur within <paramref name="value"/>.
     /// </param>
     /// <param name="value">
-    /// The string that is expected to contain <paramref name="substring"/>.
+    /// The string that is expected to not contain <paramref name="substring"/>.
     /// </param>
     /// <param name="message">
     /// The message to include in the exception when <paramref name="substring"/>
-    /// is not in <paramref name="value"/>. The message is shown in
+    /// is in <paramref name="value"/>. The message is shown in
     /// test results.
     /// </param>
     /// <param name="parameters">
     /// An array of parameters to use when formatting <paramref name="message"/>.
     /// </param>
     /// <exception cref="AssertFailedException">
     /// <paramref name="value"/> is null, or <paramref name="substring"/> is null,
-    /// or <paramref name="value"/> does not contain <paramref name="substring"/>.
+    /// or <paramref name="value"/> contains <paramref name="substring"/>.
     /// </exception>
     public static void DoesNotContain(string substring, string value, [StringSyntax(StringSyntaxAttribute.CompositeFormat)] string? message,
         params object?[]? parameters)
         => DoesNotContain(substring, value, StringComparison.Ordinal, message, parameters);
 
     /// <summary>
-    /// Tests whether the specified string contains the specified substring
-    /// and throws an exception if the substring does not occur within the
+    /// Tests whether the specified string does not contain the specified substring
+    /// and throws an exception if the substring occurs within the
     /// test string.
     /// </summary>
     /// <param name="substring">
-    /// The string expected to occur within <paramref name="value"/>.
+    /// The string expected to not occur within <paramref name="value"/>.
     /// </param>
     /// <param name="value">
-    /// The string that is expected to contain <paramref name="substring"/>.
+    /// The string that is expected to not contain <paramref name="substring"/>.
     /// </param>
     /// <param name="comparisonType">
     /// The comparison method to compare strings <paramref name="comparisonType"/>.
     /// </param>
     /// <exception cref="AssertFailedException">
     /// <paramref name="value"/> is null, or <paramref name="substring"/> is null,
-    /// or <paramref name="value"/> does not contain <paramref name="substring"/>.
+    /// or <paramref name="value"/> contains <paramref name="substring"/>.
     /// </exception>
     public static void DoesNotContain(string substring, string value, StringComparison comparisonType)
         => DoesNotContain(substring, value, comparisonType, string.Empty);
 
     /// <summary>
-    /// Tests whether the specified string contains the specified substring
-    /// and throws an exception if the substring does not occur within the
+    /// Tests whether the specified string does not contain the specified substring
+    /// and throws an exception if the substring occurs within the
     /// test string.
     /// </summary>
     /// <param name="substring">
-    /// The string expected to occur within <paramref name="value"/>.
+    /// The string expected to not occur within <paramref name="value"/>.
     /// </param>
     /// <param name="value">
-    /// The string that is expected to contain <paramref name="substring"/>.
+    /// The string that is expected to not contain <paramref name="substring"/>.
     /// </param>
     /// <param name="comparisonType">
     /// The comparison method to compare strings <paramref name="comparisonType"/>.
     /// </param>
     /// <param name="message">
     /// The message to include in the exception when <paramref name="substring"/>
-    /// is not in <paramref name="value"/>. The message is shown in
+    /// is in <paramref name="value"/>. The message is shown in
     /// test results.
     /// </param>
     /// <exception cref="AssertFailedException">
     /// <paramref name="value"/> is null, or <paramref name="substring"/> is null,
-    /// or <paramref name="value"/> does not contain <paramref name="substring"/>.
+    /// or <paramref name="value"/> contains <paramref name="substring"/>.
     /// </exception>
     public static void DoesNotContain(string substring, string value, StringComparison comparisonType, string? message)
         => DoesNotContain(substring, value, comparisonType, message, null);
 
     /// <summary>
-    /// Tests whether the specified string contains the specified substring
-    /// and throws an exception if the substring does not occur within the
+    /// Tests whether the specified string does not contain the specified substring
+    /// and throws an exception if the substring occurs within the
     /// test string.
     /// </summary>
     /// <param name="substring">
-    /// The string expected to occur within <paramref name="value"/>.
+    /// The string expected to not occur within <paramref name="value"/>.
     /// </param>
     /// <param name="value">
-    /// The string that is expected to contain <paramref name="substring"/>.
+    /// The string that is expected to not contain <paramref name="substring"/>.
     /// </param>
     /// <param name="comparisonType">
     /// The comparison method to compare strings <paramref name="comparisonType"/>.
     /// </param>
     /// <param name="message">
     /// The message to include in the exception when <paramref name="substring"/>
-    /// is not in <paramref name="value"/>. The message is shown in
+    /// is in <paramref name="value"/>. The message is shown in
     /// test results.
     /// </param>
     /// <param name="parameters">
     /// An array of parameters to use when formatting <paramref name="message"/>.
     /// </param>
     /// <exception cref="AssertFailedException">
     /// <paramref name="value"/> is null, or <paramref name="substring"/> is null,
-    /// or <paramref name="value"/> does not contain <paramref name="substring"/>.
+    /// or <paramref name="value"/> contains <paramref name="substring"/>.
     /// </exception>
     public static void DoesNotContain(string substring, string value, StringComparison comparisonType,
         [StringSyntax(StringSyntaxAttribute.CompositeFormat)] string? message, params object?[]? parameters)
@@ -727,39 +703,14 @@ public static void DoesNotContain(string substring, string value, StringComparis
         {
             string userMessage = BuildUserMessage(message, parameters);
             string finalMessage = string.Format(CultureInfo.CurrentCulture, FrameworkMessages.DoesNotContainFail, value, substring, userMessage);
-            ThrowAssertFailed("StringAssert.DoesNotContain", finalMessage);
+            ThrowAssertFailed("Assert.DoesNotContain", finalMessage);
         }
     }
 
     #endregion // DoesNotContain
 
     #region IsInRange
 
-    /// <summary>
-    /// Tests whether the specified value is within the expected range (inclusive).
-    /// The range includes both the minimum and maximum values.
-    /// </summary>
-    /// <typeparam name="T">The type of the values to compare.</typeparam>
-    /// <param name="minValue">The minimum value of the expected range (inclusive).</param>
-    /// <param name="maxValue">The maximum value of the expected range (inclusive).</param>
-    /// <param name="value">The value to test.</param>
-    public static void IsInRange<T>(T minValue, T maxValue, T value)
-        where T : struct, IComparable<T>
-        => IsInRange(minValue, maxValue, value, string.Empty, null);
-
-    /// <summary>
-    /// Tests whether the specified value is within the expected range (inclusive).
-    /// The range includes both the minimum and maximum values.
-    /// </summary>
-    /// <typeparam name="T">The type of the values to compare.</typeparam>
-    /// <param name="minValue">The minimum value of the expected range (inclusive).</param>
-    /// <param name="maxValue">The maximum value of the expected range (inclusive).</param>
-    /// <param name="value">The value to test.</param>
-    /// <param name="message">The message to display when the assertion fails.</param>
-    public static void IsInRange<T>(T minValue, T maxValue, T value, string? message)
-        where T : struct, IComparable<T>
-        => IsInRange(minValue, maxValue, value, message, null);
-
     /// <summary>
     /// Tests whether the specified value is within the expected range (inclusive).
     /// The range includes both the minimum and maximum values.
@@ -769,8 +720,7 @@ public static void IsInRange<T>(T minValue, T maxValue, T value, string? message
     /// <param name="maxValue">The maximum value of the expected range (inclusive).</param>
     /// <param name="value">The value to test.</param>
     /// <param name="message">The message format to display when the assertion fails.</param>
-    /// <param name="parameters">The parameters to format the message.</param>
-    public static void IsInRange<T>(T minValue, T maxValue, T value, [StringSyntax(StringSyntaxAttribute.CompositeFormat)] string? message, params object?[]? parameters)
+    public static void IsInRange<T>(T minValue, T maxValue, T value, string message = "")
         where T : struct, IComparable<T>
     {
         if (maxValue.CompareTo(minValue) <= 0)
@@ -780,11 +730,73 @@ public static void IsInRange<T>(T minValue, T maxValue, T value, [StringSyntax(S
 
         if (value.CompareTo(minValue) < 0 || value.CompareTo(maxValue) > 0)
         {
-            string userMessage = BuildUserMessage(message, parameters);
+            string userMessage = BuildUserMessage(message);
             string finalMessage = string.Format(CultureInfo.CurrentCulture, FrameworkMessages.IsInRangeFail, value, minValue, maxValue, userMessage);
             ThrowAssertFailed("IsInRange", finalMessage);
         }
     }
 
     #endregion // IsInRange
+
+    [DoesNotReturn]
+    private static void ThrowAssertSingleMatchFailed(int actualCount, string userMessage)
+    {
+        string finalMessage = string.Format(
+            CultureInfo.CurrentCulture,
+            FrameworkMessages.ContainsSingleMatchFailMsg,
+            userMessage,
+            actualCount);
+        ThrowAssertFailed("Assert.ContainsSingle", finalMessage);
+    }
+
+    [DoesNotReturn]
+    private static void ThrowAssertContainsSingleFailed(int actualCount, string userMessage)
+    {
+        string finalMessage = string.Format(
+            CultureInfo.CurrentCulture,
+            FrameworkMessages.ContainsSingleFailMsg,
+            userMessage,
+            actualCount);
+        ThrowAssertFailed("Assert.ContainsSingle", finalMessage);
+    }
+
+    [DoesNotReturn]
+    private static void ThrowAssertContainsItemFailed(string userMessage)
+    {
+        string finalMessage = string.Format(
+            CultureInfo.CurrentCulture,
+            FrameworkMessages.ContainsItemFailMsg,
+            userMessage);
+        ThrowAssertFailed("Assert.Contains", finalMessage);
+    }
+
+    [DoesNotReturn]
+    private static void ThrowAssertContainsPredicateFailed(string userMessage)
+    {
+        string finalMessage = string.Format(
+            CultureInfo.CurrentCulture,
+            FrameworkMessages.ContainsPredicateFailMsg,
+            userMessage);
+        ThrowAssertFailed("Assert.Contains", finalMessage);
+    }
+
+    [DoesNotReturn]
+    private static void ThrowAssertDoesNotContainItemFailed(string userMessage)
+    {
+        string finalMessage = string.Format(
+            CultureInfo.CurrentCulture,
+            FrameworkMessages.DoesNotContainItemFailMsg,
+            userMessage);
+        ThrowAssertFailed("Assert.DoesNotContain", finalMessage);
+    }
+
+    [DoesNotReturn]
+    private static void ThrowAssertDoesNotContainPredicateFailed(string userMessage)
+    {
+        string finalMessage = string.Format(
+            CultureInfo.CurrentCulture,
+            FrameworkMessages.DoesNotContainPredicateFailMsg,
+            userMessage);
+        ThrowAssertFailed("Assert.DoesNotContain", finalMessage);
+    }
 }
---FILE---
@@ -320,6 +320,6 @@ private static void ThrowAssertIsNotEmptyFailed(string userMessage)
             CultureInfo.CurrentCulture,
             FrameworkMessages.IsNotEmptyFailMsg,
             userMessage);
-        ThrowAssertFailed($"Assert.IsNotEmpty", finalMessage);
+        ThrowAssertFailed("Assert.IsNotEmpty", finalMessage);
     }
 }
---FILE---
@@ -0,0 +1,133 @@
+﻿// Copyright (c) Microsoft Corporation. All rights reserved.
+// Licensed under the MIT license. See LICENSE file in the project root for full license information.
+
+namespace Microsoft.VisualStudio.TestTools.UnitTesting;
+
+#pragma warning disable RS0026 // Do not add multiple public overloads with optional parameters
+
+public sealed partial class Assert
+{
+    #region EndsWith
+
+    /// <summary>
+    /// Tests whether the specified string ends with the specified substring
+    /// and throws an exception if the test string does not end with the
+    /// substring.
+    /// </summary>
+    /// <param name="substring">
+    /// The string expected to be a suffix of <paramref name="value"/>.
+    /// </param>
+    /// <param name="value">
+    /// The string that is expected to end with <paramref name="substring"/>.
+    /// </param>
+    /// <param name="message">
+    /// The message to include in the exception when <paramref name="value"/>
+    /// does not end with <paramref name="substring"/>. The message is
+    /// shown in test results.
+    /// </param>
+    /// <exception cref="AssertFailedException">
+    /// <paramref name="value"/> is null, or <paramref name="substring"/> is null,
+    /// or <paramref name="value"/> does not end with <paramref name="substring"/>.
+    /// </exception>
+    public static void EndsWith([NotNull] string? substring, [NotNull] string? value, string message = "")
+        => EndsWith(substring, value, StringComparison.Ordinal, message);
+
+    /// <summary>
+    /// Tests whether the specified string ends with the specified substring
+    /// and throws an exception if the test string does not end with the
+    /// substring.
+    /// </summary>
+    /// <param name="substring">
+    /// The string expected to be a suffix of <paramref name="value"/>.
+    /// </param>
+    /// <param name="value">
+    /// The string that is expected to end with <paramref name="substring"/>.
+    /// </param>
+    /// <param name="comparisonType">
+    /// The comparison method to compare strings <paramref name="comparisonType"/>.
+    /// </param>
+    /// <param name="message">
+    /// The message to include in the exception when <paramref name="value"/>
+    /// does not end with <paramref name="substring"/>. The message is
+    /// shown in test results.
+    /// </param>
+    /// <exception cref="AssertFailedException">
+    /// <paramref name="value"/> is null, or <paramref name="substring"/> is null,
+    /// or <paramref name="value"/> does not start with <paramref name="substring"/>.
+    /// </exception>
+    public static void EndsWith([NotNull] string? substring, [NotNull] string? value, StringComparison comparisonType, string message = "")
+    {
+        CheckParameterNotNull(value, "Assert.EndsWith", "value", string.Empty);
+        CheckParameterNotNull(substring, "Assert.EndsWith", "substring", string.Empty);
+        if (!value.EndsWith(substring, comparisonType))
+        {
+            string userMessage = BuildUserMessage(message);
+            string finalMessage = string.Format(CultureInfo.CurrentCulture, FrameworkMessages.EndsWithFail, value, substring, userMessage);
+            ThrowAssertFailed("Assert.EndsWith", finalMessage);
+        }
+    }
+
+    #endregion // EndsWith
+
+    #region DoesNotEndWith
+
+    /// <summary>
+    /// Tests whether the specified string does not end with the specified substring
+    /// and throws an exception if the test string does not end with the
+    /// substring.
+    /// </summary>
+    /// <param name="substring">
+    /// The string expected not to be a suffix of <paramref name="value"/>.
+    /// </param>
+    /// <param name="value">
+    /// The string that is expected not to end with <paramref name="substring"/>.
+    /// </param>
+    /// <param name="message">
+    /// The message to include in the exception when <paramref name="value"/>
+    /// ends with <paramref name="substring"/>. The message is
+    /// shown in test results.
+    /// </param>
+    /// <exception cref="AssertFailedException">
+    /// <paramref name="value"/> is null, or <paramref name="substring"/> is null,
+    /// or <paramref name="value"/> ends with <paramref name="substring"/>.
+    /// </exception>
+    public static void DoesNotEndWith([NotNull] string? substring, [NotNull] string? value, string message = "")
+        => DoesNotEndWith(substring, value, StringComparison.Ordinal, message);
+
+    /// <summary>
+    /// Tests whether the specified string does not end with the specified substring
+    /// and throws an exception if the test string does not end with the
+    /// substring.
+    /// </summary>
+    /// <param name="substring">
+    /// The string expected not to be a suffix of <paramref name="value"/>.
+    /// </param>
+    /// <param name="value">
+    /// The string that is expected not to end with <paramref name="substring"/>.
+    /// </param>
+    /// <param name="comparisonType">
+    /// The comparison method to compare strings <paramref name="comparisonType"/>.
+    /// </param>
+    /// <param name="message">
+    /// The message to include in the exception when <paramref name="value"/>
+    /// ends with <paramref name="substring"/>. The message is
+    /// shown in test results.
+    /// </param>
+    /// <exception cref="AssertFailedException">
+    /// <paramref name="value"/> is null, or <paramref name="substring"/> is null,
+    /// or <paramref name="value"/> ends with <paramref name="substring"/>.
+    /// </exception>
+    public static void DoesNotEndWith([NotNull] string? substring, [NotNull] string? value, StringComparison comparisonType, string message = "")
+    {
+        CheckParameterNotNull(value, "Assert.DoesNotEndWith", "value", string.Empty);
+        CheckParameterNotNull(substring, "Assert.DoesNotEndWith", "substring", string.Empty);
+        if (value.EndsWith(substring, comparisonType))
+        {
+            string userMessage = BuildUserMessage(message);
+            string finalMessage = string.Format(CultureInfo.CurrentCulture, FrameworkMessages.DoesNotEndWithFail, value, substring, userMessage);
+            ThrowAssertFailed("Assert.DoesNotEndWith", finalMessage);
+        }
+    }
+
+    #endregion // DoesNotEndWith
+}
---FILE---
@@ -0,0 +1,330 @@
+﻿// Copyright (c) Microsoft Corporation. All rights reserved.
+// Licensed under the MIT license. See LICENSE file in the project root for full license information.
+
+namespace Microsoft.VisualStudio.TestTools.UnitTesting;
+
+/// <summary>
+/// A collection of helper classes to test various conditions within
+/// unit tests. If the condition being tested is not met, an exception
+/// is thrown.
+/// </summary>
+public sealed partial class Assert
+{
+    #region IsGreaterThan
+
+    /// <summary>
+    /// Tests whether the value is greater than the lower bound and throws an exception
+    /// if it is not.
+    /// </summary>
+    /// <typeparam name="T">
+    /// The type of values to compare.
+    /// </typeparam>
+    /// <param name="lowerBound">
+    /// The lower bound value that the value should exceed.
+    /// </param>
+    /// <param name="value">
+    /// The value to compare. This is the value produced by the code under test.
+    /// </param>
+    /// <param name="message">
+    /// The message to include in the exception when <paramref name="value"/>
+    /// is not greater than <paramref name="lowerBound"/>. The message is shown in
+    /// test results.
+    /// </param>
+    /// <exception cref="AssertFailedException">
+    /// Thrown if <paramref name="value"/> is not greater than <paramref name="lowerBound"/>.
+    /// </exception>
+    public static void IsGreaterThan<T>(T lowerBound, T value, string message = "")
+        where T : IComparable<T>
+    {
+        if (value.CompareTo(lowerBound) > 0)
+        {
+            return;
+        }
+
+        string userMessage = BuildUserMessage(message);
+        ThrowAssertIsGreaterThanFailed(lowerBound, value, userMessage);
+    }
+
+    #endregion // IsGreaterThan
+
+    #region IsGreaterThanOrEqualTo
+
+    /// <summary>
+    /// Tests whether the value is greater than or equal to the lower bound and throws an exception
+    /// if it is not.
+    /// </summary>
+    /// <typeparam name="T">
+    /// The type of values to compare.
+    /// </typeparam>
+    /// <param name="lowerBound">
+    /// The lower bound value that the value should meet or exceed.
+    /// </param>
+    /// <param name="value">
+    /// The value to compare. This is the value produced by the code under test.
+    /// </param>
+    /// <param name="message">
+    /// The message to include in the exception when <paramref name="value"/>
+    /// is not greater than or equal to <paramref name="lowerBound"/>. The message is shown in
+    /// test results.
+    /// </param>
+    /// <exception cref="AssertFailedException">
+    /// Thrown if <paramref name="value"/> is not greater than or equal to <paramref name="lowerBound"/>.
+    /// </exception>
+    public static void IsGreaterThanOrEqualTo<T>(T lowerBound, T value, string message = "")
+        where T : IComparable<T>
+    {
+        if (value.CompareTo(lowerBound) >= 0)
+        {
+            return;
+        }
+
+        string userMessage = BuildUserMessage(message);
+        ThrowAssertIsGreaterThanOrEqualToFailed(lowerBound, value, userMessage);
+    }
+
+    #endregion // IsGreaterThanOrEqualTo
+
+    #region IsLessThan
+
+    /// <summary>
+    /// Tests whether the value is less than the upper bound and throws an exception
+    /// if it is not.
+    /// </summary>
+    /// <typeparam name="T">
+    /// The type of values to compare.
+    /// </typeparam>
+    /// <param name="upperBound">
+    /// The upper bound value that the value should be less than.
+    /// </param>
+    /// <param name="value">
+    /// The value to compare. This is the value produced by the code under test.
+    /// </param>
+    /// <param name="message">
+    /// The message to include in the exception when <paramref name="value"/>
+    /// is not less than <paramref name="upperBound"/>. The message is shown in
+    /// test results.
+    /// </param>
+    /// <exception cref="AssertFailedException">
+    /// Thrown if <paramref name="value"/> is not less than <paramref name="upperBound"/>.
+    /// </exception>
+    public static void IsLessThan<T>(T upperBound, T value, string message = "")
+        where T : IComparable<T>
+    {
+        if (value.CompareTo(upperBound) < 0)
+        {
+            return;
+        }
+
+        string userMessage = BuildUserMessage(message);
+        ThrowAssertIsLessThanFailed(upperBound, value, userMessage);
+    }
+
+    #endregion // IsLessThan
+
+    #region IsLessThanOrEqualTo
+
+    /// <summary>
+    /// Tests whether the value is less than or equal to the upper bound and throws an exception
+    /// if it is not.
+    /// </summary>
+    /// <typeparam name="T">
+    /// The type of values to compare.
+    /// </typeparam>
+    /// <param name="upperBound">
+    /// The upper bound value that the value should not exceed.
+    /// </param>
+    /// <param name="value">
+    /// The value to compare. This is the value produced by the code under test.
+    /// </param>
+    /// <param name="message">
+    /// The message to include in the exception when <paramref name="value"/>
+    /// is not less than or equal to <paramref name="upperBound"/>. The message is shown in
+    /// test results.
+    /// </param>
+    /// <exception cref="AssertFailedException">
+    /// Thrown if <paramref name="value"/> is not less than or equal to <paramref name="upperBound"/>.
+    /// </exception>
+    public static void IsLessThanOrEqualTo<T>(T upperBound, T value, string message = "")
+        where T : IComparable<T>
+    {
+        if (value.CompareTo(upperBound) <= 0)
+        {
+            return;
+        }
+
+        string userMessage = BuildUserMessage(message);
+        ThrowAssertIsLessThanOrEqualToFailed(upperBound, value, userMessage);
+    }
+
+    #endregion // IsLessThanOrEqualTo
+
+    #region IsPositive
+
+    /// <summary>
+    /// Tests whether the specified value is positive and throws an exception
+    /// if it is not.
+    /// </summary>
+    /// <typeparam name="T">
+    /// The type of value to test.
+    /// </typeparam>
+    /// <param name="value">
+    /// The value to test.
+    /// </param>
+    /// <param name="message">
+    /// The message to include in the exception when <paramref name="value"/>
+    /// is not positive. The message is shown in test results.
+    /// </param>
+    /// <exception cref="AssertFailedException">
+    /// Thrown if <paramref name="value"/> is not positive.
+    /// </exception>
+    public static void IsPositive<T>(T value, string message = "")
+        where T : struct, IComparable<T>
+    {
+        var zero = default(T);
+
+        // Handle special case for floating point NaN values
+        if (value is float floatValue && float.IsNaN(floatValue))
+        {
+            string userMessage = BuildUserMessage(message);
+            ThrowAssertIsPositiveFailed(value, userMessage);
+            return;
+        }
+
+        if (value is double doubleValue && double.IsNaN(doubleValue))
+        {
+            string userMessage = BuildUserMessage(message);
+            ThrowAssertIsPositiveFailed(value, userMessage);
+            return;
+        }
+
+        if (value.CompareTo(zero) > 0)
+        {
+            return;
+        }
+
+        string userMessage2 = BuildUserMessage(message);
+        ThrowAssertIsPositiveFailed(value, userMessage2);
+    }
+
+    #endregion // IsPositive
+
+    #region IsNegative
+
+    /// <summary>
+    /// Tests whether the specified value is negative and throws an exception
+    /// if it is not.
+    /// </summary>
+    /// <typeparam name="T">
+    /// The type of value to test.
+    /// </typeparam>
+    /// <param name="value">
+    /// The value to test.
+    /// </param>
+    /// <param name="message">
+    /// The message to include in the exception when <paramref name="value"/>
+    /// is not negative. The message is shown in test results.
+    /// </param>
+    /// <exception cref="AssertFailedException">
+    /// Thrown if <paramref name="value"/> is not negative.
+    /// </exception>
+    public static void IsNegative<T>(T value, string message = "")
+        where T : struct, IComparable<T>
+    {
+        var zero = default(T);
+
+        // Handle special case for floating point NaN values
+        if (value is float floatValue && float.IsNaN(floatValue))
+        {
+            string userMessage = BuildUserMessage(message);
+            ThrowAssertIsNegativeFailed(value, userMessage);
+            return;
+        }
+
+        if (value is double doubleValue && double.IsNaN(doubleValue))
+        {
+            string userMessage = BuildUserMessage(message);
+            ThrowAssertIsNegativeFailed(value, userMessage);
+            return;
+        }
+
+        if (value.CompareTo(zero) < 0)
+        {
+            return;
+        }
+
+        string userMessage2 = BuildUserMessage(message);
+        ThrowAssertIsNegativeFailed(value, userMessage2);
+    }
+
+    #endregion // IsNegative
+
+    [DoesNotReturn]
+    private static void ThrowAssertIsGreaterThanFailed<T>(T lowerBound, T value, string userMessage)
+    {
+        string finalMessage = string.Format(
+            CultureInfo.CurrentCulture,
+            FrameworkMessages.IsGreaterThanFailMsg,
+            userMessage,
+            ReplaceNulls(lowerBound),
+            ReplaceNulls(value));
+        ThrowAssertFailed("Assert.IsGreaterThan", finalMessage);
+    }
+
+    [DoesNotReturn]
+    private static void ThrowAssertIsGreaterThanOrEqualToFailed<T>(T lowerBound, T value, string userMessage)
+    {
+        string finalMessage = string.Format(
+            CultureInfo.CurrentCulture,
+            FrameworkMessages.IsGreaterThanOrEqualToFailMsg,
+            userMessage,
+            ReplaceNulls(lowerBound),
+            ReplaceNulls(value));
+        ThrowAssertFailed("Assert.IsGreaterThanOrEqualTo", finalMessage);
+    }
+
+    [DoesNotReturn]
+    private static void ThrowAssertIsLessThanFailed<T>(T upperBound, T value, string userMessage)
+    {
+        string finalMessage = string.Format(
+            CultureInfo.CurrentCulture,
+            FrameworkMessages.IsLessThanFailMsg,
+            userMessage,
+            ReplaceNulls(upperBound),
+            ReplaceNulls(value));
+        ThrowAssertFailed("Assert.IsLessThan", finalMessage);
+    }
+
+    [DoesNotReturn]
+    private static void ThrowAssertIsLessThanOrEqualToFailed<T>(T upperBound, T value, string userMessage)
+    {
+        string finalMessage = string.Format(
+            CultureInfo.CurrentCulture,
+            FrameworkMessages.IsLessThanOrEqualToFailMsg,
+            userMessage,
+            ReplaceNulls(upperBound),
+            ReplaceNulls(value));
+        ThrowAssertFailed("Assert.IsLessThanOrEqualTo", finalMessage);
+    }
+
+    [DoesNotReturn]
+    private static void ThrowAssertIsPositiveFailed<T>(T value, string userMessage)
+    {
+        string finalMessage = string.Format(
+            CultureInfo.CurrentCulture,
+            FrameworkMessages.IsPositiveFailMsg,
+            userMessage,
+            ReplaceNulls(value));
+        ThrowAssertFailed("Assert.IsPositive", finalMessage);
+    }
+
+    [DoesNotReturn]
+    private static void ThrowAssertIsNegativeFailed<T>(T value, string userMessage)
+    {
+        string finalMessage = string.Format(
+            CultureInfo.CurrentCulture,
+            FrameworkMessages.IsNegativeFailMsg,
+            userMessage,
+            ReplaceNulls(value));
+        ThrowAssertFailed("Assert.IsNegative", finalMessage);
+    }
+}
---FILE---
@@ -0,0 +1,135 @@
+﻿// Copyright (c) Microsoft Corporation. All rights reserved.
+// Licensed under the MIT license. See LICENSE file in the project root for full license information.
+
+namespace Microsoft.VisualStudio.TestTools.UnitTesting;
+
+#pragma warning disable RS0026 // Do not add multiple public overloads with optional parameters
+
+public sealed partial class Assert
+{
+    #region MatchesRegex
+
+    /// <summary>
+    /// Tests whether the specified string MatchesRegex a regular expression and
+    /// throws an exception if the string does not match the expression.
+    /// </summary>
+    /// <param name="pattern">
+    /// The regular expression that <paramref name="value"/> is
+    /// expected to match.
+    /// </param>
+    /// <param name="value">
+    /// The string that is expected to match <paramref name="pattern"/>.
+    /// </param>
+    /// <param name="message">
+    /// The message to include in the exception when <paramref name="value"/>
+    /// does not match <paramref name="pattern"/>. The message is shown in
+    /// test results.
+    /// </param>
+    /// <exception cref="AssertFailedException">
+    /// <paramref name="value"/> is null, or <paramref name="pattern"/> is null,
+    /// or <paramref name="value"/> does not match <paramref name="pattern"/>.
+    /// </exception>
+    public static void MatchesRegex([NotNull] Regex? pattern, [NotNull] string? value, string message = "")
+    {
+        CheckParameterNotNull(value, "Assert.MatchesRegex", "value", string.Empty);
+        CheckParameterNotNull(pattern, "Assert.MatchesRegex", "pattern", string.Empty);
+
+        if (!pattern.IsMatch(value))
+        {
+            string userMessage = BuildUserMessage(message);
+            string finalMessage = string.Format(CultureInfo.CurrentCulture, FrameworkMessages.IsMatchFail, value, pattern, userMessage);
+            ThrowAssertFailed("Assert.MatchesRegex", finalMessage);
+        }
+    }
+
+    /// <summary>
+    /// Tests whether the specified string MatchesRegex a regular expression and
+    /// throws an exception if the string does not match the expression.
+    /// </summary>
+    /// <param name="pattern">
+    /// The regular expression that <paramref name="value"/> is
+    /// expected to match.
+    /// </param>
+    /// <param name="value">
+    /// The string that is expected to match <paramref name="pattern"/>.
+    /// </param>
+    /// <param name="message">
+    /// The message to include in the exception when <paramref name="value"/>
+    /// does not match <paramref name="pattern"/>. The message is shown in
+    /// test results.
+    /// </param>
+    /// <exception cref="AssertFailedException">
+    /// <paramref name="value"/> is null, or <paramref name="pattern"/> is null,
+    /// or <paramref name="value"/> does not match <paramref name="pattern"/>.
+    /// </exception>
+    public static void MatchesRegex([NotNull] string? pattern, [NotNull] string? value, string message = "")
+        => MatchesRegex(ToRegex(pattern), value, message);
+
+    #endregion // MatchesRegex
+
+    #region DoesNotMatchRegex
+
+    /// <summary>
+    /// Tests whether the specified string does not match a regular expression
+    /// and throws an exception if the string MatchesRegex the expression.
+    /// </summary>
+    /// <param name="pattern">
+    /// The regular expression that <paramref name="value"/> is
+    /// expected to not match.
+    /// </param>
+    /// <param name="value">
+    /// The string that is expected not to match <paramref name="pattern"/>.
+    /// </param>
+    /// <param name="message">
+    /// The message to include in the exception when <paramref name="value"/>
+    /// MatchesRegex <paramref name="pattern"/>. The message is shown in test
+    /// results.
+    /// </param>
+    /// <exception cref="AssertFailedException">
+    /// <paramref name="value"/> is null, or <paramref name="pattern"/> is null,
+    /// or <paramref name="value"/> MatchesRegex <paramref name="pattern"/>.
+    /// </exception>
+    public static void DoesNotMatchRegex([NotNull] Regex? pattern, [NotNull] string? value, string message = "")
+    {
+        CheckParameterNotNull(value, "Assert.DoesNotMatchRegex", "value", string.Empty);
+        CheckParameterNotNull(pattern, "Assert.DoesNotMatchRegex", "pattern", string.Empty);
+
+        if (pattern.IsMatch(value))
+        {
+            string userMessage = BuildUserMessage(message);
+            string finalMessage = string.Format(CultureInfo.CurrentCulture, FrameworkMessages.IsNotMatchFail, value, pattern, userMessage);
+            ThrowAssertFailed("Assert.DoesNotMatchRegex", finalMessage);
+        }
+    }
+
+    /// <summary>
+    /// Tests whether the specified string does not match a regular expression
+    /// and throws an exception if the string MatchesRegex the expression.
+    /// </summary>
+    /// <param name="pattern">
+    /// The regular expression that <paramref name="value"/> is
+    /// expected to not match.
+    /// </param>
+    /// <param name="value">
+    /// The string that is expected not to match <paramref name="pattern"/>.
+    /// </param>
+    /// <param name="message">
+    /// The message to include in the exception when <paramref name="value"/>
+    /// MatchesRegex <paramref name="pattern"/>. The message is shown in test
+    /// results.
+    /// </param>
+    /// <exception cref="AssertFailedException">
+    /// <paramref name="value"/> is null, or <paramref name="pattern"/> is null,
+    /// or <paramref name="value"/> MatchesRegex <paramref name="pattern"/>.
+    /// </exception>
+    public static void DoesNotMatchRegex([NotNull] string? pattern, [NotNull] string? value, string message = "")
+        => DoesNotMatchRegex(ToRegex(pattern), value, message);
+
+    #endregion // DoesNotMatchRegex
+
+    private static Regex? ToRegex([NotNull] string? pattern)
+    {
+        CheckParameterNotNull(pattern, "Assert.MatchesRegex", "pattern", string.Empty);
+        return new Regex(pattern);
+    }
+}
---FILE---
@@ -0,0 +1,131 @@
+﻿// Copyright (c) Microsoft Corporation. All rights reserved.
+// Licensed under the MIT license. See LICENSE file in the project root for full license information.
+
+namespace Microsoft.VisualStudio.TestTools.UnitTesting;
+
+#pragma warning disable RS0026 // Do not add multiple public overloads with optional parameters
+
+public sealed partial class Assert
+{
+    #region StartsWith
+
+    /// <summary>
+    /// Tests whether the specified string begins with the specified substring
+    /// and throws an exception if the test string does not start with the
+    /// substring.
+    /// </summary>
+    /// <param name="substring">
+    /// The string expected to be a prefix of <paramref name="value"/>.
+    /// </param>
+    /// <param name="value">
+    /// The string that is expected to begin with <paramref name="substring"/>.
+    /// </param>
+    /// <param name="message">
+    /// The message to include in the exception when <paramref name="value"/>
+    /// does not begin with <paramref name="substring"/>. The message is
+    /// shown in test results.
+    /// </param>
+    /// <exception cref="AssertFailedException">
+    /// <paramref name="value"/> is null, or <paramref name="substring"/> is null,
+    /// or <paramref name="value"/> does not start with <paramref name="substring"/>.
+    /// </exception>
+    public static void StartsWith([NotNull] string? substring, [NotNull] string? value, string message = "")
+        => StartsWith(substring, value, StringComparison.Ordinal, message);
+
+    /// <summary>
+    /// Tests whether the specified string begins with the specified substring
+    /// and throws an exception if the test string does not start with the
+    /// substring.
+    /// </summary>
+    /// <param name="substring">
+    /// The string expected to be a prefix of <paramref name="value"/>.
+    /// </param>
+    /// <param name="value">
+    /// The string that is expected to begin with <paramref name="substring"/>.
+    /// </param>
+    /// <param name="comparisonType">
+    /// The comparison method to compare strings <paramref name="comparisonType"/>.
+    /// </param>
+    /// <param name="message">
+    /// The message to include in the exception when <paramref name="value"/>
+    /// does not begin with <paramref name="substring"/>. The message is
+    /// shown in test results.
+    /// </param>
+    /// <exception cref="AssertFailedException">
+    /// <paramref name="value"/> is null, or <paramref name="substring"/> is null,
+    /// or <paramref name="value"/> does not start with <paramref name="substring"/>.
+    /// </exception>
+    public static void StartsWith([NotNull] string? substring, [NotNull] string? value, StringComparison comparisonType, string message = "")
+    {
+        CheckParameterNotNull(value, "Assert.StartsWith", "value", string.Empty);
+        CheckParameterNotNull(substring, "Assert.StartsWith", "substring", string.Empty);
+        if (!value.StartsWith(substring, comparisonType))
+        {
+            string userMessage = BuildUserMessage(message);
+            string finalMessage = string.Format(CultureInfo.CurrentCulture, FrameworkMessages.StartsWithFail, value, substring, userMessage);
+            ThrowAssertFailed("Assert.StartsWith", finalMessage);
+        }
+    }
+
+    #endregion // StartsWith
+
+    #region DoesNotStartWith
+
+    /// <summary>
+    /// Tests whether the specified string does not begin with the specified substring
+    /// and throws an exception if the test string does start with the substring.
+    /// </summary>
+    /// <param name="substring">
+    /// The string expected to be a prefix of <paramref name="value"/>.
+    /// </param>
+    /// <param name="value">
+    /// The string that is expected to begin with <paramref name="substring"/>.
+    /// </param>
+    /// <param name="message">
+    /// The message to include in the exception when <paramref name="value"/>
+    /// does not begin with <paramref name="substring"/>. The message is
+    /// shown in test results.
+    /// </param>
+    /// <exception cref="AssertFailedException">
+    /// <paramref name="value"/> is null, or <paramref name="substring"/> is null,
+    /// or <paramref name="value"/> does not start with <paramref name="substring"/>.
+    /// </exception>
+    public static void DoesNotStartWith([NotNull] string? substring, [NotNull] string? value, string message = "")
+        => DoesNotStartWith(substring, value, StringComparison.Ordinal, message);
+
+    /// <summary>
+    /// Tests whether the specified string does not begin with the specified substring
+    /// and throws an exception if the test string does start with the substring.
+    /// </summary>
+    /// <param name="substring">
+    /// The string expected to be a prefix of <paramref name="value"/>.
+    /// </param>
+    /// <param name="value">
+    /// The string that is expected to begin with <paramref name="substring"/>.
+    /// </param>
+    /// <param name="comparisonType">
+    /// The comparison method to compare strings <paramref name="comparisonType"/>.
+    /// </param>
+    /// <param name="message">
+    /// The message to include in the exception when <paramref name="value"/>
+    /// does not begin with <paramref name="substring"/>. The message is
+    /// shown in test results.
+    /// </param>
+    /// <exception cref="AssertFailedException">
+    /// <paramref name="value"/> is null, or <paramref name="substring"/> is null,
+    /// or <paramref name="value"/> does not start with <paramref name="substring"/>.
+    /// </exception>
+    public static void DoesNotStartWith([NotNull] string? substring, [NotNull] string? value, StringComparison comparisonType, string message = "")
+    {
+        CheckParameterNotNull(value, "Assert.DoesNotStartWith", "value", string.Empty);
+        CheckParameterNotNull(substring, "Assert.DoesNotStartWith", "substring", string.Empty);
+        if (value.StartsWith(substring, comparisonType))
+        {
+            string userMessage = BuildUserMessage(message);
+            string finalMessage = string.Format(CultureInfo.CurrentCulture, FrameworkMessages.DoesNotStartWithFail, value, substring, userMessage);
+            ThrowAssertFailed("Assert.DoesNotStartWith", finalMessage);
+        }
+    }
+
+    #endregion // DoesNotStartWith
+}
---FILE---
@@ -14,6 +14,17 @@ private Assert()
     {
     }
 
+    /// <summary>
+    /// Gets the singleton instance of the Assert functionality.
+    /// </summary>
+    /// <remarks>
+    /// Users can use this to plug-in custom assertions through C# extension methods.
+    /// For instance, the signature of a custom assertion provider could be "public static void IsOfType&lt;T&gt;(this Assert assert, object obj)"
+    /// Users could then use a syntax similar to the default assertions which in this case is "Assert.Instance.IsOfType&lt;Dog&gt;(animal);"
+    /// More documentation is at "https://github.com/Microsoft/testfx/docs/README.md".
+    /// </remarks>
+    public static Assert Instance { get; } = new Assert();
+
     /// <summary>
     /// Gets the singleton instance of the Assert functionality.
     /// </summary>
@@ -23,7 +34,12 @@ private Assert()
     /// Users could then use a syntax similar to the default assertions which in this case is "Assert.That.IsOfType&lt;Dog&gt;(animal);"
     /// More documentation is at "https://github.com/Microsoft/testfx/docs/README.md".
     /// </remarks>
-    public static Assert That { get; } = new Assert();
+#if NET6_0_OR_GREATER
+    [Obsolete(FrameworkConstants.ThatPropertyObsoleteMessage, DiagnosticId = "MSTESTOBS")]
+#else
+    [Obsolete(FrameworkConstants.ThatPropertyObsoleteMessage)]
+#endif
+    public static Assert That { get; } = Instance;
 
     /// <summary>
     /// Replaces null characters ('\0') with "\\0".
@@ -139,24 +155,53 @@ private static int CompareInternal(string? expected, string? actual, bool ignore
         => string.Compare(expected, actual, ignoreCase, culture);
 #pragma warning restore CA1309 // Use ordinal string comparison
 
-    #region EqualsAssertion
+    #region DoNotUse
 
     /// <summary>
     /// Static equals overloads are used for comparing instances of two types for reference
     /// equality. This method should <b>not</b> be used for comparison of two instances for
-    /// equality. This object will <b>always</b> throw with Assert.Fail. Please use
-    /// Assert.AreEqual and associated overloads in your unit tests.
+    /// equality. Please use Assert.AreEqual and associated overloads in your unit tests.
     /// </summary>
     /// <param name="objA"> Object A. </param>
     /// <param name="objB"> Object B. </param>
-    /// <returns> False, always. </returns>
+    /// <returns> Never returns. </returns>
     [SuppressMessage("Microsoft.Naming", "CA1720:IdentifiersShouldNotContainTypeNames", MessageId = "obj", Justification = "We want to compare 'object A' with 'object B', so it makes sense to have 'obj' in the parameter name")]
-#pragma warning disable IDE0060 // Remove unused parameter
+    [Obsolete(
+        FrameworkConstants.DoNotUseAssertEquals,
+#if DEBUG
+        error: false)]
+#else
+        error: true)]
+#endif
+    [DoesNotReturn]
     public static new bool Equals(object? objA, object? objB)
-#pragma warning restore IDE0060 // Remove unused parameter
     {
         Fail(FrameworkMessages.DoNotUseAssertEquals);
         return false;
     }
+
+    /// <summary>
+    /// Static ReferenceEquals overloads are used for comparing instances of two types for reference
+    /// equality. This method should <b>not</b> be used for comparison of two instances for
+    /// reference equality. Please use Assert.AreSame and associated overloads in your unit tests.
+    /// </summary>
+    /// <param name="objA"> Object A. </param>
+    /// <param name="objB"> Object B. </param>
+    /// <returns> Never returns. </returns>
+    [SuppressMessage("Microsoft.Naming", "CA1720:IdentifiersShouldNotContainTypeNames", MessageId = "obj", Justification = "We want to compare 'object A' with 'object B', so it makes sense to have 'obj' in the parameter name")]
+    [Obsolete(
+        FrameworkConstants.DoNotUseAssertReferenceEquals,
+#if DEBUG
+        error: false)]
+#else
+        error: true)]
+#endif
+    [DoesNotReturn]
+    public static new bool ReferenceEquals(object? objA, object? objB)
+    {
+        Fail(FrameworkMessages.DoNotUseAssertReferenceEquals);
+        return false;
+    }
+
     #endregion
 }
---FILE---
@@ -16,6 +16,17 @@ private CollectionAssert()
     {
     }
 
+    /// <summary>
+    /// Gets the singleton instance of the CollectionAssert functionality.
+    /// </summary>
+    /// <remarks>
+    /// Users can use this to plug-in custom assertions through C# extension methods.
+    /// For instance, the signature of a custom assertion provider could be "public static void AreEqualUnordered(this CollectionAssert customAssert, ICollection expected, ICollection actual)"
+    /// Users could then use a syntax similar to the default assertions which in this case is "CollectionAssert.Instance.AreEqualUnordered(list1, list2);"
+    /// More documentation is at "https://github.com/Microsoft/testfx/docs/README.md".
+    /// </remarks>
+    public static CollectionAssert Instance { get; } = new CollectionAssert();
+
     /// <summary>
     /// Gets the singleton instance of the CollectionAssert functionality.
     /// </summary>
@@ -25,7 +36,12 @@ private CollectionAssert()
     /// Users could then use a syntax similar to the default assertions which in this case is "CollectionAssert.That.AreEqualUnordered(list1, list2);"
     /// More documentation is at "https://github.com/Microsoft/testfx/docs/README.md".
     /// </remarks>
-    public static CollectionAssert That { get; } = new CollectionAssert();
+#if NET6_0_OR_GREATER
+    [Obsolete(FrameworkConstants.ThatPropertyObsoleteMessage, DiagnosticId = "MSTESTOBS")]
+#else
+    [Obsolete(FrameworkConstants.ThatPropertyObsoleteMessage)]
+#endif
+    public static CollectionAssert That { get; } = Instance;
 
     #endregion
 
@@ -99,7 +115,7 @@ public static void Contains([NotNull] ICollection? collection, object? element,
 
         foreach (object? current in collection)
         {
-            if (Equals(current, element))
+            if (object.Equals(current, element))
             {
                 return;
             }
@@ -176,7 +192,7 @@ public static void DoesNotContain([NotNull] ICollection? collection, object? ele
 
         foreach (object? current in collection)
         {
-            if (Equals(current, element))
+            if (object.Equals(current, element))
             {
                 Assert.ThrowAssertFailed("CollectionAssert.DoesNotContain", Assert.BuildUserMessage(message, parameters));
             }
@@ -691,7 +707,7 @@ public static void AreEquivalent<T>(
         }
 
         // If the references are the same or both collections are null, they are equivalent.
-        if (ReferenceEquals(expected, actual) || expected == null)
+        if (object.ReferenceEquals(expected, actual) || expected == null)
         {
             return;
         }
@@ -926,7 +942,7 @@ public static void AreNotEquivalent<T>(
 
         // If the references are the same or both collections are null, they
         // are equivalent. object.ReferenceEquals will handle case where both are null.
-        if (ReferenceEquals(expected, actual))
+        if (object.ReferenceEquals(expected, actual))
         {
             string userMessage = Assert.BuildUserMessage(message, parameters);
             string finalMessage = string.Format(
@@ -1598,7 +1614,7 @@ private static bool AreCollectionsEqual(ICollection? expected, ICollection? actu
         ref string reason)
     {
         Assert.CheckParameterNotNull(comparer, "Assert.AreCollectionsEqual", "comparer", string.Empty);
-        if (ReferenceEquals(expected, actual))
+        if (object.ReferenceEquals(expected, actual))
         {
             reason = string.Format(CultureInfo.CurrentCulture, FrameworkMessages.BothCollectionsSameReference, string.Empty);
             return true;
@@ -1685,4 +1701,54 @@ private sealed class ObjectComparer : IComparer
         int IComparer.Compare(object? x, object? y) => Equals(x, y) ? 0 : -1;
     }
     #endregion
+
+    #region DoNotUse
+
+    /// <summary>
+    /// Static equals overloads are used for comparing instances of two types for equality.
+    /// This method should <b>not</b> be used for comparison of two instances for equality.
+    /// Please use CollectionAssert.AreEqual and associated overloads in your unit tests.
+    /// </summary>
+    /// <param name="objA"> Object A. </param>
+    /// <param name="objB"> Object B. </param>
+    /// <returns> Never returns. </returns>
+    [SuppressMessage("Microsoft.Naming", "CA1720:IdentifiersShouldNotContainTypeNames", MessageId = "obj", Justification = "We want to compare 'object A' with 'object B', so it makes sense to have 'obj' in the parameter name")]
+    [Obsolete(
+        FrameworkConstants.DoNotUseCollectionAssertEquals,
+#if DEBUG
+        error: false)]
+#else
+        error: true)]
+#endif
+    [DoesNotReturn]
+    public static new bool Equals(object? objA, object? objB)
+    {
+        Assert.Fail(FrameworkMessages.DoNotUseCollectionAssertEquals);
+        return false;
+    }
+
+    /// <summary>
+    /// Static ReferenceEquals overloads are used for comparing instances of two types for reference
+    /// equality. This method should <b>not</b> be used for comparison of two instances for
+    /// reference equality. Please use CollectionAssert methods or Assert.AreSame and associated overloads in your unit tests.
+    /// </summary>
+    /// <param name="objA"> Object A. </param>
+    /// <param name="objB"> Object B. </param>
+    /// <returns> Never returns. </returns>
+    [SuppressMessage("Microsoft.Naming", "CA1720:IdentifiersShouldNotContainTypeNames", MessageId = "obj", Justification = "We want to compare 'object A' with 'object B', so it makes sense to have 'obj' in the parameter name")]
+    [Obsolete(
+        FrameworkConstants.DoNotUseCollectionAssertReferenceEquals,
+#if DEBUG
+        error: false)]
+#else
+        error: true)]
+#endif
+    [DoesNotReturn]
+    public static new bool ReferenceEquals(object? objA, object? objB)
+    {
+        Assert.Fail(FrameworkMessages.DoNotUseCollectionAssertReferenceEquals);
+        return false;
+    }
+
+    #endregion
 }
---FILE---
@@ -16,6 +16,17 @@ private StringAssert()
     {
     }
 
+    /// <summary>
+    /// Gets the singleton instance of the StringAssert functionality.
+    /// </summary>
+    /// <remarks>
+    /// Users can use this to plug-in custom assertions through C# extension methods.
+    /// For instance, the signature of a custom assertion provider could be "public static void ContainsWords(this StringAssert customAssert, string value, ICollection substrings)"
+    /// Users could then use a syntax similar to the default assertions which in this case is "StringAssert.Instance.ContainsWords(value, substrings);"
+    /// More documentation is at "https://github.com/Microsoft/testfx/docs/README.md".
+    /// </remarks>
+    public static StringAssert Instance { get; } = new StringAssert();
+
     /// <summary>
     /// Gets the singleton instance of the StringAssert functionality.
     /// </summary>
@@ -25,7 +36,12 @@ private StringAssert()
     /// Users could then use a syntax similar to the default assertions which in this case is "StringAssert.That.ContainsWords(value, substrings);"
     /// More documentation is at "https://github.com/Microsoft/testfx/docs/README.md".
     /// </remarks>
-    public static StringAssert That { get; } = new StringAssert();
+#if NET6_0_OR_GREATER
+    [Obsolete(FrameworkConstants.ThatPropertyObsoleteMessage, DiagnosticId = "MSTESTOBS")]
+#else
+    [Obsolete(FrameworkConstants.ThatPropertyObsoleteMessage)]
+#endif
+    public static StringAssert That { get; } = Instance;
 
     #endregion
 
@@ -657,4 +673,54 @@ public static void DoesNotMatch([NotNull] string? value, [NotNull] Regex? patter
     }
 
     #endregion Regular Expressions
+
+    #region DoNotUse
+
+    /// <summary>
+    /// Static equals overloads are used for comparing instances of two types for equality.
+    /// This method should <b>not</b> be used for comparison of two instances for equality.
+    /// Please use StringAssert methods or Assert.AreEqual and associated overloads in your unit tests.
+    /// </summary>
+    /// <param name="objA"> Object A. </param>
+    /// <param name="objB"> Object B. </param>
+    /// <returns> Never returns. </returns>
+    [SuppressMessage("Microsoft.Naming", "CA1720:IdentifiersShouldNotContainTypeNames", MessageId = "obj", Justification = "We want to compare 'object A' with 'object B', so it makes sense to have 'obj' in the parameter name")]
+    [Obsolete(
+        FrameworkConstants.DoNotUseStringAssertEquals,
+#if DEBUG
+        error: false)]
+#else
+        error: true)]
+#endif
+    [DoesNotReturn]
+    public static new bool Equals(object? objA, object? objB)
+    {
+        Assert.Fail(FrameworkMessages.DoNotUseStringAssertEquals);
+        return false;
+    }
+
+    /// <summary>
+    /// Static ReferenceEquals overloads are used for comparing instances of two types for reference
+    /// equality. This method should <b>not</b> be used for comparison of two instances for
+    /// reference equality. Please use StringAssert methods or Assert.AreSame and associated overloads in your unit tests.
+    /// </summary>
+    /// <param name="objA"> Object A. </param>
+    /// <param name="objB"> Object B. </param>
+    /// <returns> Never returns. </returns>
+    [SuppressMessage("Microsoft.Naming", "CA1720:IdentifiersShouldNotContainTypeNames", MessageId = "obj", Justification = "We want to compare 'object A' with 'object B', so it makes sense to have 'obj' in the parameter name")]
+    [Obsolete(
+        FrameworkConstants.DoNotUseStringAssertReferenceEquals,
+#if DEBUG
+        error: false)]
+#else
+        error: true)]
+#endif
+    [DoesNotReturn]
+    public static new bool ReferenceEquals(object? objA, object? objB)
+    {
+        Assert.Fail(FrameworkMessages.DoNotUseStringAssertReferenceEquals);
+        return false;
+    }
+
+    #endregion
 }
---FILE---
@@ -9,4 +9,11 @@ namespace Microsoft.VisualStudio.TestTools.UnitTesting;
 internal static class FrameworkConstants
 {
     internal const string PublicTypeObsoleteMessage = "We will remove or hide this type starting with v4. If you are using this type, reach out to our team on https://github.com/microsoft/testfx.";
+    internal const string ThatPropertyObsoleteMessage = "The 'That' property is obsolete and will be removed in a future version. Use the 'Instance' property instead.";
+    internal const string DoNotUseAssertEquals = "Assert.Equals should not be used for Assertions. Please use Assert.AreEqual & overloads instead.";
+    internal const string DoNotUseAssertReferenceEquals = "Assert.ReferenceEquals should not be used for Assertions. Please use Assert.AreSame & overloads instead.";
+    internal const string DoNotUseStringAssertEquals = "StringAssert.Equals should not be used for Assertions. Please use StringAssert methods or Assert.AreEqual & overloads instead.";
+    internal const string DoNotUseStringAssertReferenceEquals = "StringAssert.ReferenceEquals should not be used for Assertions. Please use StringAssert methods or Assert.AreSame & overloads instead.";
+    internal const string DoNotUseCollectionAssertEquals = "CollectionAssert.Equals should not be used for Assertions. Please use CollectionAssert.AreEqual & overloads instead.";
+    internal const string DoNotUseCollectionAssertReferenceEquals = "CollectionAssert.ReferenceEquals should not be used for Assertions. Please use CollectionAssert methods or Assert.AreSame & overloads instead.";
 }
---FILE---
@@ -29,7 +29,7 @@ internal static class TestDataSourceUtilities
             CultureInfo.CurrentCulture,
             FrameworkMessages.DataDrivenResultDisplayName,
             methodDisplayName,
-            string.Join(",", displayData.Select(x => GetHumanizedArguments(x, testIdGenerationStrategy))));
+            string.Join(',', displayData.Select(x => GetHumanizedArguments(x, testIdGenerationStrategy))));
     }
 
     /// <summary>
@@ -65,6 +65,6 @@ internal static class TestDataSourceUtilities
         // We need to box the object here so that we can support value types
         IEnumerable<object> boxedObjectEnumerable = ((IEnumerable)data).Cast<object>();
         IEnumerable<string?> elementStrings = boxedObjectEnumerable.Select(x => GetHumanizedArguments(x, testIdGenerationStrategy));
-        return $"[{string.Join(",", elementStrings)}]";
+        return $"[{string.Join(',', elementStrings)}]";
     }
 }
---FILE---
@@ -624,7 +624,6 @@ static Microsoft.VisualStudio.TestTools.UnitTesting.Assert.Contains(string! subs
 static Microsoft.VisualStudio.TestTools.UnitTesting.Assert.Contains(string! substring, string! value, System.StringComparison comparisonType, string? message) -> void
 static Microsoft.VisualStudio.TestTools.UnitTesting.Assert.Contains(string! substring, string! value, System.StringComparison comparisonType) -> void
 static Microsoft.VisualStudio.TestTools.UnitTesting.Assert.Contains(string! substring, string! value) -> void
-static Microsoft.VisualStudio.TestTools.UnitTesting.Assert.Contains<T>(System.Collections.Generic.IEnumerable<T>! collection, System.Func<T, bool>! predicate, string? message) -> void
 static Microsoft.VisualStudio.TestTools.UnitTesting.Assert.Contains<T>(System.Func<T, bool>! predicate, System.Collections.Generic.IEnumerable<T>! collection, string? message, params object?[]? parameters) -> void
 static Microsoft.VisualStudio.TestTools.UnitTesting.Assert.Contains<T>(System.Func<T, bool>! predicate, System.Collections.Generic.IEnumerable<T>! collection) -> void
 static Microsoft.VisualStudio.TestTools.UnitTesting.Assert.Contains<T>(T expected, System.Collections.Generic.IEnumerable<T>! collection, string? message, params object?[]? parameters) -> void
---FILE---
@@ -6,10 +6,34 @@ Microsoft.VisualStudio.TestTools.UnitTesting.ConditionBaseAttribute.Mode.get ->
 override Microsoft.VisualStudio.TestTools.UnitTesting.CIConditionAttribute.GroupName.get -> string!
 override Microsoft.VisualStudio.TestTools.UnitTesting.CIConditionAttribute.IgnoreMessage.get -> string?
 override Microsoft.VisualStudio.TestTools.UnitTesting.CIConditionAttribute.ShouldRun.get -> bool
-static Microsoft.VisualStudio.TestTools.UnitTesting.Assert.IsInRange<T>(T minValue, T maxValue, T value) -> void
-static Microsoft.VisualStudio.TestTools.UnitTesting.Assert.IsInRange<T>(T minValue, T maxValue, T value, string? message) -> void
-static Microsoft.VisualStudio.TestTools.UnitTesting.Assert.IsInRange<T>(T minValue, T maxValue, T value, string? message, params object?[]? parameters) -> void
-static Microsoft.VisualStudio.TestTools.UnitTesting.Assert.ContainsSingle<T>(System.Func<T, bool>! predicate, System.Collections.Generic.IEnumerable<T>! collection) -> T
-static Microsoft.VisualStudio.TestTools.UnitTesting.Assert.ContainsSingle<T>(System.Func<T, bool>! predicate, System.Collections.Generic.IEnumerable<T>! collection, string? message) -> T
-static Microsoft.VisualStudio.TestTools.UnitTesting.Assert.ContainsSingle<T>(System.Func<T, bool>! predicate, System.Collections.Generic.IEnumerable<T>! collection, string? message, params object?[]? parameters) -> T
+static Microsoft.VisualStudio.TestTools.UnitTesting.Assert.ContainsSingle<T>(System.Func<T, bool>! predicate, System.Collections.Generic.IEnumerable<T>! collection, string! message = "") -> T
+static Microsoft.VisualStudio.TestTools.UnitTesting.Assert.DoesNotEndWith(string? substring, string? value, string! message = "") -> void
+static Microsoft.VisualStudio.TestTools.UnitTesting.Assert.DoesNotEndWith(string? substring, string? value, System.StringComparison comparisonType, string! message = "") -> void
+static Microsoft.VisualStudio.TestTools.UnitTesting.Assert.DoesNotMatchRegex(string? pattern, string? value, string! message = "") -> void
+static Microsoft.VisualStudio.TestTools.UnitTesting.Assert.DoesNotMatchRegex(System.Text.RegularExpressions.Regex? pattern, string? value, string! message = "") -> void
+static Microsoft.VisualStudio.TestTools.UnitTesting.Assert.DoesNotStartWith(string? substring, string? value, string! message = "") -> void
+static Microsoft.VisualStudio.TestTools.UnitTesting.Assert.DoesNotStartWith(string? substring, string? value, System.StringComparison comparisonType, string! message = "") -> void
+static Microsoft.VisualStudio.TestTools.UnitTesting.Assert.EndsWith(string? substring, string? value, string! message = "") -> void
+static Microsoft.VisualStudio.TestTools.UnitTesting.Assert.EndsWith(string? substring, string? value, System.StringComparison comparisonType, string! message = "") -> void
+static Microsoft.VisualStudio.TestTools.UnitTesting.Assert.IsGreaterThan<T>(T lowerBound, T value, string! message = "") -> void
+static Microsoft.VisualStudio.TestTools.UnitTesting.Assert.IsGreaterThanOrEqualTo<T>(T lowerBound, T value, string! message = "") -> void
+static Microsoft.VisualStudio.TestTools.UnitTesting.Assert.Instance.get -> Microsoft.VisualStudio.TestTools.UnitTesting.Assert!
+static Microsoft.VisualStudio.TestTools.UnitTesting.Assert.Contains<T>(System.Func<T, bool>! predicate, System.Collections.Generic.IEnumerable<T>! collection, string? message) -> void
+static Microsoft.VisualStudio.TestTools.UnitTesting.Assert.IsInRange<T>(T minValue, T maxValue, T value, string! message = "") -> void
+static Microsoft.VisualStudio.TestTools.UnitTesting.Assert.IsLessThan<T>(T upperBound, T value, string! message = "") -> void
+static Microsoft.VisualStudio.TestTools.UnitTesting.Assert.IsLessThanOrEqualTo<T>(T upperBound, T value, string! message = "") -> void
+static Microsoft.VisualStudio.TestTools.UnitTesting.Assert.IsNegative<T>(T value, string! message = "") -> void
+static Microsoft.VisualStudio.TestTools.UnitTesting.Assert.IsPositive<T>(T value, string! message = "") -> void
+static Microsoft.VisualStudio.TestTools.UnitTesting.Assert.MatchesRegex(string? pattern, string? value, string! message = "") -> void
+static Microsoft.VisualStudio.TestTools.UnitTesting.Assert.MatchesRegex(System.Text.RegularExpressions.Regex? pattern, string? value, string! message = "") -> void
+static Microsoft.VisualStudio.TestTools.UnitTesting.Assert.StartsWith(string? substring, string? value, string! message = "") -> void
+static Microsoft.VisualStudio.TestTools.UnitTesting.Assert.StartsWith(string? substring, string? value, System.StringComparison comparisonType, string! message = "") -> void
 static Microsoft.VisualStudio.TestTools.UnitTesting.Assert.Throws<TException>(System.Func<object?>! action, ref Microsoft.VisualStudio.TestTools.UnitTesting.Assert.AssertNonStrictThrowsInterpolatedStringHandler<TException!> message) -> TException!
+static Microsoft.VisualStudio.TestTools.UnitTesting.CollectionAssert.Instance.get -> Microsoft.VisualStudio.TestTools.UnitTesting.CollectionAssert!
+static Microsoft.VisualStudio.TestTools.UnitTesting.StringAssert.Instance.get -> Microsoft.VisualStudio.TestTools.UnitTesting.StringAssert!
+*REMOVED*static Microsoft.VisualStudio.TestTools.UnitTesting.Assert.Contains<T>(System.Collections.Generic.IEnumerable<T>! collection, System.Func<T, bool>! predicate, string? message) -> void
+static Microsoft.VisualStudio.TestTools.UnitTesting.Assert.ReferenceEquals(object? objA, object? objB) -> bool
+static Microsoft.VisualStudio.TestTools.UnitTesting.CollectionAssert.Equals(object? objA, object? objB) -> bool
+static Microsoft.VisualStudio.TestTools.UnitTesting.CollectionAssert.ReferenceEquals(object? objA, object? objB) -> bool
+static Microsoft.VisualStudio.TestTools.UnitTesting.StringAssert.Equals(object? objA, object? objB) -> bool
+static Microsoft.VisualStudio.TestTools.UnitTesting.StringAssert.ReferenceEquals(object? objA, object? objB) -> bool
---FILE---
@@ -276,6 +276,24 @@ internal static string DoesNotContainFail {
             }
         }
         
+        /// <summary>
+        ///   Looks up a localized string similar to String &apos;{0}&apos; ends with string &apos;{1}&apos;. {2}.
+        /// </summary>
+        internal static string DoesNotEndWithFail {
+            get {
+                return ResourceManager.GetString("DoesNotEndWithFail", resourceCulture);
+            }
+        }
+        
+        /// <summary>
+        ///   Looks up a localized string similar to String &apos;{0}&apos; starts with string &apos;{1}&apos;. {2}.
+        /// </summary>
+        internal static string DoesNotStartWithFail {
+            get {
+                return ResourceManager.GetString("DoesNotStartWithFail", resourceCulture);
+            }
+        }
+        
         /// <summary>
         ///   Looks up a localized string similar to Assert.Equals should not be used for Assertions. Please use Assert.AreEqual &amp; overloads instead..
         /// </summary>
@@ -285,6 +303,51 @@ internal static string DoNotUseAssertEquals {
             }
         }
         
+        /// <summary>
+        ///   Looks up a localized string similar to Assert.ReferenceEquals should not be used for Assertions. Please use Assert.AreSame &amp; overloads instead..
+        /// </summary>
+        internal static string DoNotUseAssertReferenceEquals {
+            get {
+                return ResourceManager.GetString("DoNotUseAssertReferenceEquals", resourceCulture);
+            }
+        }
+        
+        /// <summary>
+        ///   Looks up a localized string similar to CollectionAssert.Equals should not be used for Assertions. Please use CollectionAssert.AreEqual &amp; overloads instead..
+        /// </summary>
+        internal static string DoNotUseCollectionAssertEquals {
+            get {
+                return ResourceManager.GetString("DoNotUseCollectionAssertEquals", resourceCulture);
+            }
+        }
+        
+        /// <summary>
+        ///   Looks up a localized string similar to CollectionAssert.ReferenceEquals should not be used for Assertions. Please use CollectionAssert methods or Assert.AreSame &amp; overloads instead..
+        /// </summary>
+        internal static string DoNotUseCollectionAssertReferenceEquals {
+            get {
+                return ResourceManager.GetString("DoNotUseCollectionAssertReferenceEquals", resourceCulture);
+            }
+        }
+        
+        /// <summary>
+        ///   Looks up a localized string similar to StringAssert.Equals should not be used for Assertions. Please use StringAssert methods or Assert.AreEqual &amp; overloads instead..
+        /// </summary>
+        internal static string DoNotUseStringAssertEquals {
+            get {
+                return ResourceManager.GetString("DoNotUseStringAssertEquals", resourceCulture);
+            }
+        }
+        
+        /// <summary>
+        ///   Looks up a localized string similar to StringAssert.ReferenceEquals should not be used for Assertions. Please use StringAssert methods or Assert.AreSame &amp; overloads instead..
+        /// </summary>
+        internal static string DoNotUseStringAssertReferenceEquals {
+            get {
+                return ResourceManager.GetString("DoNotUseStringAssertReferenceEquals", resourceCulture);
+            }
+        }
+        
         /// <summary>
         ///   Looks up a localized string similar to Method {0} must match the expected signature: public static {1} {0}({2})..
         /// </summary>
@@ -378,7 +441,7 @@ internal static string ElementTypesAtIndexDontMatch {
         }
         
         /// <summary>
-        ///   Looks up a localized string similar to String &apos;{0}&apos; does not end with string &apos;{1}&apos;. {2}..
+        ///   Looks up a localized string similar to String &apos;{0}&apos; does not end with string &apos;{1}&apos;. {2}.
         /// </summary>
         internal static string EndsWithFail {
             get {
@@ -395,6 +458,60 @@ internal static string HasCountFailMsg {
             }
         }
         
+        /// <summary>
+        ///   Looks up a localized string similar to Expected exactly one item to match the predicate. Actual: {1}. {0}.
+        /// </summary>
+        internal static string ContainsSingleMatchFailMsg {
+            get {
+                return ResourceManager.GetString("ContainsSingleMatchFailMsg", resourceCulture);
+            }
+        }
+        
+        /// <summary>
+        ///   Looks up a localized string similar to Expected collection to contain exactly one element. Actual: {1}. {0}.
+        /// </summary>
+        internal static string ContainsSingleFailMsg {
+            get {
+                return ResourceManager.GetString("ContainsSingleFailMsg", resourceCulture);
+            }
+        }
+        
+        /// <summary>
+        ///   Looks up a localized string similar to Expected collection to contain '{1}'. {0}.
+        /// </summary>
+        internal static string ContainsItemFailMsg {
+            get {
+                return ResourceManager.GetString("ContainsItemFailMsg", resourceCulture);
+            }
+        }
+        
+        /// <summary>
+        ///   Looks up a localized string similar to Expected at least one item to match the predicate. {0}.
+        /// </summary>
+        internal static string ContainsPredicateFailMsg {
+            get {
+                return ResourceManager.GetString("ContainsPredicateFailMsg", resourceCulture);
+            }
+        }
+        
+        /// <summary>
+        ///   Looks up a localized string similar to Expected collection to not contain '{1}'. {0}.
+        /// </summary>
+        internal static string DoesNotContainItemFailMsg {
+            get {
+                return ResourceManager.GetString("DoesNotContainItemFailMsg", resourceCulture);
+            }
+        }
+        
+        /// <summary>
+        ///   Looks up a localized string similar to Expected no items to match the predicate. {0}.
+        /// </summary>
+        internal static string DoesNotContainPredicateFailMsg {
+            get {
+                return ResourceManager.GetString("DoesNotContainPredicateFailMsg", resourceCulture);
+            }
+        }
+        
         /// <summary>
         ///   Looks up a localized string similar to Invalid GitHub ticket URL.
         /// </summary>
@@ -413,6 +530,24 @@ internal static string InvalidPropertyType {
             }
         }
         
+        /// <summary>
+        ///   Looks up a localized string similar to Actual value &lt;{2}&gt; is not greater than expected value &lt;{1}&gt;. {0}.
+        /// </summary>
+        internal static string IsGreaterThanFailMsg {
+            get {
+                return ResourceManager.GetString("IsGreaterThanFailMsg", resourceCulture);
+            }
+        }
+        
+        /// <summary>
+        ///   Looks up a localized string similar to Actual value &lt;{2}&gt; is not greater than or equal to expected value &lt;{1}&gt;. {0}.
+        /// </summary>
+        internal static string IsGreaterThanOrEqualToFailMsg {
+            get {
+                return ResourceManager.GetString("IsGreaterThanOrEqualToFailMsg", resourceCulture);
+            }
+        }
+        
         /// <summary>
         ///   Looks up a localized string similar to Value &apos;{0}&apos; is not within the expected range [{1}, {2}]. {3}.
         /// </summary>
@@ -432,14 +567,41 @@ internal static string IsInstanceOfFailMsg {
         }
         
         /// <summary>
-        ///   Looks up a localized string similar to String &apos;{0}&apos; does not match pattern &apos;{1}&apos;. {2}..
+        ///   Looks up a localized string similar to Actual value &lt;{2}&gt; is not less than expected value &lt;{1}&gt;. {0}.
+        /// </summary>
+        internal static string IsLessThanFailMsg {
+            get {
+                return ResourceManager.GetString("IsLessThanFailMsg", resourceCulture);
+            }
+        }
+        
+        /// <summary>
+        ///   Looks up a localized string similar to Actual value &lt;{2}&gt; is not less than or equal to expected value &lt;{1}&gt;. {0}.
+        /// </summary>
+        internal static string IsLessThanOrEqualToFailMsg {
+            get {
+                return ResourceManager.GetString("IsLessThanOrEqualToFailMsg", resourceCulture);
+            }
+        }
+        
+        /// <summary>
+        ///   Looks up a localized string similar to String &apos;{0}&apos; does not match pattern &apos;{1}&apos;. {2}.
         /// </summary>
         internal static string IsMatchFail {
             get {
                 return ResourceManager.GetString("IsMatchFail", resourceCulture);
             }
         }
         
+        /// <summary>
+        ///   Looks up a localized string similar to Expected value &lt;{1}&gt; to be negative. {0}.
+        /// </summary>
+        internal static string IsNegativeFailMsg {
+            get {
+                return ResourceManager.GetString("IsNegativeFailMsg", resourceCulture);
+            }
+        }
+        
         /// <summary>
         ///   Looks up a localized string similar to Expected collection to contain any item but it is empty. {0}.
         /// </summary>
@@ -459,14 +621,23 @@ internal static string IsNotInstanceOfFailMsg {
         }
         
         /// <summary>
-        ///   Looks up a localized string similar to String &apos;{0}&apos; matches pattern &apos;{1}&apos;. {2}..
+        ///   Looks up a localized string similar to String &apos;{0}&apos; matches pattern &apos;{1}&apos;. {2}.
         /// </summary>
         internal static string IsNotMatchFail {
             get {
                 return ResourceManager.GetString("IsNotMatchFail", resourceCulture);
             }
         }
         
+        /// <summary>
+        ///   Looks up a localized string similar to Expected value &lt;{1}&gt; to be positive. {0}.
+        /// </summary>
+        internal static string IsPositiveFailMsg {
+            get {
+                return ResourceManager.GetString("IsPositiveFailMsg", resourceCulture);
+            }
+        }
+        
         /// <summary>
         ///   Looks up a localized string similar to Expected exception type:&lt;{1}&gt; but no exception was thrown. {0}.
         /// </summary>
@@ -521,7 +692,7 @@ internal static string PrivateAccessorMemberNotFound {
         }
         
         /// <summary>
-        ///   Looks up a localized string similar to String &apos;{0}&apos; does not start with string &apos;{1}&apos;. {2}..
+        ///   Looks up a localized string similar to String &apos;{0}&apos; does not start with string &apos;{1}&apos;. {2}.
         /// </summary>
         internal static string StartsWithFail {
             get {
---FILE---
@@ -180,7 +180,7 @@ Actual: {2}</value>
     <value>Element at index {1} is not of expected type. Expected type:&lt;{2}&gt;. Actual type:&lt;{3}&gt;.{0}</value>
   </data>
   <data name="EndsWithFail" xml:space="preserve">
-    <value>String '{0}' does not end with string '{1}'. {2}.</value>
+    <value>String '{0}' does not end with string '{1}'. {2}</value>
   </data>
   <data name="AssertionFailed" xml:space="preserve">
     <value>{0} failed. {1}</value>
@@ -189,16 +189,13 @@ Actual: {2}</value>
     <value>{0} Expected type:&lt;{1}&gt;. Actual type:&lt;{2}&gt;.</value>
   </data>
   <data name="IsMatchFail" xml:space="preserve">
-    <value>String '{0}' does not match pattern '{1}'. {2}.</value>
+    <value>String '{0}' does not match pattern '{1}'. {2}</value>
   </data>
   <data name="IsNotInstanceOfFailMsg" xml:space="preserve">
     <value>Wrong Type:&lt;{1}&gt;. Actual type:&lt;{2}&gt;. {0}</value>
   </data>
   <data name="IsNotMatchFail" xml:space="preserve">
-    <value>String '{0}' matches pattern '{1}'. {2}.</value>
-  </data>
-  <data name="DoNotUseAssertEquals" xml:space="preserve">
-    <value>Assert.Equals should not be used for Assertions. Please use Assert.AreEqual &amp; overloads instead.</value>
+    <value>String '{0}' matches pattern '{1}'. {2}</value>
   </data>
   <data name="PrivateAccessorMemberNotFound" xml:space="preserve">
     <value>
@@ -221,7 +218,7 @@ Actual: {2}</value>
     <value>Different number of elements.</value>
   </data>
   <data name="StartsWithFail" xml:space="preserve">
-    <value>String '{0}' does not start with string '{1}'. {2}.</value>
+    <value>String '{0}' does not start with string '{1}'. {2}</value>
   </data>
   <data name="InvalidPropertyType" xml:space="preserve">
     <value>The property {0} has type {1}; expected type {2}.</value>
@@ -296,6 +293,24 @@ Actual: {2}</value>
   <data name="HasCountFailMsg" xml:space="preserve">
     <value>Expected collection of size {1}. Actual: {2}. {0}</value>
   </data>
+  <data name="ContainsSingleMatchFailMsg" xml:space="preserve">
+    <value>Expected exactly one item to match the predicate but found {1} item(s). {0}</value>
+  </data>
+  <data name="ContainsSingleFailMsg" xml:space="preserve">
+    <value>Expected collection to contain exactly one element but found {1} element(s). {0}</value>
+  </data>
+  <data name="ContainsItemFailMsg" xml:space="preserve">
+    <value>Expected collection to contain the specified item. {0}</value>
+  </data>
+  <data name="ContainsPredicateFailMsg" xml:space="preserve">
+    <value>Expected at least one item to match the predicate. {0}</value>
+  </data>
+  <data name="DoesNotContainItemFailMsg" xml:space="preserve">
+    <value>Expected collection to not contain the specified item. {0}</value>
+  </data>
+  <data name="DoesNotContainPredicateFailMsg" xml:space="preserve">
+    <value>Expected no items to match the predicate. {0}</value>
+  </data>
   <data name="IsNotEmptyFailMsg" xml:space="preserve">
     <value>Expected collection to contain any item but it is empty. {0}</value>
   </data>
@@ -305,4 +320,46 @@ Actual: {2}</value>
   <data name="DoesNotContainFail" xml:space="preserve">
     <value>String '{0}' does contain string '{1}'. {2}.</value>
   </data>
-</root>
\ No newline at end of file
+  <data name="IsGreaterThanFailMsg" xml:space="preserve">
+    <value>Actual value &lt;{2}&gt; is not greater than expected value &lt;{1}&gt;. {0}</value>
+  </data>
+  <data name="IsGreaterThanOrEqualToFailMsg" xml:space="preserve">
+    <value>Actual value &lt;{2}&gt; is not greater than or equal to expected value &lt;{1}&gt;. {0}</value>
+  </data>
+  <data name="IsLessThanFailMsg" xml:space="preserve">
+    <value>Actual value &lt;{2}&gt; is not less than expected value &lt;{1}&gt;. {0}</value>
+  </data>
+  <data name="IsLessThanOrEqualToFailMsg" xml:space="preserve">
+    <value>Actual value &lt;{2}&gt; is not less than or equal to expected value &lt;{1}&gt;. {0}</value>
+  </data>
+  <data name="IsPositiveFailMsg" xml:space="preserve">
+    <value>Expected value &lt;{1}&gt; to be positive. {0}</value>
+  </data>
+  <data name="IsNegativeFailMsg" xml:space="preserve">
+    <value>Expected value &lt;{1}&gt; to be negative. {0}</value>
+  </data>
+  <data name="DoesNotEndWithFail" xml:space="preserve">
+    <value>String '{0}' ends with string '{1}'. {2}</value>
+  </data>
+  <data name="DoesNotStartWithFail" xml:space="preserve">
+    <value>String '{0}' starts with string '{1}'. {2}</value>
+  </data>
+  <data name="DoNotUseAssertEquals" xml:space="preserve">
+    <value>Assert.Equals should not be used for Assertions. Please use Assert.AreEqual &amp; overloads instead.</value>
+  </data>
+  <data name="DoNotUseAssertReferenceEquals" xml:space="preserve">
+    <value>Assert.ReferenceEquals should not be used for Assertions. Please use Assert.AreSame &amp; overloads instead.</value>
+  </data>
+  <data name="DoNotUseStringAssertEquals" xml:space="preserve">
+    <value>StringAssert.Equals should not be used for Assertions. Please use StringAssert methods or Assert.AreEqual &amp; overloads instead.</value>
+  </data>
+  <data name="DoNotUseStringAssertReferenceEquals" xml:space="preserve">
+    <value>StringAssert.ReferenceEquals should not be used for Assertions. Please use StringAssert methods or Assert.AreSame &amp; overloads instead.</value>
+  </data>
+  <data name="DoNotUseCollectionAssertEquals" xml:space="preserve">
+    <value>CollectionAssert.Equals should not be used for Assertions. Please use CollectionAssert.AreEqual &amp; overloads instead.</value>
+  </data>
+  <data name="DoNotUseCollectionAssertReferenceEquals" xml:space="preserve">
+    <value>CollectionAssert.ReferenceEquals should not be used for Assertions. Please use CollectionAssert methods or Assert.AreSame &amp; overloads instead.</value>
+  </data>
+</root>
---FILE---
@@ -82,11 +82,51 @@
         <target state="translated">Řetězec '{0}' neobsahuje řetězec '{1}'. {2}.</target>
         <note></note>
       </trans-unit>
+      <trans-unit id="ContainsItemFailMsg">
+        <source>Expected collection to contain the specified item. {0}</source>
+        <target state="translated">Očekávala se kolekce, která bude obsahovat zadanou položku. {0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="ContainsPredicateFailMsg">
+        <source>Expected at least one item to match the predicate. {0}</source>
+        <target state="translated">Očekávala se alespoň jedna položka odpovídající predikátu. {0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="ContainsSingleFailMsg">
+        <source>Expected collection to contain exactly one element but found {1} element(s). {0}</source>
+        <target state="translated">Očekávalo se, že kolekce bude obsahovat přesně jeden prvek, ale našlo se tolik elementů: {1}. {0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="ContainsSingleMatchFailMsg">
+        <source>Expected exactly one item to match the predicate but found {1} item(s). {0}</source>
+        <target state="translated">Očekávala se přesně jedna položka odpovídající predikátu, ale našlo se tolik položek: {1}. {0}</target>
+        <note />
+      </trans-unit>
       <trans-unit id="DoesNotContainFail">
         <source>String '{0}' does contain string '{1}'. {2}.</source>
         <target state="translated">Řetězec {0} obsahuje řetězec {1}. {2}.</target>
         <note />
       </trans-unit>
+      <trans-unit id="DoesNotContainItemFailMsg">
+        <source>Expected collection to not contain the specified item. {0}</source>
+        <target state="translated">Očekávalo se, že kolekce nebude obsahovat zadanou položku. {0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="DoesNotContainPredicateFailMsg">
+        <source>Expected no items to match the predicate. {0}</source>
+        <target state="translated">Očekávaly se žádné položky, které by odpovídaly predikátu. {0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="DoesNotEndWithFail">
+        <source>String '{0}' ends with string '{1}'. {2}</source>
+        <target state="translated">Řetězec „{0}“ končí řetězcem „{1}“. {2}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="DoesNotStartWithFail">
+        <source>String '{0}' starts with string '{1}'. {2}</source>
+        <target state="translated">Řetězec „{0}“ začíná řetězcem „{1}“. {2}</target>
+        <note />
+      </trans-unit>
       <trans-unit id="DynamicDataInvalidMethodLayout">
         <source>Dynamic data method '{0}' should be static, parameterless and non-generic.</source>
         <target state="translated">Metoda dynamických dat {0} by měla být statická, bez parametrů a negenerická.</target>
@@ -122,9 +162,9 @@ Skutečnost: {2}</target>
         <note></note>
       </trans-unit>
       <trans-unit id="EndsWithFail">
-        <source>String '{0}' does not end with string '{1}'. {2}.</source>
-        <target state="translated">Řetězec '{0}' nekončí řetězcem '{1}'. {2}.</target>
-        <note></note>
+        <source>String '{0}' does not end with string '{1}'. {2}</source>
+        <target state="translated">Řetězec „{0}“ nekončí řetězcem „{1}“. {2}</target>
+        <note />
       </trans-unit>
       <trans-unit id="AssertionFailed">
         <source>{0} failed. {1}</source>
@@ -143,7 +183,7 @@ Skutečnost: {2}</target>
       </trans-unit>
       <trans-unit id="IsInRangeFail">
         <source>Value '{0}' is not within the expected range [{1}, {2}]. {3}</source>
-        <target state="new">Value '{0}' is not within the expected range [{1}, {2}]. {3}</target>
+        <target state="translated">Hodnota {0} není v očekávaném rozsahu [{1}, {2}]. {3}</target>
         <note />
       </trans-unit>
       <trans-unit id="IsInstanceOfFailMsg">
@@ -152,9 +192,9 @@ Skutečnost: {2}</target>
         <note></note>
       </trans-unit>
       <trans-unit id="IsMatchFail">
-        <source>String '{0}' does not match pattern '{1}'. {2}.</source>
-        <target state="translated">Řetězec '{0}' neodpovídá vzoru '{1}'. {2}.</target>
-        <note></note>
+        <source>String '{0}' does not match pattern '{1}'. {2}</source>
+        <target state="translated">Řetězec „{0}“ neodpovídá vzoru „{1}“. {2}</target>
+        <note />
       </trans-unit>
       <trans-unit id="IsNotEmptyFailMsg">
         <source>Expected collection to contain any item but it is empty. {0}</source>
@@ -167,14 +207,9 @@ Skutečnost: {2}</target>
         <note></note>
       </trans-unit>
       <trans-unit id="IsNotMatchFail">
-        <source>String '{0}' matches pattern '{1}'. {2}.</source>
-        <target state="translated">Řetězec '{0}' odpovídá vzoru '{1}'. {2}.</target>
-        <note></note>
-      </trans-unit>
-      <trans-unit id="DoNotUseAssertEquals">
-        <source>Assert.Equals should not be used for Assertions. Please use Assert.AreEqual &amp; overloads instead.</source>
-        <target state="translated">Assert.Equals by neměla být pro kontrolní výrazy používána. Použijte prosím místo toho Assert.AreEqual a její přetížení.</target>
-        <note></note>
+        <source>String '{0}' matches pattern '{1}'. {2}</source>
+        <target state="translated">Řetězec „{0}“ odpovídá vzoru „{1}“. {2}</target>
+        <note />
       </trans-unit>
       <trans-unit id="PrivateAccessorMemberNotFound">
         <source>
@@ -187,7 +222,7 @@ Skutečnost: {2}</target>
  nebo může být člen soukromý a definovaný v základní třídě. Pokud je tvrzení pravdivé, bude zapotřebí předat typ
       , který definuje člena do konstruktoru PrivateObject.
     </target>
-        <note></note>
+        <note />
       </trans-unit>
       <trans-unit id="PrivateAccessorConstructorNotFound">
         <source>
@@ -200,7 +235,7 @@ Skutečnost: {2}</target>
  nebo může být člen soukromý a definovaný v základní třídě. Pokud je tvrzení pravdivé, bude zapotřebí předat typ
       , který definuje člena do konstruktoru PrivateObject.
     </target>
-        <note></note>
+        <note />
       </trans-unit>
       <trans-unit id="NullParameterToAssert">
         <source>The parameter '{0}' is invalid. The value cannot be null. {1}.</source>
@@ -213,9 +248,9 @@ Skutečnost: {2}</target>
         <note></note>
       </trans-unit>
       <trans-unit id="StartsWithFail">
-        <source>String '{0}' does not start with string '{1}'. {2}.</source>
-        <target state="translated">Řetězec '{0}' nezačíná řetězcem '{1}'. {2}.</target>
-        <note></note>
+        <source>String '{0}' does not start with string '{1}'. {2}</source>
+        <target state="translated">Řetězec „{0}“ nezačíná řetězcem „{1}“. {2}</target>
+        <note />
       </trans-unit>
       <trans-unit id="InvalidPropertyType">
         <source>The property {0} has type {1}; expected type {2}.</source>
@@ -315,6 +350,66 @@ Skutečnost: {2}</target>
       - {1} fully qualified class name like "Microsoft.UI.Xaml.Application"
     </note>
       </trans-unit>
+      <trans-unit id="IsGreaterThanFailMsg">
+        <source>Actual value &lt;{2}&gt; is not greater than expected value &lt;{1}&gt;. {0}</source>
+        <target state="translated">Skutečná hodnota &lt;{2}&gt; není větší než očekávaná hodnota &lt;{1}&gt;. {0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="IsGreaterThanOrEqualToFailMsg">
+        <source>Actual value &lt;{2}&gt; is not greater than or equal to expected value &lt;{1}&gt;. {0}</source>
+        <target state="translated">Skutečná hodnota &lt;{2}&gt; není větší nebo rovna očekávané hodnotě &lt;{1}&gt;. {0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="IsLessThanFailMsg">
+        <source>Actual value &lt;{2}&gt; is not less than expected value &lt;{1}&gt;. {0}</source>
+        <target state="translated">Skutečná hodnota &lt;{2}&gt; není menší než očekávaná hodnota &lt;{1}&gt;. {0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="IsLessThanOrEqualToFailMsg">
+        <source>Actual value &lt;{2}&gt; is not less than or equal to expected value &lt;{1}&gt;. {0}</source>
+        <target state="translated">Skutečná hodnota &lt;{2}&gt; není menší nebo rovna očekávané hodnotě &lt;{1}&gt;. {0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="IsPositiveFailMsg">
+        <source>Expected value &lt;{1}&gt; to be positive. {0}</source>
+        <target state="translated">Očekávaná hodnota &lt;{1}&gt; má být kladná. {0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="IsNegativeFailMsg">
+        <source>Expected value &lt;{1}&gt; to be negative. {0}</source>
+        <target state="translated">Očekávaná hodnota &lt;{1}&gt; má být záporná. {0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseAssertEquals">
+        <source>Assert.Equals should not be used for Assertions. Please use Assert.AreEqual &amp; overloads instead.</source>
+        <target state="translated">Assert.Equals by neměla být pro kontrolní výrazy používána. Použijte prosím místo toho Assert.AreEqual a její přetížení.</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseAssertReferenceEquals">
+        <source>Assert.ReferenceEquals should not be used for Assertions. Please use Assert.AreSame &amp; overloads instead.</source>
+        <target state="translated">Assert.ReferenceEquals se nemá používat pro kontrolní výrazy. Použijte prosím místo toho Assert.AreEqual &amp; overloads.</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseStringAssertEquals">
+        <source>StringAssert.Equals should not be used for Assertions. Please use StringAssert methods or Assert.AreEqual &amp; overloads instead.</source>
+        <target state="translated">StringAssert.Equals se nemá používat pro kontrolní výrazy. Místo toho použijte metody StringAssert nebo Assert.AreEqual &amp; overloads.</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseStringAssertReferenceEquals">
+        <source>StringAssert.ReferenceEquals should not be used for Assertions. Please use StringAssert methods or Assert.AreSame &amp; overloads instead.</source>
+        <target state="translated">StringAssert.ReferenceEquals se nemá používat pro kontrolní výrazy. Místo toho použijte metody StringAssert nebo Assert.AreSame &amp; overloads.</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseCollectionAssertEquals">
+        <source>CollectionAssert.Equals should not be used for Assertions. Please use CollectionAssert.AreEqual &amp; overloads instead.</source>
+        <target state="translated">CollectionAssert.Equals se nemá používat pro kontrolní výrazy. Místo toho použijte CollectionAssert.AreEqual &amp; overloads.</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseCollectionAssertReferenceEquals">
+        <source>CollectionAssert.ReferenceEquals should not be used for Assertions. Please use CollectionAssert methods or Assert.AreSame &amp; overloads instead.</source>
+        <target state="translated">CollectionAssert.ReferenceEquals se nemá používat pro kontrolní výrazy. Místo toho použijte metody CollectionAssert nebo Assert.AreSame &amp; overloads.</target>
+        <note></note>
+      </trans-unit>
     </body>
   </file>
 </xliff>
\ No newline at end of file
---FILE---
@@ -82,11 +82,51 @@
         <target state="translated">Die Zeichenfolge "{0}" enthält nicht die Zeichenfolge "{1}". {2}.</target>
         <note></note>
       </trans-unit>
+      <trans-unit id="ContainsItemFailMsg">
+        <source>Expected collection to contain the specified item. {0}</source>
+        <target state="translated">Es wurde erwartet, dass die Sammlung das angegebene Element enthält. {0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="ContainsPredicateFailMsg">
+        <source>Expected at least one item to match the predicate. {0}</source>
+        <target state="translated">Es wurde erwartet, dass mindestens ein Element mit dem Prädikat übereinstimmt. {0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="ContainsSingleFailMsg">
+        <source>Expected collection to contain exactly one element but found {1} element(s). {0}</source>
+        <target state="translated">Es wurde erwartet, dass die Sammlung genau ein Element enthält, es wurden jedoch {1} gefunden. {0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="ContainsSingleMatchFailMsg">
+        <source>Expected exactly one item to match the predicate but found {1} item(s). {0}</source>
+        <target state="translated">Es wurde erwartet, dass genau ein Element mit dem Prädikat übereinstimmt, es wurden jedoch {1} Element(e) gefunden. {0}</target>
+        <note />
+      </trans-unit>
       <trans-unit id="DoesNotContainFail">
         <source>String '{0}' does contain string '{1}'. {2}.</source>
         <target state="translated">Die Zeichenfolge „{0}“ enthält die Zeichenfolge „{1}“. {2}.</target>
         <note />
       </trans-unit>
+      <trans-unit id="DoesNotContainItemFailMsg">
+        <source>Expected collection to not contain the specified item. {0}</source>
+        <target state="translated">Es wurde erwartet, dass die Sammlung das angegebene Element nicht enthält. {0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="DoesNotContainPredicateFailMsg">
+        <source>Expected no items to match the predicate. {0}</source>
+        <target state="translated">Es wurden erwartet, dass keine Elemente mit dem Prädikat übereinstimmen. {0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="DoesNotEndWithFail">
+        <source>String '{0}' ends with string '{1}'. {2}</source>
+        <target state="translated">Die Zeichenfolge „{0}“ endet mit der Zeichenfolge „{1}“. {2}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="DoesNotStartWithFail">
+        <source>String '{0}' starts with string '{1}'. {2}</source>
+        <target state="translated">Die Zeichenfolge „{0}“ beginnt mit der Zeichenfolge „{1}“. {2}</target>
+        <note />
+      </trans-unit>
       <trans-unit id="DynamicDataInvalidMethodLayout">
         <source>Dynamic data method '{0}' should be static, parameterless and non-generic.</source>
         <target state="translated">Die dynamische Datenmethode "{0}" muss statisch, parameterlos sein und nichtgenerisch sein.</target>
@@ -122,9 +162,9 @@ Tatsächlich: {2}</target>
         <note></note>
       </trans-unit>
       <trans-unit id="EndsWithFail">
-        <source>String '{0}' does not end with string '{1}'. {2}.</source>
-        <target state="translated">Die Zeichenfolge "{0}" endet nicht auf die Zeichenfolge "{1}". {2}.</target>
-        <note></note>
+        <source>String '{0}' does not end with string '{1}'. {2}</source>
+        <target state="translated">Die Zeichenfolge „{0}“ endet nicht auf die Zeichenfolge „{1}“. {2}</target>
+        <note />
       </trans-unit>
       <trans-unit id="AssertionFailed">
         <source>{0} failed. {1}</source>
@@ -143,7 +183,7 @@ Tatsächlich: {2}</target>
       </trans-unit>
       <trans-unit id="IsInRangeFail">
         <source>Value '{0}' is not within the expected range [{1}, {2}]. {3}</source>
-        <target state="new">Value '{0}' is not within the expected range [{1}, {2}]. {3}</target>
+        <target state="translated">Der Wert „{0}“ liegt nicht im erwarteten Bereich [{1}, {2}]. {3}</target>
         <note />
       </trans-unit>
       <trans-unit id="IsInstanceOfFailMsg">
@@ -152,9 +192,9 @@ Tatsächlich: {2}</target>
         <note></note>
       </trans-unit>
       <trans-unit id="IsMatchFail">
-        <source>String '{0}' does not match pattern '{1}'. {2}.</source>
-        <target state="translated">Die Zeichenfolge "{0}" stimmt nicht mit dem Muster "{1}" überein. {2}.</target>
-        <note></note>
+        <source>String '{0}' does not match pattern '{1}'. {2}</source>
+        <target state="translated">Die Zeichenfolge „{0}“ stimmt nicht mit dem Muster „{1}“ überein. {2}</target>
+        <note />
       </trans-unit>
       <trans-unit id="IsNotEmptyFailMsg">
         <source>Expected collection to contain any item but it is empty. {0}</source>
@@ -167,14 +207,9 @@ Tatsächlich: {2}</target>
         <note></note>
       </trans-unit>
       <trans-unit id="IsNotMatchFail">
-        <source>String '{0}' matches pattern '{1}'. {2}.</source>
-        <target state="translated">Die Zeichenfolge "{0}" stimmt mit dem Muster "{1}" überein. {2}.</target>
-        <note></note>
-      </trans-unit>
-      <trans-unit id="DoNotUseAssertEquals">
-        <source>Assert.Equals should not be used for Assertions. Please use Assert.AreEqual &amp; overloads instead.</source>
-        <target state="translated">Assert.Equals sollte nicht für Assertions verwendet werden. Verwenden Sie stattdessen Assert.AreEqual und Überladungen.</target>
-        <note></note>
+        <source>String '{0}' matches pattern '{1}'. {2}</source>
+        <target state="translated">Die Zeichenfolge „{0}“ stimmt mit dem Muster „{1}“ überein. {2}</target>
+        <note />
       </trans-unit>
       <trans-unit id="PrivateAccessorMemberNotFound">
         <source>
@@ -187,7 +222,7 @@ Tatsächlich: {2}</target>
       oder der Member ist möglicherweise privat und für die Basisklasse definiert. Wenn letzteres zutrifft, müssen Sie den Typ,
       der den Member definiert, an den Konstruktor von PrivateObject übergeben.
     </target>
-        <note></note>
+        <note />
       </trans-unit>
       <trans-unit id="PrivateAccessorConstructorNotFound">
         <source>
@@ -200,7 +235,7 @@ Tatsächlich: {2}</target>
       oder der Member ist möglicherweise privat und für die Basisklasse definiert. Wenn letzteres zutrifft, müssen Sie den Typ,
       der den Member definiert, an den Konstruktor von PrivateObject übergeben.
     </target>
-        <note></note>
+        <note />
       </trans-unit>
       <trans-unit id="NullParameterToAssert">
         <source>The parameter '{0}' is invalid. The value cannot be null. {1}.</source>
@@ -213,9 +248,9 @@ Tatsächlich: {2}</target>
         <note></note>
       </trans-unit>
       <trans-unit id="StartsWithFail">
-        <source>String '{0}' does not start with string '{1}'. {2}.</source>
-        <target state="translated">Die Zeichenfolge "{0}" beginnt nicht mit der Zeichenfolge "{1}". {2}.</target>
-        <note></note>
+        <source>String '{0}' does not start with string '{1}'. {2}</source>
+        <target state="translated">Die Zeichenfolge „{0}“ beginnt nicht mit der Zeichenfolge „{1}“. {2}</target>
+        <note />
       </trans-unit>
       <trans-unit id="InvalidPropertyType">
         <source>The property {0} has type {1}; expected type {2}.</source>
@@ -315,6 +350,66 @@ Tatsächlich: {2}</target>
       - {1} fully qualified class name like "Microsoft.UI.Xaml.Application"
     </note>
       </trans-unit>
+      <trans-unit id="IsGreaterThanFailMsg">
+        <source>Actual value &lt;{2}&gt; is not greater than expected value &lt;{1}&gt;. {0}</source>
+        <target state="translated">Der tatsächliche Wert &lt;{2}&gt; ist nicht größer als der erwartete Wert &lt;{1}&gt;. {0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="IsGreaterThanOrEqualToFailMsg">
+        <source>Actual value &lt;{2}&gt; is not greater than or equal to expected value &lt;{1}&gt;. {0}</source>
+        <target state="translated">Der tatsächliche Wert &lt;{2}&gt; ist nicht größer oder gleich dem erwarteten Wert &lt;{1}&gt;. {0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="IsLessThanFailMsg">
+        <source>Actual value &lt;{2}&gt; is not less than expected value &lt;{1}&gt;. {0}</source>
+        <target state="translated">Der tatsächliche Wert &lt;{2}&gt; ist nicht kleiner als der erwartete Wert &lt;{1}&gt;. {0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="IsLessThanOrEqualToFailMsg">
+        <source>Actual value &lt;{2}&gt; is not less than or equal to expected value &lt;{1}&gt;. {0}</source>
+        <target state="translated">Der tatsächliche Wert &lt;{2}&gt; ist nicht kleiner oder gleich dem erwarteten Wert &lt;{1}&gt;. {0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="IsPositiveFailMsg">
+        <source>Expected value &lt;{1}&gt; to be positive. {0}</source>
+        <target state="translated">Es wurde erwartet, dass der Wert &lt;{1}&gt; positiv ist. {0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="IsNegativeFailMsg">
+        <source>Expected value &lt;{1}&gt; to be negative. {0}</source>
+        <target state="translated">Es wurde erwartet, dass der Wert &lt;{1}&gt; negativ ist. {0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseAssertEquals">
+        <source>Assert.Equals should not be used for Assertions. Please use Assert.AreEqual &amp; overloads instead.</source>
+        <target state="translated">Assert.Equals sollte nicht für Assertions verwendet werden. Verwenden Sie stattdessen Assert.AreEqual und Überladungen.</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseAssertReferenceEquals">
+        <source>Assert.ReferenceEquals should not be used for Assertions. Please use Assert.AreSame &amp; overloads instead.</source>
+        <target state="translated">Assert.ReferenceEquals sollte nicht für Assertions verwendet werden. Verwenden Sie stattdessen Assert.AreSame und Überladungen.</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseStringAssertEquals">
+        <source>StringAssert.Equals should not be used for Assertions. Please use StringAssert methods or Assert.AreEqual &amp; overloads instead.</source>
+        <target state="translated">StringAssert.Equals sollte nicht für Assertions verwendet werden. Verwenden Sie stattdessen StringAssert-Methoden oder Assert.AreEqual und Überladungen.</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseStringAssertReferenceEquals">
+        <source>StringAssert.ReferenceEquals should not be used for Assertions. Please use StringAssert methods or Assert.AreSame &amp; overloads instead.</source>
+        <target state="translated">StringAssert.ReferenceEquals darf nicht für Assertions verwendet werden. Verwenden Sie stattdessen StringAssert-Methoden oder Assert.AreSame und Überladungen.</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseCollectionAssertEquals">
+        <source>CollectionAssert.Equals should not be used for Assertions. Please use CollectionAssert.AreEqual &amp; overloads instead.</source>
+        <target state="translated">CollectionAssert.Equals sollte nicht für Assertions verwendet werden. Verwenden Sie stattdessen CollectionAssert.AreEqual und Überladungen.</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseCollectionAssertReferenceEquals">
+        <source>CollectionAssert.ReferenceEquals should not be used for Assertions. Please use CollectionAssert methods or Assert.AreSame &amp; overloads instead.</source>
+        <target state="translated">CollectionAssert.ReferenceEquals darf nicht für Assertions verwendet werden. Verwenden Sie stattdessen CollectionAssert-Methoden oder Assert.AreSame und Überladungen.</target>
+        <note></note>
+      </trans-unit>
     </body>
   </file>
 </xliff>
\ No newline at end of file
---FILE---
@@ -82,11 +82,51 @@
         <target state="translated">La cadena '{0}' no contiene la cadena '{1}'. {2}.</target>
         <note></note>
       </trans-unit>
+      <trans-unit id="ContainsItemFailMsg">
+        <source>Expected collection to contain the specified item. {0}</source>
+        <target state="translated">Se esperaba que la colección contuviera el elemento especificado. {0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="ContainsPredicateFailMsg">
+        <source>Expected at least one item to match the predicate. {0}</source>
+        <target state="translated">Se esperaba al menos un elemento para que coincida con el predicado. {0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="ContainsSingleFailMsg">
+        <source>Expected collection to contain exactly one element but found {1} element(s). {0}</source>
+        <target state="translated">Se esperaba que la colección contuviera exactamente un elemento, pero se encontraron {1} elementos. {0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="ContainsSingleMatchFailMsg">
+        <source>Expected exactly one item to match the predicate but found {1} item(s). {0}</source>
+        <target state="translated">Se esperaba exactamente un elemento para que coincida con el predicado, pero se encontraron {1} elementos. {0}</target>
+        <note />
+      </trans-unit>
       <trans-unit id="DoesNotContainFail">
         <source>String '{0}' does contain string '{1}'. {2}.</source>
         <target state="translated">La cadena '{0}' contiene la cadena '{1}'. {2}.</target>
         <note />
       </trans-unit>
+      <trans-unit id="DoesNotContainItemFailMsg">
+        <source>Expected collection to not contain the specified item. {0}</source>
+        <target state="translated">Se esperaba que la colección no contenga el elemento especificado. {0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="DoesNotContainPredicateFailMsg">
+        <source>Expected no items to match the predicate. {0}</source>
+        <target state="translated">No se esperaba que ningún elemento coincidía con el predicado. {0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="DoesNotEndWithFail">
+        <source>String '{0}' ends with string '{1}'. {2}</source>
+        <target state="translated">La cadena "{0}" termina con la cadena "{1}". {2}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="DoesNotStartWithFail">
+        <source>String '{0}' starts with string '{1}'. {2}</source>
+        <target state="translated">La cadena "{0}" comienza con la cadena "{1}". {2}</target>
+        <note />
+      </trans-unit>
       <trans-unit id="DynamicDataInvalidMethodLayout">
         <source>Dynamic data method '{0}' should be static, parameterless and non-generic.</source>
         <target state="translated">El método de datos dinámicos '{0}' debe ser estático, sin parámetros y no genérico.</target>
@@ -122,9 +162,9 @@ Real: {2}</target>
         <note></note>
       </trans-unit>
       <trans-unit id="EndsWithFail">
-        <source>String '{0}' does not end with string '{1}'. {2}.</source>
-        <target state="translated">La cadena '{0}' no termina con la cadena '{1}'. {2}.</target>
-        <note></note>
+        <source>String '{0}' does not end with string '{1}'. {2}</source>
+        <target state="translated">La cadena "{0}" no termina con la cadena "{1}". {2}</target>
+        <note />
       </trans-unit>
       <trans-unit id="AssertionFailed">
         <source>{0} failed. {1}</source>
@@ -143,7 +183,7 @@ Real: {2}</target>
       </trans-unit>
       <trans-unit id="IsInRangeFail">
         <source>Value '{0}' is not within the expected range [{1}, {2}]. {3}</source>
-        <target state="new">Value '{0}' is not within the expected range [{1}, {2}]. {3}</target>
+        <target state="translated">El valor "{0}" no está dentro del rango esperado [{1}, {2}]. {3}</target>
         <note />
       </trans-unit>
       <trans-unit id="IsInstanceOfFailMsg">
@@ -152,9 +192,9 @@ Real: {2}</target>
         <note></note>
       </trans-unit>
       <trans-unit id="IsMatchFail">
-        <source>String '{0}' does not match pattern '{1}'. {2}.</source>
-        <target state="translated">La cadena '{0}' no coincide con el patrón '{1}'. {2}.</target>
-        <note></note>
+        <source>String '{0}' does not match pattern '{1}'. {2}</source>
+        <target state="translated">La cadena "{0}" no coincide con el patrón "{1}". {2}</target>
+        <note />
       </trans-unit>
       <trans-unit id="IsNotEmptyFailMsg">
         <source>Expected collection to contain any item but it is empty. {0}</source>
@@ -167,14 +207,9 @@ Real: {2}</target>
         <note></note>
       </trans-unit>
       <trans-unit id="IsNotMatchFail">
-        <source>String '{0}' matches pattern '{1}'. {2}.</source>
-        <target state="translated">La cadena '{0}' coincide con el patrón '{1}'. {2}.</target>
-        <note></note>
-      </trans-unit>
-      <trans-unit id="DoNotUseAssertEquals">
-        <source>Assert.Equals should not be used for Assertions. Please use Assert.AreEqual &amp; overloads instead.</source>
-        <target state="translated">No se debe usar Assert.Equals para aserciones. Use Assert.AreEqual y Overloads en su lugar.</target>
-        <note></note>
+        <source>String '{0}' matches pattern '{1}'. {2}</source>
+        <target state="translated">La cadena "{0}" coincide con el patrón "{1}". {2}</target>
+        <note />
       </trans-unit>
       <trans-unit id="PrivateAccessorMemberNotFound">
         <source>
@@ -187,7 +222,7 @@ Real: {2}</target>
       o que el miembro sea privado y esté definido en una clase base. Si esto último es cierto, debe pasar el tipo
       que define el miembro al constructor de PrivateObject.
     </target>
-        <note></note>
+        <note />
       </trans-unit>
       <trans-unit id="PrivateAccessorConstructorNotFound">
         <source>
@@ -200,7 +235,7 @@ Real: {2}</target>
       o que el miembro sea privado y esté definido en una clase base. Si esto último es cierto, debe pasar el tipo
       que define el miembro al constructor de PrivateObject.
     </target>
-        <note></note>
+        <note />
       </trans-unit>
       <trans-unit id="NullParameterToAssert">
         <source>The parameter '{0}' is invalid. The value cannot be null. {1}.</source>
@@ -213,9 +248,9 @@ Real: {2}</target>
         <note></note>
       </trans-unit>
       <trans-unit id="StartsWithFail">
-        <source>String '{0}' does not start with string '{1}'. {2}.</source>
-        <target state="translated">La cadena '{0}' no empieza con la cadena '{1}'. {2}.</target>
-        <note></note>
+        <source>String '{0}' does not start with string '{1}'. {2}</source>
+        <target state="translated">La cadena "{0}" no empieza con la cadena "{1}". {2}</target>
+        <note />
       </trans-unit>
       <trans-unit id="InvalidPropertyType">
         <source>The property {0} has type {1}; expected type {2}.</source>
@@ -315,6 +350,66 @@ Real: {2}</target>
       - {1} fully qualified class name like "Microsoft.UI.Xaml.Application"
     </note>
       </trans-unit>
+      <trans-unit id="IsGreaterThanFailMsg">
+        <source>Actual value &lt;{2}&gt; is not greater than expected value &lt;{1}&gt;. {0}</source>
+        <target state="translated">El valor real &lt;{2}&gt; no es mayor que el valor esperado &lt;{1}&gt;. {0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="IsGreaterThanOrEqualToFailMsg">
+        <source>Actual value &lt;{2}&gt; is not greater than or equal to expected value &lt;{1}&gt;. {0}</source>
+        <target state="translated">El valor real &lt;{2}&gt; no es mayor o igual que el valor esperado &lt;{1}&gt;. {0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="IsLessThanFailMsg">
+        <source>Actual value &lt;{2}&gt; is not less than expected value &lt;{1}&gt;. {0}</source>
+        <target state="translated">El valor real &lt;{2}&gt; no es menor que el valor esperado &lt;{1}&gt;. {0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="IsLessThanOrEqualToFailMsg">
+        <source>Actual value &lt;{2}&gt; is not less than or equal to expected value &lt;{1}&gt;. {0}</source>
+        <target state="translated">El valor real &lt;{2}&gt; no es menor o igual que el valor esperado &lt;{1}&gt;. {0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="IsPositiveFailMsg">
+        <source>Expected value &lt;{1}&gt; to be positive. {0}</source>
+        <target state="translated">Se esperaba que el valor &lt;{1}&gt; ser positivo. {0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="IsNegativeFailMsg">
+        <source>Expected value &lt;{1}&gt; to be negative. {0}</source>
+        <target state="translated">Se esperaba que el valor &lt;{1}&gt; ser negativo. {0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseAssertEquals">
+        <source>Assert.Equals should not be used for Assertions. Please use Assert.AreEqual &amp; overloads instead.</source>
+        <target state="translated">No se debe usar Assert.Equals para aserciones. Use Assert.AreEqual y Overloads en su lugar.</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseAssertReferenceEquals">
+        <source>Assert.ReferenceEquals should not be used for Assertions. Please use Assert.AreSame &amp; overloads instead.</source>
+        <target state="translated">Assert.ReferenceEquals no se debe usar para las aserciones. Use Assert.AreSame &amp; sobrecargas en su lugar.</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseStringAssertEquals">
+        <source>StringAssert.Equals should not be used for Assertions. Please use StringAssert methods or Assert.AreEqual &amp; overloads instead.</source>
+        <target state="translated">StringAssert.Equals no se debe usar para las aserciones. Use los métodos StringAssert o las sobrecargas Assert.AreEqual &amp; en su lugar.</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseStringAssertReferenceEquals">
+        <source>StringAssert.ReferenceEquals should not be used for Assertions. Please use StringAssert methods or Assert.AreSame &amp; overloads instead.</source>
+        <target state="translated">StringAssert.ReferenceEquals no se debe usar para las aserciones. Use los métodos StringAssert o las sobrecargas Assert.AreSame &amp; en su lugar.</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseCollectionAssertEquals">
+        <source>CollectionAssert.Equals should not be used for Assertions. Please use CollectionAssert.AreEqual &amp; overloads instead.</source>
+        <target state="translated">CollectionAssert.Equals no se debe usar para las aserciones. Use CollectionAssert.AreEqual y sobrecargas en su lugar.</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseCollectionAssertReferenceEquals">
+        <source>CollectionAssert.ReferenceEquals should not be used for Assertions. Please use CollectionAssert methods or Assert.AreSame &amp; overloads instead.</source>
+        <target state="translated">CollectionAssert.ReferenceEquals no se debe usar para las aserciones. Use los métodos CollectionAssert o las sobrecargas Assert.AreSame &amp; en su lugar.</target>
+        <note></note>
+      </trans-unit>
     </body>
   </file>
 </xliff>
\ No newline at end of file
---FILE---
@@ -82,11 +82,51 @@
         <target state="translated">La chaîne '{0}' ne contient pas la chaîne '{1}'. {2}.</target>
         <note></note>
       </trans-unit>
+      <trans-unit id="ContainsItemFailMsg">
+        <source>Expected collection to contain the specified item. {0}</source>
+        <target state="translated">Collection attendue pour contenir l’élément spécifié. {0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="ContainsPredicateFailMsg">
+        <source>Expected at least one item to match the predicate. {0}</source>
+        <target state="translated">Au moins un élément doit correspondre au prédicat. {0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="ContainsSingleFailMsg">
+        <source>Expected collection to contain exactly one element but found {1} element(s). {0}</source>
+        <target state="translated">Collection attendue pour contenir exactement un élément mais {1} élément(s) trouvé(s). {0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="ContainsSingleMatchFailMsg">
+        <source>Expected exactly one item to match the predicate but found {1} item(s). {0}</source>
+        <target state="translated">Un seul élément était attendu pour correspondre au prédicat, mais {1} élément(s) trouvé(s). {0}</target>
+        <note />
+      </trans-unit>
       <trans-unit id="DoesNotContainFail">
         <source>String '{0}' does contain string '{1}'. {2}.</source>
         <target state="translated">La chaîne « {0} » contient la chaîne « {1} ». {2}.</target>
         <note />
       </trans-unit>
+      <trans-unit id="DoesNotContainItemFailMsg">
+        <source>Expected collection to not contain the specified item. {0}</source>
+        <target state="translated">Collection attendue pour ne pas contenir l’élément spécifié. {0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="DoesNotContainPredicateFailMsg">
+        <source>Expected no items to match the predicate. {0}</source>
+        <target state="translated">Aucun élément ne doit correspondre au prédicat. {0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="DoesNotEndWithFail">
+        <source>String '{0}' ends with string '{1}'. {2}</source>
+        <target state="translated">La chaîne '{0}' se termine par la chaîne '{1}'. {2}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="DoesNotStartWithFail">
+        <source>String '{0}' starts with string '{1}'. {2}</source>
+        <target state="translated">La chaîne '{0}' commence par la chaîne '{1}'. {2}</target>
+        <note />
+      </trans-unit>
       <trans-unit id="DynamicDataInvalidMethodLayout">
         <source>Dynamic data method '{0}' should be static, parameterless and non-generic.</source>
         <target state="translated">La méthode de données dynamiques « {0} » doit être statique, sans paramètre et non générique.</target>
@@ -122,9 +162,9 @@ Réel : {2}</target>
         <note></note>
       </trans-unit>
       <trans-unit id="EndsWithFail">
-        <source>String '{0}' does not end with string '{1}'. {2}.</source>
-        <target state="translated">La chaîne '{0}' ne se termine pas par la chaîne '{1}'. {2}.</target>
-        <note></note>
+        <source>String '{0}' does not end with string '{1}'. {2}</source>
+        <target state="translated">La chaîne '{0}' ne se termine pas par la chaîne '{1}'. {2}</target>
+        <note />
       </trans-unit>
       <trans-unit id="AssertionFailed">
         <source>{0} failed. {1}</source>
@@ -143,7 +183,7 @@ Réel : {2}</target>
       </trans-unit>
       <trans-unit id="IsInRangeFail">
         <source>Value '{0}' is not within the expected range [{1}, {2}]. {3}</source>
-        <target state="new">Value '{0}' is not within the expected range [{1}, {2}]. {3}</target>
+        <target state="translated">La valeur « {0} » n'est pas dans la plage attendue [{1}, {2}]. {3}</target>
         <note />
       </trans-unit>
       <trans-unit id="IsInstanceOfFailMsg">
@@ -152,9 +192,9 @@ Réel : {2}</target>
         <note></note>
       </trans-unit>
       <trans-unit id="IsMatchFail">
-        <source>String '{0}' does not match pattern '{1}'. {2}.</source>
-        <target state="translated">La chaîne '{0}' ne correspond pas au modèle '{1}'. {2}.</target>
-        <note></note>
+        <source>String '{0}' does not match pattern '{1}'. {2}</source>
+        <target state="translated">La chaîne '{0}' ne correspond pas au modèle '{1}'. {2}</target>
+        <note />
       </trans-unit>
       <trans-unit id="IsNotEmptyFailMsg">
         <source>Expected collection to contain any item but it is empty. {0}</source>
@@ -167,14 +207,9 @@ Réel : {2}</target>
         <note></note>
       </trans-unit>
       <trans-unit id="IsNotMatchFail">
-        <source>String '{0}' matches pattern '{1}'. {2}.</source>
-        <target state="translated">La chaîne '{0}' correspond au modèle '{1}'. {2}.</target>
-        <note></note>
-      </trans-unit>
-      <trans-unit id="DoNotUseAssertEquals">
-        <source>Assert.Equals should not be used for Assertions. Please use Assert.AreEqual &amp; overloads instead.</source>
-        <target state="translated">Assert.Equals ne doit pas être utilisé pour les assertions. Utilisez Assert.AreEqual &amp; overloads à la place.</target>
-        <note></note>
+        <source>String '{0}' matches pattern '{1}'. {2}</source>
+        <target state="translated">La chaîne '{0}' correspond au modèle '{1}'. {2}</target>
+        <note />
       </trans-unit>
       <trans-unit id="PrivateAccessorMemberNotFound">
         <source>
@@ -187,7 +222,7 @@ Réel : {2}</target>
       ou le membre est peut-être private et défini sur une classe de base. Si le dernier cas est vrai, vous devez transmettre le type
       qui définit le membre dans le constructeur de PrivateObject.
     </target>
-        <note></note>
+        <note />
       </trans-unit>
       <trans-unit id="PrivateAccessorConstructorNotFound">
         <source>
@@ -200,7 +235,7 @@ Réel : {2}</target>
       ou le membre est peut-être private et défini sur une classe de base. Si le dernier cas est vrai, vous devez transmettre le type
       qui définit le membre dans le constructeur de PrivateObject.
     </target>
-        <note></note>
+        <note />
       </trans-unit>
       <trans-unit id="NullParameterToAssert">
         <source>The parameter '{0}' is invalid. The value cannot be null. {1}.</source>
@@ -213,9 +248,9 @@ Réel : {2}</target>
         <note></note>
       </trans-unit>
       <trans-unit id="StartsWithFail">
-        <source>String '{0}' does not start with string '{1}'. {2}.</source>
-        <target state="translated">La chaîne '{0}' ne commence pas par la chaîne '{1}'. {2}.</target>
-        <note></note>
+        <source>String '{0}' does not start with string '{1}'. {2}</source>
+        <target state="translated">La chaîne '{0}' ne commence pas par la chaîne '{1}'. {2}</target>
+        <note />
       </trans-unit>
       <trans-unit id="InvalidPropertyType">
         <source>The property {0} has type {1}; expected type {2}.</source>
@@ -315,6 +350,66 @@ Réel : {2}</target>
       - {1} fully qualified class name like "Microsoft.UI.Xaml.Application"
     </note>
       </trans-unit>
+      <trans-unit id="IsGreaterThanFailMsg">
+        <source>Actual value &lt;{2}&gt; is not greater than expected value &lt;{1}&gt;. {0}</source>
+        <target state="translated">La valeur réelle &lt;{2}&gt; n’est pas supérieure à la valeur attendue &lt;{1}&gt;. {0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="IsGreaterThanOrEqualToFailMsg">
+        <source>Actual value &lt;{2}&gt; is not greater than or equal to expected value &lt;{1}&gt;. {0}</source>
+        <target state="translated">La valeur réelle &lt;{2}&gt; n’est pas supérieure ou égale à la valeur attendue &lt;{1}&gt;. {0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="IsLessThanFailMsg">
+        <source>Actual value &lt;{2}&gt; is not less than expected value &lt;{1}&gt;. {0}</source>
+        <target state="translated">La valeur réelle &lt;{2}&gt; n’est pas inférieure à la valeur attendue &lt;{1}&gt;. {0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="IsLessThanOrEqualToFailMsg">
+        <source>Actual value &lt;{2}&gt; is not less than or equal to expected value &lt;{1}&gt;. {0}</source>
+        <target state="translated">La valeur réelle &lt;{2}&gt; n’est pas inférieure ou égale à la valeur attendue &lt;{1}&gt;. {0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="IsPositiveFailMsg">
+        <source>Expected value &lt;{1}&gt; to be positive. {0}</source>
+        <target state="translated">La valeur attendue &lt;{1}&gt; doit être positive. {0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="IsNegativeFailMsg">
+        <source>Expected value &lt;{1}&gt; to be negative. {0}</source>
+        <target state="translated">La valeur attendue &lt;{1}&gt; doit être négative. {0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseAssertEquals">
+        <source>Assert.Equals should not be used for Assertions. Please use Assert.AreEqual &amp; overloads instead.</source>
+        <target state="translated">Assert.Equals ne doit pas être utilisé pour les assertions. Utilisez Assert.AreEqual &amp; overloads à la place.</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseAssertReferenceEquals">
+        <source>Assert.ReferenceEquals should not be used for Assertions. Please use Assert.AreSame &amp; overloads instead.</source>
+        <target state="translated">Assert.ReferenceEquals ne doit pas être utilisé pour les assertions. Utilisez Assert.AreEqual &amp; overloads à la place.</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseStringAssertEquals">
+        <source>StringAssert.Equals should not be used for Assertions. Please use StringAssert methods or Assert.AreEqual &amp; overloads instead.</source>
+        <target state="translated">StringAssert.Equals ne doit pas être utilisé pour les assertions. Utilisez plutôt les méthodes StringAssert ou Assert.AreEqual &amp; overloads.</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseStringAssertReferenceEquals">
+        <source>StringAssert.ReferenceEquals should not be used for Assertions. Please use StringAssert methods or Assert.AreSame &amp; overloads instead.</source>
+        <target state="translated">StringAssert.ReferenceEquals ne doit pas être utilisé pour les assertions. Utilisez plutôt les méthodes StringAssert ou Assert.AreSame &amp; overloads.</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseCollectionAssertEquals">
+        <source>CollectionAssert.Equals should not be used for Assertions. Please use CollectionAssert.AreEqual &amp; overloads instead.</source>
+        <target state="translated">Assert.Equals ne doit pas être utilisé pour les assertions. Utilisez plutôt CollectionAssert.AreEqual &amp; overloads.</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseCollectionAssertReferenceEquals">
+        <source>CollectionAssert.ReferenceEquals should not be used for Assertions. Please use CollectionAssert methods or Assert.AreSame &amp; overloads instead.</source>
+        <target state="translated">CollectionAssert.ReferenceEquals ne doit pas être utilisé pour les assertions. Utilisez plutôt les méthodes CollectionAssert ou Assert.AreSame &amp; overloads.</target>
+        <note></note>
+      </trans-unit>
     </body>
   </file>
 </xliff>
\ No newline at end of file
---FILE---
@@ -82,11 +82,51 @@
         <target state="translated">La stringa '{0}' non contiene la stringa '{1}'. {2}.</target>
         <note></note>
       </trans-unit>
+      <trans-unit id="ContainsItemFailMsg">
+        <source>Expected collection to contain the specified item. {0}</source>
+        <target state="translated">La raccolta dovrebbe contenere l'elemento specificato. {0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="ContainsPredicateFailMsg">
+        <source>Expected at least one item to match the predicate. {0}</source>
+        <target state="translated">Almeno un elemento dovrebbe corrispondere al predicato. {0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="ContainsSingleFailMsg">
+        <source>Expected collection to contain exactly one element but found {1} element(s). {0}</source>
+        <target state="translated">La raccolta dovrebbe contenere un unico elemento, ma ne sono stati trovati {1}. {0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="ContainsSingleMatchFailMsg">
+        <source>Expected exactly one item to match the predicate but found {1} item(s). {0}</source>
+        <target state="translated">Un unico elemento dovrebbe corrispondere al predicato, ma ne sono stati trovati {1}. {0}</target>
+        <note />
+      </trans-unit>
       <trans-unit id="DoesNotContainFail">
         <source>String '{0}' does contain string '{1}'. {2}.</source>
         <target state="translated">La stringa '{0}' contiene la stringa '{1}'. {2}.</target>
         <note />
       </trans-unit>
+      <trans-unit id="DoesNotContainItemFailMsg">
+        <source>Expected collection to not contain the specified item. {0}</source>
+        <target state="translated">La raccolta non dovrebbe contenere l'elemento specificato. {0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="DoesNotContainPredicateFailMsg">
+        <source>Expected no items to match the predicate. {0}</source>
+        <target state="translated">Nessun elemento dovrebbe corrispondere al predicato. {0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="DoesNotEndWithFail">
+        <source>String '{0}' ends with string '{1}'. {2}</source>
+        <target state="translated">La stringa '{0}' termina con la stringa '{1}'. {2}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="DoesNotStartWithFail">
+        <source>String '{0}' starts with string '{1}'. {2}</source>
+        <target state="translated">La stringa '{0}' inizia con la stringa '{1}'. {2}</target>
+        <note />
+      </trans-unit>
       <trans-unit id="DynamicDataInvalidMethodLayout">
         <source>Dynamic data method '{0}' should be static, parameterless and non-generic.</source>
         <target state="translated">Il metodo '{0}' di Dynamic Data deve essere statico, senza parametri e non generico.</target>
@@ -122,9 +162,9 @@ Effettivo: {2}</target>
         <note></note>
       </trans-unit>
       <trans-unit id="EndsWithFail">
-        <source>String '{0}' does not end with string '{1}'. {2}.</source>
-        <target state="translated">La stringa '{0}' non termina con la stringa '{1}'. {2}.</target>
-        <note></note>
+        <source>String '{0}' does not end with string '{1}'. {2}</source>
+        <target state="translated">La stringa '{0}' non termina con la stringa '{1}'. {2}</target>
+        <note />
       </trans-unit>
       <trans-unit id="AssertionFailed">
         <source>{0} failed. {1}</source>
@@ -143,7 +183,7 @@ Effettivo: {2}</target>
       </trans-unit>
       <trans-unit id="IsInRangeFail">
         <source>Value '{0}' is not within the expected range [{1}, {2}]. {3}</source>
-        <target state="new">Value '{0}' is not within the expected range [{1}, {2}]. {3}</target>
+        <target state="translated">Il valore '{0}' non è compreso nell'intervallo previsto [{1}, {2}]. {3}</target>
         <note />
       </trans-unit>
       <trans-unit id="IsInstanceOfFailMsg">
@@ -152,9 +192,9 @@ Effettivo: {2}</target>
         <note></note>
       </trans-unit>
       <trans-unit id="IsMatchFail">
-        <source>String '{0}' does not match pattern '{1}'. {2}.</source>
-        <target state="translated">La stringa '{0}' non corrisponde al criterio '{1}'. {2}.</target>
-        <note></note>
+        <source>String '{0}' does not match pattern '{1}'. {2}</source>
+        <target state="translated">La stringa '{0}' non corrisponde al criterio '{1}'. {2}</target>
+        <note />
       </trans-unit>
       <trans-unit id="IsNotEmptyFailMsg">
         <source>Expected collection to contain any item but it is empty. {0}</source>
@@ -167,14 +207,9 @@ Effettivo: {2}</target>
         <note></note>
       </trans-unit>
       <trans-unit id="IsNotMatchFail">
-        <source>String '{0}' matches pattern '{1}'. {2}.</source>
-        <target state="translated">La stringa '{0}' corrisponde al criterio '{1}'. {2}.</target>
-        <note></note>
-      </trans-unit>
-      <trans-unit id="DoNotUseAssertEquals">
-        <source>Assert.Equals should not be used for Assertions. Please use Assert.AreEqual &amp; overloads instead.</source>
-        <target state="translated">Non è possibile usare Assert.Equals per le asserzioni. Usare Assert.AreEqual e gli overload.</target>
-        <note></note>
+        <source>String '{0}' matches pattern '{1}'. {2}</source>
+        <target state="translated">La stringa '{0}' corrisponde al criterio '{1}'. {2}</target>
+        <note />
       </trans-unit>
       <trans-unit id="PrivateAccessorMemberNotFound">
         <source>
@@ -187,7 +222,7 @@ Effettivo: {2}</target>
       oppure il membro potrebbe essere privato e definito per una classe base. In quest'ultimo caso, è necessario passare il tipo
       che definisce il membro nel costruttore di PrivateObject.
     </target>
-        <note></note>
+        <note />
       </trans-unit>
       <trans-unit id="PrivateAccessorConstructorNotFound">
         <source>
@@ -200,7 +235,7 @@ Effettivo: {2}</target>
       oppure il membro potrebbe essere privato e definito per una classe base. In quest'ultimo caso, è necessario passare il tipo
       che definisce il membro nel costruttore di PrivateObject.
     </target>
-        <note></note>
+        <note />
       </trans-unit>
       <trans-unit id="NullParameterToAssert">
         <source>The parameter '{0}' is invalid. The value cannot be null. {1}.</source>
@@ -213,9 +248,9 @@ Effettivo: {2}</target>
         <note></note>
       </trans-unit>
       <trans-unit id="StartsWithFail">
-        <source>String '{0}' does not start with string '{1}'. {2}.</source>
-        <target state="translated">La stringa '{0}' non inizia con la stringa '{1}'. {2}.</target>
-        <note></note>
+        <source>String '{0}' does not start with string '{1}'. {2}</source>
+        <target state="translated">La stringa '{0}' non inizia con la stringa '{1}'. {2}</target>
+        <note />
       </trans-unit>
       <trans-unit id="InvalidPropertyType">
         <source>The property {0} has type {1}; expected type {2}.</source>
@@ -315,6 +350,66 @@ Effettivo: {2}</target>
       - {1} fully qualified class name like "Microsoft.UI.Xaml.Application"
     </note>
       </trans-unit>
+      <trans-unit id="IsGreaterThanFailMsg">
+        <source>Actual value &lt;{2}&gt; is not greater than expected value &lt;{1}&gt;. {0}</source>
+        <target state="translated">Il valore effettivo &lt;{2}&gt; non è maggiore del valore previsto &lt;{1}&gt;. {0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="IsGreaterThanOrEqualToFailMsg">
+        <source>Actual value &lt;{2}&gt; is not greater than or equal to expected value &lt;{1}&gt;. {0}</source>
+        <target state="translated">Il valore effettivo &lt;{2}&gt; non è maggiore o uguale al valore previsto &lt;{1}&gt;. {0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="IsLessThanFailMsg">
+        <source>Actual value &lt;{2}&gt; is not less than expected value &lt;{1}&gt;. {0}</source>
+        <target state="translated">Il valore effettivo &lt;{2}&gt; non è minore del valore previsto &lt;{1}&gt;. {0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="IsLessThanOrEqualToFailMsg">
+        <source>Actual value &lt;{2}&gt; is not less than or equal to expected value &lt;{1}&gt;. {0}</source>
+        <target state="translated">Il valore effettivo &lt;{2}&gt; non è minore o uguale al valore previsto &lt;{1}&gt;. {0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="IsPositiveFailMsg">
+        <source>Expected value &lt;{1}&gt; to be positive. {0}</source>
+        <target state="translated">Il valore &lt;{1}{0}&gt; dovrebbe essere positivo.</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="IsNegativeFailMsg">
+        <source>Expected value &lt;{1}&gt; to be negative. {0}</source>
+        <target state="translated">Il valore &lt;{1}{0}&gt; dovrebbe essere negativo.</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseAssertEquals">
+        <source>Assert.Equals should not be used for Assertions. Please use Assert.AreEqual &amp; overloads instead.</source>
+        <target state="translated">Non è possibile usare Assert.Equals per le asserzioni. Usare Assert.AreEqual e gli overload.</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseAssertReferenceEquals">
+        <source>Assert.ReferenceEquals should not be used for Assertions. Please use Assert.AreSame &amp; overloads instead.</source>
+        <target state="translated">Non è possibile usare Assert.ReferenceEquals per le asserzioni. In alternativa, usare Assert.AreSame e gli overload.</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseStringAssertEquals">
+        <source>StringAssert.Equals should not be used for Assertions. Please use StringAssert methods or Assert.AreEqual &amp; overloads instead.</source>
+        <target state="translated">Non è possibile usare StringAssert.Equals per le asserzioni. In alternativa, usare i metodi StringAssert o Assert.AreEqual e gli overload.</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseStringAssertReferenceEquals">
+        <source>StringAssert.ReferenceEquals should not be used for Assertions. Please use StringAssert methods or Assert.AreSame &amp; overloads instead.</source>
+        <target state="translated">Non è possibile usare StringAssert.ReferenceEquals per le asserzioni. In alternativa, usare i metodi StringAssert o Assert.AreSame e gli overload.</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseCollectionAssertEquals">
+        <source>CollectionAssert.Equals should not be used for Assertions. Please use CollectionAssert.AreEqual &amp; overloads instead.</source>
+        <target state="translated">Non è possibile usare CollectionAssert.Equals per le asserzioni. In alternativa, usare CollectionAssert.AreEqual e gli overload.</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseCollectionAssertReferenceEquals">
+        <source>CollectionAssert.ReferenceEquals should not be used for Assertions. Please use CollectionAssert methods or Assert.AreSame &amp; overloads instead.</source>
+        <target state="translated">Non è possibile usare CollectionAssert.ReferenceEquals per le asserzioni. In alternativa, usare i metodi CollectionAssert o Assert.AreSame e gli overload.</target>
+        <note></note>
+      </trans-unit>
     </body>
   </file>
 </xliff>
\ No newline at end of file
---FILE---
@@ -82,11 +82,51 @@
         <target state="translated">文字列 '{0}' は文字列 '{1}' を含んでいません。{2}。</target>
         <note></note>
       </trans-unit>
+      <trans-unit id="ContainsItemFailMsg">
+        <source>Expected collection to contain the specified item. {0}</source>
+        <target state="translated">指定された項目を含むコレクションが必要です。{0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="ContainsPredicateFailMsg">
+        <source>Expected at least one item to match the predicate. {0}</source>
+        <target state="translated">述語と一致する項目が少なくとも 1 つ必要です。{0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="ContainsSingleFailMsg">
+        <source>Expected collection to contain exactly one element but found {1} element(s). {0}</source>
+        <target state="translated">コレクションには 1 つの要素だけを含める必要がありますが、{1} 要素が見つかりました。{0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="ContainsSingleMatchFailMsg">
+        <source>Expected exactly one item to match the predicate but found {1} item(s). {0}</source>
+        <target state="translated">述語と一致する項目が 1 つだけ必要ですが、{1} 項目が見つかりました。{0}</target>
+        <note />
+      </trans-unit>
       <trans-unit id="DoesNotContainFail">
         <source>String '{0}' does contain string '{1}'. {2}.</source>
         <target state="translated">文字列 '{0}' は文字列 '{1}' を含んでいます。{2}。</target>
         <note />
       </trans-unit>
+      <trans-unit id="DoesNotContainItemFailMsg">
+        <source>Expected collection to not contain the specified item. {0}</source>
+        <target state="translated">指定された項目を含まないコレクションが必要です。{0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="DoesNotContainPredicateFailMsg">
+        <source>Expected no items to match the predicate. {0}</source>
+        <target state="translated">述語に一致する項目が必要ありません。{0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="DoesNotEndWithFail">
+        <source>String '{0}' ends with string '{1}'. {2}</source>
+        <target state="translated">文字列 '{0}' の末尾は文字列 '{1}' です。{2}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="DoesNotStartWithFail">
+        <source>String '{0}' starts with string '{1}'. {2}</source>
+        <target state="translated">文字列 '{0}' は文字列 '{1}' で始まります。 {2}</target>
+        <note />
+      </trans-unit>
       <trans-unit id="DynamicDataInvalidMethodLayout">
         <source>Dynamic data method '{0}' should be static, parameterless and non-generic.</source>
         <target state="translated">動的データ メソッド '{0}' は、静的、パラメーターなし、および非ジェネリックである必要があります。</target>
@@ -122,9 +162,9 @@ Actual: {2}</source>
         <note></note>
       </trans-unit>
       <trans-unit id="EndsWithFail">
-        <source>String '{0}' does not end with string '{1}'. {2}.</source>
-        <target state="translated">文字列 '{0}' は文字列 '{1}' で終わりません。{2}。</target>
-        <note></note>
+        <source>String '{0}' does not end with string '{1}'. {2}</source>
+        <target state="translated">文字列 '{0}' は文字列 '{1}' で終わりません。{2}</target>
+        <note />
       </trans-unit>
       <trans-unit id="AssertionFailed">
         <source>{0} failed. {1}</source>
@@ -143,7 +183,7 @@ Actual: {2}</source>
       </trans-unit>
       <trans-unit id="IsInRangeFail">
         <source>Value '{0}' is not within the expected range [{1}, {2}]. {3}</source>
-        <target state="new">Value '{0}' is not within the expected range [{1}, {2}]. {3}</target>
+        <target state="translated">値 '{0}' は予期される範囲 [{1}, {2}] にありません。 {3}</target>
         <note />
       </trans-unit>
       <trans-unit id="IsInstanceOfFailMsg">
@@ -152,9 +192,9 @@ Actual: {2}</source>
         <note></note>
       </trans-unit>
       <trans-unit id="IsMatchFail">
-        <source>String '{0}' does not match pattern '{1}'. {2}.</source>
-        <target state="translated">文字列 '{0}' はパターン '{1}' と一致しません。{2}。</target>
-        <note></note>
+        <source>String '{0}' does not match pattern '{1}'. {2}</source>
+        <target state="translated">文字列 '{0}' はパターン '{1}' と一致しません。{2}</target>
+        <note />
       </trans-unit>
       <trans-unit id="IsNotEmptyFailMsg">
         <source>Expected collection to contain any item but it is empty. {0}</source>
@@ -167,14 +207,9 @@ Actual: {2}</source>
         <note></note>
       </trans-unit>
       <trans-unit id="IsNotMatchFail">
-        <source>String '{0}' matches pattern '{1}'. {2}.</source>
-        <target state="translated">文字列 '{0}' はパターン '{1}' と一致します。{2}。</target>
-        <note></note>
-      </trans-unit>
-      <trans-unit id="DoNotUseAssertEquals">
-        <source>Assert.Equals should not be used for Assertions. Please use Assert.AreEqual &amp; overloads instead.</source>
-        <target state="translated">アサーションには Assert.Equals を使用せずに、Assert.AreEqual とオーバーロードを使用してください。(&amp; )</target>
-        <note></note>
+        <source>String '{0}' matches pattern '{1}'. {2}</source>
+        <target state="translated">文字列 '{0}' はパターン '{1}' と一致します。{2}</target>
+        <note />
       </trans-unit>
       <trans-unit id="PrivateAccessorMemberNotFound">
         <source>
@@ -187,7 +222,7 @@ Actual: {2}</source>
       またはメンバーがプライベートであり、基底クラスで定義されている可能性があります。後者である場合は、メンバーを
       定義する型を PrivateObject のコンストラクターに渡す必要があります。
     </target>
-        <note></note>
+        <note />
       </trans-unit>
       <trans-unit id="PrivateAccessorConstructorNotFound">
         <source>
@@ -200,7 +235,7 @@ Actual: {2}</source>
       またはメンバーがプライベートであり、基底クラスで定義されている可能性があります。後者である場合は、メンバーを
       定義する型を PrivateObject のコンストラクターに渡す必要があります。
     </target>
-        <note></note>
+        <note />
       </trans-unit>
       <trans-unit id="NullParameterToAssert">
         <source>The parameter '{0}' is invalid. The value cannot be null. {1}.</source>
@@ -213,9 +248,9 @@ Actual: {2}</source>
         <note></note>
       </trans-unit>
       <trans-unit id="StartsWithFail">
-        <source>String '{0}' does not start with string '{1}'. {2}.</source>
-        <target state="translated">文字列 '{0}' は文字列 '{1}' で始まりません。{2}。</target>
-        <note></note>
+        <source>String '{0}' does not start with string '{1}'. {2}</source>
+        <target state="translated">文字列 '{0}' は文字列 '{1}' で始まりません。{2}</target>
+        <note />
       </trans-unit>
       <trans-unit id="InvalidPropertyType">
         <source>The property {0} has type {1}; expected type {2}.</source>
@@ -315,6 +350,66 @@ Actual: {2}</source>
       - {1} fully qualified class name like "Microsoft.UI.Xaml.Application"
     </note>
       </trans-unit>
+      <trans-unit id="IsGreaterThanFailMsg">
+        <source>Actual value &lt;{2}&gt; is not greater than expected value &lt;{1}&gt;. {0}</source>
+        <target state="translated">実際の値 &lt;{2}&gt; は、予期された値 &lt;{1}&gt; より大きくありません。{0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="IsGreaterThanOrEqualToFailMsg">
+        <source>Actual value &lt;{2}&gt; is not greater than or equal to expected value &lt;{1}&gt;. {0}</source>
+        <target state="translated">実際の値 &lt;{2}&gt; は、予期された値 &lt;{1}&gt; 以上ではありません。{0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="IsLessThanFailMsg">
+        <source>Actual value &lt;{2}&gt; is not less than expected value &lt;{1}&gt;. {0}</source>
+        <target state="translated">実際の値 &lt;{2}&gt; は、予期された値 &lt;{1}&gt; より小さくありません。{0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="IsLessThanOrEqualToFailMsg">
+        <source>Actual value &lt;{2}&gt; is not less than or equal to expected value &lt;{1}&gt;. {0}</source>
+        <target state="translated">実際の値 &lt;{2}&gt; は、予期された値 &lt;{1}&gt; 以下ではありません。{0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="IsPositiveFailMsg">
+        <source>Expected value &lt;{1}&gt; to be positive. {0}</source>
+        <target state="translated">正の値 &lt;{1}&gt; が必要です。{0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="IsNegativeFailMsg">
+        <source>Expected value &lt;{1}&gt; to be negative. {0}</source>
+        <target state="translated">負の値 &lt;{1}&gt; が必要です。{0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseAssertEquals">
+        <source>Assert.Equals should not be used for Assertions. Please use Assert.AreEqual &amp; overloads instead.</source>
+        <target state="translated">アサーションには Assert.Equals を使用せずに、Assert.AreEqual とオーバーロードを使用してください。(&amp; )</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseAssertReferenceEquals">
+        <source>Assert.ReferenceEquals should not be used for Assertions. Please use Assert.AreSame &amp; overloads instead.</source>
+        <target state="translated">アサーションには Assert.ReferenceEquals を使用しないでください。Assert.AreSame およびオーバーロードを使用してください。</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseStringAssertEquals">
+        <source>StringAssert.Equals should not be used for Assertions. Please use StringAssert methods or Assert.AreEqual &amp; overloads instead.</source>
+        <target state="translated">アサーションには StringAssert.Equals を使用しないでください。代わりに StringAssert メソッドまたは Assert.AreEqual およびオーバーロードを使用してください。</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseStringAssertReferenceEquals">
+        <source>StringAssert.ReferenceEquals should not be used for Assertions. Please use StringAssert methods or Assert.AreSame &amp; overloads instead.</source>
+        <target state="translated">アサーションには StringAssert.ReferenceEquals を使用しないでください。代わりに StringAssert メソッドまたは Assert.AreSame およびオーバーロードを使用してください。</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseCollectionAssertEquals">
+        <source>CollectionAssert.Equals should not be used for Assertions. Please use CollectionAssert.AreEqual &amp; overloads instead.</source>
+        <target state="translated">アサーションには CollectionAssert.Equals を使用しないでください。代わりに CollectionAssert.AreEqual およびオーバーロードを使用してください。</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseCollectionAssertReferenceEquals">
+        <source>CollectionAssert.ReferenceEquals should not be used for Assertions. Please use CollectionAssert methods or Assert.AreSame &amp; overloads instead.</source>
+        <target state="translated">アサーションには CollectionAssert.ReferenceEquals を使用しないでください。代わりに CollectionAssert メソッドまたは Assert.AreSame およびオーバーロードを使用してください。</target>
+        <note></note>
+      </trans-unit>
     </body>
   </file>
 </xliff>
\ No newline at end of file
---FILE---
@@ -82,11 +82,51 @@
         <target state="translated">'{0}' 문자열이 '{1}' 문자열을 포함하지 않습니다. {2}</target>
         <note></note>
       </trans-unit>
+      <trans-unit id="ContainsItemFailMsg">
+        <source>Expected collection to contain the specified item. {0}</source>
+        <target state="translated">지정한 항목을 포함할 컬렉션이 필요합니다. {0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="ContainsPredicateFailMsg">
+        <source>Expected at least one item to match the predicate. {0}</source>
+        <target state="translated">조건자와 일치하는 항목이 하나 이상 필요합니다. {0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="ContainsSingleFailMsg">
+        <source>Expected collection to contain exactly one element but found {1} element(s). {0}</source>
+        <target state="translated">정확히 하나의 요소를 포함할 컬렉션이 필요하지만 {1}개 요소가 발견되었습니다. {0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="ContainsSingleMatchFailMsg">
+        <source>Expected exactly one item to match the predicate but found {1} item(s). {0}</source>
+        <target state="translated">조건자에 일치하는 항목이 하나만 필요하지만 {1}개 항목이 발견되었습니다. {0}</target>
+        <note />
+      </trans-unit>
       <trans-unit id="DoesNotContainFail">
         <source>String '{0}' does contain string '{1}'. {2}.</source>
         <target state="translated">'{0}' 문자열에 '{1}' 문자열이 포함되어 있습니다. {2}.</target>
         <note />
       </trans-unit>
+      <trans-unit id="DoesNotContainItemFailMsg">
+        <source>Expected collection to not contain the specified item. {0}</source>
+        <target state="translated">지정한 항목을 포함하지 않을 컬렉션이 필요합니다. {0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="DoesNotContainPredicateFailMsg">
+        <source>Expected no items to match the predicate. {0}</source>
+        <target state="translated">조건자와 일치하는 항목이 필요하지 않습니다. {0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="DoesNotEndWithFail">
+        <source>String '{0}' ends with string '{1}'. {2}</source>
+        <target state="translated">문자열 '{0}'은 문자열 '{1}'(으)로 끝납니다. {2}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="DoesNotStartWithFail">
+        <source>String '{0}' starts with string '{1}'. {2}</source>
+        <target state="translated">문자열 '{0}'은 문자열 '{1}'(으)로 시작합니다. {2}</target>
+        <note />
+      </trans-unit>
       <trans-unit id="DynamicDataInvalidMethodLayout">
         <source>Dynamic data method '{0}' should be static, parameterless and non-generic.</source>
         <target state="translated">동적 데이터 메서드 '{0}'은(는) 정적이고 매개 변수가 없으며 제네릭이 아니어야 합니다.</target>
@@ -122,9 +162,9 @@ Actual: {2}</source>
         <note></note>
       </trans-unit>
       <trans-unit id="EndsWithFail">
-        <source>String '{0}' does not end with string '{1}'. {2}.</source>
+        <source>String '{0}' does not end with string '{1}'. {2}</source>
         <target state="translated">'{0}' 문자열이 '{1}' 문자열로 끝나지 않습니다. {2}</target>
-        <note></note>
+        <note />
       </trans-unit>
       <trans-unit id="AssertionFailed">
         <source>{0} failed. {1}</source>
@@ -143,7 +183,7 @@ Actual: {2}</source>
       </trans-unit>
       <trans-unit id="IsInRangeFail">
         <source>Value '{0}' is not within the expected range [{1}, {2}]. {3}</source>
-        <target state="new">Value '{0}' is not within the expected range [{1}, {2}]. {3}</target>
+        <target state="translated">'{0}' 값이 예상 범위 [{1}, {2}] 내에 있지 않습니다. {3}</target>
         <note />
       </trans-unit>
       <trans-unit id="IsInstanceOfFailMsg">
@@ -152,9 +192,9 @@ Actual: {2}</source>
         <note></note>
       </trans-unit>
       <trans-unit id="IsMatchFail">
-        <source>String '{0}' does not match pattern '{1}'. {2}.</source>
+        <source>String '{0}' does not match pattern '{1}'. {2}</source>
         <target state="translated">'{0}' 문자열이 '{1}' 패턴과 일치하지 않습니다. {2}</target>
-        <note></note>
+        <note />
       </trans-unit>
       <trans-unit id="IsNotEmptyFailMsg">
         <source>Expected collection to contain any item but it is empty. {0}</source>
@@ -167,14 +207,9 @@ Actual: {2}</source>
         <note></note>
       </trans-unit>
       <trans-unit id="IsNotMatchFail">
-        <source>String '{0}' matches pattern '{1}'. {2}.</source>
+        <source>String '{0}' matches pattern '{1}'. {2}</source>
         <target state="translated">'{0}' 문자열이 '{1}' 패턴과 일치합니다. {2}</target>
-        <note></note>
-      </trans-unit>
-      <trans-unit id="DoNotUseAssertEquals">
-        <source>Assert.Equals should not be used for Assertions. Please use Assert.AreEqual &amp; overloads instead.</source>
-        <target state="translated">어설션에 Assert.Equals를 사용할 수 없습니다. 대신 Assert.AreEqual 및 오버로드를 사용하세요.</target>
-        <note></note>
+        <note />
       </trans-unit>
       <trans-unit id="PrivateAccessorMemberNotFound">
         <source>
@@ -187,7 +222,7 @@ Actual: {2}</source>
       또는 멤버가 기본 클래스에 정의된 프라이빗 멤버일 수 있습니다. 기본 클래스에 정의된 전용 멤버인 경우에는 이 멤버를 정의하는 형식을
       PrivateObject의 생성자에 전달해야 합니다.
     </target>
-        <note></note>
+        <note />
       </trans-unit>
       <trans-unit id="PrivateAccessorConstructorNotFound">
         <source>
@@ -200,7 +235,7 @@ Actual: {2}</source>
       또는 멤버가 기본 클래스에 정의된 프라이빗 멤버일 수 있습니다. 기본 클래스에 정의된 전용 멤버인 경우에는 이 멤버를 정의하는 형식을
       PrivateObject의 생성자에 전달해야 합니다.
     </target>
-        <note></note>
+        <note />
       </trans-unit>
       <trans-unit id="NullParameterToAssert">
         <source>The parameter '{0}' is invalid. The value cannot be null. {1}.</source>
@@ -213,9 +248,9 @@ Actual: {2}</source>
         <note></note>
       </trans-unit>
       <trans-unit id="StartsWithFail">
-        <source>String '{0}' does not start with string '{1}'. {2}.</source>
+        <source>String '{0}' does not start with string '{1}'. {2}</source>
         <target state="translated">'{0}' 문자열이 '{1}' 문자열로 시작되지 않습니다. {2}</target>
-        <note></note>
+        <note />
       </trans-unit>
       <trans-unit id="InvalidPropertyType">
         <source>The property {0} has type {1}; expected type {2}.</source>
@@ -315,6 +350,66 @@ Actual: {2}</source>
       - {1} fully qualified class name like "Microsoft.UI.Xaml.Application"
     </note>
       </trans-unit>
+      <trans-unit id="IsGreaterThanFailMsg">
+        <source>Actual value &lt;{2}&gt; is not greater than expected value &lt;{1}&gt;. {0}</source>
+        <target state="translated">실제 값 &lt;{2}&gt;은(는)는 예상 값 &lt;{1}&gt;보다 크지 않습니다. {0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="IsGreaterThanOrEqualToFailMsg">
+        <source>Actual value &lt;{2}&gt; is not greater than or equal to expected value &lt;{1}&gt;. {0}</source>
+        <target state="translated">실제 값 &lt;{2}&gt;은(는)는 예상 값 &lt;{1}&gt;보다 크거나 같지 않습니다. {0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="IsLessThanFailMsg">
+        <source>Actual value &lt;{2}&gt; is not less than expected value &lt;{1}&gt;. {0}</source>
+        <target state="translated">실제 값 &lt;{2}&gt;은(는)는 예상 값 &lt;{1}&gt;보다 작지 않습니다. {0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="IsLessThanOrEqualToFailMsg">
+        <source>Actual value &lt;{2}&gt; is not less than or equal to expected value &lt;{1}&gt;. {0}</source>
+        <target state="translated">실제 값 &lt;{2}&gt;은(는)는 예상 값 &lt;{1}&gt;보다 작거나 같지 않습니다. {0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="IsPositiveFailMsg">
+        <source>Expected value &lt;{1}&gt; to be positive. {0}</source>
+        <target state="translated">예상 값 &lt;{1}&gt;은(는) 양수일 것으로 예상합니다. {0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="IsNegativeFailMsg">
+        <source>Expected value &lt;{1}&gt; to be negative. {0}</source>
+        <target state="translated">예상 값 &lt;{1}&gt;은(는) 음수일 것으로 예상합니다. {0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseAssertEquals">
+        <source>Assert.Equals should not be used for Assertions. Please use Assert.AreEqual &amp; overloads instead.</source>
+        <target state="translated">어설션에 Assert.Equals를 사용할 수 없습니다. 대신 Assert.AreEqual 및 오버로드를 사용하세요.</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseAssertReferenceEquals">
+        <source>Assert.ReferenceEquals should not be used for Assertions. Please use Assert.AreSame &amp; overloads instead.</source>
+        <target state="translated">어설션에 Assert.ReferenceEquals를 사용할 수 없습니다. 대신 Assert.AreSame 및 오버로드를 사용하세요.</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseStringAssertEquals">
+        <source>StringAssert.Equals should not be used for Assertions. Please use StringAssert methods or Assert.AreEqual &amp; overloads instead.</source>
+        <target state="translated">어설션에 StringAssert.Equals를 사용할 수 없습니다. 대신 StringAssert 메서드 또는 Assert.AreEqual 및 오버로드를 사용하세요.</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseStringAssertReferenceEquals">
+        <source>StringAssert.ReferenceEquals should not be used for Assertions. Please use StringAssert methods or Assert.AreSame &amp; overloads instead.</source>
+        <target state="translated">StringAssert.ReferenceEquals는 Assertions에 사용할 수 없습니다. 대신 StringAssert 메서드 또는 Assert.AreSame 및 오버로드를 사용하세요.</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseCollectionAssertEquals">
+        <source>CollectionAssert.Equals should not be used for Assertions. Please use CollectionAssert.AreEqual &amp; overloads instead.</source>
+        <target state="translated">어설션에 CollectionAssert.Equals를 사용할 수 없습니다. 대신 CollectionAssert.AreEqual 및 오버로드를 사용하세요.</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseCollectionAssertReferenceEquals">
+        <source>CollectionAssert.ReferenceEquals should not be used for Assertions. Please use CollectionAssert methods or Assert.AreSame &amp; overloads instead.</source>
+        <target state="translated">CollectionAssert.ReferenceEquals는 Assertions에 사용할 수 없습니다. 대신 CollectionAssert 메서드 또는 Assert.AreSame 및 오버로드를 사용하세요.</target>
+        <note></note>
+      </trans-unit>
     </body>
   </file>
 </xliff>
\ No newline at end of file
---FILE---
@@ -82,11 +82,51 @@
         <target state="translated">Ciąg „{0}” nie zawiera ciągu „{1}”. {2}.</target>
         <note></note>
       </trans-unit>
+      <trans-unit id="ContainsItemFailMsg">
+        <source>Expected collection to contain the specified item. {0}</source>
+        <target state="translated">Oczekiwano, że kolekcja będzie zawierać określony element. {0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="ContainsPredicateFailMsg">
+        <source>Expected at least one item to match the predicate. {0}</source>
+        <target state="translated">Oczekiwano co najmniej jednego elementu zgodnego z predykatem. {0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="ContainsSingleFailMsg">
+        <source>Expected collection to contain exactly one element but found {1} element(s). {0}</source>
+        <target state="translated">Oczekiwano, że kolekcja będzie zawierać dokładnie jeden element, ale znaleziono {1} elementów. {0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="ContainsSingleMatchFailMsg">
+        <source>Expected exactly one item to match the predicate but found {1} item(s). {0}</source>
+        <target state="translated">Oczekiwano dokładnie jednego elementu zgodnego z predykatem, ale znaleziono {1} elementów. {0}</target>
+        <note />
+      </trans-unit>
       <trans-unit id="DoesNotContainFail">
         <source>String '{0}' does contain string '{1}'. {2}.</source>
         <target state="translated">Ciąg „{0}” zawiera ciąg „{1}”. {2}.</target>
         <note />
       </trans-unit>
+      <trans-unit id="DoesNotContainItemFailMsg">
+        <source>Expected collection to not contain the specified item. {0}</source>
+        <target state="translated">Oczekiwano, że kolekcja nie będzie zawierać określonego elementu. {0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="DoesNotContainPredicateFailMsg">
+        <source>Expected no items to match the predicate. {0}</source>
+        <target state="translated">Nie oczekiwano elementów zgodnych z predykatem. {0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="DoesNotEndWithFail">
+        <source>String '{0}' ends with string '{1}'. {2}</source>
+        <target state="translated">Ciąg „{0}” kończy się ciągiem „{1}”. {2}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="DoesNotStartWithFail">
+        <source>String '{0}' starts with string '{1}'. {2}</source>
+        <target state="translated">Ciąg „{0}” rozpoczyna się od ciągu „{1}”. {2}</target>
+        <note />
+      </trans-unit>
       <trans-unit id="DynamicDataInvalidMethodLayout">
         <source>Dynamic data method '{0}' should be static, parameterless and non-generic.</source>
         <target state="translated">Metoda danych dynamicznych „{0}” powinna być statyczna, bez parametrów i nie generyczna.</target>
@@ -122,9 +162,9 @@ Rzeczywiste: {2}</target>
         <note></note>
       </trans-unit>
       <trans-unit id="EndsWithFail">
-        <source>String '{0}' does not end with string '{1}'. {2}.</source>
-        <target state="translated">Ciąg „{0}” nie kończy się ciągiem „{1}”. {2}.</target>
-        <note></note>
+        <source>String '{0}' does not end with string '{1}'. {2}</source>
+        <target state="translated">Ciąg „{0}” nie kończy się ciągiem „{1}”. {2}</target>
+        <note />
       </trans-unit>
       <trans-unit id="AssertionFailed">
         <source>{0} failed. {1}</source>
@@ -143,7 +183,7 @@ Rzeczywiste: {2}</target>
       </trans-unit>
       <trans-unit id="IsInRangeFail">
         <source>Value '{0}' is not within the expected range [{1}, {2}]. {3}</source>
-        <target state="new">Value '{0}' is not within the expected range [{1}, {2}]. {3}</target>
+        <target state="translated">Wartość „{0}” nie mieści się w oczekiwanym zakresie [{1}, {2}]. {3}</target>
         <note />
       </trans-unit>
       <trans-unit id="IsInstanceOfFailMsg">
@@ -152,9 +192,9 @@ Rzeczywiste: {2}</target>
         <note></note>
       </trans-unit>
       <trans-unit id="IsMatchFail">
-        <source>String '{0}' does not match pattern '{1}'. {2}.</source>
-        <target state="translated">Ciąg „{0}” nie jest zgodny ze wzorcem „{1}”. {2}.</target>
-        <note></note>
+        <source>String '{0}' does not match pattern '{1}'. {2}</source>
+        <target state="translated">Ciąg „{0}” nie jest zgodny ze wzorcem „{1}”. {2}</target>
+        <note />
       </trans-unit>
       <trans-unit id="IsNotEmptyFailMsg">
         <source>Expected collection to contain any item but it is empty. {0}</source>
@@ -167,14 +207,9 @@ Rzeczywiste: {2}</target>
         <note></note>
       </trans-unit>
       <trans-unit id="IsNotMatchFail">
-        <source>String '{0}' matches pattern '{1}'. {2}.</source>
-        <target state="translated">Ciąg „{0}” jest zgodny ze wzorcem „{1}”. {2}.</target>
-        <note></note>
-      </trans-unit>
-      <trans-unit id="DoNotUseAssertEquals">
-        <source>Assert.Equals should not be used for Assertions. Please use Assert.AreEqual &amp; overloads instead.</source>
-        <target state="translated">Assert.Equals nie powinno być używane do potwierdzania. Zamiast tego użyj Assert.AreEqual i przeciążeń.</target>
-        <note></note>
+        <source>String '{0}' matches pattern '{1}'. {2}</source>
+        <target state="translated">Ciąg „{0}” jest zgodny ze wzorcem „{1}”. {2}</target>
+        <note />
       </trans-unit>
       <trans-unit id="PrivateAccessorMemberNotFound">
         <source>
@@ -187,7 +222,7 @@ Rzeczywiste: {2}</target>
       lub składowa może być zdefiniowana jako prywatna w klasie bazowej. W drugim przypadku należy przekazać typ,
       który definiuje składową w konstruktorze obiektu PrivateObject.
     </target>
-        <note></note>
+        <note />
       </trans-unit>
       <trans-unit id="PrivateAccessorConstructorNotFound">
         <source>
@@ -200,7 +235,7 @@ Rzeczywiste: {2}</target>
       lub składowa może być zdefiniowana jako prywatna w klasie bazowej. W drugim przypadku należy przekazać typ,
       który definiuje składową w konstruktorze obiektu PrivateObject.
     </target>
-        <note></note>
+        <note />
       </trans-unit>
       <trans-unit id="NullParameterToAssert">
         <source>The parameter '{0}' is invalid. The value cannot be null. {1}.</source>
@@ -213,9 +248,9 @@ Rzeczywiste: {2}</target>
         <note></note>
       </trans-unit>
       <trans-unit id="StartsWithFail">
-        <source>String '{0}' does not start with string '{1}'. {2}.</source>
-        <target state="translated">Ciąg „{0}” nie rozpoczyna się od ciągu „{1}”. {2}.</target>
-        <note></note>
+        <source>String '{0}' does not start with string '{1}'. {2}</source>
+        <target state="translated">Ciąg „{0}” nie rozpoczyna się od ciągu „{1}”. {2}</target>
+        <note />
       </trans-unit>
       <trans-unit id="InvalidPropertyType">
         <source>The property {0} has type {1}; expected type {2}.</source>
@@ -315,6 +350,66 @@ Rzeczywiste: {2}</target>
       - {1} fully qualified class name like "Microsoft.UI.Xaml.Application"
     </note>
       </trans-unit>
+      <trans-unit id="IsGreaterThanFailMsg">
+        <source>Actual value &lt;{2}&gt; is not greater than expected value &lt;{1}&gt;. {0}</source>
+        <target state="translated">Wartość rzeczywista &lt;{2}&gt; nie jest większa niż oczekiwana wartość &lt;{1}&gt;. {0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="IsGreaterThanOrEqualToFailMsg">
+        <source>Actual value &lt;{2}&gt; is not greater than or equal to expected value &lt;{1}&gt;. {0}</source>
+        <target state="translated">Wartość rzeczywista &lt;{2}&gt; nie jest większa lub równa oczekiwanej wartości &lt;{1}&gt;. {0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="IsLessThanFailMsg">
+        <source>Actual value &lt;{2}&gt; is not less than expected value &lt;{1}&gt;. {0}</source>
+        <target state="translated">Wartość rzeczywista &lt;{2}&gt; nie jest mniejsza niż oczekiwana wartość &lt;{1}&gt;. {0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="IsLessThanOrEqualToFailMsg">
+        <source>Actual value &lt;{2}&gt; is not less than or equal to expected value &lt;{1}&gt;. {0}</source>
+        <target state="translated">Wartość rzeczywista &lt;{2}&gt; nie jest mniejsza lub równa oczekiwanej wartości &lt;{1}&gt;. {0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="IsPositiveFailMsg">
+        <source>Expected value &lt;{1}&gt; to be positive. {0}</source>
+        <target state="translated">Oczekiwana wartość &lt;{1}&gt; powinna być dodatnia. {0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="IsNegativeFailMsg">
+        <source>Expected value &lt;{1}&gt; to be negative. {0}</source>
+        <target state="translated">Oczekiwana wartość &lt;{1}&gt; powinna być negatywna. {0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseAssertEquals">
+        <source>Assert.Equals should not be used for Assertions. Please use Assert.AreEqual &amp; overloads instead.</source>
+        <target state="translated">Assert.Equals nie powinno być używane do potwierdzania. Zamiast tego użyj Assert.AreEqual i przeciążeń.</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseAssertReferenceEquals">
+        <source>Assert.ReferenceEquals should not be used for Assertions. Please use Assert.AreSame &amp; overloads instead.</source>
+        <target state="translated">Element Assert.ReferenceEquals nie powinien być używany dla asercji. Zamiast tego użyj metody Assert.AreSame i przeciążeń.</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseStringAssertEquals">
+        <source>StringAssert.Equals should not be used for Assertions. Please use StringAssert methods or Assert.AreEqual &amp; overloads instead.</source>
+        <target state="translated">Element StringAssert.Equals nie powinien być używany dla asercji. Zamiast tego użyj metod StringAssert lub Assert.AreEqual i przeciążeń.</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseStringAssertReferenceEquals">
+        <source>StringAssert.ReferenceEquals should not be used for Assertions. Please use StringAssert methods or Assert.AreSame &amp; overloads instead.</source>
+        <target state="translated">Element StringAssert.ReferenceEquals nie powinien być używany dla asercji. Zamiast tego użyj metod StringAssert lub Assert.AreSame i obciążeń.</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseCollectionAssertEquals">
+        <source>CollectionAssert.Equals should not be used for Assertions. Please use CollectionAssert.AreEqual &amp; overloads instead.</source>
+        <target state="translated">Element CollectionAssert.Equals nie powinien być używany dla asercji. Zamiast tego użyj metody CollectionAssert.AreEqual i przeciążeń.</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseCollectionAssertReferenceEquals">
+        <source>CollectionAssert.ReferenceEquals should not be used for Assertions. Please use CollectionAssert methods or Assert.AreSame &amp; overloads instead.</source>
+        <target state="translated">Element Assert.ReferenceEquals nie powinien być używany dla asercji. Zamiast tego użyj metod CollectionAssert lub Assert.AreSame oraz ich przeciążeń.</target>
+        <note></note>
+      </trans-unit>
     </body>
   </file>
 </xliff>
\ No newline at end of file
---FILE---
@@ -82,11 +82,51 @@
         <target state="translated">A cadeia de caracteres '{0}' não contém a cadeia de caracteres '{1}'. {2}.</target>
         <note></note>
       </trans-unit>
+      <trans-unit id="ContainsItemFailMsg">
+        <source>Expected collection to contain the specified item. {0}</source>
+        <target state="translated">A coleção esperada contém o item especificado. {0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="ContainsPredicateFailMsg">
+        <source>Expected at least one item to match the predicate. {0}</source>
+        <target state="translated">Esperava-se que pelo menos um item correspondesse ao predicado. {0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="ContainsSingleFailMsg">
+        <source>Expected collection to contain exactly one element but found {1} element(s). {0}</source>
+        <target state="translated">A coleção esperada contém exatamente um elemento, mas encontrou {1} elementos. {0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="ContainsSingleMatchFailMsg">
+        <source>Expected exactly one item to match the predicate but found {1} item(s). {0}</source>
+        <target state="translated">Esperava-se exatamente um item para corresponder ao predicado, mas encontrou {1} itens. {0}</target>
+        <note />
+      </trans-unit>
       <trans-unit id="DoesNotContainFail">
         <source>String '{0}' does contain string '{1}'. {2}.</source>
         <target state="translated">A cadeia de caracteres "{0}" contém a cadeia de caracteres "{1}". {2}.</target>
         <note />
       </trans-unit>
+      <trans-unit id="DoesNotContainItemFailMsg">
+        <source>Expected collection to not contain the specified item. {0}</source>
+        <target state="translated">A coleção esperada não contém o item especificado. {0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="DoesNotContainPredicateFailMsg">
+        <source>Expected no items to match the predicate. {0}</source>
+        <target state="translated">Não era esperado nenhum item que corresponda ao predicado. {0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="DoesNotEndWithFail">
+        <source>String '{0}' ends with string '{1}'. {2}</source>
+        <target state="translated">A cadeia de caracteres “{0}” termina com cadeia de caracteres “{1}”. {2}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="DoesNotStartWithFail">
+        <source>String '{0}' starts with string '{1}'. {2}</source>
+        <target state="translated">A cadeia de caracteres “{0}” começa com a cadeia de caracteres “{1}”. {2}</target>
+        <note />
+      </trans-unit>
       <trans-unit id="DynamicDataInvalidMethodLayout">
         <source>Dynamic data method '{0}' should be static, parameterless and non-generic.</source>
         <target state="translated">O método de dados dinâmicos "{0}" deve ser estático, sem parâmetros e não genérico.</target>
@@ -122,9 +162,9 @@ Real: {2}</target>
         <note></note>
       </trans-unit>
       <trans-unit id="EndsWithFail">
-        <source>String '{0}' does not end with string '{1}'. {2}.</source>
-        <target state="translated">A cadeia de caracteres '{0}' não termina com a cadeia de caracteres '{1}'. {2}.</target>
-        <note></note>
+        <source>String '{0}' does not end with string '{1}'. {2}</source>
+        <target state="translated">A cadeia de caracteres “{0}” não termina com a cadeia de caracteres “{1}”. {2}</target>
+        <note />
       </trans-unit>
       <trans-unit id="AssertionFailed">
         <source>{0} failed. {1}</source>
@@ -143,7 +183,7 @@ Real: {2}</target>
       </trans-unit>
       <trans-unit id="IsInRangeFail">
         <source>Value '{0}' is not within the expected range [{1}, {2}]. {3}</source>
-        <target state="new">Value '{0}' is not within the expected range [{1}, {2}]. {3}</target>
+        <target state="translated">O valor '{0}' não está dentro do intervalo esperado [{1}, {2}]. {3}</target>
         <note />
       </trans-unit>
       <trans-unit id="IsInstanceOfFailMsg">
@@ -152,9 +192,9 @@ Real: {2}</target>
         <note></note>
       </trans-unit>
       <trans-unit id="IsMatchFail">
-        <source>String '{0}' does not match pattern '{1}'. {2}.</source>
-        <target state="translated">A cadeia de caracteres '{0}' não corresponde ao padrão '{1}'. {2}.</target>
-        <note></note>
+        <source>String '{0}' does not match pattern '{1}'. {2}</source>
+        <target state="translated">A cadeia de caracteres “{0}” não corresponde ao padrão “{1}”. {2}</target>
+        <note />
       </trans-unit>
       <trans-unit id="IsNotEmptyFailMsg">
         <source>Expected collection to contain any item but it is empty. {0}</source>
@@ -167,14 +207,9 @@ Real: {2}</target>
         <note></note>
       </trans-unit>
       <trans-unit id="IsNotMatchFail">
-        <source>String '{0}' matches pattern '{1}'. {2}.</source>
-        <target state="translated">A cadeia de caracteres '{0}' corresponde ao padrão '{1}'. {2}.</target>
-        <note></note>
-      </trans-unit>
-      <trans-unit id="DoNotUseAssertEquals">
-        <source>Assert.Equals should not be used for Assertions. Please use Assert.AreEqual &amp; overloads instead.</source>
-        <target state="translated">Assert.Equals não deveria ser usado para Declarações. Use Assert.AreEqual e sobrecargas em seu lugar.</target>
-        <note></note>
+        <source>String '{0}' matches pattern '{1}'. {2}</source>
+        <target state="translated">A cadeia de caracteres “{0}” corresponde ao padrão “{1}”. {2}</target>
+        <note />
       </trans-unit>
       <trans-unit id="PrivateAccessorMemberNotFound">
         <source>
@@ -187,7 +222,7 @@ Real: {2}</target>
       ou o membro pode ser particular e definido em uma classe base. Se o último caso for verdadeiro, será necessário passar o tipo
       que define o membro no construtor do PrivateObject.
     </target>
-        <note></note>
+        <note />
       </trans-unit>
       <trans-unit id="PrivateAccessorConstructorNotFound">
         <source>
@@ -200,7 +235,7 @@ Real: {2}</target>
       ou o membro pode ser particular e definido em uma classe base. Se o último caso for verdadeiro, será necessário passar o tipo
       que define o membro para o construtor do PrivateObject.
     </target>
-        <note></note>
+        <note />
       </trans-unit>
       <trans-unit id="NullParameterToAssert">
         <source>The parameter '{0}' is invalid. The value cannot be null. {1}.</source>
@@ -213,9 +248,9 @@ Real: {2}</target>
         <note></note>
       </trans-unit>
       <trans-unit id="StartsWithFail">
-        <source>String '{0}' does not start with string '{1}'. {2}.</source>
-        <target state="translated">A cadeia de caracteres '{0}' não começa com a cadeia de caracteres '{1}'. {2}.</target>
-        <note></note>
+        <source>String '{0}' does not start with string '{1}'. {2}</source>
+        <target state="translated">A cadeia de caracteres “{0}” não começa com a cadeia de caracteres “{1}”. {2}</target>
+        <note />
       </trans-unit>
       <trans-unit id="InvalidPropertyType">
         <source>The property {0} has type {1}; expected type {2}.</source>
@@ -315,6 +350,66 @@ Real: {2}</target>
       - {1} fully qualified class name like "Microsoft.UI.Xaml.Application"
     </note>
       </trans-unit>
+      <trans-unit id="IsGreaterThanFailMsg">
+        <source>Actual value &lt;{2}&gt; is not greater than expected value &lt;{1}&gt;. {0}</source>
+        <target state="translated">O valor &lt;{2}&gt; real não é maior que o valor esperado &lt;{1}&gt;. {0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="IsGreaterThanOrEqualToFailMsg">
+        <source>Actual value &lt;{2}&gt; is not greater than or equal to expected value &lt;{1}&gt;. {0}</source>
+        <target state="translated">O valor &lt;{2}&gt; real não é maior ou igual ao valor esperado &lt;{1}&gt;. {0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="IsLessThanFailMsg">
+        <source>Actual value &lt;{2}&gt; is not less than expected value &lt;{1}&gt;. {0}</source>
+        <target state="translated">O valor &lt;{2}&gt; real não é menor que o valor esperado &lt;{1}&gt;. {0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="IsLessThanOrEqualToFailMsg">
+        <source>Actual value &lt;{2}&gt; is not less than or equal to expected value &lt;{1}&gt;. {0}</source>
+        <target state="translated">O valor &lt;{2}&gt; real não é menor ou igual ao valor esperado &lt;{1}&gt;. {0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="IsPositiveFailMsg">
+        <source>Expected value &lt;{1}&gt; to be positive. {0}</source>
+        <target state="translated">O valor &lt;{1}&gt; esperado deve ser positivo. {0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="IsNegativeFailMsg">
+        <source>Expected value &lt;{1}&gt; to be negative. {0}</source>
+        <target state="translated">O valor &lt;{1}&gt; esperado deve ser negativo. {0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseAssertEquals">
+        <source>Assert.Equals should not be used for Assertions. Please use Assert.AreEqual &amp; overloads instead.</source>
+        <target state="translated">Assert.Equals não deveria ser usado para Declarações. Use Assert.AreEqual e sobrecargas em seu lugar.</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseAssertReferenceEquals">
+        <source>Assert.ReferenceEquals should not be used for Assertions. Please use Assert.AreSame &amp; overloads instead.</source>
+        <target state="translated">Assert.ReferenceEquals não deve ser usado com as Declarações. Em vez disso, use Assert.AreSame e as sobrecargas.</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseStringAssertEquals">
+        <source>StringAssert.Equals should not be used for Assertions. Please use StringAssert methods or Assert.AreEqual &amp; overloads instead.</source>
+        <target state="translated">StringAssert.Equals não deve ser usado com as Declarações. Em vez disso, use os métodos StringAssert ou Assert.AreEqual e as sobrecargas.</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseStringAssertReferenceEquals">
+        <source>StringAssert.ReferenceEquals should not be used for Assertions. Please use StringAssert methods or Assert.AreSame &amp; overloads instead.</source>
+        <target state="translated">StringAssert.ReferenceEquals não deve ser usado com as Declarações. Em vez disso, use os métodos StringAssert ou Assert.AreSame e as sobrecargas.</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseCollectionAssertEquals">
+        <source>CollectionAssert.Equals should not be used for Assertions. Please use CollectionAssert.AreEqual &amp; overloads instead.</source>
+        <target state="translated">CollectionAssert.Equals não deve ser usado com as Declarações. Em vez disso, use CollectionAssert.AreEqual e as sobrecargas.</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseCollectionAssertReferenceEquals">
+        <source>CollectionAssert.ReferenceEquals should not be used for Assertions. Please use CollectionAssert methods or Assert.AreSame &amp; overloads instead.</source>
+        <target state="translated">CollectionAssert.ReferenceEquals não deve ser usado com as Declarações. Em vez disso, use os métodos CollectionAssert ou Assert.AreSame e as sobrecargas.</target>
+        <note></note>
+      </trans-unit>
     </body>
   </file>
 </xliff>
\ No newline at end of file
---FILE---
@@ -82,11 +82,51 @@
         <target state="translated">Строка "{0}" не содержит строку "{1}". {2}.</target>
         <note></note>
       </trans-unit>
+      <trans-unit id="ContainsItemFailMsg">
+        <source>Expected collection to contain the specified item. {0}</source>
+        <target state="translated">Ожидалось, что коллекция будет содержать указанный элемент. {0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="ContainsPredicateFailMsg">
+        <source>Expected at least one item to match the predicate. {0}</source>
+        <target state="translated">Ожидался по крайней мере один элемент, соответствующий предикату. {0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="ContainsSingleFailMsg">
+        <source>Expected collection to contain exactly one element but found {1} element(s). {0}</source>
+        <target state="translated">Ожидалось, что коллекция будет содержать ровно один элемент, но найдено элементов: {1}. {0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="ContainsSingleMatchFailMsg">
+        <source>Expected exactly one item to match the predicate but found {1} item(s). {0}</source>
+        <target state="translated">Ожидался ровно один элемент, соответствующий предикату, но найдено элементов: {1}. {0}</target>
+        <note />
+      </trans-unit>
       <trans-unit id="DoesNotContainFail">
         <source>String '{0}' does contain string '{1}'. {2}.</source>
         <target state="translated">Строка "{0}" не содержит строку "{1}". {2}.</target>
         <note />
       </trans-unit>
+      <trans-unit id="DoesNotContainItemFailMsg">
+        <source>Expected collection to not contain the specified item. {0}</source>
+        <target state="translated">Ожидалось, что коллекция не будет содержать указанный элемент. {0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="DoesNotContainPredicateFailMsg">
+        <source>Expected no items to match the predicate. {0}</source>
+        <target state="translated">Ожидалось, что ни один элемент не будет соответствовать предикату. {0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="DoesNotEndWithFail">
+        <source>String '{0}' ends with string '{1}'. {2}</source>
+        <target state="translated">Строка "{0}" заканчивается строкой "{1}". {2}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="DoesNotStartWithFail">
+        <source>String '{0}' starts with string '{1}'. {2}</source>
+        <target state="translated">Строка "{0}" начинается со строки "{1}". {2}</target>
+        <note />
+      </trans-unit>
       <trans-unit id="DynamicDataInvalidMethodLayout">
         <source>Dynamic data method '{0}' should be static, parameterless and non-generic.</source>
         <target state="translated">Метод динамических данных "{0}" должен быть статическим, не иметь параметров и быть неуниверсальным.</target>
@@ -122,9 +162,9 @@ Actual: {2}</source>
         <note></note>
       </trans-unit>
       <trans-unit id="EndsWithFail">
-        <source>String '{0}' does not end with string '{1}'. {2}.</source>
-        <target state="translated">Строка "{0}" не оканчивается строкой "{1}". {2}.</target>
-        <note></note>
+        <source>String '{0}' does not end with string '{1}'. {2}</source>
+        <target state="translated">Строка "{0}" не заканчивается строкой "{1}". {2}</target>
+        <note />
       </trans-unit>
       <trans-unit id="AssertionFailed">
         <source>{0} failed. {1}</source>
@@ -143,7 +183,7 @@ Actual: {2}</source>
       </trans-unit>
       <trans-unit id="IsInRangeFail">
         <source>Value '{0}' is not within the expected range [{1}, {2}]. {3}</source>
-        <target state="new">Value '{0}' is not within the expected range [{1}, {2}]. {3}</target>
+        <target state="translated">Значение "{0}" не находится в пределах ожидаемого диапазона [{1}, {2}]. {3}</target>
         <note />
       </trans-unit>
       <trans-unit id="IsInstanceOfFailMsg">
@@ -152,9 +192,9 @@ Actual: {2}</source>
         <note></note>
       </trans-unit>
       <trans-unit id="IsMatchFail">
-        <source>String '{0}' does not match pattern '{1}'. {2}.</source>
-        <target state="translated">Строка "{0}" не соответствует шаблону "{1}". {2}.</target>
-        <note></note>
+        <source>String '{0}' does not match pattern '{1}'. {2}</source>
+        <target state="translated">Строка "{0}" не соответствует шаблону "{1}". {2}</target>
+        <note />
       </trans-unit>
       <trans-unit id="IsNotEmptyFailMsg">
         <source>Expected collection to contain any item but it is empty. {0}</source>
@@ -167,14 +207,9 @@ Actual: {2}</source>
         <note></note>
       </trans-unit>
       <trans-unit id="IsNotMatchFail">
-        <source>String '{0}' matches pattern '{1}'. {2}.</source>
-        <target state="translated">Строка "{0}" соответствует шаблону "{1}". {2}.</target>
-        <note></note>
-      </trans-unit>
-      <trans-unit id="DoNotUseAssertEquals">
-        <source>Assert.Equals should not be used for Assertions. Please use Assert.AreEqual &amp; overloads instead.</source>
-        <target state="translated">Нельзя использовать Assert.Equals для Assertions. Вместо этого используйте Assert.AreEqual и перегрузки.</target>
-        <note></note>
+        <source>String '{0}' matches pattern '{1}'. {2}</source>
+        <target state="translated">Строка "{0}" соответствует шаблону "{1}". {2}</target>
+        <note />
       </trans-unit>
       <trans-unit id="PrivateAccessorMemberNotFound">
         <source>
@@ -187,7 +222,7 @@ Actual: {2}</source>
       либо член является закрытым и определенным на основе базового класса. Если справедливо последнее, то 
       необходимо передать тип, определяющий член, в конструктор для PrivateObject.
     </target>
-        <note></note>
+        <note />
       </trans-unit>
       <trans-unit id="PrivateAccessorConstructorNotFound">
         <source>
@@ -200,7 +235,7 @@ Actual: {2}</source>
       метод доступа либо член является закрытым и определенным на основе базового класса. Если 
       справедливо последнее, то необходимо передать тип, определяющий член, в конструктор для PrivateObject.
     </target>
-        <note></note>
+        <note />
       </trans-unit>
       <trans-unit id="NullParameterToAssert">
         <source>The parameter '{0}' is invalid. The value cannot be null. {1}.</source>
@@ -213,9 +248,9 @@ Actual: {2}</source>
         <note></note>
       </trans-unit>
       <trans-unit id="StartsWithFail">
-        <source>String '{0}' does not start with string '{1}'. {2}.</source>
-        <target state="translated">Строка "{0}" не начинается со строки "{1}". {2}.</target>
-        <note></note>
+        <source>String '{0}' does not start with string '{1}'. {2}</source>
+        <target state="translated">Строка "{0}" не начинается со строки "{1}". {2}</target>
+        <note />
       </trans-unit>
       <trans-unit id="InvalidPropertyType">
         <source>The property {0} has type {1}; expected type {2}.</source>
@@ -315,6 +350,66 @@ Actual: {2}</source>
       - {1} fully qualified class name like "Microsoft.UI.Xaml.Application"
     </note>
       </trans-unit>
+      <trans-unit id="IsGreaterThanFailMsg">
+        <source>Actual value &lt;{2}&gt; is not greater than expected value &lt;{1}&gt;. {0}</source>
+        <target state="translated">Действительное значение &lt;{2}&gt; не больше ожидаемого значения &lt;{1}&gt;. {0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="IsGreaterThanOrEqualToFailMsg">
+        <source>Actual value &lt;{2}&gt; is not greater than or equal to expected value &lt;{1}&gt;. {0}</source>
+        <target state="translated">Действительное значение &lt;{2}&gt; не больше или не равно ожидаемому значению &lt;{1}&gt;. {0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="IsLessThanFailMsg">
+        <source>Actual value &lt;{2}&gt; is not less than expected value &lt;{1}&gt;. {0}</source>
+        <target state="translated">Действительное значение &lt;{2}&gt; не меньше ожидаемого значения &lt;{1}&gt;. {0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="IsLessThanOrEqualToFailMsg">
+        <source>Actual value &lt;{2}&gt; is not less than or equal to expected value &lt;{1}&gt;. {0}</source>
+        <target state="translated">Действительное значение &lt;{2}&gt; не меньше или не равно ожидаемому значению &lt;{1}&gt;. {0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="IsPositiveFailMsg">
+        <source>Expected value &lt;{1}&gt; to be positive. {0}</source>
+        <target state="translated">Ожидалось, что значение &lt;{1}&gt; будет положительным. {0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="IsNegativeFailMsg">
+        <source>Expected value &lt;{1}&gt; to be negative. {0}</source>
+        <target state="translated">Ожидалось, что значение &lt;{1}&gt; будет отрицательным. {0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseAssertEquals">
+        <source>Assert.Equals should not be used for Assertions. Please use Assert.AreEqual &amp; overloads instead.</source>
+        <target state="translated">Нельзя использовать Assert.Equals для Assertions. Вместо этого используйте Assert.AreEqual и перегрузки.</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseAssertReferenceEquals">
+        <source>Assert.ReferenceEquals should not be used for Assertions. Please use Assert.AreSame &amp; overloads instead.</source>
+        <target state="translated">Нельзя использовать Assert.ReferenceEquals для Assertions. Вместо этого используйте Assert.AreSame и перегрузки.</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseStringAssertEquals">
+        <source>StringAssert.Equals should not be used for Assertions. Please use StringAssert methods or Assert.AreEqual &amp; overloads instead.</source>
+        <target state="translated">Нельзя использовать StringAssert.Equals для Assertions. Вместо этого используйте методы StringAssert или Assert.AreEqual и перегрузки.</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseStringAssertReferenceEquals">
+        <source>StringAssert.ReferenceEquals should not be used for Assertions. Please use StringAssert methods or Assert.AreSame &amp; overloads instead.</source>
+        <target state="translated">Нельзя использовать StringAssert.ReferenceEquals для Assertions. Вместо этого используйте методы StringAssert или Assert.AreSame и перегрузки.</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseCollectionAssertEquals">
+        <source>CollectionAssert.Equals should not be used for Assertions. Please use CollectionAssert.AreEqual &amp; overloads instead.</source>
+        <target state="translated">Нельзя использовать CollectionAssert.Equals для Assertions. Вместо этого используйте CollectionAssert.AreEqual и перегрузки.</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseCollectionAssertReferenceEquals">
+        <source>CollectionAssert.ReferenceEquals should not be used for Assertions. Please use CollectionAssert methods or Assert.AreSame &amp; overloads instead.</source>
+        <target state="translated">Нельзя использовать CollectionAssert.ReferenceEquals для Assertions. Вместо этого используйте методы CollectionAssert или Assert.AreSame и перегрузки.</target>
+        <note></note>
+      </trans-unit>
     </body>
   </file>
 </xliff>
\ No newline at end of file
---FILE---
@@ -82,11 +82,51 @@
         <target state="translated">'{0}' dizesi, '{1}' dizesini içermiyor. {2}.</target>
         <note></note>
       </trans-unit>
+      <trans-unit id="ContainsItemFailMsg">
+        <source>Expected collection to contain the specified item. {0}</source>
+        <target state="translated">Koleksiyonun belirtilen öğeyi içermesi bekleniyordu. {0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="ContainsPredicateFailMsg">
+        <source>Expected at least one item to match the predicate. {0}</source>
+        <target state="translated">En az bir öğenin koşulla eşleşmesi bekleniyordu. {0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="ContainsSingleFailMsg">
+        <source>Expected collection to contain exactly one element but found {1} element(s). {0}</source>
+        <target state="translated">Beklenen koleksiyonun tam olarak bir öğe içermesi beklenirken, {1} öğe bulundu. {0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="ContainsSingleMatchFailMsg">
+        <source>Expected exactly one item to match the predicate but found {1} item(s). {0}</source>
+        <target state="translated">Özellikle bir öğenin koşulla eşleşmesi beklenirken {1} öğe bulundu. {0}</target>
+        <note />
+      </trans-unit>
       <trans-unit id="DoesNotContainFail">
         <source>String '{0}' does contain string '{1}'. {2}.</source>
         <target state="translated">'{0}' dizesi, '{1}' dizesini içermiyor. {2}.</target>
         <note />
       </trans-unit>
+      <trans-unit id="DoesNotContainItemFailMsg">
+        <source>Expected collection to not contain the specified item. {0}</source>
+        <target state="translated">Koleksiyonun belirtilen öğeyi içermemesi bekleniyordu. {0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="DoesNotContainPredicateFailMsg">
+        <source>Expected no items to match the predicate. {0}</source>
+        <target state="translated">Hiçbir öğenin koşulla eşleşmesi beklenmiyordu. {0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="DoesNotEndWithFail">
+        <source>String '{0}' ends with string '{1}'. {2}</source>
+        <target state="translated">'{0}' dizesi '{1}' dizesi ile bitiyor. {2}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="DoesNotStartWithFail">
+        <source>String '{0}' starts with string '{1}'. {2}</source>
+        <target state="translated">'{0}' dizesi '{1}' dizesi ile başlıyor. {2}</target>
+        <note />
+      </trans-unit>
       <trans-unit id="DynamicDataInvalidMethodLayout">
         <source>Dynamic data method '{0}' should be static, parameterless and non-generic.</source>
         <target state="translated">'{0}' dinamik veri yöntemi statik ve parametresiz olmalı ve genel olmamalıdır.</target>
@@ -122,9 +162,9 @@ Gerçekte olan: {2}</target>
         <note></note>
       </trans-unit>
       <trans-unit id="EndsWithFail">
-        <source>String '{0}' does not end with string '{1}'. {2}.</source>
-        <target state="translated">'{0}' dizesi, '{1}' dizesi ile sonlanmıyor. {2}.</target>
-        <note></note>
+        <source>String '{0}' does not end with string '{1}'. {2}</source>
+        <target state="translated">'{0}' dizesi, '{1}' dizesi ile sonlanmıyor. {2}</target>
+        <note />
       </trans-unit>
       <trans-unit id="AssertionFailed">
         <source>{0} failed. {1}</source>
@@ -143,7 +183,7 @@ Gerçekte olan: {2}</target>
       </trans-unit>
       <trans-unit id="IsInRangeFail">
         <source>Value '{0}' is not within the expected range [{1}, {2}]. {3}</source>
-        <target state="new">Value '{0}' is not within the expected range [{1}, {2}]. {3}</target>
+        <target state="translated">'{0}' değeri beklenen aralıkta [{1}, {2}] değil. {3}</target>
         <note />
       </trans-unit>
       <trans-unit id="IsInstanceOfFailMsg">
@@ -152,9 +192,9 @@ Gerçekte olan: {2}</target>
         <note></note>
       </trans-unit>
       <trans-unit id="IsMatchFail">
-        <source>String '{0}' does not match pattern '{1}'. {2}.</source>
-        <target state="translated">'{0}' dizesi, '{1}' deseni ile eşleşmiyor. {2}.</target>
-        <note></note>
+        <source>String '{0}' does not match pattern '{1}'. {2}</source>
+        <target state="translated">'{0}' dizesi, '{1}' deseni ile eşleşmiyor. {2}</target>
+        <note />
       </trans-unit>
       <trans-unit id="IsNotEmptyFailMsg">
         <source>Expected collection to contain any item but it is empty. {0}</source>
@@ -167,14 +207,9 @@ Gerçekte olan: {2}</target>
         <note></note>
       </trans-unit>
       <trans-unit id="IsNotMatchFail">
-        <source>String '{0}' matches pattern '{1}'. {2}.</source>
-        <target state="translated">'{0}' dizesi, '{1}' deseni ile eşleşiyor. {2}.</target>
-        <note></note>
-      </trans-unit>
-      <trans-unit id="DoNotUseAssertEquals">
-        <source>Assert.Equals should not be used for Assertions. Please use Assert.AreEqual &amp; overloads instead.</source>
-        <target state="translated">Assert.Equals, Onaylama için kullanılmamalı. Lütfen yerine Assert.AreEqual &amp; aşırı yüklemeleri kullanın.</target>
-        <note></note>
+        <source>String '{0}' matches pattern '{1}'. {2}</source>
+        <target state="translated">'{0}' dizesi, '{1}' deseni ile eşleşiyor. {2}</target>
+        <note />
       </trans-unit>
       <trans-unit id="PrivateAccessorMemberNotFound">
         <source>
@@ -187,7 +222,7 @@ Gerçekte olan: {2}</target>
       veya üye, özel olabilir ve temel sınıfta tanımlı olabilir. Eğer ikincisi doğru ise, türü geçirmeniz gerekir;
       bu tür PrivateObject'in oluşturucusunda üyeyi tanımlar.
     </target>
-        <note></note>
+        <note />
       </trans-unit>
       <trans-unit id="PrivateAccessorConstructorNotFound">
         <source>
@@ -200,7 +235,7 @@ Gerçekte olan: {2}</target>
       veya üye, özel olabilir ve temel sınıfta tanımlı olabilir. Eğer ikincisi doğru ise, türü geçirmeniz gerekir;
       bu tür, PrivateObject'in oluşturucusunda üyeyi tanımlar.
     </target>
-        <note></note>
+        <note />
       </trans-unit>
       <trans-unit id="NullParameterToAssert">
         <source>The parameter '{0}' is invalid. The value cannot be null. {1}.</source>
@@ -213,9 +248,9 @@ Gerçekte olan: {2}</target>
         <note></note>
       </trans-unit>
       <trans-unit id="StartsWithFail">
-        <source>String '{0}' does not start with string '{1}'. {2}.</source>
-        <target state="translated">'{0}' dizesi, '{1}' dizesi ile başlamıyor. {2}.</target>
-        <note></note>
+        <source>String '{0}' does not start with string '{1}'. {2}</source>
+        <target state="translated">'{0}' dizesi, '{1}' dizesi ile başlamıyor. {2}</target>
+        <note />
       </trans-unit>
       <trans-unit id="InvalidPropertyType">
         <source>The property {0} has type {1}; expected type {2}.</source>
@@ -315,6 +350,66 @@ Gerçekte olan: {2}</target>
       - {1} fully qualified class name like "Microsoft.UI.Xaml.Application"
     </note>
       </trans-unit>
+      <trans-unit id="IsGreaterThanFailMsg">
+        <source>Actual value &lt;{2}&gt; is not greater than expected value &lt;{1}&gt;. {0}</source>
+        <target state="translated">Geçerli &lt;{2}&gt; değeri, beklenen &lt;{1}&gt; değerinden daha büyük değil. {0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="IsGreaterThanOrEqualToFailMsg">
+        <source>Actual value &lt;{2}&gt; is not greater than or equal to expected value &lt;{1}&gt;. {0}</source>
+        <target state="translated">Geçerli &lt;{2}&gt; değeri, beklenen &lt;{1}&gt; değerinden büyük veya bu değere eşit değil. {0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="IsLessThanFailMsg">
+        <source>Actual value &lt;{2}&gt; is not less than expected value &lt;{1}&gt;. {0}</source>
+        <target state="translated">Geçerli &lt;{2}&gt; değeri, beklenen &lt;{1}&gt; değerinden daha küçük değil. {0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="IsLessThanOrEqualToFailMsg">
+        <source>Actual value &lt;{2}&gt; is not less than or equal to expected value &lt;{1}&gt;. {0}</source>
+        <target state="translated">Geçerli &lt;{2}&gt; değeri, beklenen &lt;{1}&gt; değerinden küçük veya bu değere eşit değil. {0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="IsPositiveFailMsg">
+        <source>Expected value &lt;{1}&gt; to be positive. {0}</source>
+        <target state="translated">Beklenen &lt;{1}&gt; değeri pozitif olmalıdır. {0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="IsNegativeFailMsg">
+        <source>Expected value &lt;{1}&gt; to be negative. {0}</source>
+        <target state="translated">Beklenen &lt;{1}&gt; değeri negatif olmalıdır. {0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseAssertEquals">
+        <source>Assert.Equals should not be used for Assertions. Please use Assert.AreEqual &amp; overloads instead.</source>
+        <target state="translated">Assert.Equals, Onaylama için kullanılmamalı. Lütfen yerine Assert.AreEqual &amp; aşırı yüklemeleri kullanın.</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseAssertReferenceEquals">
+        <source>Assert.ReferenceEquals should not be used for Assertions. Please use Assert.AreSame &amp; overloads instead.</source>
+        <target state="translated">Assert.ReferenceEquals, Onaylama için kullanılmamalı. Lütfen yerine Assert.AreSame &amp; aşırı yüklemeleri kullanın.</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseStringAssertEquals">
+        <source>StringAssert.Equals should not be used for Assertions. Please use StringAssert methods or Assert.AreEqual &amp; overloads instead.</source>
+        <target state="translated">StringAssert.Equals, Onaylama için kullanılmamalı. Lütfen bunun yerine StringAssert yöntemlerini veya Assert.AreEqual &amp; aşırı yüklemelerini kullanın.</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseStringAssertReferenceEquals">
+        <source>StringAssert.ReferenceEquals should not be used for Assertions. Please use StringAssert methods or Assert.AreSame &amp; overloads instead.</source>
+        <target state="translated">StringAssert.ReferenceEquals, Onaylama için kullanılmamalı. Lütfen bunun yerine StringAssert yöntemlerini veya Assert.AreSame &amp; aşırı yüklemelerini kullanın.</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseCollectionAssertEquals">
+        <source>CollectionAssert.Equals should not be used for Assertions. Please use CollectionAssert.AreEqual &amp; overloads instead.</source>
+        <target state="translated">CollectionAssert.Equals, Onaylama için kullanılmamalı. Lütfen yerine CollectionAssert.AreEqual &amp; aşırı yüklemeleri kullanın.</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseCollectionAssertReferenceEquals">
+        <source>CollectionAssert.ReferenceEquals should not be used for Assertions. Please use CollectionAssert methods or Assert.AreSame &amp; overloads instead.</source>
+        <target state="translated">CollectionAssert.ReferenceEquals, Onaylama için kullanılmamalı. Lütfen bunun yerine CollectionAssert yöntemlerini veya Assert.AreSame &amp; aşırı yüklemelerini kullanın.</target>
+        <note></note>
+      </trans-unit>
     </body>
   </file>
 </xliff>
\ No newline at end of file
---FILE---
@@ -82,11 +82,51 @@
         <target state="translated">字符串“{0}”不包含字符串“{1}”。{2}。</target>
         <note></note>
       </trans-unit>
+      <trans-unit id="ContainsItemFailMsg">
+        <source>Expected collection to contain the specified item. {0}</source>
+        <target state="translated">预期集合包含指定项。{0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="ContainsPredicateFailMsg">
+        <source>Expected at least one item to match the predicate. {0}</source>
+        <target state="translated">应至少有一项与谓词匹配。{0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="ContainsSingleFailMsg">
+        <source>Expected collection to contain exactly one element but found {1} element(s). {0}</source>
+        <target state="translated">预期集合仅包含一个元素，但找到 {1} 个元素。{0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="ContainsSingleMatchFailMsg">
+        <source>Expected exactly one item to match the predicate but found {1} item(s). {0}</source>
+        <target state="translated">应恰好只有一项与谓词匹配，但找到 {1} 项。{0}</target>
+        <note />
+      </trans-unit>
       <trans-unit id="DoesNotContainFail">
         <source>String '{0}' does contain string '{1}'. {2}.</source>
         <target state="translated">字符串“{0}”确实包含字符串“{1}”。{2}</target>
         <note />
       </trans-unit>
+      <trans-unit id="DoesNotContainItemFailMsg">
+        <source>Expected collection to not contain the specified item. {0}</source>
+        <target state="translated">预期集合不包含指定项。{0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="DoesNotContainPredicateFailMsg">
+        <source>Expected no items to match the predicate. {0}</source>
+        <target state="translated">预期没有与谓词匹配的项。{0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="DoesNotEndWithFail">
+        <source>String '{0}' ends with string '{1}'. {2}</source>
+        <target state="translated">字符串 '{0}' 以字符串 '{1}'结尾。{2}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="DoesNotStartWithFail">
+        <source>String '{0}' starts with string '{1}'. {2}</source>
+        <target state="translated">字符串 '{0}' 以字符串 '{1}' 开头。{2}</target>
+        <note />
+      </trans-unit>
       <trans-unit id="DynamicDataInvalidMethodLayout">
         <source>Dynamic data method '{0}' should be static, parameterless and non-generic.</source>
         <target state="translated">动态数据方法“{0}”应为静态、无参数和非泛型。</target>
@@ -122,9 +162,9 @@ Actual: {2}</source>
         <note></note>
       </trans-unit>
       <trans-unit id="EndsWithFail">
-        <source>String '{0}' does not end with string '{1}'. {2}.</source>
-        <target state="translated">字符串“{0}”不以字符串“{1}”结尾。{2}。</target>
-        <note></note>
+        <source>String '{0}' does not end with string '{1}'. {2}</source>
+        <target state="translated">字符串 '{0}' 不以字符串 '{1}' 结尾。{2}</target>
+        <note />
       </trans-unit>
       <trans-unit id="AssertionFailed">
         <source>{0} failed. {1}</source>
@@ -143,7 +183,7 @@ Actual: {2}</source>
       </trans-unit>
       <trans-unit id="IsInRangeFail">
         <source>Value '{0}' is not within the expected range [{1}, {2}]. {3}</source>
-        <target state="new">Value '{0}' is not within the expected range [{1}, {2}]. {3}</target>
+        <target state="translated">值“{0}”不在预期范围 [{1}, {2}] 内。{3}</target>
         <note />
       </trans-unit>
       <trans-unit id="IsInstanceOfFailMsg">
@@ -152,9 +192,9 @@ Actual: {2}</source>
         <note></note>
       </trans-unit>
       <trans-unit id="IsMatchFail">
-        <source>String '{0}' does not match pattern '{1}'. {2}.</source>
-        <target state="translated">字符串“{0}”与模式“{1}”不匹配。{2}。</target>
-        <note></note>
+        <source>String '{0}' does not match pattern '{1}'. {2}</source>
+        <target state="translated">字符串 '{0}' 与模式 '{1}' 不匹配。{2}</target>
+        <note />
       </trans-unit>
       <trans-unit id="IsNotEmptyFailMsg">
         <source>Expected collection to contain any item but it is empty. {0}</source>
@@ -167,14 +207,9 @@ Actual: {2}</source>
         <note></note>
       </trans-unit>
       <trans-unit id="IsNotMatchFail">
-        <source>String '{0}' matches pattern '{1}'. {2}.</source>
-        <target state="translated">字符串“{0}”与模式“{1}”匹配。{2}。</target>
-        <note></note>
-      </trans-unit>
-      <trans-unit id="DoNotUseAssertEquals">
-        <source>Assert.Equals should not be used for Assertions. Please use Assert.AreEqual &amp; overloads instead.</source>
-        <target state="translated">Assert.Equals 不应用于断言。请改用 Assert.AreEqual 和重载。</target>
-        <note></note>
+        <source>String '{0}' matches pattern '{1}'. {2}</source>
+        <target state="translated">字符串 '{0}' 与模式 '{1}' 匹配。{2}</target>
+        <note />
       </trans-unit>
       <trans-unit id="PrivateAccessorMemberNotFound">
         <source>
@@ -187,7 +222,7 @@ Actual: {2}</source>
       或者该成员可能是私有成员并且是在基类上定义的。如果属于后一种情况，则需要将定义
       该成员的类型传递到 PrivateObject 的构造函数中。
     </target>
-        <note></note>
+        <note />
       </trans-unit>
       <trans-unit id="PrivateAccessorConstructorNotFound">
         <source>
@@ -200,7 +235,7 @@ Actual: {2}</source>
       或者该成员可能是私有成员并且是在基类上定义的。如果属于后一种情况，则需要将定义
       该成员的类型传递到 PrivateObject 的构造函数。
     </target>
-        <note></note>
+        <note />
       </trans-unit>
       <trans-unit id="NullParameterToAssert">
         <source>The parameter '{0}' is invalid. The value cannot be null. {1}.</source>
@@ -213,9 +248,9 @@ Actual: {2}</source>
         <note></note>
       </trans-unit>
       <trans-unit id="StartsWithFail">
-        <source>String '{0}' does not start with string '{1}'. {2}.</source>
-        <target state="translated">字符串“{0}”没有以字符串“{1}”开头。{2}。</target>
-        <note></note>
+        <source>String '{0}' does not start with string '{1}'. {2}</source>
+        <target state="translated">字符串 '{0}' 不以字符串 '{1}' 开头。{2}</target>
+        <note />
       </trans-unit>
       <trans-unit id="InvalidPropertyType">
         <source>The property {0} has type {1}; expected type {2}.</source>
@@ -315,6 +350,66 @@ Actual: {2}</source>
       - {1} fully qualified class name like "Microsoft.UI.Xaml.Application"
     </note>
       </trans-unit>
+      <trans-unit id="IsGreaterThanFailMsg">
+        <source>Actual value &lt;{2}&gt; is not greater than expected value &lt;{1}&gt;. {0}</source>
+        <target state="translated">实际值 &lt;{2}&gt; 不大于预期值 &lt;{1}&gt;。{0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="IsGreaterThanOrEqualToFailMsg">
+        <source>Actual value &lt;{2}&gt; is not greater than or equal to expected value &lt;{1}&gt;. {0}</source>
+        <target state="translated">实际值 &lt;{2}&gt; 不大于或等于预期值 &lt;{1}&gt;。{0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="IsLessThanFailMsg">
+        <source>Actual value &lt;{2}&gt; is not less than expected value &lt;{1}&gt;. {0}</source>
+        <target state="translated">实际值 &lt;{2}&gt; 不小于预期值 &lt;{1}&gt;。{0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="IsLessThanOrEqualToFailMsg">
+        <source>Actual value &lt;{2}&gt; is not less than or equal to expected value &lt;{1}&gt;. {0}</source>
+        <target state="translated">实际值 &lt;{2}&gt; 不小于或等于预期值 &lt;{1}&gt;。{0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="IsPositiveFailMsg">
+        <source>Expected value &lt;{1}&gt; to be positive. {0}</source>
+        <target state="translated">预期值 &lt;{1}&gt; 为正值。{0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="IsNegativeFailMsg">
+        <source>Expected value &lt;{1}&gt; to be negative. {0}</source>
+        <target state="translated">预期值 &lt;{1}&gt; 为负值。{0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseAssertEquals">
+        <source>Assert.Equals should not be used for Assertions. Please use Assert.AreEqual &amp; overloads instead.</source>
+        <target state="translated">Assert.Equals 不应用于断言。请改用 Assert.AreEqual 和重载。</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseAssertReferenceEquals">
+        <source>Assert.ReferenceEquals should not be used for Assertions. Please use Assert.AreSame &amp; overloads instead.</source>
+        <target state="translated">Assert.ReferenceEquals 不应用于断言。请改用 Assert.AreSame 和重载。</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseStringAssertEquals">
+        <source>StringAssert.Equals should not be used for Assertions. Please use StringAssert methods or Assert.AreEqual &amp; overloads instead.</source>
+        <target state="translated">StringAssert.Equals 不应用于断言。请改用 StringAssert 方法或 Assert.AreEqual 和重载。</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseStringAssertReferenceEquals">
+        <source>StringAssert.ReferenceEquals should not be used for Assertions. Please use StringAssert methods or Assert.AreSame &amp; overloads instead.</source>
+        <target state="translated">StringAssert.ReferenceEquals 不应用于断言。请改用 StringAssert 方法或 Assert.AreSame 和重载。</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseCollectionAssertEquals">
+        <source>CollectionAssert.Equals should not be used for Assertions. Please use CollectionAssert.AreEqual &amp; overloads instead.</source>
+        <target state="translated">CollectionAssert.Equals 不应用于断言。请改用 CollectionAssert.AreEqual 和重载。</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseCollectionAssertReferenceEquals">
+        <source>CollectionAssert.ReferenceEquals should not be used for Assertions. Please use CollectionAssert methods or Assert.AreSame &amp; overloads instead.</source>
+        <target state="translated">CollectionAssert.ReferenceEquals 不应用于断言。请改用 CollectionAssert 方法或 Assert.AreSame 和重载。</target>
+        <note></note>
+      </trans-unit>
     </body>
   </file>
 </xliff>
\ No newline at end of file
---FILE---
@@ -82,11 +82,51 @@
         <target state="translated">字串 '{0}' 未包含字串 '{1}'。{2}。</target>
         <note></note>
       </trans-unit>
+      <trans-unit id="ContainsItemFailMsg">
+        <source>Expected collection to contain the specified item. {0}</source>
+        <target state="translated">預期集合包含指定的項目。{0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="ContainsPredicateFailMsg">
+        <source>Expected at least one item to match the predicate. {0}</source>
+        <target state="translated">必須至少有一個項目符合述詞。{0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="ContainsSingleFailMsg">
+        <source>Expected collection to contain exactly one element but found {1} element(s). {0}</source>
+        <target state="translated">預期集合應僅包含一個元素，但發現 {1} 個元素。{0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="ContainsSingleMatchFailMsg">
+        <source>Expected exactly one item to match the predicate but found {1} item(s). {0}</source>
+        <target state="translated">預期只有一個項目符合述詞，但找到 {1} 個項目。{0}</target>
+        <note />
+      </trans-unit>
       <trans-unit id="DoesNotContainFail">
         <source>String '{0}' does contain string '{1}'. {2}.</source>
         <target state="translated">字串 '{0}' 有包含字串 '{1}'。{2}。</target>
         <note />
       </trans-unit>
+      <trans-unit id="DoesNotContainItemFailMsg">
+        <source>Expected collection to not contain the specified item. {0}</source>
+        <target state="translated">預期集合不包含指定的項目。{0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="DoesNotContainPredicateFailMsg">
+        <source>Expected no items to match the predicate. {0}</source>
+        <target state="translated">預期沒有任何項目符合述詞。{0}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="DoesNotEndWithFail">
+        <source>String '{0}' ends with string '{1}'. {2}</source>
+        <target state="translated">字串 '{0}' 以字串 '{1}' 結尾。{2}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="DoesNotStartWithFail">
+        <source>String '{0}' starts with string '{1}'. {2}</source>
+        <target state="translated">字串 '{0}' 以字串 '{1}' 開頭。{2}</target>
+        <note />
+      </trans-unit>
       <trans-unit id="DynamicDataInvalidMethodLayout">
         <source>Dynamic data method '{0}' should be static, parameterless and non-generic.</source>
         <target state="translated">動態資料方法 '{0}' 應為靜態、無參數及非泛型。</target>
@@ -122,9 +162,9 @@ Actual: {2}</source>
         <note></note>
       </trans-unit>
       <trans-unit id="EndsWithFail">
-        <source>String '{0}' does not end with string '{1}'. {2}.</source>
-        <target state="translated">字串 '{0}' 不是以字串 '{1}' 結尾。{2}。</target>
-        <note></note>
+        <source>String '{0}' does not end with string '{1}'. {2}</source>
+        <target state="translated">字串 '{0}' 不是以字串 '{1}' 結尾。{2}</target>
+        <note />
       </trans-unit>
       <trans-unit id="AssertionFailed">
         <source>{0} failed. {1}</source>
@@ -143,7 +183,7 @@ Actual: {2}</source>
       </trans-unit>
       <trans-unit id="IsInRangeFail">
         <source>Value '{0}' is not within the expected range [{1}, {2}]. {3}</source>
-        <target state="new">Value '{0}' is not within the expected range [{1}, {2}]. {3}</target>
+        <target state="translated">值 '{0}' 不在預期的範圍 [{1}, {2}] 內。{3}</target>
         <note />
       </trans-unit>
       <trans-unit id="IsInstanceOfFailMsg">
@@ -152,9 +192,9 @@ Actual: {2}</source>
         <note></note>
       </trans-unit>
       <trans-unit id="IsMatchFail">
-        <source>String '{0}' does not match pattern '{1}'. {2}.</source>
-        <target state="translated">字串 '{0}' 與模式 '{1}' 不符。{2}。</target>
-        <note></note>
+        <source>String '{0}' does not match pattern '{1}'. {2}</source>
+        <target state="translated">字串 '{0}' 與模式 '{1}' 不符。{2}</target>
+        <note />
       </trans-unit>
       <trans-unit id="IsNotEmptyFailMsg">
         <source>Expected collection to contain any item but it is empty. {0}</source>
@@ -167,14 +207,9 @@ Actual: {2}</source>
         <note></note>
       </trans-unit>
       <trans-unit id="IsNotMatchFail">
-        <source>String '{0}' matches pattern '{1}'. {2}.</source>
-        <target state="translated">字串 '{0}' 與模式 '{1}' 相符。{2}。</target>
-        <note></note>
-      </trans-unit>
-      <trans-unit id="DoNotUseAssertEquals">
-        <source>Assert.Equals should not be used for Assertions. Please use Assert.AreEqual &amp; overloads instead.</source>
-        <target state="translated">Assert.Equals 不應使用於判斷提示。請改用 Assert.AreEqual 及多載。</target>
-        <note></note>
+        <source>String '{0}' matches pattern '{1}'. {2}</source>
+        <target state="translated">字串 '{0}' 與模式 '{1}' 相符。{2}</target>
+        <note />
       </trans-unit>
       <trans-unit id="PrivateAccessorMemberNotFound">
         <source>
@@ -187,7 +222,7 @@ Actual: {2}</source>
       或者該成員可能為私用，並且定義在基底類別上。如果是後者，
       您必須將定義該成員的類型傳遞至 PrivateObject 的建構函式。
     </target>
-        <note></note>
+        <note />
       </trans-unit>
       <trans-unit id="PrivateAccessorConstructorNotFound">
         <source>
@@ -200,7 +235,7 @@ Actual: {2}</source>
       或者該成員可能為私用，並且定義在基底類別上。如果是後者，您必須
       將定義該成員的類型傳遞至 PrivateObject 的建構函式。
     </target>
-        <note></note>
+        <note />
       </trans-unit>
       <trans-unit id="NullParameterToAssert">
         <source>The parameter '{0}' is invalid. The value cannot be null. {1}.</source>
@@ -213,9 +248,9 @@ Actual: {2}</source>
         <note></note>
       </trans-unit>
       <trans-unit id="StartsWithFail">
-        <source>String '{0}' does not start with string '{1}'. {2}.</source>
-        <target state="translated">字串 '{0}' 不是以字串 '{1}' 開頭。{2}。</target>
-        <note></note>
+        <source>String '{0}' does not start with string '{1}'. {2}</source>
+        <target state="translated">字串 '{0}' 不是以字串 '{1}' 開頭。{2}</target>
+        <note />
       </trans-unit>
       <trans-unit id="InvalidPropertyType">
         <source>The property {0} has type {1}; expected type {2}.</source>
@@ -315,6 +350,66 @@ Actual: {2}</source>
       - {1} fully qualified class name like "Microsoft.UI.Xaml.Application"
     </note>
       </trans-unit>
+      <trans-unit id="IsGreaterThanFailMsg">
+        <source>Actual value &lt;{2}&gt; is not greater than expected value &lt;{1}&gt;. {0}</source>
+        <target state="translated">實際值 &lt;{2}&gt; 不大於預期值 &lt;{1}&gt;。{0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="IsGreaterThanOrEqualToFailMsg">
+        <source>Actual value &lt;{2}&gt; is not greater than or equal to expected value &lt;{1}&gt;. {0}</source>
+        <target state="translated">實際值 &lt;{2}&gt; 不大於或等於預期值 &lt;{1}&gt;。{0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="IsLessThanFailMsg">
+        <source>Actual value &lt;{2}&gt; is not less than expected value &lt;{1}&gt;. {0}</source>
+        <target state="translated">實際值 &lt;{2}&gt; 不小於預期值 &lt;{1}&gt;。{0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="IsLessThanOrEqualToFailMsg">
+        <source>Actual value &lt;{2}&gt; is not less than or equal to expected value &lt;{1}&gt;. {0}</source>
+        <target state="translated">實際值 &lt;{2}&gt; 不小於或等於預期值 &lt;{1}&gt;。{0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="IsPositiveFailMsg">
+        <source>Expected value &lt;{1}&gt; to be positive. {0}</source>
+        <target state="translated">預期值 &lt;{1}&gt; 為正數。{0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="IsNegativeFailMsg">
+        <source>Expected value &lt;{1}&gt; to be negative. {0}</source>
+        <target state="translated">預期值 &lt;{1}&gt; 為負數。{0}</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseAssertEquals">
+        <source>Assert.Equals should not be used for Assertions. Please use Assert.AreEqual &amp; overloads instead.</source>
+        <target state="translated">Assert.Equals 不應使用於判斷提示。請改用 Assert.AreEqual 及多載。</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseAssertReferenceEquals">
+        <source>Assert.ReferenceEquals should not be used for Assertions. Please use Assert.AreSame &amp; overloads instead.</source>
+        <target state="translated">Assert.ReferenceEquals 不應使用於判斷提示。請改用 Assert.AreSame 及多載。</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseStringAssertEquals">
+        <source>StringAssert.Equals should not be used for Assertions. Please use StringAssert methods or Assert.AreEqual &amp; overloads instead.</source>
+        <target state="translated">StringAssert.Equals 不應使用於判斷提示。請改用 StringAssert 方法或 Assert.AreEqual 及其多載。</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseStringAssertReferenceEquals">
+        <source>StringAssert.ReferenceEquals should not be used for Assertions. Please use StringAssert methods or Assert.AreSame &amp; overloads instead.</source>
+        <target state="translated">StringAssert.ReferenceEquals 不應使用於判斷提示。請改用 StringAssert 方法或 Assert.AreSame 及其多載。</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseCollectionAssertEquals">
+        <source>CollectionAssert.Equals should not be used for Assertions. Please use CollectionAssert.AreEqual &amp; overloads instead.</source>
+        <target state="translated">CollectionAssert.Equals 不應使用於判斷提示。請改用 CollectionAssert.AreEqual 及多載。</target>
+        <note></note>
+      </trans-unit>
+      <trans-unit id="DoNotUseCollectionAssertReferenceEquals">
+        <source>CollectionAssert.ReferenceEquals should not be used for Assertions. Please use CollectionAssert methods or Assert.AreSame &amp; overloads instead.</source>
+        <target state="translated">CollectionAssert.ReferenceEquals 不應使用於判斷提示。請改用 CollectionAssert 方法或 Assert.AreSame 及其多載。</target>
+        <note></note>
+      </trans-unit>
     </body>
   </file>
 </xliff>
\ No newline at end of file
---FILE---
@@ -8,7 +8,7 @@
   <PropertyGroup>
     <RootNamespace>Microsoft.VisualStudio.TestTools.UnitTesting</RootNamespace>
     <AssemblyName>Microsoft.VisualStudio.TestPlatform.TestFramework</AssemblyName>
-    <DefineConstants>TRACE</DefineConstants>
+    <DefineConstants>$(DefineConstants);TRACE</DefineConstants>
   </PropertyGroup>
 
   <ItemGroup>
---FILE---
@@ -12,6 +12,7 @@ public class ParameterizedTestTests : AcceptanceTestBase<ParameterizedTestTests.
 {
     private const string DynamicDataAssetName = "DynamicData";
     private const string DataSourceAssetName = "DataSource";
+    private const string DataRowAssetName = "DataRowTests";
 
     [TestMethod]
     [DynamicData(nameof(TargetFrameworks.AllForDynamicData), typeof(TargetFrameworks))]
@@ -115,6 +116,26 @@ public async Task UsingTestDataRowVariousCases(string currentTfm)
             """);
     }
 
+    [TestMethod]
+    [DynamicData(nameof(TargetFrameworks.AllForDynamicData), typeof(TargetFrameworks))]
+    public async Task UsingDataRowThatDoesNotRoundTripUsingDataContractJsonSerializerWithAppDomains(string currentTfm)
+        => await UsingDataRowThatDoesNotRoundTripUsingDataContractJsonSerializerCore(currentTfm, "AppDomainEnabled");
+
+    [TestMethod]
+    [DynamicData(nameof(TargetFrameworks.AllForDynamicData), typeof(TargetFrameworks))]
+    public async Task UsingDataRowThatDoesNotRoundTripUsingDataContractJsonSerializerWithoutAppDomains(string currentTfm)
+        => await UsingDataRowThatDoesNotRoundTripUsingDataContractJsonSerializerCore(currentTfm, "AppDomainDisabled");
+
+    private static async Task UsingDataRowThatDoesNotRoundTripUsingDataContractJsonSerializerCore(string currentTfm, string runSettings)
+    {
+        var testHost = TestHost.LocateFrom(AssetFixture.GetAssetPath(DataRowAssetName), DataRowAssetName, currentTfm);
+
+        TestHostResult testHostResult = await testHost.ExecuteAsync($"--settings {runSettings}.runsettings --filter ClassName=ParameterizedTestSerializationIssue2390");
+
+        testHostResult.AssertExitCodeIs(ExitCodes.Success);
+        testHostResult.AssertOutputContainsSummary(failed: 0, passed: 3, skipped: 0);
+    }
+
     private static async Task RunTestsAsync(string currentTfm, string assetName, bool? isEmptyDataInconclusive)
     {
         var testHost = TestHost.LocateFrom(AssetFixture.GetAssetPath(assetName), assetName, currentTfm);
@@ -163,7 +184,97 @@ public sealed class TestAssetFixture() : TestAssetFixtureBase(AcceptanceFixture.
                 SourceCodeDataSource
                 .PatchTargetFrameworks(TargetFrameworks.All)
                 .PatchCodeWithReplace("$MSTestVersion$", MSTestVersion));
+            yield return (DataRowAssetName, DataRowAssetName,
+                SourceCodeDataRow
+                .PatchTargetFrameworks(TargetFrameworks.All)
+                .PatchCodeWithReplace("$MSTestVersion$", MSTestVersion));
+        }
+
+        private const string SourceCodeDataRow = """
+#file DataRowTests.csproj
+<Project Sdk="Microsoft.NET.Sdk">
+
+  <PropertyGroup>
+    <OutputType>Exe</OutputType>
+    <EnableMSTestRunner>true</EnableMSTestRunner>
+    <TargetFrameworks>$TargetFrameworks$</TargetFrameworks>
+    <LangVersion>preview</LangVersion>
+  </PropertyGroup>
+
+  <ItemGroup>
+    <PackageReference Include="MSTest.TestAdapter" Version="$MSTestVersion$" />
+    <PackageReference Include="MSTest.TestFramework" Version="$MSTestVersion$" />
+  </ItemGroup>
+
+  <ItemGroup>
+    <None Update="AppDomainEnabled.runsettings">
+        <CopyToOutputDirectory>PreserveNewest</CopyToOutputDirectory>
+    </None>
+  </ItemGroup>
+
+  <ItemGroup>
+    <None Update="AppDomainDisabled.runsettings">
+        <CopyToOutputDirectory>PreserveNewest</CopyToOutputDirectory>
+    </None>
+    </ItemGroup>
+
+</Project>
+  
+#file AppDomainEnabled.runsettings
+<?xml version="1.0" encoding="utf-8" ?>
+<RunSettings>
+    <RunConfiguration>
+        <!-- Currently, the default is already false, but we want to ensure the
+             test runs with AppDomain enabled even if we changed the default -->
+        <DisableAppDomain>false</DisableAppDomain>
+    </RunConfiguration>
+</RunSettings>
+
+#file AppDomainDisabled.runsettings
+<?xml version="1.0" encoding="utf-8" ?>
+<RunSettings>
+    <RunConfiguration>
+        <DisableAppDomain>true</DisableAppDomain>
+    </RunConfiguration>
+</RunSettings>
+
+#file UnitTest1.cs
+
+using System;
+using System.Collections.Generic;
+using System.Linq;
+using Microsoft.VisualStudio.TestTools.UnitTesting;
+
+// Test for https://github.com/microsoft/testfx/issues/2390
+[TestClass]
+public class ParameterizedTestSerializationIssue2390
+{
+    [TestMethod]
+    [DataRow((byte)0, new object[] { (byte)0 })]
+    [DataRow((short)0, new object[] { (short)0 })]
+    [DataRow(0L, new object[] { 0L })]
+    public void CheckNestedInputTypes(object expected, object nested)
+    {
+        object[] array = (object[])nested;
+        object actual = Assert.ContainsSingle(array);
+
+#if NETFRAMEWORK
+        var appDomainEnabled = Environment.GetCommandLineArgs().Contains("AppDomainEnabled.runsettings");
+        if (appDomainEnabled)
+        {
+            // Buggy behavior, because of app domains.
+            Assert.AreEqual(typeof(int), actual.GetType(), AppDomain.CurrentDomain.FriendlyName);
         }
+        else
+#endif
+        {
+            Assert.AreEqual(expected.GetType(), actual.GetType(), AppDomain.CurrentDomain.FriendlyName);
+            Assert.AreEqual(expected, actual);
+        }
+    }
+}
+
+""";
 
         private const string SourceCodeDynamicData = """
 #file DynamicData.csproj
@@ -181,7 +292,7 @@ public sealed class TestAssetFixture() : TestAssetFixtureBase(AcceptanceFixture.
     <PackageReference Include="MSTest.TestFramework" Version="$MSTestVersion$" />
   </ItemGroup>
 
-    <ItemGroup>
+  <ItemGroup>
     <None Update="AppDomainEnabled.runsettings">
       <CopyToOutputDirectory>PreserveNewest</CopyToOutputDirectory>
     </None>
---FILE---
@@ -23,6 +23,8 @@ public async Task DiscoverTests_FindsAllTests(string currentTfm)
         testHostResult.AssertExitCodeIs(ExitCodes.Success);
         testHostResult.AssertOutputContains("Test1");
         testHostResult.AssertOutputContains("Test2");
+        testHostResult.AssertOutputContains("Display name: 1, one");
+        testHostResult.AssertOutputContains("Display name: 2, two");
     }
 
     [TestMethod]
@@ -70,6 +72,8 @@ public sealed class TestAssetFixture() : TestAssetFixtureBase(AcceptanceFixture.
 #file UnitTest1.cs
 
 using System;
+using System.Collections.Generic;
+using System.Reflection;
 using System.Threading.Tasks;
 using Microsoft.VisualStudio.TestTools.UnitTesting;
 
@@ -81,6 +85,23 @@ public void Test1() {}
 
     [TestMethod]
     public void Test2() {}
+
+    [DynamicData(nameof(GetData), DynamicDataDisplayName = nameof(GetDisplayName))]
+    [TestMethod]
+    public void TestWithData(int _1, string _2)
+    {
+    }
+
+    public static IEnumerable<(int, string)> GetData()
+    {
+        yield return (1, "one");
+        yield return (2, "two");
+    }
+
+    public static string GetDisplayName(MethodInfo methodInfo, object[] data)
+    {
+        return $"Display name: {data[0]}, {data[1]}";
+    }
 }
 """;
     }
---FILE---
@@ -342,12 +342,21 @@ public void TestMethod1()
     public async Task TestMethod2()
     {
         AssertCorrectThreadApartmentState();
-        await Task.CompletedTask;
+        // Ensure that we continue on a thread pool thread after this await.
+        await Task.Yield();
+        Assert.IsTrue(Thread.CurrentThread.IsThreadPoolThread);
     }
 
     [TestMethod]
     public Task TestMethod3()
     {
+        if (Environment.GetEnvironmentVariable("MSTEST_THREAD_STATE_IS_STA") == "1")
+        {
+            // TestMethod2 finished on a thread pool thread.
+            // However, here in this method we should still start on STA thread.
+            Assert.IsFalse(Thread.CurrentThread.IsThreadPoolThread);
+        }
+
         AssertCorrectThreadApartmentState();
         return Task.CompletedTask;
     }
---FILE---
@@ -50,7 +50,7 @@ private async Task InvokeTestingPlatform_Target_Should_Execute_Tests_Without_Sho
             AssetName,
             SourceCode
             .PatchCodeWithReplace("$PlatformTarget$", "<PlatformTarget>x64</PlatformTarget>")
-            .PatchCodeWithReplace("$TargetFrameworks$", isMultiTfm ? $"<TargetFrameworks>{tfm}</TargetFrameworks>" : $"<TargetFramework>{tfm}</TargetFramework>")
+            .PatchCodeWithReplace("$TargetFrameworks$", isMultiTfm ? $"<TargetFrameworks>{tfm}</TargetFrameworks>" : $"<targetFramework>{tfm}</targetFramework>")
             .PatchCodeWithReplace("$AssertValue$", testSucceeded.ToString().ToLowerInvariant())
             .PatchCodeWithReplace("$MicrosoftTestingPlatformVersion$", MicrosoftTestingPlatformVersion));
         string testResultFolder = Path.Combine(testAsset.TargetAssetPath, Guid.NewGuid().ToString("N"));
@@ -78,7 +78,7 @@ private async Task InvokeTestingPlatform_Target_Should_Build_Without_Warnings_An
             AssetName,
             SourceCode
             .PatchCodeWithReplace("$PlatformTarget$", "<PlatformTarget>x64</PlatformTarget>")
-            .PatchCodeWithReplace("$TargetFrameworks$", isMultiTfm ? $"<TargetFrameworks>{tfm}</TargetFrameworks>" : $"<TargetFramework>{tfm}</TargetFramework>")
+            .PatchCodeWithReplace("$TargetFrameworks$", isMultiTfm ? $"<TargetFrameworks>{tfm}</TargetFrameworks>" : $"<targetFramework>{tfm}</targetFramework>")
             .PatchCodeWithReplace("$AssertValue$", testSucceeded.ToString().ToLowerInvariant())
             .PatchCodeWithReplace("$MicrosoftTestingPlatformVersion$", MicrosoftTestingPlatformVersion));
         string testResultFolder = Path.Combine(testAsset.TargetAssetPath, Guid.NewGuid().ToString("N"));
@@ -107,7 +107,7 @@ public async Task RunUsingTestTargetWithNetfxMSBuild()
             AssetName,
             SourceCode
             .PatchCodeWithReplace("$PlatformTarget$", string.Empty)
-            .PatchCodeWithReplace("$TargetFrameworks$", $"<TargetFramework>{TargetFrameworks.NetCurrent}</TargetFramework>")
+            .PatchCodeWithReplace("$TargetFrameworks$", $"<targetFramework>{TargetFrameworks.NetCurrent}</targetFramework>")
             .PatchCodeWithReplace("$AssertValue$", bool.TrueString.ToLowerInvariant())
             .PatchCodeWithReplace("$MicrosoftTestingPlatformVersion$", MicrosoftTestingPlatformVersion));
 
@@ -175,7 +175,7 @@ public async Task Invoke_DotnetTest_With_Incompatible_Arch()
             AssetName,
             SourceCode
             .PatchCodeWithReplace("$PlatformTarget$", string.Empty)
-            .PatchCodeWithReplace("$TargetFrameworks$", $"<TargetFramework>{TargetFrameworks.NetCurrent}</TargetFramework>")
+            .PatchCodeWithReplace("$TargetFrameworks$", $"<targetFramework>{TargetFrameworks.NetCurrent}</targetFramework>")
             .PatchCodeWithReplace("$AssertValue$", bool.TrueString.ToLowerInvariant())
             .PatchCodeWithReplace("$MicrosoftTestingPlatformVersion$", MicrosoftTestingPlatformVersion));
         DotnetMuxerResult result = await DotnetCli.RunAsync(
@@ -281,7 +281,7 @@ public async Task InvokeTestingPlatform_Target_Showing_Error_And_Do_Not_Capture_
             AssetName,
             SourceCode
             .PatchCodeWithReplace("$PlatformTarget$", "<PlatformTarget>x64</PlatformTarget>")
-            .PatchCodeWithReplace("$TargetFrameworks$", $"<TargetFramework>{tfm}</TargetFramework>")
+            .PatchCodeWithReplace("$TargetFrameworks$", $"<targetFramework>{tfm}</targetFramework>")
             .PatchCodeWithReplace("$AssertValue$", testSucceeded.ToString().ToLowerInvariant())
             .PatchCodeWithReplace("$MicrosoftTestingPlatformVersion$", MicrosoftTestingPlatformVersion));
         DotnetMuxerResult compilationResult = await DotnetCli.RunAsync($"{testCommand} -p:TestingPlatformShowTestsFailure=True -p:TestingPlatformCaptureOutput=False -p:Configuration={compilationMode} -p:nodeReuse=false {testAsset.TargetAssetPath}", AcceptanceFixture.NuGetGlobalPackagesFolder.Path, workingDirectory: testAsset.TargetAssetPath, failIfReturnValueIsNotZero: false);
@@ -298,7 +298,7 @@ public async Task TestingPlatformDisableCustomTestTarget_Should_Cause_UserDefine
             AssetName,
             SourceCode
             .PatchCodeWithReplace("$PlatformTarget$", "<PlatformTarget>x64</PlatformTarget>")
-            .PatchCodeWithReplace("$TargetFrameworks$", $"<TargetFramework>{TargetFrameworks.NetCurrent}</TargetFramework>")
+            .PatchCodeWithReplace("$TargetFrameworks$", $"<targetFramework>{TargetFrameworks.NetCurrent}</targetFramework>")
             .PatchCodeWithReplace("$AssertValue$", "true")
             .PatchCodeWithReplace("$MicrosoftTestingPlatformVersion$", MicrosoftTestingPlatformVersion));
         DotnetMuxerResult compilationResult = await DotnetCli.RunAsync($"build {testAsset.TargetAssetPath} -p:TestingPlatformDisableCustomTestTarget=true -p:ImportUserDefinedTestTarget=true -t:\"Build;Test\"", AcceptanceFixture.NuGetGlobalPackagesFolder.Path, failIfReturnValueIsNotZero: false);
---FILE---
@@ -263,15 +263,15 @@ private static string[] GetAttributeValuePairs(IEnumerable attributes)
             }
             else if (attribute is TestCategoryAttribute categoryAttribute)
             {
-                attributeValuePairs.Add("TestCategory : " + categoryAttribute.TestCategories.Aggregate((i, j) => i + "," + j));
+                attributeValuePairs.Add("TestCategory : " + categoryAttribute.TestCategories.Aggregate((i, j) => i + ',' + j));
             }
             else if (attribute is DurationAttribute durationAttribute)
             {
                 attributeValuePairs.Add("Duration : " + durationAttribute.Duration);
             }
             else if (attribute is CategoryArrayAttribute arrayAttribute)
             {
-                attributeValuePairs.Add("CategoryAttribute : " + arrayAttribute.Value.Aggregate((i, j) => i + "," + j));
+                attributeValuePairs.Add("CategoryAttribute : " + arrayAttribute.Value.Aggregate((i, j) => i + ',' + j));
             }
         }
 
---FILE---
@@ -11,16 +11,16 @@ namespace FxExtensibilityTestProject;
 public class AssertExTest
 {
     [TestMethod]
-    public void BasicAssertExtensionTest() => Assert.That.IsOfType<ArgumentException>(new ArgumentOutOfRangeException());
+    public void BasicAssertExtensionTest() => Assert.Instance.IsOfType<ArgumentException>(new ArgumentOutOfRangeException());
 
     [TestMethod]
     [MethodImpl(MethodImplOptions.NoInlining | MethodImplOptions.NoOptimization)]
-    public void BasicFailingAssertExtensionTest() => Assert.That.IsOfType<FormatException>(new ArgumentNullException());
+    public void BasicFailingAssertExtensionTest() => Assert.Instance.IsOfType<FormatException>(new ArgumentNullException());
 
     [TestMethod]
-    public void ChainedAssertExtensionTest() => Assert.That.Is().Divisor(120, 5);
+    public void ChainedAssertExtensionTest() => Assert.Instance.Is().Divisor(120, 5);
 
     [TestMethod]
     [MethodImpl(MethodImplOptions.NoInlining | MethodImplOptions.NoOptimization)]
-    public void ChainedFailingAssertExtensionTest() => Assert.That.Is().Positive(-10);
+    public void ChainedFailingAssertExtensionTest() => Assert.Instance.Is().Positive(-10);
 }
---FILE---
@@ -39,7 +39,7 @@ public class CustomTestDataSourceAttribute : Attribute, ITestDataSource
     public IEnumerable<object[]> GetData(MethodInfo methodInfo) => [[1, 2, 3], [4, 5, 6]];
 
     public string? GetDisplayName(MethodInfo methodInfo, object?[]? data)
-        => data != null ? string.Format(CultureInfo.CurrentCulture, "{0} ({1})", methodInfo.Name, string.Join(",", data)) : null;
+        => data != null ? $"{methodInfo.Name} ({string.Join(",", data)})" : null;
 }
 
 [AttributeUsage(AttributeTargets.Method, AllowMultiple = true)]
@@ -48,7 +48,7 @@ public class CustomEmptyTestDataSourceAttribute : Attribute, ITestDataSource
     public IEnumerable<object[]> GetData(MethodInfo methodInfo) => [];
 
     public string? GetDisplayName(MethodInfo methodInfo, object?[]? data)
-        => data != null ? string.Format(CultureInfo.CurrentCulture, "{0} ({1})", methodInfo.Name, string.Join(",", data)) : null;
+        => data != null ? $"{methodInfo.Name} ({string.Join(",", data)})" : null;
 }
 
 [AttributeUsage(AttributeTargets.Method, AllowMultiple = true)]
@@ -59,5 +59,5 @@ public class CustomDisableExpansionTestDataSourceAttribute : Attribute, ITestDat
     public IEnumerable<object[]> GetData(MethodInfo methodInfo) => [[1, 2, 3], [4, 5, 6]];
 
     public string? GetDisplayName(MethodInfo methodInfo, object?[]? data)
-        => data != null ? string.Format(CultureInfo.CurrentCulture, "{0} ({1})", methodInfo.Name, string.Join(",", data)) : null;
+        => data != null ? $"{methodInfo.Name} ({string.Join(",", data)})" : null;
 }
---FILE---
@@ -5,7 +5,7 @@
   </PropertyGroup>
 
   <PropertyGroup>
-    <DefineConstants>TRACE</DefineConstants>
+    <DefineConstants>$(DefineConstants);TRACE</DefineConstants>
     <ErrorReport>prompt</ErrorReport>
     <WarningLevel>4</WarningLevel>
     <IsCodedUITest>False</IsCodedUITest>
---FILE---
@@ -155,7 +155,7 @@ await VerifyCS.VerifyAnalyzerAsync(
             code,
             VerifyCS.Diagnostic(DataRowShouldBeValidAnalyzer.ArgumentTypeMismatchRule)
                 .WithLocation(0)
-                .WithArguments((0, 0)));
+                .WithArguments("Parameter 'o' expects type 'object[]', but the provided value has type 'int'"));
     }
 
     [TestMethod]
@@ -490,7 +490,57 @@ await VerifyCS.VerifyAnalyzerAsync(
             code,
             VerifyCS.Diagnostic(DataRowShouldBeValidAnalyzer.ArgumentTypeMismatchRule)
                 .WithLocation(0)
-                .WithArguments((2, 2)));
+                .WithArguments("Parameter 's' expects type 'string', but the provided value has type 'int'"));
+    }
+
+    [TestMethod]
+    public async Task WhenDataRowHasDecimalDoubleTypeMismatch_Diagnostic()
+    {
+        string code = """
+            using Microsoft.VisualStudio.TestTools.UnitTesting;
+
+            [TestClass]
+            public class MyTestClass
+            {
+                [{|#0:DataRow("Luxury Car", "Alice Johnson", 1500.00, "https://example.com/luxurycar.jpg", "https://example.com/luxurycar")|}]
+                [TestMethod]
+                public void TestMethod1(string name, string reservedBy, decimal price, string imageUrl, string link)
+                {
+                }
+            }
+            """
+        ;
+
+        await VerifyCS.VerifyAnalyzerAsync(
+            code,
+            VerifyCS.Diagnostic(DataRowShouldBeValidAnalyzer.ArgumentTypeMismatchRule)
+                .WithLocation(0)
+                .WithArguments("Parameter 'price' expects type 'decimal', but the provided value has type 'double'"));
+    }
+
+    [TestMethod]
+    public async Task WhenDataRowHasMultipleTypeMismatches_SingleDiagnosticWithAllMismatches()
+    {
+        string code = """
+            using Microsoft.VisualStudio.TestTools.UnitTesting;
+
+            [TestClass]
+            public class MyTestClass
+            {
+                [{|#0:DataRow(1, 2, 3)|}]
+                [TestMethod]
+                public void TestMethod1(string s, decimal d, bool b)
+                {
+                }
+            }
+            """
+        ;
+
+        await VerifyCS.VerifyAnalyzerAsync(
+            code,
+            VerifyCS.Diagnostic(DataRowShouldBeValidAnalyzer.ArgumentTypeMismatchRule)
+                .WithLocation(0)
+                .WithArguments("Parameter 's' expects type 'string', but the provided value has type 'int'; Parameter 'b' expects type 'bool', but the provided value has type 'int'"));
     }
 
     [TestMethod]
---FILE---
@@ -251,4 +251,48 @@ public MyTestClass(int y)
 
         await VerifyCS.VerifyCodeFixAsync(code, fixedCode);
     }
+
+    [TestMethod]
+    public async Task WhenTestClassHasStaticCtorAndTestInitialize_Diagnostic()
+    {
+        string code = """
+            using Microsoft.VisualStudio.TestTools.UnitTesting;
+
+            [TestClass]
+            public class MyTestClass
+            {
+                private object _instanceVariable;
+
+                static MyTestClass()
+                {
+                }
+
+                [TestInitialize]
+                public void [|MyTestInit|]()
+                {
+                    _instanceVariable = new object();
+                }
+            }
+            """;
+        string fixedCode = """
+            using Microsoft.VisualStudio.TestTools.UnitTesting;
+
+            [TestClass]
+            public class MyTestClass
+            {
+                private object _instanceVariable;
+
+                static MyTestClass()
+                {
+                }
+
+                public MyTestClass()
+                {
+                    _instanceVariable = new object();
+                }
+            }
+            """;
+
+        await VerifyCS.VerifyCodeFixAsync(code, fixedCode);
+    }
 }
---FILE---
@@ -0,0 +1,311 @@
+﻿// Copyright (c) Microsoft Corporation. All rights reserved.
+// Licensed under the MIT license. See LICENSE file in the project root for full license information.
+
+using VerifyCS = MSTest.Analyzers.Test.CSharpCodeFixVerifier<
+    MSTest.Analyzers.StringAssertToAssertAnalyzer,
+    MSTest.Analyzers.CodeFixes.StringAssertToAssertFixer>;
+
+namespace MSTest.Analyzers.Test;
+
+[TestClass]
+public sealed class StringAssertToAssertAnalyzerTests
+{
+    [TestMethod]
+    public async Task WhenStringAssertContains()
+    {
+        string code = """
+            using Microsoft.VisualStudio.TestTools.UnitTesting;
+
+            [TestClass]
+            public class MyTestClass
+            {
+                [TestMethod]
+                public void MyTestMethod()
+                {
+                    string value = "Hello World";
+                    string substring = "World";
+                    {|#0:StringAssert.Contains(value, substring)|};
+                }
+            }
+            """;
+
+        string fixedCode = """
+            using Microsoft.VisualStudio.TestTools.UnitTesting;
+
+            [TestClass]
+            public class MyTestClass
+            {
+                [TestMethod]
+                public void MyTestMethod()
+                {
+                    string value = "Hello World";
+                    string substring = "World";
+                    Assert.Contains(substring, value);
+                }
+            }
+            """;
+
+        await VerifyCS.VerifyCodeFixAsync(
+            code,
+            // /0/Test0.cs(11,9): info MSTEST0045: Use 'Assert.Contains' instead of 'StringAssert.Contains'
+            VerifyCS.DiagnosticIgnoringAdditionalLocations().WithLocation(0).WithArguments("Contains", "Contains"),
+            fixedCode);
+    }
+
+    [TestMethod]
+    public async Task WhenStringAssertStartsWith()
+    {
+        string code = """
+            using Microsoft.VisualStudio.TestTools.UnitTesting;
+
+            [TestClass]
+            public class MyTestClass
+            {
+                [TestMethod]
+                public void MyTestMethod()
+                {
+                    string value = "Hello World";
+                    string substring = "Hello";
+                    {|#0:StringAssert.StartsWith(value, substring)|};
+                }
+            }
+            """;
+
+        string fixedCode = """
+            using Microsoft.VisualStudio.TestTools.UnitTesting;
+
+            [TestClass]
+            public class MyTestClass
+            {
+                [TestMethod]
+                public void MyTestMethod()
+                {
+                    string value = "Hello World";
+                    string substring = "Hello";
+                    Assert.StartsWith(substring, value);
+                }
+            }
+            """;
+
+        await VerifyCS.VerifyCodeFixAsync(
+            code,
+            // /0/Test0.cs(11,9): info MSTEST0045: Use 'Assert.StartsWith' instead of 'StringAssert.StartsWith'
+            VerifyCS.DiagnosticIgnoringAdditionalLocations().WithLocation(0).WithArguments("StartsWith", "StartsWith"),
+            fixedCode);
+    }
+
+    [TestMethod]
+    public async Task WhenStringAssertEndsWith()
+    {
+        string code = """
+            using Microsoft.VisualStudio.TestTools.UnitTesting;
+
+            [TestClass]
+            public class MyTestClass
+            {
+                [TestMethod]
+                public void MyTestMethod()
+                {
+                    string value = "Hello World";
+                    string substring = "World";
+                    {|#0:StringAssert.EndsWith(value, substring)|};
+                }
+            }
+            """;
+
+        string fixedCode = """
+            using Microsoft.VisualStudio.TestTools.UnitTesting;
+
+            [TestClass]
+            public class MyTestClass
+            {
+                [TestMethod]
+                public void MyTestMethod()
+                {
+                    string value = "Hello World";
+                    string substring = "World";
+                    Assert.EndsWith(substring, value);
+                }
+            }
+            """;
+
+        await VerifyCS.VerifyCodeFixAsync(
+            code,
+            // /0/Test0.cs(11,9): info MSTEST0045: Use 'Assert.EndsWith' instead of 'StringAssert.EndsWith'
+            VerifyCS.DiagnosticIgnoringAdditionalLocations().WithLocation(0).WithArguments("EndsWith", "EndsWith"),
+            fixedCode);
+    }
+
+    [TestMethod]
+    public async Task WhenStringAssertMatches()
+    {
+        string code = """
+            using Microsoft.VisualStudio.TestTools.UnitTesting;
+            using System.Text.RegularExpressions;
+
+            [TestClass]
+            public class MyTestClass
+            {
+                [TestMethod]
+                public void MyTestMethod()
+                {
+                    string value = "Hello World";
+                    Regex pattern = new Regex("Hello.*");
+                    {|#0:StringAssert.Matches(value, pattern)|};
+                }
+            }
+            """;
+
+        string fixedCode = """
+            using Microsoft.VisualStudio.TestTools.UnitTesting;
+            using System.Text.RegularExpressions;
+
+            [TestClass]
+            public class MyTestClass
+            {
+                [TestMethod]
+                public void MyTestMethod()
+                {
+                    string value = "Hello World";
+                    Regex pattern = new Regex("Hello.*");
+                    Assert.MatchesRegex(pattern, value);
+                }
+            }
+            """;
+
+        await VerifyCS.VerifyCodeFixAsync(
+            code,
+            // /0/Test0.cs(12,9): info MSTEST0045: Use 'Assert.MatchesRegex' instead of 'StringAssert.Matches'
+            VerifyCS.DiagnosticIgnoringAdditionalLocations().WithLocation(0).WithArguments("MatchesRegex", "Matches"),
+            fixedCode);
+    }
+
+    [TestMethod]
+    public async Task WhenStringAssertDoesNotMatch()
+    {
+        string code = """
+            using Microsoft.VisualStudio.TestTools.UnitTesting;
+            using System.Text.RegularExpressions;
+
+            [TestClass]
+            public class MyTestClass
+            {
+                [TestMethod]
+                public void MyTestMethod()
+                {
+                    string value = "Hello World";
+                    Regex pattern = new Regex("Goodbye.*");
+                    {|#0:StringAssert.DoesNotMatch(value, pattern)|};
+                }
+            }
+            """;
+
+        string fixedCode = """
+            using Microsoft.VisualStudio.TestTools.UnitTesting;
+            using System.Text.RegularExpressions;
+
+            [TestClass]
+            public class MyTestClass
+            {
+                [TestMethod]
+                public void MyTestMethod()
+                {
+                    string value = "Hello World";
+                    Regex pattern = new Regex("Goodbye.*");
+                    Assert.DoesNotMatchRegex(pattern, value);
+                }
+            }
+            """;
+
+        await VerifyCS.VerifyCodeFixAsync(
+            code,
+            // /0/Test0.cs(12,9): info MSTEST0045: Use 'Assert.DoesNotMatchRegex' instead of 'StringAssert.DoesNotMatch'
+            VerifyCS.DiagnosticIgnoringAdditionalLocations().WithLocation(0).WithArguments("DoesNotMatchRegex", "DoesNotMatch"),
+            fixedCode);
+    }
+
+    [TestMethod]
+    public async Task WhenStringAssertContainsWithMessage()
+    {
+        string code = """
+            using Microsoft.VisualStudio.TestTools.UnitTesting;
+
+            [TestClass]
+            public class MyTestClass
+            {
+                [TestMethod]
+                public void MyTestMethod()
+                {
+                    string value = "Hello World";
+                    string substring = "World";
+                    {|#0:StringAssert.Contains(value, substring, "Custom message")|};
+                }
+            }
+            """;
+
+        string fixedCode = """
+            using Microsoft.VisualStudio.TestTools.UnitTesting;
+
+            [TestClass]
+            public class MyTestClass
+            {
+                [TestMethod]
+                public void MyTestMethod()
+                {
+                    string value = "Hello World";
+                    string substring = "World";
+                    Assert.Contains(substring, value, "Custom message");
+                }
+            }
+            """;
+
+        await VerifyCS.VerifyCodeFixAsync(
+            code,
+            // /0/Test0.cs(11,9): info MSTEST0045: Use 'Assert.Contains' instead of 'StringAssert.Contains'
+            VerifyCS.DiagnosticIgnoringAdditionalLocations().WithLocation(0).WithArguments("Contains", "Contains"),
+            fixedCode);
+    }
+
+    [TestMethod]
+    public async Task WhenNotStringAssertMethod_NoDiagnostic()
+    {
+        string code = """
+            using Microsoft.VisualStudio.TestTools.UnitTesting;
+
+            [TestClass]
+            public class MyTestClass
+            {
+                [TestMethod]
+                public void MyTestMethod()
+                {
+                    string value = "Hello World";
+                    Assert.AreEqual("expected", value);
+                }
+            }
+            """;
+
+        await VerifyCS.VerifyAnalyzerAsync(code);
+    }
+
+    [TestMethod]
+    public async Task WhenStringAssertMethodWithInsufficientArguments_NoDiagnostic()
+    {
+        string code = """
+            using Microsoft.VisualStudio.TestTools.UnitTesting;
+
+            [TestClass]
+            public class MyTestClass
+            {
+                [TestMethod]
+                public void MyTestMethod()
+                {
+                    // This won't compile but should not crash the analyzer
+                    // error CS1501: No overload for method 'Contains' takes 1 arguments
+                    StringAssert.{|CS1501:Contains|}("single");
+                }
+            }
+            """;
+
+        await VerifyCS.VerifyAnalyzerAsync(code);
+    }
+}
---FILE---
@@ -0,0 +1,443 @@
+﻿// Copyright (c) Microsoft Corporation. All rights reserved.
+// Licensed under the MIT license. See LICENSE file in the project root for full license information.
+
+using VerifyCS = MSTest.Analyzers.Test.CSharpCodeFixVerifier<
+    MSTest.Analyzers.UseCooperativeCancellationForTimeoutAnalyzer,
+    MSTest.Analyzers.UseCooperativeCancellationForTimeoutFixer>;
+
+namespace MSTest.Analyzers.Test;
+
+[TestClass]
+public sealed class UseCooperativeCancellationForTimeoutAnalyzerTests
+{
+    [TestMethod]
+    public async Task WhenTimeoutAttributeHasCooperativeCancellationTrue_NoDiagnostic()
+    {
+        string code = """
+            using Microsoft.VisualStudio.TestTools.UnitTesting;
+
+            [TestClass]
+            public class MyTestClass
+            {
+                [TestMethod]
+                [Timeout(5000, CooperativeCancellation = true)]
+                public void MyTestMethod()
+                {
+                }
+            }
+            """;
+
+        await VerifyCS.VerifyCodeFixAsync(code, code);
+    }
+
+    [TestMethod]
+    public async Task WhenTimeoutAttributeWithoutCooperativeCancellation_Diagnostic()
+    {
+        string code = """
+            using Microsoft.VisualStudio.TestTools.UnitTesting;
+
+            [TestClass]
+            public class MyTestClass
+            {
+                [TestMethod]
+                [[|Timeout(5000)|]]
+                public void MyTestMethod()
+                {
+                }
+            }
+            """;
+
+        string fixedCode = """
+            using Microsoft.VisualStudio.TestTools.UnitTesting;
+
+            [TestClass]
+            public class MyTestClass
+            {
+                [TestMethod]
+                [Timeout(5000, CooperativeCancellation = true)]
+                public void MyTestMethod()
+                {
+                }
+            }
+            """;
+
+        await VerifyCS.VerifyCodeFixAsync(code, fixedCode);
+    }
+
+    [TestMethod]
+    public async Task WhenTimeoutAttributeWithCooperativeCancellationFalse_Diagnostic()
+    {
+        string code = """
+            using Microsoft.VisualStudio.TestTools.UnitTesting;
+
+            [TestClass]
+            public class MyTestClass
+            {
+                [TestMethod]
+                [[|Timeout(5000, CooperativeCancellation = false)|]]
+                public void MyTestMethod()
+                {
+                }
+            }
+            """;
+
+        string fixedCode = """
+            using Microsoft.VisualStudio.TestTools.UnitTesting;
+
+            [TestClass]
+            public class MyTestClass
+            {
+                [TestMethod]
+                [Timeout(5000, CooperativeCancellation = true)]
+                public void MyTestMethod()
+                {
+                }
+            }
+            """;
+
+        await VerifyCS.VerifyCodeFixAsync(code, fixedCode);
+    }
+
+    [TestMethod]
+    public async Task WhenTimeoutAttributeOnNonTestMethod_Diagnostic()
+    {
+        string code = """
+            using Microsoft.VisualStudio.TestTools.UnitTesting;
+
+            [TestClass]
+            public class MyTestClass
+            {
+                [[|Timeout(5000)|]]
+                public void NonTestMethod()
+                {
+                }
+            }
+            """;
+
+        string fixedCode = """
+            using Microsoft.VisualStudio.TestTools.UnitTesting;
+
+            [TestClass]
+            public class MyTestClass
+            {
+                [Timeout(5000, CooperativeCancellation = true)]
+                public void NonTestMethod()
+                {
+                }
+            }
+            """;
+
+        await VerifyCS.VerifyCodeFixAsync(code, fixedCode);
+    }
+
+    [TestMethod]
+    public async Task WhenTestMethodWithoutTimeoutAttribute_NoDiagnostic()
+    {
+        string code = """
+            using Microsoft.VisualStudio.TestTools.UnitTesting;
+
+            [TestClass]
+            public class MyTestClass
+            {
+                [TestMethod]
+                public void MyTestMethod()
+                {
+                }
+            }
+            """;
+
+        await VerifyCS.VerifyCodeFixAsync(code, code);
+    }
+
+    [TestMethod]
+    public async Task WhenTimeoutAttributeWithoutCooperativeCancellation_CodeFixAddsProperty()
+    {
+        string code = """
+            using Microsoft.VisualStudio.TestTools.UnitTesting;
+
+            [TestClass]
+            public class MyTestClass
+            {
+                [TestMethod]
+                [{|#0:Timeout(5000)|}]
+                public void MyTestMethod()
+                {
+                }
+            }
+            """;
+
+        string fixedCode = """
+            using Microsoft.VisualStudio.TestTools.UnitTesting;
+
+            [TestClass]
+            public class MyTestClass
+            {
+                [TestMethod]
+                [Timeout(5000, CooperativeCancellation = true)]
+                public void MyTestMethod()
+                {
+                }
+            }
+            """;
+
+        await VerifyCS.VerifyCodeFixAsync(code, VerifyCS.Diagnostic().WithLocation(0), fixedCode);
+    }
+
+    [TestMethod]
+    public async Task WhenTimeoutAttributeWithCooperativeCancellationFalse_CodeFixChangesToTrue()
+    {
+        string code = """
+            using Microsoft.VisualStudio.TestTools.UnitTesting;
+
+            [TestClass]
+            public class MyTestClass
+            {
+                [TestMethod]
+                [{|#0:Timeout(5000, CooperativeCancellation = false)|}]
+                public void MyTestMethod()
+                {
+                }
+            }
+            """;
+
+        string fixedCode = """
+            using Microsoft.VisualStudio.TestTools.UnitTesting;
+
+            [TestClass]
+            public class MyTestClass
+            {
+                [TestMethod]
+                [Timeout(5000, CooperativeCancellation = true)]
+                public void MyTestMethod()
+                {
+                }
+            }
+            """;
+
+        await VerifyCS.VerifyCodeFixAsync(code, VerifyCS.Diagnostic().WithLocation(0), fixedCode);
+    }
+
+    [TestMethod]
+    public async Task WhenTimeoutAttributeOnClassInitialize_Diagnostic()
+    {
+        string code = """
+            using Microsoft.VisualStudio.TestTools.UnitTesting;
+
+            [TestClass]
+            public class MyTestClass
+            {
+                [ClassInitialize]
+                [[|Timeout(5000)|]]
+                public static void MyClassInitialize(TestContext context)
+                {
+                }
+            }
+            """;
+
+        string fixedCode = """
+            using Microsoft.VisualStudio.TestTools.UnitTesting;
+
+            [TestClass]
+            public class MyTestClass
+            {
+                [ClassInitialize]
+                [Timeout(5000, CooperativeCancellation = true)]
+                public static void MyClassInitialize(TestContext context)
+                {
+                }
+            }
+            """;
+
+        await VerifyCS.VerifyCodeFixAsync(code, fixedCode);
+    }
+
+    [TestMethod]
+    public async Task WhenTimeoutAttributeOnClassInitializeWithCooperativeCancellationTrue_NoDiagnostic()
+    {
+        string code = """
+            using Microsoft.VisualStudio.TestTools.UnitTesting;
+
+            [TestClass]
+            public class MyTestClass
+            {
+                [ClassInitialize]
+                [Timeout(5000, CooperativeCancellation = true)]
+                public static void MyClassInitialize(TestContext context)
+                {
+                }
+            }
+            """;
+
+        await VerifyCS.VerifyCodeFixAsync(code, code);
+    }
+
+    [TestMethod]
+    public async Task WhenTimeoutAttributeOnAssemblyInitialize_Diagnostic()
+    {
+        string code = """
+            using Microsoft.VisualStudio.TestTools.UnitTesting;
+
+            [TestClass]
+            public class MyTestClass
+            {
+                [AssemblyInitialize]
+                [[|Timeout(5000)|]]
+                public static void MyAssemblyInitialize(TestContext context)
+                {
+                }
+            }
+            """;
+
+        string fixedCode = """
+            using Microsoft.VisualStudio.TestTools.UnitTesting;
+
+            [TestClass]
+            public class MyTestClass
+            {
+                [AssemblyInitialize]
+                [Timeout(5000, CooperativeCancellation = true)]
+                public static void MyAssemblyInitialize(TestContext context)
+                {
+                }
+            }
+            """;
+
+        await VerifyCS.VerifyCodeFixAsync(code, fixedCode);
+    }
+
+    [TestMethod]
+    public async Task WhenTimeoutAttributeOnTestInitialize_Diagnostic()
+    {
+        string code = """
+            using Microsoft.VisualStudio.TestTools.UnitTesting;
+
+            [TestClass]
+            public class MyTestClass
+            {
+                [TestInitialize]
+                [[|Timeout(5000)|]]
+                public void MyTestInitialize()
+                {
+                }
+            }
+            """;
+
+        string fixedCode = """
+            using Microsoft.VisualStudio.TestTools.UnitTesting;
+
+            [TestClass]
+            public class MyTestClass
+            {
+                [TestInitialize]
+                [Timeout(5000, CooperativeCancellation = true)]
+                public void MyTestInitialize()
+                {
+                }
+            }
+            """;
+
+        await VerifyCS.VerifyCodeFixAsync(code, fixedCode);
+    }
+
+    [TestMethod]
+    public async Task WhenTimeoutAttributeOnTestCleanup_Diagnostic()
+    {
+        string code = """
+            using Microsoft.VisualStudio.TestTools.UnitTesting;
+
+            [TestClass]
+            public class MyTestClass
+            {
+                [TestCleanup]
+                [[|Timeout(5000)|]]
+                public void MyTestCleanup()
+                {
+                }
+            }
+            """;
+
+        string fixedCode = """
+            using Microsoft.VisualStudio.TestTools.UnitTesting;
+
+            [TestClass]
+            public class MyTestClass
+            {
+                [TestCleanup]
+                [Timeout(5000, CooperativeCancellation = true)]
+                public void MyTestCleanup()
+                {
+                }
+            }
+            """;
+
+        await VerifyCS.VerifyCodeFixAsync(code, fixedCode);
+    }
+
+    [TestMethod]
+    public async Task WhenTimeoutAttributeOnClassCleanup_Diagnostic()
+    {
+        string code = """
+            using Microsoft.VisualStudio.TestTools.UnitTesting;
+
+            [TestClass]
+            public class MyTestClass
+            {
+                [ClassCleanup]
+                [[|Timeout(5000)|]]
+                public static void MyClassCleanup()
+                {
+                }
+            }
+            """;
+
+        string fixedCode = """
+            using Microsoft.VisualStudio.TestTools.UnitTesting;
+
+            [TestClass]
+            public class MyTestClass
+            {
+                [ClassCleanup]
+                [Timeout(5000, CooperativeCancellation = true)]
+                public static void MyClassCleanup()
+                {
+                }
+            }
+            """;
+
+        await VerifyCS.VerifyCodeFixAsync(code, fixedCode);
+    }
+
+    [TestMethod]
+    public async Task WhenTimeoutAttributeOnAssemblyCleanup_Diagnostic()
+    {
+        string code = """
+            using Microsoft.VisualStudio.TestTools.UnitTesting;
+
+            [TestClass]
+            public class MyTestClass
+            {
+                [AssemblyCleanup]
+                [[|Timeout(5000)|]]
+                public static void MyAssemblyCleanup()
+                {
+                }
+            }
+            """;
+
+        string fixedCode = """
+            using Microsoft.VisualStudio.TestTools.UnitTesting;
+
+            [TestClass]
+            public class MyTestClass
+            {
+                [AssemblyCleanup]
+                [Timeout(5000, CooperativeCancellation = true)]
+                public static void MyAssemblyCleanup()
+                {
+                }
+            }
+            """;
+
+        await VerifyCS.VerifyCodeFixAsync(code, fixedCode);
+    }
+}
---FILE---
@@ -0,0 +1,28 @@
+﻿// Copyright (c) Microsoft Corporation. All rights reserved.
+// Licensed under the MIT license. See LICENSE file in the project root for full license information.
+
+using Microsoft.VisualStudio.TestTools.UnitTesting;
+
+namespace MSTest.SelfRealExamples.UnitTests;
+
+// Test for https://github.com/microsoft/testfx/issues/2390
+[TestClass]
+public class ParameterizedTestSerializationIssue2390
+{
+    [TestMethod]
+    [DataRow((byte)0, new object[] { (byte)0 })]
+    [DataRow((short)0, new object[] { (short)0 })]
+    [DataRow(0L, new object[] { 0L })]
+    public void CheckNestedInputTypes(object expected, object nested)
+    {
+        object[] array = (object[])nested;
+        object actual = Assert.ContainsSingle(array);
+#if NETFRAMEWORK
+        // Buggy behavior, because of app domains.
+        Assert.AreEqual(typeof(int), actual.GetType());
+#else
+        Assert.AreEqual(expected.GetType(), actual.GetType());
+        Assert.AreEqual(expected, actual);
+#endif
+    }
+}
---FILE---
@@ -32,7 +32,7 @@ public static string ShowWhitespace(this string text)
             { " ", "·" },
         };
 
-        var regex = new Regex(string.Join("|", map.Keys));
+        var regex = new Regex(string.Join('|', map.Keys));
         return regex.Replace(text, m => map[m.Value]);
     }
 
---FILE---
@@ -82,7 +82,7 @@ public void SetArgumentsShouldSetArgumentsNeededForCurrentTestRun()
 
     #region TestMethod invoke scenarios
 
-    public void TestMethodInfoInvokeShouldWaitForAsyncTestMethodsToComplete()
+    public async Task TestMethodInfoInvokeShouldWaitForAsyncTestMethodsToComplete()
     {
         bool methodCalled = false;
         DummyTestClass.DummyAsyncTestMethodBody = () => Task.Run(() => methodCalled = true);
@@ -94,13 +94,13 @@ public void TestMethodInfoInvokeShouldWaitForAsyncTestMethodsToComplete()
             Executor = _testMethodAttribute,
         };
 
-        TestResult result = method.Invoke(null);
+        TestResult result = await method.InvokeAsync(null);
 
         Verify(methodCalled);
         Verify(result.Outcome == UTF.UnitTestOutcome.Passed);
     }
 
-    public void TestMethodInfoInvokeAsyncShouldHandleThrowAssertInconclusive()
+    public async Task TestMethodInfoInvokeAsyncShouldHandleThrowAssertInconclusive()
     {
         DummyTestClass.DummyAsyncTestMethodBody = () => Task.Run(() => throw new AssertInconclusiveException());
         MethodInfo asyncMethodInfo = typeof(DummyTestClass).GetMethod("DummyAsyncTestMethod")!;
@@ -114,12 +114,12 @@ public void TestMethodInfoInvokeAsyncShouldHandleThrowAssertInconclusive()
             Executor = _testMethodAttribute,
         };
 
-        TestResult result = method.Invoke(null);
+        TestResult result = await method.InvokeAsync(null);
 
         Verify(result.Outcome == UTF.UnitTestOutcome.Inconclusive);
     }
 
-    public void TestMethodInfoInvokeAsyncShouldHandleAssertInconclusive()
+    public async Task TestMethodInfoInvokeAsyncShouldHandleAssertInconclusive()
     {
         DummyTestClass.DummyAsyncTestMethodBody = () => Task.Run(() => UTF.Assert.Inconclusive());
         MethodInfo asyncMethodInfo = typeof(DummyTestClass).GetMethod("DummyAsyncTestMethod")!;
@@ -133,12 +133,12 @@ public void TestMethodInfoInvokeAsyncShouldHandleAssertInconclusive()
             Executor = _testMethodAttribute,
         };
 
-        TestResult result = method.Invoke(null);
+        TestResult result = await method.InvokeAsync(null);
 
         Verify(result.Outcome == UTF.UnitTestOutcome.Inconclusive);
     }
 
-    public void TestMethodInfoInvokeShouldHandleThrowAssertInconclusive()
+    public async Task TestMethodInfoInvokeShouldHandleThrowAssertInconclusive()
     {
         DummyTestClass.TestMethodBody = d => throw new AssertInconclusiveException();
         MethodInfo dummyMethodInfo = typeof(DummyTestClass).GetMethod("DummyTestMethod")!;
@@ -152,12 +152,12 @@ public void TestMethodInfoInvokeShouldHandleThrowAssertInconclusive()
             Executor = _testMethodAttribute,
         };
 
-        TestResult result = method.Invoke(null);
+        TestResult result = await method.InvokeAsync(null);
 
         Verify(result.Outcome == UTF.UnitTestOutcome.Inconclusive);
     }
 
-    public void TestMethodInfoInvokeShouldHandleAssertInconclusive()
+    public async Task TestMethodInfoInvokeShouldHandleAssertInconclusive()
     {
         DummyTestClass.TestMethodBody = d => UTF.Assert.Inconclusive();
         MethodInfo dummyMethodInfo = typeof(DummyTestClass).GetMethod("DummyTestMethod")!;
@@ -171,12 +171,12 @@ public void TestMethodInfoInvokeShouldHandleAssertInconclusive()
             Executor = _testMethodAttribute,
         };
 
-        TestResult result = method.Invoke(null);
+        TestResult result = await method.InvokeAsync(null);
 
         Verify(result.Outcome == UTF.UnitTestOutcome.Inconclusive);
     }
 
-    public void TestMethodInfoInvokeShouldReportTestContextMessages()
+    public async Task TestMethodInfoInvokeShouldReportTestContextMessages()
     {
         DummyTestClass.TestMethodBody = o => _testContextImplementation.WriteLine("TestContext");
 
@@ -189,12 +189,12 @@ public void TestMethodInfoInvokeShouldReportTestContextMessages()
             Executor = _testMethodAttribute,
         };
 
-        TestResult result = method.Invoke(null);
+        TestResult result = await method.InvokeAsync(null);
 
         Verify(result.TestContextMessages!.Contains("TestContext"));
     }
 
-    public void TestMethodInfoInvokeShouldClearTestContextMessagesAfterReporting()
+    public async Task TestMethodInfoInvokeShouldClearTestContextMessagesAfterReporting()
     {
         DummyTestClass.TestMethodBody = o => _testContextImplementation.WriteLine("TestContext");
 
@@ -207,18 +207,18 @@ public void TestMethodInfoInvokeShouldClearTestContextMessagesAfterReporting()
             Executor = _testMethodAttribute,
         };
 
-        TestResult result = method.Invoke(null);
+        TestResult result = await method.InvokeAsync(null);
 
         Verify(result.TestContextMessages!.Contains("TestContext"));
 
         DummyTestClass.TestMethodBody = o => _testContextImplementation.WriteLine("SeaShore");
 
-        result = method.Invoke(null);
+        result = await method.InvokeAsync(null);
 
         Verify(result.TestContextMessages!.Contains("SeaShore"));
     }
 
-    public void Invoke_WhenTestMethodThrowsMissingMethodException_TestOutcomeIsFailedAndExceptionIsPreserved()
+    public async Task Invoke_WhenTestMethodThrowsMissingMethodException_TestOutcomeIsFailedAndExceptionIsPreserved()
     {
         DummyTestClass.TestMethodBody = _ =>
         {
@@ -240,7 +240,7 @@ public void Invoke_WhenTestMethodThrowsMissingMethodException_TestOutcomeIsFaile
             Executor = _testMethodAttribute,
         };
 
-        TestResult result = method.Invoke(null);
+        TestResult result = await method.InvokeAsync(null);
 
         Verify(result.Outcome == UTF.UnitTestOutcome.Failed);
         Verify(result.TestFailureException is TestFailedException);
@@ -251,32 +251,32 @@ public void Invoke_WhenTestMethodThrowsMissingMethodException_TestOutcomeIsFaile
 
     #region TestClass constructor setup
 
-    public void TestMethodInfoInvokeShouldCreateNewInstanceOfTestClassOnEveryCall()
+    public async Task TestMethodInfoInvokeShouldCreateNewInstanceOfTestClassOnEveryCall()
     {
         int ctorCallCount = 0;
         DummyTestClass.TestConstructorMethodBody = () => ctorCallCount++;
 
-        TestResult result = _testMethodInfo.Invoke(null);
-        _testMethodInfo.Invoke(null);
+        TestResult result = await _testMethodInfo.InvokeAsync(null);
+        await _testMethodInfo.InvokeAsync(null);
 
         Verify(result.Outcome == UTF.UnitTestOutcome.Passed);
         Verify(ctorCallCount == 2);
     }
 
-    public void TestMethodInfoInvokeShouldMarkOutcomeFailedIfTestClassConstructorThrows()
+    public async Task TestMethodInfoInvokeShouldMarkOutcomeFailedIfTestClassConstructorThrows()
     {
         DummyTestClass.TestConstructorMethodBody = () => throw new NotImplementedException();
 
-        TestResult result = _testMethodInfo.Invoke(null);
+        TestResult result = await _testMethodInfo.InvokeAsync(null);
 
         Verify(result.Outcome == UTF.UnitTestOutcome.Failed);
     }
 
-    public void TestMethodInfoInvokeShouldSetErrorMessageIfTestClassConstructorThrows()
+    public async Task TestMethodInfoInvokeShouldSetErrorMessageIfTestClassConstructorThrows()
     {
         DummyTestClass.TestConstructorMethodBody = () => throw new NotImplementedException("dummyExceptionMessage");
 
-        TestResult result = _testMethodInfo.Invoke(null);
+        TestResult result = await _testMethodInfo.InvokeAsync(null);
 
         string errorMessage = string.Format(
             CultureInfo.InvariantCulture,
@@ -286,7 +286,7 @@ public void TestMethodInfoInvokeShouldSetErrorMessageIfTestClassConstructorThrow
         Verify(errorMessage == result.TestFailureException!.Message);
     }
 
-    public void TestMethodInfoInvokeShouldSetErrorMessageIfTestClassConstructorThrowsWithoutInnerException()
+    public async Task TestMethodInfoInvokeShouldSetErrorMessageIfTestClassConstructorThrowsWithoutInnerException()
     {
         ConstructorInfo ctorInfo = typeof(DummyTestClassWithParameterizedCtor).GetConstructors().Single();
         var testClass = new TestClassInfo(typeof(DummyTestClassWithParameterizedCtor), ctorInfo, true, _classAttribute, _testAssemblyInfo);
@@ -296,7 +296,7 @@ public void TestMethodInfoInvokeShouldSetErrorMessageIfTestClassConstructorThrow
             Executor = _testMethodAttribute,
         };
 
-        TestResult result = method.Invoke(null);
+        TestResult result = await method.InvokeAsync(null);
         string errorMessage = string.Format(
             CultureInfo.InvariantCulture,
             Resource.UTA_InstanceCreationError,
@@ -307,11 +307,11 @@ public void TestMethodInfoInvokeShouldSetErrorMessageIfTestClassConstructorThrow
         Verify(errorMessage == result.TestFailureException!.Message);
     }
 
-    public void TestMethodInfoInvokeShouldSetStackTraceInformationIfTestClassConstructorThrows()
+    public async Task TestMethodInfoInvokeShouldSetStackTraceInformationIfTestClassConstructorThrows()
     {
         DummyTestClass.TestConstructorMethodBody = () => throw new NotImplementedException("dummyExceptionMessage");
 
-        var exception = _testMethodInfo.Invoke(null).TestFailureException as TestFailedException;
+        var exception = (await _testMethodInfo.InvokeAsync(null)).TestFailureException as TestFailedException;
 
         Verify(exception is not null);
         Verify(exception.StackTraceInformation is not null);
@@ -320,7 +320,7 @@ public void TestMethodInfoInvokeShouldSetStackTraceInformationIfTestClassConstru
                 "   at Microsoft.VisualStudio.TestPlatform.MSTestAdapter.UnitTests.Execution.TestMethodInfoTests.<>c.<TestMethodInfoInvokeShouldSetStackTraceInformationIfTestClassConstructorThrows>b__", StringComparison.Ordinal));
     }
 
-    public void TestMethodInfoInvokeShouldSetStackTraceInformationIfTestClassConstructorThrowsWithoutInnerException()
+    public async Task TestMethodInfoInvokeShouldSetStackTraceInformationIfTestClassConstructorThrowsWithoutInnerException()
     {
         ConstructorInfo ctorInfo = typeof(DummyTestClassWithParameterizedCtor).GetConstructors().Single();
         var testClass = new TestClassInfo(typeof(DummyTestClassWithParameterizedCtor), ctorInfo, true, _classAttribute, _testAssemblyInfo);
@@ -330,7 +330,7 @@ public void TestMethodInfoInvokeShouldSetStackTraceInformationIfTestClassConstru
             Executor = _testMethodAttribute,
         };
 
-        var exception = method.Invoke(null).TestFailureException as TestFailedException;
+        var exception = (await method.InvokeAsync(null)).TestFailureException as TestFailedException;
 
         Verify(exception is not null);
         Verify(exception.StackTraceInformation is not null);
@@ -339,7 +339,7 @@ public void TestMethodInfoInvokeShouldSetStackTraceInformationIfTestClassConstru
             "   at System.Reflection.RuntimeConstructorInfo.Invoke(BindingFlags invokeAttr, Binder binder, Object[] parameters, CultureInfo culture)", StringComparison.Ordinal));
     }
 
-    public void TestMethodInfoInvokeShouldSetResultFilesIfTestContextHasAttachments()
+    public async Task TestMethodInfoInvokeShouldSetResultFilesIfTestContextHasAttachments()
     {
         Mock<ITestContext> testContext = new();
         testContext.Setup(tc => tc.GetResultFiles()).Returns(["C:\\temp.txt"]);
@@ -353,11 +353,11 @@ public void TestMethodInfoInvokeShouldSetResultFilesIfTestContextHasAttachments(
             Executor = _testMethodAttribute,
         };
 
-        TestResult result = method.Invoke(null);
+        TestResult result = await method.InvokeAsync(null);
         Verify(result.ResultFiles!.Contains("C:\\temp.txt"));
     }
 
-    public void TestMethodInfoInvoke_WhenCtorHasOneParameterOfTypeTestContext_SetsItToTestContext()
+    public async Task TestMethodInfoInvoke_WhenCtorHasOneParameterOfTypeTestContext_SetsItToTestContext()
     {
         ConstructorInfo ctorInfo = typeof(DummyTestClass).GetConstructor([typeof(TestContext)])!;
         var testClassInfo = new TestClassInfo(typeof(DummyTestClass), ctorInfo, false, _classAttribute, _testAssemblyInfo);
@@ -367,7 +367,7 @@ public void TestMethodInfoInvoke_WhenCtorHasOneParameterOfTypeTestContext_SetsIt
             Executor = _testMethodAttribute,
         };
 
-        TestResult result = testMethodInfo.Invoke(null);
+        TestResult result = await testMethodInfo.InvokeAsync(null);
 
         Verify(result.Outcome == UTF.UnitTestOutcome.Passed);
     }
@@ -376,7 +376,7 @@ public void TestMethodInfoInvoke_WhenCtorHasOneParameterOfTypeTestContext_SetsIt
 
     #region TestClass.TestContext property setup
 
-    public void TestMethodInfoInvokeShouldNotThrowIfTestContextIsNotPresent()
+    public async Task TestMethodInfoInvokeShouldNotThrowIfTestContextIsNotPresent()
     {
         var testClass = new TestClassInfo(typeof(DummyTestClass), _constructorInfo, true, _classAttribute, _testAssemblyInfo);
         var method = new TestMethodInfo(_methodInfo, testClass, _testContextImplementation)
@@ -385,14 +385,16 @@ public void TestMethodInfoInvokeShouldNotThrowIfTestContextIsNotPresent()
             Executor = _testMethodAttribute,
         };
 
-        TestResult result;
-        void RunMethod() => result = method.Invoke(null);
+#pragma warning disable IDE0059 // Unnecessary assignment of a value - fp
+        TestResult result = null!;
+#pragma warning restore IDE0059 // Unnecessary assignment of a value
+        async Task RunMethod() => result = await method.InvokeAsync(null);
 
-        RunMethod();
+        await RunMethod();
         Verify(result.Outcome == UTF.UnitTestOutcome.Passed);
     }
 
-    public void TestMethodInfoInvokeShouldNotThrowIfTestContextDoesNotHaveASetter()
+    public async Task TestMethodInfoInvokeShouldNotThrowIfTestContextDoesNotHaveASetter()
     {
         var testClass = new TestClassInfo(typeof(DummyTestClass), _constructorInfo, true, _classAttribute, _testAssemblyInfo);
         var method = new TestMethodInfo(_methodInfo, testClass, _testContextImplementation)
@@ -401,37 +403,39 @@ public void TestMethodInfoInvokeShouldNotThrowIfTestContextDoesNotHaveASetter()
             Executor = _testMethodAttribute,
         };
 
-        TestResult result;
-        void RunMethod() => result = method.Invoke(null);
+#pragma warning disable IDE0059 // Unnecessary assignment of a value - fp
+        TestResult result = null!;
+#pragma warning restore IDE0059 // Unnecessary assignment of a value
+        async Task RunMethod() => result = await method.InvokeAsync(null);
 
-        RunMethod();
+        await RunMethod();
         Verify(result.Outcome == UTF.UnitTestOutcome.Passed);
     }
 
-    public void TestMethodInfoInvokeShouldSetTestContextForTestClassInstance()
+    public async Task TestMethodInfoInvokeShouldSetTestContextForTestClassInstance()
     {
         TestContext? testContext = null;
         DummyTestClass.TestContextSetterBody = context => testContext = context as TestContext;
 
-        _testMethodInfo.Invoke(null);
+        await _testMethodInfo.InvokeAsync(null);
 
         Verify(_testContextImplementation.Equals(testContext));
     }
 
-    public void TestMethodInfoInvokeShouldMarkOutcomeFailedIfSetTestContextThrows()
+    public async Task TestMethodInfoInvokeShouldMarkOutcomeFailedIfSetTestContextThrows()
     {
         DummyTestClass.TestContextSetterBody = value => throw new NotImplementedException();
 
-        TestResult result = _testMethodInfo.Invoke(null);
+        TestResult result = await _testMethodInfo.InvokeAsync(null);
 
         Verify(result.Outcome == UTF.UnitTestOutcome.Failed);
     }
 
-    public void TestMethodInfoInvokeShouldSetErrorMessageIfSetTestContextThrows()
+    public async Task TestMethodInfoInvokeShouldSetErrorMessageIfSetTestContextThrows()
     {
         DummyTestClass.TestContextSetterBody = value => throw new NotImplementedException("dummyExceptionMessage");
 
-        var exception = _testMethodInfo.Invoke(null).TestFailureException as TestFailedException;
+        var exception = (await _testMethodInfo.InvokeAsync(null)).TestFailureException as TestFailedException;
 
         string errorMessage = string.Format(
             CultureInfo.InvariantCulture,
@@ -442,11 +446,11 @@ public void TestMethodInfoInvokeShouldSetErrorMessageIfSetTestContextThrows()
         Verify(errorMessage == exception?.Message);
     }
 
-    public void TestMethodInfoInvokeShouldSetStackTraceInformationIfSetTestContextThrows()
+    public async Task TestMethodInfoInvokeShouldSetStackTraceInformationIfSetTestContextThrows()
     {
         DummyTestClass.TestConstructorMethodBody = () => throw new NotImplementedException("dummyExceptionMessage");
 
-        var exception = _testMethodInfo.Invoke(null).TestFailureException as TestFailedException;
+        var exception = (await _testMethodInfo.InvokeAsync(null)).TestFailureException as TestFailedException;
 
         Verify(exception is not null);
         Verify(exception.StackTraceInformation is not null);
@@ -455,7 +459,7 @@ public void TestMethodInfoInvokeShouldSetStackTraceInformationIfSetTestContextTh
                 "   at Microsoft.VisualStudio.TestPlatform.MSTestAdapter.UnitTests.Execution.TestMethodInfoTests.<>c.<TestMethodInfoInvokeShouldSetStackTraceInformationIfSetTestContextThrows>b__", StringComparison.Ordinal));
     }
 
-    public void TestMethodInfoInvoke_WhenCtorHasOneParameterOfTypeTestContextAndTestContextProperty_InitializeBothTestContexts()
+    public async Task TestMethodInfoInvoke_WhenCtorHasOneParameterOfTypeTestContextAndTestContextProperty_InitializeBothTestContexts()
     {
         ConstructorInfo ctorInfo = typeof(DummyTestClass).GetConstructor([typeof(TestContext)])!;
         var testClassInfo = new TestClassInfo(typeof(DummyTestClass), ctorInfo, false, _classAttribute, _testAssemblyInfo);
@@ -467,7 +471,7 @@ public void TestMethodInfoInvoke_WhenCtorHasOneParameterOfTypeTestContextAndTest
         TestContext? testContext = null;
         DummyTestClass.TestContextSetterBody = context => testContext = context as TestContext;
 
-        TestResult result = testMethodInfo.Invoke(null);
+        TestResult result = await testMethodInfo.InvokeAsync(null);
 
         Verify(result.Outcome == UTF.UnitTestOutcome.Passed);
         Verify(_testContextImplementation.Equals(testContext));
@@ -477,31 +481,31 @@ public void TestMethodInfoInvoke_WhenCtorHasOneParameterOfTypeTestContextAndTest
 
     #region TestInitialize method setup
 
-    public void TestMethodInfoInvokeShouldCallTestInitialize()
+    public async Task TestMethodInfoInvokeShouldCallTestInitialize()
     {
         bool testInitializeCalled = false;
         DummyTestClass.TestInitializeMethodBody = classInstance => testInitializeCalled = true;
         _testClassInfo.TestInitializeMethod = typeof(DummyTestClass).GetMethod("DummyTestInitializeMethod")!;
 
-        TestResult result = _testMethodInfo.Invoke(null);
+        TestResult result = await _testMethodInfo.InvokeAsync(null);
 
         Verify(testInitializeCalled);
         Verify(result.Outcome == UTF.UnitTestOutcome.Passed);
     }
 
-    public void TestMethodInfoInvokeShouldCallAsyncTestInitializeAndWaitForCompletion()
+    public async Task TestMethodInfoInvokeShouldCallAsyncTestInitializeAndWaitForCompletion()
     {
         bool testInitializeCalled = false;
         DummyTestClass.DummyAsyncTestMethodBody = () => Task.Run(() => testInitializeCalled = true);
         _testClassInfo.TestInitializeMethod = typeof(DummyTestClass).GetMethod("DummyAsyncTestMethod")!;
 
-        TestResult result = _testMethodInfo.Invoke(null);
+        TestResult result = await _testMethodInfo.InvokeAsync(null);
 
         Verify(testInitializeCalled);
         Verify(result.Outcome == UTF.UnitTestOutcome.Passed);
     }
 
-    public void TestMethodInfoInvokeShouldCallTestInitializeOfAllBaseClasses()
+    public async Task TestMethodInfoInvokeShouldCallTestInitializeOfAllBaseClasses()
     {
         var callOrder = new List<string>();
         DummyTestClassBase.BaseTestClassMethodBody = classInstance => callOrder.Add("baseTestInitializeCalled2");
@@ -511,7 +515,7 @@ public void TestMethodInfoInvokeShouldCallTestInitializeOfAllBaseClasses()
         _testClassInfo.BaseTestInitializeMethodsQueue.Enqueue(typeof(DummyTestClassBase).GetMethod("DummyBaseTestClassMethod")!);
         _testClassInfo.BaseTestInitializeMethodsQueue.Enqueue(typeof(DummyTestClass).GetMethod("DummyAsyncTestMethod")!);
 
-        TestResult result = _testMethodInfo.Invoke(null);
+        TestResult result = await _testMethodInfo.InvokeAsync(null);
 
         var expectedCallOrder = new List<string>
                                     {
@@ -523,25 +527,25 @@ public void TestMethodInfoInvokeShouldCallTestInitializeOfAllBaseClasses()
         Verify(expectedCallOrder.SequenceEqual(callOrder));
     }
 
-    public void TestMethodInfoInvokeShouldNotThrowIfTestInitializeIsNull()
+    public async Task TestMethodInfoInvokeShouldNotThrowIfTestInitializeIsNull()
     {
         _testClassInfo.TestInitializeMethod = null;
 
-        TestResult result = _testMethodInfo.Invoke(null);
+        TestResult result = await _testMethodInfo.InvokeAsync(null);
 
         Verify(result.Outcome == UTF.UnitTestOutcome.Passed);
     }
 
-    public void TestMethodInfoInvokeShouldNotThrowIfTestInitializeForBaseClassIsNull()
+    public async Task TestMethodInfoInvokeShouldNotThrowIfTestInitializeForBaseClassIsNull()
     {
         _testClassInfo.BaseTestInitializeMethodsQueue.Enqueue(null!);
 
-        TestResult result = _testMethodInfo.Invoke(null);
+        TestResult result = await _testMethodInfo.InvokeAsync(null);
 
         Verify(result.Outcome == UTF.UnitTestOutcome.Passed);
     }
 
-    public void TestMethodInfoInvokeWhenTestThrowsReturnsExpectedResult()
+    public async Task TestMethodInfoInvokeWhenTestThrowsReturnsExpectedResult()
     {
         // Arrange.
         DummyTestClass.TestInitializeMethodBody = classInstance => throw new ArgumentException("Some exception message", new InvalidOperationException("Inner exception message"));
@@ -561,7 +565,7 @@ public void TestMethodInfoInvokeWhenTestThrowsReturnsExpectedResult()
         };
 
         // Act.
-        TestResult result = testMethodInfo.Invoke(null);
+        TestResult result = await testMethodInfo.InvokeAsync(null);
 
         // Assert.
         Verify(result.Outcome == UTF.UnitTestOutcome.Failed);
@@ -578,7 +582,7 @@ public void TestMethodInfoInvokeWhenTestThrowsReturnsExpectedResult()
 #endif
     }
 
-    public void TestInitialize_WhenTestReturnsTaskFromException_DisplayProperException()
+    public async Task TestInitialize_WhenTestReturnsTaskFromException_DisplayProperException()
     {
         // Arrange.
         DummyTestClass.TestInitializeMethodBodyAsync = async classInstance => await Task.FromException<Exception>(new Exception("Outer", new InvalidOperationException("Inner")));
@@ -591,7 +595,7 @@ public void TestInitialize_WhenTestReturnsTaskFromException_DisplayProperExcepti
         };
 
         // Act.
-        TestResult result = testMethodInfo.Invoke(null);
+        TestResult result = await testMethodInfo.InvokeAsync(null);
 
         // Assert.
         Verify(result.Outcome == UTF.UnitTestOutcome.Failed);
@@ -612,7 +616,7 @@ public void TestInitialize_WhenTestReturnsTaskFromException_DisplayProperExcepti
         Verify(exception.StackTraceInformation is not null);
     }
 
-    public void TestMethodInfoInvokeWhenTestThrowsAssertFailReturnsExpectedResult()
+    public async Task TestMethodInfoInvokeWhenTestThrowsAssertFailReturnsExpectedResult()
     {
         // Arrange.
         DummyTestClass.TestInitializeMethodBody = classInstance => UTF.Assert.Fail("dummyFailMessage");
@@ -632,7 +636,7 @@ public void TestMethodInfoInvokeWhenTestThrowsAssertFailReturnsExpectedResult()
         };
 
         // Act.
-        TestResult result = testMethodInfo.Invoke(null);
+        TestResult result = await testMethodInfo.InvokeAsync(null);
 
         // Assert.
         Verify(result.Outcome == UTF.UnitTestOutcome.Failed);
@@ -648,7 +652,7 @@ public void TestMethodInfoInvokeWhenTestThrowsAssertFailReturnsExpectedResult()
 #endif
     }
 
-    public void TestMethodInfoInvokeWhenTestThrowsAssertInconclusiveReturnsExpectedResult()
+    public async Task TestMethodInfoInvokeWhenTestThrowsAssertInconclusiveReturnsExpectedResult()
     {
         // Arrange.
         DummyTestClass.TestInitializeMethodBody = classInstance => UTF.Assert.Inconclusive("dummyFailMessage");
@@ -668,7 +672,7 @@ public void TestMethodInfoInvokeWhenTestThrowsAssertInconclusiveReturnsExpectedR
         };
 
         // Act.
-        TestResult result = testMethodInfo.Invoke(null);
+        TestResult result = await testMethodInfo.InvokeAsync(null);
 
         // Assert.
         Verify(result.Outcome == UTF.UnitTestOutcome.Inconclusive);
@@ -688,7 +692,7 @@ public void TestMethodInfoInvokeWhenTestThrowsAssertInconclusiveReturnsExpectedR
 
     #region TestCleanup method setup
 
-    public void TestCleanup_WhenTestReturnsTaskFromException_DisplayProperException()
+    public async Task TestCleanup_WhenTestReturnsTaskFromException_DisplayProperException()
     {
         // Arrange.
         DummyTestClass.TestCleanupMethodBodyAsync = async classInstance => await Task.FromException<Exception>(new Exception("Outer", new InvalidOperationException("Inner")));
@@ -700,7 +704,7 @@ public void TestCleanup_WhenTestReturnsTaskFromException_DisplayProperException(
         };
 
         // Act.
-        TestResult result = testMethodInfo.Invoke(null);
+        TestResult result = await testMethodInfo.InvokeAsync(null);
 
         // Assert.
         Verify(result.Outcome == UTF.UnitTestOutcome.Failed);
@@ -725,40 +729,40 @@ public void TestCleanup_WhenTestReturnsTaskFromException_DisplayProperException(
         }
     }
 
-    public void TestMethodInfoInvokeShouldCallTestCleanup()
+    public async Task TestMethodInfoInvokeShouldCallTestCleanup()
     {
         bool cleanupMethodCalled = false;
         DummyTestClass.DummyAsyncTestMethodBody = () => Task.Run(() => cleanupMethodCalled = true);
         _testClassInfo.TestCleanupMethod = typeof(DummyTestClass).GetMethod("DummyAsyncTestMethod")!;
 
-        TestResult result = _testMethodInfo.Invoke(null);
+        TestResult result = await _testMethodInfo.InvokeAsync(null);
 
         Verify(result.Outcome == UTF.UnitTestOutcome.Passed);
         Verify(cleanupMethodCalled);
     }
 
-    public void TestMethodInfoInvokeShouldCallAsyncTestCleanup()
+    public async Task TestMethodInfoInvokeShouldCallAsyncTestCleanup()
     {
         bool cleanupMethodCalled = false;
         DummyTestClass.TestCleanupMethodBody = classInstance => cleanupMethodCalled = true;
         _testClassInfo.TestCleanupMethod = typeof(DummyTestClass).GetMethod("DummyTestCleanupMethod")!;
 
-        TestResult result = _testMethodInfo.Invoke(null);
+        TestResult result = await _testMethodInfo.InvokeAsync(null);
 
         Verify(result.Outcome == UTF.UnitTestOutcome.Passed);
         Verify(cleanupMethodCalled);
     }
 
-    public void TestMethodInfoInvokeShouldNotThrowIfTestCleanupMethodIsNull()
+    public async Task TestMethodInfoInvokeShouldNotThrowIfTestCleanupMethodIsNull()
     {
         _testClassInfo.TestCleanupMethod = null;
 
-        TestResult result = _testMethodInfo.Invoke(null);
+        TestResult result = await _testMethodInfo.InvokeAsync(null);
 
         Verify(result.Outcome == UTF.UnitTestOutcome.Passed);
     }
 
-    public void TestMethodInfoInvokeShouldCallTestCleanupForBaseTestClasses()
+    public async Task TestMethodInfoInvokeShouldCallTestCleanupForBaseTestClasses()
     {
         var callOrder = new List<string>();
         DummyTestClassBase.BaseTestClassMethodBody = classInstance => callOrder.Add("baseTestCleanupCalled" + callOrder.Count);
@@ -767,7 +771,7 @@ public void TestMethodInfoInvokeShouldCallTestCleanupForBaseTestClasses()
         _testClassInfo.BaseTestCleanupMethodsQueue.Enqueue(typeof(DummyTestClassBase).GetMethod("DummyBaseTestClassMethod")!);
         _testClassInfo.BaseTestCleanupMethodsQueue.Enqueue(typeof(DummyTestClassBase).GetMethod("DummyBaseTestClassMethod")!);
 
-        TestResult result = _testMethodInfo.Invoke(null);
+        TestResult result = await _testMethodInfo.InvokeAsync(null);
 
         var expectedCallOrder = new List<string>
                                     {
@@ -779,7 +783,7 @@ public void TestMethodInfoInvokeShouldCallTestCleanupForBaseTestClasses()
         Verify(expectedCallOrder.SequenceEqual(callOrder));
     }
 
-    public void TestMethodInfoInvokeShouldCallTestCleanupForBaseTestClassesAlways()
+    public async Task TestMethodInfoInvokeShouldCallTestCleanupForBaseTestClassesAlways()
     {
         var callOrder = new List<string>();
         DummyTestClassBase.BaseTestClassMethodBody = classInstance => callOrder.Add("baseTestCleanupCalled" + callOrder.Count);
@@ -788,8 +792,8 @@ public void TestMethodInfoInvokeShouldCallTestCleanupForBaseTestClassesAlways()
         _testClassInfo.BaseTestCleanupMethodsQueue.Enqueue(typeof(DummyTestClassBase).GetMethod("DummyBaseTestClassMethod")!);
         _testClassInfo.BaseTestCleanupMethodsQueue.Enqueue(typeof(DummyTestClassBase).GetMethod("DummyBaseTestClassMethod")!);
 
-        _testMethodInfo.Invoke(null);
-        TestResult result = _testMethodInfo.Invoke(null);
+        await _testMethodInfo.InvokeAsync(null);
+        TestResult result = await _testMethodInfo.InvokeAsync(null);
 
         var expectedCallOrder = new List<string>
                                     {
@@ -805,7 +809,7 @@ public void TestMethodInfoInvokeShouldCallTestCleanupForBaseTestClassesAlways()
         Verify(expectedCallOrder.SequenceEqual(callOrder));
     }
 
-    public void TestMethodInfoInvokeWhenTestCleanupThrowsReturnsExpectedResult()
+    public async Task TestMethodInfoInvokeWhenTestCleanupThrowsReturnsExpectedResult()
     {
         DummyTestClass.TestCleanupMethodBody = classInstance => throw new ArgumentException("Some exception message", new InvalidOperationException("Inner exception message"));
         _testClassInfo.TestCleanupMethod = typeof(DummyTestClass).GetMethod("DummyTestCleanupMethod")!;
@@ -817,7 +821,7 @@ public void TestMethodInfoInvokeWhenTestCleanupThrowsReturnsExpectedResult()
             _testClassInfo.TestCleanupMethod!.Name,
             "System.ArgumentException: Some exception message ---> System.InvalidOperationException: Inner exception message");
 
-        TestResult result = _testMethodInfo.Invoke(null);
+        TestResult result = await _testMethodInfo.InvokeAsync(null);
 
         Verify(result.Outcome == UTF.UnitTestOutcome.Failed);
 
@@ -834,7 +838,7 @@ public void TestMethodInfoInvokeWhenTestCleanupThrowsReturnsExpectedResult()
 #endif
     }
 
-    public void TestMethodInfoInvokeWhenTestCleanupThrowsAssertInconclusiveReturnsExpectedResult()
+    public async Task TestMethodInfoInvokeWhenTestCleanupThrowsAssertInconclusiveReturnsExpectedResult()
     {
         DummyTestClass.TestCleanupMethodBody = classInstance => UTF.Assert.Inconclusive("Test inconclusive");
         _testClassInfo.TestCleanupMethod = typeof(DummyTestClass).GetMethod("DummyTestCleanupMethod")!;
@@ -846,7 +850,7 @@ public void TestMethodInfoInvokeWhenTestCleanupThrowsAssertInconclusiveReturnsEx
             _testClassInfo.TestCleanupMethod.Name,
             "Microsoft.VisualStudio.TestTools.UnitTesting.AssertInconclusiveException: Assert.Inconclusive failed. Test inconclusive");
 
-        TestResult result = _testMethodInfo.Invoke(null);
+        TestResult result = await _testMethodInfo.InvokeAsync(null);
 
         Verify(result.Outcome == UTF.UnitTestOutcome.Inconclusive);
 
@@ -861,7 +865,7 @@ public void TestMethodInfoInvokeWhenTestCleanupThrowsAssertInconclusiveReturnsEx
 #endif
     }
 
-    public void TestMethodInfoInvokeWhenTestCleanupThrowsAssertFailedReturnsExpectedResult()
+    public async Task TestMethodInfoInvokeWhenTestCleanupThrowsAssertFailedReturnsExpectedResult()
     {
         DummyTestClass.TestCleanupMethodBody = classInstance => UTF.Assert.Fail("Test failed");
         _testClassInfo.TestCleanupMethod = typeof(DummyTestClass).GetMethod("DummyTestCleanupMethod")!;
@@ -873,7 +877,7 @@ public void TestMethodInfoInvokeWhenTestCleanupThrowsAssertFailedReturnsExpected
             _testClassInfo.TestCleanupMethod!.Name,
             "Microsoft.VisualStudio.TestTools.UnitTesting.AssertFailedException: Assert.Fail failed. Test failed");
 
-        TestResult result = _testMethodInfo.Invoke(null);
+        TestResult result = await _testMethodInfo.InvokeAsync(null);
 
         Verify(result.Outcome == UTF.UnitTestOutcome.Failed);
 
@@ -888,13 +892,13 @@ public void TestMethodInfoInvokeWhenTestCleanupThrowsAssertFailedReturnsExpected
 #endif
     }
 
-    public void TestMethodInfoInvokeShouldAppendErrorMessagesIfBothTestMethodAndTestCleanupThrows()
+    public async Task TestMethodInfoInvokeShouldAppendErrorMessagesIfBothTestMethodAndTestCleanupThrows()
     {
         DummyTestClass.TestCleanupMethodBody = classInstance => throw new NotImplementedException("dummyErrorMessage");
         DummyTestClass.TestMethodBody = classInstance => throw new NotImplementedException("dummyMethodError");
         _testClassInfo.TestCleanupMethod = typeof(DummyTestClass).GetMethod("DummyTestCleanupMethod")!;
 
-        TestResult result = _testMethodInfo.Invoke(null);
+        TestResult result = await _testMethodInfo.InvokeAsync(null);
         var exception = result.TestFailureException as AggregateException;
         string errorMessage = string.Format(
             CultureInfo.CurrentCulture,
@@ -915,13 +919,13 @@ public void TestMethodInfoInvokeShouldAppendErrorMessagesIfBothTestMethodAndTest
         Verify(exception.InnerExceptions[1].Message.Contains(cleanupError));
     }
 
-    public void TestMethodInfoInvokeShouldAppendStackTraceInformationIfBothTestMethodAndTestCleanupThrows()
+    public async Task TestMethodInfoInvokeShouldAppendStackTraceInformationIfBothTestMethodAndTestCleanupThrows()
     {
         DummyTestClass.TestCleanupMethodBody = classInstance => throw new NotImplementedException();
         DummyTestClass.TestMethodBody = classInstance => throw new NotImplementedException("dummyMethodError");
         _testClassInfo.TestCleanupMethod = typeof(DummyTestClass).GetMethod("DummyTestCleanupMethod")!;
 
-        TestResult result = _testMethodInfo.Invoke(null);
+        TestResult result = await _testMethodInfo.InvokeAsync(null);
         var exception = result.TestFailureException as AggregateException;
 
         Verify(result.Outcome == UTF.UnitTestOutcome.Failed);
@@ -932,31 +936,31 @@ public void TestMethodInfoInvokeShouldAppendStackTraceInformationIfBothTestMetho
 #endif
     }
 
-    public void TestMethodInfoInvokeShouldSetOutcomeAsInconclusiveIfTestCleanupIsInconclusive()
+    public async Task TestMethodInfoInvokeShouldSetOutcomeAsInconclusiveIfTestCleanupIsInconclusive()
     {
         DummyTestClass.TestCleanupMethodBody = classInstance => throw new AssertInconclusiveException();
         _testClassInfo.TestCleanupMethod = typeof(DummyTestClass).GetMethod("DummyTestCleanupMethod")!;
 
-        TestResult result = _testMethodInfo.Invoke(null);
+        TestResult result = await _testMethodInfo.InvokeAsync(null);
         var exception = result.TestFailureException as TestFailedException;
 
         Verify(result.Outcome == UTF.UnitTestOutcome.Inconclusive);
         Verify(exception is not null);
         Verify(exception.Message.Contains("Microsoft.VisualStudio.TestTools.UnitTesting.AssertInconclusiveException"));
     }
 
-    public void TestMethodInfoInvokeShouldSetMoreImportantOutcomeIfTestCleanupIsInconclusiveButTestMethodFails()
+    public async Task TestMethodInfoInvokeShouldSetMoreImportantOutcomeIfTestCleanupIsInconclusiveButTestMethodFails()
     {
         DummyTestClass.TestCleanupMethodBody = classInstance => throw new AssertInconclusiveException();
         DummyTestClass.TestMethodBody = classInstance => Fail();
         _testClassInfo.TestCleanupMethod = typeof(DummyTestClass).GetMethod("DummyTestCleanupMethod")!;
 
-        TestResult result = _testMethodInfo.Invoke(null);
+        TestResult result = await _testMethodInfo.InvokeAsync(null);
 
         Verify(result.Outcome == UTF.UnitTestOutcome.Failed);
     }
 
-    public void TestMethodInfoInvokeShouldCallDisposeForDisposableTestClass()
+    public async Task TestMethodInfoInvokeShouldCallDisposeForDisposableTestClass()
     {
         bool disposeCalled = false;
         DummyTestClassWithDisposable.DisposeMethodBody = () => disposeCalled = true;
@@ -968,13 +972,13 @@ public void TestMethodInfoInvokeShouldCallDisposeForDisposableTestClass()
             Executor = _testMethodAttribute,
         };
 
-        method.Invoke(null);
+        await method.InvokeAsync(null);
 
         Verify(disposeCalled);
     }
 
 #if NET6_0_OR_GREATER
-    public void TestMethodInfoInvoke_WhenTestClassIsAsyncDisposable_ShouldDisposeAsync()
+    public async Task TestMethodInfoInvoke_WhenTestClassIsAsyncDisposable_ShouldDisposeAsync()
     {
         // Arrange
         bool asyncDisposeCalled = false;
@@ -988,13 +992,13 @@ public void TestMethodInfoInvoke_WhenTestClassIsAsyncDisposable_ShouldDisposeAsy
         };
 
         // Act
-        method.Invoke(null);
+        await method.InvokeAsync(null);
 
         // Assert
         Verify(asyncDisposeCalled);
     }
 
-    public void TestMethodInfoInvoke_WhenTestClassIsDisposableAndAsyncDisposable_ShouldCallAsyncDisposeThenDispose()
+    public async Task TestMethodInfoInvoke_WhenTestClassIsDisposableAndAsyncDisposable_ShouldCallAsyncDisposeThenDispose()
     {
         // Arrange
         int order = 0;
@@ -1013,15 +1017,15 @@ public void TestMethodInfoInvoke_WhenTestClassIsDisposableAndAsyncDisposable_Sho
         };
 
         // Act
-        method.Invoke(null);
+        await method.InvokeAsync(null);
 
         // Assert
         Verify(disposeCalledOrder == 2);
         Verify(disposeAsyncCalledOrder == 1);
     }
 #endif
 
-    public void TestMethodInfoInvokeShouldCallDisposeForDisposableTestClassIfTestCleanupThrows()
+    public async Task TestMethodInfoInvokeShouldCallDisposeForDisposableTestClassIfTestCleanupThrows()
     {
         bool disposeCalled = false;
         DummyTestClassWithDisposable.DisposeMethodBody = () => disposeCalled = true;
@@ -1037,65 +1041,65 @@ public void TestMethodInfoInvokeShouldCallDisposeForDisposableTestClassIfTestCle
             Executor = _testMethodAttribute,
         };
 
-        method.Invoke(null);
+        await method.InvokeAsync(null);
 
         Verify(disposeCalled);
     }
 
-    public void TestMethodInfoInvokeShouldCallTestCleanupEvenIfTestMethodThrows()
+    public async Task TestMethodInfoInvokeShouldCallTestCleanupEvenIfTestMethodThrows()
     {
         bool testCleanupMethodCalled = false;
         DummyTestClass.TestMethodBody = classInstance => throw new NotImplementedException();
         DummyTestClass.TestCleanupMethodBody = classInstance => testCleanupMethodCalled = true;
         _testClassInfo.TestCleanupMethod = typeof(DummyTestClass).GetMethod("DummyTestCleanupMethod")!;
 
-        TestResult result = _testMethodInfo.Invoke(null);
+        TestResult result = await _testMethodInfo.InvokeAsync(null);
 
         Verify(testCleanupMethodCalled);
         Verify(result.Outcome == UTF.UnitTestOutcome.Failed);
     }
 
-    public void TestMethodInfoInvokeShouldCallTestCleanupEvenIfTestInitializeMethodThrows()
+    public async Task TestMethodInfoInvokeShouldCallTestCleanupEvenIfTestInitializeMethodThrows()
     {
         bool testCleanupMethodCalled = false;
         DummyTestClass.TestInitializeMethodBody = classInstance => throw new NotImplementedException();
         DummyTestClass.TestCleanupMethodBody = classInstance => testCleanupMethodCalled = true;
         _testClassInfo.TestInitializeMethod = typeof(DummyTestClass).GetMethod("DummyTestInitializeMethod")!;
         _testClassInfo.TestCleanupMethod = typeof(DummyTestClass).GetMethod("DummyTestCleanupMethod")!;
 
-        TestResult result = _testMethodInfo.Invoke(null);
+        TestResult result = await _testMethodInfo.InvokeAsync(null);
 
         Verify(testCleanupMethodCalled);
         Verify(result.Outcome == UTF.UnitTestOutcome.Failed);
     }
 
-    public void TestMethodInfoInvokeShouldCallTestCleanupIfTestClassInstanceIsNotNull()
+    public async Task TestMethodInfoInvokeShouldCallTestCleanupIfTestClassInstanceIsNotNull()
     {
         bool testCleanupMethodCalled = false;
 
         // Throwing in constructor to ensure classInstance is null in TestMethodInfo.Invoke
         DummyTestClass.TestConstructorMethodBody = () => throw new NotImplementedException();
         DummyTestClass.TestCleanupMethodBody = classInstance => testCleanupMethodCalled = true;
 
-        TestResult result = _testMethodInfo.Invoke(null);
+        TestResult result = await _testMethodInfo.InvokeAsync(null);
 
         Verify(!testCleanupMethodCalled);
         Verify(result.Outcome == UTF.UnitTestOutcome.Failed);
     }
 
-    public void TestMethodInfoInvokeShouldNotCallTestCleanupIfClassSetContextThrows()
+    public async Task TestMethodInfoInvokeShouldNotCallTestCleanupIfClassSetContextThrows()
     {
         bool testCleanupCalled = false;
         DummyTestClass.TestCleanupMethodBody = classInstance => testCleanupCalled = true;
         DummyTestClass.TestContextSetterBody = o => throw new NotImplementedException();
         _testClassInfo.TestCleanupMethod = typeof(DummyTestClass).GetMethod("DummyTestCleanupMethod")!;
 
-        _testMethodInfo.Invoke(null);
+        await _testMethodInfo.InvokeAsync(null);
 
         Verify(!testCleanupCalled);
     }
 
-    public void TestMethodInfoInvokeShouldSetResultAsPassedIfExpectedExceptionIsThrown()
+    public async Task TestMethodInfoInvokeShouldSetResultAsPassedIfExpectedExceptionIsThrown()
     {
         DummyTestClass.TestMethodBody = o => throw new DivideByZeroException();
         var testMethodInfo = new TestMethodInfo(_methodInfo, _testClassInfo, _testContextImplementation)
@@ -1105,12 +1109,12 @@ public void TestMethodInfoInvokeShouldSetResultAsPassedIfExpectedExceptionIsThro
             ExpectedException = _expectedException,
         };
 
-        TestResult result = testMethodInfo.Invoke(null);
+        TestResult result = await testMethodInfo.InvokeAsync(null);
 
         Verify(result.Outcome == UTF.UnitTestOutcome.Passed);
     }
 
-    public void TestMethodInfoInvokeShouldSetResultAsFailedIfExceptionDifferentFromExpectedExceptionIsThrown()
+    public async Task TestMethodInfoInvokeShouldSetResultAsFailedIfExceptionDifferentFromExpectedExceptionIsThrown()
     {
         DummyTestClass.TestMethodBody = o => throw new IndexOutOfRangeException();
         var testMethodInfo = new TestMethodInfo(_methodInfo, _testClassInfo, _testContextImplementation)
@@ -1120,15 +1124,15 @@ public void TestMethodInfoInvokeShouldSetResultAsFailedIfExceptionDifferentFromE
             ExpectedException = _expectedException,
         };
 
-        TestResult result = testMethodInfo.Invoke(null);
+        TestResult result = await testMethodInfo.InvokeAsync(null);
 
         Verify(result.Outcome == UTF.UnitTestOutcome.Failed);
         string message = "Test method threw exception System.IndexOutOfRangeException, but exception System.DivideByZeroException was expected. " +
             "Exception message: System.IndexOutOfRangeException: Index was outside the bounds of the array.";
         Verify(message == result.TestFailureException!.Message);
     }
 
-    public void TestMethodInfoInvokeShouldSetResultAsFailedWhenExceptionIsExpectedButIsNotThrown()
+    public async Task TestMethodInfoInvokeShouldSetResultAsFailedWhenExceptionIsExpectedButIsNotThrown()
     {
         DummyTestClass.TestMethodBody = o => { };
         var testMethodInfo = new TestMethodInfo(_methodInfo, _testClassInfo, _testContextImplementation)
@@ -1137,13 +1141,13 @@ public void TestMethodInfoInvokeShouldSetResultAsFailedWhenExceptionIsExpectedBu
             Executor = _testMethodAttribute,
             ExpectedException = _expectedException,
         };
-        TestResult result = testMethodInfo.Invoke(null);
+        TestResult result = await testMethodInfo.InvokeAsync(null);
         Verify(result.Outcome == UTF.UnitTestOutcome.Failed);
         string message = "Test method did not throw expected exception System.DivideByZeroException.";
         Verify(result.TestFailureException!.Message.Contains(message));
     }
 
-    public void TestMethodInfoInvokeShouldSetResultAsInconclusiveWhenExceptionIsAssertInconclusiveException()
+    public async Task TestMethodInfoInvokeShouldSetResultAsInconclusiveWhenExceptionIsAssertInconclusiveException()
     {
         DummyTestClass.TestMethodBody = o => throw new AssertInconclusiveException();
         var testMethodInfo = new TestMethodInfo(_methodInfo, _testClassInfo, _testContextImplementation)
@@ -1152,13 +1156,13 @@ public void TestMethodInfoInvokeShouldSetResultAsInconclusiveWhenExceptionIsAsse
             Executor = _testMethodAttribute,
             ExpectedException = _expectedException,
         };
-        TestResult result = testMethodInfo.Invoke(null);
+        TestResult result = await testMethodInfo.InvokeAsync(null);
         Verify(result.Outcome == UTF.UnitTestOutcome.Inconclusive);
         string message = "Exception of type 'Microsoft.VisualStudio.TestTools.UnitTesting.AssertInconclusiveException' was thrown.";
         Verify(message == result.TestFailureException!.Message);
     }
 
-    public void TestMethodInfoInvokeShouldSetTestOutcomeBeforeTestCleanup()
+    public async Task TestMethodInfoInvokeShouldSetTestOutcomeBeforeTestCleanup()
     {
         UTF.UnitTestOutcome testOutcome = UTF.UnitTestOutcome.Unknown;
         DummyTestClass.TestMethodBody = o => throw new AssertInconclusiveException();
@@ -1177,12 +1181,12 @@ public void TestMethodInfoInvokeShouldSetTestOutcomeBeforeTestCleanup()
             ExpectedException = _expectedException,
         };
 
-        TestResult result = testMethodInfo.Invoke(null);
+        TestResult result = await testMethodInfo.InvokeAsync(null);
 
         Verify(testOutcome == UTF.UnitTestOutcome.Inconclusive);
     }
 
-    public void HandleMethodExceptionShouldInvokeVerifyOfCustomExpectedException()
+    public async Task HandleMethodExceptionShouldInvokeVerifyOfCustomExpectedException()
     {
         CustomExpectedExceptionAttribute customExpectedException = new(typeof(DivideByZeroException), "Attempted to divide by zero");
         var method = new TestMethodInfo(
@@ -1196,12 +1200,12 @@ public void HandleMethodExceptionShouldInvokeVerifyOfCustomExpectedException()
         };
 
         DummyTestClass.TestMethodBody = o => throw new DivideByZeroException();
-        TestResult result = method.Invoke(null);
+        TestResult result = await method.InvokeAsync(null);
         Verify(customExpectedException.IsVerifyInvoked);
         Verify(result.Outcome == UTF.UnitTestOutcome.Passed);
     }
 
-    public void HandleMethodExceptionShouldSetOutcomeAsFailedIfVerifyOfExpectedExceptionThrows()
+    public async Task HandleMethodExceptionShouldSetOutcomeAsFailedIfVerifyOfExpectedExceptionThrows()
     {
         CustomExpectedExceptionAttribute customExpectedException = new(typeof(DivideByZeroException), "Custom Exception");
         var method = new TestMethodInfo(
@@ -1215,12 +1219,12 @@ public void HandleMethodExceptionShouldSetOutcomeAsFailedIfVerifyOfExpectedExcep
         };
 
         DummyTestClass.TestMethodBody = o => throw new DivideByZeroException();
-        TestResult result = method.Invoke(null);
+        TestResult result = await method.InvokeAsync(null);
         Verify(result.TestFailureException!.Message == "The exception message doesn't contain the string defined in the exception attribute");
         Verify(result.Outcome == UTF.UnitTestOutcome.Failed);
     }
 
-    public void HandleMethodExceptionShouldSetOutcomeAsInconclusiveIfVerifyOfExpectedExceptionThrowsAssertInconclusiveException()
+    public async Task HandleMethodExceptionShouldSetOutcomeAsInconclusiveIfVerifyOfExpectedExceptionThrowsAssertInconclusiveException()
     {
         CustomExpectedExceptionAttribute customExpectedException = new(typeof(DivideByZeroException), "Custom Exception");
         var method = new TestMethodInfo(
@@ -1234,13 +1238,13 @@ public void HandleMethodExceptionShouldSetOutcomeAsInconclusiveIfVerifyOfExpecte
         };
 
         DummyTestClass.TestMethodBody = o => throw new AssertInconclusiveException();
-        TestResult result = method.Invoke(null);
+        TestResult result = await method.InvokeAsync(null);
         string message = "Exception of type 'Microsoft.VisualStudio.TestTools.UnitTesting.AssertInconclusiveException' was thrown.";
         Verify(result.TestFailureException!.Message == message);
         Verify(result.Outcome == UTF.UnitTestOutcome.Inconclusive);
     }
 
-    public void HandleMethodExceptionShouldInvokeVerifyOfDerivedCustomExpectedException()
+    public async Task HandleMethodExceptionShouldInvokeVerifyOfDerivedCustomExpectedException()
     {
         DerivedCustomExpectedExceptionAttribute derivedCustomExpectedException = new(typeof(DivideByZeroException), "Attempted to divide by zero");
         var method = new TestMethodInfo(
@@ -1254,12 +1258,12 @@ public void HandleMethodExceptionShouldInvokeVerifyOfDerivedCustomExpectedExcept
         };
 
         DummyTestClass.TestMethodBody = o => throw new DivideByZeroException();
-        TestResult result = method.Invoke(null);
+        TestResult result = await method.InvokeAsync(null);
         Verify(derivedCustomExpectedException.IsVerifyInvoked);
         Verify(result.Outcome == UTF.UnitTestOutcome.Passed);
     }
 
-    public void VerifyShouldNotThrowIfThrownExceptionCanBeAssignedToExpectedException()
+    public async Task VerifyShouldNotThrowIfThrownExceptionCanBeAssignedToExpectedException()
     {
         ExpectedExceptionAttribute expectedException = new(typeof(Exception))
         {
@@ -1276,11 +1280,11 @@ public void VerifyShouldNotThrowIfThrownExceptionCanBeAssignedToExpectedExceptio
         };
 
         DummyTestClass.TestMethodBody = o => throw new DivideByZeroException();
-        TestResult result = method.Invoke(null);
+        TestResult result = await method.InvokeAsync(null);
         Verify(result.Outcome == UTF.UnitTestOutcome.Passed);
     }
 
-    public void VerifyShouldThrowExceptionIfThrownExceptionCannotBeAssignedToExpectedException()
+    public async Task VerifyShouldThrowExceptionIfThrownExceptionCannotBeAssignedToExpectedException()
     {
         ExpectedExceptionAttribute expectedException = new(typeof(DivideByZeroException), "Custom Exception")
         {
@@ -1297,14 +1301,14 @@ public void VerifyShouldThrowExceptionIfThrownExceptionCannotBeAssignedToExpecte
         };
 
         DummyTestClass.TestMethodBody = o => throw new ArgumentNullException();
-        TestResult result = method.Invoke(null);
+        TestResult result = await method.InvokeAsync(null);
         string message = "Test method threw exception System.ArgumentNullException, but exception System.DivideByZeroException" +
             " or a type derived from it was expected. Exception message: System.ArgumentNullException: Value cannot be null.";
         Verify(result.TestFailureException!.Message == message);
         Verify(result.Outcome == UTF.UnitTestOutcome.Failed);
     }
 
-    public void VerifyShouldRethrowExceptionIfThrownExceptionIsAssertFailedException()
+    public async Task VerifyShouldRethrowExceptionIfThrownExceptionIsAssertFailedException()
     {
         ExpectedExceptionAttribute expectedException = new(typeof(DivideByZeroException))
         {
@@ -1321,13 +1325,13 @@ public void VerifyShouldRethrowExceptionIfThrownExceptionIsAssertFailedException
         };
 
         DummyTestClass.TestMethodBody = o => throw new AssertFailedException();
-        TestResult result = method.Invoke(null);
+        TestResult result = await method.InvokeAsync(null);
         string message = "Exception of type 'Microsoft.VisualStudio.TestTools.UnitTesting.AssertFailedException' was thrown.";
         Verify(result.TestFailureException!.Message == message);
         Verify(result.Outcome == UTF.UnitTestOutcome.Failed);
     }
 
-    public void VerifyShouldRethrowExceptionIfThrownExceptionIsAssertInconclusiveException()
+    public async Task VerifyShouldRethrowExceptionIfThrownExceptionIsAssertInconclusiveException()
     {
         ExpectedExceptionAttribute expectedException = new(typeof(DivideByZeroException))
         {
@@ -1344,13 +1348,13 @@ public void VerifyShouldRethrowExceptionIfThrownExceptionIsAssertInconclusiveExc
         };
 
         DummyTestClass.TestMethodBody = o => throw new AssertInconclusiveException();
-        TestResult result = method.Invoke(null);
+        TestResult result = await method.InvokeAsync(null);
         string message = "Exception of type 'Microsoft.VisualStudio.TestTools.UnitTesting.AssertInconclusiveException' was thrown.";
         Verify(result.TestFailureException!.Message == message);
         Verify(result.Outcome == UTF.UnitTestOutcome.Inconclusive);
     }
 
-    public void VerifyShouldThrowIfThrownExceptionIsNotSameAsExpectedException()
+    public async Task VerifyShouldThrowIfThrownExceptionIsNotSameAsExpectedException()
     {
         ExpectedExceptionAttribute expectedException = new(typeof(Exception));
         var method = new TestMethodInfo(
@@ -1364,14 +1368,14 @@ public void VerifyShouldThrowIfThrownExceptionIsNotSameAsExpectedException()
         };
 
         DummyTestClass.TestMethodBody = o => throw new DivideByZeroException();
-        TestResult result = method.Invoke(null);
+        TestResult result = await method.InvokeAsync(null);
         string message = "Test method threw exception System.DivideByZeroException, but exception System.Exception was expected. " +
             "Exception message: System.DivideByZeroException: Attempted to divide by zero.";
         Verify(result.TestFailureException!.Message == message);
         Verify(result.Outcome == UTF.UnitTestOutcome.Failed);
     }
 
-    public void VerifyShouldRethrowIfThrownExceptionIsAssertExceptionWhichIsNotSameAsExpectedException()
+    public async Task VerifyShouldRethrowIfThrownExceptionIsAssertExceptionWhichIsNotSameAsExpectedException()
     {
         ExpectedExceptionAttribute expectedException = new(typeof(Exception));
         var method = new TestMethodInfo(
@@ -1385,7 +1389,7 @@ public void VerifyShouldRethrowIfThrownExceptionIsAssertExceptionWhichIsNotSameA
         };
 
         DummyTestClass.TestMethodBody = o => throw new AssertInconclusiveException();
-        TestResult result = method.Invoke(null);
+        TestResult result = await method.InvokeAsync(null);
         string message = "Exception of type 'Microsoft.VisualStudio.TestTools.UnitTesting.AssertInconclusiveException' was thrown.";
         Verify(result.TestFailureException!.Message == message);
         Verify(result.Outcome == UTF.UnitTestOutcome.Inconclusive);
@@ -1472,7 +1476,7 @@ public void ResolveExpectedExceptionHelperShouldReturnNullIfExpectedExceptionAtt
 
     #region TestMethod invoke setup order
 
-    public void TestMethodInfoInvokeShouldInitializeClassInstanceTestInitializeAndTestCleanupInOrder()
+    public async Task TestMethodInfoInvokeShouldInitializeClassInstanceTestInitializeAndTestCleanupInOrder()
     {
         var callOrder = new List<string>();
         _testClassInfo.TestInitializeMethod = typeof(DummyTestClass).GetMethod("DummyTestInitializeMethod")!;
@@ -1484,7 +1488,7 @@ public void TestMethodInfoInvokeShouldInitializeClassInstanceTestInitializeAndTe
         DummyTestClass.TestMethodBody = classInstance => callOrder.Add("testMethodInfo");
         DummyTestClass.TestCleanupMethodBody = classInstance => callOrder.Add("testCleanup");
 
-        TestResult result = _testMethodInfo.Invoke(null);
+        TestResult result = await _testMethodInfo.InvokeAsync(null);
 
         var expectedCallOrder = new List<string>
                                     {
@@ -1502,11 +1506,11 @@ public void TestMethodInfoInvokeShouldInitializeClassInstanceTestInitializeAndTe
 
     #region TestMethod timeout scenarios
 
-    public void TestMethodInfoInvokeShouldReturnTestFailureOnTimeout()
+    public async Task TestMethodInfoInvokeShouldReturnTestFailureOnTimeout()
     {
         var testablePlatformServiceProvider = new TestablePlatformServiceProvider();
 
-        RunWithTestablePlatformService(testablePlatformServiceProvider, () =>
+        await RunWithTestablePlatformService(testablePlatformServiceProvider, async () =>
         {
             testablePlatformServiceProvider.MockThreadOperations.CallBase = true;
 
@@ -1520,29 +1524,29 @@ public void TestMethodInfoInvokeShouldReturnTestFailureOnTimeout()
                 Executor = _testMethodAttribute,
             };
 
-            TestResult result = method.Invoke(null);
+            TestResult result = await method.InvokeAsync(null);
 
             Verify(result.Outcome == UTF.UnitTestOutcome.Timeout);
             Verify(result.TestFailureException!.Message.Equals("Test 'DummyTestMethod' timed out after 1ms", StringComparison.Ordinal));
         });
     }
 
-    public void TestMethodInfoInvokeShouldReturnTestPassedOnCompletionWithinTimeout()
+    public async Task TestMethodInfoInvokeShouldReturnTestPassedOnCompletionWithinTimeout()
     {
         DummyTestClass.TestMethodBody = o => { /* do nothing */ };
         var method = new TestMethodInfo(_methodInfo, _testClassInfo, _testContextImplementation)
         {
             TimeoutInfo = TimeoutInfo.FromTimeout(3600 * 1000),
             Executor = _testMethodAttribute,
         };
-        TestResult result = method.Invoke(null);
+        TestResult result = await method.InvokeAsync(null);
         Verify(result.Outcome == UTF.UnitTestOutcome.Passed);
     }
 
-    public void TestMethodInfoInvokeShouldCancelTokenSourceOnTimeout()
+    public async Task TestMethodInfoInvokeShouldCancelTokenSourceOnTimeout()
     {
         var testablePlatformServiceProvider = new TestablePlatformServiceProvider();
-        RunWithTestablePlatformService(testablePlatformServiceProvider, () =>
+        await RunWithTestablePlatformService(testablePlatformServiceProvider, async () =>
         {
             testablePlatformServiceProvider.MockThreadOperations.CallBase = true;
             PlatformServiceProvider.Instance = testablePlatformServiceProvider;
@@ -1555,18 +1559,18 @@ public void TestMethodInfoInvokeShouldCancelTokenSourceOnTimeout()
                 TimeoutInfo = TimeoutInfo.FromTimeout(1),
                 Executor = _testMethodAttribute,
             };
-            TestResult result = method.Invoke(null);
+            TestResult result = await method.InvokeAsync(null);
 
             Verify(result.Outcome == UTF.UnitTestOutcome.Timeout);
             Verify(result.TestFailureException!.Message.Equals("Test 'DummyTestMethod' timed out after 1ms", StringComparison.Ordinal));
             Verify(_testContextImplementation.CancellationTokenSource.IsCancellationRequested, "Not canceled..");
         });
     }
 
-    public void TestMethodInfoInvokeShouldFailOnTokenSourceCancellation()
+    public async Task TestMethodInfoInvokeShouldFailOnTokenSourceCancellation()
     {
         var testablePlatformServiceProvider = new TestablePlatformServiceProvider();
-        RunWithTestablePlatformService(testablePlatformServiceProvider, () =>
+        await RunWithTestablePlatformService(testablePlatformServiceProvider, async () =>
         {
             testablePlatformServiceProvider.MockThreadOperations.CallBase = true;
             PlatformServiceProvider.Instance = testablePlatformServiceProvider;
@@ -1589,7 +1593,7 @@ public void TestMethodInfoInvokeShouldFailOnTokenSourceCancellation()
                 TimeoutInfo = TimeoutInfo.FromTimeout(100000),
                 Executor = _testMethodAttribute,
             };
-            TestResult result = method.Invoke(null);
+            TestResult result = await method.InvokeAsync(null);
 
             Verify(result.Outcome == UTF.UnitTestOutcome.Timeout);
             Verify(result.TestFailureException!.Message.Equals("Test 'DummyTestMethod' was canceled", StringComparison.Ordinal));
@@ -1731,7 +1735,7 @@ public void ResolveArgumentsShouldReturnPopulatedParamsWithAllProvided()
 
     #region helper methods
 
-    private static void RunWithTestablePlatformService(TestablePlatformServiceProvider testablePlatformServiceProvider, Action action)
+    private static async Task RunWithTestablePlatformService(TestablePlatformServiceProvider testablePlatformServiceProvider, Func<Task> action)
     {
         try
         {
@@ -1740,7 +1744,7 @@ private static void RunWithTestablePlatformService(TestablePlatformServiceProvid
                 Returns(true).
                 Callback((Action a, int timeout, CancellationToken token) => a.Invoke());
 
-            action.Invoke();
+            await action();
         }
         finally
         {
---FILE---
@@ -1015,6 +1015,30 @@ public void GetTestMethodInfoShouldReportWarningIfCustomPropertyHasSameNameAsPre
         // Setting up the mock feels unnecessary when the original production implementation can work just fine.
         var typeCache = new TypeCache(new ReflectHelper());
         Type type = typeof(DummyTestClassWithTestMethods);
+        MethodInfo methodInfo = type.GetMethod("TestMethodWithTestCategoryAsCustomProperty")!;
+        var testMethod = new TestMethod(methodInfo.Name, type.FullName!, "A", isAsync: false);
+        var testContext = new TestContextImplementation(
+            testMethod,
+            new ThreadSafeStringWriter(null!, "test"),
+            new Dictionary<string, object?>());
+
+        TestMethodInfo? testMethodInfo = typeCache.GetTestMethodInfo(testMethod, testContext);
+
+        Verify(testMethodInfo is not null);
+        string expectedMessage = string.Format(
+            CultureInfo.InvariantCulture,
+            "UTA023: {0}: Cannot define predefined property {2} on method {1}.",
+            methodInfo.DeclaringType!.FullName!,
+            methodInfo.Name,
+            "TestCategory");
+        Verify(expectedMessage == testMethodInfo.NotRunnableReason);
+    }
+
+    public void GetTestMethodInfoShouldReportWarningIfCustomOwnerPropertyIsDefined()
+    {
+        // Test that [TestProperty("Owner", "value")] is still blocked
+        var typeCache = new TypeCache(new ReflectHelper());
+        Type type = typeof(DummyTestClassWithTestMethods);
         MethodInfo methodInfo = type.GetMethod("TestMethodWithOwnerAsCustomProperty")!;
         var testMethod = new TestMethod(methodInfo.Name, type.FullName!, "A", isAsync: false);
         var testContext = new TestContextImplementation(
@@ -1034,6 +1058,74 @@ public void GetTestMethodInfoShouldReportWarningIfCustomPropertyHasSameNameAsPre
         Verify(expectedMessage == testMethodInfo.NotRunnableReason);
     }
 
+    public void GetTestMethodInfoShouldReportWarningIfCustomPriorityPropertyIsDefined()
+    {
+        // Test that [TestProperty("Priority", "value")] is still blocked
+        var typeCache = new TypeCache(new ReflectHelper());
+        Type type = typeof(DummyTestClassWithTestMethods);
+        MethodInfo methodInfo = type.GetMethod("TestMethodWithPriorityAsCustomProperty")!;
+        var testMethod = new TestMethod(methodInfo.Name, type.FullName!, "A", isAsync: false);
+        var testContext = new TestContextImplementation(
+            testMethod,
+            new ThreadSafeStringWriter(null!, "test"),
+            new Dictionary<string, object?>());
+
+        TestMethodInfo? testMethodInfo = typeCache.GetTestMethodInfo(testMethod, testContext);
+
+        Verify(testMethodInfo is not null);
+        string expectedMessage = string.Format(
+            CultureInfo.InvariantCulture,
+            "UTA023: {0}: Cannot define predefined property {2} on method {1}.",
+            methodInfo.DeclaringType!.FullName!,
+            methodInfo.Name,
+            "Priority");
+        Verify(expectedMessage == testMethodInfo.NotRunnableReason);
+    }
+
+    public void GetTestMethodInfoShouldAllowActualOwnerAttribute()
+    {
+        // Test that the actual OwnerAttribute is allowed
+        var typeCache = new TypeCache(new ReflectHelper());
+        Type type = typeof(DummyTestClassWithTestMethods);
+        MethodInfo methodInfo = type.GetMethod("TestMethodWithActualOwnerAttribute")!;
+        var testMethod = new TestMethod(methodInfo.Name, type.FullName!, "A", isAsync: false);
+        var testContext = new TestContextImplementation(
+            testMethod,
+            new ThreadSafeStringWriter(null!, "test"),
+            new Dictionary<string, object?>());
+
+        TestMethodInfo? testMethodInfo = typeCache.GetTestMethodInfo(testMethod, testContext);
+
+        Verify(testMethodInfo is not null);
+        // Owner should be allowed - no NotRunnableReason should be set
+        Verify(string.IsNullOrEmpty(testMethodInfo.NotRunnableReason));
+        // The Owner property should be added to the test context
+        Verify(testContext.TryGetPropertyValue("Owner", out object? ownerValue));
+        Verify(ownerValue?.ToString() == "TestOwner");
+    }
+
+    public void GetTestMethodInfoShouldAllowActualPriorityAttribute()
+    {
+        // Test that the actual PriorityAttribute is allowed
+        var typeCache = new TypeCache(new ReflectHelper());
+        Type type = typeof(DummyTestClassWithTestMethods);
+        MethodInfo methodInfo = type.GetMethod("TestMethodWithActualPriorityAttribute")!;
+        var testMethod = new TestMethod(methodInfo.Name, type.FullName!, "A", isAsync: false);
+        var testContext = new TestContextImplementation(
+            testMethod,
+            new ThreadSafeStringWriter(null!, "test"),
+            new Dictionary<string, object?>());
+
+        TestMethodInfo? testMethodInfo = typeCache.GetTestMethodInfo(testMethod, testContext);
+
+        Verify(testMethodInfo is not null);
+        // Priority should be allowed - no NotRunnableReason should be set
+        Verify(string.IsNullOrEmpty(testMethodInfo.NotRunnableReason));
+        // The Priority property should be added to the test context
+        Verify(testContext.TryGetPropertyValue("Priority", out object? priorityValue));
+        Verify(priorityValue?.ToString() == "1");
+    }
+
     public void GetTestMethodInfoShouldReportWarningIfCustomPropertyNameIsEmpty()
     {
         // Not using _typeCache here which uses a mocked ReflectHelper which doesn't work well with this test.
@@ -1350,6 +1442,30 @@ public void TestMethodWithOwnerAsCustomProperty()
         {
         }
 
+        [TestMethod]
+        [TestProperty("TestCategory", "SomeCategory")]
+        public void TestMethodWithTestCategoryAsCustomProperty()
+        {
+        }
+
+        [TestMethod]
+        [Owner("TestOwner")]
+        public void TestMethodWithActualOwnerAttribute()
+        {
+        }
+
+        [TestMethod]
+        [Priority(1)]
+        public void TestMethodWithActualPriorityAttribute()
+        {
+        }
+
+        [TestMethod]
+        [TestProperty("Priority", "2")]
+        public void TestMethodWithPriorityAsCustomProperty()
+        {
+        }
+
         [TestMethod]
         [TestProperty("", "You")]
         public void TestMethodWithEmptyCustomPropertyName()
---FILE---
@@ -173,7 +173,7 @@ public void ToTestCaseShouldSetDeploymentItemPropertyIfPresent()
     public void ToTestCase_WhenStrategyIsLegacy_UsesDefaultTestCaseId()
     {
 #pragma warning disable CA2263 // Prefer generic overload when type is known
-        foreach (DynamicDataType dataType in EnumPolyfill.GetValues<DynamicDataType>())
+        foreach (DynamicDataType dataType in Enum.GetValues<DynamicDataType>())
         {
             var testCase = new UnitTestElement(new("MyMethod", "MyProduct.MyNamespace.MyClass", "MyAssembly", null, TestIdGenerationStrategy.Legacy) { DataType = dataType }).ToTestCase();
             var expectedTestCase = new TestCase(testCase.FullyQualifiedName, testCase.ExecutorUri, testCase.Source);
@@ -187,7 +187,7 @@ public void ToTestCase_WhenStrategyIsLegacy_UsesDefaultTestCaseId()
     public void ToTestCase_WhenStrategyIsDisplayName_DoesNotUseDefaultTestCaseId()
     {
 #pragma warning disable CA2263 // Prefer generic overload when type is known
-        foreach (DynamicDataType dataType in EnumPolyfill.GetValues<DynamicDataType>())
+        foreach (DynamicDataType dataType in Enum.GetValues<DynamicDataType>())
         {
             var testCase = new UnitTestElement(new("MyMethod", "MyProduct.MyNamespace.MyClass", "MyAssembly", null, TestIdGenerationStrategy.DisplayName) { DataType = dataType }).ToTestCase();
             var expectedTestCase = new TestCase(testCase.FullyQualifiedName, testCase.ExecutorUri, testCase.Source);
@@ -208,7 +208,7 @@ public void ToTestCase_WhenStrategyIsDisplayName_DoesNotUseDefaultTestCaseId()
     public void ToTestCase_WhenStrategyIsData_DoesNotUseDefaultTestCaseId()
     {
 #pragma warning disable CA2263 // Prefer generic overload when type is known
-        foreach (DynamicDataType dataType in EnumPolyfill.GetValues<DynamicDataType>())
+        foreach (DynamicDataType dataType in Enum.GetValues<DynamicDataType>())
         {
             var testCase = new UnitTestElement(new("MyMethod", "MyProduct.MyNamespace.MyClass", "MyAssembly", null, TestIdGenerationStrategy.FullyQualified) { DataType = dataType }).ToTestCase();
             var expectedTestCase = new TestCase(testCase.FullyQualifiedName, testCase.ExecutorUri, testCase.Source);
---FILE---
@@ -503,6 +503,51 @@ public async Task TrxReportEngine_GenerateReportAsync_FileAlreadyExists_WillRetr
         Assert.AreEqual(4, retryCount);
     }
 
+    [TestMethod]
+    public async Task TrxReportEngine_GenerateReportAsync_WithMetadataProperties_TrxHandlesProperties()
+    {
+        // Arrange
+        using MemoryFileStream memoryStream = new();
+        TrxReportEngine trxReportEngine = GenerateTrxReportEngine(1, 0,
+            new(
+                new PassedTestNodeStateProperty(),
+                new TestMetadataProperty("Owner", "ValueOfOwner"),
+                new TestMetadataProperty("Priority", "5"),
+                new TestMetadataProperty("MyProperty1", "MyValue1"),
+                new TestMetadataProperty("MyProperty2", "MyValue2")), memoryStream);
+
+        // Act
+        (string fileName, string? warning) = await trxReportEngine.GenerateReportAsync();
+
+        // Assert
+        Assert.IsNull(warning);
+        AssertExpectedTrxFileName(fileName);
+        Assert.IsNotNull(memoryStream.TrxContent);
+        XDocument xml = memoryStream.TrxContent;
+        AssertTrxOutcome(xml, "Completed");
+        string trxContent = xml.ToString();
+        string trxContentsPattern = @"
+    <UnitTest name=""TestMethod"" storage=""testapppath"" id=""b1e0b10f-442a-7875-e431-96fc1c27316b"" priority=""5"">
+      <Execution id="".+?"" />
+      <Owners>
+        <Owner name=""ValueOfOwner"" />
+      </Owners>
+      <Properties>
+        <Property>
+          <Key>MyProperty2</Key>
+          <Value>MyValue2</Value>
+        </Property>
+        <Property>
+          <Key>MyProperty1</Key>
+          <Value>MyValue1</Value>
+        </Property>
+      </Properties>
+      <TestMethod codeBase=""TestAppPath"" adapterTypeName=""executor:///"" name=""TestMethod"" />
+    </UnitTest>
+ ";
+        Assert.IsTrue(Regex.IsMatch(trxContent, trxContentsPattern));
+    }
+
     private static void AssertTrxOutcome(XDocument xml, string expectedOutcome)
     {
         Assert.IsNotNull(xml);
@@ -516,7 +561,7 @@ private static void AssertTrxOutcome(XDocument xml, string expectedOutcome)
     }
 
     private static void AssertExpectedTrxFileName(string fileName)
-           => Assert.IsTrue(fileName.Equals("_MachineName_0001-01-01_00_00_00.000.trx", StringComparison.Ordinal));
+           => Assert.IsTrue(fileName.Equals("_MachineName_0001-01-01_00_00_00.0000000.trx", StringComparison.Ordinal));
 
     private TrxReportEngine GenerateTrxReportEngine(int passedTestsCount, int failedTestsCount, PropertyBag propertyBag, MemoryFileStream memoryStream,
            bool? adapterSupportTrxCapability = null, int notExecutedTestsCount = 0, int timeoutTestsCount = 0,
---FILE---
@@ -133,7 +133,7 @@ public void ToTestNode_WhenTestResultHasFullyQualifiedTypeAndTrxEnabled_TestNode
 
         var testNode = testResult.ToTestNode(isTrxEnabled: true, useFullyQualifiedNameAsUid: false, null, new ConsoleCommandLineOptions(), ClientInfo);
 
-        Assert.AreEqual(1, testNode.Properties.OfType<TrxExceptionProperty>()?.Length);
+        Assert.AreEqual(0, testNode.Properties.OfType<TrxExceptionProperty>()?.Length);
         Assert.AreEqual("assembly.class", testNode.Properties.Single<TrxFullyQualifiedTypeNameProperty>().FullyQualifiedTypeName);
     }
 
---FILE---
@@ -38,7 +38,7 @@ public async Task ServerCanBeStartedAndAborted_TcpIp() => await RetryHelper.Retr
                     TestApplicationHooks testApplicationHooks = new();
                     string[] args = ["--no-banner", "--server", "--client-host", "localhost", "--client-port", $"{server.Port}", "--internal-testingplatform-skipbuildercheck"];
                     ITestApplicationBuilder builder = await TestApplication.CreateBuilderAsync(args);
-                    builder.TestHost.AddTestApplicationLifecycleCallbacks(_ => testApplicationHooks);
+                    builder.TestHost.AddTestHostApplicationLifetime(_ => testApplicationHooks);
                     builder.RegisterTestFramework(_ => new TestFrameworkCapabilities(), (_, __) => new MockTestAdapter());
                     var testApplication = (TestApplication)await builder.BuildAsync();
                     testApplication.ServiceProvider.GetRequiredService<SystemConsole>().SuppressOutput();
@@ -59,7 +59,7 @@ public async Task ServerCanInitialize()
         string[] args = ["--no-banner", "--server", "--client-port", $"{server.Port}", "--internal-testingplatform-skipbuildercheck"];
         TestApplicationHooks testApplicationHooks = new();
         ITestApplicationBuilder builder = await TestApplication.CreateBuilderAsync(args);
-        builder.TestHost.AddTestApplicationLifecycleCallbacks(_ => testApplicationHooks);
+        builder.TestHost.AddTestHostApplicationLifetime(_ => testApplicationHooks);
         builder.RegisterTestFramework(_ => new TestFrameworkCapabilities(), (_, __) => new MockTestAdapter());
         var testApplication = (TestApplication)await builder.BuildAsync();
         testApplication.ServiceProvider.GetRequiredService<SystemConsole>().SuppressOutput();
@@ -252,7 +252,7 @@ private static async Task WriteMessageAsync(StreamWriter writer, string message)
         await writer.FlushAsync();
     }
 
-    private sealed class TestApplicationHooks : ITestApplicationLifecycleCallbacks, IDisposable
+    private sealed class TestApplicationHooks : ITestHostApplicationLifetime, IDisposable
     {
         private readonly SemaphoreSlim _waitForBeforeRunAsync = new(0, 1);
 
---FILE---
@@ -32,7 +32,10 @@ public void GetService_InternalExtension_ShouldNotReturn()
         Assert.IsNull(_serviceProvider.GetService<IDataConsumer>());
 
         _serviceProvider.AddService(new TestApplicationLifecycleCallbacks());
+#pragma warning disable CS0618 // Type or member is obsolete
         Assert.IsNull(_serviceProvider.GetService<ITestApplicationLifecycleCallbacks>());
+#pragma warning restore CS0618 // Type or member is obsolete
+        Assert.IsNull(_serviceProvider.GetService<ITestHostApplicationLifetime>());
     }
 
     [TestMethod]
@@ -51,7 +54,10 @@ public void GetServiceInternal_InternalExtension_ShouldReturn()
         Assert.IsNotNull(_serviceProvider.GetServiceInternal<IDataConsumer>());
 
         _serviceProvider.AddService(new TestApplicationLifecycleCallbacks());
+#pragma warning disable CS0618 // Type or member is obsolete
         Assert.IsNotNull(_serviceProvider.GetServiceInternal<ITestApplicationLifecycleCallbacks>());
+#pragma warning restore CS0618 // Type or member is obsolete
+        Assert.IsNotNull(_serviceProvider.GetServiceInternal<ITestHostApplicationLifetime>());
     }
 
     [TestMethod]
@@ -155,7 +161,10 @@ public void GetServicesInternal_ExtensionMethod_InternalExtension_ShouldReturn()
         _serviceProvider.AddService(new TestApplicationLifecycleCallbacks());
         _serviceProvider.AddService(new TestApplicationLifecycleCallbacks());
 
+#pragma warning disable CS0618 // Type or member is obsolete
         Assert.AreEqual(2, _serviceProvider.GetServicesInternal<ITestApplicationLifecycleCallbacks>().Count());
+#pragma warning restore CS0618 // Type or member is obsolete
+        Assert.AreEqual(2, _serviceProvider.GetServicesInternal<ITestHostApplicationLifetime>().Count());
     }
 
     [TestMethod]
@@ -164,7 +173,10 @@ public void GetServicesInternal_InternalExtension_ShouldNotReturn()
         _serviceProvider.AddService(new TestApplicationLifecycleCallbacks());
         _serviceProvider.AddService(new TestApplicationLifecycleCallbacks());
 
+#pragma warning disable CS0618 // Type or member is obsolete
         Assert.AreEqual(0, _serviceProvider.GetServicesInternal(typeof(ITestApplicationLifecycleCallbacks), stopAtFirst: false, skipInternalOnlyExtensions: true).Count());
+#pragma warning restore CS0618 // Type or member is obsolete
+        Assert.AreEqual(0, _serviceProvider.GetServicesInternal(typeof(ITestHostApplicationLifetime), stopAtFirst: false, skipInternalOnlyExtensions: true).Count());
     }
 
     [TestMethod]
@@ -173,7 +185,10 @@ public void GetServicesInternal_InternalExtension_ShouldReturn()
         _serviceProvider.AddService(new TestApplicationLifecycleCallbacks());
         _serviceProvider.AddService(new TestApplicationLifecycleCallbacks());
 
+#pragma warning disable CS0618 // Type or member is obsolete
         Assert.AreEqual(2, _serviceProvider.GetServicesInternal(typeof(ITestApplicationLifecycleCallbacks), stopAtFirst: false, skipInternalOnlyExtensions: false).Count());
+#pragma warning restore CS0618 // Type or member is obsolete
+        Assert.AreEqual(2, _serviceProvider.GetServicesInternal(typeof(ITestHostApplicationLifetime), stopAtFirst: false, skipInternalOnlyExtensions: false).Count());
     }
 
     [TestMethod]
@@ -182,7 +197,10 @@ public void GetServicesInternal_InternalExtension_FirstOnly_ShouldReturnOne()
         _serviceProvider.AddService(new TestApplicationLifecycleCallbacks());
         _serviceProvider.AddService(new TestApplicationLifecycleCallbacks());
 
+#pragma warning disable CS0618 // Type or member is obsolete
         Assert.AreEqual(1, _serviceProvider.GetServicesInternal(typeof(ITestApplicationLifecycleCallbacks), stopAtFirst: true, skipInternalOnlyExtensions: false).Count());
+#pragma warning restore CS0618 // Type or member is obsolete
+        Assert.AreEqual(1, _serviceProvider.GetServicesInternal(typeof(ITestHostApplicationLifetime), stopAtFirst: true, skipInternalOnlyExtensions: false).Count());
     }
 
     [TestMethod]
@@ -191,7 +209,10 @@ public void GetServiceInternal_InternalExtension_ShouldReturnOne()
         _serviceProvider.AddService(new TestApplicationLifecycleCallbacks());
         _serviceProvider.AddService(new TestApplicationLifecycleCallbacks());
 
+#pragma warning disable CS0618 // Type or member is obsolete
         Assert.IsNotNull(_serviceProvider.GetServiceInternal(typeof(ITestApplicationLifecycleCallbacks), skipInternalOnlyExtensions: false));
+#pragma warning restore CS0618 // Type or member is obsolete
+        Assert.IsNotNull(_serviceProvider.GetServiceInternal(typeof(ITestHostApplicationLifetime), skipInternalOnlyExtensions: false));
     }
 
     [TestMethod]
@@ -200,7 +221,10 @@ public void GetServiceInternal_InternalExtension_SkipInternalOnlyExtensions_Shou
         _serviceProvider.AddService(new TestApplicationLifecycleCallbacks());
         _serviceProvider.AddService(new TestApplicationLifecycleCallbacks());
 
+#pragma warning disable CS0618 // Type or member is obsolete
         Assert.IsNull(_serviceProvider.GetServiceInternal(typeof(ITestApplicationLifecycleCallbacks), skipInternalOnlyExtensions: true));
+#pragma warning restore CS0618 // Type or member is obsolete
+        Assert.IsNull(_serviceProvider.GetServiceInternal(typeof(ITestHostApplicationLifetime), skipInternalOnlyExtensions: true));
     }
 
     private sealed class TestFramework : ITestFramework
@@ -294,7 +318,7 @@ private sealed class DataConsumer : IDataConsumer
         public Task<bool> IsEnabledAsync() => throw new NotImplementedException();
     }
 
-    private sealed class TestApplicationLifecycleCallbacks : ITestApplicationLifecycleCallbacks
+    private sealed class TestApplicationLifecycleCallbacks : ITestHostApplicationLifetime
     {
         public string Uid => throw new NotImplementedException();
 
---FILE---
@@ -30,8 +30,8 @@ public TestApplicationBuilderTests()
     public async Task TestApplicationLifecycleCallbacks_DuplicatedId_ShouldFail()
     {
         TestHostManager testHostManager = new();
-        testHostManager.AddTestApplicationLifecycleCallbacks(_ => new ApplicationLifecycleCallbacks("duplicatedId"));
-        testHostManager.AddTestApplicationLifecycleCallbacks(_ => new ApplicationLifecycleCallbacks("duplicatedId"));
+        testHostManager.AddTestHostApplicationLifetime(_ => new ApplicationLifecycleCallbacks("duplicatedId"));
+        testHostManager.AddTestHostApplicationLifetime(_ => new ApplicationLifecycleCallbacks("duplicatedId"));
         InvalidOperationException invalidOperationException = await Assert.ThrowsExceptionAsync<InvalidOperationException>(() => testHostManager.BuildTestApplicationLifecycleCallbackAsync(_serviceProvider));
         Assert.IsTrue(invalidOperationException.Message.Contains("duplicatedId") && invalidOperationException.Message.Contains(typeof(ApplicationLifecycleCallbacks).ToString()));
     }
@@ -345,7 +345,7 @@ private sealed class Consumer : IDataConsumer
         public Task ConsumeAsync(IDataProducer dataProducer, IData value, CancellationToken cancellationToken) => throw new NotImplementedException();
     }
 
-    private sealed class ApplicationLifecycleCallbacks : ITestApplicationLifecycleCallbacks
+    private sealed class ApplicationLifecycleCallbacks : ITestHostApplicationLifetime
     {
         public ApplicationLifecycleCallbacks(string id) => Uid = id;
 
---FILE---
@@ -19,14 +19,13 @@ public partial class AssertTests : TestContainer
     /// </summary>
     /// <typeparam name="T">The type parameter.</typeparam>
     /// <param name="handler">The handler instance.</param>
-    /// <param name="assertionName">The assertion name.</param>
     /// <returns>The exception message thrown by ComputeAssertion.</returns>
-    private static string GetComputeAssertionExceptionMessage<T>(Assert.AssertSingleInterpolatedStringHandler<T> handler, string assertionName)
+    private static string GetComputeAssertionExceptionMessage<T>(Assert.AssertSingleInterpolatedStringHandler<T> handler)
     {
         try
         {
             // This call is expected to throw when _builder is not null.
-            _ = handler.ComputeAssertion(assertionName);
+            _ = handler.ComputeAssertion();
         }
         catch (Exception ex)
         {
@@ -52,7 +51,7 @@ public void ComputeAssertion_WhenCollectionHasSingleElement_ReturnsElement()
         shouldAppend.Should().BeFalse();
 
         // Act
-        int result = handler.ComputeAssertion("ContainsSingle");
+        int result = handler.ComputeAssertion();
 
         // Assert
         result.Should().Be(singleItem);
@@ -69,7 +68,7 @@ public void ComputeAssertion_WhenCollectionDoesNotHaveSingleElement_ThrowsExcept
         shouldAppend.Should().BeTrue();
 
         // Act
-        string exMsg = GetComputeAssertionExceptionMessage(handler, "ContainsSingle");
+        string exMsg = GetComputeAssertionExceptionMessage(handler);
 
         // Assert: verify that the exception message contains expected parts.
         exMsg.Should().Contain("ContainsSingle");
@@ -93,7 +92,7 @@ public void AppendLiteral_WhenCalled_AppendsLiteralText()
         handler.AppendLiteral(literal);
 
         // Act
-        string exMsg = GetComputeAssertionExceptionMessage(handler, "ContainsSingle");
+        string exMsg = GetComputeAssertionExceptionMessage(handler);
 
         // Assert: the exception message should contain the literal appended.
         exMsg.Should().Contain(literal);
@@ -112,7 +111,7 @@ public void AppendFormatted_GenericValue_WithoutFormat_AppendsValue()
         handler.AppendFormatted(value);
 
         // Act
-        string exMsg = GetComputeAssertionExceptionMessage(handler, "ContainsSingle");
+        string exMsg = GetComputeAssertionExceptionMessage(handler);
 
         // Assert
         exMsg.Should().Contain(value);
@@ -132,7 +131,7 @@ public void AppendFormatted_GenericValue_WithFormat_AppendsFormattedValue()
         handler.AppendFormatted(value, format);
 
         // Act
-        string exMsg = GetComputeAssertionExceptionMessage(handler, "ContainsSingle");
+        string exMsg = GetComputeAssertionExceptionMessage(handler);
 
         // Assert: Check if the value was formatted accordingly ("00123")
         exMsg.Should().Contain("00123");
@@ -152,7 +151,7 @@ public void AppendFormatted_GenericValue_WithAlignment_AppendsAlignedValue()
         handler.AppendFormatted(value, alignment);
 
         // Act
-        string exMsg = GetComputeAssertionExceptionMessage(handler, "ContainsSingle");
+        string exMsg = GetComputeAssertionExceptionMessage(handler);
 
         // Assert: alignment is applied via StringBuilder.AppendFormat so result should contain formatted spacing.
         exMsg.Should().Contain("3.14");
@@ -173,7 +172,7 @@ public void AppendFormatted_GenericValue_WithAlignmentAndFormat_AppendsFormatted
         handler.AppendFormatted(value, alignment, format);
 
         // Act
-        string exMsg = GetComputeAssertionExceptionMessage(handler, "ContainsSingle");
+        string exMsg = GetComputeAssertionExceptionMessage(handler);
 
         // Assert: formatted year "2023" should appear.
         exMsg.Should().Contain("2023");
@@ -192,7 +191,7 @@ public void AppendFormatted_StringValue_WithoutAdditionalParameters_AppendsStrin
         handler.AppendFormatted(value);
 
         // Act
-        string exMsg = GetComputeAssertionExceptionMessage(handler, "ContainsSingle");
+        string exMsg = GetComputeAssertionExceptionMessage(handler);
 
         // Assert
         exMsg.Should().Contain(value);
@@ -213,7 +212,7 @@ public void AppendFormatted_StringValue_WithAlignmentAndFormat_AppendsFormattedS
         handler.AppendFormatted(value, alignment, format);
 
         // Act
-        string exMsg = GetComputeAssertionExceptionMessage(handler, "ContainsSingle");
+        string exMsg = GetComputeAssertionExceptionMessage(handler);
 
         // Assert
         exMsg.Should().Contain(value);
@@ -234,7 +233,7 @@ public void AppendFormatted_ObjectValue_WithAlignmentAndFormat_AppendsFormattedO
         handler.AppendFormatted(value, alignment, format);
 
         // Act
-        string exMsg = GetComputeAssertionExceptionMessage(handler, "ContainsSingle");
+        string exMsg = GetComputeAssertionExceptionMessage(handler);
 
         // Assert: Formatted value should appear (e.g. "099").
         exMsg.Should().Contain("099");
@@ -254,7 +253,7 @@ public void AppendFormatted_ReadOnlySpan_AppendsSpanValue()
         handler.AppendFormatted(spanValue);
 
         // Act
-        string exMsg = GetComputeAssertionExceptionMessage(handler, "ContainsSingle");
+        string exMsg = GetComputeAssertionExceptionMessage(handler);
 
         // Assert
         exMsg.Should().Contain("SpanText");
@@ -309,7 +308,7 @@ public void ContainsSingle_InterpolatedHandler_WithMultipleElements_ThrowsExcept
         Action action = () => Assert.ContainsSingle(collection, ref handler);
 
         // Assert
-        action.Should().Throw<AssertFailedException>().WithMessage("*1*");
+        action.Should().Throw<AssertFailedException>().WithMessage("Assert.ContainsSingle failed. Expected collection to contain exactly one element but found 3 element(s). ");
     }
 
     /// <summary>
@@ -643,7 +642,7 @@ public void ContainsSinglePredicate_NoItemMatches_ThrowsException()
         Action action = () => Assert.ContainsSingle(x => x % 2 == 0, collection);
 
         // Assert
-        action.Should().Throw<AssertFailedException>().WithMessage("*Expected collection of size 1. Actual: 0*");
+        action.Should().Throw<AssertFailedException>().WithMessage("*Expected exactly one item to match the predicate but found 0 item(s)*");
     }
 
     /// <summary>
@@ -659,20 +658,20 @@ public void ContainsSinglePredicate_MultipleItemsMatch_ThrowsException()
         Action action = () => Assert.ContainsSingle(x => x % 2 == 0, collection);
 
         // Assert
-        action.Should().Throw<AssertFailedException>().WithMessage("*Expected collection of size 1. Actual: 4*");
+        action.Should().Throw<AssertFailedException>().WithMessage("*Expected exactly one item to match the predicate but found 4 item(s)*");
     }
 
     /// <summary>
     /// Tests the ContainsSingle method with predicate and formatted message when no elements match.
     /// Expects an exception with the custom message.
     /// </summary>
-    public void ContainsSinglePredicate_WithMessageAndParams_NoItemMatches_ThrowsException()
+    public void ContainsSinglePredicate_WithMessage_NoItemMatches_ThrowsException()
     {
         // Arrange
         var collection = new List<int> { 1, 3, 5 };
 
         // Act
-        Action action = () => Assert.ContainsSingle(x => x % 2 == 0, collection, "No even numbers found in collection with {0} items", collection.Count);
+        Action action = () => Assert.ContainsSingle(x => x % 2 == 0, collection, $"No even numbers found in collection with {collection.Count} items");
 
         // Assert
         action.Should().Throw<AssertFailedException>().WithMessage("*No even numbers found in collection with 3 items*");
@@ -682,13 +681,13 @@ public void ContainsSinglePredicate_WithMessageAndParams_NoItemMatches_ThrowsExc
     /// Tests the ContainsSingle method with predicate and formatted message when multiple elements match.
     /// Expects an exception with the custom message.
     /// </summary>
-    public void ContainsSinglePredicate_WithMessageAndParams_MultipleItemsMatch_ThrowsException()
+    public void ContainsSinglePredicate_WithMessage_MultipleItemsMatch_ThrowsException()
     {
         // Arrange
         var collection = new List<int> { 2, 4, 6 };
 
         // Act
-        Action action = () => Assert.ContainsSingle(x => x % 2 == 0, collection, "Too many even numbers found: {0}", collection.Count);
+        Action action = () => Assert.ContainsSingle(x => x % 2 == 0, collection, $"Too many even numbers found: {collection.Count}");
 
         // Assert
         action.Should().Throw<AssertFailedException>().WithMessage("*Too many even numbers found: 3*");
@@ -730,6 +729,70 @@ public void ContainsSinglePredicate_WithNullValues_OneItemMatches_ReturnsElement
         result.Should().BeNull();
     }
 
+    #region New Error Message Tests
+
+    /// <summary>
+    /// Tests that Contains (item) failure shows specific error message.
+    /// </summary>
+    public void Contains_ItemNotFound_ShowsSpecificErrorMessage()
+    {
+        // Arrange
+        var collection = new List<int> { 1, 2, 3 };
+
+        // Act
+        Action action = () => Assert.Contains(5, collection);
+
+        // Assert
+        action.Should().Throw<AssertFailedException>().WithMessage("*Expected collection to contain the specified item*");
+    }
+
+    /// <summary>
+    /// Tests that Contains (predicate) failure shows specific error message.
+    /// </summary>
+    public void Contains_PredicateNotMatched_ShowsSpecificErrorMessage()
+    {
+        // Arrange
+        var collection = new List<int> { 1, 3, 5 };
+
+        // Act
+        Action action = () => Assert.Contains(x => x % 2 == 0, collection);
+
+        // Assert
+        action.Should().Throw<AssertFailedException>().WithMessage("*Expected at least one item to match the predicate*");
+    }
+
+    /// <summary>
+    /// Tests that DoesNotContain (item) failure shows specific error message.
+    /// </summary>
+    public void DoesNotContain_ItemFound_ShowsSpecificErrorMessage()
+    {
+        // Arrange
+        var collection = new List<int> { 1, 2, 3 };
+
+        // Act
+        Action action = () => Assert.DoesNotContain(2, collection);
+
+        // Assert
+        action.Should().Throw<AssertFailedException>().WithMessage("*Expected collection to not contain the specified item*");
+    }
+
+    /// <summary>
+    /// Tests that DoesNotContain (predicate) failure shows specific error message.
+    /// </summary>
+    public void DoesNotContain_PredicateMatched_ShowsSpecificErrorMessage()
+    {
+        // Arrange
+        var collection = new List<int> { 1, 2, 3 };
+
+        // Act
+        Action action = () => Assert.DoesNotContain(x => x % 2 == 0, collection);
+
+        // Assert
+        action.Should().Throw<AssertFailedException>().WithMessage("*Expected no items to match the predicate*");
+    }
+
+    #endregion
+
     private record Person(string Name, int Age);
 
     #endregion
---FILE---
@@ -0,0 +1,317 @@
+﻿// Copyright (c) Microsoft Corporation. All rights reserved.
+// Licensed under the MIT license. See LICENSE file in the project root for full license information.
+
+using FluentAssertions;
+
+using TestFramework.ForTestingMSTest;
+
+namespace Microsoft.VisualStudio.TestPlatform.TestFramework.UnitTests;
+
+public partial class AssertTests : TestContainer
+{
+    #region IsGreaterThan tests
+
+    public void IsGreaterThanShouldNotThrowWhenActualIsGreater() =>
+        Assert.IsGreaterThan(5, 10);
+
+    public void IsGreaterThanShouldWorkWithReferenceTypes() =>
+        Assert.IsGreaterThan("a", "b");
+
+    public void IsGreaterThanShouldThrowWhenActualIsNotGreater()
+    {
+        // Act
+        Action action = () => Assert.IsGreaterThan(10, 5);
+
+        // Assert
+        action.Should().Throw<AssertFailedException>();
+    }
+
+    public void IsGreaterThanShouldThrowWhenBothAreEqual()
+    {
+        // Act
+        Action action = () => Assert.IsGreaterThan(5, 5);
+
+        // Assert
+        action.Should().Throw<AssertFailedException>();
+    }
+
+    public void IsGreaterThanShouldThrowWithMessage()
+    {
+        // Act
+        Action action = () => Assert.IsGreaterThan(10, 5, "A Message");
+
+        // Assert
+        action.Should().Throw<AssertFailedException>()
+            .WithMessage("Assert.IsGreaterThan failed. Actual value <5> is not greater than expected value <10>. A Message");
+    }
+
+    public void IsGreaterThanShouldWorkWithDoubles() =>
+        Assert.IsGreaterThan(5.0, 5.5);
+
+    public void IsGreaterThanShouldThrowWithDoubles()
+    {
+        // Act
+        Action action = () => Assert.IsGreaterThan(5.5, 5.0);
+
+        // Assert
+        action.Should().Throw<AssertFailedException>();
+    }
+
+    #endregion
+
+    #region IsGreaterThanOrEqualTo tests
+
+    public void IsGreaterThanOrEqualToShouldNotThrowWhenActualIsGreater() =>
+        Assert.IsGreaterThanOrEqualTo(5, 10);
+
+    public void IsGreaterThanOrEqualToShouldWorkWithReferenceTypes() =>
+        Assert.IsGreaterThanOrEqualTo("a", "b");
+
+    public void IsGreaterThanOrEqualToShouldNotThrowWhenBothAreEqual() =>
+        Assert.IsGreaterThanOrEqualTo(5, 5);
+
+    public void IsGreaterThanOrEqualToShouldThrowWhenActualIsLess()
+    {
+        // Act
+        Action action = () => Assert.IsGreaterThanOrEqualTo(10, 5);
+
+        // Assert
+        action.Should().Throw<AssertFailedException>();
+    }
+
+    public void IsGreaterThanOrEqualToShouldThrowWithMessage()
+    {
+        // Act
+        Action action = () => Assert.IsGreaterThanOrEqualTo(10, 5, "A Message");
+
+        // Assert
+        action.Should().Throw<AssertFailedException>()
+            .WithMessage("Assert.IsGreaterThanOrEqualTo failed. Actual value <5> is not greater than or equal to expected value <10>. A Message");
+    }
+
+    public void IsGreaterThanOrEqualToShouldWorkWithDoubles() =>
+        Assert.IsGreaterThanOrEqualTo(5.0, 5.5);
+
+    public void IsGreaterThanOrEqualToShouldWorkWithEqualDoubles() =>
+        Assert.IsGreaterThanOrEqualTo(5.5, 5.5);
+
+    #endregion
+
+    #region IsLessThan tests
+
+    public void IsLessThanShouldNotThrowWhenActualIsLess() =>
+        Assert.IsLessThan(10, 5);
+
+    public void IsLessThanShouldWorkWithReferenceTypes() =>
+        Assert.IsLessThan("b", "a");
+
+    public void IsLessThanShouldThrowWhenActualIsNotLess()
+    {
+        // Act
+        Action action = () => Assert.IsLessThan(5, 10);
+
+        // Assert
+        action.Should().Throw<AssertFailedException>();
+    }
+
+    public void IsLessThanShouldThrowWhenBothAreEqual()
+    {
+        // Act
+        Action action = () => Assert.IsLessThan(5, 5);
+
+        // Assert
+        action.Should().Throw<AssertFailedException>();
+    }
+
+    public void IsLessThanShouldThrowWithMessage()
+    {
+        // Act
+        Action action = () => Assert.IsLessThan(5, 10, "A Message");
+
+        // Assert
+        action.Should().Throw<AssertFailedException>()
+            .WithMessage("Assert.IsLessThan failed. Actual value <10> is not less than expected value <5>. A Message");
+    }
+
+    public void IsLessThanShouldWorkWithDoubles() =>
+        Assert.IsLessThan(5.5, 5.0);
+
+    public void IsLessThanShouldThrowWithDoubles()
+    {
+        // Act
+        Action action = () => Assert.IsLessThan(5.0, 5.5);
+
+        // Assert
+        action.Should().Throw<AssertFailedException>();
+    }
+
+    #endregion
+
+    #region IsLessThanOrEqualTo tests
+
+    public void IsLessThanOrEqualToShouldNotThrowWhenActualIsLess() =>
+        Assert.IsLessThanOrEqualTo(10, 5);
+
+    public void IsLessThanOrEqualToShouldWorkWithReferenceTypes() =>
+        Assert.IsLessThanOrEqualTo("b", "a");
+
+    public void IsLessThanOrEqualToShouldNotThrowWhenBothAreEqual() =>
+        Assert.IsLessThanOrEqualTo(5, 5);
+
+    public void IsLessThanOrEqualToShouldThrowWhenActualIsGreater()
+    {
+        // Act
+        Action action = () => Assert.IsLessThanOrEqualTo(5, 10);
+
+        // Assert
+        action.Should().Throw<AssertFailedException>();
+    }
+
+    public void IsLessThanOrEqualToShouldThrowWithMessage()
+    {
+        // Act
+        Action action = () => Assert.IsLessThanOrEqualTo(5, 10, "A Message");
+
+        // Assert
+        action.Should().Throw<AssertFailedException>()
+            .WithMessage("Assert.IsLessThanOrEqualTo failed. Actual value <10> is not less than or equal to expected value <5>. A Message");
+    }
+
+    public void IsLessThanOrEqualToShouldWorkWithDoubles() =>
+        Assert.IsLessThanOrEqualTo(5.5, 5.0);
+
+    public void IsLessThanOrEqualToShouldWorkWithEqualDoubles() =>
+        Assert.IsLessThanOrEqualTo(5.5, 5.5);
+
+    #endregion
+
+    #region IsPositive tests
+
+    public void IsPositiveShouldNotThrowForPositiveNumber() =>
+        Assert.IsPositive(5);
+
+    public void IsPositiveShouldThrowForZero()
+    {
+        // Act
+        Action action = () => Assert.IsPositive(0);
+
+        // Assert
+        action.Should().Throw<AssertFailedException>();
+    }
+
+    public void IsPositiveShouldThrowForNegativeNumber()
+    {
+        // Act
+        Action action = () => Assert.IsPositive(-5);
+
+        // Assert
+        action.Should().Throw<AssertFailedException>();
+    }
+
+    public void IsPositiveShouldThrowForNaN()
+    {
+        // Act
+        Action action = () => Assert.IsPositive(float.NaN);
+
+        // Assert
+        action.Should().Throw<AssertFailedException>();
+    }
+
+    public void IsPositiveShouldThrowForDoubleNaN()
+    {
+        // Act
+        Action action = () => Assert.IsPositive(double.NaN);
+
+        // Assert
+        action.Should().Throw<AssertFailedException>();
+    }
+
+    public void IsPositiveShouldThrowWithMessage()
+    {
+        // Act
+        Action action = () => Assert.IsPositive(-5, "A Message");
+
+        // Assert
+        action.Should().Throw<AssertFailedException>()
+            .WithMessage("Assert.IsPositive failed. Expected value <-5> to be positive. A Message");
+    }
+
+    public void IsPositiveShouldWorkWithDoubles() =>
+        Assert.IsPositive(5.5);
+
+    public void IsPositiveShouldThrowForZeroDouble()
+    {
+        // Act
+        Action action = () => Assert.IsPositive(0.0);
+
+        // Assert
+        action.Should().Throw<AssertFailedException>();
+    }
+
+    #endregion
+
+    #region IsNegative tests
+
+    public void IsNegativeShouldNotThrowForNegativeNumber() =>
+        Assert.IsNegative(-5);
+
+    public void IsNegativeShouldThrowForZero()
+    {
+        // Act
+        Action action = () => Assert.IsNegative(0);
+
+        // Assert
+        action.Should().Throw<AssertFailedException>();
+    }
+
+    public void IsNegativeShouldThrowForPositiveNumber()
+    {
+        // Act
+        Action action = () => Assert.IsNegative(5);
+
+        // Assert
+        action.Should().Throw<AssertFailedException>();
+    }
+
+    public void IsNegativeShouldThrowForNaN()
+    {
+        // Act
+        Action action = () => Assert.IsNegative(float.NaN);
+
+        // Assert
+        action.Should().Throw<AssertFailedException>();
+    }
+
+    public void IsNegativeShouldThrowForDoubleNaN()
+    {
+        // Act
+        Action action = () => Assert.IsNegative(double.NaN);
+
+        // Assert
+        action.Should().Throw<AssertFailedException>();
+    }
+
+    public void IsNegativeShouldThrowWithMessage()
+    {
+        // Act
+        Action action = () => Assert.IsNegative(5, "A Message");
+
+        // Assert
+        action.Should().Throw<AssertFailedException>()
+            .WithMessage("Assert.IsNegative failed. Expected value <5> to be negative. A Message");
+    }
+
+    public void IsNegativeShouldWorkWithDoubles() =>
+        Assert.IsNegative(-5.5);
+
+    public void IsNegativeShouldThrowForZeroDouble()
+    {
+        // Act
+        Action action = () => Assert.IsNegative(0.0);
+
+        // Assert
+        action.Should().Throw<AssertFailedException>();
+    }
+
+    #endregion
+}
---FILE---
@@ -88,17 +88,16 @@ public void IsInRange_WithCustomMessage_IncludesCustomMessage()
             .And.Contain(customMessage);
     }
 
-    public void IsInRange_WithMessageAndParameters_FormatsMessage()
+    public void IsInRange_WithMessage_FormatsMessage()
     {
         // Arrange
         int minValue = 1;
         int maxValue = 5;
         int value = 10;
-        string messageFormat = "Test with parameter: {0}";
-        string parameter = "TestValue";
+        string message = "Test with parameter: TestValue";
 
         // Act
-        Action action = () => Assert.IsInRange(minValue, maxValue, value, messageFormat, parameter);
+        Action action = () => Assert.IsInRange(minValue, maxValue, value, message);
 
         // Assert
         action.Should().ThrowExactly<AssertFailedException>()
@@ -162,7 +161,7 @@ public void IsInRange_WithNullMessage_DoesNotThrow()
         int value = 3;
 
         // Act & Assert
-        Assert.IsInRange(minValue, maxValue, value, null);
+        Assert.IsInRange(minValue, maxValue, value, null!);
     }
 
     public void IsInRange_WithEmptyMessage_DoesNotThrow()
@@ -176,15 +175,15 @@ public void IsInRange_WithEmptyMessage_DoesNotThrow()
         Assert.IsInRange(minValue, maxValue, value, string.Empty);
     }
 
-    public void IsInRange_WithNullParameters_DoesNotThrow()
+    public void IsInRange_WithMessage_DoesNotThrow()
     {
         // Arrange
         int minValue = 1;
         int maxValue = 5;
         int value = 3;
 
         // Act & Assert
-        Assert.IsInRange(minValue, maxValue, value, "Test message", null);
+        Assert.IsInRange(minValue, maxValue, value, "Test message");
     }
 
     public void IsInRange_WithAllNegativeValuesInRange_DoesNotThrow()
---FILE---
@@ -92,33 +92,33 @@ public void Single_InterpolatedString_WhenOneItem_ShouldPass()
     public void Single_WhenNoItems_ShouldFail()
     {
         Exception ex = VerifyThrows(() => Assert.ContainsSingle(Array.Empty<int>()));
-        Verify(ex.Message == "Assert.ContainsSingle failed. Expected collection of size 1. Actual: 0. ");
+        Verify(ex.Message == "Assert.ContainsSingle failed. Expected collection to contain exactly one element but found 0 element(s). ");
     }
 
     public void Single_WhenMultipleItems_ShouldFail()
     {
         Exception ex = VerifyThrows(() => Assert.ContainsSingle([1, 2, 3]));
-        Verify(ex.Message == "Assert.ContainsSingle failed. Expected collection of size 1. Actual: 3. ");
+        Verify(ex.Message == "Assert.ContainsSingle failed. Expected collection to contain exactly one element but found 3 element(s). ");
     }
 
     public void Single_MessageArgs_WhenNoItem_ShouldFail()
     {
         Exception ex = VerifyThrows(() => Assert.ContainsSingle(Array.Empty<float>(), "User-provided message: System.Object type: {0}", new object().GetType()));
-        Verify(ex.Message == "Assert.ContainsSingle failed. Expected collection of size 1. Actual: 0. User-provided message: System.Object type: System.Object");
+        Verify(ex.Message == "Assert.ContainsSingle failed. Expected collection to contain exactly one element but found 0 element(s). User-provided message: System.Object type: System.Object");
     }
 
     public void Single_MessageArgs_WhenMultipleItems_ShouldFail()
     {
         Exception ex = VerifyThrows(() => Assert.ContainsSingle([1, 2, 3], "User-provided message: System.Object type: {0}", new object().GetType()));
-        Verify(ex.Message == "Assert.ContainsSingle failed. Expected collection of size 1. Actual: 3. User-provided message: System.Object type: System.Object");
+        Verify(ex.Message == "Assert.ContainsSingle failed. Expected collection to contain exactly one element but found 3 element(s). User-provided message: System.Object type: System.Object");
     }
 
     public async Task Single_InterpolatedString_WhenNoItem_ShouldFail()
     {
         DummyClassTrackingToStringCalls o = new();
         DateTime dateTime = DateTime.Now;
         Exception ex = await VerifyThrowsAsync(async () => Assert.ContainsSingle(Array.Empty<int>(), $"User-provided message. {o}, {o,35}, {await GetHelloStringAsync()}, {new DummyIFormattable()}, {dateTime:tt}, {dateTime,5:tt}"));
-        Verify(ex.Message == $"Assert.ContainsSingle failed. Expected collection of size 1. Actual: 0. User-provided message. DummyClassTrackingToStringCalls,     DummyClassTrackingToStringCalls, Hello, DummyIFormattable.ToString(), {string.Format(null, "{0:tt}", dateTime)}, {string.Format(null, "{0,5:tt}", dateTime)}");
+        Verify(ex.Message == $"Assert.ContainsSingle failed. Expected collection to contain exactly one element but found 0 element(s). User-provided message. DummyClassTrackingToStringCalls,     DummyClassTrackingToStringCalls, Hello, DummyIFormattable.ToString(), {string.Format(null, "{0:tt}", dateTime)}, {string.Format(null, "{0,5:tt}", dateTime)}");
         Verify(o.WasToStringCalled);
     }
 
@@ -127,7 +127,7 @@ public async Task Single_InterpolatedString_WhenMultipleItems_ShouldFail()
         DummyClassTrackingToStringCalls o = new();
         DateTime dateTime = DateTime.Now;
         Exception ex = await VerifyThrowsAsync(async () => Assert.ContainsSingle([1, 2, 3], $"User-provided message. {o}, {o,35}, {await GetHelloStringAsync()}, {new DummyIFormattable()}, {dateTime:tt}, {dateTime,5:tt}"));
-        Verify(ex.Message == $"Assert.ContainsSingle failed. Expected collection of size 1. Actual: 3. User-provided message. DummyClassTrackingToStringCalls,     DummyClassTrackingToStringCalls, Hello, DummyIFormattable.ToString(), {string.Format(null, "{0:tt}", dateTime)}, {string.Format(null, "{0,5:tt}", dateTime)}");
+        Verify(ex.Message == $"Assert.ContainsSingle failed. Expected collection to contain exactly one element but found 3 element(s). User-provided message. DummyClassTrackingToStringCalls,     DummyClassTrackingToStringCalls, Hello, DummyIFormattable.ToString(), {string.Format(null, "{0:tt}", dateTime)}, {string.Format(null, "{0,5:tt}", dateTime)}");
         Verify(o.WasToStringCalled);
     }
 
@@ -151,28 +151,28 @@ public void SinglePredicate_WhenNoItemMatches_ShouldFail()
     {
         var collection = new List<int> { 1, 3, 5 };
         Exception ex = VerifyThrows(() => Assert.ContainsSingle(x => x % 2 == 0, collection));
-        Verify(ex.Message == "Assert.ContainsSingle failed. Expected collection of size 1. Actual: 0. ");
+        Verify(ex.Message == "Assert.ContainsSingle failed. Expected exactly one item to match the predicate but found 0 item(s). ");
     }
 
     public void SinglePredicate_WhenMultipleItemsMatch_ShouldFail()
     {
         var collection = new List<int> { 2, 4, 6 };
         Exception ex = VerifyThrows(() => Assert.ContainsSingle(x => x % 2 == 0, collection));
-        Verify(ex.Message == "Assert.ContainsSingle failed. Expected collection of size 1. Actual: 3. ");
+        Verify(ex.Message == "Assert.ContainsSingle failed. Expected exactly one item to match the predicate but found 3 item(s). ");
     }
 
-    public void SinglePredicate_MessageArgs_WhenNoItemMatches_ShouldFail()
+    public void SinglePredicate_Message_WhenNoItemMatches_ShouldFail()
     {
         var collection = new List<int> { 1, 3, 5 };
-        Exception ex = VerifyThrows(() => Assert.ContainsSingle(x => x % 2 == 0, collection, "No even numbers found: {0}", "test"));
-        Verify(ex.Message == "Assert.ContainsSingle failed. Expected collection of size 1. Actual: 0. No even numbers found: test");
+        Exception ex = VerifyThrows(() => Assert.ContainsSingle(x => x % 2 == 0, collection, "No even numbers found: test"));
+        Verify(ex.Message == "Assert.ContainsSingle failed. Expected exactly one item to match the predicate but found 0 item(s). No even numbers found: test");
     }
 
-    public void SinglePredicate_MessageArgs_WhenMultipleItemsMatch_ShouldFail()
+    public void SinglePredicate_Message_WhenMultipleItemsMatch_ShouldFail()
     {
         var collection = new List<int> { 2, 4, 6 };
-        Exception ex = VerifyThrows(() => Assert.ContainsSingle(x => x % 2 == 0, collection, "Too many even numbers: {0}", "test"));
-        Verify(ex.Message == "Assert.ContainsSingle failed. Expected collection of size 1. Actual: 3. Too many even numbers: test");
+        Exception ex = VerifyThrows(() => Assert.ContainsSingle(x => x % 2 == 0, collection, "Too many even numbers: test"));
+        Verify(ex.Message == "Assert.ContainsSingle failed. Expected exactly one item to match the predicate but found 3 item(s). Too many even numbers: test");
     }
 
     public void Any_WhenOneItem_ShouldPass()
---FILE---
@@ -5,10 +5,10 @@ namespace Microsoft.VisualStudio.TestPlatform.TestFramework.UnitTests;
 
 public partial class AssertTests
 {
-    #region That tests
-    public void ThatShouldReturnAnInstanceOfAssert() => Verify(Assert.That is not null);
+    #region Instance tests
+    public void InstanceShouldReturnAnInstanceOfAssert() => Verify(Assert.Instance is not null);
 
-    public void ThatShouldCacheAssertInstance() => Verify(ReferenceEquals(Assert.That, Assert.That));
+    public void InstanceShouldCacheAssertInstance() => Verify(ReferenceEquals(Assert.Instance, Assert.Instance));
     #endregion
 
     #region ReplaceNullChars tests
@@ -38,6 +38,29 @@ public void BuildUserMessageDoesNotThrowWhenMessageContainsInvalidStringFormatCo
     }
     #endregion
 
+    #region Obsolete methods tests
+#if DEBUG
+    public void ObsoleteEqualsMethodThrowsAssertFailedException()
+    {
+#pragma warning disable CS0618 // Type or member is obsolete
+        Exception ex = VerifyThrows(() => Assert.Equals("test", "test"));
+#pragma warning restore CS0618 // Type or member is obsolete
+        Verify(ex is AssertFailedException);
+        Verify(ex.Message.Contains("Assert.Equals should not be used for Assertions"));
+    }
+
+    public void ObsoleteReferenceEqualsMethodThrowsAssertFailedException()
+    {
+        object obj = new();
+#pragma warning disable CS0618 // Type or member is obsolete
+        Exception ex = VerifyThrows(() => Assert.ReferenceEquals(obj, obj));
+#pragma warning restore CS0618 // Type or member is obsolete
+        Verify(ex is AssertFailedException);
+        Verify(ex.Message.Contains("Assert.ReferenceEquals should not be used for Assertions"));
+    }
+#endif
+    #endregion
+
     private static Task<string> GetHelloStringAsync()
         => Task.FromResult("Hello");
 
---FILE---
@@ -9,9 +9,9 @@ namespace Microsoft.VisualStudio.TestPlatform.TestFramework.UnitTests.Assertions
 
 public class CollectionAssertTests : TestContainer
 {
-    public void ThatShouldReturnAnInstanceOfCollectionAssert() => Verify(CollectionAssert.That is not null);
+    public void InstanceShouldReturnAnInstanceOfCollectionAssert() => Verify(CollectionAssert.Instance is not null);
 
-    public void ThatShouldCacheCollectionAssertInstance() => Verify(CollectionAssert.That == CollectionAssert.That);
+    public void InstanceShouldCacheCollectionAssertInstance() => Verify(CollectionAssert.Instance == CollectionAssert.Instance);
 
     public void CollectionAssertContainsNullabilityPostConditions()
     {
@@ -561,4 +561,27 @@ private class CaseInsensitiveNotEqualityComparer : IEqualityComparer<string>
 
         public int GetHashCode(string obj) => obj.ToUpperInvariant().GetHashCode();
     }
+
+    #region Obsolete methods tests
+#if DEBUG
+    public void ObsoleteEqualsMethodThrowsAssertFailedException()
+    {
+#pragma warning disable CS0618 // Type or member is obsolete
+        Exception ex = VerifyThrows(() => CollectionAssert.Equals("test", "test"));
+#pragma warning restore CS0618 // Type or member is obsolete
+        Verify(ex is AssertFailedException);
+        Verify(ex.Message.Contains("CollectionAssert.Equals should not be used for Assertions"));
+    }
+
+    public void ObsoleteReferenceEqualsMethodThrowsAssertFailedException()
+    {
+        object obj = new();
+#pragma warning disable CS0618 // Type or member is obsolete
+        Exception ex = VerifyThrows(() => CollectionAssert.ReferenceEquals(obj, obj));
+#pragma warning restore CS0618 // Type or member is obsolete
+        Verify(ex is AssertFailedException);
+        Verify(ex.Message.Contains("CollectionAssert.ReferenceEquals should not be used for Assertions"));
+    }
+#endif
+    #endregion
 }
---FILE---
@@ -7,9 +7,9 @@ namespace Microsoft.VisualStudio.TestPlatform.TestFramework.UnitTests.Assertions
 
 public class StringAssertTests : TestContainer
 {
-    public void ThatShouldReturnAnInstanceOfStringAssert() => Verify(StringAssert.That is not null);
+    public void InstanceShouldReturnAnInstanceOfStringAssert() => Verify(StringAssert.Instance is not null);
 
-    public void ThatShouldCacheStringAssertInstance() => Verify(StringAssert.That == StringAssert.That);
+    public void InstanceShouldCacheStringAssertInstance() => Verify(StringAssert.Instance == StringAssert.Instance);
 
     public void StringAssertContains()
     {
@@ -311,4 +311,27 @@ public void StringAssertDoesNotMatchMessageParametersNullabilitiesPostConditions
     private Regex? GetMatchingPattern() => new("some*");
 
     private Regex? GetNonMatchingPattern() => new("something");
+
+    #region Obsolete methods tests
+#if DEBUG
+    public void ObsoleteEqualsMethodThrowsAssertFailedException()
+    {
+#pragma warning disable CS0618 // Type or member is obsolete
+        Exception ex = VerifyThrows(() => StringAssert.Equals("test", "test"));
+#pragma warning restore CS0618 // Type or member is obsolete
+        Verify(ex is AssertFailedException);
+        Verify(ex.Message.Contains("StringAssert.Equals should not be used for Assertions"));
+    }
+
+    public void ObsoleteReferenceEqualsMethodThrowsAssertFailedException()
+    {
+        object obj = new();
+#pragma warning disable CS0618 // Type or member is obsolete
+        Exception ex = VerifyThrows(() => StringAssert.ReferenceEquals(obj, obj));
+#pragma warning restore CS0618 // Type or member is obsolete
+        Verify(ex is AssertFailedException);
+        Verify(ex.Message.Contains("StringAssert.ReferenceEquals should not be used for Assertions"));
+    }
+#endif
+    #endregion
 }
---FILE---
@@ -60,7 +60,7 @@ private static (string Command, string Arguments) GetCommandAndArguments(string
         if (!commandLine.StartsWith('"'))
         {
             string[] tokens = commandLine.Split(' ');
-            return (tokens[0], string.Join(" ", tokens.Skip(1)));
+            return (tokens[0], string.Join(' ', tokens.Skip(1)));
         }
 
         int endQuote = commandLine.IndexOf('"', 1);
---FILE---
@@ -323,5 +323,5 @@ private static extern int NtQueryInformationProcess(
         out int returnLength);
 
     [DllImport("ole32.dll")]
-    private static extern int CreateBindCtx(uint reserved, out IBindCtx ppbc);
+    private static extern int CreateBindCtx(uint reserved, out IBindCtx? ppbc);
 }
---FILE---
@@ -31,5 +31,5 @@ public static class TargetFrameworks
         All.Select(tfm => new object[] { tfm });
 
     public static string ToMSBuildTargetFrameworks(this string[] targetFrameworksEntries)
-        => string.Join(";", targetFrameworksEntries);
+        => string.Join(';', targetFrameworksEntries);
 }
---FILE---
@@ -36,6 +36,9 @@
     <DebugType>embedded</DebugType>
     <!-- Needs to be part of the building of prod code -->
     <MoqPublicKey>0024000004800000940000000602000000240000525341310004000001000100c547cac37abd99c8db225ef2f6c8a3602f3b3606cc9891605d02baa56104f4cfc0734aa39b93bf7852f7d9266654753cc297e7d2edfe0bac1cdcf9f717241550e0a7b191195b7667bb4f64bcb8e2121380fd1d9d46ad2d92d2d15605093924cceaf74c4861eff62abf69b9291ed0a340e113be11e6a7d3113e92484cf7045cc7</MoqPublicKey>
+
+    <!-- Experimental test API usages are allowed inside this solution -->
+    <NoWarn>$(NoWarn);TPEXP</NoWarn>
   </PropertyGroup>
 
   <!-- Versioning -->
---FILE---
@@ -54,7 +54,7 @@
     <PackageVersion Include="Microsoft.TestPlatform.TranslationLayer" Version="$(MicrosoftNETTestSdkVersion)" />
     <PackageVersion Include="Microsoft.Win32.Registry" Version="5.0.0" />
     <PackageVersion Include="Microsoft.WindowsAppSDK" Version="1.0.0" />
-    <PackageVersion Include="Polyfill" Version="9.0.0-beta.4" />
+    <PackageVersion Include="Polyfill" Version="9.0.0-beta.12" />
     <PackageVersion Include="System.Threading.Tasks.Extensions" Version="$(SystemThreadingTasksExtensionsVersion)" />
   </ItemGroup>
   <ItemGroup Label="Test dependencies">
---FILE---
@@ -115,7 +115,7 @@ stages:
           # Because the build step is using -ci flag, restore is done in a local .packages directory.
           # We need to pass NUGET_PACKAGES so that when dotnet test is doing evaluation phase on the projects, it can resolve .props/.targets from packages and import them.
           # Otherwise, props/targets are not imported. It's important that they are imported so that IsTestingPlatformApplication ends up being set.
-          - script: dotnet test -c $(_BuildConfig) --no-build -bl:$(BUILD.SOURCESDIRECTORY)\artifacts\log\$(_BuildConfig)\TestStep.binlog
+          - script: dotnet test -c $(_BuildConfig) --no-build -bl:$(BUILD.SOURCESDIRECTORY)\artifacts\log\$(_BuildConfig)\TestStep.binlog --no-progress
             name: Test
             displayName: Test
             env:
@@ -195,7 +195,7 @@ stages:
           # Because the build step is using -ci flag, restore is done in a local .packages directory.
           # We need to pass NUGET_PACKAGES so that when dotnet test is doing evaluation phase on the projects, it can resolve .props/.targets from packages and import them.
           # Otherwise, props/targets are not imported. It's important that they are imported so that IsTestingPlatformApplication ends up being set.
-          - script: dotnet test --solution NonWindowsTests.slnf -c $(_BuildConfig) --no-build -bl:$(BUILD.SOURCESDIRECTORY)\artifacts\log\$(_BuildConfig)\TestStep.binlog
+          - script: dotnet test --solution NonWindowsTests.slnf -c $(_BuildConfig) --no-build -bl:$(BUILD.SOURCESDIRECTORY)\artifacts\log\$(_BuildConfig)\TestStep.binlog --no-progress
             name: Test
             displayName: Test
             env:
@@ -261,7 +261,7 @@ stages:
           # Because the build step is using -ci flag, restore is done in a local .packages directory.
           # We need to pass NUGET_PACKAGES so that when dotnet test is doing evaluation phase on the projects, it can resolve .props/.targets from packages and import them.
           # Otherwise, props/targets are not imported. It's important that they are imported so that IsTestingPlatformApplication ends up being set.
-          - script: dotnet test --solution NonWindowsTests.slnf -c $(_BuildConfig) --no-build -bl:$(BUILD.SOURCESDIRECTORY)\artifacts\log\$(_BuildConfig)\TestStep.binlog
+          - script: dotnet test --solution NonWindowsTests.slnf -c $(_BuildConfig) --no-build -bl:$(BUILD.SOURCESDIRECTORY)\artifacts\log\$(_BuildConfig)\TestStep.binlog --no-progress
             name: Test
             displayName: Test
             env:
---FILE---
@@ -1,6 +1,6 @@
 {
   "tools": {
-    "dotnet": "10.0.100-preview.6.25315.102",
+    "dotnet": "10.0.100-preview.7.25359.101",
     "runtimes": {
       "dotnet": [
         "3.1.32",
@@ -23,7 +23,7 @@
     }
   },
   "sdk": {
-    "version": "10.0.100-preview.6.25315.102",
+    "version": "10.0.100-preview.7.25359.101",
     "paths": [
       ".dotnet",
       "$host$"
---FILE---
@@ -9,7 +9,6 @@
 
 namespace Microsoft.Testing.Framework;
 
-#pragma warning disable TPEXP // Type is for evaluation purposes only and is subject to change or removal in future updates. Suppress this diagnostic to proceed.
 internal sealed class BFSTestNodeVisitor
 {
     private readonly IEnumerable<TestNode> _rootTestNodes;
---FILE---
@@ -3,6 +3,8 @@
 
 using Microsoft.Testing.Platform;
 
+using Polyfills;
+
 namespace Microsoft.Testing.Framework;
 
 internal sealed class TestArgumentsManager : ITestArgumentsManager
@@ -19,12 +21,10 @@ public void RegisterTestArgumentsEntryProvider<TArguments>(
             throw new InvalidOperationException("Cannot register TestArgumentsEntry provider after registration is frozen.");
         }
 
-        if (_testArgumentsEntryProviders.ContainsKey(testNodeStableUid))
+        if (!_testArgumentsEntryProviders.TryAdd(testNodeStableUid, argumentPropertiesProviderCallback))
         {
             throw new InvalidOperationException($"TestArgumentsEntry provider is already registered for test node with UID '{testNodeStableUid}'.");
         }
-
-        _testArgumentsEntryProviders.Add(testNodeStableUid, argumentPropertiesProviderCallback);
     }
 
     internal void FreezeRegistration() => _isRegistrationFrozen = true;
---FILE---
@@ -39,7 +39,7 @@ public TestFrameworkCapabilitiesSet(ITestNodesBuilder[] testNodesBuilders)
 
     public bool IsTrxReportCapabilitySupported { get; }
 
-    bool ITestNodesTreeFilterTestFrameworkCapability.IsSupported { get; } = true;
+    bool ITestNodesTreeFilterTestFrameworkCapability.IsSupported => true;
 
     bool ITrxReportCapability.IsSupported => IsTrxReportCapabilitySupported;
 
---FILE---
@@ -7,8 +7,6 @@
 
 namespace Microsoft.VisualStudio.TestTools.UnitTesting;
 
-#pragma warning disable TPEXP // Type is for evaluation purposes only and is subject to change or removal in future updates. Suppress this diagnostic to proceed.
-
 [SuppressMessage("ApiDesign", "RS0030:Do not use banned APIs", Justification = "We can use MTP from this folder")]
 internal sealed class MSTestBannerCapability : IBannerMessageOwnerCapability
 {
---FILE---
@@ -7,11 +7,8 @@
 
 namespace Microsoft.VisualStudio.TestTools.UnitTesting;
 
-#pragma warning disable TPEXP // Type is for evaluation purposes only and is subject to change or removal in future updates. Suppress this diagnostic to proceed.
-
 [SuppressMessage("ApiDesign", "RS0030:Do not use banned APIs", Justification = "We can use MTP from this folder")]
 internal sealed class MSTestGracefulStopTestExecutionCapability : IGracefulStopTestExecutionCapability
-#pragma warning restore TPEXP // Type is for evaluation purposes only and is subject to change or removal in future updates. Suppress this diagnostic to proceed.
 {
     private MSTestGracefulStopTestExecutionCapability()
     {
---FILE---
@@ -39,17 +39,13 @@ public static void AddMSTest(this ITestApplicationBuilder testApplicationBuilder
         testApplicationBuilder.AddRunSettingsService(extension);
         testApplicationBuilder.AddTestCaseFilterService(extension);
         testApplicationBuilder.AddTestRunParametersService(extension);
-#pragma warning disable TPEXP // Type is for evaluation purposes only and is subject to change or removal in future updates. Suppress this diagnostic to proceed.
         testApplicationBuilder.AddMaximumFailedTestsService(extension);
-#pragma warning restore TPEXP // Type is for evaluation purposes only and is subject to change or removal in future updates. Suppress this diagnostic to proceed.
         testApplicationBuilder.AddRunSettingsEnvironmentVariableProvider(extension);
         testApplicationBuilder.RegisterTestFramework(
             serviceProvider => new TestFrameworkCapabilities(
                 new MSTestCapabilities(),
-#pragma warning disable TPEXP // Type is for evaluation purposes only and is subject to change or removal in future updates. Suppress this diagnostic to proceed.
                 new MSTestBannerCapability(serviceProvider.GetRequiredService<IPlatformInformation>()),
                 MSTestGracefulStopTestExecutionCapability.Instance),
-#pragma warning restore TPEXP // Type is for evaluation purposes only and is subject to change or removal in future updates. Suppress this diagnostic to proceed.
             (capabilities, serviceProvider) => new MSTestBridgedTestFramework(extension, getTestAssemblies, serviceProvider, capabilities));
     }
 }
---FILE---
@@ -173,9 +173,8 @@ internal static string GetLoadExceptionDetails(ReflectionTypeLoadException ex)
             {
                 DebugEx.Assert(loaderException != null, "loader exception should not be null.");
                 string line = string.Format(CultureInfo.CurrentCulture, Resource.EnumeratorLoadTypeErrorFormat, loaderException.GetType(), loaderException.Message);
-                if (!map.ContainsKey(line))
+                if (map.TryAdd(line, null))
                 {
-                    map.Add(line, null);
                     errorDetails.AppendLine(line);
                 }
             }
---FILE---
@@ -28,12 +28,6 @@ internal static class EngineConstants
 
 #if NETFRAMEWORK
     internal const string PhoneAppxPackageExtension = ".appx";
-
-    // These are tied to a specific VS version. Can be changed to have a list of supported version instead.
-    internal const string VisualStudioRootRegKey32ForDev14 = @"SOFTWARE\Microsoft\VisualStudio\" + VisualStudioVersion;
-    internal const string VisualStudioRootRegKey64ForDev14 = @"SOFTWARE\Wow6432Node\Microsoft\VisualStudio\" + VisualStudioVersion;
-
-    internal const string VisualStudioVersion = "14.0";
 #endif
 
     /// <summary>
---FILE---
@@ -221,19 +221,14 @@ public void SetupHost()
     public void Dispose()
     {
 #if NETFRAMEWORK || (NET && !WINDOWS_UWP)
-        if (_parentDomainAssemblyResolver != null)
-        {
-            _parentDomainAssemblyResolver.Dispose();
-            _parentDomainAssemblyResolver = null;
-        }
+        _parentDomainAssemblyResolver?.Dispose();
+        _parentDomainAssemblyResolver = null;
+
 #endif
 
 #if NETFRAMEWORK
-        if (_childDomainAssemblyResolver != null)
-        {
-            _childDomainAssemblyResolver.Dispose();
-            _childDomainAssemblyResolver = null;
-        }
+        _childDomainAssemblyResolver?.Dispose();
+        _childDomainAssemblyResolver = null;
 
         if (AppDomain != null)
         {
@@ -428,10 +423,6 @@ private static bool TryAddSearchDirectoriesSpecifiedInRunSettingsToAssemblyResol
     {
         // Check if user specified any adapter settings
         MSTestAdapterSettings adapterSettings = MSTestSettingsProvider.Settings;
-        if (adapterSettings == null)
-        {
-            return false;
-        }
 
         try
         {
---FILE---
@@ -90,19 +90,20 @@ private static async Task<Document> ReplaceTestInitializeWithConstructorAsync(Do
                 }
 
                 editor.ReplaceNode(existingConstructor, newConstructor);
+
+                // Remove the TestInitialize method
+                editor.RemoveNode(testInitializeMethod);
             }
             else
             {
                 // Create a new constructor with the TestInitialize body if one doesn't exist
-                ConstructorDeclarationSyntax constructor = SyntaxFactory.ConstructorDeclaration(containingClass.Identifier)
+                ConstructorDeclarationSyntax constructor = SyntaxFactory.ConstructorDeclaration(containingClass.Identifier.WithoutTrivia())
                     .WithModifiers(SyntaxFactory.TokenList(SyntaxFactory.Token(SyntaxKind.PublicKeyword)))
                     .WithBody(testInitializeBody);
 
-                editor.AddMember(containingClass, constructor);
+                // Insert the constructor at the position of the existing TestInitialize method
+                editor.ReplaceNode(testInitializeMethod, constructor);
             }
-
-            // Remove the TestInitialize method
-            editor.RemoveNode(testInitializeMethod);
         }
 
         return editor.GetChangedDocument();
---FILE---
@@ -74,7 +74,7 @@
       </trans-unit>
       <trans-unit id="StringAssertToAssertTitle">
         <source>Use 'Assert.{0}' instead of 'StringAssert'</source>
-        <target state="new">Use 'Assert.{0}' instead of 'StringAssert'</target>
+        <target state="translated">Použijte Assert.{0}místo StringAssert</target>
         <note />
       </trans-unit>
       <trans-unit id="TestClassShouldBeValidFix">
---FILE---
@@ -74,7 +74,7 @@
       </trans-unit>
       <trans-unit id="StringAssertToAssertTitle">
         <source>Use 'Assert.{0}' instead of 'StringAssert'</source>
-        <target state="new">Use 'Assert.{0}' instead of 'StringAssert'</target>
+        <target state="translated">Verwenden Sie „Assert.{0}“ anstelle von „StringAssert“.</target>
         <note />
       </trans-unit>
       <trans-unit id="TestClassShouldBeValidFix">
---FILE---
@@ -74,7 +74,7 @@
       </trans-unit>
       <trans-unit id="StringAssertToAssertTitle">
         <source>Use 'Assert.{0}' instead of 'StringAssert'</source>
-        <target state="new">Use 'Assert.{0}' instead of 'StringAssert'</target>
+        <target state="translated">Use "Assert.{0}" en lugar de "StringAssert"</target>
         <note />
       </trans-unit>
       <trans-unit id="TestClassShouldBeValidFix">
---FILE---
@@ -74,7 +74,7 @@
       </trans-unit>
       <trans-unit id="StringAssertToAssertTitle">
         <source>Use 'Assert.{0}' instead of 'StringAssert'</source>
-        <target state="new">Use 'Assert.{0}' instead of 'StringAssert'</target>
+        <target state="translated">Utilisez « Assert.{0} » au lieu de « StringAssert »</target>
         <note />
       </trans-unit>
       <trans-unit id="TestClassShouldBeValidFix">
---FILE---
@@ -74,7 +74,7 @@
       </trans-unit>
       <trans-unit id="StringAssertToAssertTitle">
         <source>Use 'Assert.{0}' instead of 'StringAssert'</source>
-        <target state="new">Use 'Assert.{0}' instead of 'StringAssert'</target>
+        <target state="translated">Usa 'Assert.{0}' invece di 'StringAssert'</target>
         <note />
       </trans-unit>
       <trans-unit id="TestClassShouldBeValidFix">
---FILE---
@@ -74,7 +74,7 @@
       </trans-unit>
       <trans-unit id="StringAssertToAssertTitle">
         <source>Use 'Assert.{0}' instead of 'StringAssert'</source>
-        <target state="new">Use 'Assert.{0}' instead of 'StringAssert'</target>
+        <target state="translated">'StringAssert' の代わりに 'Assert.{0}' を使用</target>
         <note />
       </trans-unit>
       <trans-unit id="TestClassShouldBeValidFix">
---FILE---
@@ -74,7 +74,7 @@
       </trans-unit>
       <trans-unit id="StringAssertToAssertTitle">
         <source>Use 'Assert.{0}' instead of 'StringAssert'</source>
-        <target state="new">Use 'Assert.{0}' instead of 'StringAssert'</target>
+        <target state="translated">'StringAssert' 대신 'Assert.{0}' 사용</target>
         <note />
       </trans-unit>
       <trans-unit id="TestClassShouldBeValidFix">
---FILE---
@@ -74,7 +74,7 @@
       </trans-unit>
       <trans-unit id="StringAssertToAssertTitle">
         <source>Use 'Assert.{0}' instead of 'StringAssert'</source>
-        <target state="new">Use 'Assert.{0}' instead of 'StringAssert'</target>
+        <target state="translated">Użyj ciągu „Assert.{0}” zamiast ciągu „StringAssert”</target>
         <note />
       </trans-unit>
       <trans-unit id="TestClassShouldBeValidFix">
---FILE---
@@ -74,7 +74,7 @@
       </trans-unit>
       <trans-unit id="StringAssertToAssertTitle">
         <source>Use 'Assert.{0}' instead of 'StringAssert'</source>
-        <target state="new">Use 'Assert.{0}' instead of 'StringAssert'</target>
+        <target state="translated">Use 'Assert'{0}. em vez de 'StringAssert'</target>
         <note />
       </trans-unit>
       <trans-unit id="TestClassShouldBeValidFix">
---FILE---
@@ -74,7 +74,7 @@
       </trans-unit>
       <trans-unit id="StringAssertToAssertTitle">
         <source>Use 'Assert.{0}' instead of 'StringAssert'</source>
-        <target state="new">Use 'Assert.{0}' instead of 'StringAssert'</target>
+        <target state="translated">Используйте "Assert.{0}" вместо "StringAssert"</target>
         <note />
       </trans-unit>
       <trans-unit id="TestClassShouldBeValidFix">
---FILE---
@@ -74,7 +74,7 @@
       </trans-unit>
       <trans-unit id="StringAssertToAssertTitle">
         <source>Use 'Assert.{0}' instead of 'StringAssert'</source>
-        <target state="new">Use 'Assert.{0}' instead of 'StringAssert'</target>
+        <target state="translated">‘StringAssert’ yerine ‘Assert.{0}’ kullanın</target>
         <note />
       </trans-unit>
       <trans-unit id="TestClassShouldBeValidFix">
---FILE---
@@ -74,7 +74,7 @@
       </trans-unit>
       <trans-unit id="StringAssertToAssertTitle">
         <source>Use 'Assert.{0}' instead of 'StringAssert'</source>
-        <target state="new">Use 'Assert.{0}' instead of 'StringAssert'</target>
+        <target state="translated">使用 'Assert.{0}' 而不是 'StringAssert'</target>
         <note />
       </trans-unit>
       <trans-unit id="TestClassShouldBeValidFix">
---FILE---
@@ -74,7 +74,7 @@
       </trans-unit>
       <trans-unit id="StringAssertToAssertTitle">
         <source>Use 'Assert.{0}' instead of 'StringAssert'</source>
-        <target state="new">Use 'Assert.{0}' instead of 'StringAssert'</target>
+        <target state="translated">使用 'Assert.{0}' 而不是 'StringAssert'</target>
         <note />
       </trans-unit>
       <trans-unit id="TestClassShouldBeValidFix">
---FILE---
@@ -278,12 +278,12 @@ Typ deklarující tyto metody by měl také respektovat následující pravidla:
       </trans-unit>
       <trans-unit id="DataRowShouldBeValidMessageFormat_ArgumentTypeMismatch">
         <source>DataRow argument types do not match method parameter types. {0}</source>
-        <target state="new">DataRow argument types do not match method parameter types. {0}</target>
+        <target state="translated">Typy argumentů DataRow neodpovídají typům parametrů metody. {0}</target>
         <note />
       </trans-unit>
       <trans-unit id="DataRowShouldBeValidMessageFormat_ParameterMismatch">
         <source>Parameter '{0}' expects type '{1}', but the provided value has type '{2}'</source>
-        <target state="new">Parameter '{0}' expects type '{1}', but the provided value has type '{2}'</target>
+        <target state="translated">Parametr '{0}' očekává typ '{1}', ale zadaná hodnota má typ '{2}'</target>
         <note />
       </trans-unit>
       <trans-unit id="DataRowShouldBeValidMessageFormat_GenericTypeArgumentConflictingTypes">
@@ -539,12 +539,12 @@ Typ deklarující tyto metody by měl také respektovat následující pravidla:
       </trans-unit>
       <trans-unit id="StringAssertToAssertMessageFormat">
         <source>Use 'Assert.{0}' instead of 'StringAssert.{1}'</source>
-        <target state="new">Use 'Assert.{0}' instead of 'StringAssert.{1}'</target>
+        <target state="translated">Použijte Assert.{0}' místo StringAssert.{1}'</target>
         <note />
       </trans-unit>
       <trans-unit id="StringAssertToAssertTitle">
         <source>Use 'Assert' instead of 'StringAssert'</source>
-        <target state="new">Use 'Assert' instead of 'StringAssert'</target>
+        <target state="translated">Použijte Assert místo StringAssert</target>
         <note />
       </trans-unit>
       <trans-unit id="TestClassShouldBeValidMessageFormat">
---FILE---
@@ -279,12 +279,12 @@ Der Typ, der diese Methoden deklariert, sollte auch die folgenden Regeln beachte
       </trans-unit>
       <trans-unit id="DataRowShouldBeValidMessageFormat_ArgumentTypeMismatch">
         <source>DataRow argument types do not match method parameter types. {0}</source>
-        <target state="new">DataRow argument types do not match method parameter types. {0}</target>
+        <target state="translated">DataRow-Argumenttypen stimmen nicht mit Methodenparametertypen überein. {0}</target>
         <note />
       </trans-unit>
       <trans-unit id="DataRowShouldBeValidMessageFormat_ParameterMismatch">
         <source>Parameter '{0}' expects type '{1}', but the provided value has type '{2}'</source>
-        <target state="new">Parameter '{0}' expects type '{1}', but the provided value has type '{2}'</target>
+        <target state="translated">Der Parameter „{0}“ erwartet den Typ „{1}“, aber der übergebene Wert hat den Typ „{2}“.</target>
         <note />
       </trans-unit>
       <trans-unit id="DataRowShouldBeValidMessageFormat_GenericTypeArgumentConflictingTypes">
@@ -540,12 +540,12 @@ Der Typ, der diese Methoden deklariert, sollte auch die folgenden Regeln beachte
       </trans-unit>
       <trans-unit id="StringAssertToAssertMessageFormat">
         <source>Use 'Assert.{0}' instead of 'StringAssert.{1}'</source>
-        <target state="new">Use 'Assert.{0}' instead of 'StringAssert.{1}'</target>
+        <target state="translated">Verwenden Sie „Assert.{0}“ anstelle von „StringAssert.{1}“.</target>
         <note />
       </trans-unit>
       <trans-unit id="StringAssertToAssertTitle">
         <source>Use 'Assert' instead of 'StringAssert'</source>
-        <target state="new">Use 'Assert' instead of 'StringAssert'</target>
+        <target state="translated">Verwenden Sie „Assert“ anstelle von „StringAssert“.</target>
         <note />
       </trans-unit>
       <trans-unit id="TestClassShouldBeValidMessageFormat">
---FILE---
@@ -278,12 +278,12 @@ El tipo que declara estos métodos también debe respetar las reglas siguientes:
       </trans-unit>
       <trans-unit id="DataRowShouldBeValidMessageFormat_ArgumentTypeMismatch">
         <source>DataRow argument types do not match method parameter types. {0}</source>
-        <target state="new">DataRow argument types do not match method parameter types. {0}</target>
+        <target state="translated">Los tipos de argumentos DataRow no coinciden con los tipos de parámetro de método. {0}</target>
         <note />
       </trans-unit>
       <trans-unit id="DataRowShouldBeValidMessageFormat_ParameterMismatch">
         <source>Parameter '{0}' expects type '{1}', but the provided value has type '{2}'</source>
-        <target state="new">Parameter '{0}' expects type '{1}', but the provided value has type '{2}'</target>
+        <target state="translated">El parámetro '{0}' espera el tipo '{1}', pero el valor proporcionado tiene el tipo '{2}'</target>
         <note />
       </trans-unit>
       <trans-unit id="DataRowShouldBeValidMessageFormat_GenericTypeArgumentConflictingTypes">
@@ -539,12 +539,12 @@ El tipo que declara estos métodos también debe respetar las reglas siguientes:
       </trans-unit>
       <trans-unit id="StringAssertToAssertMessageFormat">
         <source>Use 'Assert.{0}' instead of 'StringAssert.{1}'</source>
-        <target state="new">Use 'Assert.{0}' instead of 'StringAssert.{1}'</target>
+        <target state="translated">Use 'Assert'{0}. en lugar de 'StringAssert.'{1}</target>
         <note />
       </trans-unit>
       <trans-unit id="StringAssertToAssertTitle">
         <source>Use 'Assert' instead of 'StringAssert'</source>
-        <target state="new">Use 'Assert' instead of 'StringAssert'</target>
+        <target state="translated">Usar 'Assert' en lugar de 'StringAssert'</target>
         <note />
       </trans-unit>
       <trans-unit id="TestClassShouldBeValidMessageFormat">
---FILE---
@@ -278,12 +278,12 @@ Le type doit être une classe
       </trans-unit>
       <trans-unit id="DataRowShouldBeValidMessageFormat_ArgumentTypeMismatch">
         <source>DataRow argument types do not match method parameter types. {0}</source>
-        <target state="new">DataRow argument types do not match method parameter types. {0}</target>
+        <target state="translated">Les types d’argument DataRow ne correspondent pas aux types de paramètre de la méthode. {0}</target>
         <note />
       </trans-unit>
       <trans-unit id="DataRowShouldBeValidMessageFormat_ParameterMismatch">
         <source>Parameter '{0}' expects type '{1}', but the provided value has type '{2}'</source>
-        <target state="new">Parameter '{0}' expects type '{1}', but the provided value has type '{2}'</target>
+        <target state="translated">Le paramètre « {0} » attend un type « {1} », mais la valeur fournie a un type « {2} »</target>
         <note />
       </trans-unit>
       <trans-unit id="DataRowShouldBeValidMessageFormat_GenericTypeArgumentConflictingTypes">
@@ -539,12 +539,12 @@ Le type doit être une classe
       </trans-unit>
       <trans-unit id="StringAssertToAssertMessageFormat">
         <source>Use 'Assert.{0}' instead of 'StringAssert.{1}'</source>
-        <target state="new">Use 'Assert.{0}' instead of 'StringAssert.{1}'</target>
+        <target state="translated">Utilisez « Assert.{0} » au lieu de « StringAssert.{1} »</target>
         <note />
       </trans-unit>
       <trans-unit id="StringAssertToAssertTitle">
         <source>Use 'Assert' instead of 'StringAssert'</source>
-        <target state="new">Use 'Assert' instead of 'StringAssert'</target>
+        <target state="translated">Utilisez « Assert » au lieu de « StringAssert »</target>
         <note />
       </trans-unit>
       <trans-unit id="TestClassShouldBeValidMessageFormat">
---FILE---
@@ -278,12 +278,12 @@ Anche il tipo che dichiara questi metodi deve rispettare le regole seguenti:
       </trans-unit>
       <trans-unit id="DataRowShouldBeValidMessageFormat_ArgumentTypeMismatch">
         <source>DataRow argument types do not match method parameter types. {0}</source>
-        <target state="new">DataRow argument types do not match method parameter types. {0}</target>
+        <target state="translated">Il tipo di argomento di DataRow deve corrispondere ai tipi di parametro del metodo. {0}</target>
         <note />
       </trans-unit>
       <trans-unit id="DataRowShouldBeValidMessageFormat_ParameterMismatch">
         <source>Parameter '{0}' expects type '{1}', but the provided value has type '{2}'</source>
-        <target state="new">Parameter '{0}' expects type '{1}', but the provided value has type '{2}'</target>
+        <target state="translated">Il parametro '{0}' prevede il tipo '{1}', ma il tipo del valore specificato è '{2}'</target>
         <note />
       </trans-unit>
       <trans-unit id="DataRowShouldBeValidMessageFormat_GenericTypeArgumentConflictingTypes">
@@ -539,12 +539,12 @@ Anche il tipo che dichiara questi metodi deve rispettare le regole seguenti:
       </trans-unit>
       <trans-unit id="StringAssertToAssertMessageFormat">
         <source>Use 'Assert.{0}' instead of 'StringAssert.{1}'</source>
-        <target state="new">Use 'Assert.{0}' instead of 'StringAssert.{1}'</target>
+        <target state="translated">Usa 'Assert.{0}' invece di 'StringAssert.{1}'</target>
         <note />
       </trans-unit>
       <trans-unit id="StringAssertToAssertTitle">
         <source>Use 'Assert' instead of 'StringAssert'</source>
-        <target state="new">Use 'Assert' instead of 'StringAssert'</target>
+        <target state="translated">Usa 'Assert' invece di 'StringAssert'</target>
         <note />
       </trans-unit>
       <trans-unit id="TestClassShouldBeValidMessageFormat">
---FILE---
@@ -278,12 +278,12 @@ The type declaring these methods should also respect the following rules:
       </trans-unit>
       <trans-unit id="DataRowShouldBeValidMessageFormat_ArgumentTypeMismatch">
         <source>DataRow argument types do not match method parameter types. {0}</source>
-        <target state="new">DataRow argument types do not match method parameter types. {0}</target>
+        <target state="translated">DataRow 引数の型がメソッド パラメーターの型と一致しません。 {0}</target>
         <note />
       </trans-unit>
       <trans-unit id="DataRowShouldBeValidMessageFormat_ParameterMismatch">
         <source>Parameter '{0}' expects type '{1}', but the provided value has type '{2}'</source>
-        <target state="new">Parameter '{0}' expects type '{1}', but the provided value has type '{2}'</target>
+        <target state="translated">パラメーター '{0}' の型は '{1}' が想定されていますが、指定された値の型は '{2}' です</target>
         <note />
       </trans-unit>
       <trans-unit id="DataRowShouldBeValidMessageFormat_GenericTypeArgumentConflictingTypes">
@@ -539,12 +539,12 @@ The type declaring these methods should also respect the following rules:
       </trans-unit>
       <trans-unit id="StringAssertToAssertMessageFormat">
         <source>Use 'Assert.{0}' instead of 'StringAssert.{1}'</source>
-        <target state="new">Use 'Assert.{0}' instead of 'StringAssert.{1}'</target>
+        <target state="translated">'StringAssert.{1}' の代わりに 'Assert.{0}' を使用します</target>
         <note />
       </trans-unit>
       <trans-unit id="StringAssertToAssertTitle">
         <source>Use 'Assert' instead of 'StringAssert'</source>
-        <target state="new">Use 'Assert' instead of 'StringAssert'</target>
+        <target state="translated">'StringAssert' の代わりに 'Assert' を使用</target>
         <note />
       </trans-unit>
       <trans-unit id="TestClassShouldBeValidMessageFormat">
---FILE---
@@ -278,12 +278,12 @@ The type declaring these methods should also respect the following rules:
       </trans-unit>
       <trans-unit id="DataRowShouldBeValidMessageFormat_ArgumentTypeMismatch">
         <source>DataRow argument types do not match method parameter types. {0}</source>
-        <target state="new">DataRow argument types do not match method parameter types. {0}</target>
+        <target state="translated">DataRow 인수 형식이 메서드 매개 변수 형식과 일치하지 않습니다. {0}</target>
         <note />
       </trans-unit>
       <trans-unit id="DataRowShouldBeValidMessageFormat_ParameterMismatch">
         <source>Parameter '{0}' expects type '{1}', but the provided value has type '{2}'</source>
-        <target state="new">Parameter '{0}' expects type '{1}', but the provided value has type '{2}'</target>
+        <target state="translated">'{0}' 매개 변수에는 '{1}' 형식이 필요한데 제공된 값의 형식은 '{2}'입니다.</target>
         <note />
       </trans-unit>
       <trans-unit id="DataRowShouldBeValidMessageFormat_GenericTypeArgumentConflictingTypes">
@@ -539,12 +539,12 @@ The type declaring these methods should also respect the following rules:
       </trans-unit>
       <trans-unit id="StringAssertToAssertMessageFormat">
         <source>Use 'Assert.{0}' instead of 'StringAssert.{1}'</source>
-        <target state="new">Use 'Assert.{0}' instead of 'StringAssert.{1}'</target>
+        <target state="translated">'StringAssert.{1}' 대신 'Assert.{0}' 사용</target>
         <note />
       </trans-unit>
       <trans-unit id="StringAssertToAssertTitle">
         <source>Use 'Assert' instead of 'StringAssert'</source>
-        <target state="new">Use 'Assert' instead of 'StringAssert'</target>
+        <target state="translated">'StringAssert' 대신 'Assert' 사용</target>
         <note />
       </trans-unit>
       <trans-unit id="TestClassShouldBeValidMessageFormat">
---FILE---
@@ -278,12 +278,12 @@ Typ deklarujący te metody powinien również przestrzegać następujących regu
       </trans-unit>
       <trans-unit id="DataRowShouldBeValidMessageFormat_ArgumentTypeMismatch">
         <source>DataRow argument types do not match method parameter types. {0}</source>
-        <target state="new">DataRow argument types do not match method parameter types. {0}</target>
+        <target state="translated">Typy argumentów DataRow nie są zgodne z typami parametrów metody. {0}</target>
         <note />
       </trans-unit>
       <trans-unit id="DataRowShouldBeValidMessageFormat_ParameterMismatch">
         <source>Parameter '{0}' expects type '{1}', but the provided value has type '{2}'</source>
-        <target state="new">Parameter '{0}' expects type '{1}', but the provided value has type '{2}'</target>
+        <target state="translated">Parametr „{0}” oczekuje typu „{1}”, ale podana wartość ma typ „{2}”</target>
         <note />
       </trans-unit>
       <trans-unit id="DataRowShouldBeValidMessageFormat_GenericTypeArgumentConflictingTypes">
@@ -539,12 +539,12 @@ Typ deklarujący te metody powinien również przestrzegać następujących regu
       </trans-unit>
       <trans-unit id="StringAssertToAssertMessageFormat">
         <source>Use 'Assert.{0}' instead of 'StringAssert.{1}'</source>
-        <target state="new">Use 'Assert.{0}' instead of 'StringAssert.{1}'</target>
+        <target state="translated">Użyj ciągu „Assert.{0}” zamiast ciągu „StringAssert.{1}”</target>
         <note />
       </trans-unit>
       <trans-unit id="StringAssertToAssertTitle">
         <source>Use 'Assert' instead of 'StringAssert'</source>
-        <target state="new">Use 'Assert' instead of 'StringAssert'</target>
+        <target state="translated">Użyj ciągu „Assert” zamiast ciągu „StringAssert”</target>
         <note />
       </trans-unit>
       <trans-unit id="TestClassShouldBeValidMessageFormat">
---FILE---
@@ -278,12 +278,12 @@ O tipo que declara esses métodos também deve respeitar as seguintes regras:
       </trans-unit>
       <trans-unit id="DataRowShouldBeValidMessageFormat_ArgumentTypeMismatch">
         <source>DataRow argument types do not match method parameter types. {0}</source>
-        <target state="new">DataRow argument types do not match method parameter types. {0}</target>
+        <target state="translated">Os tipos de argumento do DataRow não correspondem aos tipos de parâmetro do método. {0}</target>
         <note />
       </trans-unit>
       <trans-unit id="DataRowShouldBeValidMessageFormat_ParameterMismatch">
         <source>Parameter '{0}' expects type '{1}', but the provided value has type '{2}'</source>
-        <target state="new">Parameter '{0}' expects type '{1}', but the provided value has type '{2}'</target>
+        <target state="translated">O parâmetro "{0}" espera o tipo "{1}", mas o valor fornecido tem o tipo "{2}"</target>
         <note />
       </trans-unit>
       <trans-unit id="DataRowShouldBeValidMessageFormat_GenericTypeArgumentConflictingTypes">
@@ -539,12 +539,12 @@ O tipo que declara esses métodos também deve respeitar as seguintes regras:
       </trans-unit>
       <trans-unit id="StringAssertToAssertMessageFormat">
         <source>Use 'Assert.{0}' instead of 'StringAssert.{1}'</source>
-        <target state="new">Use 'Assert.{0}' instead of 'StringAssert.{1}'</target>
+        <target state="translated">Use "Assert.{0}" em vez de "StringAssert.{1}"</target>
         <note />
       </trans-unit>
       <trans-unit id="StringAssertToAssertTitle">
         <source>Use 'Assert' instead of 'StringAssert'</source>
-        <target state="new">Use 'Assert' instead of 'StringAssert'</target>
+        <target state="translated">Usar "Assert" em vez de "StringAssert"</target>
         <note />
       </trans-unit>
       <trans-unit id="TestClassShouldBeValidMessageFormat">
---FILE---
@@ -284,12 +284,12 @@ The type declaring these methods should also respect the following rules:
       </trans-unit>
       <trans-unit id="DataRowShouldBeValidMessageFormat_ArgumentTypeMismatch">
         <source>DataRow argument types do not match method parameter types. {0}</source>
-        <target state="new">DataRow argument types do not match method parameter types. {0}</target>
+        <target state="translated">Типы аргументов DataRow не соответствуют типам параметров метода. {0}</target>
         <note />
       </trans-unit>
       <trans-unit id="DataRowShouldBeValidMessageFormat_ParameterMismatch">
         <source>Parameter '{0}' expects type '{1}', but the provided value has type '{2}'</source>
-        <target state="new">Parameter '{0}' expects type '{1}', but the provided value has type '{2}'</target>
+        <target state="translated">Параметр "{0}" ожидает тип "{1}", но предоставленное значение относится к типу "{2}"</target>
         <note />
       </trans-unit>
       <trans-unit id="DataRowShouldBeValidMessageFormat_GenericTypeArgumentConflictingTypes">
@@ -545,12 +545,12 @@ The type declaring these methods should also respect the following rules:
       </trans-unit>
       <trans-unit id="StringAssertToAssertMessageFormat">
         <source>Use 'Assert.{0}' instead of 'StringAssert.{1}'</source>
-        <target state="new">Use 'Assert.{0}' instead of 'StringAssert.{1}'</target>
+        <target state="translated">Используйте "Assert.{0}" вместо "StringAssert.{1}"</target>
         <note />
       </trans-unit>
       <trans-unit id="StringAssertToAssertTitle">
         <source>Use 'Assert' instead of 'StringAssert'</source>
-        <target state="new">Use 'Assert' instead of 'StringAssert'</target>
+        <target state="translated">Используйте "Assert" вместо "StringAssert"</target>
         <note />
       </trans-unit>
       <trans-unit id="TestClassShouldBeValidMessageFormat">
---FILE---
@@ -278,12 +278,12 @@ Bu yöntemleri bildiren tipin ayrıca aşağıdaki kurallara uyması gerekir:
       </trans-unit>
       <trans-unit id="DataRowShouldBeValidMessageFormat_ArgumentTypeMismatch">
         <source>DataRow argument types do not match method parameter types. {0}</source>
-        <target state="new">DataRow argument types do not match method parameter types. {0}</target>
+        <target state="translated">DataRow bağımsız değişken türleri, yöntem parametre türleriyle eşleşmiyor. {0}</target>
         <note />
       </trans-unit>
       <trans-unit id="DataRowShouldBeValidMessageFormat_ParameterMismatch">
         <source>Parameter '{0}' expects type '{1}', but the provided value has type '{2}'</source>
-        <target state="new">Parameter '{0}' expects type '{1}', but the provided value has type '{2}'</target>
+        <target state="translated">Parametre ‘{0}’ tipi ‘{1}’ bekliyor, ancak verilen değer ‘{2}’ tipindedir</target>
         <note />
       </trans-unit>
       <trans-unit id="DataRowShouldBeValidMessageFormat_GenericTypeArgumentConflictingTypes">
@@ -539,12 +539,12 @@ Bu yöntemleri bildiren tipin ayrıca aşağıdaki kurallara uyması gerekir:
       </trans-unit>
       <trans-unit id="StringAssertToAssertMessageFormat">
         <source>Use 'Assert.{0}' instead of 'StringAssert.{1}'</source>
-        <target state="new">Use 'Assert.{0}' instead of 'StringAssert.{1}'</target>
+        <target state="translated">‘StringAssert.{1}’ yerine ‘Assert.{0}’ kullanın</target>
         <note />
       </trans-unit>
       <trans-unit id="StringAssertToAssertTitle">
         <source>Use 'Assert' instead of 'StringAssert'</source>
-        <target state="new">Use 'Assert' instead of 'StringAssert'</target>
+        <target state="translated">‘StringAssert’ yerine ‘Assert’ kullanın</target>
         <note />
       </trans-unit>
       <trans-unit id="TestClassShouldBeValidMessageFormat">
---FILE---
@@ -278,12 +278,12 @@ The type declaring these methods should also respect the following rules:
       </trans-unit>
       <trans-unit id="DataRowShouldBeValidMessageFormat_ArgumentTypeMismatch">
         <source>DataRow argument types do not match method parameter types. {0}</source>
-        <target state="new">DataRow argument types do not match method parameter types. {0}</target>
+        <target state="translated">DataRow 参数类型与方法参数类型不匹配。{0}</target>
         <note />
       </trans-unit>
       <trans-unit id="DataRowShouldBeValidMessageFormat_ParameterMismatch">
         <source>Parameter '{0}' expects type '{1}', but the provided value has type '{2}'</source>
-        <target state="new">Parameter '{0}' expects type '{1}', but the provided value has type '{2}'</target>
+        <target state="translated">参数 ‘{0}’ 需要类型 ‘{1}’，但提供的值类型为 ‘{2}’</target>
         <note />
       </trans-unit>
       <trans-unit id="DataRowShouldBeValidMessageFormat_GenericTypeArgumentConflictingTypes">
@@ -539,12 +539,12 @@ The type declaring these methods should also respect the following rules:
       </trans-unit>
       <trans-unit id="StringAssertToAssertMessageFormat">
         <source>Use 'Assert.{0}' instead of 'StringAssert.{1}'</source>
-        <target state="new">Use 'Assert.{0}' instead of 'StringAssert.{1}'</target>
+        <target state="translated">使用 'Assert.{0}' 而不是 'StringAssert.{1}'</target>
         <note />
       </trans-unit>
       <trans-unit id="StringAssertToAssertTitle">
         <source>Use 'Assert' instead of 'StringAssert'</source>
-        <target state="new">Use 'Assert' instead of 'StringAssert'</target>
+        <target state="translated">使用 'Assert' 而不是 'StringAssert'</target>
         <note />
       </trans-unit>
       <trans-unit id="TestClassShouldBeValidMessageFormat">
---FILE---
@@ -278,12 +278,12 @@ The type declaring these methods should also respect the following rules:
       </trans-unit>
       <trans-unit id="DataRowShouldBeValidMessageFormat_ArgumentTypeMismatch">
         <source>DataRow argument types do not match method parameter types. {0}</source>
-        <target state="new">DataRow argument types do not match method parameter types. {0}</target>
+        <target state="translated">DataRow 引數類型不符合方法參數類型。{0}</target>
         <note />
       </trans-unit>
       <trans-unit id="DataRowShouldBeValidMessageFormat_ParameterMismatch">
         <source>Parameter '{0}' expects type '{1}', but the provided value has type '{2}'</source>
-        <target state="new">Parameter '{0}' expects type '{1}', but the provided value has type '{2}'</target>
+        <target state="translated">參數 '{0}' 期望類型為 '{1}'，但提供的值的類型為 '{2}'</target>
         <note />
       </trans-unit>
       <trans-unit id="DataRowShouldBeValidMessageFormat_GenericTypeArgumentConflictingTypes">
@@ -539,12 +539,12 @@ The type declaring these methods should also respect the following rules:
       </trans-unit>
       <trans-unit id="StringAssertToAssertMessageFormat">
         <source>Use 'Assert.{0}' instead of 'StringAssert.{1}'</source>
-        <target state="new">Use 'Assert.{0}' instead of 'StringAssert.{1}'</target>
+        <target state="translated">使用 'Assert.{0}' 而不是 'StringAssert.{1}'</target>
         <note />
       </trans-unit>
       <trans-unit id="StringAssertToAssertTitle">
         <source>Use 'Assert' instead of 'StringAssert'</source>
-        <target state="new">Use 'Assert' instead of 'StringAssert'</target>
+        <target state="translated">使用 'Assert' 而不是 'StringAssert'</target>
         <note />
       </trans-unit>
       <trans-unit id="TestClassShouldBeValidMessageFormat">
---FILE---
@@ -14,7 +14,7 @@ internal sealed class DataRowTestMethodArgumentsInfo : ITestMethodArgumentsInfo
     private readonly ImmutableArray<ImmutableArray<string>> _argumentsRows;
     private readonly TestMethodParametersInfo _parametersInfo;
 
-    public bool IsTestArgumentsEntryReturnType { get; } = true;
+    public bool IsTestArgumentsEntryReturnType => true;
 
     public string? GeneratorMethodFullName { get; }
 
---FILE---
@@ -51,10 +51,10 @@ public AzureDevOpsReporter(
     public Type[] DataTypesProduced { get; } = [typeof(SessionFileArtifact)];
 
     /// <inheritdoc />
-    public string Uid { get; } = nameof(AzureDevOpsReporter);
+    public string Uid => nameof(AzureDevOpsReporter);
 
     /// <inheritdoc />
-    public string Version { get; } = AppVersion.DefaultSemVer;
+    public string Version => AppVersion.DefaultSemVer;
 
     /// <inheritdoc />
     public string DisplayName { get; } = AzureDevOpsResources.DisplayName;
---FILE---
@@ -51,9 +51,7 @@ public override async Task ExecuteRequestAsync(ITestFramework testFrameworkAdapt
                 await hotReloadOutputDevice.DisplayBeforeHotReloadSessionStartAsync().ConfigureAwait(false);
             }
 
-#pragma warning disable TPEXP // Type is for evaluation purposes only and is subject to change or removal in future updates. Suppress this diagnostic to proceed.
             await testFrameworkAdapter.ExecuteRequestAsync(new(request, messageBus, new SemaphoreSlimRequestCompleteNotifier(requestSemaphore), cancellationToken)).ConfigureAwait(false);
-#pragma warning restore TPEXP // Type is for evaluation purposes only and is subject to change or removal in future updates. Suppress this diagnostic to proceed.
 
             await requestSemaphore.WaitAsync(cancellationToken).ConfigureAwait(false);
             await ServiceProvider.GetBaseMessageBus().DrainDataAsync().ConfigureAwait(false);
---FILE---
@@ -73,11 +73,14 @@ public async Task<int> OrchestrateTestHostExecutionAsync()
             throw new InvalidOperationException(ExtensionResources.RetryFailedTestsNotSupportedInServerModeErrorMessage);
         }
 
-        if (IsHotReloadEnabled(_serviceProvider.GetEnvironment()))
+        IEnvironment environment = _serviceProvider.GetEnvironment();
+        if (IsHotReloadEnabled(environment))
         {
             throw new InvalidOperationException(ExtensionResources.RetryFailedTestsNotSupportedInHotReloadErrorMessage);
         }
 
+        environment.SetEnvironmentVariable(EnvironmentVariableConstants.TESTINGPLATFORM_TRX_TESTRUN_ID, Guid.NewGuid().ToString("N"));
+
         ILogger logger = _serviceProvider.GetLoggerFactory().CreateLogger<RetryOrchestrator>();
         IConfiguration configuration = _serviceProvider.GetConfiguration();
 
---FILE---
@@ -12,10 +12,10 @@ namespace Microsoft.Testing.Extensions.TrxReport.Abstractions;
 internal sealed class ToolTrxCompareFactory : IExtension
 {
     /// <inheritdoc />
-    public string Uid { get; } = nameof(TrxCompareTool);
+    public string Uid => nameof(TrxCompareTool);
 
     /// <inheritdoc />
-    public string Version { get; } = AppVersion.DefaultSemVer;
+    public string Version => AppVersion.DefaultSemVer;
 
     /// <inheritdoc />
     public string DisplayName { get; } = ExtensionResources.TrxComparerToolDisplayName;
---FILE---
@@ -16,10 +16,10 @@ internal sealed class TrxReportGeneratorCommandLine : ICommandLineOptionsProvide
     public const string TrxReportFileNameOptionName = "report-trx-filename";
 
     /// <inheritdoc />
-    public string Uid { get; } = nameof(TrxReportGeneratorCommandLine);
+    public string Uid => nameof(TrxReportGeneratorCommandLine);
 
     /// <inheritdoc />
-    public string Version { get; } = AppVersion.DefaultSemVer;
+    public string Version => AppVersion.DefaultSemVer;
 
     /// <inheritdoc />
     public string DisplayName { get; } = ExtensionResources.TrxReportGeneratorDisplayName;
---FILE---
@@ -31,7 +31,7 @@ public TrxCompareToolCommandLine(IExtension extension)
     public string Description => _extension.Description;
 
     /// <inheritdoc />
-    public string ToolName { get; } = TrxCompareTool.ToolName;
+    public string ToolName => TrxCompareTool.ToolName;
 
     /// <inheritdoc />
     public Task<bool> IsEnabledAsync() => Task.FromResult(true);
---FILE---
@@ -28,7 +28,7 @@ public TrxCompareTool(ICommandLineOptions commandLineOptions, IExtension extensi
     }
 
     /// <inheritdoc />
-    public string Name { get; } = ToolName;
+    public string Name => ToolName;
 
     /// <inheritdoc />
     public string Uid => _extension.Uid;
@@ -60,8 +60,9 @@ public async Task<int> RunAsync()
         List<(string TestName, string Outcome, string Storage)> comparedResults = [];
         List<string> comparedIssues = [];
         await _task.WhenAll(
-            _task.Run(() => CollectEntriesAndErrors(baselineFilePaths[0], trxNamespace, baseLineResults, baseLineIssues)),
-            _task.Run(() => CollectEntriesAndErrors(comparedFilePaths[0], trxNamespace, comparedResults, comparedIssues))).ConfigureAwait(false);
+            CollectEntriesAndErrorsAsync(baselineFilePaths[0], trxNamespace, baseLineResults, baseLineIssues),
+            CollectEntriesAndErrorsAsync(comparedFilePaths[0], trxNamespace, comparedResults, comparedIssues))
+            .ConfigureAwait(false);
 
         StringBuilder outputBuilder = new();
         AppendResultsAndIssues("Baseline", baselineFilePaths[0], baseLineResults, baseLineIssues, outputBuilder);
@@ -174,9 +175,10 @@ private static void AppendResultsAndIssues(string category, string filePath,
         outputBuilder.AppendLine();
     }
 
-    private static void CollectEntriesAndErrors(string trxFile, XNamespace ns, List<(string TestName, string Outcome, string Storage)> results, List<string> issues)
+    private static async Task CollectEntriesAndErrorsAsync(string trxFile, XNamespace ns, List<(string TestName, string Outcome, string Storage)> results, List<string> issues)
     {
-        var trxTestRun = XElement.Parse(File.ReadAllText(trxFile));
+        using FileStream stream = File.OpenRead(trxFile);
+        XElement trxTestRun = await XElement.LoadAsync(stream, LoadOptions.None, CancellationToken.None).ConfigureAwait(false);
         int testResultIndex = 0;
         foreach (XElement testResult in trxTestRun.Elements(ns + "Results").Elements(ns + "UnitTestResult"))
         {
---FILE---
@@ -89,10 +89,10 @@ public TrxReportGenerator(
     public Type[] DataTypesProduced { get; } = [typeof(SessionFileArtifact)];
 
     /// <inheritdoc />
-    public string Uid { get; } = nameof(TrxReportGenerator);
+    public string Uid => nameof(TrxReportGenerator);
 
     /// <inheritdoc />
-    public string Version { get; } = AppVersion.DefaultSemVer;
+    public string Version => AppVersion.DefaultSemVer;
 
     /// <inheritdoc />
     public string DisplayName { get; } = ExtensionResources.TrxReportGeneratorDisplayName;
---FILE---
@@ -236,15 +236,15 @@ public async ValueTask DisposeAsync()
         await DisposeHelper.DisposeAsync(_singleConnectionNamedPipeServer).ConfigureAwait(false);
 
         // Dispose the pipe descriptor after the server to ensure the pipe is closed.
-        _pipeNameDescription?.Dispose();
+        _pipeNameDescription.Dispose();
     }
 #else
     public void Dispose()
     {
         _singleConnectionNamedPipeServer?.Dispose();
 
         // Dispose the pipe descriptor after the server to ensure the pipe is closed.
-        _pipeNameDescription?.Dispose();
+        _pipeNameDescription.Dispose();
     }
 #endif
 
---FILE---
@@ -148,7 +148,12 @@ public TrxReportEngine(IFileSystem fileSystem, ITestApplicationModuleInfo testAp
             // create the xml doc
             var document = new XDocument(new XDeclaration("1.0", "UTF-8", null));
             var testRun = new XElement(_namespaceUri + "TestRun");
-            testRun.SetAttributeValue("id", Guid.NewGuid());
+            if (!Guid.TryParse(_environment.GetEnvironmentVariable(EnvironmentVariableConstants.TESTINGPLATFORM_TRX_TESTRUN_ID), out Guid testRunId))
+            {
+                testRunId = Guid.NewGuid();
+            }
+
+            testRun.SetAttributeValue("id", testRunId);
             string testRunName = $"{_environment.GetEnvironmentVariable("UserName")}@{_environment.MachineName} {FormatDateTimeForRunName(_clock.UtcNow)}";
             testRun.SetAttributeValue("name", testRunName);
 
---FILE---
@@ -34,10 +34,10 @@ public TrxTestApplicationLifecycleCallbacks(
 
     public NamedPipeClient? NamedPipeClient { get; private set; }
 
-    public string Uid { get; } = nameof(TrxTestApplicationLifecycleCallbacks);
+    public string Uid => nameof(TrxTestApplicationLifecycleCallbacks);
 
     /// <inheritdoc />
-    public string Version { get; } = AppVersion.DefaultSemVer;
+    public string Version => AppVersion.DefaultSemVer;
 
     /// <inheritdoc />
     public string DisplayName { get; } = ExtensionResources.TrxReportGeneratorDisplayName;
---FILE---
@@ -18,7 +18,7 @@ public sealed class VSTestBridgeExtensionBaseCapabilities : ITrxReportCapability
     private const string VSTestProviderSupport = "vstestProvider";
 
     /// <inheritdoc />
-    bool ITrxReportCapability.IsSupported { get; } = true;
+    bool ITrxReportCapability.IsSupported => true;
 
     /// <summary>
     /// Gets a value indicating whether a flag indicating whether the trx report capability is enabled.
---FILE---
@@ -15,16 +15,16 @@ internal sealed class RunSettingsConfigurationProvider(IFileSystem fileSystem) :
     private string? _runSettingsFileContent;
 
     /// <inheritdoc />
-    public string Uid { get; } = nameof(RunSettingsConfigurationProvider);
+    public string Uid => nameof(RunSettingsConfigurationProvider);
 
     /// <inheritdoc />
-    public string Version { get; } = AppVersion.DefaultSemVer;
+    public string Version => AppVersion.DefaultSemVer;
 
     /// <inheritdoc />
-    public string DisplayName { get; } = "VSTest Helpers: runsettings configuration";
+    public string DisplayName => "VSTest Helpers: runsettings configuration";
 
     /// <inheritdoc />
-    public string Description { get; } = "Configuration source to bridge VSTest xml runsettings configuration into Microsoft Testing Platform configuration model.";
+    public string Description => "Configuration source to bridge VSTest xml runsettings configuration into Microsoft Testing Platform configuration model.";
 
     public int Order => 2;
 
---FILE---
@@ -1,8 +1,6 @@
 ﻿// Copyright (c) Microsoft Corporation. All rights reserved.
 // Licensed under the MIT license. See LICENSE file in the project root for full license information.
 
-#pragma warning disable TPEXP // Type is for evaluation purposes only and is subject to change or removal in future updates. Suppress this diagnostic to proceed.
-
 using Microsoft.Testing.Extensions.VSTestBridge.Helpers;
 using Microsoft.Testing.Platform.Capabilities.TestFramework;
 using Microsoft.Testing.Platform.CommandLine;
---FILE---
@@ -1,8 +1,6 @@
 ﻿// Copyright (c) Microsoft Corporation. All rights reserved.
 // Licensed under the MIT license. See LICENSE file in the project root for full license information.
 
-#pragma warning disable TPEXP // Type is for evaluation purposes only and is subject to change or removal in future updates. Suppress this diagnostic to proceed.
-
 using Microsoft.Testing.Extensions.VSTestBridge.CommandLine;
 using Microsoft.Testing.Extensions.VSTestBridge.Resources;
 using Microsoft.Testing.Platform;
---FILE---
@@ -1,8 +1,6 @@
 ﻿// Copyright (c) Microsoft Corporation. All rights reserved.
 // Licensed under the MIT license. See LICENSE file in the project root for full license information.
 
-#pragma warning disable TPEXP // Type is for evaluation purposes only and is subject to change or removal in future updates. Suppress this diagnostic to proceed.
-
 using Microsoft.Testing.Extensions.VSTestBridge.CommandLine;
 using Microsoft.Testing.Extensions.VSTestBridge.Resources;
 using Microsoft.Testing.Platform;
---FILE---
@@ -1,8 +1,6 @@
 ﻿// Copyright (c) Microsoft Corporation. All rights reserved.
 // Licensed under the MIT license. See LICENSE file in the project root for full license information.
 
-#pragma warning disable TPEXP // Type is for evaluation purposes only and is subject to change or removal in future updates. Suppress this diagnostic to proceed.
-
 using Microsoft.Testing.Extensions.VSTestBridge.Helpers;
 using Microsoft.Testing.Platform.Capabilities.TestFramework;
 using Microsoft.Testing.Platform.CommandLine;
---FILE---
@@ -1,8 +1,6 @@
 ﻿// Copyright (c) Microsoft Corporation. All rights reserved.
 // Licensed under the MIT license. See LICENSE file in the project root for full license information.
 
-#pragma warning disable TPEXP // Type is for evaluation purposes only and is subject to change or removal in future updates. Suppress this diagnostic to proceed.
-
 using Microsoft.Testing.Extensions.TrxReport.Abstractions;
 using Microsoft.Testing.Extensions.VSTestBridge.Helpers;
 using Microsoft.Testing.Extensions.VSTestBridge.ObjectModel;
---FILE---
@@ -287,9 +287,7 @@ public bool TryGetDotnetPathByArchitecture(
 
         try
         {
-            using Stream stream = new FileStream(installLocation, FileMode.Open, FileAccess.Read);
-            using StreamReader streamReader = new(stream);
-            string content = streamReader.ReadToEnd().Trim();
+            string content = File.ReadAllText(installLocation).Trim();
             _resolutionLog($"DotnetHostHelper: '{installLocation}' content '{content}'");
             string path = Path.Combine(content, _muxerName);
             _resolutionLog($"DotnetHostHelper: Muxer resolved using '{installLocation}' in '{path}'");
---FILE---
@@ -71,17 +71,16 @@ internal static void FromFailedTest(this FailedTestInfoRequest failedTestInfoReq
             string nameAndPlace = place == null
                 ? $"{failedTestInfoRequest.DisplayName} ({failedTestInfoRequest.Duration})"
                     : $"{failedTestInfoRequest.DisplayName} ({failedTestInfoRequest.Duration}): {place}";
-            string? singleLineError = JoinSingleLineAndShorten(nameAndPlace, failedTestInfoRequest.ErrorMessage);
 
-            message = singleLineError!;
+            message = JoinSingleLineAndShorten(nameAndPlace, failedTestInfoRequest.ErrorMessage);
         }
     }
 
-    private static string? JoinSingleLineAndShorten(string first, string? second)
+    private static string JoinSingleLineAndShorten(string first, string? second)
         => second == null
             ? SingleLineAndShorten(first)
             : SingleLineAndShorten(first) + " " + SingleLineAndShorten(second);
 
-    private static string? SingleLineAndShorten(string? text)
-        => text == null ? null : (text.Length <= 1000 ? text : text[..1000]).Replace('\r', ' ').Replace('\n', ' ');
+    private static string SingleLineAndShorten(string text) =>
+        (text.Length <= 1000 ? text : text[..1000]).Replace('\r', ' ').Replace('\n', ' ');
 }
---FILE---
@@ -28,6 +28,7 @@ internal sealed class PlatformCommandLineProvider : ICommandLineOptionsProvider
     public const string TestHostControllerPIDOptionKey = "internal-testhostcontroller-pid";
     public const string ExitOnProcessExitOptionKey = "exit-on-process-exit";
     public const string ConfigFileOptionKey = "config-file";
+    public const string FilterUidOptionKey = "filter-uid";
 
     public const string ServerOptionKey = "server";
     public const string ClientPortOptionKey = "client-port";
@@ -57,6 +58,7 @@ internal sealed class PlatformCommandLineProvider : ICommandLineOptionsProvider
         new(IgnoreExitCodeOptionKey, PlatformResources.PlatformCommandLineIgnoreExitCodeOptionDescription, ArgumentArity.ExactlyOne, false, isBuiltIn: true),
         new(ExitOnProcessExitOptionKey, PlatformResources.PlatformCommandLineExitOnProcessExitOptionDescription, ArgumentArity.ExactlyOne, false, isBuiltIn: true),
         new(ConfigFileOptionKey, PlatformResources.PlatformCommandLineConfigFileOptionDescription, ArgumentArity.ExactlyOne, false, isBuiltIn: true),
+        new(FilterUidOptionKey, PlatformResources.PlatformCommandLineFilterUidOptionDescription, ArgumentArity.OneOrMore, false, isBuiltIn: true),
 
         // Hidden options
         new(HelpOptionQuestionMark, PlatformResources.PlatformCommandLineHelpOptionDescription, ArgumentArity.Zero, true, isBuiltIn: true),
@@ -70,10 +72,10 @@ internal sealed class PlatformCommandLineProvider : ICommandLineOptionsProvider
     ];
 
     /// <inheritdoc />
-    public string Uid { get; } = nameof(PlatformCommandLineProvider);
+    public string Uid => nameof(PlatformCommandLineProvider);
 
     /// <inheritdoc />
-    public string Version { get; } = AppVersion.DefaultSemVer;
+    public string Version => AppVersion.DefaultSemVer;
 
     /// <inheritdoc />
     public string DisplayName { get; } = PlatformResources.PlatformCommandLineProviderDisplayName;
---FILE---
@@ -15,18 +15,18 @@ internal sealed partial class JsonConfigurationSource(ITestApplicationModuleInfo
     private readonly FileLoggerProvider? _fileLoggerProvider = fileLoggerProvider;
 
     /// <inheritdoc />
-    public string Uid { get; } = nameof(JsonConfigurationSource);
+    public string Uid => nameof(JsonConfigurationSource);
 
     /// <inheritdoc />
-    public string Version { get; } = AppVersion.DefaultSemVer;
+    public string Version => AppVersion.DefaultSemVer;
 
     /// <inheritdoc />
     // Can be empty string because it's not used in the UI
-    public string DisplayName { get; } = string.Empty;
+    public string DisplayName => string.Empty;
 
     /// <inheritdoc />
     // Can be empty string because it's not used in the UI
-    public string Description { get; } = string.Empty;
+    public string Description => string.Empty;
 
     public int Order => 3;
 
---FILE---
@@ -41,13 +41,13 @@ public AbortForMaxFailedTestsExtension(
     public Type[] DataTypesConsumed { get; } = [typeof(TestNodeUpdateMessage)];
 
     /// <inheritdoc />
-    public string Uid { get; } = nameof(AbortForMaxFailedTestsExtension);
+    public string Uid => nameof(AbortForMaxFailedTestsExtension);
 
     /// <inheritdoc />
-    public string Version { get; } = AppVersion.DefaultSemVer;
+    public string Version => AppVersion.DefaultSemVer;
 
     /// <inheritdoc />
-    public string DisplayName { get; } = nameof(AbortForMaxFailedTestsExtension);
+    public string DisplayName => nameof(AbortForMaxFailedTestsExtension);
 
     /// <inheritdoc />
     public string Description { get; } = PlatformResources.AbortForMaxFailedTestsDescription;
---FILE---
@@ -3,36 +3,28 @@
 
 namespace Microsoft.Testing.Platform.Helpers;
 
-internal class ActionResult
+internal static class ActionResult
 {
-    protected ActionResult(bool isSuccess, object? result)
-    {
-        IsSuccess = isSuccess;
-        Result = result;
-    }
-
-    [MemberNotNullWhen(true, nameof(Result))]
-    public bool IsSuccess { get; }
-
-    public object? Result { get; }
-
     public static ActionResult<TResult> Ok<TResult>(TResult result)
         => new(true, result);
 
     public static ActionResult<TResult> Fail<TResult>()
         => new(false, default);
 }
 
-internal sealed class ActionResult<TResult> : ActionResult
+internal sealed class ActionResult<TResult>
 {
     internal ActionResult(bool isSuccess, TResult? result)
-        : base(isSuccess, result) => Result = result;
+    {
+        IsSuccess = isSuccess;
+        Result = result;
+    }
 
     [MemberNotNullWhen(true, nameof(Result))]
-    public new bool IsSuccess => base.IsSuccess;
+    public bool IsSuccess { get; }
 
-    public new TResult? Result { get; }
+    public TResult? Result { get; }
 
     public static implicit operator ActionResult<TResult>(TResult result)
-        => Ok(result);
+        => new(true, result);
 }
---FILE---
@@ -39,4 +39,7 @@ internal static class EnvironmentVariableConstants
 
     // Unhandled Exception
     public const string TESTINGPLATFORM_EXIT_PROCESS_ON_UNHANDLED_EXCEPTION = nameof(TESTINGPLATFORM_EXIT_PROCESS_ON_UNHANDLED_EXCEPTION);
+
+    // Trx
+    public const string TESTINGPLATFORM_TRX_TESTRUN_ID = nameof(TESTINGPLATFORM_TRX_TESTRUN_ID);
 }
---FILE---
@@ -19,13 +19,8 @@ internal interface IProcess : IDisposable
     /// <inheritdoc cref="Process.HasExited" />
     bool HasExited { get; }
 
-#if NETCOREAPP
     /// <inheritdoc cref="Process.MainModule" />
     IMainModule? MainModule { get; }
-#else
-    /// <inheritdoc cref="Process.MainModule" />
-    IMainModule MainModule { get; }
-#endif
 
     /// <summary>
     /// Instructs the Process component to wait for the associated process to exit, or for the cancellationToken to be canceled.
---FILE---
@@ -17,14 +17,5 @@ internal sealed class SystemFileSystem : IFileSystem
 
     public string ReadAllText(string path) => File.ReadAllText(path);
 
-#if NETCOREAPP
     public Task<string> ReadAllTextAsync(string path) => File.ReadAllTextAsync(path);
-#else
-    public async Task<string> ReadAllTextAsync(string path)
-    {
-        using FileStream stream = new(path, FileMode.Open, FileAccess.Read, FileShare.Read, 4096, FileOptions.Asynchronous | FileOptions.SequentialScan);
-        using StreamReader reader = new(stream);
-        return await reader.ReadToEndAsync().ConfigureAwait(false);
-    }
-#endif
 }
---FILE---
@@ -24,15 +24,10 @@ public SystemProcess(Process process)
 
     public int ExitCode => _process.ExitCode;
 
-#if NETCOREAPP
     public IMainModule? MainModule
         => _process.MainModule is null
             ? null
-            : (IMainModule)new SystemMainModule(_process.MainModule);
-#else
-    public IMainModule MainModule
-        => new SystemMainModule(_process.MainModule);
-#endif
+            : new SystemMainModule(_process.MainModule);
 
     private void OnProcessExited(object? sender, EventArgs e)
         => Exited?.Invoke(sender, e);
@@ -43,13 +38,8 @@ public void WaitForExit()
     public Task WaitForExitAsync()
         => _process.WaitForExitAsync();
 
-#if NETCOREAPP
     public void Kill()
         => _process.Kill(true);
-#else
-    public void Kill()
-        => _process.Kill();
-#endif
 
     public void Dispose() => _process.Dispose();
 #pragma warning restore CA1416
---FILE---
@@ -9,8 +9,8 @@ namespace Microsoft.Testing.Platform.IPC;
 
 internal abstract class NamedPipeBase
 {
-    private readonly Dictionary<Type, object> _typeSerializer = [];
-    private readonly Dictionary<int, object> _idSerializer = [];
+    private readonly Dictionary<Type, INamedPipeSerializer> _typeSerializer = [];
+    private readonly Dictionary<int, INamedPipeSerializer> _idSerializer = [];
 
     public void RegisterSerializer(INamedPipeSerializer namedPipeSerializer, Type type)
     {
@@ -19,16 +19,16 @@ public void RegisterSerializer(INamedPipeSerializer namedPipeSerializer, Type ty
     }
 
     protected INamedPipeSerializer GetSerializer(int id)
-        => _idSerializer.TryGetValue(id, out object? serializer)
-            ? (INamedPipeSerializer)serializer
+        => _idSerializer.TryGetValue(id, out INamedPipeSerializer? serializer)
+            ? serializer
             : throw new ArgumentException(string.Format(
                 CultureInfo.InvariantCulture,
                 PlatformResources.NoSerializerRegisteredWithIdErrorMessage,
                 id));
 
     protected INamedPipeSerializer GetSerializer(Type type)
-        => _typeSerializer.TryGetValue(type, out object? serializer)
-            ? (INamedPipeSerializer)serializer
+        => _typeSerializer.TryGetValue(type, out INamedPipeSerializer? serializer)
+            ? serializer
             : throw new ArgumentException(string.Format(
                 CultureInfo.InvariantCulture,
                 PlatformResources.NoSerializerRegisteredWithTypeErrorMessage,
---FILE---
@@ -10,20 +10,13 @@ internal sealed class PipeNameDescription(string name, bool isDirectory) : IDisp
 
     public string Name { get; } = name;
 
-    public void Dispose() => Dispose(true);
-
-    public void Dispose(bool disposing)
+    public void Dispose()
     {
         if (_disposed)
         {
             return;
         }
 
-        if (disposing)
-        {
-            // TODO: dispose managed state (managed objects).
-        }
-
         if (_isDirectory)
         {
             try
---FILE---
@@ -18,20 +18,12 @@ internal abstract class BaseSerializer
     protected static string ReadString(Stream stream)
     {
         Span<byte> len = stackalloc byte[sizeof(int)];
-#if NET7_0_OR_GREATER
         stream.ReadExactly(len);
-#else
-        _ = stream.Read(len);
-#endif
         int stringLen = BitConverter.ToInt32(len);
         byte[] bytes = ArrayPool<byte>.Shared.Rent(stringLen);
         try
         {
-#if NET7_0_OR_GREATER
             stream.ReadExactly(bytes, 0, stringLen);
-#else
-            _ = stream.Read(bytes, 0, stringLen);
-#endif
             return Encoding.UTF8.GetString(bytes, 0, stringLen);
         }
         finally
@@ -45,11 +37,7 @@ protected static string ReadStringValue(Stream stream, int size)
         byte[] bytes = ArrayPool<byte>.Shared.Rent(size);
         try
         {
-#if NET7_0_OR_GREATER
             stream.ReadExactly(bytes, 0, size);
-#else
-            _ = stream.Read(bytes, 0, size);
-#endif
             return Encoding.UTF8.GetString(bytes, 0, size);
         }
         finally
@@ -148,44 +136,28 @@ protected static void WriteBool(Stream stream, bool value)
     protected static int ReadInt(Stream stream)
     {
         Span<byte> bytes = stackalloc byte[sizeof(int)];
-#if NET7_0_OR_GREATER
         stream.ReadExactly(bytes);
-#else
-        _ = stream.Read(bytes);
-#endif
         return BitConverter.ToInt32(bytes);
     }
 
     protected static long ReadLong(Stream stream)
     {
         Span<byte> bytes = stackalloc byte[sizeof(long)];
-#if NET7_0_OR_GREATER
         stream.ReadExactly(bytes);
-#else
-        _ = stream.Read(bytes);
-#endif
         return BitConverter.ToInt64(bytes);
     }
 
     protected static ushort ReadShort(Stream stream)
     {
         Span<byte> bytes = stackalloc byte[sizeof(ushort)];
-#if NET7_0_OR_GREATER
         stream.ReadExactly(bytes);
-#else
-        _ = stream.Read(bytes);
-#endif
         return BitConverter.ToUInt16(bytes);
     }
 
     protected static bool ReadBool(Stream stream)
     {
         Span<byte> bytes = stackalloc byte[sizeof(bool)];
-#if NET7_0_OR_GREATER
         stream.ReadExactly(bytes);
-#else
-        _ = stream.Read(bytes);
-#endif
         return BitConverter.ToBoolean(bytes);
     }
 
---FILE---
@@ -42,9 +42,7 @@ public AsynchronousMessageBus(
     public override IDataConsumer[] DataConsumerServices
         => _dataConsumers;
 
-    public override async Task InitAsync() => await BuildConsumerProducersAsync().ConfigureAwait(false);
-
-    private async Task BuildConsumerProducersAsync()
+    public override async Task InitAsync()
     {
         foreach (IDataConsumer consumer in _dataConsumers)
         {
@@ -165,10 +163,7 @@ public override async Task DrainDataAsync()
             {
                 foreach (AsyncConsumerDataProcessor asyncMultiProducerMultiConsumerDataProcessor in dataProcessors)
                 {
-                    if (!consumerToDrain.TryGetValue(asyncMultiProducerMultiConsumerDataProcessor, out long _))
-                    {
-                        consumerToDrain.Add(asyncMultiProducerMultiConsumerDataProcessor, 0);
-                    }
+                    consumerToDrain.TryAdd(asyncMultiProducerMultiConsumerDataProcessor, 0);
 
                     long totalPayloadReceived = await asyncMultiProducerMultiConsumerDataProcessor.DrainDataAsync().ConfigureAwait(false);
                     if (consumerToDrain[asyncMultiProducerMultiConsumerDataProcessor] != totalPayloadReceived)
---FILE---
@@ -103,16 +103,16 @@ public async Task InitializeAsync()
     ];
 
     /// <inheritdoc />
-    public string Uid { get; } = nameof(BrowserOutputDevice);
+    public string Uid => nameof(BrowserOutputDevice);
 
     /// <inheritdoc />
-    public string Version { get; } = AppVersion.DefaultSemVer;
+    public string Version => AppVersion.DefaultSemVer;
 
     /// <inheritdoc />
-    public string DisplayName { get; } = "Test Platform Browser Console Service";
+    public string DisplayName => "Test Platform Browser Console Service";
 
     /// <inheritdoc />
-    public string Description { get; } = "Test Platform default browser console service";
+    public string Description => "Test Platform default browser console service";
 
     /// <inheritdoc />
     public Task<bool> IsEnabledAsync() => Task.FromResult(true);
---FILE---
@@ -18,10 +18,10 @@ internal sealed class TerminalTestReporterCommandLineOptionsProvider : ICommandL
     public const string OutputOptionDetailedArgument = "detailed";
 
     /// <inheritdoc />
-    public string Uid { get; } = nameof(TerminalTestReporterCommandLineOptionsProvider);
+    public string Uid => nameof(TerminalTestReporterCommandLineOptionsProvider);
 
     /// <inheritdoc />
-    public string Version { get; } = AppVersion.DefaultSemVer;
+    public string Version => AppVersion.DefaultSemVer;
 
     /// <inheritdoc />
     public string DisplayName { get; } = PlatformResources.TerminalTestReporterDisplayName;
---FILE---
@@ -178,16 +178,16 @@ private static string GetShortArchitecture(string runtimeIdentifier)
     ];
 
     /// <inheritdoc />
-    public string Uid { get; } = nameof(TerminalOutputDevice);
+    public string Uid => nameof(TerminalOutputDevice);
 
     /// <inheritdoc />
-    public string Version { get; } = AppVersion.DefaultSemVer;
+    public string Version => AppVersion.DefaultSemVer;
 
     /// <inheritdoc />
-    public string DisplayName { get; } = "Test Platform Console Service";
+    public string DisplayName => "Test Platform Console Service";
 
     /// <inheritdoc />
-    public string Description { get; } = "Test Platform default console service";
+    public string Description => "Test Platform default console service";
 
     /// <inheritdoc />
     public Task<bool> IsEnabledAsync() => Task.FromResult(true);
---FILE---
@@ -2,6 +2,7 @@
 // Licensed under the MIT license. See LICENSE file in the project root for full license information.
 
 using Microsoft.Testing.Platform.CommandLine;
+using Microsoft.Testing.Platform.Extensions.Messages;
 using Microsoft.Testing.Platform.Helpers;
 using Microsoft.Testing.Platform.Resources;
 
@@ -21,8 +22,18 @@ internal sealed class ConsoleTestExecutionFilterFactory(ICommandLineOptions comm
 
     public Task<bool> IsEnabledAsync() => Task.FromResult(true);
 
-    public Task<(bool Success, ITestExecutionFilter? TestExecutionFilter)> TryCreateAsync() =>
-        _commandLineService.TryGetOptionArgumentList(TreeNodeFilterCommandLineOptionsProvider.TreenodeFilter, out string[]? filter)
-            ? Task.FromResult((true, (ITestExecutionFilter?)new TreeNodeFilter(filter[0])))
-            : Task.FromResult((true, (ITestExecutionFilter?)new NopFilter()));
+    public Task<(bool Success, ITestExecutionFilter? TestExecutionFilter)> TryCreateAsync()
+    {
+        bool hasTreenodeFilter = _commandLineService.TryGetOptionArgumentList(TreeNodeFilterCommandLineOptionsProvider.TreenodeFilter, out string[]? treenodeFilter);
+        bool hasTestNodeUidFilter = _commandLineService.TryGetOptionArgumentList(PlatformCommandLineProvider.FilterUidOptionKey, out string[]? uidFilter);
+        ITestExecutionFilter filter = (hasTreenodeFilter, hasTestNodeUidFilter) switch
+        {
+            (true, true) => throw new NotSupportedException(PlatformResources.OnlyOneFilterSupported),
+            (true, false) => new TreeNodeFilter(treenodeFilter![0]),
+            (false, true) => new TestNodeUidListFilter([.. uidFilter!.Select(x => new TestNodeUid(x))]),
+            (false, false) => new NopFilter(),
+        };
+
+        return Task.FromResult<(bool, ITestExecutionFilter?)>((true, filter));
+    }
 }
---FILE---
@@ -7,5 +7,5 @@ namespace Microsoft.Testing.Platform.Requests;
 
 internal interface ITestExecutionFilterFactory : IExtension
 {
-    public Task<(bool Success, ITestExecutionFilter? TestExecutionFilter)> TryCreateAsync();
+    Task<(bool Success, ITestExecutionFilter? TestExecutionFilter)> TryCreateAsync();
 }
---FILE---
@@ -707,4 +707,10 @@ Takes one argument as string in the format &lt;value&gt;[h|m|s] where 'value' is
   <data name="AbortForMaxFailedTestsCapabilityNotAvailable" xml:space="preserve">
     <value>The current test framework does not implement 'IGracefulStopTestExecutionCapability' which is required for '--maximum-failed-tests' feature.</value>
   </data>
+  <data name="PlatformCommandLineFilterUidOptionDescription" xml:space="preserve">
+    <value>Provides a list of test node UIDs to filter by.</value>
+  </data>
+  <data name="OnlyOneFilterSupported" xml:space="preserve">
+    <value>Passing both '--treenode-filter' and '--filter-uid' is unsupported.</value>
+  </data>
 </root>
---FILE---
@@ -431,6 +431,11 @@
         <target state="translated">Nenalezeno</target>
         <note />
       </trans-unit>
+      <trans-unit id="OnlyOneFilterSupported">
+        <source>Passing both '--treenode-filter' and '--filter-uid' is unsupported.</source>
+        <target state="new">Passing both '--treenode-filter' and '--filter-uid' is unsupported.</target>
+        <note />
+      </trans-unit>
       <trans-unit id="OutOfProcessArtifactsProduced">
         <source>Out of process file artifacts produced:</source>
         <target state="translated">Vytvořené artefakty souboru mimo proces:</target>
@@ -533,6 +538,11 @@ Dostupné hodnoty jsou Trace, Debug, Information, Warning, Error a Critical.</ta
         <target state="translated">„ --{0}“ očekává jeden argument int PID.</target>
         <note />
       </trans-unit>
+      <trans-unit id="PlatformCommandLineFilterUidOptionDescription">
+        <source>Provides a list of test node UIDs to filter by.</source>
+        <target state="new">Provides a list of test node UIDs to filter by.</target>
+        <note />
+      </trans-unit>
       <trans-unit id="PlatformCommandLineHelpOptionDescription">
         <source>Show the command line help.</source>
         <target state="translated">Umožňuje zobrazit nápovědu příkazového řádku.</target>
---FILE---
@@ -431,6 +431,11 @@
         <target state="translated">Nicht gefunden</target>
         <note />
       </trans-unit>
+      <trans-unit id="OnlyOneFilterSupported">
+        <source>Passing both '--treenode-filter' and '--filter-uid' is unsupported.</source>
+        <target state="new">Passing both '--treenode-filter' and '--filter-uid' is unsupported.</target>
+        <note />
+      </trans-unit>
       <trans-unit id="OutOfProcessArtifactsProduced">
         <source>Out of process file artifacts produced:</source>
         <target state="translated">Nicht verarbeitete Dateiartefakte erstellt:</target>
@@ -533,6 +538,11 @@ Die verfügbaren Werte sind "Trace", "Debug", "Information", "Warning", "Error"
         <target state="translated">"--{0}" erwartet ein einzelnes int-PID-Argument.</target>
         <note />
       </trans-unit>
+      <trans-unit id="PlatformCommandLineFilterUidOptionDescription">
+        <source>Provides a list of test node UIDs to filter by.</source>
+        <target state="new">Provides a list of test node UIDs to filter by.</target>
+        <note />
+      </trans-unit>
       <trans-unit id="PlatformCommandLineHelpOptionDescription">
         <source>Show the command line help.</source>
         <target state="translated">Zeigen Sie die Hilfe zur Befehlszeile an.</target>
---FILE---
@@ -431,6 +431,11 @@
         <target state="translated">No se encontró</target>
         <note />
       </trans-unit>
+      <trans-unit id="OnlyOneFilterSupported">
+        <source>Passing both '--treenode-filter' and '--filter-uid' is unsupported.</source>
+        <target state="new">Passing both '--treenode-filter' and '--filter-uid' is unsupported.</target>
+        <note />
+      </trans-unit>
       <trans-unit id="OutOfProcessArtifactsProduced">
         <source>Out of process file artifacts produced:</source>
         <target state="translated">Artefactos de archivo fuera de proceso producidos:</target>
@@ -533,6 +538,11 @@ Los valores disponibles son 'Seguimiento', 'Depurar', 'Información', 'Advertenc
         <target state="translated">'--{0}' espera un único argumento PID entero</target>
         <note />
       </trans-unit>
+      <trans-unit id="PlatformCommandLineFilterUidOptionDescription">
+        <source>Provides a list of test node UIDs to filter by.</source>
+        <target state="new">Provides a list of test node UIDs to filter by.</target>
+        <note />
+      </trans-unit>
       <trans-unit id="PlatformCommandLineHelpOptionDescription">
         <source>Show the command line help.</source>
         <target state="translated">Muestre la ayuda de la línea de comandos.</target>
---FILE---
@@ -431,6 +431,11 @@
         <target state="translated">Introuvable</target>
         <note />
       </trans-unit>
+      <trans-unit id="OnlyOneFilterSupported">
+        <source>Passing both '--treenode-filter' and '--filter-uid' is unsupported.</source>
+        <target state="new">Passing both '--treenode-filter' and '--filter-uid' is unsupported.</target>
+        <note />
+      </trans-unit>
       <trans-unit id="OutOfProcessArtifactsProduced">
         <source>Out of process file artifacts produced:</source>
         <target state="translated">Artefacts de fichier hors processus produits :</target>
@@ -533,6 +538,11 @@ Les valeurs disponibles sont « Trace », « Debug », « Information »,
         <target state="translated">« --{0} » attend un seul argument PID int</target>
         <note />
       </trans-unit>
+      <trans-unit id="PlatformCommandLineFilterUidOptionDescription">
+        <source>Provides a list of test node UIDs to filter by.</source>
+        <target state="new">Provides a list of test node UIDs to filter by.</target>
+        <note />
+      </trans-unit>
       <trans-unit id="PlatformCommandLineHelpOptionDescription">
         <source>Show the command line help.</source>
         <target state="translated">Afficher l’aide de la ligne de commande.</target>
---FILE---
@@ -431,6 +431,11 @@
         <target state="translated">Non trovato</target>
         <note />
       </trans-unit>
+      <trans-unit id="OnlyOneFilterSupported">
+        <source>Passing both '--treenode-filter' and '--filter-uid' is unsupported.</source>
+        <target state="new">Passing both '--treenode-filter' and '--filter-uid' is unsupported.</target>
+        <note />
+      </trans-unit>
       <trans-unit id="OutOfProcessArtifactsProduced">
         <source>Out of process file artifacts produced:</source>
         <target state="translated">Artefatti file non in elaborazione prodotti:</target>
@@ -533,6 +538,11 @@ I valori disponibili sono 'Trace', 'Debug', 'Information', 'Warning', 'Error' e
         <target state="translated">'--{0}' prevede un singolo argomento PID int</target>
         <note />
       </trans-unit>
+      <trans-unit id="PlatformCommandLineFilterUidOptionDescription">
+        <source>Provides a list of test node UIDs to filter by.</source>
+        <target state="new">Provides a list of test node UIDs to filter by.</target>
+        <note />
+      </trans-unit>
       <trans-unit id="PlatformCommandLineHelpOptionDescription">
         <source>Show the command line help.</source>
         <target state="translated">Mostra la Guida della riga di comando.</target>
---FILE---
@@ -431,6 +431,11 @@
         <target state="translated">見つかりません</target>
         <note />
       </trans-unit>
+      <trans-unit id="OnlyOneFilterSupported">
+        <source>Passing both '--treenode-filter' and '--filter-uid' is unsupported.</source>
+        <target state="new">Passing both '--treenode-filter' and '--filter-uid' is unsupported.</target>
+        <note />
+      </trans-unit>
       <trans-unit id="OutOfProcessArtifactsProduced">
         <source>Out of process file artifacts produced:</source>
         <target state="translated">アウトプロセスのファイル成果物が生成されました:</target>
@@ -534,6 +539,11 @@ The available values are 'Trace', 'Debug', 'Information', 'Warning', 'Error', an
         <target state="translated">'--{0}' には 1 つの int PID 引数が必要です</target>
         <note />
       </trans-unit>
+      <trans-unit id="PlatformCommandLineFilterUidOptionDescription">
+        <source>Provides a list of test node UIDs to filter by.</source>
+        <target state="new">Provides a list of test node UIDs to filter by.</target>
+        <note />
+      </trans-unit>
       <trans-unit id="PlatformCommandLineHelpOptionDescription">
         <source>Show the command line help.</source>
         <target state="translated">コマンド ラインヘルプを表示します。</target>
---FILE---
@@ -431,6 +431,11 @@
         <target state="translated">찾을 수 없음</target>
         <note />
       </trans-unit>
+      <trans-unit id="OnlyOneFilterSupported">
+        <source>Passing both '--treenode-filter' and '--filter-uid' is unsupported.</source>
+        <target state="new">Passing both '--treenode-filter' and '--filter-uid' is unsupported.</target>
+        <note />
+      </trans-unit>
       <trans-unit id="OutOfProcessArtifactsProduced">
         <source>Out of process file artifacts produced:</source>
         <target state="translated">생성된 Out of process 파일 아티팩트:</target>
@@ -533,6 +538,11 @@ The available values are 'Trace', 'Debug', 'Information', 'Warning', 'Error', an
         <target state="translated">'--{0}'에는 단일 int PID 인수가 필요합니다.</target>
         <note />
       </trans-unit>
+      <trans-unit id="PlatformCommandLineFilterUidOptionDescription">
+        <source>Provides a list of test node UIDs to filter by.</source>
+        <target state="new">Provides a list of test node UIDs to filter by.</target>
+        <note />
+      </trans-unit>
       <trans-unit id="PlatformCommandLineHelpOptionDescription">
         <source>Show the command line help.</source>
         <target state="translated">명령줄 도움말을 표시합니다.</target>
---FILE---
@@ -431,6 +431,11 @@
         <target state="translated">Nie znaleziono</target>
         <note />
       </trans-unit>
+      <trans-unit id="OnlyOneFilterSupported">
+        <source>Passing both '--treenode-filter' and '--filter-uid' is unsupported.</source>
+        <target state="new">Passing both '--treenode-filter' and '--filter-uid' is unsupported.</target>
+        <note />
+      </trans-unit>
       <trans-unit id="OutOfProcessArtifactsProduced">
         <source>Out of process file artifacts produced:</source>
         <target state="translated">Wygenerowane artefakty pliku poza procesem:</target>
@@ -533,6 +538,11 @@ Dostępne wartości to „Trace”, „Debug”, „Information”, „Warning
         <target state="translated">„--{0}” oczekuje pojedynczego argumentu int identyfikatora PID</target>
         <note />
       </trans-unit>
+      <trans-unit id="PlatformCommandLineFilterUidOptionDescription">
+        <source>Provides a list of test node UIDs to filter by.</source>
+        <target state="new">Provides a list of test node UIDs to filter by.</target>
+        <note />
+      </trans-unit>
       <trans-unit id="PlatformCommandLineHelpOptionDescription">
         <source>Show the command line help.</source>
         <target state="translated">Pokaż pomoc wiersza polecenia.</target>
---FILE---
@@ -431,6 +431,11 @@
         <target state="translated">Não encontrado</target>
         <note />
       </trans-unit>
+      <trans-unit id="OnlyOneFilterSupported">
+        <source>Passing both '--treenode-filter' and '--filter-uid' is unsupported.</source>
+        <target state="new">Passing both '--treenode-filter' and '--filter-uid' is unsupported.</target>
+        <note />
+      </trans-unit>
       <trans-unit id="OutOfProcessArtifactsProduced">
         <source>Out of process file artifacts produced:</source>
         <target state="translated">Artefatos de arquivo fora do processo produzidos:</target>
@@ -533,6 +538,11 @@ Os valores disponíveis são 'Rastreamento', 'Depuração', 'Informação', 'Avi
         <target state="translated">"--{0}" espera um único argumento int PID</target>
         <note />
       </trans-unit>
+      <trans-unit id="PlatformCommandLineFilterUidOptionDescription">
+        <source>Provides a list of test node UIDs to filter by.</source>
+        <target state="new">Provides a list of test node UIDs to filter by.</target>
+        <note />
+      </trans-unit>
       <trans-unit id="PlatformCommandLineHelpOptionDescription">
         <source>Show the command line help.</source>
         <target state="translated">Mostrar a ajuda da linha de comando.</target>
---FILE---
@@ -431,6 +431,11 @@
         <target state="translated">Не найдено</target>
         <note />
       </trans-unit>
+      <trans-unit id="OnlyOneFilterSupported">
+        <source>Passing both '--treenode-filter' and '--filter-uid' is unsupported.</source>
+        <target state="new">Passing both '--treenode-filter' and '--filter-uid' is unsupported.</target>
+        <note />
+      </trans-unit>
       <trans-unit id="OutOfProcessArtifactsProduced">
         <source>Out of process file artifacts produced:</source>
         <target state="translated">Созданные вне процесса артефакты файлов:</target>
@@ -533,6 +538,11 @@ The available values are 'Trace', 'Debug', 'Information', 'Warning', 'Error', an
         <target state="translated">"--{0}" ожидает один аргумент int PID</target>
         <note />
       </trans-unit>
+      <trans-unit id="PlatformCommandLineFilterUidOptionDescription">
+        <source>Provides a list of test node UIDs to filter by.</source>
+        <target state="new">Provides a list of test node UIDs to filter by.</target>
+        <note />
+      </trans-unit>
       <trans-unit id="PlatformCommandLineHelpOptionDescription">
         <source>Show the command line help.</source>
         <target state="translated">Показать справку по командной строке.</target>
---FILE---
@@ -431,6 +431,11 @@
         <target state="translated">Bulunamadı</target>
         <note />
       </trans-unit>
+      <trans-unit id="OnlyOneFilterSupported">
+        <source>Passing both '--treenode-filter' and '--filter-uid' is unsupported.</source>
+        <target state="new">Passing both '--treenode-filter' and '--filter-uid' is unsupported.</target>
+        <note />
+      </trans-unit>
       <trans-unit id="OutOfProcessArtifactsProduced">
         <source>Out of process file artifacts produced:</source>
         <target state="translated">Üretilen işlem dışı dosya yapıtları:</target>
@@ -533,6 +538,11 @@ Kullanılabilir değerler: 'Trace', 'Debug', 'Information', 'Warning', 'Error' v
         <target state="translated">'--{0}', tek bir int PID bağımsız değişkeni bekliyor</target>
         <note />
       </trans-unit>
+      <trans-unit id="PlatformCommandLineFilterUidOptionDescription">
+        <source>Provides a list of test node UIDs to filter by.</source>
+        <target state="new">Provides a list of test node UIDs to filter by.</target>
+        <note />
+      </trans-unit>
       <trans-unit id="PlatformCommandLineHelpOptionDescription">
         <source>Show the command line help.</source>
         <target state="translated">Komut satırı yardımını gösterir.</target>
---FILE---
@@ -431,6 +431,11 @@
         <target state="translated">未找到</target>
         <note />
       </trans-unit>
+      <trans-unit id="OnlyOneFilterSupported">
+        <source>Passing both '--treenode-filter' and '--filter-uid' is unsupported.</source>
+        <target state="new">Passing both '--treenode-filter' and '--filter-uid' is unsupported.</target>
+        <note />
+      </trans-unit>
       <trans-unit id="OutOfProcessArtifactsProduced">
         <source>Out of process file artifacts produced:</source>
         <target state="translated">生成的进程外文件项目:</target>
@@ -533,6 +538,11 @@ The available values are 'Trace', 'Debug', 'Information', 'Warning', 'Error', an
         <target state="translated">“--{0}”需要单个 int PID 参数</target>
         <note />
       </trans-unit>
+      <trans-unit id="PlatformCommandLineFilterUidOptionDescription">
+        <source>Provides a list of test node UIDs to filter by.</source>
+        <target state="new">Provides a list of test node UIDs to filter by.</target>
+        <note />
+      </trans-unit>
       <trans-unit id="PlatformCommandLineHelpOptionDescription">
         <source>Show the command line help.</source>
         <target state="translated">显示命令行帮助。</target>
---FILE---
@@ -431,6 +431,11 @@
         <target state="translated">找不到</target>
         <note />
       </trans-unit>
+      <trans-unit id="OnlyOneFilterSupported">
+        <source>Passing both '--treenode-filter' and '--filter-uid' is unsupported.</source>
+        <target state="new">Passing both '--treenode-filter' and '--filter-uid' is unsupported.</target>
+        <note />
+      </trans-unit>
       <trans-unit id="OutOfProcessArtifactsProduced">
         <source>Out of process file artifacts produced:</source>
         <target state="translated">產生的流程外檔案成品：</target>
@@ -533,6 +538,11 @@ The available values are 'Trace', 'Debug', 'Information', 'Warning', 'Error', an
         <target state="translated">'--{0}' 需要單一 int PID 引數</target>
         <note />
       </trans-unit>
+      <trans-unit id="PlatformCommandLineFilterUidOptionDescription">
+        <source>Provides a list of test node UIDs to filter by.</source>
+        <target state="new">Provides a list of test node UIDs to filter by.</target>
+        <note />
+      </trans-unit>
       <trans-unit id="PlatformCommandLineHelpOptionDescription">
         <source>Show the command line help.</source>
         <target state="translated">顯示命令列說明。</target>
---FILE---
@@ -354,10 +354,7 @@ static SerializerUtilities()
                     }
                 }
 
-                if (!properties.ContainsKey("node-type"))
-                {
-                    properties["node-type"] = "group";
-                }
+                properties.TryAdd("node-type", "group");
 
                 return properties;
             });
---FILE---
@@ -85,20 +85,18 @@ public string GetProcessPath()
         => GetProcessPath(_environment, _process, throwOnNull: true)!;
 
     private static string? GetProcessPath(IEnvironment environment, IProcessHandler process, bool throwOnNull = false)
-#if NETCOREAPP
     {
+#if NETCOREAPP
         string? processPath = environment.ProcessPath;
-        ApplicationStateGuard.Ensure(processPath is not null || !throwOnNull);
-
-        return processPath;
-    }
 #else
-    {
         using IProcess currentProcess = process.GetCurrentProcess();
-        return currentProcess.MainModule.FileName;
-    }
+        string? processPath = currentProcess.MainModule?.FileName;
 #endif
 
+        ApplicationStateGuard.Ensure(processPath is not null || !throwOnNull);
+        return processPath;
+    }
+
     public ExecutableInfo GetCurrentExecutableInfo()
     {
         bool isDotnetMuxer = IsCurrentTestApplicationHostDotnetMuxer;
---FILE---
@@ -64,7 +64,7 @@ public PlatformInformation()
         }
     }
 
-    public string Name { get; } = "Microsoft.Testing.Platform";
+    public string Name => "Microsoft.Testing.Platform";
 
     public DateTimeOffset? BuildDate { get; }
 
---FILE---
@@ -36,10 +36,10 @@ public TestApplicationResult(
     }
 
     /// <inheritdoc />
-    public string Uid { get; } = nameof(TestApplicationResult);
+    public string Uid => nameof(TestApplicationResult);
 
     /// <inheritdoc />
-    public string Version { get; } = AppVersion.DefaultSemVer;
+    public string Version => AppVersion.DefaultSemVer;
 
     /// <inheritdoc />
     public string DisplayName { get; } = PlatformResources.TestApplicationResultDisplayName;
---FILE---
@@ -23,7 +23,7 @@ public WinUITestTargetAttribute(Type applicationType)
 
         if (!typeof(UI.Xaml.Application).IsAssignableFrom(applicationType))
         {
-            throw new ArgumentException(string.Format(CultureInfo.InvariantCulture, FrameworkMessages.ArgumentXMustDeriveFromClassY, nameof(applicationType), "Microsoft.UI.Xaml.Application"), nameof(applicationType));
+            throw new ArgumentException(string.Format(CultureInfo.InvariantCulture, FrameworkExtensionsMessages.ArgumentXMustDeriveFromClassY, nameof(applicationType), "Microsoft.UI.Xaml.Application"), nameof(applicationType));
         }
 
         ApplicationType = applicationType;
---FILE---
@@ -62,7 +62,7 @@ internal override async Task<TestResult[]> ExecuteAsync(ITestMethod testMethod)
     {
         // TODO: Code seems to be assuming DeclaringType is never null, but it can be null.
         // Using 'bang' notation for now to ensure same behavior.
-        DispatcherQueue dispatcher = GetDispatcherQueue(testMethod.MethodInfo.DeclaringType!.Assembly) ?? throw new InvalidOperationException(FrameworkMessages.AsyncUITestMethodWithNoDispatcherQueue);
+        DispatcherQueue dispatcher = GetDispatcherQueue(testMethod.MethodInfo.DeclaringType!.Assembly) ?? throw new InvalidOperationException(FrameworkExtensionsMessages.AsyncUITestMethodWithNoDispatcherQueue);
         if (dispatcher.HasThreadAccess)
         {
             try
---FILE---
@@ -0,0 +1,81 @@
+﻿//------------------------------------------------------------------------------
+// <auto-generated>
+//     This code was generated by a tool.
+//     Runtime Version:4.0.30319.42000
+//
+//     Changes to this file may cause incorrect behavior and will be lost if
+//     the code is regenerated.
+// </auto-generated>
+//------------------------------------------------------------------------------
+
+namespace Microsoft.VisualStudio.TestTools.UnitTesting {
+    using System;
+    
+    
+    /// <summary>
+    ///   A strongly-typed resource class, for looking up localized strings, etc.
+    /// </summary>
+    // This class was auto-generated by the StronglyTypedResourceBuilder
+    // class via a tool like ResGen or Visual Studio.
+    // To add or remove a member, edit your .ResX file then rerun ResGen
+    // with the /str option, or rebuild your VS project.
+    [global::System.CodeDom.Compiler.GeneratedCodeAttribute("System.Resources.Tools.StronglyTypedResourceBuilder", "17.0.0.0")]
+    [global::System.Diagnostics.DebuggerNonUserCodeAttribute()]
+    [global::System.Runtime.CompilerServices.CompilerGeneratedAttribute()]
+    internal class FrameworkExtensionsMessages {
+        
+        private static global::System.Resources.ResourceManager resourceMan;
+        
+        private static global::System.Globalization.CultureInfo resourceCulture;
+        
+        [global::System.Diagnostics.CodeAnalysis.SuppressMessageAttribute("Microsoft.Performance", "CA1811:AvoidUncalledPrivateCode")]
+        internal FrameworkExtensionsMessages() {
+        }
+        
+        /// <summary>
+        ///   Returns the cached ResourceManager instance used by this class.
+        /// </summary>
+        [global::System.ComponentModel.EditorBrowsableAttribute(global::System.ComponentModel.EditorBrowsableState.Advanced)]
+        internal static global::System.Resources.ResourceManager ResourceManager {
+            get {
+                if (object.ReferenceEquals(resourceMan, null)) {
+                    global::System.Resources.ResourceManager temp = new global::System.Resources.ResourceManager("Microsoft.VisualStudio.TestTools.UnitTesting.Resources.FrameworkExtensionsMessages", typeof(FrameworkExtensionsMessages).Assembly);
+                    resourceMan = temp;
+                }
+                return resourceMan;
+            }
+        }
+        
+        /// <summary>
+        ///   Overrides the current thread's CurrentUICulture property for all
+        ///   resource lookups using this strongly typed resource class.
+        /// </summary>
+        [global::System.ComponentModel.EditorBrowsableAttribute(global::System.ComponentModel.EditorBrowsableState.Advanced)]
+        internal static global::System.Globalization.CultureInfo Culture {
+            get {
+                return resourceCulture;
+            }
+            set {
+                resourceCulture = value;
+            }
+        }
+        
+        /// <summary>
+        ///   Looks up a localized string similar to Type &apos;{0}&apos; is not assignable to &apos;{1}&apos;..
+        /// </summary>
+        internal static string ArgumentXMustDeriveFromClassY {
+            get {
+                return ResourceManager.GetString("ArgumentXMustDeriveFromClassY", resourceCulture);
+            }
+        }
+        
+        /// <summary>
+        ///   Looks up a localized string similar to UITestMethodAttribute.DispatcherQueue should not be null. To use UITestMethodAttribute within a WinUI Desktop App, remember to set the static UITestMethodAttribute.DispatcherQueue during the test initialization..
+        /// </summary>
+        internal static string AsyncUITestMethodWithNoDispatcherQueue {
+            get {
+                return ResourceManager.GetString("AsyncUITestMethodWithNoDispatcherQueue", resourceCulture);
+            }
+        }
+    }
+}
---FILE---
@@ -0,0 +1,130 @@
+<?xml version="1.0" encoding="utf-8"?>
+<root>
+  <!-- 
+    Microsoft ResX Schema 
+    
+    Version 2.0
+    
+    The primary goals of this format is to allow a simple XML format 
+    that is mostly human readable. The generation and parsing of the 
+    various data types are done through the TypeConverter classes 
+    associated with the data types.
+    
+    Example:
+    
+    ... ado.net/XML headers & schema ...
+    <resheader name="resmimetype">text/microsoft-resx</resheader>
+    <resheader name="version">2.0</resheader>
+    <resheader name="reader">System.Resources.ResXResourceReader, System.Windows.Forms, ...</resheader>
+    <resheader name="writer">System.Resources.ResXResourceWriter, System.Windows.Forms, ...</resheader>
+    <data name="Name1"><value>this is my long string</value><comment>this is a comment</comment></data>
+    <data name="Color1" type="System.Drawing.Color, System.Drawing">Blue</data>
+    <data name="Bitmap1" mimetype="application/x-microsoft.net.object.binary.base64">
+        <value>[base64 mime encoded serialized .NET Framework object]</value>
+    </data>
+    <data name="Icon1" type="System.Drawing.Icon, System.Drawing" mimetype="application/x-microsoft.net.object.bytearray.base64">
+        <value>[base64 mime encoded string representing a byte array form of the .NET Framework object]</value>
+        <comment>This is a comment</comment>
+    </data>
+                
+    There are any number of "resheader" rows that contain simple 
+    name/value pairs.
+    
+    Each data row contains a name, and value. The row also contains a 
+    type or mimetype. Type corresponds to a .NET class that support 
+    text/value conversion through the TypeConverter architecture. 
+    Classes that don't support this are serialized and stored with the 
+    mimetype set.
+    
+    The mimetype is used for serialized objects, and tells the 
+    ResXResourceReader how to depersist the object. This is currently not 
+    extensible. For a given mimetype the value must be set accordingly:
+    
+    Note - application/x-microsoft.net.object.binary.base64 is the format 
+    that the ResXResourceWriter will generate, however the reader can 
+    read any of the formats listed below.
+    
+    mimetype: application/x-microsoft.net.object.binary.base64
+    value   : The object must be serialized with 
+            : System.Runtime.Serialization.Formatters.Binary.BinaryFormatter
+            : and then encoded with base64 encoding.
+    
+    mimetype: application/x-microsoft.net.object.soap.base64
+    value   : The object must be serialized with 
+            : System.Runtime.Serialization.Formatters.Soap.SoapFormatter
+            : and then encoded with base64 encoding.
+
+    mimetype: application/x-microsoft.net.object.bytearray.base64
+    value   : The object must be serialized into a byte array 
+            : using a System.ComponentModel.TypeConverter
+            : and then encoded with base64 encoding.
+    -->
+  <xsd:schema id="root" xmlns="" xmlns:xsd="http://www.w3.org/2001/XMLSchema" xmlns:msdata="urn:schemas-microsoft-com:xml-msdata">
+    <xsd:import namespace="http://www.w3.org/XML/1998/namespace" />
+    <xsd:element name="root" msdata:IsDataSet="true">
+      <xsd:complexType>
+        <xsd:choice maxOccurs="unbounded">
+          <xsd:element name="metadata">
+            <xsd:complexType>
+              <xsd:sequence>
+                <xsd:element name="value" type="xsd:string" minOccurs="0" />
+              </xsd:sequence>
+              <xsd:attribute name="name" use="required" type="xsd:string" />
+              <xsd:attribute name="type" type="xsd:string" />
+              <xsd:attribute name="mimetype" type="xsd:string" />
+              <xsd:attribute ref="xml:space" />
+            </xsd:complexType>
+          </xsd:element>
+          <xsd:element name="assembly">
+            <xsd:complexType>
+              <xsd:attribute name="alias" type="xsd:string" />
+              <xsd:attribute name="name" type="xsd:string" />
+            </xsd:complexType>
+          </xsd:element>
+          <xsd:element name="data">
+            <xsd:complexType>
+              <xsd:sequence>
+                <xsd:element name="value" type="xsd:string" minOccurs="0" msdata:Ordinal="1" />
+                <xsd:element name="comment" type="xsd:string" minOccurs="0" msdata:Ordinal="2" />
+              </xsd:sequence>
+              <xsd:attribute name="name" type="xsd:string" use="required" msdata:Ordinal="1" />
+              <xsd:attribute name="type" type="xsd:string" msdata:Ordinal="3" />
+              <xsd:attribute name="mimetype" type="xsd:string" msdata:Ordinal="4" />
+              <xsd:attribute ref="xml:space" />
+            </xsd:complexType>
+          </xsd:element>
+          <xsd:element name="resheader">
+            <xsd:complexType>
+              <xsd:sequence>
+                <xsd:element name="value" type="xsd:string" minOccurs="0" msdata:Ordinal="1" />
+              </xsd:sequence>
+              <xsd:attribute name="name" type="xsd:string" use="required" />
+            </xsd:complexType>
+          </xsd:element>
+        </xsd:choice>
+      </xsd:complexType>
+    </xsd:element>
+  </xsd:schema>
+  <resheader name="resmimetype">
+    <value>text/microsoft-resx</value>
+  </resheader>
+  <resheader name="version">
+    <value>2.0</value>
+  </resheader>
+  <resheader name="reader">
+    <value>System.Resources.ResXResourceReader, System.Windows.Forms, Version=4.0.0.0, Culture=neutral, PublicKeyToken=b77a5c561934e089</value>
+  </resheader>
+  <resheader name="writer">
+    <value>System.Resources.ResXResourceWriter, System.Windows.Forms, Version=4.0.0.0, Culture=neutral, PublicKeyToken=b77a5c561934e089</value>
+  </resheader>
+  <data name="ArgumentXMustDeriveFromClassY" xml:space="preserve">
+    <value>Type '{0}' is not assignable to '{1}'.</value>
+    <comment>
+      - {0} argument name like "applicationType"
+      - {1} fully qualified class name like "Microsoft.UI.Xaml.Application"
+    </comment>
+  </data>
+  <data name="AsyncUITestMethodWithNoDispatcherQueue" xml:space="preserve">
+    <value>UITestMethodAttribute.DispatcherQueue should not be null. To use UITestMethodAttribute within a WinUI Desktop App, remember to set the static UITestMethodAttribute.DispatcherQueue during the test initialization.</value>
+  </data>
+</root>
\ No newline at end of file
---FILE---
@@ -0,0 +1,20 @@
+﻿<?xml version="1.0" encoding="utf-8"?>
+<xliff xmlns="urn:oasis:names:tc:xliff:document:1.2" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" version="1.2" xsi:schemaLocation="urn:oasis:names:tc:xliff:document:1.2 xliff-core-1.2-transitional.xsd">
+  <file datatype="xml" source-language="en" original="../FrameworkExtensionsMessages.resx" target-language="cs">
+    <body>
+      <trans-unit id="ArgumentXMustDeriveFromClassY">
+        <source>Type '{0}' is not assignable to '{1}'.</source>
+        <target state="new">Type '{0}' is not assignable to '{1}'.</target>
+        <note>
+      - {0} argument name like "applicationType"
+      - {1} fully qualified class name like "Microsoft.UI.Xaml.Application"
+    </note>
+      </trans-unit>
+      <trans-unit id="AsyncUITestMethodWithNoDispatcherQueue">
+        <source>UITestMethodAttribute.DispatcherQueue should not be null. To use UITestMethodAttribute within a WinUI Desktop App, remember to set the static UITestMethodAttribute.DispatcherQueue during the test initialization.</source>
+        <target state="new">UITestMethodAttribute.DispatcherQueue should not be null. To use UITestMethodAttribute within a WinUI Desktop App, remember to set the static UITestMethodAttribute.DispatcherQueue during the test initialization.</target>
+        <note></note>
+      </trans-unit>
+    </body>
+  </file>
+</xliff>
\ No newline at end of file
---FILE---
@@ -0,0 +1,20 @@
+﻿<?xml version="1.0" encoding="utf-8"?>
+<xliff xmlns="urn:oasis:names:tc:xliff:document:1.2" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" version="1.2" xsi:schemaLocation="urn:oasis:names:tc:xliff:document:1.2 xliff-core-1.2-transitional.xsd">
+  <file datatype="xml" source-language="en" original="../FrameworkExtensionsMessages.resx" target-language="de">
+    <body>
+      <trans-unit id="ArgumentXMustDeriveFromClassY">
+        <source>Type '{0}' is not assignable to '{1}'.</source>
+        <target state="new">Type '{0}' is not assignable to '{1}'.</target>
+        <note>
+      - {0} argument name like "applicationType"
+      - {1} fully qualified class name like "Microsoft.UI.Xaml.Application"
+    </note>
+      </trans-unit>
+      <trans-unit id="AsyncUITestMethodWithNoDispatcherQueue">
+        <source>UITestMethodAttribute.DispatcherQueue should not be null. To use UITestMethodAttribute within a WinUI Desktop App, remember to set the static UITestMethodAttribute.DispatcherQueue during the test initialization.</source>
+        <target state="new">UITestMethodAttribute.DispatcherQueue should not be null. To use UITestMethodAttribute within a WinUI Desktop App, remember to set the static UITestMethodAttribute.DispatcherQueue during the test initialization.</target>
+        <note></note>
+      </trans-unit>
+    </body>
+  </file>
+</xliff>
\ No newline at end of file
---FILE---
@@ -0,0 +1,20 @@
+﻿<?xml version="1.0" encoding="utf-8"?>
+<xliff xmlns="urn:oasis:names:tc:xliff:document:1.2" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" version="1.2" xsi:schemaLocation="urn:oasis:names:tc:xliff:document:1.2 xliff-core-1.2-transitional.xsd">
+  <file datatype="xml" source-language="en" original="../FrameworkExtensionsMessages.resx" target-language="es">
+    <body>
+      <trans-unit id="ArgumentXMustDeriveFromClassY">
+        <source>Type '{0}' is not assignable to '{1}'.</source>
+        <target state="new">Type '{0}' is not assignable to '{1}'.</target>
+        <note>
+      - {0} argument name like "applicationType"
+      - {1} fully qualified class name like "Microsoft.UI.Xaml.Application"
+    </note>
+      </trans-unit>
+      <trans-unit id="AsyncUITestMethodWithNoDispatcherQueue">
+        <source>UITestMethodAttribute.DispatcherQueue should not be null. To use UITestMethodAttribute within a WinUI Desktop App, remember to set the static UITestMethodAttribute.DispatcherQueue during the test initialization.</source>
+        <target state="new">UITestMethodAttribute.DispatcherQueue should not be null. To use UITestMethodAttribute within a WinUI Desktop App, remember to set the static UITestMethodAttribute.DispatcherQueue during the test initialization.</target>
+        <note></note>
+      </trans-unit>
+    </body>
+  </file>
+</xliff>
\ No newline at end of file
---FILE---
@@ -0,0 +1,20 @@
+﻿<?xml version="1.0" encoding="utf-8"?>
+<xliff xmlns="urn:oasis:names:tc:xliff:document:1.2" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" version="1.2" xsi:schemaLocation="urn:oasis:names:tc:xliff:document:1.2 xliff-core-1.2-transitional.xsd">
+  <file datatype="xml" source-language="en" original="../FrameworkExtensionsMessages.resx" target-language="fr">
+    <body>
+      <trans-unit id="ArgumentXMustDeriveFromClassY">
+        <source>Type '{0}' is not assignable to '{1}'.</source>
+        <target state="new">Type '{0}' is not assignable to '{1}'.</target>
+        <note>
+      - {0} argument name like "applicationType"
+      - {1} fully qualified class name like "Microsoft.UI.Xaml.Application"
+    </note>
+      </trans-unit>
+      <trans-unit id="AsyncUITestMethodWithNoDispatcherQueue">
+        <source>UITestMethodAttribute.DispatcherQueue should not be null. To use UITestMethodAttribute within a WinUI Desktop App, remember to set the static UITestMethodAttribute.DispatcherQueue during the test initialization.</source>
+        <target state="new">UITestMethodAttribute.DispatcherQueue should not be null. To use UITestMethodAttribute within a WinUI Desktop App, remember to set the static UITestMethodAttribute.DispatcherQueue during the test initialization.</target>
+        <note></note>
+      </trans-unit>
+    </body>
+  </file>
+</xliff>
\ No newline at end of file
---FILE---
@@ -0,0 +1,20 @@
+﻿<?xml version="1.0" encoding="utf-8"?>
+<xliff xmlns="urn:oasis:names:tc:xliff:document:1.2" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" version="1.2" xsi:schemaLocation="urn:oasis:names:tc:xliff:document:1.2 xliff-core-1.2-transitional.xsd">
+  <file datatype="xml" source-language="en" original="../FrameworkExtensionsMessages.resx" target-language="it">
+    <body>
+      <trans-unit id="ArgumentXMustDeriveFromClassY">
+        <source>Type '{0}' is not assignable to '{1}'.</source>
+        <target state="new">Type '{0}' is not assignable to '{1}'.</target>
+        <note>
+      - {0} argument name like "applicationType"
+      - {1} fully qualified class name like "Microsoft.UI.Xaml.Application"
+    </note>
+      </trans-unit>
+      <trans-unit id="AsyncUITestMethodWithNoDispatcherQueue">
+        <source>UITestMethodAttribute.DispatcherQueue should not be null. To use UITestMethodAttribute within a WinUI Desktop App, remember to set the static UITestMethodAttribute.DispatcherQueue during the test initialization.</source>
+        <target state="new">UITestMethodAttribute.DispatcherQueue should not be null. To use UITestMethodAttribute within a WinUI Desktop App, remember to set the static UITestMethodAttribute.DispatcherQueue during the test initialization.</target>
+        <note></note>
+      </trans-unit>
+    </body>
+  </file>
+</xliff>
\ No newline at end of file
---FILE---
@@ -0,0 +1,20 @@
+﻿<?xml version="1.0" encoding="utf-8"?>
+<xliff xmlns="urn:oasis:names:tc:xliff:document:1.2" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" version="1.2" xsi:schemaLocation="urn:oasis:names:tc:xliff:document:1.2 xliff-core-1.2-transitional.xsd">
+  <file datatype="xml" source-language="en" original="../FrameworkExtensionsMessages.resx" target-language="ja">
+    <body>
+      <trans-unit id="ArgumentXMustDeriveFromClassY">
+        <source>Type '{0}' is not assignable to '{1}'.</source>
+        <target state="new">Type '{0}' is not assignable to '{1}'.</target>
+        <note>
+      - {0} argument name like "applicationType"
+      - {1} fully qualified class name like "Microsoft.UI.Xaml.Application"
+    </note>
+      </trans-unit>
+      <trans-unit id="AsyncUITestMethodWithNoDispatcherQueue">
+        <source>UITestMethodAttribute.DispatcherQueue should not be null. To use UITestMethodAttribute within a WinUI Desktop App, remember to set the static UITestMethodAttribute.DispatcherQueue during the test initialization.</source>
+        <target state="new">UITestMethodAttribute.DispatcherQueue should not be null. To use UITestMethodAttribute within a WinUI Desktop App, remember to set the static UITestMethodAttribute.DispatcherQueue during the test initialization.</target>
+        <note></note>
+      </trans-unit>
+    </body>
+  </file>
+</xliff>
\ No newline at end of file
---FILE---
@@ -0,0 +1,20 @@
+﻿<?xml version="1.0" encoding="utf-8"?>
+<xliff xmlns="urn:oasis:names:tc:xliff:document:1.2" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" version="1.2" xsi:schemaLocation="urn:oasis:names:tc:xliff:document:1.2 xliff-core-1.2-transitional.xsd">
+  <file datatype="xml" source-language="en" original="../FrameworkExtensionsMessages.resx" target-language="ko">
+    <body>
+      <trans-unit id="ArgumentXMustDeriveFromClassY">
+        <source>Type '{0}' is not assignable to '{1}'.</source>
+        <target state="new">Type '{0}' is not assignable to '{1}'.</target>
+        <note>
+      - {0} argument name like "applicationType"
+      - {1} fully qualified class name like "Microsoft.UI.Xaml.Application"
+    </note>
+      </trans-unit>
+      <trans-unit id="AsyncUITestMethodWithNoDispatcherQueue">
+        <source>UITestMethodAttribute.DispatcherQueue should not be null. To use UITestMethodAttribute within a WinUI Desktop App, remember to set the static UITestMethodAttribute.DispatcherQueue during the test initialization.</source>
+        <target state="new">UITestMethodAttribute.DispatcherQueue should not be null. To use UITestMethodAttribute within a WinUI Desktop App, remember to set the static UITestMethodAttribute.DispatcherQueue during the test initialization.</target>
+        <note></note>
+      </trans-unit>
+    </body>
+  </file>
+</xliff>
\ No newline at end of file
---FILE---
@@ -0,0 +1,20 @@
+﻿<?xml version="1.0" encoding="utf-8"?>
+<xliff xmlns="urn:oasis:names:tc:xliff:document:1.2" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" version="1.2" xsi:schemaLocation="urn:oasis:names:tc:xliff:document:1.2 xliff-core-1.2-transitional.xsd">
+  <file datatype="xml" source-language="en" original="../FrameworkExtensionsMessages.resx" target-language="pl">
+    <body>
+      <trans-unit id="ArgumentXMustDeriveFromClassY">
+        <source>Type '{0}' is not assignable to '{1}'.</source>
+        <target state="new">Type '{0}' is not assignable to '{1}'.</target>
+        <note>
+      - {0} argument name like "applicationType"
+      - {1} fully qualified class name like "Microsoft.UI.Xaml.Application"
+    </note>
+      </trans-unit>
+      <trans-unit id="AsyncUITestMethodWithNoDispatcherQueue">
+        <source>UITestMethodAttribute.DispatcherQueue should not be null. To use UITestMethodAttribute within a WinUI Desktop App, remember to set the static UITestMethodAttribute.DispatcherQueue during the test initialization.</source>
+        <target state="new">UITestMethodAttribute.DispatcherQueue should not be null. To use UITestMethodAttribute within a WinUI Desktop App, remember to set the static UITestMethodAttribute.DispatcherQueue during the test initialization.</target>
+        <note></note>
+      </trans-unit>
+    </body>
+  </file>
+</xliff>
\ No newline at end of file
---FILE---
@@ -0,0 +1,20 @@
+﻿<?xml version="1.0" encoding="utf-8"?>
+<xliff xmlns="urn:oasis:names:tc:xliff:document:1.2" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" version="1.2" xsi:schemaLocation="urn:oasis:names:tc:xliff:document:1.2 xliff-core-1.2-transitional.xsd">
+  <file datatype="xml" source-language="en" original="../FrameworkExtensionsMessages.resx" target-language="pt-BR">
+    <body>
+      <trans-unit id="ArgumentXMustDeriveFromClassY">
+        <source>Type '{0}' is not assignable to '{1}'.</source>
+        <target state="new">Type '{0}' is not assignable to '{1}'.</target>
+        <note>
+      - {0} argument name like "applicationType"
+      - {1} fully qualified class name like "Microsoft.UI.Xaml.Application"
+    </note>
+      </trans-unit>
+      <trans-unit id="AsyncUITestMethodWithNoDispatcherQueue">
+        <source>UITestMethodAttribute.DispatcherQueue should not be null. To use UITestMethodAttribute within a WinUI Desktop App, remember to set the static UITestMethodAttribute.DispatcherQueue during the test initialization.</source>
+        <target state="new">UITestMethodAttribute.DispatcherQueue should not be null. To use UITestMethodAttribute within a WinUI Desktop App, remember to set the static UITestMethodAttribute.DispatcherQueue during the test initialization.</target>
+        <note></note>
+      </trans-unit>
+    </body>
+  </file>
+</xliff>
\ No newline at end of file
---FILE---
@@ -0,0 +1,20 @@
+﻿<?xml version="1.0" encoding="utf-8"?>
+<xliff xmlns="urn:oasis:names:tc:xliff:document:1.2" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" version="1.2" xsi:schemaLocation="urn:oasis:names:tc:xliff:document:1.2 xliff-core-1.2-transitional.xsd">
+  <file datatype="xml" source-language="en" original="../FrameworkExtensionsMessages.resx" target-language="ru">
+    <body>
+      <trans-unit id="ArgumentXMustDeriveFromClassY">
+        <source>Type '{0}' is not assignable to '{1}'.</source>
+        <target state="new">Type '{0}' is not assignable to '{1}'.</target>
+        <note>
+      - {0} argument name like "applicationType"
+      - {1} fully qualified class name like "Microsoft.UI.Xaml.Application"
+    </note>
+      </trans-unit>
+      <trans-unit id="AsyncUITestMethodWithNoDispatcherQueue">
+        <source>UITestMethodAttribute.DispatcherQueue should not be null. To use UITestMethodAttribute within a WinUI Desktop App, remember to set the static UITestMethodAttribute.DispatcherQueue during the test initialization.</source>
+        <target state="new">UITestMethodAttribute.DispatcherQueue should not be null. To use UITestMethodAttribute within a WinUI Desktop App, remember to set the static UITestMethodAttribute.DispatcherQueue during the test initialization.</target>
+        <note></note>
+      </trans-unit>
+    </body>
+  </file>
+</xliff>
\ No newline at end of file
---FILE---
@@ -0,0 +1,20 @@
+﻿<?xml version="1.0" encoding="utf-8"?>
+<xliff xmlns="urn:oasis:names:tc:xliff:document:1.2" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" version="1.2" xsi:schemaLocation="urn:oasis:names:tc:xliff:document:1.2 xliff-core-1.2-transitional.xsd">
+  <file datatype="xml" source-language="en" original="../FrameworkExtensionsMessages.resx" target-language="tr">
+    <body>
+      <trans-unit id="ArgumentXMustDeriveFromClassY">
+        <source>Type '{0}' is not assignable to '{1}'.</source>
+        <target state="new">Type '{0}' is not assignable to '{1}'.</target>
+        <note>
+      - {0} argument name like "applicationType"
+      - {1} fully qualified class name like "Microsoft.UI.Xaml.Application"
+    </note>
+      </trans-unit>
+      <trans-unit id="AsyncUITestMethodWithNoDispatcherQueue">
+        <source>UITestMethodAttribute.DispatcherQueue should not be null. To use UITestMethodAttribute within a WinUI Desktop App, remember to set the static UITestMethodAttribute.DispatcherQueue during the test initialization.</source>
+        <target state="new">UITestMethodAttribute.DispatcherQueue should not be null. To use UITestMethodAttribute within a WinUI Desktop App, remember to set the static UITestMethodAttribute.DispatcherQueue during the test initialization.</target>
+        <note></note>
+      </trans-unit>
+    </body>
+  </file>
+</xliff>
\ No newline at end of file
---FILE---
@@ -0,0 +1,20 @@
+﻿<?xml version="1.0" encoding="utf-8"?>
+<xliff xmlns="urn:oasis:names:tc:xliff:document:1.2" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" version="1.2" xsi:schemaLocation="urn:oasis:names:tc:xliff:document:1.2 xliff-core-1.2-transitional.xsd">
+  <file datatype="xml" source-language="en" original="../FrameworkExtensionsMessages.resx" target-language="zh-Hans">
+    <body>
+      <trans-unit id="ArgumentXMustDeriveFromClassY">
+        <source>Type '{0}' is not assignable to '{1}'.</source>
+        <target state="new">Type '{0}' is not assignable to '{1}'.</target>
+        <note>
+      - {0} argument name like "applicationType"
+      - {1} fully qualified class name like "Microsoft.UI.Xaml.Application"
+    </note>
+      </trans-unit>
+      <trans-unit id="AsyncUITestMethodWithNoDispatcherQueue">
+        <source>UITestMethodAttribute.DispatcherQueue should not be null. To use UITestMethodAttribute within a WinUI Desktop App, remember to set the static UITestMethodAttribute.DispatcherQueue during the test initialization.</source>
+        <target state="new">UITestMethodAttribute.DispatcherQueue should not be null. To use UITestMethodAttribute within a WinUI Desktop App, remember to set the static UITestMethodAttribute.DispatcherQueue during the test initialization.</target>
+        <note></note>
+      </trans-unit>
+    </body>
+  </file>
+</xliff>
\ No newline at end of file
---FILE---
@@ -0,0 +1,20 @@
+﻿<?xml version="1.0" encoding="utf-8"?>
+<xliff xmlns="urn:oasis:names:tc:xliff:document:1.2" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" version="1.2" xsi:schemaLocation="urn:oasis:names:tc:xliff:document:1.2 xliff-core-1.2-transitional.xsd">
+  <file datatype="xml" source-language="en" original="../FrameworkExtensionsMessages.resx" target-language="zh-Hant">
+    <body>
+      <trans-unit id="ArgumentXMustDeriveFromClassY">
+        <source>Type '{0}' is not assignable to '{1}'.</source>
+        <target state="new">Type '{0}' is not assignable to '{1}'.</target>
+        <note>
+      - {0} argument name like "applicationType"
+      - {1} fully qualified class name like "Microsoft.UI.Xaml.Application"
+    </note>
+      </trans-unit>
+      <trans-unit id="AsyncUITestMethodWithNoDispatcherQueue">
+        <source>UITestMethodAttribute.DispatcherQueue should not be null. To use UITestMethodAttribute within a WinUI Desktop App, remember to set the static UITestMethodAttribute.DispatcherQueue during the test initialization.</source>
+        <target state="new">UITestMethodAttribute.DispatcherQueue should not be null. To use UITestMethodAttribute within a WinUI Desktop App, remember to set the static UITestMethodAttribute.DispatcherQueue during the test initialization.</target>
+        <note></note>
+      </trans-unit>
+    </body>
+  </file>
+</xliff>
\ No newline at end of file
---FILE---
@@ -96,6 +96,20 @@
     <InternalsVisibleTo Include="MSTestAdapter.PlatformServices.UnitTests" Key="$(VsPublicKey)" />
   </ItemGroup>
 
+  <ItemGroup>
+    <Compile Update="Resources\FrameworkExtensionsMessages.Designer.cs">
+      <AutoGen>True</AutoGen>
+      <DesignTime>True</DesignTime>
+      <DependentUpon>FrameworkExtensionsMessages.resx</DependentUpon>
+    </Compile>
+    <EmbeddedResource Update="Resources\FrameworkExtensionsMessages.resx">
+      <Generator>ResXFileCodeGenerator</Generator>
+      <LastGenOutput>FrameworkExtensionsMessages.Designer.cs</LastGenOutput>
+      <CustomToolNamespace>Microsoft.VisualStudio.TestTools.UnitTesting</CustomToolNamespace>
+      <SubType>Designer</SubType>
+    </EmbeddedResource>
+  </ItemGroup>
+
   <!-- SDK bottom import -->
   <Import Project="Sdk.targets" Sdk="MSBuild.Sdk.Extras" Condition=" '$(OS)' == 'Windows_NT' " />
   <Import Project="Sdk.targets" Sdk="Microsoft.NET.Sdk" Condition=" '$(OS)' != 'Windows_NT' " />
---FILE---
@@ -39,7 +39,7 @@ private Assert()
 #else
     [Obsolete(FrameworkConstants.ThatPropertyObsoleteMessage)]
 #endif
-    public static Assert That { get; } = Instance;
+    public static Assert That => Instance;
 
     /// <summary>
     /// Replaces null characters ('\0') with "\\0".
---FILE---
@@ -41,7 +41,7 @@ private CollectionAssert()
 #else
     [Obsolete(FrameworkConstants.ThatPropertyObsoleteMessage)]
 #endif
-    public static CollectionAssert That { get; } = Instance;
+    public static CollectionAssert That => Instance;
 
     #endregion
 
@@ -343,8 +343,7 @@ public static void AllItemsAreUnique([NotNull] ICollection? collection, [StringS
             }
             else
             {
-#pragma warning disable CA1864 // Prefer the 'IDictionary.TryAdd(TKey, TValue)' method
-                if (table.ContainsKey(current))
+                if (!table.TryAdd(current, true))
                 {
                     string userMessage = Assert.BuildUserMessage(message, parameters);
                     string finalMessage = string.Format(
@@ -355,11 +354,6 @@ public static void AllItemsAreUnique([NotNull] ICollection? collection, [StringS
 
                     Assert.ThrowAssertFailed("CollectionAssert.AllItemsAreUnique", finalMessage);
                 }
-                else
-                {
-                    table.Add(current, true);
-                }
-#pragma warning restore CA1864 // Prefer the 'IDictionary.TryAdd(TKey, TValue)' method
             }
         }
     }
---FILE---
@@ -41,7 +41,7 @@ private StringAssert()
 #else
     [Obsolete(FrameworkConstants.ThatPropertyObsoleteMessage)]
 #endif
-    public static StringAssert That { get; } = Instance;
+    public static StringAssert That => Instance;
 
     #endregion
 
---FILE---
@@ -150,15 +150,6 @@ internal static string AreSameGivenValues {
             }
         }
         
-        /// <summary>
-        ///   Looks up a localized string similar to Type &apos;{0}&apos; is not assignable to &apos;{1}&apos;..
-        /// </summary>
-        internal static string ArgumentXMustDeriveFromClassY {
-            get {
-                return ResourceManager.GetString("ArgumentXMustDeriveFromClassY", resourceCulture);
-            }
-        }
-        
         /// <summary>
         ///   Looks up a localized string similar to {0} failed. {1}.
         /// </summary>
@@ -168,24 +159,6 @@ internal static string AssertionFailed {
             }
         }
         
-        /// <summary>
-        ///   Looks up a localized string similar to async TestMethod with UITestMethodAttribute are not supported. Either remove async or use TestMethodAttribute..
-        /// </summary>
-        internal static string AsyncUITestMethodNotSupported {
-            get {
-                return ResourceManager.GetString("AsyncUITestMethodNotSupported", resourceCulture);
-            }
-        }
-        
-        /// <summary>
-        ///   Looks up a localized string similar to UITestMethodAttribute.DispatcherQueue should not be null. To use UITestMethodAttribute within a WinUI Desktop App, remember to set the static UITestMethodAttribute.DispatcherQueue during the test initialization..
-        /// </summary>
-        internal static string AsyncUITestMethodWithNoDispatcherQueue {
-            get {
-                return ResourceManager.GetString("AsyncUITestMethodWithNoDispatcherQueue", resourceCulture);
-            }
-        }
-        
         /// <summary>
         ///   Looks up a localized string similar to Both collections are empty. {0}.
         /// </summary>
@@ -258,6 +231,42 @@ internal static string ContainsFail {
             }
         }
         
+        /// <summary>
+        ///   Looks up a localized string similar to Expected collection to contain the specified item. {0}.
+        /// </summary>
+        internal static string ContainsItemFailMsg {
+            get {
+                return ResourceManager.GetString("ContainsItemFailMsg", resourceCulture);
+            }
+        }
+        
+        /// <summary>
+        ///   Looks up a localized string similar to Expected at least one item to match the predicate. {0}.
+        /// </summary>
+        internal static string ContainsPredicateFailMsg {
+            get {
+                return ResourceManager.GetString("ContainsPredicateFailMsg", resourceCulture);
+            }
+        }
+        
+        /// <summary>
+        ///   Looks up a localized string similar to Expected collection to contain exactly one element but found {1} element(s). {0}.
+        /// </summary>
+        internal static string ContainsSingleFailMsg {
+            get {
+                return ResourceManager.GetString("ContainsSingleFailMsg", resourceCulture);
+            }
+        }
+        
+        /// <summary>
+        ///   Looks up a localized string similar to Expected exactly one item to match the predicate but found {1} item(s). {0}.
+        /// </summary>
+        internal static string ContainsSingleMatchFailMsg {
+            get {
+                return ResourceManager.GetString("ContainsSingleMatchFailMsg", resourceCulture);
+            }
+        }
+        
         /// <summary>
         ///   Looks up a localized string similar to {0} ({1}).
         /// </summary>
@@ -276,6 +285,24 @@ internal static string DoesNotContainFail {
             }
         }
         
+        /// <summary>
+        ///   Looks up a localized string similar to Expected collection to not contain the specified item. {0}.
+        /// </summary>
+        internal static string DoesNotContainItemFailMsg {
+            get {
+                return ResourceManager.GetString("DoesNotContainItemFailMsg", resourceCulture);
+            }
+        }
+        
+        /// <summary>
+        ///   Looks up a localized string similar to Expected no items to match the predicate. {0}.
+        /// </summary>
+        internal static string DoesNotContainPredicateFailMsg {
+            get {
+                return ResourceManager.GetString("DoesNotContainPredicateFailMsg", resourceCulture);
+            }
+        }
+        
         /// <summary>
         ///   Looks up a localized string similar to String &apos;{0}&apos; ends with string &apos;{1}&apos;. {2}.
         /// </summary>
@@ -458,60 +485,6 @@ internal static string HasCountFailMsg {
             }
         }
         
-        /// <summary>
-        ///   Looks up a localized string similar to Expected exactly one item to match the predicate. Actual: {1}. {0}.
-        /// </summary>
-        internal static string ContainsSingleMatchFailMsg {
-            get {
-                return ResourceManager.GetString("ContainsSingleMatchFailMsg", resourceCulture);
-            }
-        }
-        
-        /// <summary>
-        ///   Looks up a localized string similar to Expected collection to contain exactly one element. Actual: {1}. {0}.
-        /// </summary>
-        internal static string ContainsSingleFailMsg {
-            get {
-                return ResourceManager.GetString("ContainsSingleFailMsg", resourceCulture);
-            }
-        }
-        
-        /// <summary>
-        ///   Looks up a localized string similar to Expected collection to contain '{1}'. {0}.
-        /// </summary>
-        internal static string ContainsItemFailMsg {
-            get {
-                return ResourceManager.GetString("ContainsItemFailMsg", resourceCulture);
-            }
-        }
-        
-        /// <summary>
-        ///   Looks up a localized string similar to Expected at least one item to match the predicate. {0}.
-        /// </summary>
-        internal static string ContainsPredicateFailMsg {
-            get {
-                return ResourceManager.GetString("ContainsPredicateFailMsg", resourceCulture);
-            }
-        }
-        
-        /// <summary>
-        ///   Looks up a localized string similar to Expected collection to not contain '{1}'. {0}.
-        /// </summary>
-        internal static string DoesNotContainItemFailMsg {
-            get {
-                return ResourceManager.GetString("DoesNotContainItemFailMsg", resourceCulture);
-            }
-        }
-        
-        /// <summary>
-        ///   Looks up a localized string similar to Expected no items to match the predicate. {0}.
-        /// </summary>
-        internal static string DoesNotContainPredicateFailMsg {
-            get {
-                return ResourceManager.GetString("DoesNotContainPredicateFailMsg", resourceCulture);
-            }
-        }
-        
         /// <summary>
         ///   Looks up a localized string similar to Invalid GitHub ticket URL.
         /// </summary>
---FILE---
@@ -256,12 +256,6 @@ Actual: {2}</value>
   <data name="DataDrivenResultDisplayName" xml:space="preserve">
     <value>{0} ({1})</value>
   </data>
-  <data name="AsyncUITestMethodNotSupported" xml:space="preserve">
-    <value>async TestMethod with UITestMethodAttribute are not supported. Either remove async or use TestMethodAttribute.</value>
-  </data>
-  <data name="AsyncUITestMethodWithNoDispatcherQueue" xml:space="preserve">
-    <value>UITestMethodAttribute.DispatcherQueue should not be null. To use UITestMethodAttribute within a WinUI Desktop App, remember to set the static UITestMethodAttribute.DispatcherQueue during the test initialization.</value>
-  </data>
   <data name="DynamicDataIEnumerableNull" xml:space="preserve">
     <value>Property or method {0} on {1} return type is not assignable to 'IEnumerable'.</value>
   </data>
@@ -274,13 +268,6 @@ Actual: {2}</value>
   <data name="DynamicDataIEnumerableEmpty" xml:space="preserve">
     <value>Property or method {0} on {1} returns empty IEnumerable&lt;object[]&gt;.</value>
   </data>
-  <data name="ArgumentXMustDeriveFromClassY" xml:space="preserve">
-    <value>Type '{0}' is not assignable to '{1}'.</value>
-    <comment>
-      - {0} argument name like "applicationType"
-      - {1} fully qualified class name like "Microsoft.UI.Xaml.Application"
-    </comment>
-  </data>
   <data name="DynamicDataInvalidMethodLayout" xml:space="preserve">
     <value>Dynamic data method '{0}' should be static, parameterless and non-generic.</value>
   </data>
---FILE---
@@ -312,11 +312,6 @@ Skutečnost: {2}</target>
         <target state="translated">{0} ({1})</target>
         <note></note>
       </trans-unit>
-      <trans-unit id="AsyncUITestMethodNotSupported">
-        <source>async TestMethod with UITestMethodAttribute are not supported. Either remove async or use TestMethodAttribute.</source>
-        <target state="translated">async TestMethod s atributem UITestMethodAttribute se nepodporují. Buď odeberte async, nebo použijte TestMethodAttribute.</target>
-        <note></note>
-      </trans-unit>
       <trans-unit id="DynamicDataIEnumerableNull">
         <source>Property or method {0} on {1} return type is not assignable to 'IEnumerable'.</source>
         <target state="translated">Vlastnost nebo metoda {0} na návratovém typu {1} se nedá přiřadit k „IEnumerable“.</target>
@@ -337,19 +332,6 @@ Skutečnost: {2}</target>
         <target state="translated">Vlastnost nebo metoda {0} ve třídě {1} vrací prázdné IEnumerable&lt;object[]&gt;.</target>
         <note></note>
       </trans-unit>
-      <trans-unit id="AsyncUITestMethodWithNoDispatcherQueue">
-        <source>UITestMethodAttribute.DispatcherQueue should not be null. To use UITestMethodAttribute within a WinUI Desktop App, remember to set the static UITestMethodAttribute.DispatcherQueue during the test initialization.</source>
-        <target state="translated">UITestMethodAttribute.DispatcherQueue nesmí mít hodnotu null. Pokud chcete použít UITestMethodAttribute v desktopové aplikaci WinUI, nezapomeňte během inicializace testu nastavit statický UITestMethodAttribute.DispatcherQueue.</target>
-        <note></note>
-      </trans-unit>
-      <trans-unit id="ArgumentXMustDeriveFromClassY">
-        <source>Type '{0}' is not assignable to '{1}'.</source>
-        <target state="translated">Typ „{0}“ nelze přiřadit k „{1}“.</target>
-        <note>
-      - {0} argument name like "applicationType"
-      - {1} fully qualified class name like "Microsoft.UI.Xaml.Application"
-    </note>
-      </trans-unit>
       <trans-unit id="IsGreaterThanFailMsg">
         <source>Actual value &lt;{2}&gt; is not greater than expected value &lt;{1}&gt;. {0}</source>
         <target state="translated">Skutečná hodnota &lt;{2}&gt; není větší než očekávaná hodnota &lt;{1}&gt;. {0}</target>
---FILE---
@@ -312,11 +312,6 @@ Tatsächlich: {2}</target>
         <target state="translated">{0} ({1})</target>
         <note></note>
       </trans-unit>
-      <trans-unit id="AsyncUITestMethodNotSupported">
-        <source>async TestMethod with UITestMethodAttribute are not supported. Either remove async or use TestMethodAttribute.</source>
-        <target state="translated">"async TestMethod" wird mit UITestMethodAttribute nicht unterstützt. Entfernen Sie "async", oder verwenden Sie TestMethodAttribute.</target>
-        <note></note>
-      </trans-unit>
       <trans-unit id="DynamicDataIEnumerableNull">
         <source>Property or method {0} on {1} return type is not assignable to 'IEnumerable'.</source>
         <target state="translated">Eigenschaft oder Methode {0} für {1} Rückgabetyp kann „IEnumerable“ nicht zugewiesen werden.</target>
@@ -337,19 +332,6 @@ Tatsächlich: {2}</target>
         <target state="translated">Eigenschaft oder Methode "{0}" in "{1}" gibt leeres IEnumerable&lt;object[]&gt; zurück.</target>
         <note></note>
       </trans-unit>
-      <trans-unit id="AsyncUITestMethodWithNoDispatcherQueue">
-        <source>UITestMethodAttribute.DispatcherQueue should not be null. To use UITestMethodAttribute within a WinUI Desktop App, remember to set the static UITestMethodAttribute.DispatcherQueue during the test initialization.</source>
-        <target state="translated">UITestMethodAttribute.DispatcherQueue darf nicht NULL sein. Um UITestMethodAttribute in einer WinUI-Desktop-App zu verwenden, denken Sie daran, die statische UITestMethodAttribute.DispatcherQueue während der Testinitialisierung festzulegen.</target>
-        <note></note>
-      </trans-unit>
-      <trans-unit id="ArgumentXMustDeriveFromClassY">
-        <source>Type '{0}' is not assignable to '{1}'.</source>
-        <target state="translated">Der Typ "{0}" kann nicht "{1}" zugewiesen werden.</target>
-        <note>
-      - {0} argument name like "applicationType"
-      - {1} fully qualified class name like "Microsoft.UI.Xaml.Application"
-    </note>
-      </trans-unit>
       <trans-unit id="IsGreaterThanFailMsg">
         <source>Actual value &lt;{2}&gt; is not greater than expected value &lt;{1}&gt;. {0}</source>
         <target state="translated">Der tatsächliche Wert &lt;{2}&gt; ist nicht größer als der erwartete Wert &lt;{1}&gt;. {0}</target>
---FILE---
@@ -312,11 +312,6 @@ Real: {2}</target>
         <target state="translated">{0} ({1})</target>
         <note></note>
       </trans-unit>
-      <trans-unit id="AsyncUITestMethodNotSupported">
-        <source>async TestMethod with UITestMethodAttribute are not supported. Either remove async or use TestMethodAttribute.</source>
-        <target state="translated">async TestMethod con UITestMethodAttribute no son compatibles. Quite async o use TestMethodAttribute.</target>
-        <note></note>
-      </trans-unit>
       <trans-unit id="DynamicDataIEnumerableNull">
         <source>Property or method {0} on {1} return type is not assignable to 'IEnumerable'.</source>
         <target state="translated">La propiedad o el método {0} en el tipo de retorno {1} no se puede asignar a "IEnumerable".</target>
@@ -337,19 +332,6 @@ Real: {2}</target>
         <target state="translated">La propiedad o el método {0} en {1} devuelve un elemento IEnumerable&lt;object[]&gt; vacío.</target>
         <note></note>
       </trans-unit>
-      <trans-unit id="AsyncUITestMethodWithNoDispatcherQueue">
-        <source>UITestMethodAttribute.DispatcherQueue should not be null. To use UITestMethodAttribute within a WinUI Desktop App, remember to set the static UITestMethodAttribute.DispatcherQueue during the test initialization.</source>
-        <target state="translated">UITestMethodAttribute.DispatcherQueue no debe ser null. Para usar UITestMethodAttribute en una aplicación de escritorio WinUI, recuerde establecer el UITestMethodAttribute.DispatcherQueue estático durante la inicialización de la prueba.</target>
-        <note></note>
-      </trans-unit>
-      <trans-unit id="ArgumentXMustDeriveFromClassY">
-        <source>Type '{0}' is not assignable to '{1}'.</source>
-        <target state="translated">Tipo "{0}" no se puede asignar a "{1}".</target>
-        <note>
-      - {0} argument name like "applicationType"
-      - {1} fully qualified class name like "Microsoft.UI.Xaml.Application"
-    </note>
-      </trans-unit>
       <trans-unit id="IsGreaterThanFailMsg">
         <source>Actual value &lt;{2}&gt; is not greater than expected value &lt;{1}&gt;. {0}</source>
         <target state="translated">El valor real &lt;{2}&gt; no es mayor que el valor esperado &lt;{1}&gt;. {0}</target>
---FILE---
@@ -312,11 +312,6 @@ Réel : {2}</target>
         <target state="translated">{0} ({1})</target>
         <note></note>
       </trans-unit>
-      <trans-unit id="AsyncUITestMethodNotSupported">
-        <source>async TestMethod with UITestMethodAttribute are not supported. Either remove async or use TestMethodAttribute.</source>
-        <target state="translated">async TestMethod avec UITestMethodAttribute ne sont pas pris en charge. Supprimez async ou utilisez TestMethodAttribute.</target>
-        <note></note>
-      </trans-unit>
       <trans-unit id="DynamicDataIEnumerableNull">
         <source>Property or method {0} on {1} return type is not assignable to 'IEnumerable'.</source>
         <target state="translated">La propriété ou la méthode {0} sur le type de retour {1} ne peut pas être attribuée à « IEnumerable ».</target>
@@ -337,19 +332,6 @@ Réel : {2}</target>
         <target state="translated">La propriété ou la méthode {0} sur {1} retourne un IEnumerable&lt;object[]&gt; vide.</target>
         <note></note>
       </trans-unit>
-      <trans-unit id="AsyncUITestMethodWithNoDispatcherQueue">
-        <source>UITestMethodAttribute.DispatcherQueue should not be null. To use UITestMethodAttribute within a WinUI Desktop App, remember to set the static UITestMethodAttribute.DispatcherQueue during the test initialization.</source>
-        <target state="translated">UITestMethodAttribute.DispatcherQueue ne doit pas avoir la valeur nul. Pour utiliser UITestMethodAttribute dans une application de bureau WinUI, n’oubliez pas de définir l’UITestMethodAttribute.DispatcherQueue statique pendant l’initialisation du test.</target>
-        <note></note>
-      </trans-unit>
-      <trans-unit id="ArgumentXMustDeriveFromClassY">
-        <source>Type '{0}' is not assignable to '{1}'.</source>
-        <target state="translated">Impossible d'assigner le type '{0}' à '{1}'.</target>
-        <note>
-      - {0} argument name like "applicationType"
-      - {1} fully qualified class name like "Microsoft.UI.Xaml.Application"
-    </note>
-      </trans-unit>
       <trans-unit id="IsGreaterThanFailMsg">
         <source>Actual value &lt;{2}&gt; is not greater than expected value &lt;{1}&gt;. {0}</source>
         <target state="translated">La valeur réelle &lt;{2}&gt; n’est pas supérieure à la valeur attendue &lt;{1}&gt;. {0}</target>
---FILE---
@@ -312,11 +312,6 @@ Effettivo: {2}</target>
         <target state="translated">{0} ({1})</target>
         <note></note>
       </trans-unit>
-      <trans-unit id="AsyncUITestMethodNotSupported">
-        <source>async TestMethod with UITestMethodAttribute are not supported. Either remove async or use TestMethodAttribute.</source>
-        <target state="translated">L'elemento async TestMethod con UITestMethodAttribute non è supportato. Rimuovere async o usare TestMethodAttribute.</target>
-        <note></note>
-      </trans-unit>
       <trans-unit id="DynamicDataIEnumerableNull">
         <source>Property or method {0} on {1} return type is not assignable to 'IEnumerable'.</source>
         <target state="translated">La proprietà o il metodo {0} su {1} tipo restituito non è assegnabile a 'IEnumerable'.</target>
@@ -337,19 +332,6 @@ Effettivo: {2}</target>
         <target state="translated">La proprietà o il metodo {0} nella classe {1} restituisce un elemento IEnumerable&lt;object[]&gt; vuoto.</target>
         <note></note>
       </trans-unit>
-      <trans-unit id="AsyncUITestMethodWithNoDispatcherQueue">
-        <source>UITestMethodAttribute.DispatcherQueue should not be null. To use UITestMethodAttribute within a WinUI Desktop App, remember to set the static UITestMethodAttribute.DispatcherQueue during the test initialization.</source>
-        <target state="translated">UITestMethodAttribute.DispatcherQueue non deve essere Null. Per usare UITestMethodAttribute all'interno di un'app desktop WinUI, ricordarsi di impostare il parametro statico uiTestMethodAttribute.DispatcherQueue durante l'inizializzazione del test.</target>
-        <note></note>
-      </trans-unit>
-      <trans-unit id="ArgumentXMustDeriveFromClassY">
-        <source>Type '{0}' is not assignable to '{1}'.</source>
-        <target state="translated">Il tipo '{0}' non è assegnabile a '{1}'.</target>
-        <note>
-      - {0} argument name like "applicationType"
-      - {1} fully qualified class name like "Microsoft.UI.Xaml.Application"
-    </note>
-      </trans-unit>
       <trans-unit id="IsGreaterThanFailMsg">
         <source>Actual value &lt;{2}&gt; is not greater than expected value &lt;{1}&gt;. {0}</source>
         <target state="translated">Il valore effettivo &lt;{2}&gt; non è maggiore del valore previsto &lt;{1}&gt;. {0}</target>
---FILE---
@@ -312,11 +312,6 @@ Actual: {2}</source>
         <target state="translated">{0} ({1})</target>
         <note></note>
       </trans-unit>
-      <trans-unit id="AsyncUITestMethodNotSupported">
-        <source>async TestMethod with UITestMethodAttribute are not supported. Either remove async or use TestMethodAttribute.</source>
-        <target state="translated">UITestMethodAttribute が指定された非同期の TestMethod はサポートされていません。非同期を削除するか、TestMethodAttribute を使用してください。</target>
-        <note></note>
-      </trans-unit>
       <trans-unit id="DynamicDataIEnumerableNull">
         <source>Property or method {0} on {1} return type is not assignable to 'IEnumerable'.</source>
         <target state="translated">{1} 戻り値の型のプロパティまたはメソッド {0} は、'IEnumerable' に割り当てできません。</target>
@@ -337,19 +332,6 @@ Actual: {2}</source>
         <target state="translated">{1} 上のプロパティまたはメソッド {0} は空の IEnumerable&lt;object[]&gt; を返します。</target>
         <note></note>
       </trans-unit>
-      <trans-unit id="AsyncUITestMethodWithNoDispatcherQueue">
-        <source>UITestMethodAttribute.DispatcherQueue should not be null. To use UITestMethodAttribute within a WinUI Desktop App, remember to set the static UITestMethodAttribute.DispatcherQueue during the test initialization.</source>
-        <target state="translated">UITestMethodAttribute.DispatcherQueue を null にすることはできません。WinUI デスクトップ アプリ内で UITestMethodAttribute を使用するには、テストの初期化中に静的な UITestMethodAttribute.DispatcherQueue を設定してください。</target>
-        <note></note>
-      </trans-unit>
-      <trans-unit id="ArgumentXMustDeriveFromClassY">
-        <source>Type '{0}' is not assignable to '{1}'.</source>
-        <target state="translated">型 '{0}' を '{1}' に割り当てることはできません。</target>
-        <note>
-      - {0} argument name like "applicationType"
-      - {1} fully qualified class name like "Microsoft.UI.Xaml.Application"
-    </note>
-      </trans-unit>
       <trans-unit id="IsGreaterThanFailMsg">
         <source>Actual value &lt;{2}&gt; is not greater than expected value &lt;{1}&gt;. {0}</source>
         <target state="translated">実際の値 &lt;{2}&gt; は、予期された値 &lt;{1}&gt; より大きくありません。{0}</target>
---FILE---
@@ -312,11 +312,6 @@ Actual: {2}</source>
         <target state="translated">{0}({1})</target>
         <note></note>
       </trans-unit>
-      <trans-unit id="AsyncUITestMethodNotSupported">
-        <source>async TestMethod with UITestMethodAttribute are not supported. Either remove async or use TestMethodAttribute.</source>
-        <target state="translated">async TestMethod with UITestMethodAttribute는 지원되지 않습니다. async를 제거하거나 TestMethodAttribute를 사용하세요.</target>
-        <note></note>
-      </trans-unit>
       <trans-unit id="DynamicDataIEnumerableNull">
         <source>Property or method {0} on {1} return type is not assignable to 'IEnumerable'.</source>
         <target state="translated">{1} 반환 형식의 속성 또는 메서드 {0}은(는) 'IEnumerable'에 할당할 수 없습니다.</target>
@@ -337,19 +332,6 @@ Actual: {2}</source>
         <target state="translated">{1}의 속성 또는 메서드 {0}이(가) 빈 IEnumerable&lt;object[]&gt;를 반환합니다.</target>
         <note></note>
       </trans-unit>
-      <trans-unit id="AsyncUITestMethodWithNoDispatcherQueue">
-        <source>UITestMethodAttribute.DispatcherQueue should not be null. To use UITestMethodAttribute within a WinUI Desktop App, remember to set the static UITestMethodAttribute.DispatcherQueue during the test initialization.</source>
-        <target state="translated">UITestMethodAttribute.DispatcherQueue는 null이 아니어야 합니다. WinUI 데스크톱 앱 내에서 UITestMethodAttribute를 사용하려면 테스트 초기화 중에 정적 UITestMethodAttribute.DispatcherQueue를 설정해야 합니다.</target>
-        <note></note>
-      </trans-unit>
-      <trans-unit id="ArgumentXMustDeriveFromClassY">
-        <source>Type '{0}' is not assignable to '{1}'.</source>
-        <target state="translated">'{0}' 형식은 '{1}'에 할당할 수 없습니다.</target>
-        <note>
-      - {0} argument name like "applicationType"
-      - {1} fully qualified class name like "Microsoft.UI.Xaml.Application"
-    </note>
-      </trans-unit>
       <trans-unit id="IsGreaterThanFailMsg">
         <source>Actual value &lt;{2}&gt; is not greater than expected value &lt;{1}&gt;. {0}</source>
         <target state="translated">실제 값 &lt;{2}&gt;은(는)는 예상 값 &lt;{1}&gt;보다 크지 않습니다. {0}</target>
---FILE---
@@ -312,11 +312,6 @@ Rzeczywiste: {2}</target>
         <target state="translated">{0} ({1})</target>
         <note></note>
       </trans-unit>
-      <trans-unit id="AsyncUITestMethodNotSupported">
-        <source>async TestMethod with UITestMethodAttribute are not supported. Either remove async or use TestMethodAttribute.</source>
-        <target state="translated">asynchroniczna metoda TestMethod z elementem UITestMethodAttribute nie są obsługiwane. Usuń element asynchroniczny lub użyj elementu TestMethodAttribute.</target>
-        <note></note>
-      </trans-unit>
       <trans-unit id="DynamicDataIEnumerableNull">
         <source>Property or method {0} on {1} return type is not assignable to 'IEnumerable'.</source>
         <target state="translated">Właściwości lub metody {0} dla zwracanego typu {1} nie można przypisać do elementu „IEnumerable”.</target>
@@ -337,19 +332,6 @@ Rzeczywiste: {2}</target>
         <target state="translated">Właściwość lub metoda {0} w elemencie {1} zwraca pusty interfejs IEnumerable&lt;object[]&gt;.</target>
         <note></note>
       </trans-unit>
-      <trans-unit id="AsyncUITestMethodWithNoDispatcherQueue">
-        <source>UITestMethodAttribute.DispatcherQueue should not be null. To use UITestMethodAttribute within a WinUI Desktop App, remember to set the static UITestMethodAttribute.DispatcherQueue during the test initialization.</source>
-        <target state="translated">Element UITestMethodAttribute.DispatcherQueue nie powinien mieć wartości null. Aby użyć atrybutu UITestMethodAttribute w aplikacji klasycznej WinUI, pamiętaj o ustawieniu statycznego atrybutu UITestMethodAttribute.DispatcherQueue podczas inicjowania testu.</target>
-        <note></note>
-      </trans-unit>
-      <trans-unit id="ArgumentXMustDeriveFromClassY">
-        <source>Type '{0}' is not assignable to '{1}'.</source>
-        <target state="translated">Typu „{0}” nie można przypisać do typu „{1}”.</target>
-        <note>
-      - {0} argument name like "applicationType"
-      - {1} fully qualified class name like "Microsoft.UI.Xaml.Application"
-    </note>
-      </trans-unit>
       <trans-unit id="IsGreaterThanFailMsg">
         <source>Actual value &lt;{2}&gt; is not greater than expected value &lt;{1}&gt;. {0}</source>
         <target state="translated">Wartość rzeczywista &lt;{2}&gt; nie jest większa niż oczekiwana wartość &lt;{1}&gt;. {0}</target>
---FILE---
@@ -312,11 +312,6 @@ Real: {2}</target>
         <target state="translated">{0} ({1})</target>
         <note></note>
       </trans-unit>
-      <trans-unit id="AsyncUITestMethodNotSupported">
-        <source>async TestMethod with UITestMethodAttribute are not supported. Either remove async or use TestMethodAttribute.</source>
-        <target state="translated">TestMethod assíncrono com UITestMethodAttribute não têm suporte. Remova o assíncrono ou use o TestMethodAttribute.</target>
-        <note></note>
-      </trans-unit>
       <trans-unit id="DynamicDataIEnumerableNull">
         <source>Property or method {0} on {1} return type is not assignable to 'IEnumerable'.</source>
         <target state="translated">A propriedade ou o método {0} no tipo de retorno {1} não podem ser atribuídos a "IEnumerable".</target>
@@ -337,19 +332,6 @@ Real: {2}</target>
         <target state="translated">A propriedade ou o método {0} em {1} retorna um IEnumerable&lt;object[]&gt; vazio.</target>
         <note></note>
       </trans-unit>
-      <trans-unit id="AsyncUITestMethodWithNoDispatcherQueue">
-        <source>UITestMethodAttribute.DispatcherQueue should not be null. To use UITestMethodAttribute within a WinUI Desktop App, remember to set the static UITestMethodAttribute.DispatcherQueue during the test initialization.</source>
-        <target state="translated">UITestMethodAttribute.DispatcherQueue não deve ser nulo. Para usar UITestMethodAttribute em um aplicativo WinUI Desktop, lembre-se de definir o UITestMethodAttribute.DispatcherQueue estático durante a inicialização do teste.</target>
-        <note></note>
-      </trans-unit>
-      <trans-unit id="ArgumentXMustDeriveFromClassY">
-        <source>Type '{0}' is not assignable to '{1}'.</source>
-        <target state="translated">Tipo '{0}' não é atribuível a '{1}'.</target>
-        <note>
-      - {0} argument name like "applicationType"
-      - {1} fully qualified class name like "Microsoft.UI.Xaml.Application"
-    </note>
-      </trans-unit>
       <trans-unit id="IsGreaterThanFailMsg">
         <source>Actual value &lt;{2}&gt; is not greater than expected value &lt;{1}&gt;. {0}</source>
         <target state="translated">O valor &lt;{2}&gt; real não é maior que o valor esperado &lt;{1}&gt;. {0}</target>
---FILE---
@@ -312,11 +312,6 @@ Actual: {2}</source>
         <target state="translated">{0} ({1})</target>
         <note></note>
       </trans-unit>
-      <trans-unit id="AsyncUITestMethodNotSupported">
-        <source>async TestMethod with UITestMethodAttribute are not supported. Either remove async or use TestMethodAttribute.</source>
-        <target state="translated">Асинхронный метод TestMethod с UITestMethodAttribute не поддерживается. Удалите префикс async или используйте TestMethodAttribute.</target>
-        <note></note>
-      </trans-unit>
       <trans-unit id="DynamicDataIEnumerableNull">
         <source>Property or method {0} on {1} return type is not assignable to 'IEnumerable'.</source>
         <target state="translated">Свойство или метод {0} в {1} тип возвращаемого значения не может быть назначен "IEnumerable".</target>
@@ -337,19 +332,6 @@ Actual: {2}</source>
         <target state="translated">Свойство или метод {0} класса {1} возвращает пустой IEnumerable&lt;object[]&gt;.</target>
         <note></note>
       </trans-unit>
-      <trans-unit id="AsyncUITestMethodWithNoDispatcherQueue">
-        <source>UITestMethodAttribute.DispatcherQueue should not be null. To use UITestMethodAttribute within a WinUI Desktop App, remember to set the static UITestMethodAttribute.DispatcherQueue during the test initialization.</source>
-        <target state="translated">Параметр UITestMethodAttribute.DispatcherQueue не должен иметь значение NULL. Чтобы использовать параметр UITestMethodAttribute в классических приложениях WinUI, не забудьте задать статический параметр UITestMethodAttribute.DispatcherQueue во время инициализации теста.</target>
-        <note></note>
-      </trans-unit>
-      <trans-unit id="ArgumentXMustDeriveFromClassY">
-        <source>Type '{0}' is not assignable to '{1}'.</source>
-        <target state="translated">Тип "{0}" не может быть назначен "{1}".</target>
-        <note>
-      - {0} argument name like "applicationType"
-      - {1} fully qualified class name like "Microsoft.UI.Xaml.Application"
-    </note>
-      </trans-unit>
       <trans-unit id="IsGreaterThanFailMsg">
         <source>Actual value &lt;{2}&gt; is not greater than expected value &lt;{1}&gt;. {0}</source>
         <target state="translated">Действительное значение &lt;{2}&gt; не больше ожидаемого значения &lt;{1}&gt;. {0}</target>
---FILE---
@@ -312,11 +312,6 @@ Gerçekte olan: {2}</target>
         <target state="translated">{0} ({1})</target>
         <note></note>
       </trans-unit>
-      <trans-unit id="AsyncUITestMethodNotSupported">
-        <source>async TestMethod with UITestMethodAttribute are not supported. Either remove async or use TestMethodAttribute.</source>
-        <target state="translated">UITestMethodAttribute özniteliğine sahip async TestMethod metodu desteklenmiyor. async ifadesini kaldırın ya da TestMethodAttribute özniteliğini kullanın.</target>
-        <note></note>
-      </trans-unit>
       <trans-unit id="DynamicDataIEnumerableNull">
         <source>Property or method {0} on {1} return type is not assignable to 'IEnumerable'.</source>
         <target state="translated">{1} dönüş türündeki {0} özelliği veya yöntemi 'IEnumerable' öğesine atanamaz.</target>
@@ -337,19 +332,6 @@ Gerçekte olan: {2}</target>
         <target state="translated">{1} üzerindeki {0} özelliği veya metodu boş IEnumerable&lt;object[]&gt; döndürür.</target>
         <note></note>
       </trans-unit>
-      <trans-unit id="AsyncUITestMethodWithNoDispatcherQueue">
-        <source>UITestMethodAttribute.DispatcherQueue should not be null. To use UITestMethodAttribute within a WinUI Desktop App, remember to set the static UITestMethodAttribute.DispatcherQueue during the test initialization.</source>
-        <target state="translated">UITestMethodAttribute.DispatcherQueue boş olmamalıdır. UITestMethodAttribute'ı bir WinUI Masaüstü Uygulamasında kullanmak için, test başlatma sırasında statik UITestMethodAttribute.DispatcherQueue'yu ayarlamayı unutmayın.</target>
-        <note></note>
-      </trans-unit>
-      <trans-unit id="ArgumentXMustDeriveFromClassY">
-        <source>Type '{0}' is not assignable to '{1}'.</source>
-        <target state="translated">'{0}' tipi '{1}'ye atanamaz.</target>
-        <note>
-      - {0} argument name like "applicationType"
-      - {1} fully qualified class name like "Microsoft.UI.Xaml.Application"
-    </note>
-      </trans-unit>
       <trans-unit id="IsGreaterThanFailMsg">
         <source>Actual value &lt;{2}&gt; is not greater than expected value &lt;{1}&gt;. {0}</source>
         <target state="translated">Geçerli &lt;{2}&gt; değeri, beklenen &lt;{1}&gt; değerinden daha büyük değil. {0}</target>
---FILE---
@@ -312,11 +312,6 @@ Actual: {2}</source>
         <target state="translated">{0} ({1})</target>
         <note></note>
       </trans-unit>
-      <trans-unit id="AsyncUITestMethodNotSupported">
-        <source>async TestMethod with UITestMethodAttribute are not supported. Either remove async or use TestMethodAttribute.</source>
-        <target state="translated">不支持具有 UITestMethodAttribute 的异步 TestMethod。请删除异步或使用 TestMethodAttribute。</target>
-        <note></note>
-      </trans-unit>
       <trans-unit id="DynamicDataIEnumerableNull">
         <source>Property or method {0} on {1} return type is not assignable to 'IEnumerable'.</source>
         <target state="translated">{1} 返回类型上的属性或方法 {0} 不能分配给 "IEnumerable"。</target>
@@ -337,19 +332,6 @@ Actual: {2}</source>
         <target state="translated">{1} 上的属性或方法 {0} 返回空 IEnumerable&lt;object[]&gt;。</target>
         <note></note>
       </trans-unit>
-      <trans-unit id="AsyncUITestMethodWithNoDispatcherQueue">
-        <source>UITestMethodAttribute.DispatcherQueue should not be null. To use UITestMethodAttribute within a WinUI Desktop App, remember to set the static UITestMethodAttribute.DispatcherQueue during the test initialization.</source>
-        <target state="translated">UITestMethodAttribute.DispatcherQueue 不应为 null。若要在 WinUI 桌面应用中使用 UITestMethodAttribute，请在测试初始化期间设置静态 UITestMethodAttribute.DispatcherQueue。</target>
-        <note></note>
-      </trans-unit>
-      <trans-unit id="ArgumentXMustDeriveFromClassY">
-        <source>Type '{0}' is not assignable to '{1}'.</source>
-        <target state="translated">类型“{0}”不能分配给“{1}”。</target>
-        <note>
-      - {0} argument name like "applicationType"
-      - {1} fully qualified class name like "Microsoft.UI.Xaml.Application"
-    </note>
-      </trans-unit>
       <trans-unit id="IsGreaterThanFailMsg">
         <source>Actual value &lt;{2}&gt; is not greater than expected value &lt;{1}&gt;. {0}</source>
         <target state="translated">实际值 &lt;{2}&gt; 不大于预期值 &lt;{1}&gt;。{0}</target>
---FILE---
@@ -312,11 +312,6 @@ Actual: {2}</source>
         <target state="translated">{0} ({1})</target>
         <note></note>
       </trans-unit>
-      <trans-unit id="AsyncUITestMethodNotSupported">
-        <source>async TestMethod with UITestMethodAttribute are not supported. Either remove async or use TestMethodAttribute.</source>
-        <target state="translated">不支援有 UITestMethodAttribute 的 async TestMethod。請移除 async 或使用 TestMethodAttribute。</target>
-        <note></note>
-      </trans-unit>
       <trans-unit id="DynamicDataIEnumerableNull">
         <source>Property or method {0} on {1} return type is not assignable to 'IEnumerable'.</source>
         <target state="translated">{1} 傳回類型上的屬性或方法 {0} 無法指派給 'IEnumerable'。</target>
@@ -337,19 +332,6 @@ Actual: {2}</source>
         <target state="translated">{1} 上的屬性或方法 {0} 傳回空的 IEnumerable&lt;object[]&gt;。</target>
         <note></note>
       </trans-unit>
-      <trans-unit id="AsyncUITestMethodWithNoDispatcherQueue">
-        <source>UITestMethodAttribute.DispatcherQueue should not be null. To use UITestMethodAttribute within a WinUI Desktop App, remember to set the static UITestMethodAttribute.DispatcherQueue during the test initialization.</source>
-        <target state="translated">UITestMethodAttribute.DispatcherQueue 不應為 Null。若要在 WinUI 傳統型應用程式內使用 UITestMethodAttribute，請記得在測試初始化期間設定靜態 UITestMethodAttribute.DispatcherQueue。</target>
-        <note></note>
-      </trans-unit>
-      <trans-unit id="ArgumentXMustDeriveFromClassY">
-        <source>Type '{0}' is not assignable to '{1}'.</source>
-        <target state="translated">無法將類型 '{0}' {0} 指派給 '{1}。</target>
-        <note>
-      - {0} argument name like "applicationType"
-      - {1} fully qualified class name like "Microsoft.UI.Xaml.Application"
-    </note>
-      </trans-unit>
       <trans-unit id="IsGreaterThanFailMsg">
         <source>Actual value &lt;{2}&gt; is not greater than expected value &lt;{1}&gt;. {0}</source>
         <target state="translated">實際值 &lt;{2}&gt; 不大於預期值 &lt;{1}&gt;。{0}</target>
---FILE---
@@ -45,6 +45,8 @@ Output directory of the diagnostic logging.
         The available values are 'Trace', 'Debug', 'Information', 'Warning', 'Error', and 'Critical'.
     --exit-on-process-exit
         Exit the test process if dependent process exits. PID must be provided.
+    --filter-uid
+        Provides a list of test node UIDs to filter by.
     --help
         Show the command line help.
     --ignore-exit-code
---FILE---
@@ -40,6 +40,60 @@ public async Task Exec_WhenOnlyAssetNameIsSpecified_AllTestsAreRun(string tfm)
         testHostResult.AssertOutputMatchesRegex($"Passed! - .*\\.(dll|exe) \\(net.+\\|.+\\)");
     }
 
+    [DynamicData(nameof(TargetFrameworks.AllForDynamicData), typeof(TargetFrameworks))]
+    [TestMethod]
+    public async Task Exec_WhenUsingUidFilterForRun(string tfm)
+    {
+        var testHost = TestInfrastructure.TestHost.LocateFrom(AssetFixture.TargetAssetPath, AssetName, tfm);
+
+        TestHostResult testHostResult = await testHost.ExecuteAsync("--filter-uid NonExistingUid");
+        testHostResult.AssertExitCodeIs(ExitCodes.ZeroTests);
+
+        testHostResult = await testHost.ExecuteAsync("--filter-uid 0");
+        testHostResult.AssertExitCodeIs(ExitCodes.Success);
+        testHostResult.AssertOutputContainsSummary(failed: 0, passed: 1, skipped: 0);
+
+        testHostResult = await testHost.ExecuteAsync("--filter-uid 1");
+        testHostResult.AssertExitCodeIs(ExitCodes.Success);
+        testHostResult.AssertOutputContainsSummary(failed: 0, passed: 1, skipped: 0);
+
+        testHostResult = await testHost.ExecuteAsync("--filter-uid 0 --filter-uid 1");
+        testHostResult.AssertExitCodeIs(ExitCodes.Success);
+        testHostResult.AssertOutputContainsSummary(failed: 0, passed: 2, skipped: 0);
+    }
+
+    [DynamicData(nameof(TargetFrameworks.AllForDynamicData), typeof(TargetFrameworks))]
+    [TestMethod]
+    public async Task Exec_WhenUsingUidFilterForDiscovery(string tfm)
+    {
+        var testHost = TestInfrastructure.TestHost.LocateFrom(AssetFixture.TargetAssetPath, AssetName, tfm);
+
+        TestHostResult testHostResult = await testHost.ExecuteAsync("--list-tests --filter-uid NonExistingUid");
+        testHostResult.AssertExitCodeIs(ExitCodes.ZeroTests);
+
+        testHostResult = await testHost.ExecuteAsync("--list-tests --filter-uid 0");
+        testHostResult.AssertExitCodeIs(ExitCodes.Success);
+        testHostResult.AssertOutputMatchesRegex("""
+              Test1
+            Test discovery summary: found 1 test\(s\)
+            """);
+
+        testHostResult = await testHost.ExecuteAsync("--list-tests --filter-uid 1");
+        testHostResult.AssertExitCodeIs(ExitCodes.Success);
+        testHostResult.AssertOutputMatchesRegex("""
+              Test2
+            Test discovery summary: found 1 test\(s\)
+            """);
+
+        testHostResult = await testHost.ExecuteAsync("--list-tests --filter-uid 0 --filter-uid 1");
+        testHostResult.AssertExitCodeIs(ExitCodes.Success);
+        testHostResult.AssertOutputMatchesRegex("""
+              Test1
+              Test2
+            Test discovery summary: found 2 test\(s\)
+            """);
+    }
+
     [DynamicData(nameof(TargetFrameworks.AllForDynamicData), typeof(TargetFrameworks))]
     [TestMethod]
     public async Task Exec_WhenListTestsAndFilterAreSpecified_OnlyFilteredTestsAreFound(string tfm)
@@ -138,12 +192,14 @@ public sealed class TestAssetFixture() : TestAssetFixtureBase(AcceptanceFixture.
 </Project>
 
 #file Program.cs
+using System.Linq;
 using Microsoft.Testing.Platform.Builder;
 using Microsoft.Testing.Platform.Capabilities.TestFramework;
 using Microsoft.Testing.Platform.Extensions;
 using Microsoft.Testing.Platform.Extensions.Messages;
 using Microsoft.Testing.Platform.Extensions.TestFramework;
 using Microsoft.Testing.Platform.Helpers;
+using Microsoft.Testing.Platform.Requests;
 using Microsoft.Testing.Platform.Services;
 
 public class Program
@@ -205,17 +261,25 @@ public async Task ExecuteRequestAsync(ExecuteRequestContext context)
         // Simulate that here.
         bool isDiscovery = _sp.GetCommandLineOptions().TryGetOptionArgumentList("--list-tests", out _);
 
-        
-        await context.MessageBus.PublishAsync(this, new TestNodeUpdateMessage(context.Request.Session.SessionUid,
-            new TestNode() { Uid = "0", DisplayName = "Test1", Properties = new(DiscoveredTestNodeStateProperty.CachedInstance) }));
+        var uidListFilter = ((TestExecutionRequest)context.Request).Filter as TestNodeUidListFilter;
+
+        // If --filter-uid is used, but it doesn't contain a given Uid, then don't publish TestNodeUpdateMessage for that Uid.
+        var excludeUid0 = uidListFilter is not null && !uidListFilter.TestNodeUids.Any(n => n.Value == "0");
+        var excludeUid1 = uidListFilter is not null && !uidListFilter.TestNodeUids.Any(n => n.Value == "1");
+
+        if (!excludeUid0)
+        {
+            await context.MessageBus.PublishAsync(this, new TestNodeUpdateMessage(context.Request.Session.SessionUid,
+                new TestNode() { Uid = "0", DisplayName = "Test1", Properties = new(DiscoveredTestNodeStateProperty.CachedInstance) }));
+        }
 
-        if (!isDiscovery)
+        if (!isDiscovery && !excludeUid0)
         {
             await context.MessageBus.PublishAsync(this, new TestNodeUpdateMessage(context.Request.Session.SessionUid,
                 new TestNode() { Uid = "0", DisplayName = "Test1", Properties = new(PassedTestNodeStateProperty.CachedInstance) }));
         }
 
-        if (!_sp.GetCommandLineOptions().TryGetOptionArgumentList("--treenode-filter", out _))
+        if (!_sp.GetCommandLineOptions().TryGetOptionArgumentList("--treenode-filter", out _) && !excludeUid1)
         {
             await context.MessageBus.PublishAsync(this, new TestNodeUpdateMessage(context.Request.Session.SessionUid,
                 new TestNode() { Uid = "1", DisplayName = "Test2", Properties = new(DiscoveredTestNodeStateProperty.CachedInstance) }));
---FILE---
@@ -39,6 +39,8 @@ Output directory of the diagnostic logging.
         The available values are 'Trace', 'Debug', 'Information', 'Warning', 'Error', and 'Critical'.
     --exit-on-process-exit
         Exit the test process if dependent process exits. PID must be provided.
+    --filter-uid
+        Provides a list of test node UIDs to filter by.
     --help
         Show the command line help.
     --ignore-exit-code
@@ -183,6 +185,10 @@ Note that this is slowing down the test execution\.
         Arity: 1
         Hidden: False
         Description: Exit the test process if dependent process exits\. PID must be provided\.
+      --filter-uid
+        Arity: 1\.\.N
+        Hidden: False
+        Description: Provides a list of test node UIDs to filter by\.
       --help
         Arity: 0
         Hidden: False
@@ -290,6 +296,8 @@ Output directory of the diagnostic logging.
         The available values are 'Trace', 'Debug', 'Information', 'Warning', 'Error', and 'Critical'.
     --exit-on-process-exit
         Exit the test process if dependent process exits. PID must be provided.
+    --filter-uid
+        Provides a list of test node UIDs to filter by.
     --help
         Show the command line help.
     --ignore-exit-code
@@ -445,6 +453,10 @@ Note that this is slowing down the test execution.
         Arity: 1
         Hidden: False
         Description: Exit the test process if dependent process exits. PID must be provided.
+      --filter-uid
+        Arity: 1..N
+        Hidden: False
+        Description: Provides a list of test node UIDs to filter by.
       --help
         Arity: 0
         Hidden: False
---FILE---
@@ -28,7 +28,7 @@ public async Task RetryFailedTests_OnlyRetryTimes_Succeeds(string tfm, bool fail
         var testHost = TestInfrastructure.TestHost.LocateFrom(AssetFixture.TargetAssetPath, AssetName, tfm);
         string resultDirectory = Path.Combine(testHost.DirectoryName, Guid.NewGuid().ToString("N"));
         TestHostResult testHostResult = await testHost.ExecuteAsync(
-            $"--retry-failed-tests 3 --results-directory {resultDirectory}",
+            $"--retry-failed-tests 3 --results-directory {resultDirectory} --report-trx",
             new()
             {
                 { EnvironmentVariableConstants.TESTINGPLATFORM_TELEMETRY_OPTOUT, "1" },
@@ -43,6 +43,15 @@ public async Task RetryFailedTests_OnlyRetryTimes_Succeeds(string tfm, bool fail
             testHostResult.AssertOutputContains("Tests suite completed successfully in 2 attempts");
             testHostResult.AssertOutputContains("Failed! -");
             testHostResult.AssertOutputContains("Passed! -");
+
+            string[] trxFiles = Directory.GetFiles(resultDirectory, "*.trx", SearchOption.AllDirectories);
+            Assert.AreEqual(2, trxFiles.Length);
+            string trxContents1 = File.ReadAllText(trxFiles[0]);
+            string trxContents2 = File.ReadAllText(trxFiles[1]);
+            Assert.AreNotEqual(trxContents1, trxContents2);
+            string id1 = Regex.Match(trxContents1, "<TestRun id=\"(.+?)\"").Groups[1].Value;
+            string id2 = Regex.Match(trxContents2, "<TestRun id=\"(.+?)\"").Groups[1].Value;
+            Assert.AreEqual(id1, id2);
         }
         else
         {
---FILE---
@@ -295,4 +295,112 @@ public MyTestClass()
 
         await VerifyCS.VerifyCodeFixAsync(code, fixedCode);
     }
+
+    [TestMethod]
+    public async Task WhenTestClassHasFieldsAndMethods_ConstructorPlacedAfterFields()
+    {
+        string code = """
+            using Microsoft.VisualStudio.TestTools.UnitTesting;
+
+            [TestClass]
+            public sealed class Test1
+            {
+                private object _instanceVariable;
+
+                [TestInitialize]
+                public void [|Initialize|]()
+                {
+                    _instanceVariable = new object();
+                }
+
+                [TestMethod]
+                public void TestMethod1()
+                {
+                }
+
+                private void SomePrivateMethod()
+                {
+                }
+            }
+            """;
+        string fixedCode = """
+            using Microsoft.VisualStudio.TestTools.UnitTesting;
+
+            [TestClass]
+            public sealed class Test1
+            {
+                private object _instanceVariable;
+
+                public Test1()
+                {
+                    _instanceVariable = new object();
+                }
+
+                [TestMethod]
+                public void TestMethod1()
+                {
+                }
+
+                private void SomePrivateMethod()
+                {
+                }
+            }
+            """;
+
+        await VerifyCS.VerifyCodeFixAsync(code, fixedCode);
+    }
+
+    [TestMethod]
+    public async Task WhenTestClassHasFieldsAndTestMethodBeforeTestInitialize_ConstructorPlacedAfterFields()
+    {
+        string code = """
+            using Microsoft.VisualStudio.TestTools.UnitTesting;
+
+            [TestClass]
+            public sealed class Test1
+            {
+                private object _instanceVariable;
+
+                [TestMethod]
+                public void TestMethod1()
+                {
+                }
+
+                [TestInitialize]
+                public void [|Initialize|]()
+                {
+                    _instanceVariable = new object();
+                }
+
+                private void SomePrivateMethod()
+                {
+                }
+            }
+            """;
+        string fixedCode = """
+            using Microsoft.VisualStudio.TestTools.UnitTesting;
+
+            [TestClass]
+            public sealed class Test1
+            {
+                private object _instanceVariable;
+
+                [TestMethod]
+                public void TestMethod1()
+                {
+                }
+
+                public Test1()
+                {
+                    _instanceVariable = new object();
+                }
+
+                private void SomePrivateMethod()
+                {
+                }
+            }
+            """;
+
+        await VerifyCS.VerifyCodeFixAsync(code, fixedCode);
+    }
 }
---FILE---
@@ -33,13 +33,11 @@ public async Task ExecutableNode_ThatDoesNotThrow_ShouldReportPassed()
         CancellationToken cancellationToken = CancellationToken.None;
 
         // Act
-#pragma warning disable TPEXP // Type is for evaluation purposes only and is subject to change or removal in future updates. Suppress this diagnostic to proceed.
         await adapter.ExecuteRequestAsync(new(
             new RunTestExecutionRequest(new(new("id"), new ClientInfo(string.Empty, string.Empty))),
             services.ServiceProvider.GetRequiredService<IMessageBus>(),
             new SemaphoreSlimRequestCompleteNotifier(new SemaphoreSlim(1)),
             cancellationToken));
-#pragma warning restore TPEXP // Type is for evaluation purposes only and is subject to change or removal in future updates. Suppress this diagnostic to proceed.
 
         // Assert
         IEnumerable<TestNodeUpdateMessage> nodeStateChanges = services.MessageBus.Messages.OfType<TestNodeUpdateMessage>();
@@ -67,13 +65,11 @@ public async Task ExecutableNode_ThatThrows_ShouldReportError()
         CancellationToken cancellationToken = CancellationToken.None;
 
         // Act
-#pragma warning disable TPEXP // Type is for evaluation purposes only and is subject to change or removal in future updates. Suppress this diagnostic to proceed.
         await adapter.ExecuteRequestAsync(new(
             new RunTestExecutionRequest(new(new("id"), new ClientInfo(string.Empty, string.Empty))),
             services.ServiceProvider.GetRequiredService<IMessageBus>(),
             new SemaphoreSlimRequestCompleteNotifier(new SemaphoreSlim(1)),
             cancellationToken));
-#pragma warning restore TPEXP // Type is for evaluation purposes only and is subject to change or removal in future updates. Suppress this diagnostic to proceed.
 
         // Assert
         IEnumerable<TestNodeUpdateMessage> nodeStateChanges = services.MessageBus.Messages.OfType<TestNodeUpdateMessage>();
@@ -115,9 +111,7 @@ public Services()
             ServiceProvider.AddService(new LoggerFactory());
             ServiceProvider.AddService(new FakeClock());
             ServiceProvider.AddService(new SystemTask());
-#pragma warning disable TPEXP // Type is for evaluation purposes only and is subject to change or removal in future updates. Suppress this diagnostic to proceed.
             ServiceProvider.AddService(new AggregatedConfiguration([], new CurrentTestApplicationModuleInfo(new SystemEnvironment(), new SystemProcessHandler()), new SystemFileSystem(), new(null, [], [])));
-#pragma warning restore TPEXP // Type is for evaluation purposes only and is subject to change or removal in future updates. Suppress this diagnostic to proceed.
         }
 
         public MessageBus MessageBus { get; }
---FILE---
@@ -4,7 +4,6 @@
 using Microsoft.Testing.Platform.Extensions.Messages;
 using Microsoft.Testing.Platform.Requests;
 
-#pragma warning disable TPEXP // Type is for evaluation purposes only and is subject to change or removal in future updates. Suppress this diagnostic to proceed.
 namespace Microsoft.Testing.Framework.UnitTests;
 
 [TestClass]
---FILE---
@@ -409,7 +409,7 @@ public class GenericClass<T>;
 
 public class ClassWithTestContextGetterOnly
 {
-    public TestContext TestContext { get; } = null!;
+    public TestContext TestContext => null!;
 }
 
 public class ClassWithTestContextPrivateSetter
@@ -435,7 +435,7 @@ public class ClassWithTestContext
 public class GenericClassWithProperty<T>
 {
 #pragma warning disable CA1000 // Do not declare static members on generic types
-    public static T ReturnAStableSomething { get; } = default!;
+    public static T ReturnAStableSomething => default!;
 #pragma warning restore CA1000 // Do not declare static members on generic types
 
     public T ReturnSomething { get; set; } = default!;
@@ -446,7 +446,7 @@ public class GenericClassWithProperty<T>
 public class GenericClassWithTestContext<T>
 {
 #pragma warning disable CA1000 // Do not declare static members on generic types
-    public static T ReturnAStableSomething { get; } = default!;
+    public static T ReturnAStableSomething => default!;
 #pragma warning restore CA1000 // Do not declare static members on generic types
 
     public T ReturnSomething { get; set; } = default!;
@@ -547,25 +547,25 @@ public sealed class PublicClassNestedInPrivateClassNestedInInternalClass;
 /// </summary>
 internal class PrivateClassNames
 {
-    public string ProtectedInteralNestedClassInPublicClass { get; } = null!;
+    public string ProtectedInteralNestedClassInPublicClass => null!;
 
-    public string ProtectedNestedClassInPublicClass { get; } = null!;
+    public string ProtectedNestedClassInPublicClass => null!;
 
-    public string PrivateProtectedNestedClassInPublicClass { get; } = null!;
+    public string PrivateProtectedNestedClassInPublicClass => null!;
 
-    public string PrivateClassNestedInPublicClass { get; } = null!;
+    public string PrivateClassNestedInPublicClass => null!;
 
-    public string ProtectedInteralClassNestedInInternalClass { get; } = null!;
+    public string ProtectedInteralClassNestedInInternalClass => null!;
 
-    public string ProtectedClassNestedInInternalClass { get; } = null!;
+    public string ProtectedClassNestedInInternalClass => null!;
 
-    public string PrivateProtectedClassNestedInInternalClass { get; } = null!;
+    public string PrivateProtectedClassNestedInInternalClass => null!;
 
-    public string PrivateClassNestedInInternalClass { get; } = null!;
+    public string PrivateClassNestedInInternalClass => null!;
 
-    public string PublicClassNestedInPrivateClassNestedInPublicClass { get; } = null!;
+    public string PublicClassNestedInPrivateClassNestedInPublicClass => null!;
 
-    public string PublicClassNestedInPrivateClassNestedInInternalClass { get; } = null!;
+    public string PublicClassNestedInPrivateClassNestedInInternalClass => null!;
 }
 
 #endregion
---FILE---
@@ -434,7 +434,7 @@ internal sealed class TestableTestCaseFilterExpression : ITestCaseFilterExpressi
 
     public TestableTestCaseFilterExpression(Func<TestCase, bool> matchTestCase) => _matchTest = matchTestCase;
 
-    public string TestCaseFilterValue { get; } = null!;
+    public string TestCaseFilterValue => null!;
 
     public bool MatchTestCase(TestCase testCase, Func<string, object?> propertyValueProvider) => _matchTest(testCase);
 }
---FILE---
@@ -1119,7 +1119,7 @@ internal sealed class TestableTestCaseFilterExpression : ITestCaseFilterExpressi
 
     public TestableTestCaseFilterExpression(Func<TestCase, bool> matchTestCase) => _matchTest = matchTestCase;
 
-    public string TestCaseFilterValue { get; } = null!;
+    public string TestCaseFilterValue => null!;
 
     public bool MatchTestCase(TestCase testCase, Func<string, object?> propertyValueProvider) => _matchTest(testCase);
 }
---FILE---
@@ -225,7 +225,7 @@ private class TestableDiscoveryContextWithoutGetTestCaseFilter : IDiscoveryConte
 
     private sealed class TestableTestCaseFilterExpression : ITestCaseFilterExpression
     {
-        public string TestCaseFilterValue { get; } = null!;
+        public string TestCaseFilterValue => null!;
 
         public bool MatchTestCase(TestCase testCase, Func<string, object?> propertyValueProvider) => throw new NotImplementedException();
     }
---FILE---
@@ -1838,7 +1838,7 @@ public DummyTestClassWithParameterizedCtor(int x)
 
     public class DummyTestClassWithTestContextWithoutSetter
     {
-        public TestContext TestContext { get; } = null!;
+        public TestContext TestContext => null!;
     }
 
     public class DummyTestClassWithDisposable : IDisposable
---FILE---
@@ -532,7 +532,7 @@ public DummyTestClassWithParameterizedCtor(int x)
 
     public class DummyTestClassWithTestContextWithoutSetter
     {
-        public TestContext TestContext { get; } = null!;
+        public TestContext TestContext => null!;
     }
 
     public class DummyTestClassEmptyDataSource
---FILE---
@@ -5,13 +5,13 @@ namespace Microsoft.Testing.Extensions.UnitTests.Helpers;
 
 internal sealed class TestExtension : IExtension
 {
-    public string Uid { get; } = "Uid";
+    public string Uid => "Uid";
 
-    public string Version { get; } = "Version";
+    public string Version => "Version";
 
-    public string DisplayName { get; } = "DisplayName";
+    public string DisplayName => "DisplayName";
 
-    public string Description { get; } = "Description";
+    public string Description => "Description";
 
     public Task<bool> IsEnabledAsync() => Task.FromResult(true);
 }
---FILE---
@@ -5,13 +5,13 @@ namespace Microsoft.Testing.Extensions.VSTestBridge.UnitTests.Helpers;
 
 internal sealed class TestExtension : IExtension
 {
-    public string Uid { get; } = "Uid";
+    public string Uid => "Uid";
 
-    public string Version { get; } = "Version";
+    public string Version => "Version";
 
-    public string DisplayName { get; } = "DisplayName";
+    public string DisplayName => "DisplayName";
 
-    public string Description { get; } = "Description";
+    public string Description => "Description";
 
     public Task<bool> IsEnabledAsync() => Task.FromResult(true);
 }
---FILE---
@@ -1,8 +1,6 @@
 ﻿// Copyright (c) Microsoft Corporation. All rights reserved.
 // Licensed under the MIT license. See LICENSE file in the project root for full license information.
 
-#pragma warning disable TPEXP // Type is for evaluation purposes only and is subject to change or removal in future updates. Suppress this diagnostic to proceed.
-
 using Microsoft.Testing.Extensions.TrxReport.Abstractions;
 using Microsoft.Testing.Extensions.VSTestBridge.ObjectModel;
 using Microsoft.Testing.Platform.Capabilities.TestFramework;
---FILE---
@@ -121,16 +121,16 @@ public async Task ParseAndValidate_WhenOptionsGetsTheExpectedNumberOfArguments_R
 
     private sealed class ExtensionCommandLineProviderMockOptionsWithDifferentArity : ICommandLineOptionsProvider
     {
-        public string Uid { get; } = nameof(PlatformCommandLineProvider);
+        public string Uid => nameof(PlatformCommandLineProvider);
 
         /// <inheritdoc />
-        public string Version { get; } = AppVersion.DefaultSemVer;
+        public string Version => AppVersion.DefaultSemVer;
 
         /// <inheritdoc />
-        public string DisplayName { get; } = "Microsoft Testing Platform command line provider";
+        public string DisplayName => "Microsoft Testing Platform command line provider";
 
         /// <inheritdoc />
-        public string Description { get; } = "Built-in command line provider";
+        public string Description => "Built-in command line provider";
 
         /// <inheritdoc />
         public Task<bool> IsEnabledAsync() => Task.FromResult(true);
---FILE---
@@ -294,16 +294,16 @@ private sealed class ExtensionCommandLineProviderMockReservedOptions : ICommandL
     {
         public const string HelpOption = "help";
 
-        public string Uid { get; } = nameof(PlatformCommandLineProvider);
+        public string Uid => nameof(PlatformCommandLineProvider);
 
         /// <inheritdoc />
-        public string Version { get; } = AppVersion.DefaultSemVer;
+        public string Version => AppVersion.DefaultSemVer;
 
         /// <inheritdoc />
-        public string DisplayName { get; } = "Microsoft Testing Platform command line provider";
+        public string DisplayName => "Microsoft Testing Platform command line provider";
 
         /// <inheritdoc />
-        public string Description { get; } = "Built-in command line provider";
+        public string Description => "Built-in command line provider";
 
         /// <inheritdoc />
         public Task<bool> IsEnabledAsync() => Task.FromResult(true);
@@ -322,16 +322,16 @@ private sealed class ExtensionCommandLineProviderMockUnknownOption : ICommandLin
     {
         public const string Option = "option";
 
-        public string Uid { get; } = nameof(PlatformCommandLineProvider);
+        public string Uid => nameof(PlatformCommandLineProvider);
 
         /// <inheritdoc />
-        public string Version { get; } = AppVersion.DefaultSemVer;
+        public string Version => AppVersion.DefaultSemVer;
 
         /// <inheritdoc />
-        public string DisplayName { get; } = "Microsoft Testing Platform command line provider";
+        public string DisplayName => "Microsoft Testing Platform command line provider";
 
         /// <inheritdoc />
-        public string Description { get; } = "Built-in command line provider";
+        public string Description => "Built-in command line provider";
 
         /// <inheritdoc />
         public Task<bool> IsEnabledAsync() => Task.FromResult(true);
@@ -352,16 +352,16 @@ private sealed class ExtensionCommandLineProviderMockInvalidConfiguration : ICom
 
         public ExtensionCommandLineProviderMockInvalidConfiguration(string optionName = "option") => _option = optionName;
 
-        public string Uid { get; } = nameof(PlatformCommandLineProvider);
+        public string Uid => nameof(PlatformCommandLineProvider);
 
         /// <inheritdoc />
-        public string Version { get; } = AppVersion.DefaultSemVer;
+        public string Version => AppVersion.DefaultSemVer;
 
         /// <inheritdoc />
-        public string DisplayName { get; } = "Microsoft Testing Platform command line provider";
+        public string DisplayName => "Microsoft Testing Platform command line provider";
 
         /// <inheritdoc />
-        public string Description { get; } = "Built-in command line provider";
+        public string Description => "Built-in command line provider";
 
         /// <inheritdoc />
         public Task<bool> IsEnabledAsync() => Task.FromResult(true);
---FILE---
@@ -5,13 +5,13 @@ namespace Microsoft.Testing.Platform.UnitTests.Helpers;
 
 internal class TestExtension : IExtension
 {
-    public string Uid { get; } = "Uid";
+    public string Uid => "Uid";
 
-    public string Version { get; } = "Version";
+    public string Version => "Version";
 
-    public string DisplayName { get; } = "DisplayName";
+    public string DisplayName => "DisplayName";
 
-    public string Description { get; } = "Description";
+    public string Description => "Description";
 
     public Task<bool> IsEnabledAsync() => Task.FromResult(true);
 }
---FILE---
@@ -5,7 +5,6 @@
 using Microsoft.Testing.Platform.Requests;
 #pragma warning disable CS0618 // Type or member is obsolete
 
-#pragma warning disable TPEXP // Type is for evaluation purposes only and is subject to change or removal in future updates. Suppress this diagnostic to proceed.
 namespace Microsoft.Testing.Platform.UnitTests;
 
 [TestClass]
---FILE---
@@ -1,8 +1,6 @@
 ﻿// Copyright (c) Microsoft Corporation. All rights reserved.
 // Licensed under the MIT license. See LICENSE file in the project root for full license information.
 
-#pragma warning disable TPEXP // Type is for evaluation purposes only and is subject to change or removal in future updates. Suppress this diagnostic to proceed.
-
 using Microsoft.Testing.Platform.Extensions.Messages;
 using Microsoft.Testing.Platform.ServerMode;
 
---FILE---
@@ -1,9 +0,0 @@
-﻿// Copyright (c) Microsoft Corporation. All rights reserved.
-// Licensed under the MIT license. See LICENSE file in the project root for full license information.
-
-namespace Microsoft.VisualStudio.TestPlatform.MSTest.TestAdapter.Helpers;
-
-internal sealed class EnvironmentWrapper : IEnvironment
-{
-    public string MachineName => Environment.MachineName;
-}
---FILE---
@@ -1,15 +0,0 @@
-﻿// Copyright (c) Microsoft Corporation. All rights reserved.
-// Licensed under the MIT license. See LICENSE file in the project root for full license information.
-
-namespace Microsoft.VisualStudio.TestPlatform.MSTest.TestAdapter.Helpers;
-
-/// <summary>
-/// Interface to abstract environment related information.
-/// </summary>
-internal interface IEnvironment
-{
-    /// <summary>
-    /// Gets the machine name.
-    /// </summary>
-    string MachineName { get; }
-}
---FILE---
@@ -223,7 +223,6 @@ public void Dispose()
 #if NETFRAMEWORK || (NET && !WINDOWS_UWP)
         _parentDomainAssemblyResolver?.Dispose();
         _parentDomainAssemblyResolver = null;
-
 #endif
 
 #if NETFRAMEWORK
---FILE---
@@ -1,4 +1,4 @@
-// Copyright (c) Microsoft Corporation. All rights reserved.
+﻿// Copyright (c) Microsoft Corporation. All rights reserved.
 // Licensed under the MIT license. See LICENSE file in the project root for full license information.
 
 namespace Microsoft.VisualStudio.TestTools.UnitTesting;
@@ -12,13 +12,21 @@ namespace Microsoft.VisualStudio.TestTools.UnitTesting;
 [AttributeUsage(AttributeTargets.Class | AttributeTargets.Method, Inherited = false, AllowMultiple = false)]
 public sealed class CIConditionAttribute : ConditionBaseAttribute
 {
+    private readonly IEnvironment _environment;
+
     /// <summary>
     /// Initializes a new instance of the <see cref="CIConditionAttribute"/> class.
     /// </summary>
     /// <param name="mode">Decides whether the test should be included or excluded in CI environments.</param>
     public CIConditionAttribute(ConditionMode mode)
+        : this(mode, new EnvironmentWrapper())
+    {
+    }
+
+    internal CIConditionAttribute(ConditionMode mode, IEnvironment environment)
         : base(mode)
     {
+        _environment = environment;
         IgnoreMessage = mode == ConditionMode.Include
             ? "Test is only supported in CI environments"
             : "Test is not supported in CI environments";
@@ -41,7 +49,7 @@ public CIConditionAttribute(ConditionMode mode)
 
     // CI Detection logic based on https://learn.microsoft.com/dotnet/core/tools/telemetry#continuous-integration-detection
     // From: https://github.com/dotnet/sdk/blob/main/src/Cli/dotnet/Telemetry/CIEnvironmentDetectorForTelemetry.cs
-    private static bool IsCIEnvironment()
+    private bool IsCIEnvironment()
     {
         // Systems that provide boolean values only, so we can simply parse and check for true
         string[] booleanVariables =
@@ -90,7 +98,7 @@ private static bool IsCIEnvironment()
 
         foreach (string booleanVariable in booleanVariables)
         {
-            if (bool.TryParse(Environment.GetEnvironmentVariable(booleanVariable), out bool envVar) && envVar)
+            if (bool.TryParse(_environment.GetEnvironmentVariable(booleanVariable), out bool envVar) && envVar)
             {
                 return true;
             }
@@ -101,7 +109,7 @@ private static bool IsCIEnvironment()
             bool allVariablesPresent = true;
             foreach (string variable in variables)
             {
-                if (string.IsNullOrEmpty(Environment.GetEnvironmentVariable(variable)))
+                if (string.IsNullOrEmpty(_environment.GetEnvironmentVariable(variable)))
                 {
                     allVariablesPresent = false;
                     break;
@@ -116,7 +124,7 @@ private static bool IsCIEnvironment()
 
         foreach (string variable in ifNonNullVariables)
         {
-            if (!string.IsNullOrEmpty(Environment.GetEnvironmentVariable(variable)))
+            if (!string.IsNullOrEmpty(_environment.GetEnvironmentVariable(variable)))
             {
                 return true;
             }
---FILE---
@@ -0,0 +1,30 @@
+﻿// Copyright (c) Microsoft Corporation. All rights reserved.
+// Licensed under the MIT license. See LICENSE file in the project root for full license information.
+
+namespace Microsoft.VisualStudio.TestTools.UnitTesting;
+
+/// <summary>
+/// Interface to abstract environment related information.
+/// </summary>
+internal interface IEnvironment
+{
+    /// <summary>
+    /// Gets the machine name.
+    /// </summary>
+    string MachineName { get; }
+
+    /// <inheritdoc cref="Environment.SetEnvironmentVariable(string, string)" />
+    void SetEnvironmentVariable(string variable, string? value);
+
+    /// <inheritdoc cref="Environment.GetEnvironmentVariable(string)" />
+    string? GetEnvironmentVariable(string name);
+}
+
+internal sealed class EnvironmentWrapper : IEnvironment
+{
+    public string MachineName => Environment.MachineName;
+
+    public string? GetEnvironmentVariable(string name) => Environment.GetEnvironmentVariable(name);
+
+    public void SetEnvironmentVariable(string variable, string? value) => Environment.SetEnvironmentVariable(variable, value);
+}
---FILE---
@@ -3,7 +3,6 @@
 
 using Microsoft.VisualStudio.TestPlatform.MSTest.TestAdapter;
 using Microsoft.VisualStudio.TestPlatform.MSTest.TestAdapter.Execution;
-using Microsoft.VisualStudio.TestPlatform.MSTest.TestAdapter.Helpers;
 using Microsoft.VisualStudio.TestPlatform.MSTest.TestAdapter.ObjectModel;
 using Microsoft.VisualStudio.TestPlatform.MSTestAdapter.PlatformServices;
 using Microsoft.VisualStudio.TestPlatform.MSTestAdapter.UnitTests.Discovery;
---FILE---
@@ -1,6 +1,10 @@
-// Copyright (c) Microsoft Corporation. All rights reserved.
+﻿// Copyright (c) Microsoft Corporation. All rights reserved.
 // Licensed under the MIT license. See LICENSE file in the project root for full license information.
 
+using FluentAssertions;
+
+using Moq;
+
 using TestFramework.ForTestingMSTest;
 
 namespace UnitTestFramework.Tests;
@@ -12,391 +16,258 @@ public class CIConditionAttributeTests : TestContainer
 {
     public void Constructor_SetsCorrectMode()
     {
-        var includeAttribute = new CIConditionAttribute(ConditionMode.Include);
-        var excludeAttribute = new CIConditionAttribute(ConditionMode.Exclude);
+        // Arrange
+        var mockEnvironment = new Mock<IEnvironment>();
+
+        // Act
+        var includeAttribute = new CIConditionAttribute(ConditionMode.Include, mockEnvironment.Object);
+        var excludeAttribute = new CIConditionAttribute(ConditionMode.Exclude, mockEnvironment.Object);
 
-        Verify(includeAttribute.Mode == ConditionMode.Include);
-        Verify(excludeAttribute.Mode == ConditionMode.Exclude);
+        // Assert
+        includeAttribute.Mode.Should().Be(ConditionMode.Include);
+        excludeAttribute.Mode.Should().Be(ConditionMode.Exclude);
     }
 
     public void GroupName_ReturnsCorrectValue()
     {
-        var attribute = new CIConditionAttribute(ConditionMode.Include);
+        // Arrange
+        var mockEnvironment = new Mock<IEnvironment>();
+        var attribute = new CIConditionAttribute(ConditionMode.Include, mockEnvironment.Object);
 
-        Verify(attribute.GroupName == nameof(CIConditionAttribute));
+        // Act & Assert
+        attribute.GroupName.Should().Be(nameof(CIConditionAttribute));
     }
 
     public void IgnoreMessage_IncludeMode_ReturnsCorrectMessage()
     {
-        var attribute = new CIConditionAttribute(ConditionMode.Include);
+        // Arrange
+        var mockEnvironment = new Mock<IEnvironment>();
+        var attribute = new CIConditionAttribute(ConditionMode.Include, mockEnvironment.Object);
 
-        Verify(attribute.IgnoreMessage == "Test is only supported in CI environments");
+        // Act & Assert
+        attribute.IgnoreMessage.Should().Be("Test is only supported in CI environments");
     }
 
     public void IgnoreMessage_ExcludeMode_ReturnsCorrectMessage()
     {
-        var attribute = new CIConditionAttribute(ConditionMode.Exclude);
+        // Arrange
+        var mockEnvironment = new Mock<IEnvironment>();
+        var attribute = new CIConditionAttribute(ConditionMode.Exclude, mockEnvironment.Object);
 
-        Verify(attribute.IgnoreMessage == "Test is not supported in CI environments");
+        // Act & Assert
+        attribute.IgnoreMessage.Should().Be("Test is not supported in CI environments");
     }
 
     public void ShouldRun_IncludeMode_WhenNotInCI_ReturnsFalse()
     {
-        // Arrange - Clear all CI environment variables
-        ClearCIEnvironmentVariables();
-        var attribute = new CIConditionAttribute(ConditionMode.Include);
+        // Arrange
+        var mockEnvironment = new Mock<IEnvironment>();
+        var attribute = new CIConditionAttribute(ConditionMode.Include, mockEnvironment.Object);
 
         // Act & Assert
-        Verify(!attribute.ShouldRun);
+        attribute.ShouldRun.Should().BeFalse();
     }
 
-    public void ShouldRun_ExcludeMode_WhenNotInCI_ReturnsTrue()
+    public void ShouldRun_ExcludeMode_WhenNotInCI_ReturnsFalse()
     {
-        // Arrange - Clear all CI environment variables
-        ClearCIEnvironmentVariables();
-        var attribute = new CIConditionAttribute(ConditionMode.Exclude);
+        // Arrange
+        var mockEnvironment = new Mock<IEnvironment>();
+        var attribute = new CIConditionAttribute(ConditionMode.Exclude, mockEnvironment.Object);
 
         // Act & Assert
-        Verify(attribute.ShouldRun);
+        attribute.ShouldRun.Should().BeFalse();
     }
 
     public void ShouldRun_IncludeMode_WhenInCI_GitHub_ReturnsTrue()
     {
-        // Arrange - Set GitHub Actions environment
-        ClearCIEnvironmentVariables();
-        Environment.SetEnvironmentVariable("GITHUB_ACTIONS", "true");
-        var attribute = new CIConditionAttribute(ConditionMode.Include);
-
-        try
-        {
-            // Act & Assert
-            Verify(attribute.ShouldRun);
-        }
-        finally
-        {
-            Environment.SetEnvironmentVariable("GITHUB_ACTIONS", null);
-        }
+        // Arrange
+        var mockEnvironment = new Mock<IEnvironment>();
+        mockEnvironment.Setup(e => e.GetEnvironmentVariable("GITHUB_ACTIONS")).Returns("true");
+        var attribute = new CIConditionAttribute(ConditionMode.Include, mockEnvironment.Object);
+
+        // Act & Assert
+        attribute.ShouldRun.Should().BeTrue();
     }
 
     public void ShouldRun_ExcludeMode_WhenInCI_GitHub_ReturnsTrue()
     {
-        // Arrange - Set GitHub Actions environment
-        ClearCIEnvironmentVariables();
-        Environment.SetEnvironmentVariable("GITHUB_ACTIONS", "true");
-        var attribute = new CIConditionAttribute(ConditionMode.Exclude);
-
-        try
-        {
-            // Act & Assert
-            Verify(attribute.ShouldRun);
-        }
-        finally
-        {
-            Environment.SetEnvironmentVariable("GITHUB_ACTIONS", null);
-        }
+        // Arrange
+        var mockEnvironment = new Mock<IEnvironment>();
+        mockEnvironment.Setup(e => e.GetEnvironmentVariable("GITHUB_ACTIONS")).Returns("true");
+        var attribute = new CIConditionAttribute(ConditionMode.Exclude, mockEnvironment.Object);
+
+        // Act & Assert
+        attribute.ShouldRun.Should().BeTrue();
     }
 
     public void ShouldRun_IncludeMode_WhenInCI_AzurePipelines_ReturnsTrue()
     {
-        // Arrange - Set Azure Pipelines environment
-        ClearCIEnvironmentVariables();
-        Environment.SetEnvironmentVariable("TF_BUILD", "true");
-        var attribute = new CIConditionAttribute(ConditionMode.Include);
-
-        try
-        {
-            // Act & Assert
-            Verify(attribute.ShouldRun);
-        }
-        finally
-        {
-            Environment.SetEnvironmentVariable("TF_BUILD", null);
-        }
+        // Arrange
+        var mockEnvironment = new Mock<IEnvironment>();
+        mockEnvironment.Setup(e => e.GetEnvironmentVariable("TF_BUILD")).Returns("true");
+        var attribute = new CIConditionAttribute(ConditionMode.Include, mockEnvironment.Object);
+
+        // Act & Assert
+        attribute.ShouldRun.Should().BeTrue();
     }
 
     public void ShouldRun_IncludeMode_WhenInCI_AppVeyor_ReturnsTrue()
     {
-        // Arrange - Set AppVeyor environment
-        ClearCIEnvironmentVariables();
-        Environment.SetEnvironmentVariable("APPVEYOR", "true");
-        var attribute = new CIConditionAttribute(ConditionMode.Include);
-
-        try
-        {
-            // Act & Assert
-            Verify(attribute.ShouldRun);
-        }
-        finally
-        {
-            Environment.SetEnvironmentVariable("APPVEYOR", null);
-        }
+        // Arrange
+        var mockEnvironment = new Mock<IEnvironment>();
+        mockEnvironment.Setup(e => e.GetEnvironmentVariable("APPVEYOR")).Returns("true");
+        var attribute = new CIConditionAttribute(ConditionMode.Include, mockEnvironment.Object);
+
+        // Act & Assert
+        attribute.ShouldRun.Should().BeTrue();
     }
 
     public void ShouldRun_IncludeMode_WhenInCI_Travis_ReturnsTrue()
     {
-        // Arrange - Set Travis CI environment
-        ClearCIEnvironmentVariables();
-        Environment.SetEnvironmentVariable("TRAVIS", "true");
-        var attribute = new CIConditionAttribute(ConditionMode.Include);
-
-        try
-        {
-            // Act & Assert
-            Verify(attribute.ShouldRun);
-        }
-        finally
-        {
-            Environment.SetEnvironmentVariable("TRAVIS", null);
-        }
+        // Arrange
+        var mockEnvironment = new Mock<IEnvironment>();
+        mockEnvironment.Setup(e => e.GetEnvironmentVariable("TRAVIS")).Returns("true");
+        var attribute = new CIConditionAttribute(ConditionMode.Include, mockEnvironment.Object);
+
+        // Act & Assert
+        attribute.ShouldRun.Should().BeTrue();
     }
 
     public void ShouldRun_IncludeMode_WhenInCI_CircleCI_ReturnsTrue()
     {
-        // Arrange - Set CircleCI environment
-        ClearCIEnvironmentVariables();
-        Environment.SetEnvironmentVariable("CIRCLECI", "true");
-        var attribute = new CIConditionAttribute(ConditionMode.Include);
-
-        try
-        {
-            // Act & Assert
-            Verify(attribute.ShouldRun);
-        }
-        finally
-        {
-            Environment.SetEnvironmentVariable("CIRCLECI", null);
-        }
+        // Arrange
+        var mockEnvironment = new Mock<IEnvironment>();
+        mockEnvironment.Setup(e => e.GetEnvironmentVariable("CIRCLECI")).Returns("true");
+        var attribute = new CIConditionAttribute(ConditionMode.Include, mockEnvironment.Object);
+
+        // Act & Assert
+        attribute.ShouldRun.Should().BeTrue();
     }
 
     public void ShouldRun_IncludeMode_WhenInCI_Generic_ReturnsTrue()
     {
-        // Arrange - Set generic CI environment
-        ClearCIEnvironmentVariables();
-        Environment.SetEnvironmentVariable("CI", "true");
-        var attribute = new CIConditionAttribute(ConditionMode.Include);
-
-        try
-        {
-            // Act & Assert
-            Verify(attribute.ShouldRun);
-        }
-        finally
-        {
-            Environment.SetEnvironmentVariable("CI", null);
-        }
+        // Arrange
+        var mockEnvironment = new Mock<IEnvironment>();
+        mockEnvironment.Setup(e => e.GetEnvironmentVariable("CI")).Returns("true");
+        var attribute = new CIConditionAttribute(ConditionMode.Include, mockEnvironment.Object);
+
+        // Act & Assert
+        attribute.ShouldRun.Should().BeTrue();
     }
 
     public void ShouldRun_IncludeMode_WhenInCI_TeamCity_ReturnsTrue()
     {
-        // Arrange - Set TeamCity environment
-        ClearCIEnvironmentVariables();
-        Environment.SetEnvironmentVariable("TEAMCITY_VERSION", "2023.11");
-        var attribute = new CIConditionAttribute(ConditionMode.Include);
-
-        try
-        {
-            // Act & Assert
-            Verify(attribute.ShouldRun);
-        }
-        finally
-        {
-            Environment.SetEnvironmentVariable("TEAMCITY_VERSION", null);
-        }
+        // Arrange
+        var mockEnvironment = new Mock<IEnvironment>();
+        mockEnvironment.Setup(e => e.GetEnvironmentVariable("TEAMCITY_VERSION")).Returns("2023.11");
+        var attribute = new CIConditionAttribute(ConditionMode.Include, mockEnvironment.Object);
+
+        // Act & Assert
+        attribute.ShouldRun.Should().BeTrue();
     }
 
     public void ShouldRun_IncludeMode_WhenInCI_Jenkins_ReturnsTrue()
     {
-        // Arrange - Set Jenkins environment
-        ClearCIEnvironmentVariables();
-        Environment.SetEnvironmentVariable("BUILD_ID", "123");
-        Environment.SetEnvironmentVariable("BUILD_URL", "http://jenkins.example.com/job/test/123/");
-        var attribute = new CIConditionAttribute(ConditionMode.Include);
-
-        try
-        {
-            // Act & Assert
-            Verify(attribute.ShouldRun);
-        }
-        finally
-        {
-            Environment.SetEnvironmentVariable("BUILD_ID", null);
-            Environment.SetEnvironmentVariable("BUILD_URL", null);
-        }
+        // Arrange
+        var mockEnvironment = new Mock<IEnvironment>();
+        mockEnvironment.Setup(e => e.GetEnvironmentVariable("BUILD_ID")).Returns("123");
+        mockEnvironment.Setup(e => e.GetEnvironmentVariable("BUILD_URL")).Returns("http://jenkins.example.com/job/test/123/");
+        var attribute = new CIConditionAttribute(ConditionMode.Include, mockEnvironment.Object);
+
+        // Act & Assert
+        attribute.ShouldRun.Should().BeTrue();
     }
 
     public void ShouldRun_IncludeMode_WhenInCI_AWSCodeBuild_ReturnsTrue()
     {
-        // Arrange - Set AWS CodeBuild environment
-        ClearCIEnvironmentVariables();
-        Environment.SetEnvironmentVariable("CODEBUILD_BUILD_ID", "codebuild-demo-project:b1e6661e-e4f2-4156-9ab9-82a19EXAMPLE");
-        Environment.SetEnvironmentVariable("AWS_REGION", "us-east-1");
-        var attribute = new CIConditionAttribute(ConditionMode.Include);
-
-        try
-        {
-            // Act & Assert
-            Verify(attribute.ShouldRun);
-        }
-        finally
-        {
-            Environment.SetEnvironmentVariable("CODEBUILD_BUILD_ID", null);
-            Environment.SetEnvironmentVariable("AWS_REGION", null);
-        }
+        // Arrange
+        var mockEnvironment = new Mock<IEnvironment>();
+        mockEnvironment.Setup(e => e.GetEnvironmentVariable("CODEBUILD_BUILD_ID")).Returns("codebuild-demo-project:b1e6661e-e4f2-4156-9ab9-82a19EXAMPLE");
+        mockEnvironment.Setup(e => e.GetEnvironmentVariable("AWS_REGION")).Returns("us-east-1");
+        var attribute = new CIConditionAttribute(ConditionMode.Include, mockEnvironment.Object);
+
+        // Act & Assert
+        attribute.ShouldRun.Should().BeTrue();
     }
 
     public void ShouldRun_IncludeMode_WhenInCI_GoogleCloudBuild_ReturnsTrue()
     {
-        // Arrange - Set Google Cloud Build environment
-        ClearCIEnvironmentVariables();
-        Environment.SetEnvironmentVariable("BUILD_ID", "abc-123-def-456");
-        Environment.SetEnvironmentVariable("PROJECT_ID", "my-project");
-        var attribute = new CIConditionAttribute(ConditionMode.Include);
-
-        try
-        {
-            // Act & Assert
-            Verify(attribute.ShouldRun);
-        }
-        finally
-        {
-            Environment.SetEnvironmentVariable("BUILD_ID", null);
-            Environment.SetEnvironmentVariable("PROJECT_ID", null);
-        }
+        // Arrange
+        var mockEnvironment = new Mock<IEnvironment>();
+        mockEnvironment.Setup(e => e.GetEnvironmentVariable("BUILD_ID")).Returns("abc-123-def-456");
+        mockEnvironment.Setup(e => e.GetEnvironmentVariable("PROJECT_ID")).Returns("my-project");
+        var attribute = new CIConditionAttribute(ConditionMode.Include, mockEnvironment.Object);
+
+        // Act & Assert
+        attribute.ShouldRun.Should().BeTrue();
     }
 
     public void ShouldRun_IncludeMode_WhenInCI_JetBrainsSpace_ReturnsTrue()
     {
-        // Arrange - Set JetBrains Space environment
-        ClearCIEnvironmentVariables();
-        Environment.SetEnvironmentVariable("JB_SPACE_API_URL", "https://mycompany.jetbrains.space");
-        var attribute = new CIConditionAttribute(ConditionMode.Include);
-
-        try
-        {
-            // Act & Assert
-            Verify(attribute.ShouldRun);
-        }
-        finally
-        {
-            Environment.SetEnvironmentVariable("JB_SPACE_API_URL", null);
-        }
+        // Arrange
+        var mockEnvironment = new Mock<IEnvironment>();
+        mockEnvironment.Setup(e => e.GetEnvironmentVariable("JB_SPACE_API_URL")).Returns("https://mycompany.jetbrains.space");
+        var attribute = new CIConditionAttribute(ConditionMode.Include, mockEnvironment.Object);
+
+        // Act & Assert
+        attribute.ShouldRun.Should().BeTrue();
     }
 
     public void ShouldRun_Jenkins_RequiresBothVariables()
     {
-        // Arrange - Set only one Jenkins variable
-        ClearCIEnvironmentVariables();
-        Environment.SetEnvironmentVariable("BUILD_ID", "123");
-        // BUILD_URL not set
-        var attribute = new CIConditionAttribute(ConditionMode.Include);
-
-        try
-        {
-            // Act & Assert - Should not detect as CI since both variables are required
-            Verify(!attribute.ShouldRun);
-        }
-        finally
-        {
-            Environment.SetEnvironmentVariable("BUILD_ID", null);
-        }
+        // Arrange
+        var mockEnvironment = new Mock<IEnvironment>();
+        mockEnvironment.Setup(e => e.GetEnvironmentVariable("BUILD_ID")).Returns("123");
+        // BUILD_URL not set - should return null by default
+        var attribute = new CIConditionAttribute(ConditionMode.Include, mockEnvironment.Object);
+
+        // Act & Assert - Should not detect as CI since both variables are required
+        attribute.ShouldRun.Should().BeFalse();
     }
 
     public void ShouldRun_AWSCodeBuild_RequiresBothVariables()
     {
-        // Arrange - Set only one AWS CodeBuild variable
-        ClearCIEnvironmentVariables();
-        Environment.SetEnvironmentVariable("CODEBUILD_BUILD_ID", "codebuild-demo-project:b1e6661e-e4f2-4156-9ab9-82a19EXAMPLE");
-        // AWS_REGION not set
-        var attribute = new CIConditionAttribute(ConditionMode.Include);
-
-        try
-        {
-            // Act & Assert - Should not detect as CI since both variables are required
-            Verify(!attribute.ShouldRun);
-        }
-        finally
-        {
-            Environment.SetEnvironmentVariable("CODEBUILD_BUILD_ID", null);
-        }
+        // Arrange
+        var mockEnvironment = new Mock<IEnvironment>();
+        mockEnvironment.Setup(e => e.GetEnvironmentVariable("CODEBUILD_BUILD_ID")).Returns("codebuild-demo-project:b1e6661e-e4f2-4156-9ab9-82a19EXAMPLE");
+        // AWS_REGION not set - should return null by default
+        var attribute = new CIConditionAttribute(ConditionMode.Include, mockEnvironment.Object);
+
+        // Act & Assert - Should not detect as CI since both variables are required
+        attribute.ShouldRun.Should().BeFalse();
     }
 
     public void ShouldRun_GoogleCloudBuild_RequiresBothVariables()
     {
-        // Arrange - Set only one Google Cloud Build variable
-        ClearCIEnvironmentVariables();
-        Environment.SetEnvironmentVariable("BUILD_ID", "abc-123-def-456");
-        // PROJECT_ID not set
-        var attribute = new CIConditionAttribute(ConditionMode.Include);
-
-        try
-        {
-            // Act & Assert - Should not detect as CI since both variables are required
-            Verify(!attribute.ShouldRun);
-        }
-        finally
-        {
-            Environment.SetEnvironmentVariable("BUILD_ID", null);
-        }
+        // Arrange
+        var mockEnvironment = new Mock<IEnvironment>();
+        mockEnvironment.Setup(e => e.GetEnvironmentVariable("BUILD_ID")).Returns("abc-123-def-456");
+        // PROJECT_ID not set - should return null by default
+        var attribute = new CIConditionAttribute(ConditionMode.Include, mockEnvironment.Object);
+
+        // Act & Assert - Should not detect as CI since both variables are required
+        attribute.ShouldRun.Should().BeFalse();
     }
 
     public void ShouldRun_BooleanVariable_RequiresTrueValue()
     {
-        // Arrange - Set CI variable to false
-        ClearCIEnvironmentVariables();
-        Environment.SetEnvironmentVariable("CI", "false");
-        var attribute = new CIConditionAttribute(ConditionMode.Include);
-
-        try
-        {
-            // Act & Assert - Should not detect as CI since value is false
-            Verify(!attribute.ShouldRun);
-        }
-        finally
-        {
-            Environment.SetEnvironmentVariable("CI", null);
-        }
+        // Arrange
+        var mockEnvironment = new Mock<IEnvironment>();
+        mockEnvironment.Setup(e => e.GetEnvironmentVariable("CI")).Returns("false");
+        var attribute = new CIConditionAttribute(ConditionMode.Include, mockEnvironment.Object);
+
+        // Act & Assert - Should not detect as CI since value is false
+        attribute.ShouldRun.Should().BeFalse();
     }
 
     public void ShouldRun_BooleanVariable_RequiresValidBooleanValue()
     {
-        // Arrange - Set CI variable to invalid boolean
-        ClearCIEnvironmentVariables();
-        Environment.SetEnvironmentVariable("CI", "invalid");
-        var attribute = new CIConditionAttribute(ConditionMode.Include);
-
-        try
-        {
-            // Act & Assert - Should not detect as CI since value is not a valid boolean
-            Verify(!attribute.ShouldRun);
-        }
-        finally
-        {
-            Environment.SetEnvironmentVariable("CI", null);
-        }
-    }
+        // Arrange
+        var mockEnvironment = new Mock<IEnvironment>();
+        mockEnvironment.Setup(e => e.GetEnvironmentVariable("CI")).Returns("invalid");
+        var attribute = new CIConditionAttribute(ConditionMode.Include, mockEnvironment.Object);
 
-    /// <summary>
-    /// Helper method to clear all known CI environment variables to ensure clean test state.
-    /// </summary>
-    private static void ClearCIEnvironmentVariables()
-    {
-        // Boolean variables
-        Environment.SetEnvironmentVariable("TF_BUILD", null);
-        Environment.SetEnvironmentVariable("GITHUB_ACTIONS", null);
-        Environment.SetEnvironmentVariable("APPVEYOR", null);
-        Environment.SetEnvironmentVariable("CI", null);
-        Environment.SetEnvironmentVariable("TRAVIS", null);
-        Environment.SetEnvironmentVariable("CIRCLECI", null);
-
-        // If-non-null variables
-        Environment.SetEnvironmentVariable("TEAMCITY_VERSION", null);
-        Environment.SetEnvironmentVariable("JB_SPACE_API_URL", null);
-
-        // All-not-null variables
-        Environment.SetEnvironmentVariable("CODEBUILD_BUILD_ID", null);
-        Environment.SetEnvironmentVariable("AWS_REGION", null);
-        Environment.SetEnvironmentVariable("BUILD_ID", null);
-        Environment.SetEnvironmentVariable("BUILD_URL", null);
-        Environment.SetEnvironmentVariable("PROJECT_ID", null);
+        // Act & Assert - Should not detect as CI since value is not a valid boolean
+        attribute.ShouldRun.Should().BeFalse();
     }
 }

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR description accurately describes the implementation of CIConditionAttribute with comprehensive CI detection logic matching the documented CI systems and follows existing patterns as stated.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Implementation matches the description: the attribute correctly inherits from ConditionBaseAttribute, implements all mentioned CI detection mechanisms, includes thorough unit tests, and updates PublicAPI files as described.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR description accurately reflects the code implementation with comprehensive CI detection, proper inheritance pattern, and extensive test coverage.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
