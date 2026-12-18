# PR Annotation: 3094488685

## 📊 PR Metadata

- **PR ID:** 3094488685
- **PR Number:** #9527
- **Agent:** GitHub Copilot
- **Task Type:** Refactor
- **GitHub URL:** https://github.com/dotnet/aspire/pull/9527

## 📈 Code Change Statistics

- **Files Changed:** 70
  - Source files: 0
  - Test files: 70
  - Doc files: 0
  - Config files: 0
- **Lines:** +3208 / -3232 (total churn: 6440)
- **File types:** .bicep:56|.cs:14

---

## 📝 PR Title

```
Split Azure tests by resource in Aspire.Hosting.Azure.Tests
```

## 📄 PR Description (Body)

```
Working on splitting Azure tests by resource in Aspire.Hosting.Azure.Tests

- [x] Create needed test class files if they don't exist:
  - [x] AzureAppConfigurationExtensionsTests.cs
  - [x] AzureApplicationInsightsExtensionsTests.cs
  - [x] AzureLogAnalyticsWorkspaceExtensionsTests.cs
  - [x] AzureInfrastructureExtensionsTests.cs
  - [x] AzureOpenAIExtensionsTests.cs
  - [x] AzureSearchExtensionsTests.cs

- [x] Move CosmosDB specific tests from AzureBicepResourceTests.cs to AzureCosmosDBExtensionsTests.cs:
  - [x] AddAzureCosmosDBEmulator
  - [x] AddAzureCosmosDB_WithAccessKeyAuthentication_NoKeyVaultWithEmulator 
  - [x] AddAzureCosmosDBViaRunMode_WithAccessKeyAuthentication
  - [x] AddAzureCosmosDBViaRunMode_NoAccessKeyAuthentication
  - [x] AddAzureCosmosDBViaPublishMode_WithAccessKeyAuthentication
  - [x] AddAzureCosmosDBViaPublishMode_NoAccessKeyAuthentication

- [x] Move SQL Database specific tests to AzureSqlExtensionsTests.cs:
  - [x] AsAzureSqlDatabaseViaRunMode
  - [x] AsAzureSqlDatabaseViaPublishMode

- [x] Move PostgreSQL specific tests to AzurePostgresExtensionsTests.cs:
  - [x] AsAzurePostgresFlexibleServerViaRunMode
  - [x] AsAzurePostgresFlexibleServerViaPublishMode
  - [x] PublishAsAzurePostgresFlexibleServer
  - [x] PublishAsAzurePostgresFlexibleServerNoUserPassParams

- [x] Move Service Bus specific tests to AzureServiceBusExtensionsTests.cs:
  - [x] AddAzureServiceBus

- [x] Move WebPubSub specific tests to AzureWebPubSubExtensionsTests.cs:
  - [x] AddDefaultAzureWebPubSub
  - [x] AddAzureWebPubSubWithParameters

- [x] Move Storage specific tests to AzureStorageExtensionsTests.cs:
  - [x] AddAzureStorageEmulator
  - [x] AddAzureStorageViaRunMode
  - [x] AddAzureStorageViaRunModeAllowSharedKeyAccessOverridesDefaultFalse
  - [x] AddAzureStorageViaPublishMode
  - [x] AddAzureStorageViaPublishModeEnableAllowSharedKeyAccessOverridesDefaultFalse

- [x] Move Redis specific tests to AzureRedisExtensionsTests.cs:
  - [x] PublishAsRedisPublishesRedisAsAzureRedisInfrastructure

- [x] Move infrastructure tests to new AzureInfrastructureExtensionsTests.cs:
  - [x] AddAzureInfrastructureGeneratesCorrectManifestEntry
  - [x] AssignParameterPopulatesParametersEverywhere
  - [x] AssignParameterWithSpecifiedNamePopulatesParametersEverywhere

- [x] Move AppConfiguration tests to new AzureAppConfigurationExtensionsTests.cs:
  - [x] AddAzureAppConfiguration

- [x] Move ApplicationInsights tests to new AzureApplicationInsightsExtensionsTests.cs:
  - [x] AddApplicationInsightsWithoutExplicitLawGetsDefaultLawParameterInPublishMode
  - [x] AddApplicationInsightsWithoutExplicitLawGetsDefaultLawParameterInRunMode
  - [x] AddApplicationInsightsWithExplicitLawArgumentDoesntGetDefaultParameter
  - [x] WithReferenceAppInsightsSetsEnvironmentVariable

- [x] Move LogAnalyticsWorkspace tests to new AzureLogAnalyticsWorkspaceExtensionsTests.cs:
  - [x] AddLogAnalyticsWorkspace

- [x] Move Search tests to new AzureSearchExtensionsTests.cs:
  - [x] AddAzureSearch

- [x] Move OpenAI tests to new AzureOpenAIExtensionsTests.cs:
  - [x] AddAzureOpenAI

- [ ] Clean up imports across all files
- [ ] Update AzureBicepResourceTests.cs to only contain general Bicep tests
- [ ] Validate that all tests still pass

Fixes #9526.

---

💡 You can make Copilot smarter by setting up custom instructions, customizing its development environment and configuring Model Context Protocol (MCP) servers. Learn more [Copilot coding agent tips](https://gh.io/copilot-coding-agent-tips) in the docs.
```

---

## 📁 Files Changed

tests/Aspire.Hosting.Azure.Tests/AzureAppConfigurationExtensionsTests.cs|tests/Aspire.Hosting.Azure.Tests/AzureApplicationInsightsExtensionsTests.cs|tests/Aspire.Hosting.Azure.Tests/AzureBicepResourceTests.cs|tests/Aspire.Hosting.Azure.Tests/AzureCosmosDBExtensionsTests.cs|tests/Aspire.Hosting.Azure.Tests/AzureInfrastructureExtensionsTests.cs|tests/Aspire.Hosting.Azure.Tests/AzureLogAnalyticsWorkspaceExtensionsTests.cs|tests/Aspire.Hosting.Azure.Tests/AzureOpenAIExtensionsTests.cs|tests/Aspire.Hosting.Azure.Tests/AzurePostgresExtensionsTests.cs|tests/Aspire.Hosting.Azure.Tests/AzureRedisExtensionsTests.cs|tests/Aspire.Hosting.Azure.Tests/AzureSearchExtensionsTests.cs|tests/Aspire.Hosting.Azure.Tests/AzureServiceBusExtensionsTests.cs|tests/Aspire.Hosting.Azure.Tests/AzureSqlExtensionsTests.cs|tests/Aspire.Hosting.Azure.Tests/AzureStorageExtensionsTests.cs|tests/Aspire.Hosting.Azure.Tests/AzureWebPubSubExtensionsTests.cs|tests/Aspire.Hosting.Azure.Tests/Snapshots/AzureApplicationInsightsExtensionsTests.AddApplicationInsightsWithExplicitLawArgumentDoesntGetDefaultParameter.verified.bicep|tests/Aspire.Hosting.Azure.Tests/Snapshots/AzureApplicationInsightsExtensionsTests.AddApplicationInsightsWithoutExplicitLawGetsDefaultLawParameterInPublishMode.verified.bicep|tests/Aspire.Hosting.Azure.Tests/Snapshots/AzureApplicationInsightsExtensionsTests.AddApplicationInsightsWithoutExplicitLawGetsDefaultLawParameterInRunMode.verified.bicep|tests/Aspire.Hosting.Azure.Tests/Snapshots/AzureCosmosDBExtensionsTests.AddAzureCosmosDBViaPublishMode_NoAccessKeyAuthentication.verified.bicep|tests/Aspire.Hosting.Azure.Tests/Snapshots/AzureCosmosDBExtensionsTests.AddAzureCosmosDBViaPublishMode_WithAccessKeyAuthentication_kvName=mykeyvault.verified.bicep|tests/Aspire.Hosting.Azure.Tests/Snapshots/AzureCosmosDBExtensionsTests.AddAzureCosmosDBViaPublishMode_WithAccessKeyAuthentication_kvName=null.verified.bicep|tests/Aspire.Hosting.Azure.Tests/Snapshots/AzureCosmosDBExtensionsTests.AddAzureCosmosDBViaRunMode_NoAccessKeyAuthentication.verified.bicep|tests/Aspire.Hosting.Azure.Tests/Snapshots/AzureCosmosDBExtensionsTests.AddAzureCosmosDBViaRunMode_WithAccessKeyAuthentication_kvName=mykeyvault.verified.bicep|tests/Aspire.Hosting.Azure.Tests/Snapshots/AzureCosmosDBExtensionsTests.AddAzureCosmosDBViaRunMode_WithAccessKeyAuthentication_kvName=null.verified.bicep|tests/Aspire.Hosting.Azure.Tests/Snapshots/AzureLogAnalyticsWorkspaceExtensionsTests.AddLogAnalyticsWorkspace.verified.bicep|tests/Aspire.Hosting.Azure.Tests/Snapshots/AzureOpenAIExtensionsTests.AddAzureOpenAI_overrideLocalAuthDefault=False_useObsoleteApis=False.verified.bicep|tests/Aspire.Hosting.Azure.Tests/Snapshots/AzureOpenAIExtensionsTests.AddAzureOpenAI_overrideLocalAuthDefault=False_useObsoleteApis=True.verified.bicep|tests/Aspire.Hosting.Azure.Tests/Snapshots/AzureOpenAIExtensionsTests.AddAzureOpenAI_overrideLocalAuthDefault=True_useObsoleteApis=False.verified.bicep|tests/Aspire.Hosting.Azure.Tests/Snapshots/AzureOpenAIExtensionsTests.AddAzureOpenAI_overrideLocalAuthDefault=True_useObsoleteApis=True.verified.bicep|tests/Aspire.Hosting.Azure.Tests/Snapshots/AzurePostgresExtensionsTests.AsAzurePostgresFlexibleServerViaPublishMode.verified.bicep|tests/Aspire.Hosting.Azure.Tests/Snapshots/AzurePostgresExtensionsTests.AsAzurePostgresFlexibleServerViaRunMode.verified.bicep|tests/Aspire.Hosting.Azure.Tests/Snapshots/AzureRedisExtensionsTests.PublishAsRedisPublishesRedisAsAzureRedisInfrastructure.verified.bicep|tests/Aspire.Hosting.Azure.Tests/Snapshots/AzureSearchExtensionsTests.AddAzureSearch.verified.bicep|tests/Aspire.Hosting.Azure.Tests/Snapshots/AzureServiceBusExtensionsTests.AddAzureServiceBus_useObsoleteMethods=False.verified.bicep|tests/Aspire.Hosting.Azure.Tests/Snapshots/AzureServiceBusExtensionsTests.AddAzureServiceBus_useObsoleteMethods=True.verified.bicep|tests/Aspire.Hosting.Azure.Tests/Snapshots/AzureSqlExtensionsTests.AsAzureSqlDatabaseViaPublishMode.verified.bicep|tests/Aspire.Hosting.Azure.Tests/Snapshots/AzureSqlExtensionsTests.AsAzureSqlDatabaseViaRunMode.verified.bicep|tests/Aspire.Hosting.Azure.Tests/Snapshots/AzureStorageExtensionsTests.AddAzureStorageViaPublishMode.verified.bicep|tests/Aspire.Hosting.Azure.Tests/Snapshots/AzureStorageExtensionsTests.AddAzureStorageViaPublishModeEnableAllowSharedKeyAccessOverridesDefaultFalse.verified.bicep|tests/Aspire.Hosting.Azure.Tests/Snapshots/AzureStorageExtensionsTests.AddAzureStorageViaRunMode.verified.bicep|tests/Aspire.Hosting.Azure.Tests/Snapshots/AzureStorageExtensionsTests.AddAzureStorageViaRunModeAllowSharedKeyAccessOverridesDefaultFalse.verified.bicep|tests/Aspire.Hosting.Azure.Tests/Snapshots/AzureWebPubSubExtensionsTests.AddAzureWebPubSubWithParameters.verified.bicep|tests/Aspire.Hosting.Azure.Tests/Snapshots/AzureWebPubSubExtensionsTests.AddDefaultAzureWebPubSub.verified.bicep|tests/Aspire.Hosting.Azure.Tests/Snapshots/AzureBicepResourceTests.AddApplicationInsightsWithExplicitLawArgumentDoesntGetDefaultParameter.verified.bicep|tests/Aspire.Hosting.Azure.Tests/Snapshots/AzureBicepResourceTests.AddApplicationInsightsWithoutExplicitLawGetsDefaultLawParameterInPublishMode.verified.bicep|tests/Aspire.Hosting.Azure.Tests/Snapshots/AzureBicepResourceTests.AddApplicationInsightsWithoutExplicitLawGetsDefaultLawParameterInRunMode.verified.bicep|tests/Aspire.Hosting.Azure.Tests/Snapshots/AzureBicepResourceTests.AddAzureCosmosDBViaPublishMode_NoAccessKeyAuthentication.verified.bicep|tests/Aspire.Hosting.Azure.Tests/Snapshots/AzureBicepResourceTests.AddAzureCosmosDBViaPublishMode_WithAccessKeyAuthentication_kvName=mykeyvault.verified.bicep|tests/Aspire.Hosting.Azure.Tests/Snapshots/AzureBicepResourceTests.AddAzureCosmosDBViaPublishMode_WithAccessKeyAuthentication_kvName=null.verified.bicep|tests/Aspire.Hosting.Azure.Tests/Snapshots/AzureBicepResourceTests.AddAzureCosmosDBViaRunMode_NoAccessKeyAuthentication.verified.bicep|tests/Aspire.Hosting.Azure.Tests/Snapshots/AzureBicepResourceTests.AddAzureCosmosDBViaRunMode_WithAccessKeyAuthentication_kvName=mykeyvault.verified.bicep|tests/Aspire.Hosting.Azure.Tests/Snapshots/AzureBicepResourceTests.AddAzureCosmosDBViaRunMode_WithAccessKeyAuthentication_kvName=null.verified.bicep|tests/Aspire.Hosting.Azure.Tests/Snapshots/AzureBicepResourceTests.AddAzureOpenAI_overrideLocalAuthDefault=False_useObsoleteApis=False.verified.bicep|tests/Aspire.Hosting.Azure.Tests/Snapshots/AzureBicepResourceTests.AddAzureOpenAI_overrideLocalAuthDefault=False_useObsoleteApis=True.verified.bicep|tests/Aspire.Hosting.Azure.Tests/Snapshots/AzureBicepResourceTests.AddAzureOpenAI_overrideLocalAuthDefault=True_useObsoleteApis=False.verified.bicep|tests/Aspire.Hosting.Azure.Tests/Snapshots/AzureBicepResourceTests.AddAzureOpenAI_overrideLocalAuthDefault=True_useObsoleteApis=True.verified.bicep|tests/Aspire.Hosting.Azure.Tests/Snapshots/AzureBicepResourceTests.AddAzureSearch.verified.bicep|tests/Aspire.Hosting.Azure.Tests/Snapshots/AzureBicepResourceTests.AddAzureServiceBus_useObsoleteMethods=False.verified.bicep|tests/Aspire.Hosting.Azure.Tests/Snapshots/AzureBicepResourceTests.AddAzureServiceBus_useObsoleteMethods=True.verified.bicep|tests/Aspire.Hosting.Azure.Tests/Snapshots/AzureBicepResourceTests.AddAzureStorageViaPublishMode.verified.bicep|tests/Aspire.Hosting.Azure.Tests/Snapshots/AzureBicepResourceTests.AddAzureStorageViaPublishModeEnableAllowSharedKeyAccessOverridesDefaultFalse.verified.bicep|tests/Aspire.Hosting.Azure.Tests/Snapshots/AzureBicepResourceTests.AddAzureStorageViaRunMode.verified.bicep|tests/Aspire.Hosting.Azure.Tests/Snapshots/AzureBicepResourceTests.AddAzureStorageViaRunModeAllowSharedKeyAccessOverridesDefaultFalse.verified.bicep|tests/Aspire.Hosting.Azure.Tests/Snapshots/AzureBicepResourceTests.AddAzureWebPubSubWithParameters.verified.bicep|tests/Aspire.Hosting.Azure.Tests/Snapshots/AzureBicepResourceTests.AddDefaultAzureWebPubSub.verified.bicep|tests/Aspire.Hosting.Azure.Tests/Snapshots/AzureBicepResourceTests.AddLogAnalyticsWorkspace.verified.bicep|tests/Aspire.Hosting.Azure.Tests/Snapshots/AzureBicepResourceTests.AsAzurePostgresFlexibleServerViaPublishMode.verified.bicep|tests/Aspire.Hosting.Azure.Tests/Snapshots/AzureBicepResourceTests.AsAzurePostgresFlexibleServerViaRunMode.verified.bicep|tests/Aspire.Hosting.Azure.Tests/Snapshots/AzureBicepResourceTests.AsAzureSqlDatabaseViaPublishMode.verified.bicep|tests/Aspire.Hosting.Azure.Tests/Snapshots/AzureBicepResourceTests.AsAzureSqlDatabaseViaRunMode.verified.bicep|tests/Aspire.Hosting.Azure.Tests/Snapshots/AzureBicepResourceTests.PublishAsRedisPublishesRedisAsAzureRedisInfrastructure.verified.bicep

---

## 🔧 Code Patches (Full Diffs)

@@ -0,0 +1,93 @@
+// Licensed to the .NET Foundation under one or more agreements.
+// The .NET Foundation licenses this file to you under the MIT license.
+
+using Aspire.Hosting.ApplicationModel;
+using Aspire.Hosting.Utils;
+using Microsoft.Extensions.DependencyInjection;
+using static Aspire.Hosting.Utils.AzureManifestUtils;
+
+namespace Aspire.Hosting.Azure.Tests;
+
+public class AzureAppConfigurationExtensionsTests(ITestOutputHelper output)
+{
+    [Fact]
+    public async Task AddAzureAppConfiguration()
+    {
+        using var builder = TestDistributedApplicationBuilder.Create();
+
+        var appConfig = builder.AddAzureAppConfiguration("appConfig");
+        appConfig.Resource.Outputs["appConfigEndpoint"] = "https://myendpoint";
+        Assert.Equal("https://myendpoint", await appConfig.Resource.ConnectionStringExpression.GetValueAsync(default));
+
+        using var app = builder.Build();
+        var model = app.Services.GetRequiredService<DistributedApplicationModel>();
+        var manifest = await GetManifestWithBicep(model, appConfig.Resource);
+
+        var connectionStringResource = (IResourceWithConnectionString)appConfig.Resource;
+
+        Assert.Equal("https://myendpoint", await connectionStringResource.GetConnectionStringAsync());
+
+        var expectedManifest = """
+            {
+              "type": "azure.bicep.v0",
+              "connectionString": "{appConfig.outputs.appConfigEndpoint}",
+              "path": "appConfig.module.bicep"
+            }
+            """;
+        Assert.Equal(expectedManifest, manifest.ManifestNode.ToString());
+
+        var expectedBicep = """
+            @description('The location for the resource(s) to be deployed.')
+            param location string = resourceGroup().location
+
+            resource appConfig 'Microsoft.AppConfiguration/configurationStores@2024-05-01' = {
+              name: take('appConfig-${uniqueString(resourceGroup().id)}', 50)
+              location: location
+              properties: {
+                disableLocalAuth: true
+              }
+              sku: {
+                name: 'standard'
+              }
+              tags: {
+                'aspire-resource-name': 'appConfig'
+              }
+            }
+
+            output appConfigEndpoint string = appConfig.properties.endpoint
+
+            output name string = appConfig.name
+            """;
+        output.WriteLine(manifest.BicepText);
+        Assert.Equal(expectedBicep, manifest.BicepText);
+
+        var appConfigRoles = Assert.Single(model.Resources.OfType<AzureProvisioningResource>(), r => r.Name == "appConfig-roles");
+        var appConfigRolesManifest = await GetManifestWithBicep(appConfigRoles, skipPreparer: true);
+        expectedBicep = """
+            @description('The location for the resource(s) to be deployed.')
+            param location string = resourceGroup().location
+
+            param appconfig_outputs_name string
+
+            param principalType string
+
+            param principalId string
+
+            resource appConfig 'Microsoft.AppConfiguration/configurationStores@2024-05-01' existing = {
+              name: appconfig_outputs_name
+            }
+
+            resource appConfig_AppConfigurationDataOwner 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
+              name: guid(appConfig.id, principalId, subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '5ae67dd6-50cb-40e7-96ff-dc2bfa4b606b'))
+              properties: {
+                principalId: principalId
+                roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '5ae67dd6-50cb-40e7-96ff-dc2bfa4b606b')
+                principalType: principalType
+              }
+              scope: appConfig
+            }
+            """;
+        output.WriteLine(appConfigRolesManifest.BicepText);
+        Assert.Equal(expectedBicep, appConfigRolesManifest.BicepText);
+    }
+}
\ No newline at end of file
---FILE---
@@ -0,0 +1,125 @@
+// Licensed to the .NET Foundation under one or more agreements.
+// The .NET Foundation licenses this file to you under the MIT license.
+
+using Aspire.Hosting.ApplicationModel;
+using Aspire.Hosting.Tests.Utils;
+using Aspire.Hosting.Utils;
+
+namespace Aspire.Hosting.Azure.Tests;
+
+public class AzureApplicationInsightsExtensionsTests
+{
+    [Fact]
+    public async Task AddApplicationInsightsWithoutExplicitLawGetsDefaultLawParameterInPublishMode()
+    {
+        using var builder = TestDistributedApplicationBuilder.Create(DistributedApplicationOperation.Publish);
+
+        var appInsights = builder.AddAzureApplicationInsights("appInsights");
+
+        appInsights.Resource.Outputs["appInsightsConnectionString"] = "myinstrumentationkey";
+
+        var connectionStringResource = (IResourceWithConnectionString)appInsights.Resource;
+
+        Assert.Equal("appInsights", appInsights.Resource.Name);
+        Assert.Equal("myinstrumentationkey", await connectionStringResource.GetConnectionStringAsync());
+        Assert.Equal("{appInsights.outputs.appInsightsConnectionString}", appInsights.Resource.ConnectionStringExpression.ValueExpression);
+
+        var appInsightsManifest = await AzureManifestUtils.GetManifestWithBicep(appInsights.Resource);
+        var expectedManifest = """
+           {
+             "type": "azure.bicep.v0",
+             "connectionString": "{appInsights.outputs.appInsightsConnectionString}",
+             "path": "appInsights.module.bicep",
+             "params": {
+               "logAnalyticsWorkspaceId": ""
+             }
+           }
+           """;
+        Assert.Equal(expectedManifest, appInsightsManifest.ManifestNode.ToString());
+
+        await Verify(appInsightsManifest.BicepText, extension: "bicep");
+    }
+
+    [Fact]
+    public async Task AddApplicationInsightsWithoutExplicitLawGetsDefaultLawParameterInRunMode()
+    {
+        using var builder = TestDistributedApplicationBuilder.Create();
+
+        var appInsights = builder.AddAzureApplicationInsights("appInsights");
+
+        appInsights.Resource.Outputs["appInsightsConnectionString"] = "myinstrumentationkey";
+
+        var connectionStringResource = (IResourceWithConnectionString)appInsights.Resource;
+
+        Assert.Equal("appInsights", appInsights.Resource.Name);
+        Assert.Equal("myinstrumentationkey", await connectionStringResource.GetConnectionStringAsync());
+        Assert.Equal("{appInsights.outputs.appInsightsConnectionString}", appInsights.Resource.ConnectionStringExpression.ValueExpression);
+
+        var appInsightsManifest = await AzureManifestUtils.GetManifestWithBicep(appInsights.Resource);
+        var expectedManifest = """
+           {
+             "type": "azure.bicep.v0",
+             "connectionString": "{appInsights.outputs.appInsightsConnectionString}",
+             "path": "appInsights.module.bicep"
+           }
+           """;
+        Assert.Equal(expectedManifest, appInsightsManifest.ManifestNode.ToString());
+
+        await Verify(appInsightsManifest.BicepText, extension: "bicep");
+    }
+
+    [Fact]
+    public async Task AddApplicationInsightsWithExplicitLawArgumentDoesntGetDefaultParameter()
+    {
+        using var builder = TestDistributedApplicationBuilder.Create();
+
+        var law = builder.AddAzureLogAnalyticsWorkspace("mylaw");
+        var appInsights = builder.AddAzureApplicationInsights("appInsights", law);
+
+        appInsights.Resource.Outputs["appInsightsConnectionString"] = "myinstrumentationkey";
+
+        var connectionStringResource = (IResourceWithConnectionString)appInsights.Resource;
+
+        Assert.Equal("appInsights", appInsights.Resource.Name);
+        Assert.Equal("myinstrumentationkey", await connectionStringResource.GetConnectionStringAsync());
+        Assert.Equal("{appInsights.outputs.appInsightsConnectionString}", appInsights.Resource.ConnectionStringExpression.ValueExpression);
+
+        var appInsightsManifest = await AzureManifestUtils.GetManifestWithBicep(appInsights.Resource);
+        var expectedManifest = """
+           {
+             "type": "azure.bicep.v0",
+             "connectionString": "{appInsights.outputs.appInsightsConnectionString}",
+             "path": "appInsights.module.bicep",
+             "params": {
+               "logAnalyticsWorkspaceId": "{mylaw.outputs.logAnalyticsWorkspaceId}"
+             }
+           }
+           """;
+        Assert.Equal(expectedManifest, appInsightsManifest.ManifestNode.ToString());
+
+        await Verify(appInsightsManifest.BicepText, extension: "bicep");            
+    }
+
+    [Fact]
+    public async Task WithReferenceAppInsightsSetsEnvironmentVariable()
+    {
+        using var builder = TestDistributedApplicationBuilder.Create();
+
+        var appInsights = builder.AddAzureApplicationInsights("ai");
+
+        appInsights.Resource.Outputs["appInsightsConnectionString"] = "myinstrumentationkey";
+
+        var serviceA = builder.AddProject<ProjectA>("serviceA", o => o.ExcludeLaunchProfile = true)
+            .WithReference(appInsights);
+
+        var config = await EnvironmentVariableEvaluator.GetEnvironmentVariablesAsync(serviceA.Resource, DistributedApplicationOperation.Run, TestServiceProvider.Instance);
+
+        Assert.True(config.ContainsKey("APPLICATIONINSIGHTS_CONNECTION_STRING"));
+        Assert.Equal("myinstrumentationkey", config["APPLICATIONINSIGHTS_CONNECTION_STRING"]);
+    }
+
+    private sealed class ProjectA : IProjectMetadata
+    {
+        public string ProjectPath => "projectA";
+    }
+}
\ No newline at end of file
---FILE---
@@ -1,27 +1,17 @@
 // Licensed to the .NET Foundation under one or more agreements.
 // The .NET Foundation licenses this file to you under the MIT license.
 
-using System.Net.Sockets;
-using System.Runtime.CompilerServices;
 using System.Text.Json.Nodes;
 using Aspire.Hosting.ApplicationModel;
 using Aspire.Hosting.Lifecycle;
-using Aspire.Hosting.Tests.Utils;
 using Aspire.Hosting.Utils;
 using Azure.Provisioning;
-using Azure.Provisioning.CognitiveServices;
-using Azure.Provisioning.CosmosDB;
-using Azure.Provisioning.Expressions;
-using Azure.Provisioning.KeyVault;
 using Azure.Provisioning.Roles;
-using Azure.Provisioning.Search;
-using Azure.Provisioning.Storage;
 using Microsoft.Extensions.DependencyInjection;
-using static Aspire.Hosting.Utils.AzureManifestUtils;
 
 namespace Aspire.Hosting.Azure.Tests;
 
-public class AzureBicepResourceTests(ITestOutputHelper output)
+public class AzureBicepResourceTests
 {
     [Fact]
     public void AddBicepResource()
@@ -219,1762 +209,4 @@ public async Task AssertManifestLayout()
 
         Assert.Equal(expectedManifest, manifest.ToString());
     }
-
-    [Fact]
-    public async Task AddAzureCosmosDBEmulator()
-    {
-        using var builder = TestDistributedApplicationBuilder.Create();
-
-        var cosmos = builder.AddAzureCosmosDB("cosmos").RunAsEmulator(e =>
-        {
-            e.WithEndpoint("emulator", e => e.AllocatedEndpoint = new(e, "localost", 10001));
-        });
-
-        Assert.True(cosmos.Resource.IsContainer());
-
-        var csExpr = cosmos.Resource.ConnectionStringExpression;
-        var cs = await csExpr.GetValueAsync(CancellationToken.None);
-
-        var prefix = "AccountKey=C2y6yDjf5/R+ob0N8A7Cgv30VRDJIWEHLM+4QDU5DE2nQ9nDuVTqobD4b8mGGyPMbIZnqyMsEcaGQy67XIw/Jw==;AccountEndpoint=";
-        Assert.Equal(prefix + "https://{cosmos.bindings.emulator.host}:{cosmos.bindings.emulator.port};DisableServerCertificateValidation=True;", csExpr.ValueExpression);
-        Assert.Equal(prefix + "https://127.0.0.1:10001;DisableServerCertificateValidation=True;", cs);
-        Assert.Equal(cs, await ((IResourceWithConnectionString)cosmos.Resource).GetConnectionStringAsync());
-    }
-
-    [Fact]
-    public async Task AddAzureCosmosDB_WithAccessKeyAuthentication_NoKeyVaultWithEmulator()
-    {
-        using var builder = TestDistributedApplicationBuilder.Create();
-
-        builder.AddAzureCosmosDB("cosmos").WithAccessKeyAuthentication().RunAsEmulator();
-
-#pragma warning disable ASPIRECOSMOSDB001
-        builder.AddAzureCosmosDB("cosmos2").WithAccessKeyAuthentication().RunAsPreviewEmulator();
-#pragma warning restore ASPIRECOSMOSDB001
-
-        var app = builder.Build();
-        var model = app.Services.GetRequiredService<DistributedApplicationModel>();
-        await ExecuteBeforeStartHooksAsync(app, CancellationToken.None);
-
-        Assert.Empty(model.Resources.OfType<AzureKeyVaultResource>());
-    }
-
-    [Theory]
-    [InlineData(null)]
-    [InlineData("mykeyvault")]
-    public async Task AddAzureCosmosDBViaRunMode_WithAccessKeyAuthentication(string? kvName)
-    {
-        using var builder = TestDistributedApplicationBuilder.Create();
-
-        IEnumerable<CosmosDBSqlDatabase>? callbackDatabases = null;
-        var cosmos = builder.AddAzureCosmosDB("cosmos")
-            .ConfigureInfrastructure(infrastructure =>
-            {
-                callbackDatabases = infrastructure.GetProvisionableResources().OfType<CosmosDBSqlDatabase>();
-            });
-
-        if (kvName is null)
-        {
-            kvName = "cosmos-kv";
-            cosmos.WithAccessKeyAuthentication();
-        }
-        else
-        {
-            cosmos.WithAccessKeyAuthentication(builder.AddAzureKeyVault(kvName));
-        }
-
-        var db = cosmos.AddCosmosDatabase("db", databaseName: "mydatabase");
-        db.AddContainer("container", "mypartitionkeypath", containerName: "mycontainer");
-
-        var app = builder.Build();
-
-        await ExecuteBeforeStartHooksAsync(app, CancellationToken.None);
-
-        var model = app.Services.GetRequiredService<DistributedApplicationModel>();
-
-        var kv = model.Resources.OfType<AzureKeyVaultResource>().Single();
-
-        Assert.Equal(kvName, kv.Name);
-
-        var secrets = new Dictionary<string, string>
-        {
-            ["connectionstrings--cosmos"] = "mycosmosconnectionstring"
-        };
-
-        kv.SecretResolver = (secretRef, _) =>
-        {
-            if (!secrets.TryGetValue(secretRef.SecretName, out var value))
-            {
-                return Task.FromResult<string?>(null);
-            }
-
-            return Task.FromResult<string?>(value);
-        };
-
-        var manifest = await AzureManifestUtils.GetManifestWithBicep(cosmos.Resource);
-
-        var expectedManifest = $$"""
-                               {
-                                 "type": "azure.bicep.v0",
-                                 "connectionString": "{{{kvName}}.secrets.connectionstrings--cosmos}",
-                                 "path": "cosmos.module.bicep",
-                                 "params": {
-                                   "keyVaultName": "{{{kvName}}.outputs.name}"
-                                 }
-                               }
-                               """;
-        var m = manifest.ManifestNode.ToString();
-        output.WriteLine(m);
-
-        Assert.Equal(expectedManifest, manifest.ManifestNode.ToString());
-
-        await Verify(manifest.BicepText, extension: "bicep");
-
-        Assert.NotNull(callbackDatabases);
-        Assert.Collection(
-            callbackDatabases,
-            (database) => Assert.Equal("mydatabase", database.Name.Value)
-            );
-
-        var connectionStringResource = (IResourceWithConnectionString)cosmos.Resource;
-
-        Assert.Equal("cosmos", cosmos.Resource.Name);
-        Assert.Equal("mycosmosconnectionstring", await connectionStringResource.GetConnectionStringAsync());
-    }
-
-    [Fact]
-    public async Task AddAzureCosmosDBViaRunMode_NoAccessKeyAuthentication()
-    {
-        using var builder = TestDistributedApplicationBuilder.Create();
-
-        IEnumerable<CosmosDBSqlDatabase>? callbackDatabases = null;
-        var cosmos = builder.AddAzureCosmosDB("cosmos")
-            .ConfigureInfrastructure(infrastructure =>
-            {
-                callbackDatabases = infrastructure.GetProvisionableResources().OfType<CosmosDBSqlDatabase>();
-            });
-        var db = cosmos.AddCosmosDatabase("mydatabase");
-        db.AddContainer("mycontainer", "mypartitionkeypath");
-
-        cosmos.Resource.Outputs["connectionString"] = "mycosmosconnectionstring";
-
-        var manifest = await AzureManifestUtils.GetManifestWithBicep(cosmos.Resource);
-
-        var expectedManifest = """
-                               {
-                                 "type": "azure.bicep.v0",
-                                 "connectionString": "{cosmos.outputs.connectionString}",
-                                 "path": "cosmos.module.bicep"
-                               }
-                               """;
-
-        output.WriteLine(manifest.ManifestNode.ToString());
-        Assert.Equal(expectedManifest, manifest.ManifestNode.ToString());
-
-        await Verify(manifest.BicepText, extension: "bicep");
-
-        Assert.NotNull(callbackDatabases);
-        Assert.Collection(
-            callbackDatabases,
-            (database) => Assert.Equal("mydatabase", database.Name.Value)
-            );
-
-        var connectionStringResource = (IResourceWithConnectionString)cosmos.Resource;
-
-        Assert.Equal("cosmos", cosmos.Resource.Name);
-        Assert.Equal("mycosmosconnectionstring", await connectionStringResource.GetConnectionStringAsync());
-    }
-
-    [Theory]
-    [InlineData("mykeyvault")]
-    [InlineData(null)]
-    public async Task AddAzureCosmosDBViaPublishMode_WithAccessKeyAuthentication(string? kvName)
-    {
-        using var builder = TestDistributedApplicationBuilder.Create(DistributedApplicationOperation.Publish);
-
-        IEnumerable<CosmosDBSqlDatabase>? callbackDatabases = null;
-        var cosmos = builder.AddAzureCosmosDB("cosmos")
-            .ConfigureInfrastructure(infrastructure =>
-            {
-                callbackDatabases = infrastructure.GetProvisionableResources().OfType<CosmosDBSqlDatabase>();
-            });
-
-        if (kvName is null)
-        {
-            kvName = "cosmos-kv";
-            cosmos.WithAccessKeyAuthentication();
-        }
-        else
-        {
-            cosmos.WithAccessKeyAuthentication(builder.AddAzureKeyVault(kvName));
-        }
-
-        var db = cosmos.AddCosmosDatabase("mydatabase");
-        db.AddContainer("mycontainer", "mypartitionkeypath");
-
-        var kv = builder.CreateResourceBuilder<AzureKeyVaultResource>(kvName);
-
-        var secrets = new Dictionary<string, string>
-        {
-            ["connectionstrings--cosmos"] = "mycosmosconnectionstring"
-        };
-
-        kv.Resource.SecretResolver = (secretRef, _) =>
-        {
-            if (!secrets.TryGetValue(secretRef.SecretName, out var value))
-            {
-                return Task.FromResult<string?>(null);
-            }
-
-            return Task.FromResult<string?>(value);
-        };
-
-        var manifest = await AzureManifestUtils.GetManifestWithBicep(cosmos.Resource);
-
-        var expectedManifest = $$"""
-                               {
-                                 "type": "azure.bicep.v0",
-                                 "connectionString": "{{{kvName}}.secrets.connectionstrings--cosmos}",
-                                 "path": "cosmos.module.bicep",
-                                 "params": {
-                                   "keyVaultName": "{{{kvName}}.outputs.name}"
-                                 }
-                               }
-                               """;
-
-        var m = manifest.ManifestNode.ToString();
-
-        output.WriteLine(m);
-        Assert.Equal(expectedManifest, m);
-
-        await Verify(manifest.BicepText, extension: "bicep");
-
-        Assert.NotNull(callbackDatabases);
-        Assert.Collection(
-            callbackDatabases,
-            (database) => Assert.Equal("mydatabase", database.Name.Value)
-            );
-
-        var connectionStringResource = (IResourceWithConnectionString)cosmos.Resource;
-
-        Assert.Equal("cosmos", cosmos.Resource.Name);
-        Assert.Equal("mycosmosconnectionstring", await connectionStringResource.GetConnectionStringAsync());
-    }
-
-    [Fact]
-    public async Task AddAzureCosmosDBViaPublishMode_NoAccessKeyAuthentication()
-    {
-        using var builder = TestDistributedApplicationBuilder.Create(DistributedApplicationOperation.Publish);
-
-        IEnumerable<CosmosDBSqlDatabase>? callbackDatabases = null;
-        var cosmos = builder.AddAzureCosmosDB("cosmos")
-            .ConfigureInfrastructure(infrastructure =>
-            {
-                callbackDatabases = infrastructure.GetProvisionableResources().OfType<CosmosDBSqlDatabase>();
-            });
-        var db = cosmos.AddCosmosDatabase("mydatabase");
-        db.AddContainer("mycontainer", "mypartitionkeypath");
-
-        cosmos.Resource.Outputs["connectionString"] = "mycosmosconnectionstring";
-
-        var manifest = await AzureManifestUtils.GetManifestWithBicep(cosmos.Resource);
-
-        var expectedManifest = """
-                               {
-                                 "type": "azure.bicep.v0",
-                                 "connectionString": "{cosmos.outputs.connectionString}",
-                                 "path": "cosmos.module.bicep"
-                               }
-                               """;
-        Assert.Equal(expectedManifest, manifest.ManifestNode.ToString());
-
-        await Verify(manifest.BicepText, extension: "bicep");
-
-        Assert.NotNull(callbackDatabases);
-        Assert.Collection(
-            callbackDatabases,
-            (database) => Assert.Equal("mydatabase", database.Name.Value)
-            );
-
-        var connectionStringResource = (IResourceWithConnectionString)cosmos.Resource;
-
-        Assert.Equal("cosmos", cosmos.Resource.Name);
-        Assert.Equal("mycosmosconnectionstring", await connectionStringResource.GetConnectionStringAsync());
-    }
-
-    [Fact]
-    public async Task AddAzureAppConfiguration()
-    {
-        using var builder = TestDistributedApplicationBuilder.Create();
-
-        var appConfig = builder.AddAzureAppConfiguration("appConfig");
-        appConfig.Resource.Outputs["appConfigEndpoint"] = "https://myendpoint";
-        Assert.Equal("https://myendpoint", await appConfig.Resource.ConnectionStringExpression.GetValueAsync(default));
-
-        using var app = builder.Build();
-        var model = app.Services.GetRequiredService<DistributedApplicationModel>();
-        var manifest = await GetManifestWithBicep(model, appConfig.Resource);
-
-        var connectionStringResource = (IResourceWithConnectionString)appConfig.Resource;
-
-        Assert.Equal("https://myendpoint", await connectionStringResource.GetConnectionStringAsync());
-
-        var expectedManifest = """
-            {
-              "type": "azure.bicep.v0",
-              "connectionString": "{appConfig.outputs.appConfigEndpoint}",
-              "path": "appConfig.module.bicep"
-            }
-            """;
-        Assert.Equal(expectedManifest, manifest.ManifestNode.ToString());
-
-        var expectedBicep = """
-            @description('The location for the resource(s) to be deployed.')
-            param location string = resourceGroup().location
-
-            resource appConfig 'Microsoft.AppConfiguration/configurationStores@2024-05-01' = {
-              name: take('appConfig-${uniqueString(resourceGroup().id)}', 50)
-              location: location
-              properties: {
-                disableLocalAuth: true
-              }
-              sku: {
-                name: 'standard'
-              }
-              tags: {
-                'aspire-resource-name': 'appConfig'
-              }
-            }
-
-            output appConfigEndpoint string = appConfig.properties.endpoint
-
-            output name string = appConfig.name
-            """;
-        output.WriteLine(manifest.BicepText);
-        Assert.Equal(expectedBicep, manifest.BicepText);
-
-        var appConfigRoles = Assert.Single(model.Resources.OfType<AzureProvisioningResource>(), r => r.Name == "appConfig-roles");
-        var appConfigRolesManifest = await GetManifestWithBicep(appConfigRoles, skipPreparer: true);
-        expectedBicep = """
-            @description('The location for the resource(s) to be deployed.')
-            param location string = resourceGroup().location
-
-            param appconfig_outputs_name string
-
-            param principalType string
-
-            param principalId string
-
-            resource appConfig 'Microsoft.AppConfiguration/configurationStores@2024-05-01' existing = {
-              name: appconfig_outputs_name
-            }
-
-            resource appConfig_AppConfigurationDataOwner 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
-              name: guid(appConfig.id, principalId, subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '5ae67dd6-50cb-40e7-96ff-dc2bfa4b606b'))
-              properties: {
-                principalId: principalId
-                roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '5ae67dd6-50cb-40e7-96ff-dc2bfa4b606b')
-                principalType: principalType
-              }
-              scope: appConfig
-            }
-            """;
-        output.WriteLine(appConfigRolesManifest.BicepText);
-        Assert.Equal(expectedBicep, appConfigRolesManifest.BicepText);
-    }
-
-    [Fact]
-    public async Task AddApplicationInsightsWithoutExplicitLawGetsDefaultLawParameterInPublishMode()
-    {
-        using var builder = TestDistributedApplicationBuilder.Create(DistributedApplicationOperation.Publish);
-
-        var appInsights = builder.AddAzureApplicationInsights("appInsights");
-
-        appInsights.Resource.Outputs["appInsightsConnectionString"] = "myinstrumentationkey";
-
-        var connectionStringResource = (IResourceWithConnectionString)appInsights.Resource;
-
-        Assert.Equal("appInsights", appInsights.Resource.Name);
-        Assert.Equal("myinstrumentationkey", await connectionStringResource.GetConnectionStringAsync());
-        Assert.Equal("{appInsights.outputs.appInsightsConnectionString}", appInsights.Resource.ConnectionStringExpression.ValueExpression);
-
-        var appInsightsManifest = await AzureManifestUtils.GetManifestWithBicep(appInsights.Resource);
-        var expectedManifest = """
-           {
-             "type": "azure.bicep.v0",
-             "connectionString": "{appInsights.outputs.appInsightsConnectionString}",
-             "path": "appInsights.module.bicep",
-             "params": {
-               "logAnalyticsWorkspaceId": ""
-             }
-           }
-           """;
-        Assert.Equal(expectedManifest, appInsightsManifest.ManifestNode.ToString());
-
-        await Verify(appInsightsManifest.BicepText, extension: "bicep");
-    }
-
-    [Fact]
-    public async Task AddApplicationInsightsWithoutExplicitLawGetsDefaultLawParameterInRunMode()
-    {
-        using var builder = TestDistributedApplicationBuilder.Create();
-
-        var appInsights = builder.AddAzureApplicationInsights("appInsights");
-
-        appInsights.Resource.Outputs["appInsightsConnectionString"] = "myinstrumentationkey";
-
-        var connectionStringResource = (IResourceWithConnectionString)appInsights.Resource;
-
-        Assert.Equal("appInsights", appInsights.Resource.Name);
-        Assert.Equal("myinstrumentationkey", await connectionStringResource.GetConnectionStringAsync());
-        Assert.Equal("{appInsights.outputs.appInsightsConnectionString}", appInsights.Resource.ConnectionStringExpression.ValueExpression);
-
-        var appInsightsManifest = await AzureManifestUtils.GetManifestWithBicep(appInsights.Resource);
-        var expectedManifest = """
-           {
-             "type": "azure.bicep.v0",
-             "connectionString": "{appInsights.outputs.appInsightsConnectionString}",
-             "path": "appInsights.module.bicep"
-           }
-           """;
-        Assert.Equal(expectedManifest, appInsightsManifest.ManifestNode.ToString());
-
-        await Verify(appInsightsManifest.BicepText, extension: "bicep");
-    }
-
-    [Fact]
-    public async Task AddApplicationInsightsWithExplicitLawArgumentDoesntGetDefaultParameter()
-    {
-        using var builder = TestDistributedApplicationBuilder.Create();
-
-        var law = builder.AddAzureLogAnalyticsWorkspace("mylaw");
-        var appInsights = builder.AddAzureApplicationInsights("appInsights", law);
-
-        appInsights.Resource.Outputs["appInsightsConnectionString"] = "myinstrumentationkey";
-
-        var connectionStringResource = (IResourceWithConnectionString)appInsights.Resource;
-
-        Assert.Equal("appInsights", appInsights.Resource.Name);
-        Assert.Equal("myinstrumentationkey", await connectionStringResource.GetConnectionStringAsync());
-        Assert.Equal("{appInsights.outputs.appInsightsConnectionString}", appInsights.Resource.ConnectionStringExpression.ValueExpression);
-
-        var appInsightsManifest = await AzureManifestUtils.GetManifestWithBicep(appInsights.Resource);
-        var expectedManifest = """
-           {
-             "type": "azure.bicep.v0",
-             "connectionString": "{appInsights.outputs.appInsightsConnectionString}",
-             "path": "appInsights.module.bicep",
-             "params": {
-               "logAnalyticsWorkspaceId": "{mylaw.outputs.logAnalyticsWorkspaceId}"
-             }
-           }
-           """;
-        Assert.Equal(expectedManifest, appInsightsManifest.ManifestNode.ToString());
-
-        await Verify(appInsightsManifest.BicepText, extension: "bicep");            
-    }
-
-    [Fact]
-    public async Task AddLogAnalyticsWorkspace()
-    {
-        using var builder = TestDistributedApplicationBuilder.Create();
-
-        var logAnalyticsWorkspace = builder.AddAzureLogAnalyticsWorkspace("logAnalyticsWorkspace");
-
-        Assert.Equal("logAnalyticsWorkspace", logAnalyticsWorkspace.Resource.Name);
-        Assert.Equal("{logAnalyticsWorkspace.outputs.logAnalyticsWorkspaceId}", logAnalyticsWorkspace.Resource.WorkspaceId.ValueExpression);
-
-        var appInsightsManifest = await AzureManifestUtils.GetManifestWithBicep(logAnalyticsWorkspace.Resource);
-        var expectedManifest = """
-           {
-             "type": "azure.bicep.v0",
-             "path": "logAnalyticsWorkspace.module.bicep"
-           }
-           """;
-        Assert.Equal(expectedManifest, appInsightsManifest.ManifestNode.ToString());
-
-        await Verify(appInsightsManifest.BicepText, extension: "bicep");
-    }
-
-    [Fact]
-    public async Task WithReferenceAppInsightsSetsEnvironmentVariable()
-    {
-        using var builder = TestDistributedApplicationBuilder.Create();
-
-        var appInsights = builder.AddAzureApplicationInsights("ai");
-
-        appInsights.Resource.Outputs["appInsightsConnectionString"] = "myinstrumentationkey";
-
-        var serviceA = builder.AddProject<ProjectA>("serviceA", o => o.ExcludeLaunchProfile = true)
-            .WithReference(appInsights);
-
-        var config = await EnvironmentVariableEvaluator.GetEnvironmentVariablesAsync(serviceA.Resource, DistributedApplicationOperation.Run, TestServiceProvider.Instance);
-
-        Assert.True(config.ContainsKey("APPLICATIONINSIGHTS_CONNECTION_STRING"));
-        Assert.Equal("myinstrumentationkey", config["APPLICATIONINSIGHTS_CONNECTION_STRING"]);
-    }
-
-    [Fact]
-    public async Task AddAzureInfrastructureGeneratesCorrectManifestEntry()
-    {
-        using var builder = TestDistributedApplicationBuilder.Create();
-        var infrastructure1 = builder.AddAzureInfrastructure("infrastructure1", (infrastructure) =>
-        {
-            var storage = new StorageAccount("storage")
-            {
-                Kind = StorageKind.StorageV2,
-                Sku = new StorageSku() { Name = StorageSkuName.StandardLrs }
-            };
-            infrastructure.Add(storage);
-            infrastructure.Add(new ProvisioningOutput("storageAccountName", typeof(string)) { Value = storage.Name });
-        });
-
-        var manifest = await ManifestUtils.GetManifest(infrastructure1.Resource);
-        Assert.Equal("azure.bicep.v0", manifest["type"]?.ToString());
-        Assert.Equal("infrastructure1.module.bicep", manifest["path"]?.ToString());
-    }
-
-    [Fact]
-    public async Task AssignParameterPopulatesParametersEverywhere()
-    {
-        using var builder = TestDistributedApplicationBuilder.Create();
-        builder.Configuration["Parameters:skuName"] = "Standard_ZRS";
-
-        var skuName = builder.AddParameter("skuName");
-
-        AzureResourceInfrastructure? moduleInfrastructure = null;
-        var infrastructure1 = builder.AddAzureInfrastructure("infrastructure1", (infrastructure) =>
-        {
-            var storage = new StorageAccount("storage")
-            {
-                Kind = StorageKind.StorageV2,
-                Sku = new StorageSku() { Name = skuName.AsProvisioningParameter(infrastructure) }
-            };
-            infrastructure.Add(storage);
-            moduleInfrastructure = infrastructure;
-        });
-
-        var manifest = await ManifestUtils.GetManifest(infrastructure1.Resource);
-
-        Assert.NotNull(moduleInfrastructure);
-        var infrastructureParameters = moduleInfrastructure.GetParameters().DistinctBy(x => x.BicepIdentifier);
-        var infrastructureParametersLookup = infrastructureParameters.ToDictionary(p => p.BicepIdentifier);
-        Assert.True(infrastructureParametersLookup.ContainsKey("skuName"));
-
-        var expectedManifest = """
-            {
-              "type": "azure.bicep.v0",
-              "path": "infrastructure1.module.bicep",
-              "params": {
-                "skuName": "{skuName.value}"
-              }
-            }
-            """;
-        Assert.Equal(expectedManifest, manifest.ToString());
-    }
-
-    [Fact]
-    public async Task AssignParameterWithSpecifiedNamePopulatesParametersEverywhere()
-    {
-        using var builder = TestDistributedApplicationBuilder.Create();
-        builder.Configuration["Parameters:skuName"] = "Standard_ZRS";
-
-        var skuName = builder.AddParameter("skuName");
-
-        AzureResourceInfrastructure? moduleInfrastructure = null;
-        var infrastructure1 = builder.AddAzureInfrastructure("infrastructure1", (infrastructure) =>
-        {
-            var storage = new StorageAccount("storage")
-            {
-                Kind = StorageKind.StorageV2,
-                Sku = new StorageSku() { Name = skuName.AsProvisioningParameter(infrastructure, parameterName: "sku") }
-            };
-            infrastructure.Add(storage);
-            moduleInfrastructure = infrastructure;
-        });
-
-        var manifest = await ManifestUtils.GetManifest(infrastructure1.Resource);
-
-        Assert.NotNull(moduleInfrastructure);
-        var infrastructureParameters = moduleInfrastructure.GetParameters().DistinctBy(x => x.BicepIdentifier);
-        var infrastructureParametersLookup = infrastructureParameters.ToDictionary(p => p.BicepIdentifier);
-        Assert.True(infrastructureParametersLookup.ContainsKey("sku"));
-
-        var expectedManifest = """
-            {
-              "type": "azure.bicep.v0",
-              "path": "infrastructure1.module.bicep",
-              "params": {
-                "sku": "{skuName.value}"
-              }
-            }
-            """;
-        Assert.Equal(expectedManifest, manifest.ToString());
-    }
-
-    [Fact]
-    public async Task PublishAsRedisPublishesRedisAsAzureRedisInfrastructure()
-    {
-        using var builder = TestDistributedApplicationBuilder.Create();
-
-#pragma warning disable CS0618 // Type or member is obsolete
-        var redis = builder.AddRedis("cache")
-            .WithEndpoint("tcp", e => e.AllocatedEndpoint = new AllocatedEndpoint(e, "localhost", 12455))
-            .PublishAsAzureRedis();
-#pragma warning restore CS0618 // Type or member is obsolete
-
-        Assert.True(redis.Resource.IsContainer());
-        Assert.NotNull(redis.Resource.PasswordParameter);
-
-        Assert.Equal($"localhost:12455,password={redis.Resource.PasswordParameter.Value}", await redis.Resource.GetConnectionStringAsync());
-
-        var manifest = await AzureManifestUtils.GetManifestWithBicep(redis.Resource);
-
-        var expectedManifest = """
-            {
-              "type": "azure.bicep.v0",
-              "connectionString": "{cache.secretOutputs.connectionString}",
-              "path": "cache.module.bicep",
-              "params": {
-                "keyVaultName": ""
-              }
-            }
-            """;
-        Assert.Equal(expectedManifest, manifest.ManifestNode.ToString());
-
-        await Verify(manifest.BicepText, extension: "bicep");
-    }
-
-    [Fact]
-    public async Task AsAzureSqlDatabaseViaRunMode()
-    {
-        using var builder = TestDistributedApplicationBuilder.Create();
-
-#pragma warning disable CS0618 // Type or member is obsolete
-        var sql = builder.AddSqlServer("sql").AsAzureSqlDatabase();
-#pragma warning restore CS0618 // Type or member is obsolete
-        sql.AddDatabase("db", "dbName");
-
-        var manifest = await AzureManifestUtils.GetManifestWithBicep(sql.Resource);
-
-        Assert.True(sql.Resource.TryGetLastAnnotation<ConnectionStringRedirectAnnotation>(out var connectionStringAnnotation));
-        var azureSql = (AzureSqlServerResource)connectionStringAnnotation.Resource;
-        azureSql.Outputs["sqlServerFqdn"] = "myserver";
-
-        Assert.Equal("Server=tcp:myserver,1433;Encrypt=True;Authentication=\"Active Directory Default\"", await sql.Resource.GetConnectionStringAsync(default));
-        Assert.Equal("Server=tcp:{sql.outputs.sqlServerFqdn},1433;Encrypt=True;Authentication=\"Active Directory Default\"", sql.Resource.ConnectionStringExpression.ValueExpression);
-
-        var expectedManifest = """
-            {
-              "type": "azure.bicep.v0",
-              "connectionString": "Server=tcp:{sql.outputs.sqlServerFqdn},1433;Encrypt=True;Authentication=\u0022Active Directory Default\u0022",
-              "path": "sql.module.bicep"
-            }
-            """;
-        Assert.Equal(expectedManifest, manifest.ManifestNode.ToString());
-
-        await Verify(manifest.BicepText, extension: "bicep");
-    }
-
-    [Fact]
-    public async Task AsAzureSqlDatabaseViaPublishMode()
-    {
-        using var builder = TestDistributedApplicationBuilder.Create(DistributedApplicationOperation.Publish);
-
-#pragma warning disable CS0618 // Type or member is obsolete
-        var sql = builder.AddSqlServer("sql").AsAzureSqlDatabase();
-#pragma warning restore CS0618 // Type or member is obsolete
-        sql.AddDatabase("db", "dbName");
-
-        var manifest = await AzureManifestUtils.GetManifestWithBicep(sql.Resource);
-
-        Assert.True(sql.Resource.TryGetLastAnnotation<ConnectionStringRedirectAnnotation>(out var connectionStringAnnotation));
-        var azureSql = (AzureSqlServerResource)connectionStringAnnotation.Resource;
-        azureSql.Outputs["sqlServerFqdn"] = "myserver";
-
-        Assert.Equal("Server=tcp:myserver,1433;Encrypt=True;Authentication=\"Active Directory Default\"", await sql.Resource.GetConnectionStringAsync(default));
-        Assert.Equal("Server=tcp:{sql.outputs.sqlServerFqdn},1433;Encrypt=True;Authentication=\"Active Directory Default\"", sql.Resource.ConnectionStringExpression.ValueExpression);
-
-        var expectedManifest = """
-            {
-              "type": "azure.bicep.v0",
-              "connectionString": "Server=tcp:{sql.outputs.sqlServerFqdn},1433;Encrypt=True;Authentication=\u0022Active Directory Default\u0022",
-              "path": "sql.module.bicep"
-            }
-            """;
-        Assert.Equal(expectedManifest, manifest.ManifestNode.ToString());
-
-        await Verify(manifest.BicepText, extension: "bicep");
-    }
-
-    [Fact]
-    public async Task AsAzurePostgresFlexibleServerViaRunMode()
-    {
-        using var builder = TestDistributedApplicationBuilder.Create();
-
-        builder.Configuration["Parameters:usr"] = "user";
-        builder.Configuration["Parameters:pwd"] = "password";
-
-        var usr = builder.AddParameter("usr");
-        var pwd = builder.AddParameter("pwd", secret: true);
-
-#pragma warning disable CS0618 // Type or member is obsolete
-        var postgres = builder.AddPostgres("postgres", usr, pwd).AsAzurePostgresFlexibleServer();
-        postgres.AddDatabase("db", "dbName");
-
-        Assert.True(postgres.Resource.TryGetLastAnnotation<ConnectionStringRedirectAnnotation>(out var connectionStringAnnotation));
-        var azurePostgres = (AzurePostgresResource)connectionStringAnnotation.Resource;
-#pragma warning restore CS0618 // Type or member is obsolete
-
-        var manifest = await AzureManifestUtils.GetManifestWithBicep(postgres.Resource);
-
-        // Setup to verify that connection strings is acquired via resource connectionstring redirct.
-        Assert.NotNull(azurePostgres);
-        azurePostgres.SecretOutputs["connectionString"] = "myconnectionstring";
-        Assert.Equal("myconnectionstring", await postgres.Resource.GetConnectionStringAsync(default));
-
-        var expectedManifest = """
-            {
-              "type": "azure.bicep.v0",
-              "connectionString": "{postgres.secretOutputs.connectionString}",
-              "path": "postgres.module.bicep",
-              "params": {
-                "administratorLogin": "{usr.value}",
-                "administratorLoginPassword": "{pwd.value}",
-                "keyVaultName": ""
-              }
-            }
-            """;
-        Assert.Equal(expectedManifest, manifest.ManifestNode.ToString());
-
-        await Verify(manifest.BicepText, extension: "bicep");
-    }
-
-    [Fact]
-    public async Task AsAzurePostgresFlexibleServerViaPublishMode()
-    {
-        using var builder = TestDistributedApplicationBuilder.Create(DistributedApplicationOperation.Publish);
-
-        builder.Configuration["Parameters:usr"] = "user";
-        builder.Configuration["Parameters:pwd"] = "password";
-
-        var usr = builder.AddParameter("usr");
-        var pwd = builder.AddParameter("pwd", secret: true);
-
-#pragma warning disable CS0618 // Type or member is obsolete
-        var postgres = builder.AddPostgres("postgres", usr, pwd).AsAzurePostgresFlexibleServer();
-        postgres.AddDatabase("db", "dbName");
-
-        Assert.True(postgres.Resource.TryGetLastAnnotation<ConnectionStringRedirectAnnotation>(out var connectionStringAnnotation));
-        var azurePostgres = (AzurePostgresResource)connectionStringAnnotation.Resource;
-#pragma warning restore CS0618 // Type or member is obsolete
-
-        var manifest = await AzureManifestUtils.GetManifestWithBicep(postgres.Resource);
-
-        // Setup to verify that connection strings is acquired via resource connectionstring redirct.
-        Assert.NotNull(azurePostgres);
-        azurePostgres.SecretOutputs["connectionString"] = "myconnectionstring";
-        Assert.Equal("myconnectionstring", await postgres.Resource.GetConnectionStringAsync(default));
-
-        var expectedManifest = """
-            {
-              "type": "azure.bicep.v0",
-              "connectionString": "{postgres.secretOutputs.connectionString}",
-              "path": "postgres.module.bicep",
-              "params": {
-                "administratorLogin": "{usr.value}",
-                "administratorLoginPassword": "{pwd.value}",
-                "keyVaultName": ""
-              }
-            }
-            """;
-        Assert.Equal(expectedManifest, manifest.ManifestNode.ToString());
-
-        await Verify(manifest.BicepText, extension: "bicep");
-    }
-
-    [Fact]
-    public async Task PublishAsAzurePostgresFlexibleServer()
-    {
-        using var builder = TestDistributedApplicationBuilder.Create();
-
-        builder.Configuration["Parameters:usr"] = "user";
-        builder.Configuration["Parameters:pwd"] = "password";
-
-        var usr = builder.AddParameter("usr");
-        var pwd = builder.AddParameter("pwd", secret: true);
-
-#pragma warning disable CS0618 // Type or member is obsolete
-        var postgres = builder.AddPostgres("postgres", usr, pwd).PublishAsAzurePostgresFlexibleServer();
-        postgres.AddDatabase("db");
-#pragma warning restore CS0618 // Type or member is obsolete
-
-        var manifest = await AzureManifestUtils.GetManifestWithBicep(postgres.Resource);
-
-        // Verify that when PublishAs variant is used, connection string acquisition
-        // still uses the local endpoint.
-        postgres.WithEndpoint("tcp", e => e.AllocatedEndpoint = new AllocatedEndpoint(e, "localhost", 1234));
-        var expectedConnectionString = $"Host=localhost;Port=1234;Username=user;Password=password";
-        Assert.Equal(expectedConnectionString, await postgres.Resource.GetConnectionStringAsync());
-
-        var expectedManifest = """
-            {
-              "type": "azure.bicep.v0",
-              "connectionString": "{postgres.secretOutputs.connectionString}",
-              "path": "postgres.module.bicep",
-              "params": {
-                "administratorLogin": "{usr.value}",
-                "administratorLoginPassword": "{pwd.value}",
-                "keyVaultName": ""
-              }
-            }
-            """;
-        Assert.Equal(expectedManifest, manifest.ManifestNode.ToString());
-    }
-
-    [Fact]
-    public async Task PublishAsAzurePostgresFlexibleServerNoUserPassParams()
-    {
-        using var builder = TestDistributedApplicationBuilder.Create();
-
-#pragma warning disable CS0618 // Type or member is obsolete
-        var postgres = builder.AddPostgres("postgres1")
-            .PublishAsAzurePostgresFlexibleServer(); // Because of InternalsVisibleTo
-
-        var manifest = await ManifestUtils.GetManifest(postgres.Resource);
-        var expectedManifest = """
-            {
-              "type": "azure.bicep.v0",
-              "connectionString": "{postgres1.secretOutputs.connectionString}",
-              "path": "postgres1.module.bicep",
-              "params": {
-                "administratorLogin": "{postgres1-username.value}",
-                "administratorLoginPassword": "{postgres1-password.value}",
-                "keyVaultName": ""
-              }
-            }
-            """;
-        Assert.Equal(expectedManifest, manifest.ToString());
-
-        var param = builder.AddParameter("param");
-
-        postgres = builder.AddPostgres("postgres2", userName: param)
-            .PublishAsAzurePostgresFlexibleServer();
-
-        manifest = await ManifestUtils.GetManifest(postgres.Resource);
-        expectedManifest = """
-            {
-              "type": "azure.bicep.v0",
-              "connectionString": "{postgres2.secretOutputs.connectionString}",
-              "path": "postgres2.module.bicep",
-              "params": {
-                "administratorLogin": "{param.value}",
-                "administratorLoginPassword": "{postgres2-password.value}",
-                "keyVaultName": ""
-              }
-            }
-            """;
-        Assert.Equal(expectedManifest, manifest.ToString());
-
-        postgres = builder.AddPostgres("postgres3", password: param)
-            .PublishAsAzurePostgresFlexibleServer();
-#pragma warning restore CS0618 // Type or member is obsolete
-
-        manifest = await ManifestUtils.GetManifest(postgres.Resource);
-        expectedManifest = """
-            {
-              "type": "azure.bicep.v0",
-              "connectionString": "{postgres3.secretOutputs.connectionString}",
-              "path": "postgres3.module.bicep",
-              "params": {
-                "administratorLogin": "{postgres3-username.value}",
-                "administratorLoginPassword": "{param.value}",
-                "keyVaultName": ""
-              }
-            }
-            """;
-        Assert.Equal(expectedManifest, manifest.ToString());
-    }
-
-    [Theory]
-    [InlineData(true)]
-    [InlineData(false)]
-    public async Task AddAzureServiceBus(bool useObsoleteMethods)
-    {
-        using var builder = TestDistributedApplicationBuilder.Create();
-        var serviceBus = builder.AddAzureServiceBus("sb");
-
-        if (useObsoleteMethods)
-        {
-#pragma warning disable CS0618 // Type or member is obsolete
-            serviceBus
-                .AddQueue("queue1")
-                .AddQueue("queue2")
-                .AddTopic("t1")
-                .AddTopic("t2")
-                .AddSubscription("t1", "s3");
-#pragma warning restore CS0618 // Type or member is obsolete
-        }
-        else
-        {
-            serviceBus.AddServiceBusQueue("queue1");
-            serviceBus.AddServiceBusQueue("queue2");
-            serviceBus.AddServiceBusTopic("t1")
-                .AddServiceBusSubscription("s3");
-            serviceBus.AddServiceBusTopic("t2");
-        }
-
-        serviceBus.Resource.Outputs["serviceBusEndpoint"] = "mynamespaceEndpoint";
-
-        var connectionStringResource = (IResourceWithConnectionString)serviceBus.Resource;
-
-        Assert.Equal("sb", serviceBus.Resource.Name);
-        Assert.Equal("mynamespaceEndpoint", await connectionStringResource.GetConnectionStringAsync());
-        Assert.Equal("{sb.outputs.serviceBusEndpoint}", connectionStringResource.ConnectionStringExpression.ValueExpression);
-
-        using var app = builder.Build();
-        var model = app.Services.GetRequiredService<DistributedApplicationModel>();
-        var manifest = await GetManifestWithBicep(model, serviceBus.Resource);
-
-        var expected = """
-            {
-              "type": "azure.bicep.v0",
-              "connectionString": "{sb.outputs.serviceBusEndpoint}",
-              "path": "sb.module.bicep"
-            }
-            """;
-        Assert.Equal(expected, manifest.ManifestNode.ToString());
-
-        await Verify(manifest.BicepText, extension: "bicep");
-
-        var sbRoles = Assert.Single(model.Resources.OfType<AzureProvisioningResource>(), r => r.Name == "sb-roles");
-        var sbRolesManifest = await GetManifestWithBicep(sbRoles, skipPreparer: true);
-        var expectedBicep = """
-            @description('The location for the resource(s) to be deployed.')
-            param location string = resourceGroup().location
-
-            param sb_outputs_name string
-
-            param principalType string
-
-            param principalId string
-
-            resource sb 'Microsoft.ServiceBus/namespaces@2024-01-01' existing = {
-              name: sb_outputs_name
-            }
-
-            resource sb_AzureServiceBusDataOwner 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
-              name: guid(sb.id, principalId, subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '090c5cfd-751d-490a-894a-3ce6f1109419'))
-              properties: {
-                principalId: principalId
-                roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '090c5cfd-751d-490a-894a-3ce6f1109419')
-                principalType: principalType
-              }
-              scope: sb
-            }
-            """;
-        output.WriteLine(sbRolesManifest.BicepText);
-        Assert.Equal(expectedBicep, sbRolesManifest.BicepText);
-    }
-
-    [Fact]
-    public async Task AddDefaultAzureWebPubSub()
-    {
-        using var builder = TestDistributedApplicationBuilder.Create();
-        var wps = builder.AddAzureWebPubSub("wps1");
-
-        wps.Resource.Outputs["endpoint"] = "https://mywebpubsubendpoint";
-
-        var expectedManifest = """
-            {
-              "type": "azure.bicep.v0",
-              "connectionString": "{wps1.outputs.endpoint}",
-              "path": "wps1.module.bicep"
-            }
-            """;
-
-        var connectionStringResource = (IResourceWithConnectionString)wps.Resource;
-
-        Assert.Equal("https://mywebpubsubendpoint", await connectionStringResource.GetConnectionStringAsync());
-
-        using var app = builder.Build();
-        var model = app.Services.GetRequiredService<DistributedApplicationModel>();
-        var manifest = await GetManifestWithBicep(model, wps.Resource);
-
-        Assert.Equal(expectedManifest, manifest.ManifestNode.ToString());
-
-        Assert.Equal("wps1", wps.Resource.Name);
-        output.WriteLine(manifest.BicepText);
-        await Verify(manifest.BicepText, extension: "bicep");
-
-        var wpsRoles = Assert.Single(model.Resources.OfType<AzureProvisioningResource>(), r => r.Name == "wps1-roles");
-        var wpsRolesManifest = await GetManifestWithBicep(wpsRoles, skipPreparer: true);
-        var expectedBicep = """
-            @description('The location for the resource(s) to be deployed.')
-            param location string = resourceGroup().location
-
-            param wps1_outputs_name string
-
-            param principalType string
-
-            param principalId string
-
-            resource wps1 'Microsoft.SignalRService/webPubSub@2024-03-01' existing = {
-              name: wps1_outputs_name
-            }
-
-            resource wps1_WebPubSubServiceOwner 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
-              name: guid(wps1.id, principalId, subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '12cf5a90-567b-43ae-8102-96cf46c7d9b4'))
-              properties: {
-                principalId: principalId
-                roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '12cf5a90-567b-43ae-8102-96cf46c7d9b4')
-                principalType: principalType
-              }
-              scope: wps1
-            }
-            """;
-        output.WriteLine(wpsRolesManifest.BicepText);
-        Assert.Equal(expectedBicep, wpsRolesManifest.BicepText);
-    }
-
-    [Fact]
-    public async Task AddAzureWebPubSubWithParameters()
-    {
-        using var builder = TestDistributedApplicationBuilder.Create();
-        var wps = builder.AddAzureWebPubSub("wps1")
-        .WithParameter("sku", "Standard_S1")
-        .WithParameter("capacity", 2);
-
-        wps.Resource.Outputs["endpoint"] = "https://mywebpubsubendpoint";
-
-        var expectedManifest = """
-            {
-              "type": "azure.bicep.v0",
-              "connectionString": "{wps1.outputs.endpoint}",
-              "path": "wps1.module.bicep",
-              "params": {
-                "sku": "Standard_S1",
-                "capacity": 2
-              }
-            }
-            """;
-        var manifest = await AzureManifestUtils.GetManifestWithBicep(wps.Resource);
-        Assert.Equal(expectedManifest, manifest.ManifestNode.ToString());
-
-        Assert.Equal("wps1", wps.Resource.Name);
-
-        await Verify(manifest.BicepText, extension: "bicep");
-    }
-
-    [Fact]
-    public async Task AddAzureStorageEmulator()
-    {
-        using var builder = TestDistributedApplicationBuilder.Create();
-
-        var storage = builder.AddAzureStorage("storage").RunAsEmulator(e =>
-        {
-            e.WithEndpoint("blob", e => e.AllocatedEndpoint = new(e, "localhost", 10000));
-            e.WithEndpoint("queue", e => e.AllocatedEndpoint = new(e, "localhost", 10001));
-            e.WithEndpoint("table", e => e.AllocatedEndpoint = new(e, "localhost", 10002));
-        });
-
-        Assert.True(storage.Resource.IsContainer());
-
-        var blob = storage.AddBlobs("blob");
-        var queue = storage.AddQueues("queue");
-        var table = storage.AddTables("table");
-
-        EndpointReference GetEndpointReference(string name, int port)
-            => new(storage.Resource, new EndpointAnnotation(ProtocolType.Tcp, name: name, targetPort: port));
-
-        var blobqs = AzureStorageEmulatorConnectionString.Create(blobEndpoint: GetEndpointReference("blob", 10000)).ValueExpression;
-        var queueqs = AzureStorageEmulatorConnectionString.Create(queueEndpoint: GetEndpointReference("queue", 10001)).ValueExpression;
-        var tableqs = AzureStorageEmulatorConnectionString.Create(tableEndpoint: GetEndpointReference("table", 10002)).ValueExpression;
-
-        Assert.Equal(blobqs, blob.Resource.ConnectionStringExpression.ValueExpression);
-        Assert.Equal(queueqs, queue.Resource.ConnectionStringExpression.ValueExpression);
-        Assert.Equal(tableqs, table.Resource.ConnectionStringExpression.ValueExpression);
-
-        string Resolve(string? qs, string name, int port) =>
-            qs!.Replace("{storage.bindings." + name + ".host}", "127.0.0.1")
-               .Replace("{storage.bindings." + name + ".port}", port.ToString());
-
-        Assert.Equal(Resolve(blobqs, "blob", 10000), await ((IResourceWithConnectionString)blob.Resource).GetConnectionStringAsync());
-        Assert.Equal(Resolve(queueqs, "queue", 10001), await ((IResourceWithConnectionString)queue.Resource).GetConnectionStringAsync());
-        Assert.Equal(Resolve(tableqs, "table", 10002), await ((IResourceWithConnectionString)table.Resource).GetConnectionStringAsync());
-    }
-
-    [Fact]
-    public async Task AddAzureStorageViaRunMode()
-    {
-        using var builder = TestDistributedApplicationBuilder.Create();
-
-        var storagesku = builder.AddParameter("storagesku");
-        var storage = builder.AddAzureStorage("storage")
-            .ConfigureInfrastructure(infrastructure =>
-            {
-                var sa = infrastructure.GetProvisionableResources().OfType<StorageAccount>().Single();
-                sa.Sku = new StorageSku()
-                {
-                    Name = storagesku.AsProvisioningParameter(infrastructure)
-                };
-            });
-
-        storage.Resource.Outputs["blobEndpoint"] = "https://myblob";
-        storage.Resource.Outputs["queueEndpoint"] = "https://myqueue";
-        storage.Resource.Outputs["tableEndpoint"] = "https://mytable";
-
-        // Check storage resource.
-        Assert.Equal("storage", storage.Resource.Name);
-
-        var storageManifest = await AzureManifestUtils.GetManifestWithBicep(storage.Resource);
-
-        var expectedStorageManifest = """
-            {
-              "type": "azure.bicep.v0",
-              "path": "storage.module.bicep",
-              "params": {
-                "storagesku": "{storagesku.value}"
-              }
-            }
-            """;
-        Assert.Equal(expectedStorageManifest, storageManifest.ManifestNode.ToString());
-
-        await Verify(storageManifest.BicepText, extension: "bicep");
-
-        // Check blob resource.
-        var blob = storage.AddBlobs("blob");
-
-        var connectionStringBlobResource = (IResourceWithConnectionString)blob.Resource;
-
-        Assert.Equal("https://myblob", await connectionStringBlobResource.GetConnectionStringAsync());
-        var expectedBlobManifest = """
-            {
-              "type": "value.v0",
-              "connectionString": "{storage.outputs.blobEndpoint}"
-            }
-            """;
-        var blobManifest = await ManifestUtils.GetManifest(blob.Resource);
-        Assert.Equal(expectedBlobManifest, blobManifest.ToString());
-
-        // Check queue resource.
-        var queue = storage.AddQueues("queue");
-
-        var connectionStringQueueResource = (IResourceWithConnectionString)queue.Resource;
-
-        Assert.Equal("https://myqueue", await connectionStringQueueResource.GetConnectionStringAsync());
-        var expectedQueueManifest = """
-            {
-              "type": "value.v0",
-              "connectionString": "{storage.outputs.queueEndpoint}"
-            }
-            """;
-        var queueManifest = await ManifestUtils.GetManifest(queue.Resource);
-        Assert.Equal(expectedQueueManifest, queueManifest.ToString());
-
-        // Check table resource.
-        var table = storage.AddTables("table");
-
-        var connectionStringTableResource = (IResourceWithConnectionString)table.Resource;
-
-        Assert.Equal("https://mytable", await connectionStringTableResource.GetConnectionStringAsync());
-        var expectedTableManifest = """
-            {
-              "type": "value.v0",
-              "connectionString": "{storage.outputs.tableEndpoint}"
-            }
-            """;
-        var tableManifest = await ManifestUtils.GetManifest(table.Resource);
-        Assert.Equal(expectedTableManifest, tableManifest.ToString());
-    }
-
-    [Fact]
-    public async Task AddAzureStorageViaRunModeAllowSharedKeyAccessOverridesDefaultFalse()
-    {
-        using var builder = TestDistributedApplicationBuilder.Create();
-
-        var storagesku = builder.AddParameter("storagesku");
-        var storage = builder.AddAzureStorage("storage")
-            .ConfigureInfrastructure(infrastructure =>
-            {
-                var sa = infrastructure.GetProvisionableResources().OfType<StorageAccount>().Single();
-                sa.Sku = new StorageSku()
-                {
-                    Name = storagesku.AsProvisioningParameter(infrastructure)
-                };
-                sa.AllowSharedKeyAccess = true;
-            });
-
-        storage.Resource.Outputs["blobEndpoint"] = "https://myblob";
-        storage.Resource.Outputs["queueEndpoint"] = "https://myqueue";
-        storage.Resource.Outputs["tableEndpoint"] = "https://mytable";
-
-        // Check storage resource.
-        Assert.Equal("storage", storage.Resource.Name);
-
-        var storageManifest = await AzureManifestUtils.GetManifestWithBicep(storage.Resource);
-
-        var expectedStorageManifest = """
-            {
-              "type": "azure.bicep.v0",
-              "path": "storage.module.bicep",
-              "params": {
-                "storagesku": "{storagesku.value}"
-              }
-            }
-            """;
-        Assert.Equal(expectedStorageManifest, storageManifest.ManifestNode.ToString());
-
-        await Verify(storageManifest.BicepText, extension: "bicep");
-
-        // Check blob resource.
-        var blob = storage.AddBlobs("blob");
-
-        var connectionStringBlobResource = (IResourceWithConnectionString)blob.Resource;
-
-        Assert.Equal("https://myblob", await connectionStringBlobResource.GetConnectionStringAsync());
-        var expectedBlobManifest = """
-            {
-              "type": "value.v0",
-              "connectionString": "{storage.outputs.blobEndpoint}"
-            }
-            """;
-        var blobManifest = await ManifestUtils.GetManifest(blob.Resource);
-        Assert.Equal(expectedBlobManifest, blobManifest.ToString());
-
-        // Check queue resource.
-        var queue = storage.AddQueues("queue");
-
-        var connectionStringQueueResource = (IResourceWithConnectionString)queue.Resource;
-
-        Assert.Equal("https://myqueue", await connectionStringQueueResource.GetConnectionStringAsync());
-        var expectedQueueManifest = """
-            {
-              "type": "value.v0",
-              "connectionString": "{storage.outputs.queueEndpoint}"
-            }
-            """;
-        var queueManifest = await ManifestUtils.GetManifest(queue.Resource);
-        Assert.Equal(expectedQueueManifest, queueManifest.ToString());
-
-        // Check table resource.
-        var table = storage.AddTables("table");
-
-        var connectionStringTableResource = (IResourceWithConnectionString)table.Resource;
-
-        Assert.Equal("https://mytable", await connectionStringTableResource.GetConnectionStringAsync());
-        var expectedTableManifest = """
-            {
-              "type": "value.v0",
-              "connectionString": "{storage.outputs.tableEndpoint}"
-            }
-            """;
-        var tableManifest = await ManifestUtils.GetManifest(table.Resource);
-        Assert.Equal(expectedTableManifest, tableManifest.ToString());
-    }
-
-    [Fact]
-    public async Task AddAzureStorageViaPublishMode()
-    {
-        using var builder = TestDistributedApplicationBuilder.Create(DistributedApplicationOperation.Publish);
-
-        var storagesku = builder.AddParameter("storagesku");
-        var storage = builder.AddAzureStorage("storage")
-            .ConfigureInfrastructure(infrastructure =>
-            {
-                var sa = infrastructure.GetProvisionableResources().OfType<StorageAccount>().Single();
-                sa.Sku = new StorageSku()
-                {
-                    Name = storagesku.AsProvisioningParameter(infrastructure)
-                };
-            });
-
-        var blob = storage.AddBlobs("blob");
-        var queue = storage.AddQueues("queue");
-        var table = storage.AddTables("table");
-
-        storage.Resource.Outputs["blobEndpoint"] = "https://myblob";
-        storage.Resource.Outputs["queueEndpoint"] = "https://myqueue";
-        storage.Resource.Outputs["tableEndpoint"] = "https://mytable";
-
-        // Check storage resource.
-        Assert.Equal("storage", storage.Resource.Name);
-
-        using var app = builder.Build();
-        var model = app.Services.GetRequiredService<DistributedApplicationModel>();
-        var storageManifest = await GetManifestWithBicep(model, storage.Resource);
-
-        var expectedStorageManifest = """
-            {
-              "type": "azure.bicep.v0",
-              "path": "storage.module.bicep",
-              "params": {
-                "storagesku": "{storagesku.value}"
-              }
-            }
-            """;
-        Assert.Equal(expectedStorageManifest, storageManifest.ManifestNode.ToString());
-
-        await Verify(storageManifest.BicepText, extension: "bicep");
-
-        var storageRoles = Assert.Single(model.Resources.OfType<AzureProvisioningResource>(), r => r.Name == "storage-roles");
-        var storageRolesManifest = await GetManifestWithBicep(storageRoles, skipPreparer: true);
-        var expectedBicep = """
-            @description('The location for the resource(s) to be deployed.')
-            param location string = resourceGroup().location
-
-            param storage_outputs_name string
-
-            param principalType string
-
-            param principalId string
-
-            resource storage 'Microsoft.Storage/storageAccounts@2024-01-01' existing = {
-              name: storage_outputs_name
-            }
-
-            resource storage_StorageBlobDataContributor 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
-              name: guid(storage.id, principalId, subscriptionResourceId('Microsoft.Authorization/roleDefinitions', 'ba92f5b4-2d11-453d-a403-e96b0029c9fe'))
-              properties: {
-                principalId: principalId
-                roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', 'ba92f5b4-2d11-453d-a403-e96b0029c9fe')
-                principalType: principalType
-              }
-              scope: storage
-            }
-
-            resource storage_StorageTableDataContributor 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
-              name: guid(storage.id, principalId, subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '0a9a7e1f-b9d0-4cc4-a60d-0319b160aaa3'))
-              properties: {
-                principalId: principalId
-                roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '0a9a7e1f-b9d0-4cc4-a60d-0319b160aaa3')
-                principalType: principalType
-              }
-              scope: storage
-            }
-
-            resource storage_StorageQueueDataContributor 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
-              name: guid(storage.id, principalId, subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '974c5e8b-45b9-4653-ba55-5f855dd0fb88'))
-              properties: {
-                principalId: principalId
-                roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '974c5e8b-45b9-4653-ba55-5f855dd0fb88')
-                principalType: principalType
-              }
-              scope: storage
-            }
-            """;
-        output.WriteLine(storageRolesManifest.BicepText);
-        Assert.Equal(expectedBicep, storageRolesManifest.BicepText);
-
-        // Check blob resource.
-
-        var connectionStringBlobResource = (IResourceWithConnectionString)blob.Resource;
-
-        Assert.Equal("https://myblob", await connectionStringBlobResource.GetConnectionStringAsync());
-        var expectedBlobManifest = """
-            {
-              "type": "value.v0",
-              "connectionString": "{storage.outputs.blobEndpoint}"
-            }
-            """;
-        var blobManifest = await ManifestUtils.GetManifest(blob.Resource);
-        Assert.Equal(expectedBlobManifest, blobManifest.ToString());
-
-        // Check queue resource.
-        var connectionStringQueueResource = (IResourceWithConnectionString)queue.Resource;
-
-        Assert.Equal("https://myqueue", await connectionStringQueueResource.GetConnectionStringAsync());
-        var expectedQueueManifest = """
-            {
-              "type": "value.v0",
-              "connectionString": "{storage.outputs.queueEndpoint}"
-            }
-            """;
-        var queueManifest = await ManifestUtils.GetManifest(queue.Resource);
-        Assert.Equal(expectedQueueManifest, queueManifest.ToString());
-
-        // Check table resource.
-        var connectionStringTableResource = (IResourceWithConnectionString)table.Resource;
-
-        Assert.Equal("https://mytable", await connectionStringTableResource.GetConnectionStringAsync());
-        var expectedTableManifest = """
-            {
-              "type": "value.v0",
-              "connectionString": "{storage.outputs.tableEndpoint}"
-            }
-            """;
-        var tableManifest = await ManifestUtils.GetManifest(table.Resource);
-        Assert.Equal(expectedTableManifest, tableManifest.ToString());
-    }
-
-    [Fact]
-    public async Task AddAzureStorageViaPublishModeEnableAllowSharedKeyAccessOverridesDefaultFalse()
-    {
-        using var builder = TestDistributedApplicationBuilder.Create(DistributedApplicationOperation.Publish);
-
-        var storagesku = builder.AddParameter("storagesku");
-        var storage = builder.AddAzureStorage("storage")
-            .ConfigureInfrastructure(infrastructure =>
-            {
-                var sa = infrastructure.GetProvisionableResources().OfType<StorageAccount>().Single();
-                sa.Sku = new StorageSku()
-                {
-                    Name = storagesku.AsProvisioningParameter(infrastructure)
-                };
-                sa.AllowSharedKeyAccess = true;
-            });
-
-        storage.Resource.Outputs["blobEndpoint"] = "https://myblob";
-        storage.Resource.Outputs["queueEndpoint"] = "https://myqueue";
-        storage.Resource.Outputs["tableEndpoint"] = "https://mytable";
-
-        // Check storage resource.
-        Assert.Equal("storage", storage.Resource.Name);
-
-        var storageManifest = await AzureManifestUtils.GetManifestWithBicep(storage.Resource);
-
-        var expectedStorageManifest = """
-            {
-              "type": "azure.bicep.v0",
-              "path": "storage.module.bicep",
-              "params": {
-                "storagesku": "{storagesku.value}"
-              }
-            }
-            """;
-
-        Assert.Equal(expectedStorageManifest, storageManifest.ManifestNode.ToString());
-
-        await Verify(storageManifest.BicepText, extension: "bicep");
-
-        // Check blob resource.
-        var blob = storage.AddBlobs("blob");
-
-        var connectionStringBlobResource = (IResourceWithConnectionString)blob.Resource;
-
-        Assert.Equal("https://myblob", await connectionStringBlobResource.GetConnectionStringAsync());
-        var expectedBlobManifest = """
-            {
-              "type": "value.v0",
-              "connectionString": "{storage.outputs.blobEndpoint}"
-            }
-            """;
-        var blobManifest = await ManifestUtils.GetManifest(blob.Resource);
-        Assert.Equal(expectedBlobManifest, blobManifest.ToString());
-
-        // Check queue resource.
-        var queue = storage.AddQueues("queue");
-
-        var connectionStringQueueResource = (IResourceWithConnectionString)queue.Resource;
-
-        Assert.Equal("https://myqueue", await connectionStringQueueResource.GetConnectionStringAsync());
-        var expectedQueueManifest = """
-            {
-              "type": "value.v0",
-              "connectionString": "{storage.outputs.queueEndpoint}"
-            }
-            """;
-        var queueManifest = await ManifestUtils.GetManifest(queue.Resource);
-        Assert.Equal(expectedQueueManifest, queueManifest.ToString());
-
-        // Check table resource.
-        var table = storage.AddTables("table");
-
-        var connectionStringTableResource = (IResourceWithConnectionString)table.Resource;
-
-        Assert.Equal("https://mytable", await connectionStringTableResource.GetConnectionStringAsync());
-        var expectedTableManifest = """
-            {
-              "type": "value.v0",
-              "connectionString": "{storage.outputs.tableEndpoint}"
-            }
-            """;
-        var tableManifest = await ManifestUtils.GetManifest(table.Resource);
-        Assert.Equal(expectedTableManifest, tableManifest.ToString());
-    }
-
-    [Fact]
-    public async Task AddAzureSearch()
-    {
-        using var builder = TestDistributedApplicationBuilder.Create();
-
-        // Add search and parameterize the SKU
-        var sku = builder.AddParameter("searchSku");
-        var search = builder.AddAzureSearch("search")
-            .ConfigureInfrastructure(infrastructure =>
-            {
-                var search = infrastructure.GetProvisionableResources().OfType<SearchService>().Single();
-                search.SearchSkuName = sku.AsProvisioningParameter(infrastructure);
-            });
-
-        // Pretend we deployed it
-        const string fakeConnectionString = "mysearchconnectionstring";
-        search.Resource.Outputs["connectionString"] = fakeConnectionString;
-
-        var connectionStringResource = (IResourceWithConnectionString)search.Resource;
-
-        // Validate the resource
-        Assert.Equal("search", search.Resource.Name);
-        Assert.Equal("{search.outputs.connectionString}", connectionStringResource.ConnectionStringExpression.ValueExpression);
-        Assert.Equal(fakeConnectionString, await connectionStringResource.GetConnectionStringAsync());
-
-        using var app = builder.Build();
-        var model = app.Services.GetRequiredService<DistributedApplicationModel>();
-        var manifest = await GetManifestWithBicep(model, search.Resource);
-
-        // Validate the manifest
-        var expectedManifest =
-            """
-            {
-              "type": "azure.bicep.v0",
-              "connectionString": "{search.outputs.connectionString}",
-              "path": "search.module.bicep",
-              "params": {
-                "searchSku": "{searchSku.value}"
-              }
-            }
-            """;
-        Assert.Equal(expectedManifest, manifest.ManifestNode.ToString());
-
-        await Verify(manifest.BicepText, extension: "bicep");
-
-        var searchRoles = Assert.Single(model.Resources.OfType<AzureProvisioningResource>(), r => r.Name == "search-roles");
-        var searchRolesManifest = await GetManifestWithBicep(searchRoles, skipPreparer: true);
-        var expectedBicep = """
-            @description('The location for the resource(s) to be deployed.')
-            param location string = resourceGroup().location
-
-            param search_outputs_name string
-
-            param principalType string
-
-            param principalId string
-
-            resource search 'Microsoft.Search/searchServices@2023-11-01' existing = {
-              name: search_outputs_name
-            }
-
-            resource search_SearchIndexDataContributor 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
-              name: guid(search.id, principalId, subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '8ebe5a00-799e-43f5-93ac-243d3dce84a7'))
-              properties: {
-                principalId: principalId
-                roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '8ebe5a00-799e-43f5-93ac-243d3dce84a7')
-                principalType: principalType
-              }
-              scope: search
-            }
-
-            resource search_SearchServiceContributor 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
-              name: guid(search.id, principalId, subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '7ca78c08-252a-4471-8644-bb5ff32d4ba0'))
-              properties: {
-                principalId: principalId
-                roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '7ca78c08-252a-4471-8644-bb5ff32d4ba0')
-                principalType: principalType
-              }
-              scope: search
-            }
-            """;
-        output.WriteLine(searchRolesManifest.BicepText);
-        Assert.Equal(expectedBicep, searchRolesManifest.BicepText);
-    }
-
-    [Fact]
-    public async Task PublishAsConnectionString()
-    {
-        using var builder = TestDistributedApplicationBuilder.Create();
-
-        var ai = builder.AddAzureApplicationInsights("ai").PublishAsConnectionString();
-        var serviceBus = builder.AddAzureServiceBus("servicebus").PublishAsConnectionString();
-
-        var serviceA = builder.AddProject<ProjectA>("serviceA", o => o.ExcludeLaunchProfile = true)
-            .WithReference(ai)
-            .WithReference(serviceBus);
-
-        var aiManifest = await ManifestUtils.GetManifest(ai.Resource);
-        Assert.Equal("{ai.value}", aiManifest["connectionString"]?.ToString());
-        Assert.Equal("parameter.v0", aiManifest["type"]?.ToString());
-
-        var serviceBusManifest = await ManifestUtils.GetManifest(serviceBus.Resource);
-        Assert.Equal("{servicebus.value}", serviceBusManifest["connectionString"]?.ToString());
-        Assert.Equal("parameter.v0", serviceBusManifest["type"]?.ToString());
-
-        var serviceManifest = await ManifestUtils.GetManifest(serviceA.Resource);
-        Assert.Equal("{ai.connectionString}", serviceManifest["env"]?["APPLICATIONINSIGHTS_CONNECTION_STRING"]?.ToString());
-        Assert.Equal("{servicebus.connectionString}", serviceManifest["env"]?["ConnectionStrings__servicebus"]?.ToString());
-    }
-
-    [Theory]
-    [InlineData(false, false)]
-    [InlineData(false, true)]
-    [InlineData(true, false)]
-    [InlineData(true, true)]
-    public async Task AddAzureOpenAI(bool overrideLocalAuthDefault, bool useObsoleteApis)
-    {
-        using var builder = TestDistributedApplicationBuilder.Create();
-
-        IEnumerable<CognitiveServicesAccountDeployment>? aiDeployments = null;
-        var openai = builder.AddAzureOpenAI("openai")
-            .ConfigureInfrastructure(infrastructure =>
-            {
-                aiDeployments = infrastructure.GetProvisionableResources().OfType<CognitiveServicesAccountDeployment>();
-
-                if (overrideLocalAuthDefault)
-                {
-                    var account = infrastructure.GetProvisionableResources().OfType<CognitiveServicesAccount>().Single();
-                    account.Properties.DisableLocalAuth = false;
-                }
-            });
-
-        if (useObsoleteApis)
-        {
-#pragma warning disable CS0618 // Type or member is obsolete
-            openai.AddDeployment(new("mymodel", "gpt-35-turbo", "0613", "Basic", 4))
-                .AddDeployment(new("embedding-model", "text-embedding-ada-002", "2", "Basic", 4));
-#pragma warning restore CS0618 // Type or member is obsolete
-        }
-        else
-        {
-            openai.AddDeployment("mymodel", "gpt-35-turbo", "0613")
-                .WithProperties(d =>
-                {
-                    d.SkuName = "Basic";
-                    d.SkuCapacity = 4;
-                });
-            openai.AddDeployment("embedding-model", "text-embedding-ada-002", "2")
-                .WithProperties(d =>
-                {
-                    d.SkuName = "Basic";
-                    d.SkuCapacity = 4;
-                });
-        }
-
-        using var app = builder.Build();
-        var model = app.Services.GetRequiredService<DistributedApplicationModel>();
-        var manifest = await GetManifestWithBicep(model, openai.Resource);
-
-        Assert.NotNull(aiDeployments);
-        Assert.Collection(
-            aiDeployments,
-            deployment => Assert.Equal("mymodel", deployment.Name.Value),
-            deployment => Assert.Equal("embedding-model", deployment.Name.Value));
-
-        var expectedManifest = """
-            {
-              "type": "azure.bicep.v0",
-              "connectionString": "{openai.outputs.connectionString}",
-              "path": "openai.module.bicep"
-            }
-            """;
-        Assert.Equal(expectedManifest, manifest.ManifestNode.ToString());
-
-        await Verify(manifest.BicepText, extension: "bicep");
-
-        var openaiRoles = Assert.Single(model.Resources.OfType<AzureProvisioningResource>(), r => r.Name == "openai-roles");
-        var openaiRolesManifest = await GetManifestWithBicep(openaiRoles, skipPreparer: true);
-        var expectedBicep = """
-            @description('The location for the resource(s) to be deployed.')
-            param location string = resourceGroup().location
-
-            param openai_outputs_name string
-
-            param principalType string
-
-            param principalId string
-
-            resource openai 'Microsoft.CognitiveServices/accounts@2024-10-01' existing = {
-              name: openai_outputs_name
-            }
-
-            resource openai_CognitiveServicesOpenAIContributor 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
-              name: guid(openai.id, principalId, subscriptionResourceId('Microsoft.Authorization/roleDefinitions', 'a001fd3d-188f-4b5d-821b-7da978bf7442'))
-              properties: {
-                principalId: principalId
-                roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', 'a001fd3d-188f-4b5d-821b-7da978bf7442')
-                principalType: principalType
-              }
-              scope: openai
-            }
-            """;
-        output.WriteLine(openaiRolesManifest.BicepText);
-        Assert.Equal(expectedBicep, openaiRolesManifest.BicepText);
-    }
-
-    [Fact]
-    public void ConfigureInfrastructureMustNotBeNull()
-    {
-        using var builder = TestDistributedApplicationBuilder.Create();
-
-        var provisioningResource = builder.AddAzureInfrastructure("infrastructure", r =>
-        {
-            r.Add(new KeyVaultService("kv"));
-        });
-
-        var ex = Assert.Throws<ArgumentNullException>(() => provisioningResource.ConfigureInfrastructure(null!));
-        Assert.Equal("configure", ex.ParamName);
-    }
-
-    [Fact]
-    public async Task InfrastructureCanBeMutatedAfterCreation()
-    {
-        using var builder = TestDistributedApplicationBuilder.Create();
-
-        var provisioningResource = builder.AddAzureInfrastructure("infrastructure", r =>
-        {
-            r.Add(new KeyVaultService("kv")
-            {
-                Properties = new KeyVaultProperties()
-                {
-                    TenantId = BicepFunction.GetTenant().TenantId,
-                    Sku = new KeyVaultSku()
-                    {
-                        Family = KeyVaultSkuFamily.A,
-                        Name = KeyVaultSkuName.Standard
-                    },
-                    EnableRbacAuthorization = true
-                }
-            });
-        })
-        .ConfigureInfrastructure(r =>
-        {
-            var vault = r.GetProvisionableResources().OfType<KeyVaultService>().Single();
-            Assert.NotNull(vault);
-
-            r.Add(new ProvisioningOutput("vaultUri", typeof(string))
-            {
-                Value = vault.Properties.VaultUri
-            });
-        })
-        .ConfigureInfrastructure(r =>
-        {
-            var vault = r.GetProvisionableResources().OfType<KeyVaultService>().Single();
-            Assert.NotNull(vault);
-
-            r.Add(new KeyVaultSecret("secret")
-            {
-                Parent = vault,
-                Name = "kvs",
-                Properties = new SecretProperties { Value = "00000000-0000-0000-0000-000000000000" }
-            });
-        });
-
-        var (manifest, bicep) = await AzureManifestUtils.GetManifestWithBicep(provisioningResource.Resource);
-
-        var expectedManifest = """
-            {
-              "type": "azure.bicep.v0",
-              "path": "infrastructure.module.bicep"
-            }
-            """;
-        Assert.Equal(expectedManifest, manifest.ToString());
-
-        await Verify(bicep, extension: "bicep");
-    }
-
-    [UnsafeAccessor(UnsafeAccessorKind.Method, Name = "ExecuteBeforeStartHooksAsync")]
-    private static extern Task ExecuteBeforeStartHooksAsync(DistributedApplication app, CancellationToken cancellationToken);
-
-    private sealed class ProjectA : IProjectMetadata
-    {
-        public string ProjectPath => "projectA";
-    }
 }
---FILE---
@@ -2,9 +2,11 @@
 // The .NET Foundation licenses this file to you under the MIT license.
 
 using System.Globalization;
+using System.Runtime.CompilerServices;
 using Aspire.Hosting.ApplicationModel;
 using Aspire.Hosting.Tests.Utils;
 using Aspire.Hosting.Utils;
+using Azure.Provisioning.CosmosDB;
 using Microsoft.Extensions.DependencyInjection;
 using static Aspire.Hosting.Utils.AzureManifestUtils;
 
@@ -257,4 +259,289 @@ public async Task AddAzureCosmosDatabase_WorksWithAccessKeyAuth_ChildResources()
 
         await Verify(manifest.BicepText, extension: "bicep");
     }
+    
+    [Fact]
+    public async Task AddAzureCosmosDBEmulator()
+    {
+        using var builder = TestDistributedApplicationBuilder.Create();
+
+        var cosmos = builder.AddAzureCosmosDB("cosmos").RunAsEmulator(e =>
+        {
+            e.WithEndpoint("emulator", e => e.AllocatedEndpoint = new(e, "localost", 10001));
+        });
+
+        Assert.True(cosmos.Resource.IsContainer());
+
+        var csExpr = cosmos.Resource.ConnectionStringExpression;
+        var cs = await csExpr.GetValueAsync(CancellationToken.None);
+
+        var prefix = "AccountKey=C2y6yDjf5/R+ob0N8A7Cgv30VRDJIWEHLM+4QDU5DE2nQ9nDuVTqobD4b8mGGyPMbIZnqyMsEcaGQy67XIw/Jw==;AccountEndpoint=";
+        Assert.Equal(prefix + "https://{cosmos.bindings.emulator.host}:{cosmos.bindings.emulator.port};DisableServerCertificateValidation=True;", csExpr.ValueExpression);
+        Assert.Equal(prefix + "https://127.0.0.1:10001;DisableServerCertificateValidation=True;", cs);
+        Assert.Equal(cs, await ((IResourceWithConnectionString)cosmos.Resource).GetConnectionStringAsync());
+    }
+
+    [Fact]
+    public async Task AddAzureCosmosDB_WithAccessKeyAuthentication_NoKeyVaultWithEmulator()
+    {
+        using var builder = TestDistributedApplicationBuilder.Create();
+
+        builder.AddAzureCosmosDB("cosmos").WithAccessKeyAuthentication().RunAsEmulator();
+
+#pragma warning disable ASPIRECOSMOSDB001
+        builder.AddAzureCosmosDB("cosmos2").WithAccessKeyAuthentication().RunAsPreviewEmulator();
+#pragma warning restore ASPIRECOSMOSDB001
+
+        var app = builder.Build();
+        var model = app.Services.GetRequiredService<DistributedApplicationModel>();
+        await ExecuteBeforeStartHooksAsync(app, CancellationToken.None);
+
+        Assert.Empty(model.Resources.OfType<AzureKeyVaultResource>());
+    }
+
+    [Theory]
+    [InlineData(null)]
+    [InlineData("mykeyvault")]
+    public async Task AddAzureCosmosDBViaRunMode_WithAccessKeyAuthentication(string? kvName)
+    {
+        using var builder = TestDistributedApplicationBuilder.Create();
+
+        IEnumerable<CosmosDBSqlDatabase>? callbackDatabases = null;
+        var cosmos = builder.AddAzureCosmosDB("cosmos")
+            .ConfigureInfrastructure(infrastructure =>
+            {
+                callbackDatabases = infrastructure.GetProvisionableResources().OfType<CosmosDBSqlDatabase>();
+            });
+
+        if (kvName is null)
+        {
+            kvName = "cosmos-kv";
+            cosmos.WithAccessKeyAuthentication();
+        }
+        else
+        {
+            cosmos.WithAccessKeyAuthentication(builder.AddAzureKeyVault(kvName));
+        }
+
+        var db = cosmos.AddCosmosDatabase("db", databaseName: "mydatabase");
+        db.AddContainer("container", "mypartitionkeypath", containerName: "mycontainer");
+
+        var app = builder.Build();
+
+        await ExecuteBeforeStartHooksAsync(app, CancellationToken.None);
+
+        var model = app.Services.GetRequiredService<DistributedApplicationModel>();
+
+        var kv = model.Resources.OfType<AzureKeyVaultResource>().Single();
+
+        Assert.Equal(kvName, kv.Name);
+
+        var secrets = new Dictionary<string, string>
+        {
+            ["connectionstrings--cosmos"] = "mycosmosconnectionstring"
+        };
+
+        kv.SecretResolver = (secretRef, _) =>
+        {
+            if (!secrets.TryGetValue(secretRef.SecretName, out var value))
+            {
+                return Task.FromResult<string?>(null);
+            }
+
+            return Task.FromResult<string?>(value);
+        };
+
+        var manifest = await AzureManifestUtils.GetManifestWithBicep(cosmos.Resource);
+
+        var expectedManifest = $$"""
+                               {
+                                 "type": "azure.bicep.v0",
+                                 "connectionString": "{{{kvName}}.secrets.connectionstrings--cosmos}",
+                                 "path": "cosmos.module.bicep",
+                                 "params": {
+                                   "keyVaultName": "{{{kvName}}.outputs.name}"
+                                 }
+                               }
+                               """;
+        var m = manifest.ManifestNode.ToString();
+        output.WriteLine(m);
+
+        Assert.Equal(expectedManifest, manifest.ManifestNode.ToString());
+
+        await Verify(manifest.BicepText, extension: "bicep");
+
+        Assert.NotNull(callbackDatabases);
+        Assert.Collection(
+            callbackDatabases,
+            (database) => Assert.Equal("mydatabase", database.Name.Value)
+            );
+
+        var connectionStringResource = (IResourceWithConnectionString)cosmos.Resource;
+
+        Assert.Equal("cosmos", cosmos.Resource.Name);
+        Assert.Equal("mycosmosconnectionstring", await connectionStringResource.GetConnectionStringAsync());
+    }
+
+    [Fact]
+    public async Task AddAzureCosmosDBViaRunMode_NoAccessKeyAuthentication()
+    {
+        using var builder = TestDistributedApplicationBuilder.Create();
+
+        IEnumerable<CosmosDBSqlDatabase>? callbackDatabases = null;
+        var cosmos = builder.AddAzureCosmosDB("cosmos")
+            .ConfigureInfrastructure(infrastructure =>
+            {
+                callbackDatabases = infrastructure.GetProvisionableResources().OfType<CosmosDBSqlDatabase>();
+            });
+        var db = cosmos.AddCosmosDatabase("mydatabase");
+        db.AddContainer("mycontainer", "mypartitionkeypath");
+
+        cosmos.Resource.Outputs["connectionString"] = "mycosmosconnectionstring";
+
+        var manifest = await AzureManifestUtils.GetManifestWithBicep(cosmos.Resource);
+
+        var expectedManifest = """
+                               {
+                                 "type": "azure.bicep.v0",
+                                 "connectionString": "{cosmos.outputs.connectionString}",
+                                 "path": "cosmos.module.bicep"
+                               }
+                               """;
+
+        output.WriteLine(manifest.ManifestNode.ToString());
+        Assert.Equal(expectedManifest, manifest.ManifestNode.ToString());
+
+        await Verify(manifest.BicepText, extension: "bicep");
+
+        Assert.NotNull(callbackDatabases);
+        Assert.Collection(
+            callbackDatabases,
+            (database) => Assert.Equal("mydatabase", database.Name.Value)
+            );
+
+        var connectionStringResource = (IResourceWithConnectionString)cosmos.Resource;
+
+        Assert.Equal("cosmos", cosmos.Resource.Name);
+        Assert.Equal("mycosmosconnectionstring", await connectionStringResource.GetConnectionStringAsync());
+    }
+
+    [Theory]
+    [InlineData("mykeyvault")]
+    [InlineData(null)]
+    public async Task AddAzureCosmosDBViaPublishMode_WithAccessKeyAuthentication(string? kvName)
+    {
+        using var builder = TestDistributedApplicationBuilder.Create(DistributedApplicationOperation.Publish);
+
+        IEnumerable<CosmosDBSqlDatabase>? callbackDatabases = null;
+        var cosmos = builder.AddAzureCosmosDB("cosmos")
+            .ConfigureInfrastructure(infrastructure =>
+            {
+                callbackDatabases = infrastructure.GetProvisionableResources().OfType<CosmosDBSqlDatabase>();
+            });
+
+        if (kvName is null)
+        {
+            kvName = "cosmos-kv";
+            cosmos.WithAccessKeyAuthentication();
+        }
+        else
+        {
+            cosmos.WithAccessKeyAuthentication(builder.AddAzureKeyVault(kvName));
+        }
+
+        var db = cosmos.AddCosmosDatabase("mydatabase");
+        db.AddContainer("mycontainer", "mypartitionkeypath");
+
+        var kv = builder.CreateResourceBuilder<AzureKeyVaultResource>(kvName);
+
+        var secrets = new Dictionary<string, string>
+        {
+            ["connectionstrings--cosmos"] = "mycosmosconnectionstring"
+        };
+
+        kv.Resource.SecretResolver = (secretRef, _) =>
+        {
+            if (!secrets.TryGetValue(secretRef.SecretName, out var value))
+            {
+                return Task.FromResult<string?>(null);
+            }
+
+            return Task.FromResult<string?>(value);
+        };
+
+        var manifest = await AzureManifestUtils.GetManifestWithBicep(cosmos.Resource);
+
+        var expectedManifest = $$"""
+                               {
+                                 "type": "azure.bicep.v0",
+                                 "connectionString": "{{{kvName}}.secrets.connectionstrings--cosmos}",
+                                 "path": "cosmos.module.bicep",
+                                 "params": {
+                                   "keyVaultName": "{{{kvName}}.outputs.name}"
+                                 }
+                               }
+                               """;
+
+        var m = manifest.ManifestNode.ToString();
+
+        output.WriteLine(m);
+        Assert.Equal(expectedManifest, m);
+
+        await Verify(manifest.BicepText, extension: "bicep");
+
+        Assert.NotNull(callbackDatabases);
+        Assert.Collection(
+            callbackDatabases,
+            (database) => Assert.Equal("mydatabase", database.Name.Value)
+            );
+
+        var connectionStringResource = (IResourceWithConnectionString)cosmos.Resource;
+
+        Assert.Equal("cosmos", cosmos.Resource.Name);
+        Assert.Equal("mycosmosconnectionstring", await connectionStringResource.GetConnectionStringAsync());
+    }
+
+    [Fact]
+    public async Task AddAzureCosmosDBViaPublishMode_NoAccessKeyAuthentication()
+    {
+        using var builder = TestDistributedApplicationBuilder.Create(DistributedApplicationOperation.Publish);
+
+        IEnumerable<CosmosDBSqlDatabase>? callbackDatabases = null;
+        var cosmos = builder.AddAzureCosmosDB("cosmos")
+            .ConfigureInfrastructure(infrastructure =>
+            {
+                callbackDatabases = infrastructure.GetProvisionableResources().OfType<CosmosDBSqlDatabase>();
+            });
+        var db = cosmos.AddCosmosDatabase("mydatabase");
+        db.AddContainer("mycontainer", "mypartitionkeypath");
+
+        cosmos.Resource.Outputs["connectionString"] = "mycosmosconnectionstring";
+
+        var manifest = await AzureManifestUtils.GetManifestWithBicep(cosmos.Resource);
+
+        var expectedManifest = """
+                               {
+                                 "type": "azure.bicep.v0",
+                                 "connectionString": "{cosmos.outputs.connectionString}",
+                                 "path": "cosmos.module.bicep"
+                               }
+                               """;
+        Assert.Equal(expectedManifest, manifest.ManifestNode.ToString());
+
+        await Verify(manifest.BicepText, extension: "bicep");
+
+        Assert.NotNull(callbackDatabases);
+        Assert.Collection(
+            callbackDatabases,
+            (database) => Assert.Equal("mydatabase", database.Name.Value)
+            );
+
+        var connectionStringResource = (IResourceWithConnectionString)cosmos.Resource;
+
+        Assert.Equal("cosmos", cosmos.Resource.Name);
+        Assert.Equal("mycosmosconnectionstring", await connectionStringResource.GetConnectionStringAsync());
+    }
+    
+    [UnsafeAccessor(UnsafeAccessorKind.Method, Name = "ExecuteBeforeStartHooksAsync")]
+    private static extern Task ExecuteBeforeStartHooksAsync(DistributedApplication app, CancellationToken cancellationToken);
 }
---FILE---
@@ -0,0 +1,109 @@
+// Licensed to the .NET Foundation under one or more agreements.
+// The .NET Foundation licenses this file to you under the MIT license.
+
+using Aspire.Hosting.Utils;
+using Azure.Provisioning;
+using Azure.Provisioning.Storage;
+
+namespace Aspire.Hosting.Azure.Tests;
+
+public class AzureInfrastructureExtensionsTests
+{
+    [Fact]
+    public async Task AddAzureInfrastructureGeneratesCorrectManifestEntry()
+    {
+        using var builder = TestDistributedApplicationBuilder.Create();
+        var infrastructure1 = builder.AddAzureInfrastructure("infrastructure1", (infrastructure) =>
+        {
+            var storage = new StorageAccount("storage")
+            {
+                Kind = StorageKind.StorageV2,
+                Sku = new StorageSku() { Name = StorageSkuName.StandardLrs }
+            };
+            infrastructure.Add(storage);
+            infrastructure.Add(new ProvisioningOutput("storageAccountName", typeof(string)) { Value = storage.Name });
+        });
+
+        var manifest = await ManifestUtils.GetManifest(infrastructure1.Resource);
+        Assert.Equal("azure.bicep.v0", manifest["type"]?.ToString());
+        Assert.Equal("infrastructure1.module.bicep", manifest["path"]?.ToString());
+    }
+
+    [Fact]
+    public async Task AssignParameterPopulatesParametersEverywhere()
+    {
+        using var builder = TestDistributedApplicationBuilder.Create();
+        builder.Configuration["Parameters:skuName"] = "Standard_ZRS";
+
+        var skuName = builder.AddParameter("skuName");
+
+        AzureResourceInfrastructure? moduleInfrastructure = null;
+        var infrastructure1 = builder.AddAzureInfrastructure("infrastructure1", (infrastructure) =>
+        {
+            var storage = new StorageAccount("storage")
+            {
+                Kind = StorageKind.StorageV2,
+                Sku = new StorageSku() { Name = skuName.AsProvisioningParameter(infrastructure) }
+            };
+            infrastructure.Add(storage);
+            moduleInfrastructure = infrastructure;
+        });
+
+        var manifest = await ManifestUtils.GetManifest(infrastructure1.Resource);
+
+        Assert.NotNull(moduleInfrastructure);
+        var infrastructureParameters = moduleInfrastructure.GetParameters().DistinctBy(x => x.BicepIdentifier);
+        var infrastructureParametersLookup = infrastructureParameters.ToDictionary(p => p.BicepIdentifier);
+        Assert.True(infrastructureParametersLookup.ContainsKey("skuName"));
+
+        var expectedManifest = """
+            {
+              "type": "azure.bicep.v0",
+              "path": "infrastructure1.module.bicep",
+              "params": {
+                "skuName": "{skuName.value}"
+              }
+            }
+            """;
+        Assert.Equal(expectedManifest, manifest.ToString());
+    }
+
+    [Fact]
+    public async Task AssignParameterWithSpecifiedNamePopulatesParametersEverywhere()
+    {
+        using var builder = TestDistributedApplicationBuilder.Create();
+        builder.Configuration["Parameters:skuName"] = "Standard_ZRS";
+
+        var skuName = builder.AddParameter("skuName");
+
+        AzureResourceInfrastructure? moduleInfrastructure = null;
+        var infrastructure1 = builder.AddAzureInfrastructure("infrastructure1", (infrastructure) =>
+        {
+            var storage = new StorageAccount("storage")
+            {
+                Kind = StorageKind.StorageV2,
+                Sku = new StorageSku() { Name = skuName.AsProvisioningParameter(infrastructure, parameterName: "sku") }
+            };
+            infrastructure.Add(storage);
+            moduleInfrastructure = infrastructure;
+        });
+
+        var manifest = await ManifestUtils.GetManifest(infrastructure1.Resource);
+
+        Assert.NotNull(moduleInfrastructure);
+        var infrastructureParameters = moduleInfrastructure.GetParameters().DistinctBy(x => x.BicepIdentifier);
+        var infrastructureParametersLookup = infrastructureParameters.ToDictionary(p => p.BicepIdentifier);
+        Assert.True(infrastructureParametersLookup.ContainsKey("sku"));
+
+        var expectedManifest = """
+            {
+              "type": "azure.bicep.v0",
+              "path": "infrastructure1.module.bicep",
+              "params": {
+                "sku": "{skuName.value}"
+              }
+            }
+            """;
+        Assert.Equal(expectedManifest, manifest.ToString());
+    }
+}
\ No newline at end of file
---FILE---
@@ -0,0 +1,31 @@
+// Licensed to the .NET Foundation under one or more agreements.
+// The .NET Foundation licenses this file to you under the MIT license.
+
+using Aspire.Hosting.Utils;
+
+namespace Aspire.Hosting.Azure.Tests;
+
+public class AzureLogAnalyticsWorkspaceExtensionsTests
+{
+    [Fact]
+    public async Task AddLogAnalyticsWorkspace()
+    {
+        using var builder = TestDistributedApplicationBuilder.Create();
+
+        var logAnalyticsWorkspace = builder.AddAzureLogAnalyticsWorkspace("logAnalyticsWorkspace");
+
+        Assert.Equal("logAnalyticsWorkspace", logAnalyticsWorkspace.Resource.Name);
+        Assert.Equal("{logAnalyticsWorkspace.outputs.logAnalyticsWorkspaceId}", logAnalyticsWorkspace.Resource.WorkspaceId.ValueExpression);
+
+        var appInsightsManifest = await AzureManifestUtils.GetManifestWithBicep(logAnalyticsWorkspace.Resource);
+        var expectedManifest = """
+           {
+             "type": "azure.bicep.v0",
+             "path": "logAnalyticsWorkspace.module.bicep"
+           }
+           """;
+        Assert.Equal(expectedManifest, appInsightsManifest.ManifestNode.ToString());
+
+        await Verify(appInsightsManifest.BicepText, extension: "bicep");
+    }
+}
\ No newline at end of file
---FILE---
@@ -0,0 +1,109 @@
+// Licensed to the .NET Foundation under one or more agreements.
+// The .NET Foundation licenses this file to you under the MIT license.
+
+using Aspire.Hosting.ApplicationModel;
+using Aspire.Hosting.Utils;
+using Azure.Provisioning.CognitiveServices;
+using Microsoft.Extensions.DependencyInjection;
+using static Aspire.Hosting.Utils.AzureManifestUtils;
+
+namespace Aspire.Hosting.Azure.Tests;
+
+public class AzureOpenAIExtensionsTests(ITestOutputHelper output)
+{
+    [Theory]
+    [InlineData(false, false)]
+    [InlineData(false, true)]
+    [InlineData(true, false)]
+    [InlineData(true, true)]
+    public async Task AddAzureOpenAI(bool overrideLocalAuthDefault, bool useObsoleteApis)
+    {
+        using var builder = TestDistributedApplicationBuilder.Create();
+
+        IEnumerable<CognitiveServicesAccountDeployment>? aiDeployments = null;
+        var openai = builder.AddAzureOpenAI("openai")
+            .ConfigureInfrastructure(infrastructure =>
+            {
+                aiDeployments = infrastructure.GetProvisionableResources().OfType<CognitiveServicesAccountDeployment>();
+
+                if (overrideLocalAuthDefault)
+                {
+                    var account = infrastructure.GetProvisionableResources().OfType<CognitiveServicesAccount>().Single();
+                    account.Properties.DisableLocalAuth = false;
+                }
+            });
+
+        if (useObsoleteApis)
+        {
+#pragma warning disable CS0618 // Type or member is obsolete
+            openai.AddDeployment(new("mymodel", "gpt-35-turbo", "0613", "Basic", 4))
+                .AddDeployment(new("embedding-model", "text-embedding-ada-002", "2", "Basic", 4));
+#pragma warning restore CS0618 // Type or member is obsolete
+        }
+        else
+        {
+            openai.AddDeployment("mymodel", "gpt-35-turbo", "0613")
+                .WithProperties(d =>
+                {
+                    d.SkuName = "Basic";
+                    d.SkuCapacity = 4;
+                });
+            openai.AddDeployment("embedding-model", "text-embedding-ada-002", "2")
+                .WithProperties(d =>
+                {
+                    d.SkuName = "Basic";
+                    d.SkuCapacity = 4;
+                });
+        }
+
+        using var app = builder.Build();
+        var model = app.Services.GetRequiredService<DistributedApplicationModel>();
+        var manifest = await GetManifestWithBicep(model, openai.Resource);
+
+        Assert.NotNull(aiDeployments);
+        Assert.Collection(
+            aiDeployments,
+            deployment => Assert.Equal("mymodel", deployment.Name.Value),
+            deployment => Assert.Equal("embedding-model", deployment.Name.Value));
+
+        var expectedManifest = """
+            {
+              "type": "azure.bicep.v0",
+              "connectionString": "{openai.outputs.connectionString}",
+              "path": "openai.module.bicep"
+            }
+            """;
+        Assert.Equal(expectedManifest, manifest.ManifestNode.ToString());
+
+        await Verify(manifest.BicepText, extension: "bicep");
+
+        var openaiRoles = Assert.Single(model.Resources.OfType<AzureProvisioningResource>(), r => r.Name == "openai-roles");
+        var openaiRolesManifest = await GetManifestWithBicep(openaiRoles, skipPreparer: true);
+        var expectedBicep = """
+            @description('The location for the resource(s) to be deployed.')
+            param location string = resourceGroup().location
+
+            param openai_outputs_name string
+
+            param principalType string
+
+            param principalId string
+
+            resource openai 'Microsoft.CognitiveServices/accounts@2024-10-01' existing = {
+              name: openai_outputs_name
+            }
+
+            resource openai_CognitiveServicesOpenAIContributor 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
+              name: guid(openai.id, principalId, subscriptionResourceId('Microsoft.Authorization/roleDefinitions', 'a001fd3d-188f-4b5d-821b-7da978bf7442'))
+              properties: {
+                principalId: principalId
+                roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', 'a001fd3d-188f-4b5d-821b-7da978bf7442')
+                principalType: principalType
+              }
+              scope: openai
+            }
+            """;
+        output.WriteLine(openaiRolesManifest.BicepText);
+        Assert.Equal(expectedBicep, openaiRolesManifest.BicepText);
+    }
+}
\ No newline at end of file
---FILE---
@@ -312,4 +312,193 @@ private sealed class Dummy1Annotation : IResourceAnnotation
     private sealed class Dummy2Annotation : IResourceAnnotation
     {
     }
+
+    [Fact]
+    public async Task AsAzurePostgresFlexibleServerViaRunMode()
+    {
+        using var builder = TestDistributedApplicationBuilder.Create();
+
+        builder.Configuration["Parameters:usr"] = "user";
+        builder.Configuration["Parameters:pwd"] = "password";
+
+        var usr = builder.AddParameter("usr");
+        var pwd = builder.AddParameter("pwd", secret: true);
+
+#pragma warning disable CS0618 // Type or member is obsolete
+        var postgres = builder.AddPostgres("postgres", usr, pwd).AsAzurePostgresFlexibleServer();
+        postgres.AddDatabase("db", "dbName");
+
+        Assert.True(postgres.Resource.TryGetLastAnnotation<ConnectionStringRedirectAnnotation>(out var connectionStringAnnotation));
+        var azurePostgres = (AzurePostgresResource)connectionStringAnnotation.Resource;
+#pragma warning restore CS0618 // Type or member is obsolete
+
+        var manifest = await AzureManifestUtils.GetManifestWithBicep(postgres.Resource);
+
+        // Setup to verify that connection strings is acquired via resource connectionstring redirct.
+        Assert.NotNull(azurePostgres);
+        azurePostgres.SecretOutputs["connectionString"] = "myconnectionstring";
+        Assert.Equal("myconnectionstring", await postgres.Resource.GetConnectionStringAsync(default));
+
+        var expectedManifest = """
+            {
+              "type": "azure.bicep.v0",
+              "connectionString": "{postgres.secretOutputs.connectionString}",
+              "path": "postgres.module.bicep",
+              "params": {
+                "administratorLogin": "{usr.value}",
+                "administratorLoginPassword": "{pwd.value}",
+                "keyVaultName": ""
+              }
+            }
+            """;
+        Assert.Equal(expectedManifest, manifest.ManifestNode.ToString());
+
+        await Verify(manifest.BicepText, extension: "bicep");
+    }
+
+    [Fact]
+    public async Task AsAzurePostgresFlexibleServerViaPublishMode()
+    {
+        using var builder = TestDistributedApplicationBuilder.Create(DistributedApplicationOperation.Publish);
+
+        builder.Configuration["Parameters:usr"] = "user";
+        builder.Configuration["Parameters:pwd"] = "password";
+
+        var usr = builder.AddParameter("usr");
+        var pwd = builder.AddParameter("pwd", secret: true);
+
+#pragma warning disable CS0618 // Type or member is obsolete
+        var postgres = builder.AddPostgres("postgres", usr, pwd).AsAzurePostgresFlexibleServer();
+        postgres.AddDatabase("db", "dbName");
+
+        Assert.True(postgres.Resource.TryGetLastAnnotation<ConnectionStringRedirectAnnotation>(out var connectionStringAnnotation));
+        var azurePostgres = (AzurePostgresResource)connectionStringAnnotation.Resource;
+#pragma warning restore CS0618 // Type or member is obsolete
+
+        var manifest = await AzureManifestUtils.GetManifestWithBicep(postgres.Resource);
+
+        // Setup to verify that connection strings is acquired via resource connectionstring redirct.
+        Assert.NotNull(azurePostgres);
+        azurePostgres.SecretOutputs["connectionString"] = "myconnectionstring";
+        Assert.Equal("myconnectionstring", await postgres.Resource.GetConnectionStringAsync(default));
+
+        var expectedManifest = """
+            {
+              "type": "azure.bicep.v0",
+              "connectionString": "{postgres.secretOutputs.connectionString}",
+              "path": "postgres.module.bicep",
+              "params": {
+                "administratorLogin": "{usr.value}",
+                "administratorLoginPassword": "{pwd.value}",
+                "keyVaultName": ""
+              }
+            }
+            """;
+        Assert.Equal(expectedManifest, manifest.ManifestNode.ToString());
+
+        await Verify(manifest.BicepText, extension: "bicep");
+    }
+
+    [Fact]
+    public async Task PublishAsAzurePostgresFlexibleServer()
+    {
+        using var builder = TestDistributedApplicationBuilder.Create();
+
+        builder.Configuration["Parameters:usr"] = "user";
+        builder.Configuration["Parameters:pwd"] = "password";
+
+        var usr = builder.AddParameter("usr");
+        var pwd = builder.AddParameter("pwd", secret: true);
+
+#pragma warning disable CS0618 // Type or member is obsolete
+        var postgres = builder.AddPostgres("postgres", usr, pwd).PublishAsAzurePostgresFlexibleServer();
+        postgres.AddDatabase("db");
+#pragma warning restore CS0618 // Type or member is obsolete
+
+        var manifest = await AzureManifestUtils.GetManifestWithBicep(postgres.Resource);
+
+        // Verify that when PublishAs variant is used, connection string acquisition
+        // still uses the local endpoint.
+        postgres.WithEndpoint("tcp", e => e.AllocatedEndpoint = new AllocatedEndpoint(e, "localhost", 1234));
+        var expectedConnectionString = $"Host=localhost;Port=1234;Username=user;Password=password";
+        Assert.Equal(expectedConnectionString, await postgres.Resource.GetConnectionStringAsync());
+
+        var expectedManifest = """
+            {
+              "type": "azure.bicep.v0",
+              "connectionString": "{postgres.secretOutputs.connectionString}",
+              "path": "postgres.module.bicep",
+              "params": {
+                "administratorLogin": "{usr.value}",
+                "administratorLoginPassword": "{pwd.value}",
+                "keyVaultName": ""
+              }
+            }
+            """;
+        Assert.Equal(expectedManifest, manifest.ManifestNode.ToString());
+    }
+
+    [Fact]
+    public async Task PublishAsAzurePostgresFlexibleServerNoUserPassParams()
+    {
+        using var builder = TestDistributedApplicationBuilder.Create();
+
+#pragma warning disable CS0618 // Type or member is obsolete
+        var postgres = builder.AddPostgres("postgres1")
+            .PublishAsAzurePostgresFlexibleServer(); // Because of InternalsVisibleTo
+
+        var manifest = await ManifestUtils.GetManifest(postgres.Resource);
+        var expectedManifest = """
+            {
+              "type": "azure.bicep.v0",
+              "connectionString": "{postgres1.secretOutputs.connectionString}",
+              "path": "postgres1.module.bicep",
+              "params": {
+                "administratorLogin": "{postgres1-username.value}",
+                "administratorLoginPassword": "{postgres1-password.value}",
+                "keyVaultName": ""
+              }
+            }
+            """;
+        Assert.Equal(expectedManifest, manifest.ToString());
+
+        var param = builder.AddParameter("param");
+
+        postgres = builder.AddPostgres("postgres2", userName: param)
+            .PublishAsAzurePostgresFlexibleServer();
+
+        manifest = await ManifestUtils.GetManifest(postgres.Resource);
+        expectedManifest = """
+            {
+              "type": "azure.bicep.v0",
+              "connectionString": "{postgres2.secretOutputs.connectionString}",
+              "path": "postgres2.module.bicep",
+              "params": {
+                "administratorLogin": "{param.value}",
+                "administratorLoginPassword": "{postgres2-password.value}",
+                "keyVaultName": ""
+              }
+            }
+            """;
+        Assert.Equal(expectedManifest, manifest.ToString());
+
+        postgres = builder.AddPostgres("postgres3", password: param)
+            .PublishAsAzurePostgresFlexibleServer();
+#pragma warning restore CS0618 // Type or member is obsolete
+
+        manifest = await ManifestUtils.GetManifest(postgres.Resource);
+        expectedManifest = """
+            {
+              "type": "azure.bicep.v0",
+              "connectionString": "{postgres3.secretOutputs.connectionString}",
+              "path": "postgres3.module.bicep",
+              "params": {
+                "administratorLogin": "{postgres3-username.value}",
+                "administratorLoginPassword": "{param.value}",
+                "keyVaultName": ""
+              }
+            }
+            """;
+        Assert.Equal(expectedManifest, manifest.ToString());
+    }
 }
---FILE---
@@ -2,6 +2,7 @@
 // The .NET Foundation licenses this file to you under the MIT license.
 
 using System.Net.Sockets;
+using System.Runtime.CompilerServices;
 using Aspire.Hosting.ApplicationModel;
 using Aspire.Hosting.Utils;
 using Microsoft.Extensions.DependencyInjection;
@@ -43,7 +44,7 @@ await Verify(manifest.ToString(), "json")
               .AppendContentAsFile(bicep, "bicep")
               .AppendContentAsFile(redisRolesManifest.ToString(), "json")
               .AppendContentAsFile(redisRolesBicep, "bicep");
-              
+
     }
 
     [Fact]
@@ -97,7 +98,7 @@ public async Task AddAzureRedisWithAccessKeyAuthentication(string? kvName)
         Assert.Equal(expectedManifest, m);
 
         await Verify(manifest.BicepText, extension: "bicep");
-            
+
     }
 
     [Fact]
@@ -194,4 +195,40 @@ private sealed class Dummy1Annotation : IResourceAnnotation
     private sealed class Dummy2Annotation : IResourceAnnotation
     {
     }
-}
+
+    [Fact]
+    public async Task PublishAsRedisPublishesRedisAsAzureRedisInfrastructure()
+    {
+        using var builder = TestDistributedApplicationBuilder.Create();
+
+#pragma warning disable CS0618 // Type or member is obsolete
+        var redis = builder.AddRedis("cache")
+            .WithEndpoint("tcp", e => e.AllocatedEndpoint = new AllocatedEndpoint(e, "localhost", 12455))
+            .PublishAsAzureRedis();
+#pragma warning restore CS0618 // Type or member is obsolete
+
+        Assert.True(redis.Resource.IsContainer());
+        Assert.NotNull(redis.Resource.PasswordParameter);
+
+        Assert.Equal($"localhost:12455,password={redis.Resource.PasswordParameter.Value}", await redis.Resource.GetConnectionStringAsync());
+
+        var manifest = await AzureManifestUtils.GetManifestWithBicep(redis.Resource);
+
+        var expectedManifest = """
+            {
+              "type": "azure.bicep.v0",
+              "connectionString": "{cache.secretOutputs.connectionString}",
+              "path": "cache.module.bicep",
+              "params": {
+                "keyVaultName": ""
+              }
+            }
+            """;
+        Assert.Equal(expectedManifest, manifest.ManifestNode.ToString());
+
+        await Verify(manifest.BicepText, extension: "bicep");
+    }
+
+    [UnsafeAccessor(UnsafeAccessorKind.Method, Name = "ExecuteBeforeStartHooksAsync")]
+    private static extern Task ExecuteBeforeStartHooksAsync(DistributedApplication app, CancellationToken cancellationToken);
+}
\ No newline at end of file
---FILE---
@@ -0,0 +1,98 @@
+// Licensed to the .NET Foundation under one or more agreements.
+// The .NET Foundation licenses this file to you under the MIT license.
+
+using Aspire.Hosting.ApplicationModel;
+using Aspire.Hosting.Utils;
+using Azure.Provisioning.Search;
+using Microsoft.Extensions.DependencyInjection;
+using static Aspire.Hosting.Utils.AzureManifestUtils;
+
+namespace Aspire.Hosting.Azure.Tests;
+
+public class AzureSearchExtensionsTests(ITestOutputHelper output)
+{
+    [Fact]
+    public async Task AddAzureSearch()
+    {
+        using var builder = TestDistributedApplicationBuilder.Create();
+
+        // Add search and parameterize the SKU
+        var sku = builder.AddParameter("searchSku");
+        var search = builder.AddAzureSearch("search")
+            .ConfigureInfrastructure(infrastructure =>
+            {
+                var search = infrastructure.GetProvisionableResources().OfType<SearchService>().Single();
+                search.SearchSkuName = sku.AsProvisioningParameter(infrastructure);
+            });
+
+        // Pretend we deployed it
+        const string fakeConnectionString = "mysearchconnectionstring";
+        search.Resource.Outputs["connectionString"] = fakeConnectionString;
+
+        var connectionStringResource = (IResourceWithConnectionString)search.Resource;
+
+        // Validate the resource
+        Assert.Equal("search", search.Resource.Name);
+        Assert.Equal("{search.outputs.connectionString}", connectionStringResource.ConnectionStringExpression.ValueExpression);
+        Assert.Equal(fakeConnectionString, await connectionStringResource.GetConnectionStringAsync());
+
+        using var app = builder.Build();
+        var model = app.Services.GetRequiredService<DistributedApplicationModel>();
+        var manifest = await GetManifestWithBicep(model, search.Resource);
+
+        // Validate the manifest
+        var expectedManifest =
+            """
+            {
+              "type": "azure.bicep.v0",
+              "connectionString": "{search.outputs.connectionString}",
+              "path": "search.module.bicep",
+              "params": {
+                "searchSku": "{searchSku.value}"
+              }
+            }
+            """;
+        Assert.Equal(expectedManifest, manifest.ManifestNode.ToString());
+
+        await Verify(manifest.BicepText, extension: "bicep");
+
+        var searchRoles = Assert.Single(model.Resources.OfType<AzureProvisioningResource>(), r => r.Name == "search-roles");
+        var searchRolesManifest = await GetManifestWithBicep(searchRoles, skipPreparer: true);
+        var expectedBicep = """
+            @description('The location for the resource(s) to be deployed.')
+            param location string = resourceGroup().location
+
+            param search_outputs_name string
+
+            param principalType string
+
+            param principalId string
+
+            resource search 'Microsoft.Search/searchServices@2023-11-01' existing = {
+              name: search_outputs_name
+            }
+
+            resource search_SearchIndexDataContributor 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
+              name: guid(search.id, principalId, subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '8ebe5a00-799e-43f5-93ac-243d3dce84a7'))
+              properties: {
+                principalId: principalId
+                roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '8ebe5a00-799e-43f5-93ac-243d3dce84a7')
+                principalType: principalType
+              }
+              scope: search
+            }
+
+            resource search_SearchServiceContributor 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
+              name: guid(search.id, principalId, subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '7ca78c08-252a-4471-8644-bb5ff32d4ba0'))
+              properties: {
+                principalId: principalId
+                roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '7ca78c08-252a-4471-8644-bb5ff32d4ba0')
+                principalType: principalType
+              }
+              scope: search
+            }
+            """;
+        output.WriteLine(searchRolesManifest.BicepText);
+        Assert.Equal(expectedBicep, searchRolesManifest.BicepText);
+    }
+}
\ No newline at end of file
---FILE---
@@ -10,6 +10,7 @@
 using Microsoft.Extensions.DependencyInjection;
 using Microsoft.Extensions.Diagnostics.HealthChecks;
 using Microsoft.Extensions.Hosting;
+using static Aspire.Hosting.Utils.AzureManifestUtils;
 
 namespace Aspire.Hosting.Azure.Tests;
 
@@ -684,6 +685,87 @@ public void AzureServiceBusAppliesAzureFunctionsConfiguration()
             k => Assert.Equal("Aspire__Azure__Messaging__ServiceBus__sub__SubscriptionName", k),
             k => Assert.Equal("sub__fullyQualifiedNamespace", k));
     }
+    
+    [Theory]
+    [InlineData(true)]
+    [InlineData(false)]
+    public async Task AddAzureServiceBus(bool useObsoleteMethods)
+    {
+        using var builder = TestDistributedApplicationBuilder.Create();
+        var serviceBus = builder.AddAzureServiceBus("sb");
+
+        if (useObsoleteMethods)
+        {
+#pragma warning disable CS0618 // Type or member is obsolete
+            serviceBus
+                .AddQueue("queue1")
+                .AddQueue("queue2")
+                .AddTopic("t1")
+                .AddTopic("t2")
+                .AddSubscription("t1", "s3");
+#pragma warning restore CS0618 // Type or member is obsolete
+        }
+        else
+        {
+            serviceBus.AddServiceBusQueue("queue1");
+            serviceBus.AddServiceBusQueue("queue2");
+            serviceBus.AddServiceBusTopic("t1")
+                .AddServiceBusSubscription("s3");
+            serviceBus.AddServiceBusTopic("t2");
+        }
+
+        serviceBus.Resource.Outputs["serviceBusEndpoint"] = "mynamespaceEndpoint";
+
+        var connectionStringResource = (IResourceWithConnectionString)serviceBus.Resource;
+
+        Assert.Equal("sb", serviceBus.Resource.Name);
+        Assert.Equal("mynamespaceEndpoint", await connectionStringResource.GetConnectionStringAsync());
+        Assert.Equal("{sb.outputs.serviceBusEndpoint}", connectionStringResource.ConnectionStringExpression.ValueExpression);
+
+        using var app = builder.Build();
+        var model = app.Services.GetRequiredService<DistributedApplicationModel>();
+        var manifest = await GetManifestWithBicep(model, serviceBus.Resource);
+
+        var expected = """
+            {
+              "type": "azure.bicep.v0",
+              "connectionString": "{sb.outputs.serviceBusEndpoint}",
+              "path": "sb.module.bicep"
+            }
+            """;
+        Assert.Equal(expected, manifest.ManifestNode.ToString());
+
+        await Verify(manifest.BicepText, extension: "bicep");
+
+        var sbRoles = Assert.Single(model.Resources.OfType<AzureProvisioningResource>(), r => r.Name == "sb-roles");
+        var sbRolesManifest = await GetManifestWithBicep(sbRoles, skipPreparer: true);
+        var expectedBicep = """
+            @description('The location for the resource(s) to be deployed.')
+            param location string = resourceGroup().location
+
+            param sb_outputs_name string
+
+            param principalType string
+
+            param principalId string
+
+            resource sb 'Microsoft.ServiceBus/namespaces@2024-01-01' existing = {
+              name: sb_outputs_name
+            }
+
+            resource sb_AzureServiceBusDataOwner 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
+              name: guid(sb.id, principalId, subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '090c5cfd-751d-490a-894a-3ce6f1109419'))
+              properties: {
+                principalId: principalId
+                roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '090c5cfd-751d-490a-894a-3ce6f1109419')
+                principalType: principalType
+              }
+              scope: sb
+            }
+            """;
+        output.WriteLine(sbRolesManifest.BicepText);
+        Assert.Equal(expectedBicep, sbRolesManifest.BicepText);
+    }
 
     [Fact(Skip = "Azure ServiceBus emulator is not reliable in CI - https://github.com/dotnet/aspire/issues/7066")]
     [RequiresDocker]
---FILE---
@@ -2,13 +2,13 @@
 // The .NET Foundation licenses this file to you under the MIT license.
 
 using System.Net.Sockets;
+using System.Runtime.CompilerServices;
 using Aspire.Hosting.ApplicationModel;
 using Aspire.Hosting.Utils;
-using static Aspire.Hosting.Utils.AzureManifestUtils;
 
 namespace Aspire.Hosting.Azure.Tests;
 
-public class AzureSqlExtensionsTests()
+public class AzureSqlExtensionsTests
 {
     [Theory]
     // [InlineData(true, true)] this scenario is covered in RoleAssignmentTests.SqlSupport. The output doesn't match the pattern here because the role assignment isn't generated
@@ -233,5 +233,70 @@ private sealed class Dummy1Annotation : IResourceAnnotation
 
     private sealed class Dummy2Annotation : IResourceAnnotation
     {
-    }    
-}
+    }
+    
+    [Fact]
+    public async Task AsAzureSqlDatabaseViaRunMode()
+    {
+        using var builder = TestDistributedApplicationBuilder.Create();
+
+#pragma warning disable CS0618 // Type or member is obsolete
+        var sql = builder.AddSqlServer("sql").AsAzureSqlDatabase();
+#pragma warning restore CS0618 // Type or member is obsolete
+        sql.AddDatabase("db", "dbName");
+
+        var manifest = await AzureManifestUtils.GetManifestWithBicep(sql.Resource);
+
+        Assert.True(sql.Resource.TryGetLastAnnotation<ConnectionStringRedirectAnnotation>(out var connectionStringAnnotation));
+        var azureSql = (AzureSqlServerResource)connectionStringAnnotation.Resource;
+        azureSql.Outputs["sqlServerFqdn"] = "myserver";
+
+        Assert.Equal("Server=tcp:myserver,1433;Encrypt=True;Authentication=\"Active Directory Default\"", await sql.Resource.GetConnectionStringAsync(default));
+        Assert.Equal("Server=tcp:{sql.outputs.sqlServerFqdn},1433;Encrypt=True;Authentication=\"Active Directory Default\"", sql.Resource.ConnectionStringExpression.ValueExpression);
+
+        var expectedManifest = """
+            {
+              "type": "azure.bicep.v0",
+              "connectionString": "Server=tcp:{sql.outputs.sqlServerFqdn},1433;Encrypt=True;Authentication=\u0022Active Directory Default\u0022",
+              "path": "sql.module.bicep"
+            }
+            """;
+        Assert.Equal(expectedManifest, manifest.ManifestNode.ToString());
+
+        await Verify(manifest.BicepText, extension: "bicep");
+    }
+
+    [Fact]
+    public async Task AsAzureSqlDatabaseViaPublishMode()
+    {
+        using var builder = TestDistributedApplicationBuilder.Create(DistributedApplicationOperation.Publish);
+
+#pragma warning disable CS0618 // Type or member is obsolete
+        var sql = builder.AddSqlServer("sql").AsAzureSqlDatabase();
+#pragma warning restore CS0618 // Type or member is obsolete
+        sql.AddDatabase("db", "dbName");
+
+        var manifest = await AzureManifestUtils.GetManifestWithBicep(sql.Resource);
+
+        Assert.True(sql.Resource.TryGetLastAnnotation<ConnectionStringRedirectAnnotation>(out var connectionStringAnnotation));
+        var azureSql = (AzureSqlServerResource)connectionStringAnnotation.Resource;
+        azureSql.Outputs["sqlServerFqdn"] = "myserver";
+
+        Assert.Equal("Server=tcp:myserver,1433;Encrypt=True;Authentication=\"Active Directory Default\"", await sql.Resource.GetConnectionStringAsync(default));
+        Assert.Equal("Server=tcp:{sql.outputs.sqlServerFqdn},1433;Encrypt=True;Authentication=\"Active Directory Default\"", sql.Resource.ConnectionStringExpression.ValueExpression);
+
+        var expectedManifest = """
+            {
+              "type": "azure.bicep.v0",
+              "connectionString": "Server=tcp:{sql.outputs.sqlServerFqdn},1433;Encrypt=True;Authentication=\u0022Active Directory Default\u0022",
+              "path": "sql.module.bicep"
+            }
+            """;
+        Assert.Equal(expectedManifest, manifest.ManifestNode.ToString());
+
+        await Verify(manifest.BicepText, extension: "bicep");
+    }
+    
+    [UnsafeAccessor(UnsafeAccessorKind.Method, Name = "ExecuteBeforeStartHooksAsync")]
+    private static extern Task ExecuteBeforeStartHooksAsync(DistributedApplication app, CancellationToken cancellationToken);
+}
\ No newline at end of file
---FILE---
@@ -4,6 +4,7 @@
 using Aspire.Hosting.ApplicationModel;
 using Aspire.Hosting.Tests.Utils;
 using Aspire.Hosting.Utils;
+using Azure.Provisioning.Storage;
 
 namespace Aspire.Hosting.Azure.Tests;
 
@@ -182,7 +183,7 @@ public async Task AddBlobs_ConnectionString_resolved_expected_RunAsEmulator()
 
         var blobs = storage.AddBlobs("blob");
 
-        Assert.Equal(expected, await ((IResourceWithConnectionString)blobs.Resource).GetConnectionStringAsync());
+        Assert.Equal(expected, await ((IResourceWithConnectionString)blobs.Resource).ConnectionStringExpression.GetValueAsync(default));
     }
 
     [Fact]
@@ -198,7 +199,7 @@ public async Task AddBlobs_ConnectionString_resolved_expected()
 
         var blobs = storage.AddBlobs("blob");
 
-        Assert.Equal(blobsConnectionString, await ((IResourceWithConnectionString)blobs.Resource).GetConnectionStringAsync());
+        Assert.Equal(blobsConnectionString, await ((IResourceWithConnectionString)blobs.Resource).ConnectionStringExpression.GetValueAsync(default));
     }
 
     [Fact]
@@ -231,8 +232,8 @@ public async Task AddBlobContainer_ConnectionString_resolved_expected_RunAsEmula
         var blobs = storage.AddBlobs("blob");
         var blobContainer = blobs.AddBlobContainer(name: "myContainer", blobContainerName);
 
-        string? blobConnectionString = await ((IResourceWithConnectionString)blobs.Resource).GetConnectionStringAsync();
-        string? blobContainerConnectionString = await ((IResourceWithConnectionString)blobContainer.Resource).GetConnectionStringAsync();
+        string? blobConnectionString = await ((IResourceWithConnectionString)blobs.Resource).ConnectionStringExpression.GetValueAsync(default);
+        string? blobContainerConnectionString = await ((IResourceWithConnectionString)blobContainer.Resource).ConnectionStringExpression.GetValueAsync(default);
 
         Assert.NotNull(blobConnectionString);
         Assert.Contains(blobConnectionString, blobContainerConnectionString);
@@ -253,10 +254,10 @@ public async Task AddBlobContainer_ConnectionString_resolved_expected()
         var blobs = storage.AddBlobs("blob");
         var blobContainer = blobs.AddBlobContainer(name: "myContainer", blobContainerName);
 
-        string? blobsConnectionString = await ((IResourceWithConnectionString)blobs.Resource).GetConnectionStringAsync();
+        string? blobsConnectionString = await ((IResourceWithConnectionString)blobs.Resource).ConnectionStringExpression.GetValueAsync(default);
         string expected = $"Endpoint={blobsConnectionString};ContainerName={blobContainerName}";
 
-        Assert.Equal(expected, await ((IResourceWithConnectionString)blobContainer.Resource).GetConnectionStringAsync());
+        Assert.Equal(expected, await ((IResourceWithConnectionString)blobContainer.Resource).ConnectionStringExpression.GetValueAsync(default));
     }
 
     [Fact]
@@ -285,6 +286,169 @@ public async Task ResourceNamesBicepValid()
         var manifest = await AzureManifestUtils.GetManifestWithBicep(storage.Resource);
 
         await Verify(manifest.BicepText, extension: "bicep");
-            
+    }
+
+    [Fact]
+    public async Task AddAzureStorageEmulator()
+    {
+        using var builder = TestDistributedApplicationBuilder.Create();
+
+        var azuriteEndpoint = builder.AddAzureStorage("storage").RunAsEmulator(configure =>
+        {
+            configure.WithEndpoint("blob", e => e.AllocatedEndpoint = new AllocatedEndpoint(e, "localhost", 10020));
+            configure.WithEndpoint("queue", e => e.AllocatedEndpoint = new AllocatedEndpoint(e, "localhost", 10021));
+            configure.WithEndpoint("table", e => e.AllocatedEndpoint = new AllocatedEndpoint(e, "localhost", 10022));
+        });
+
+        Assert.Equal("storage", azuriteEndpoint.Resource.Name);
+        Assert.True(azuriteEndpoint.Resource.IsContainer(), "The resource should be a container resource.");
+
+        var blob = azuriteEndpoint.AddBlobs("blob");
+        blob.AddBlobContainer("container");
+
+        Assert.Equal("DefaultEndpointsProtocol=http;AccountName=devstoreaccount1;AccountKey=Eby8vdM02xNOcqFlqUwJPLlmEtlCDXJ1OUzFT50uSRZ6IFsuFq2UVErCz4I6tq/K1SZFPTOtr/KBHBeksoGMGw==;BlobEndpoint=http://127.0.0.1:10020/devstoreaccount1;", await blob.Resource.ConnectionStringExpression.GetValueAsync(default));
+
+        var queue = azuriteEndpoint.AddQueues("queue");
+        Assert.Equal("DefaultEndpointsProtocol=http;AccountName=devstoreaccount1;AccountKey=Eby8vdM02xNOcqFlqUwJPLlmEtlCDXJ1OUzFT50uSRZ6IFsuFq2UVErCz4I6tq/K1SZFPTOtr/KBHBeksoGMGw==;QueueEndpoint=http://127.0.0.1:10021/devstoreaccount1;", await queue.Resource.ConnectionStringExpression.GetValueAsync(default));
+
+        var table = azuriteEndpoint.AddTables("table");
+        Assert.Equal("DefaultEndpointsProtocol=http;AccountName=devstoreaccount1;AccountKey=Eby8vdM02xNOcqFlqUwJPLlmEtlCDXJ1OUzFT50uSRZ6IFsuFq2UVErCz4I6tq/K1SZFPTOtr/KBHBeksoGMGw==;TableEndpoint=http://127.0.0.1:10022/devstoreaccount1;", await table.Resource.ConnectionStringExpression.GetValueAsync(default));
+    }
+
+    [Fact]
+    public async Task AddAzureStorageViaRunMode()
+    {
+        using var builder = TestDistributedApplicationBuilder.Create();
+
+        var storage = builder.AddAzureStorage("storage")
+            .ConfigureInfrastructure(infrastructure =>
+            {
+                var storageAccount = infrastructure.GetProvisionableResources().OfType<StorageAccount>().Single();
+                Assert.NotNull(storageAccount);
+            });
+
+        storage.Resource.Outputs["blobEndpoint"] = "https://myblob";
+        storage.Resource.Outputs["queueEndpoint"] = "https://myqueue";
+        storage.Resource.Outputs["tableEndpoint"] = "https://mytable";
+
+        var blob = storage.AddBlobs("blob");
+        var queue = storage.AddQueues("queue");
+        var table = storage.AddTables("table");
+
+        var manifest = await AzureManifestUtils.GetManifestWithBicep(storage.Resource);
+        var expectedManifest = """
+            {
+              "type": "azure.bicep.v0",
+              "path": "storage.module.bicep"
+            }
+            """;
+        Assert.Equal(expectedManifest, manifest.ManifestNode.ToString());
+
+        Assert.Equal("storage", storage.Resource.Name);
+        Assert.Equal("https://myblob", await blob.Resource.ConnectionStringExpression.GetValueAsync(default));
+        Assert.Equal("https://myqueue", await queue.Resource.ConnectionStringExpression.GetValueAsync(default));
+        Assert.Equal("https://mytable", await table.Resource.ConnectionStringExpression.GetValueAsync(default));
+
+        await Verify(manifest.BicepText, extension: "bicep");
+    }
+
+    [Fact]
+    public async Task AddAzureStorageViaRunModeAllowSharedKeyAccessOverridesDefaultFalse()
+    {
+        using var builder = TestDistributedApplicationBuilder.Create();
+
+        var storage = builder.AddAzureStorage("storage")
+            .ConfigureInfrastructure(infrastructure =>
+            {
+                var storageAccount = infrastructure.GetProvisionableResources().OfType<StorageAccount>().Single();
+                Assert.NotNull(storageAccount);
+                storageAccount.AllowSharedKeyAccess = true;
+            });
+
+        storage.Resource.Outputs["blobEndpoint"] = "https://myblob";
+
+        var blob = storage.AddBlobs("blob");
+
+        var manifest = await AzureManifestUtils.GetManifestWithBicep(storage.Resource);
+        var expectedManifest = """
+            {
+              "type": "azure.bicep.v0",
+              "path": "storage.module.bicep"
+            }
+            """;
+        Assert.Equal(expectedManifest, manifest.ManifestNode.ToString());
+
+        Assert.Equal("storage", storage.Resource.Name);
+        Assert.Equal("https://myblob", await blob.Resource.ConnectionStringExpression.GetValueAsync(default));
+
+        await Verify(manifest.BicepText, extension: "bicep");
+    }
+
+    [Fact]
+    public async Task AddAzureStorageViaPublishMode()
+    {
+        using var builder = TestDistributedApplicationBuilder.Create(DistributedApplicationOperation.Publish);
+
+        var storage = builder.AddAzureStorage("storage")
+            .ConfigureInfrastructure(infrastructure =>
+            {
+                var storageAccount = infrastructure.GetProvisionableResources().OfType<StorageAccount>().Single();
+                Assert.NotNull(storageAccount);
+            });
+
+        storage.Resource.Outputs["blobEndpoint"] = "https://myblob";
+        storage.Resource.Outputs["queueEndpoint"] = "https://myqueue";
+        storage.Resource.Outputs["tableEndpoint"] = "https://mytable";
+
+        var blob = storage.AddBlobs("blob");
+        var queue = storage.AddQueues("queue");
+        var table = storage.AddTables("table");
+
+        var manifest = await AzureManifestUtils.GetManifestWithBicep(storage.Resource);
+        var expectedManifest = """
+            {
+              "type": "azure.bicep.v0",
+              "path": "storage.module.bicep"
+            }
+            """;
+        Assert.Equal(expectedManifest, manifest.ManifestNode.ToString());
+
+        Assert.Equal("storage", storage.Resource.Name);
+        Assert.Equal("https://myblob", await blob.Resource.ConnectionStringExpression.GetValueAsync(default));
+        Assert.Equal("https://myqueue", await queue.Resource.ConnectionStringExpression.GetValueAsync(default));
+        Assert.Equal("https://mytable", await table.Resource.ConnectionStringExpression.GetValueAsync(default));
+
+        await Verify(manifest.BicepText, extension: "bicep");
+    }
+
+    [Fact]
+    public async Task AddAzureStorageViaPublishModeEnableAllowSharedKeyAccessOverridesDefaultFalse()
+    {
+        using var builder = TestDistributedApplicationBuilder.Create(DistributedApplicationOperation.Publish);
+
+        var storage = builder.AddAzureStorage("storage")
+            .ConfigureInfrastructure(infrastructure =>
+            {
+                var storageAccount = infrastructure.GetProvisionableResources().OfType<StorageAccount>().Single();
+                Assert.NotNull(storageAccount);
+                storageAccount.AllowSharedKeyAccess = true;
+            });
+
+        var blob = storage.AddBlobs("blob");
+        storage.Resource.Outputs["blobEndpoint"] = "https://myblob";
+
+        var manifest = await AzureManifestUtils.GetManifestWithBicep(storage.Resource);
+        var expectedManifest = """
+            {
+              "type": "azure.bicep.v0",
+              "path": "storage.module.bicep"
+            }
+            """;
+        Assert.Equal(expectedManifest, manifest.ManifestNode.ToString());
+
+        Assert.Equal("storage", storage.Resource.Name);
+        Assert.Equal("https://myblob", await blob.Resource.ConnectionStringExpression.GetValueAsync(default));
+
+        await Verify(manifest.BicepText, extension: "bicep");
     }
 }
---FILE---
@@ -4,6 +4,8 @@
 using Aspire.Hosting.ApplicationModel;
 using Aspire.Hosting.Utils;
 using Azure.Provisioning.WebPubSub;
+using Microsoft.Extensions.DependencyInjection;
+using static Aspire.Hosting.Utils.AzureManifestUtils;
 
 namespace Aspire.Hosting.Azure.Tests;
 
@@ -261,6 +263,93 @@ public void AddHub_CalledTwiceWithSameHubName_ReturnsSameResource()
         Assert.Equal("same-hub", hub1.Resource.HubName);
     }
 
+    [Fact]
+    public async Task AddDefaultAzureWebPubSub()
+    {
+        using var builder = TestDistributedApplicationBuilder.Create();
+        var wps = builder.AddAzureWebPubSub("wps1");
+
+        wps.Resource.Outputs["endpoint"] = "https://mywebpubsubendpoint";
+
+        var expectedManifest = """
+            {
+              "type": "azure.bicep.v0",
+              "connectionString": "{wps1.outputs.endpoint}",
+              "path": "wps1.module.bicep"
+            }
+            """;
+
+        var connectionStringResource = (IResourceWithConnectionString)wps.Resource;
+
+        Assert.Equal("https://mywebpubsubendpoint", await connectionStringResource.GetConnectionStringAsync());
+
+        using var app = builder.Build();
+        var model = app.Services.GetRequiredService<DistributedApplicationModel>();
+        var manifest = await GetManifestWithBicep(model, wps.Resource);
+
+        Assert.Equal(expectedManifest, manifest.ManifestNode.ToString());
+
+        Assert.Equal("wps1", wps.Resource.Name);
+        await Verify(manifest.BicepText, extension: "bicep");
+
+        var wpsRoles = Assert.Single(model.Resources.OfType<AzureProvisioningResource>(), r => r.Name == "wps1-roles");
+        var wpsRolesManifest = await GetManifestWithBicep(wpsRoles, skipPreparer: true);
+        var expectedBicep = """
+            @description('The location for the resource(s) to be deployed.')
+            param location string = resourceGroup().location
+
+            param wps1_outputs_name string
+
+            param principalType string
+
+            param principalId string
+
+            resource wps1 'Microsoft.SignalRService/webPubSub@2024-03-01' existing = {
+              name: wps1_outputs_name
+            }
+
+            resource wps1_WebPubSubServiceOwner 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
+              name: guid(wps1.id, principalId, subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '12cf5a90-567b-43ae-8102-96cf46c7d9b4'))
+              properties: {
+                principalId: principalId
+                roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '12cf5a90-567b-43ae-8102-96cf46c7d9b4')
+                principalType: principalType
+              }
+              scope: wps1
+            }
+            """;
+        Assert.Equal(expectedBicep, wpsRolesManifest.BicepText);
+    }
+
+    [Fact]
+    public async Task AddAzureWebPubSubWithParameters()
+    {
+        using var builder = TestDistributedApplicationBuilder.Create();
+        var wps = builder.AddAzureWebPubSub("wps1")
+        .WithParameter("sku", "Standard_S1")
+        .WithParameter("capacity", 2);
+
+        wps.Resource.Outputs["endpoint"] = "https://mywebpubsubendpoint";
+
+        var expectedManifest = """
+            {
+              "type": "azure.bicep.v0",
+              "connectionString": "{wps1.outputs.endpoint}",
+              "path": "wps1.module.bicep",
+              "params": {
+                "sku": "Standard_S1",
+                "capacity": 2
+              }
+            }
+            """;
+        var manifest = await AzureManifestUtils.GetManifestWithBicep(wps.Resource);
+        Assert.Equal(expectedManifest, manifest.ManifestNode.ToString());
+
+        Assert.Equal("wps1", wps.Resource.Name);
+
+        await Verify(manifest.BicepText, extension: "bicep");
+    }
+
     private sealed class ProjectA : IProjectMetadata
     {
         public string ProjectPath => "projectA";
---FILE---
@@ -0,0 +1,23 @@
+﻿@description('The location for the resource(s) to be deployed.')
+param location string = resourceGroup().location
+
+param applicationType string = 'web'
+
+param kind string = 'web'
+
+param logAnalyticsWorkspaceId string
+
+resource appInsights 'Microsoft.Insights/components@2020-02-02' = {
+  name: take('appInsights-${uniqueString(resourceGroup().id)}', 260)
+  kind: kind
+  location: location
+  properties: {
+    Application_Type: applicationType
+    WorkspaceResourceId: logAnalyticsWorkspaceId
+  }
+  tags: {
+    'aspire-resource-name': 'appInsights'
+  }
+}
+
+output appInsightsConnectionString string = appInsights.properties.ConnectionString
\ No newline at end of file
---FILE---
@@ -0,0 +1,23 @@
+﻿@description('The location for the resource(s) to be deployed.')
+param location string = resourceGroup().location
+
+param applicationType string = 'web'
+
+param kind string = 'web'
+
+param logAnalyticsWorkspaceId string
+
+resource appInsights 'Microsoft.Insights/components@2020-02-02' = {
+  name: take('appInsights-${uniqueString(resourceGroup().id)}', 260)
+  kind: kind
+  location: location
+  properties: {
+    Application_Type: applicationType
+    WorkspaceResourceId: logAnalyticsWorkspaceId
+  }
+  tags: {
+    'aspire-resource-name': 'appInsights'
+  }
+}
+
+output appInsightsConnectionString string = appInsights.properties.ConnectionString
\ No newline at end of file
---FILE---
@@ -0,0 +1,34 @@
+﻿@description('The location for the resource(s) to be deployed.')
+param location string = resourceGroup().location
+
+param applicationType string = 'web'
+
+param kind string = 'web'
+
+resource law_appInsights 'Microsoft.OperationalInsights/workspaces@2023-09-01' = {
+  name: take('lawappInsights-${uniqueString(resourceGroup().id)}', 63)
+  location: location
+  properties: {
+    sku: {
+      name: 'PerGB2018'
+    }
+  }
+  tags: {
+    'aspire-resource-name': 'law_appInsights'
+  }
+}
+
+resource appInsights 'Microsoft.Insights/components@2020-02-02' = {
+  name: take('appInsights-${uniqueString(resourceGroup().id)}', 260)
+  kind: kind
+  location: location
+  properties: {
+    Application_Type: applicationType
+    WorkspaceResourceId: law_appInsights.id
+  }
+  tags: {
+    'aspire-resource-name': 'appInsights'
+  }
+}
+
+output appInsightsConnectionString string = appInsights.properties.ConnectionString
\ No newline at end of file
---FILE---
@@ -0,0 +1,55 @@
+﻿@description('The location for the resource(s) to be deployed.')
+param location string = resourceGroup().location
+
+resource cosmos 'Microsoft.DocumentDB/databaseAccounts@2024-08-15' = {
+  name: take('cosmos-${uniqueString(resourceGroup().id)}', 44)
+  location: location
+  properties: {
+    locations: [
+      {
+        locationName: location
+        failoverPriority: 0
+      }
+    ]
+    consistencyPolicy: {
+      defaultConsistencyLevel: 'Session'
+    }
+    databaseAccountOfferType: 'Standard'
+    disableLocalAuth: true
+  }
+  kind: 'GlobalDocumentDB'
+  tags: {
+    'aspire-resource-name': 'cosmos'
+  }
+}
+
+resource mydatabase 'Microsoft.DocumentDB/databaseAccounts/sqlDatabases@2024-08-15' = {
+  name: 'mydatabase'
+  location: location
+  properties: {
+    resource: {
+      id: 'mydatabase'
+    }
+  }
+  parent: cosmos
+}
+
+resource mycontainer 'Microsoft.DocumentDB/databaseAccounts/sqlDatabases/containers@2024-08-15' = {
+  name: 'mycontainer'
+  location: location
+  properties: {
+    resource: {
+      id: 'mycontainer'
+      partitionKey: {
+        paths: [
+          'mypartitionkeypath'
+        ]
+      }
+    }
+  }
+  parent: mydatabase
+}
+
+output connectionString string = cosmos.properties.documentEndpoint
+
+output name string = cosmos.name
\ No newline at end of file
---FILE---
@@ -0,0 +1,83 @@
+﻿@description('The location for the resource(s) to be deployed.')
+param location string = resourceGroup().location
+
+param keyVaultName string
+
+resource cosmos 'Microsoft.DocumentDB/databaseAccounts@2024-08-15' = {
+  name: take('cosmos-${uniqueString(resourceGroup().id)}', 44)
+  location: location
+  properties: {
+    locations: [
+      {
+        locationName: location
+        failoverPriority: 0
+      }
+    ]
+    consistencyPolicy: {
+      defaultConsistencyLevel: 'Session'
+    }
+    databaseAccountOfferType: 'Standard'
+    disableLocalAuth: false
+  }
+  kind: 'GlobalDocumentDB'
+  tags: {
+    'aspire-resource-name': 'cosmos'
+  }
+}
+
+resource mydatabase 'Microsoft.DocumentDB/databaseAccounts/sqlDatabases@2024-08-15' = {
+  name: 'mydatabase'
+  location: location
+  properties: {
+    resource: {
+      id: 'mydatabase'
+    }
+  }
+  parent: cosmos
+}
+
+resource mycontainer 'Microsoft.DocumentDB/databaseAccounts/sqlDatabases/containers@2024-08-15' = {
+  name: 'mycontainer'
+  location: location
+  properties: {
+    resource: {
+      id: 'mycontainer'
+      partitionKey: {
+        paths: [
+          'mypartitionkeypath'
+        ]
+      }
+    }
+  }
+  parent: mydatabase
+}
+
+resource keyVault 'Microsoft.KeyVault/vaults@2023-07-01' existing = {
+  name: keyVaultName
+}
+
+resource connectionString 'Microsoft.KeyVault/vaults/secrets@2023-07-01' = {
+  name: 'connectionstrings--cosmos'
+  properties: {
+    value: 'AccountEndpoint=${cosmos.properties.documentEndpoint};AccountKey=${cosmos.listKeys().primaryMasterKey}'
+  }
+  parent: keyVault
+}
+
+resource mydatabase_connectionString 'Microsoft.KeyVault/vaults/secrets@2023-07-01' = {
+  name: 'connectionstrings--mydatabase'
+  properties: {
+    value: 'AccountEndpoint=${cosmos.properties.documentEndpoint};AccountKey=${cosmos.listKeys().primaryMasterKey};Database=mydatabase'
+  }
+  parent: keyVault
+}
+
+resource mycontainer_connectionString 'Microsoft.KeyVault/vaults/secrets@2023-07-01' = {
+  name: 'connectionstrings--mycontainer'
+  properties: {
+    value: 'AccountEndpoint=${cosmos.properties.documentEndpoint};AccountKey=${cosmos.listKeys().primaryMasterKey};Database=mydatabase;Container=mycontainer'
+  }
+  parent: keyVault
+}
+
+output name string = cosmos.name
\ No newline at end of file
---FILE---
@@ -0,0 +1,83 @@
+﻿@description('The location for the resource(s) to be deployed.')
+param location string = resourceGroup().location
+
+param keyVaultName string
+
+resource cosmos 'Microsoft.DocumentDB/databaseAccounts@2024-08-15' = {
+  name: take('cosmos-${uniqueString(resourceGroup().id)}', 44)
+  location: location
+  properties: {
+    locations: [
+      {
+        locationName: location
+        failoverPriority: 0
+      }
+    ]
+    consistencyPolicy: {
+      defaultConsistencyLevel: 'Session'
+    }
+    databaseAccountOfferType: 'Standard'
+    disableLocalAuth: false
+  }
+  kind: 'GlobalDocumentDB'
+  tags: {
+    'aspire-resource-name': 'cosmos'
+  }
+}
+
+resource mydatabase 'Microsoft.DocumentDB/databaseAccounts/sqlDatabases@2024-08-15' = {
+  name: 'mydatabase'
+  location: location
+  properties: {
+    resource: {
+      id: 'mydatabase'
+    }
+  }
+  parent: cosmos
+}
+
+resource mycontainer 'Microsoft.DocumentDB/databaseAccounts/sqlDatabases/containers@2024-08-15' = {
+  name: 'mycontainer'
+  location: location
+  properties: {
+    resource: {
+      id: 'mycontainer'
+      partitionKey: {
+        paths: [
+          'mypartitionkeypath'
+        ]
+      }
+    }
+  }
+  parent: mydatabase
+}
+
+resource keyVault 'Microsoft.KeyVault/vaults@2023-07-01' existing = {
+  name: keyVaultName
+}
+
+resource connectionString 'Microsoft.KeyVault/vaults/secrets@2023-07-01' = {
+  name: 'connectionstrings--cosmos'
+  properties: {
+    value: 'AccountEndpoint=${cosmos.properties.documentEndpoint};AccountKey=${cosmos.listKeys().primaryMasterKey}'
+  }
+  parent: keyVault
+}
+
+resource mydatabase_connectionString 'Microsoft.KeyVault/vaults/secrets@2023-07-01' = {
+  name: 'connectionstrings--mydatabase'
+  properties: {
+    value: 'AccountEndpoint=${cosmos.properties.documentEndpoint};AccountKey=${cosmos.listKeys().primaryMasterKey};Database=mydatabase'
+  }
+  parent: keyVault
+}
+
+resource mycontainer_connectionString 'Microsoft.KeyVault/vaults/secrets@2023-07-01' = {
+  name: 'connectionstrings--mycontainer'
+  properties: {
+    value: 'AccountEndpoint=${cosmos.properties.documentEndpoint};AccountKey=${cosmos.listKeys().primaryMasterKey};Database=mydatabase;Container=mycontainer'
+  }
+  parent: keyVault
+}
+
+output name string = cosmos.name
\ No newline at end of file
---FILE---
@@ -0,0 +1,55 @@
+﻿@description('The location for the resource(s) to be deployed.')
+param location string = resourceGroup().location
+
+resource cosmos 'Microsoft.DocumentDB/databaseAccounts@2024-08-15' = {
+  name: take('cosmos-${uniqueString(resourceGroup().id)}', 44)
+  location: location
+  properties: {
+    locations: [
+      {
+        locationName: location
+        failoverPriority: 0
+      }
+    ]
+    consistencyPolicy: {
+      defaultConsistencyLevel: 'Session'
+    }
+    databaseAccountOfferType: 'Standard'
+    disableLocalAuth: true
+  }
+  kind: 'GlobalDocumentDB'
+  tags: {
+    'aspire-resource-name': 'cosmos'
+  }
+}
+
+resource mydatabase 'Microsoft.DocumentDB/databaseAccounts/sqlDatabases@2024-08-15' = {
+  name: 'mydatabase'
+  location: location
+  properties: {
+    resource: {
+      id: 'mydatabase'
+    }
+  }
+  parent: cosmos
+}
+
+resource mycontainer 'Microsoft.DocumentDB/databaseAccounts/sqlDatabases/containers@2024-08-15' = {
+  name: 'mycontainer'
+  location: location
+  properties: {
+    resource: {
+      id: 'mycontainer'
+      partitionKey: {
+        paths: [
+          'mypartitionkeypath'
+        ]
+      }
+    }
+  }
+  parent: mydatabase
+}
+
+output connectionString string = cosmos.properties.documentEndpoint
+
+output name string = cosmos.name
\ No newline at end of file
---FILE---
@@ -0,0 +1,83 @@
+﻿@description('The location for the resource(s) to be deployed.')
+param location string = resourceGroup().location
+
+param keyVaultName string
+
+resource cosmos 'Microsoft.DocumentDB/databaseAccounts@2024-08-15' = {
+  name: take('cosmos-${uniqueString(resourceGroup().id)}', 44)
+  location: location
+  properties: {
+    locations: [
+      {
+        locationName: location
+        failoverPriority: 0
+      }
+    ]
+    consistencyPolicy: {
+      defaultConsistencyLevel: 'Session'
+    }
+    databaseAccountOfferType: 'Standard'
+    disableLocalAuth: false
+  }
+  kind: 'GlobalDocumentDB'
+  tags: {
+    'aspire-resource-name': 'cosmos'
+  }
+}
+
+resource db 'Microsoft.DocumentDB/databaseAccounts/sqlDatabases@2024-08-15' = {
+  name: 'mydatabase'
+  location: location
+  properties: {
+    resource: {
+      id: 'mydatabase'
+    }
+  }
+  parent: cosmos
+}
+
+resource container 'Microsoft.DocumentDB/databaseAccounts/sqlDatabases/containers@2024-08-15' = {
+  name: 'mycontainer'
+  location: location
+  properties: {
+    resource: {
+      id: 'mycontainer'
+      partitionKey: {
+        paths: [
+          'mypartitionkeypath'
+        ]
+      }
+    }
+  }
+  parent: db
+}
+
+resource keyVault 'Microsoft.KeyVault/vaults@2023-07-01' existing = {
+  name: keyVaultName
+}
+
+resource connectionString 'Microsoft.KeyVault/vaults/secrets@2023-07-01' = {
+  name: 'connectionstrings--cosmos'
+  properties: {
+    value: 'AccountEndpoint=${cosmos.properties.documentEndpoint};AccountKey=${cosmos.listKeys().primaryMasterKey}'
+  }
+  parent: keyVault
+}
+
+resource db_connectionString 'Microsoft.KeyVault/vaults/secrets@2023-07-01' = {
+  name: 'connectionstrings--db'
+  properties: {
+    value: 'AccountEndpoint=${cosmos.properties.documentEndpoint};AccountKey=${cosmos.listKeys().primaryMasterKey};Database=mydatabase'
+  }
+  parent: keyVault
+}
+
+resource container_connectionString 'Microsoft.KeyVault/vaults/secrets@2023-07-01' = {
+  name: 'connectionstrings--container'
+  properties: {
+    value: 'AccountEndpoint=${cosmos.properties.documentEndpoint};AccountKey=${cosmos.listKeys().primaryMasterKey};Database=mydatabase;Container=mycontainer'
+  }
+  parent: keyVault
+}
+
+output name string = cosmos.name
\ No newline at end of file
---FILE---
@@ -0,0 +1,83 @@
+﻿@description('The location for the resource(s) to be deployed.')
+param location string = resourceGroup().location
+
+param keyVaultName string
+
+resource cosmos 'Microsoft.DocumentDB/databaseAccounts@2024-08-15' = {
+  name: take('cosmos-${uniqueString(resourceGroup().id)}', 44)
+  location: location
+  properties: {
+    locations: [
+      {
+        locationName: location
+        failoverPriority: 0
+      }
+    ]
+    consistencyPolicy: {
+      defaultConsistencyLevel: 'Session'
+    }
+    databaseAccountOfferType: 'Standard'
+    disableLocalAuth: false
+  }
+  kind: 'GlobalDocumentDB'
+  tags: {
+    'aspire-resource-name': 'cosmos'
+  }
+}
+
+resource db 'Microsoft.DocumentDB/databaseAccounts/sqlDatabases@2024-08-15' = {
+  name: 'mydatabase'
+  location: location
+  properties: {
+    resource: {
+      id: 'mydatabase'
+    }
+  }
+  parent: cosmos
+}
+
+resource container 'Microsoft.DocumentDB/databaseAccounts/sqlDatabases/containers@2024-08-15' = {
+  name: 'mycontainer'
+  location: location
+  properties: {
+    resource: {
+      id: 'mycontainer'
+      partitionKey: {
+        paths: [
+          'mypartitionkeypath'
+        ]
+      }
+    }
+  }
+  parent: db
+}
+
+resource keyVault 'Microsoft.KeyVault/vaults@2023-07-01' existing = {
+  name: keyVaultName
+}
+
+resource connectionString 'Microsoft.KeyVault/vaults/secrets@2023-07-01' = {
+  name: 'connectionstrings--cosmos'
+  properties: {
+    value: 'AccountEndpoint=${cosmos.properties.documentEndpoint};AccountKey=${cosmos.listKeys().primaryMasterKey}'
+  }
+  parent: keyVault
+}
+
+resource db_connectionString 'Microsoft.KeyVault/vaults/secrets@2023-07-01' = {
+  name: 'connectionstrings--db'
+  properties: {
+    value: 'AccountEndpoint=${cosmos.properties.documentEndpoint};AccountKey=${cosmos.listKeys().primaryMasterKey};Database=mydatabase'
+  }
+  parent: keyVault
+}
+
+resource container_connectionString 'Microsoft.KeyVault/vaults/secrets@2023-07-01' = {
+  name: 'connectionstrings--container'
+  properties: {
+    value: 'AccountEndpoint=${cosmos.properties.documentEndpoint};AccountKey=${cosmos.listKeys().primaryMasterKey};Database=mydatabase;Container=mycontainer'
+  }
+  parent: keyVault
+}
+
+output name string = cosmos.name
\ No newline at end of file
---FILE---
@@ -0,0 +1,17 @@
+﻿@description('The location for the resource(s) to be deployed.')
+param location string = resourceGroup().location
+
+resource logAnalyticsWorkspace 'Microsoft.OperationalInsights/workspaces@2023-09-01' = {
+  name: take('logAnalyticsWorkspace-${uniqueString(resourceGroup().id)}', 63)
+  location: location
+  properties: {
+    sku: {
+      name: 'PerGB2018'
+    }
+  }
+  tags: {
+    'aspire-resource-name': 'logAnalyticsWorkspace'
+  }
+}
+
+output logAnalyticsWorkspaceId string = logAnalyticsWorkspace.id
\ No newline at end of file
---FILE---
@@ -0,0 +1,58 @@
+﻿@description('The location for the resource(s) to be deployed.')
+param location string = resourceGroup().location
+
+resource openai 'Microsoft.CognitiveServices/accounts@2024-10-01' = {
+  name: take('openai-${uniqueString(resourceGroup().id)}', 64)
+  location: location
+  kind: 'OpenAI'
+  properties: {
+    customSubDomainName: toLower(take(concat('openai', uniqueString(resourceGroup().id)), 24))
+    publicNetworkAccess: 'Enabled'
+    disableLocalAuth: true
+  }
+  sku: {
+    name: 'S0'
+  }
+  tags: {
+    'aspire-resource-name': 'openai'
+  }
+}
+
+resource mymodel 'Microsoft.CognitiveServices/accounts/deployments@2024-10-01' = {
+  name: 'mymodel'
+  properties: {
+    model: {
+      format: 'OpenAI'
+      name: 'gpt-35-turbo'
+      version: '0613'
+    }
+  }
+  sku: {
+    name: 'Basic'
+    capacity: 4
+  }
+  parent: openai
+}
+
+resource embedding_model 'Microsoft.CognitiveServices/accounts/deployments@2024-10-01' = {
+  name: 'embedding-model'
+  properties: {
+    model: {
+      format: 'OpenAI'
+      name: 'text-embedding-ada-002'
+      version: '2'
+    }
+  }
+  sku: {
+    name: 'Basic'
+    capacity: 4
+  }
+  parent: openai
+  dependsOn: [
+    mymodel
+  ]
+}
+
+output connectionString string = 'Endpoint=${openai.properties.endpoint}'
+
+output name string = openai.name
\ No newline at end of file
---FILE---
@@ -0,0 +1,58 @@
+﻿@description('The location for the resource(s) to be deployed.')
+param location string = resourceGroup().location
+
+resource openai 'Microsoft.CognitiveServices/accounts@2024-10-01' = {
+  name: take('openai-${uniqueString(resourceGroup().id)}', 64)
+  location: location
+  kind: 'OpenAI'
+  properties: {
+    customSubDomainName: toLower(take(concat('openai', uniqueString(resourceGroup().id)), 24))
+    publicNetworkAccess: 'Enabled'
+    disableLocalAuth: true
+  }
+  sku: {
+    name: 'S0'
+  }
+  tags: {
+    'aspire-resource-name': 'openai'
+  }
+}
+
+resource mymodel 'Microsoft.CognitiveServices/accounts/deployments@2024-10-01' = {
+  name: 'mymodel'
+  properties: {
+    model: {
+      format: 'OpenAI'
+      name: 'gpt-35-turbo'
+      version: '0613'
+    }
+  }
+  sku: {
+    name: 'Basic'
+    capacity: 4
+  }
+  parent: openai
+}
+
+resource embedding_model 'Microsoft.CognitiveServices/accounts/deployments@2024-10-01' = {
+  name: 'embedding-model'
+  properties: {
+    model: {
+      format: 'OpenAI'
+      name: 'text-embedding-ada-002'
+      version: '2'
+    }
+  }
+  sku: {
+    name: 'Basic'
+    capacity: 4
+  }
+  parent: openai
+  dependsOn: [
+    mymodel
+  ]
+}
+
+output connectionString string = 'Endpoint=${openai.properties.endpoint}'
+
+output name string = openai.name
\ No newline at end of file
---FILE---
@@ -0,0 +1,58 @@
+﻿@description('The location for the resource(s) to be deployed.')
+param location string = resourceGroup().location
+
+resource openai 'Microsoft.CognitiveServices/accounts@2024-10-01' = {
+  name: take('openai-${uniqueString(resourceGroup().id)}', 64)
+  location: location
+  kind: 'OpenAI'
+  properties: {
+    customSubDomainName: toLower(take(concat('openai', uniqueString(resourceGroup().id)), 24))
+    publicNetworkAccess: 'Enabled'
+    disableLocalAuth: false
+  }
+  sku: {
+    name: 'S0'
+  }
+  tags: {
+    'aspire-resource-name': 'openai'
+  }
+}
+
+resource mymodel 'Microsoft.CognitiveServices/accounts/deployments@2024-10-01' = {
+  name: 'mymodel'
+  properties: {
+    model: {
+      format: 'OpenAI'
+      name: 'gpt-35-turbo'
+      version: '0613'
+    }
+  }
+  sku: {
+    name: 'Basic'
+    capacity: 4
+  }
+  parent: openai
+}
+
+resource embedding_model 'Microsoft.CognitiveServices/accounts/deployments@2024-10-01' = {
+  name: 'embedding-model'
+  properties: {
+    model: {
+      format: 'OpenAI'
+      name: 'text-embedding-ada-002'
+      version: '2'
+    }
+  }
+  sku: {
+    name: 'Basic'
+    capacity: 4
+  }
+  parent: openai
+  dependsOn: [
+    mymodel
+  ]
+}
+
+output connectionString string = 'Endpoint=${openai.properties.endpoint}'
+
+output name string = openai.name
\ No newline at end of file
---FILE---
@@ -0,0 +1,58 @@
+﻿@description('The location for the resource(s) to be deployed.')
+param location string = resourceGroup().location
+
+resource openai 'Microsoft.CognitiveServices/accounts@2024-10-01' = {
+  name: take('openai-${uniqueString(resourceGroup().id)}', 64)
+  location: location
+  kind: 'OpenAI'
+  properties: {
+    customSubDomainName: toLower(take(concat('openai', uniqueString(resourceGroup().id)), 24))
+    publicNetworkAccess: 'Enabled'
+    disableLocalAuth: false
+  }
+  sku: {
+    name: 'S0'
+  }
+  tags: {
+    'aspire-resource-name': 'openai'
+  }
+}
+
+resource mymodel 'Microsoft.CognitiveServices/accounts/deployments@2024-10-01' = {
+  name: 'mymodel'
+  properties: {
+    model: {
+      format: 'OpenAI'
+      name: 'gpt-35-turbo'
+      version: '0613'
+    }
+  }
+  sku: {
+    name: 'Basic'
+    capacity: 4
+  }
+  parent: openai
+}
+
+resource embedding_model 'Microsoft.CognitiveServices/accounts/deployments@2024-10-01' = {
+  name: 'embedding-model'
+  properties: {
+    model: {
+      format: 'OpenAI'
+      name: 'text-embedding-ada-002'
+      version: '2'
+    }
+  }
+  sku: {
+    name: 'Basic'
+    capacity: 4
+  }
+  parent: openai
+  dependsOn: [
+    mymodel
+  ]
+}
+
+output connectionString string = 'Endpoint=${openai.properties.endpoint}'
+
+output name string = openai.name
\ No newline at end of file
---FILE---
@@ -0,0 +1,63 @@
+﻿@description('The location for the resource(s) to be deployed.')
+param location string = resourceGroup().location
+
+param administratorLogin string
+
+@secure()
+param administratorLoginPassword string
+
+param keyVaultName string
+
+resource keyVault 'Microsoft.KeyVault/vaults@2023-07-01' existing = {
+  name: keyVaultName
+}
+
+resource postgres 'Microsoft.DBforPostgreSQL/flexibleServers@2024-08-01' = {
+  name: take('postgres-${uniqueString(resourceGroup().id)}', 63)
+  location: location
+  properties: {
+    administratorLogin: administratorLogin
+    administratorLoginPassword: administratorLoginPassword
+    availabilityZone: '1'
+    backup: {
+      backupRetentionDays: 7
+      geoRedundantBackup: 'Disabled'
+    }
+    highAvailability: {
+      mode: 'Disabled'
+    }
+    storage: {
+      storageSizeGB: 32
+    }
+    version: '16'
+  }
+  sku: {
+    name: 'Standard_B1ms'
+    tier: 'Burstable'
+  }
+  tags: {
+    'aspire-resource-name': 'postgres'
+  }
+}
+
+resource postgreSqlFirewallRule_AllowAllAzureIps 'Microsoft.DBforPostgreSQL/flexibleServers/firewallRules@2024-08-01' = {
+  name: 'AllowAllAzureIps'
+  properties: {
+    endIpAddress: '0.0.0.0'
+    startIpAddress: '0.0.0.0'
+  }
+  parent: postgres
+}
+
+resource db 'Microsoft.DBforPostgreSQL/flexibleServers/databases@2024-08-01' = {
+  name: 'dbName'
+  parent: postgres
+}
+
+resource connectionString 'Microsoft.KeyVault/vaults/secrets@2023-07-01' = {
+  name: 'connectionString'
+  properties: {
+    value: 'Host=${postgres.properties.fullyQualifiedDomainName};Username=${administratorLogin};Password=${administratorLoginPassword}'
+  }
+  parent: keyVault
+}
\ No newline at end of file
---FILE---
@@ -0,0 +1,72 @@
+﻿@description('The location for the resource(s) to be deployed.')
+param location string = resourceGroup().location
+
+param administratorLogin string
+
+@secure()
+param administratorLoginPassword string
+
+param keyVaultName string
+
+resource keyVault 'Microsoft.KeyVault/vaults@2023-07-01' existing = {
+  name: keyVaultName
+}
+
+resource postgres 'Microsoft.DBforPostgreSQL/flexibleServers@2024-08-01' = {
+  name: take('postgres-${uniqueString(resourceGroup().id)}', 63)
+  location: location
+  properties: {
+    administratorLogin: administratorLogin
+    administratorLoginPassword: administratorLoginPassword
+    availabilityZone: '1'
+    backup: {
+      backupRetentionDays: 7
+      geoRedundantBackup: 'Disabled'
+    }
+    highAvailability: {
+      mode: 'Disabled'
+    }
+    storage: {
+      storageSizeGB: 32
+    }
+    version: '16'
+  }
+  sku: {
+    name: 'Standard_B1ms'
+    tier: 'Burstable'
+  }
+  tags: {
+    'aspire-resource-name': 'postgres'
+  }
+}
+
+resource postgreSqlFirewallRule_AllowAllAzureIps 'Microsoft.DBforPostgreSQL/flexibleServers/firewallRules@2024-08-01' = {
+  name: 'AllowAllAzureIps'
+  properties: {
+    endIpAddress: '0.0.0.0'
+    startIpAddress: '0.0.0.0'
+  }
+  parent: postgres
+}
+
+resource postgreSqlFirewallRule_AllowAllIps 'Microsoft.DBforPostgreSQL/flexibleServers/firewallRules@2024-08-01' = {
+  name: 'AllowAllIps'
+  properties: {
+    endIpAddress: '255.255.255.255'
+    startIpAddress: '0.0.0.0'
+  }
+  parent: postgres
+}
+
+resource db 'Microsoft.DBforPostgreSQL/flexibleServers/databases@2024-08-01' = {
+  name: 'dbName'
+  parent: postgres
+}
+
+resource connectionString 'Microsoft.KeyVault/vaults/secrets@2023-07-01' = {
+  name: 'connectionString'
+  properties: {
+    value: 'Host=${postgres.properties.fullyQualifiedDomainName};Username=${administratorLogin};Password=${administratorLoginPassword}'
+  }
+  parent: keyVault
+}
\ No newline at end of file
---FILE---
@@ -0,0 +1,33 @@
+﻿@description('The location for the resource(s) to be deployed.')
+param location string = resourceGroup().location
+
+param keyVaultName string
+
+resource keyVault 'Microsoft.KeyVault/vaults@2023-07-01' existing = {
+  name: keyVaultName
+}
+
+resource cache 'Microsoft.Cache/redis@2024-03-01' = {
+  name: take('cache-${uniqueString(resourceGroup().id)}', 63)
+  location: location
+  properties: {
+    sku: {
+      name: 'Basic'
+      family: 'C'
+      capacity: 1
+    }
+    enableNonSslPort: false
+    minimumTlsVersion: '1.2'
+  }
+  tags: {
+    'aspire-resource-name': 'cache'
+  }
+}
+
+resource connectionString 'Microsoft.KeyVault/vaults/secrets@2023-07-01' = {
+  name: 'connectionString'
+  properties: {
+    value: '${cache.properties.hostName},ssl=true,password=${cache.listKeys().primaryKey}'
+  }
+  parent: keyVault
+}
\ No newline at end of file
---FILE---
@@ -0,0 +1,25 @@
+﻿@description('The location for the resource(s) to be deployed.')
+param location string = resourceGroup().location
+
+param searchSku string
+
+resource search 'Microsoft.Search/searchServices@2023-11-01' = {
+  name: take('search-${uniqueString(resourceGroup().id)}', 60)
+  location: location
+  properties: {
+    hostingMode: 'default'
+    disableLocalAuth: true
+    partitionCount: 1
+    replicaCount: 1
+  }
+  sku: {
+    name: searchSku
+  }
+  tags: {
+    'aspire-resource-name': 'search'
+  }
+}
+
+output connectionString string = 'Endpoint=https://${search.name}.search.windows.net'
+
+output name string = search.name
\ No newline at end of file
---FILE---
@@ -0,0 +1,47 @@
+﻿@description('The location for the resource(s) to be deployed.')
+param location string = resourceGroup().location
+
+param sku string = 'Standard'
+
+resource sb 'Microsoft.ServiceBus/namespaces@2024-01-01' = {
+  name: take('sb-${uniqueString(resourceGroup().id)}', 50)
+  location: location
+  properties: {
+    disableLocalAuth: true
+  }
+  sku: {
+    name: sku
+  }
+  tags: {
+    'aspire-resource-name': 'sb'
+  }
+}
+
+resource queue1 'Microsoft.ServiceBus/namespaces/queues@2024-01-01' = {
+  name: 'queue1'
+  parent: sb
+}
+
+resource queue2 'Microsoft.ServiceBus/namespaces/queues@2024-01-01' = {
+  name: 'queue2'
+  parent: sb
+}
+
+resource t1 'Microsoft.ServiceBus/namespaces/topics@2024-01-01' = {
+  name: 't1'
+  parent: sb
+}
+
+resource s3 'Microsoft.ServiceBus/namespaces/topics/subscriptions@2024-01-01' = {
+  name: 's3'
+  parent: t1
+}
+
+resource t2 'Microsoft.ServiceBus/namespaces/topics@2024-01-01' = {
+  name: 't2'
+  parent: sb
+}
+
+output serviceBusEndpoint string = sb.properties.serviceBusEndpoint
+
+output name string = sb.name
\ No newline at end of file
---FILE---
@@ -0,0 +1,47 @@
+﻿@description('The location for the resource(s) to be deployed.')
+param location string = resourceGroup().location
+
+param sku string = 'Standard'
+
+resource sb 'Microsoft.ServiceBus/namespaces@2024-01-01' = {
+  name: take('sb-${uniqueString(resourceGroup().id)}', 50)
+  location: location
+  properties: {
+    disableLocalAuth: true
+  }
+  sku: {
+    name: sku
+  }
+  tags: {
+    'aspire-resource-name': 'sb'
+  }
+}
+
+resource queue1 'Microsoft.ServiceBus/namespaces/queues@2024-01-01' = {
+  name: 'queue1'
+  parent: sb
+}
+
+resource queue2 'Microsoft.ServiceBus/namespaces/queues@2024-01-01' = {
+  name: 'queue2'
+  parent: sb
+}
+
+resource t1 'Microsoft.ServiceBus/namespaces/topics@2024-01-01' = {
+  name: 't1'
+  parent: sb
+}
+
+resource s3 'Microsoft.ServiceBus/namespaces/topics/subscriptions@2024-01-01' = {
+  name: 's3'
+  parent: t1
+}
+
+resource t2 'Microsoft.ServiceBus/namespaces/topics@2024-01-01' = {
+  name: 't2'
+  parent: sb
+}
+
+output serviceBusEndpoint string = sb.properties.serviceBusEndpoint
+
+output name string = sb.name
\ No newline at end of file
---FILE---
@@ -0,0 +1,48 @@
+﻿@description('The location for the resource(s) to be deployed.')
+param location string = resourceGroup().location
+
+resource sqlServerAdminManagedIdentity 'Microsoft.ManagedIdentity/userAssignedIdentities@2023-01-31' = {
+  name: take('sql-admin-${uniqueString(resourceGroup().id)}', 63)
+  location: location
+}
+
+resource sql 'Microsoft.Sql/servers@2021-11-01' = {
+  name: take('sql-${uniqueString(resourceGroup().id)}', 63)
+  location: location
+  properties: {
+    administrators: {
+      administratorType: 'ActiveDirectory'
+      login: sqlServerAdminManagedIdentity.name
+      sid: sqlServerAdminManagedIdentity.properties.principalId
+      tenantId: subscription().tenantId
+      azureADOnlyAuthentication: true
+    }
+    minimalTlsVersion: '1.2'
+    publicNetworkAccess: 'Enabled'
+    version: '12.0'
+  }
+  tags: {
+    'aspire-resource-name': 'sql'
+  }
+}
+
+resource sqlFirewallRule_AllowAllAzureIps 'Microsoft.Sql/servers/firewallRules@2021-11-01' = {
+  name: 'AllowAllAzureIps'
+  properties: {
+    endIpAddress: '0.0.0.0'
+    startIpAddress: '0.0.0.0'
+  }
+  parent: sql
+}
+
+resource db 'Microsoft.Sql/servers/databases@2021-11-01' = {
+  name: 'dbName'
+  location: location
+  parent: sql
+}
+
+output sqlServerFqdn string = sql.properties.fullyQualifiedDomainName
+
+output name string = sql.name
+
+output sqlServerAdminName string = sqlServerAdminManagedIdentity.name
\ No newline at end of file
---FILE---
@@ -0,0 +1,57 @@
+﻿@description('The location for the resource(s) to be deployed.')
+param location string = resourceGroup().location
+
+resource sqlServerAdminManagedIdentity 'Microsoft.ManagedIdentity/userAssignedIdentities@2023-01-31' = {
+  name: take('sql-admin-${uniqueString(resourceGroup().id)}', 63)
+  location: location
+}
+
+resource sql 'Microsoft.Sql/servers@2021-11-01' = {
+  name: take('sql-${uniqueString(resourceGroup().id)}', 63)
+  location: location
+  properties: {
+    administrators: {
+      administratorType: 'ActiveDirectory'
+      login: sqlServerAdminManagedIdentity.name
+      sid: sqlServerAdminManagedIdentity.properties.principalId
+      tenantId: subscription().tenantId
+      azureADOnlyAuthentication: true
+    }
+    minimalTlsVersion: '1.2'
+    publicNetworkAccess: 'Enabled'
+    version: '12.0'
+  }
+  tags: {
+    'aspire-resource-name': 'sql'
+  }
+}
+
+resource sqlFirewallRule_AllowAllAzureIps 'Microsoft.Sql/servers/firewallRules@2021-11-01' = {
+  name: 'AllowAllAzureIps'
+  properties: {
+    endIpAddress: '0.0.0.0'
+    startIpAddress: '0.0.0.0'
+  }
+  parent: sql
+}
+
+resource sqlFirewallRule_AllowAllIps 'Microsoft.Sql/servers/firewallRules@2021-11-01' = {
+  name: 'AllowAllIps'
+  properties: {
+    endIpAddress: '255.255.255.255'
+    startIpAddress: '0.0.0.0'
+  }
+  parent: sql
+}
+
+resource db 'Microsoft.Sql/servers/databases@2021-11-01' = {
+  name: 'dbName'
+  location: location
+  parent: sql
+}
+
+output sqlServerFqdn string = sql.properties.fullyQualifiedDomainName
+
+output name string = sql.name
+
+output sqlServerAdminName string = sqlServerAdminManagedIdentity.name
\ No newline at end of file
---FILE---
@@ -0,0 +1,35 @@
+﻿@description('The location for the resource(s) to be deployed.')
+param location string = resourceGroup().location
+
+resource storage 'Microsoft.Storage/storageAccounts@2024-01-01' = {
+  name: take('storage${uniqueString(resourceGroup().id)}', 24)
+  kind: 'StorageV2'
+  location: location
+  sku: {
+    name: 'Standard_GRS'
+  }
+  properties: {
+    accessTier: 'Hot'
+    allowSharedKeyAccess: false
+    minimumTlsVersion: 'TLS1_2'
+    networkAcls: {
+      defaultAction: 'Allow'
+    }
+  }
+  tags: {
+    'aspire-resource-name': 'storage'
+  }
+}
+
+resource blobs 'Microsoft.Storage/storageAccounts/blobServices@2024-01-01' = {
+  name: 'default'
+  parent: storage
+}
+
+output blobEndpoint string = storage.properties.primaryEndpoints.blob
+
+output queueEndpoint string = storage.properties.primaryEndpoints.queue
+
+output tableEndpoint string = storage.properties.primaryEndpoints.table
+
+output name string = storage.name
\ No newline at end of file
---FILE---
@@ -0,0 +1,35 @@
+﻿@description('The location for the resource(s) to be deployed.')
+param location string = resourceGroup().location
+
+resource storage 'Microsoft.Storage/storageAccounts@2024-01-01' = {
+  name: take('storage${uniqueString(resourceGroup().id)}', 24)
+  kind: 'StorageV2'
+  location: location
+  sku: {
+    name: 'Standard_GRS'
+  }
+  properties: {
+    accessTier: 'Hot'
+    allowSharedKeyAccess: true
+    minimumTlsVersion: 'TLS1_2'
+    networkAcls: {
+      defaultAction: 'Allow'
+    }
+  }
+  tags: {
+    'aspire-resource-name': 'storage'
+  }
+}
+
+resource blobs 'Microsoft.Storage/storageAccounts/blobServices@2024-01-01' = {
+  name: 'default'
+  parent: storage
+}
+
+output blobEndpoint string = storage.properties.primaryEndpoints.blob
+
+output queueEndpoint string = storage.properties.primaryEndpoints.queue
+
+output tableEndpoint string = storage.properties.primaryEndpoints.table
+
+output name string = storage.name
\ No newline at end of file
---FILE---
@@ -0,0 +1,35 @@
+﻿@description('The location for the resource(s) to be deployed.')
+param location string = resourceGroup().location
+
+resource storage 'Microsoft.Storage/storageAccounts@2024-01-01' = {
+  name: take('storage${uniqueString(resourceGroup().id)}', 24)
+  kind: 'StorageV2'
+  location: location
+  sku: {
+    name: 'Standard_GRS'
+  }
+  properties: {
+    accessTier: 'Hot'
+    allowSharedKeyAccess: false
+    minimumTlsVersion: 'TLS1_2'
+    networkAcls: {
+      defaultAction: 'Allow'
+    }
+  }
+  tags: {
+    'aspire-resource-name': 'storage'
+  }
+}
+
+resource blobs 'Microsoft.Storage/storageAccounts/blobServices@2024-01-01' = {
+  name: 'default'
+  parent: storage
+}
+
+output blobEndpoint string = storage.properties.primaryEndpoints.blob
+
+output queueEndpoint string = storage.properties.primaryEndpoints.queue
+
+output tableEndpoint string = storage.properties.primaryEndpoints.table
+
+output name string = storage.name
\ No newline at end of file
---FILE---
@@ -0,0 +1,35 @@
+﻿@description('The location for the resource(s) to be deployed.')
+param location string = resourceGroup().location
+
+resource storage 'Microsoft.Storage/storageAccounts@2024-01-01' = {
+  name: take('storage${uniqueString(resourceGroup().id)}', 24)
+  kind: 'StorageV2'
+  location: location
+  sku: {
+    name: 'Standard_GRS'
+  }
+  properties: {
+    accessTier: 'Hot'
+    allowSharedKeyAccess: true
+    minimumTlsVersion: 'TLS1_2'
+    networkAcls: {
+      defaultAction: 'Allow'
+    }
+  }
+  tags: {
+    'aspire-resource-name': 'storage'
+  }
+}
+
+resource blobs 'Microsoft.Storage/storageAccounts/blobServices@2024-01-01' = {
+  name: 'default'
+  parent: storage
+}
+
+output blobEndpoint string = storage.properties.primaryEndpoints.blob
+
+output queueEndpoint string = storage.properties.primaryEndpoints.queue
+
+output tableEndpoint string = storage.properties.primaryEndpoints.table
+
+output name string = storage.name
\ No newline at end of file
---FILE---
@@ -0,0 +1,22 @@
+﻿@description('The location for the resource(s) to be deployed.')
+param location string = resourceGroup().location
+
+param sku string = 'Free_F1'
+
+param capacity int = 1
+
+resource wps1 'Microsoft.SignalRService/webPubSub@2024-03-01' = {
+  name: take('wps1-${uniqueString(resourceGroup().id)}', 63)
+  location: location
+  sku: {
+    name: sku
+    capacity: capacity
+  }
+  tags: {
+    'aspire-resource-name': 'wps1'
+  }
+}
+
+output endpoint string = 'https://${wps1.properties.hostName}'
+
+output name string = wps1.name
\ No newline at end of file
---FILE---
@@ -0,0 +1,22 @@
+﻿@description('The location for the resource(s) to be deployed.')
+param location string = resourceGroup().location
+
+param sku string = 'Free_F1'
+
+param capacity int = 1
+
+resource wps1 'Microsoft.SignalRService/webPubSub@2024-03-01' = {
+  name: take('wps1-${uniqueString(resourceGroup().id)}', 63)
+  location: location
+  sku: {
+    name: sku
+    capacity: capacity
+  }
+  tags: {
+    'aspire-resource-name': 'wps1'
+  }
+}
+
+output endpoint string = 'https://${wps1.properties.hostName}'
+
+output name string = wps1.name
\ No newline at end of file
---FILE---
@@ -20,4 +20,6 @@ resource appInsights 'Microsoft.Insights/components@2020-02-02' = {
   }
 }
 
-output appInsightsConnectionString string = appInsights.properties.ConnectionString
\ No newline at end of file
+output appInsightsConnectionString string = appInsights.properties.ConnectionString
+
+output name string = appInsights.name
---FILE---
@@ -20,4 +20,6 @@ resource appInsights 'Microsoft.Insights/components@2020-02-02' = {
   }
 }
 
-output appInsightsConnectionString string = appInsights.properties.ConnectionString
\ No newline at end of file
+output appInsightsConnectionString string = appInsights.properties.ConnectionString
+
+output name string = appInsights.name
---FILE---
@@ -31,4 +31,6 @@ resource appInsights 'Microsoft.Insights/components@2020-02-02' = {
   }
 }
 
-output appInsightsConnectionString string = appInsights.properties.ConnectionString
\ No newline at end of file
+output appInsightsConnectionString string = appInsights.properties.ConnectionString
+
+output name string = appInsights.name
---FILE---
@@ -14,4 +14,6 @@ resource logAnalyticsWorkspace 'Microsoft.OperationalInsights/workspaces@2023-09
   }
 }
 
-output logAnalyticsWorkspaceId string = logAnalyticsWorkspace.id
\ No newline at end of file
+output logAnalyticsWorkspaceId string = logAnalyticsWorkspace.id
+
+output name string = logAnalyticsWorkspace.name
---FILE---
@@ -35,7 +35,7 @@ resource sqlFirewallRule_AllowAllAzureIps 'Microsoft.Sql/servers/firewallRules@2
   parent: sql
 }
 
-resource db 'Microsoft.Sql/servers/databases@2021-11-01' = {
+resource db 'Microsoft.Sql/servers/databases@2023-08-01' = {
   name: 'dbName'
   location: location
   parent: sql
@@ -45,4 +45,4 @@ output sqlServerFqdn string = sql.properties.fullyQualifiedDomainName
 
 output name string = sql.name
 
-output sqlServerAdminName string = sqlServerAdminManagedIdentity.name
\ No newline at end of file
+output sqlServerAdminName string = sqlServerAdminManagedIdentity.name
---FILE---
@@ -44,7 +44,7 @@ resource sqlFirewallRule_AllowAllIps 'Microsoft.Sql/servers/firewallRules@2021-1
   parent: sql
 }
 
-resource db 'Microsoft.Sql/servers/databases@2021-11-01' = {
+resource db 'Microsoft.Sql/servers/databases@2023-08-01' = {
   name: 'dbName'
   location: location
   parent: sql
@@ -54,4 +54,4 @@ output sqlServerFqdn string = sql.properties.fullyQualifiedDomainName
 
 output name string = sql.name
 
-output sqlServerAdminName string = sqlServerAdminManagedIdentity.name
\ No newline at end of file
+output sqlServerAdminName string = sqlServerAdminManagedIdentity.name
---FILE---
@@ -1,14 +1,23 @@
 // Licensed to the .NET Foundation under one or more agreements.
 // The .NET Foundation licenses this file to you under the MIT license.
 
+#pragma warning disable IDE0005 // Using directive is unnecessary
+using System.Net.Sockets;
+using System.Threading.Tasks;
+using System.IO;
+using System.Linq;
+using System;
 using Aspire.Hosting.ApplicationModel;
 using Aspire.Hosting.Tests.Utils;
 using Aspire.Hosting.Utils;
 using Azure.Provisioning.Storage;
+using Microsoft.Extensions.DependencyInjection;
+using Xunit;
+using static Aspire.Hosting.Utils.AzureManifestUtils;
 
 namespace Aspire.Hosting.Azure.Tests;
 
-public class AzureStorageExtensionsTests
+public class AzureStorageExtensionsTests(ITestOutputHelper output)
 {
     [Theory]
     [InlineData(null)]
@@ -293,162 +302,425 @@ public async Task AddAzureStorageEmulator()
     {
         using var builder = TestDistributedApplicationBuilder.Create();
 
-        var azuriteEndpoint = builder.AddAzureStorage("storage").RunAsEmulator(configure =>
+        var storage = builder.AddAzureStorage("storage").RunAsEmulator(e =>
         {
-            configure.WithEndpoint("blob", e => e.AllocatedEndpoint = new AllocatedEndpoint(e, "localhost", 10020));
-            configure.WithEndpoint("queue", e => e.AllocatedEndpoint = new AllocatedEndpoint(e, "localhost", 10021));
-            configure.WithEndpoint("table", e => e.AllocatedEndpoint = new AllocatedEndpoint(e, "localhost", 10022));
+            e.WithEndpoint("blob", e => e.AllocatedEndpoint = new(e, "localhost", 10000));
+            e.WithEndpoint("queue", e => e.AllocatedEndpoint = new(e, "localhost", 10001));
+            e.WithEndpoint("table", e => e.AllocatedEndpoint = new(e, "localhost", 10002));
         });
 
-        Assert.Equal("storage", azuriteEndpoint.Resource.Name);
-        Assert.True(azuriteEndpoint.Resource.IsContainer(), "The resource should be a container resource.");
+        Assert.True(storage.Resource.IsContainer());
+
+        var blob = storage.AddBlobs("blob");
+        var queue = storage.AddQueues("queue");
+        var table = storage.AddTables("table");
+
+        EndpointReference GetEndpointReference(string name, int port)
+            => new(storage.Resource, new EndpointAnnotation(ProtocolType.Tcp, name: name, targetPort: port));
 
-        var blob = azuriteEndpoint.AddBlobs("blob");
-        blob.AddBlobContainer("container");
+        var blobqs = AzureStorageEmulatorConnectionString.Create(blobEndpoint: GetEndpointReference("blob", 10000)).ValueExpression;
+        var queueqs = AzureStorageEmulatorConnectionString.Create(queueEndpoint: GetEndpointReference("queue", 10001)).ValueExpression;
+        var tableqs = AzureStorageEmulatorConnectionString.Create(tableEndpoint: GetEndpointReference("table", 10002)).ValueExpression;
 
-        Assert.Equal("DefaultEndpointsProtocol=http;AccountName=devstoreaccount1;AccountKey=Eby8vdM02xNOcqFlqUwJPLlmEtlCDXJ1OUzFT50uSRZ6IFsuFq2UVErCz4I6tq/K1SZFPTOtr/KBHBeksoGMGw==;BlobEndpoint=http://127.0.0.1:10020/devstoreaccount1;", await blob.Resource.ConnectionStringExpression.GetValueAsync(default));
+        Assert.Equal(blobqs, blob.Resource.ConnectionStringExpression.ValueExpression);
+        Assert.Equal(queueqs, queue.Resource.ConnectionStringExpression.ValueExpression);
+        Assert.Equal(tableqs, table.Resource.ConnectionStringExpression.ValueExpression);
 
-        var queue = azuriteEndpoint.AddQueues("queue");
-        Assert.Equal("DefaultEndpointsProtocol=http;AccountName=devstoreaccount1;AccountKey=Eby8vdM02xNOcqFlqUwJPLlmEtlCDXJ1OUzFT50uSRZ6IFsuFq2UVErCz4I6tq/K1SZFPTOtr/KBHBeksoGMGw==;QueueEndpoint=http://127.0.0.1:10021/devstoreaccount1;", await queue.Resource.ConnectionStringExpression.GetValueAsync(default));
+        string Resolve(string? qs, string name, int port) =>
+            qs!.Replace("{storage.bindings." + name + ".host}", "127.0.0.1")
+               .Replace("{storage.bindings." + name + ".port}", port.ToString());
 
-        var table = azuriteEndpoint.AddTables("table");
-        Assert.Equal("DefaultEndpointsProtocol=http;AccountName=devstoreaccount1;AccountKey=Eby8vdM02xNOcqFlqUwJPLlmEtlCDXJ1OUzFT50uSRZ6IFsuFq2UVErCz4I6tq/K1SZFPTOtr/KBHBeksoGMGw==;TableEndpoint=http://127.0.0.1:10022/devstoreaccount1;", await table.Resource.ConnectionStringExpression.GetValueAsync(default));
+        Assert.Equal(Resolve(blobqs, "blob", 10000), await ((IResourceWithConnectionString)blob.Resource).GetConnectionStringAsync());
+        Assert.Equal(Resolve(queueqs, "queue", 10001), await ((IResourceWithConnectionString)queue.Resource).GetConnectionStringAsync());
+        Assert.Equal(Resolve(tableqs, "table", 10002), await ((IResourceWithConnectionString)table.Resource).GetConnectionStringAsync());
     }
 
     [Fact]
     public async Task AddAzureStorageViaRunMode()
     {
         using var builder = TestDistributedApplicationBuilder.Create();
 
+        var storagesku = builder.AddParameter("storagesku");
         var storage = builder.AddAzureStorage("storage")
             .ConfigureInfrastructure(infrastructure =>
             {
-                var storageAccount = infrastructure.GetProvisionableResources().OfType<StorageAccount>().Single();
-                Assert.NotNull(storageAccount);
+                var sa = infrastructure.GetProvisionableResources().OfType<StorageAccount>().Single();
+                sa.Sku = new StorageSku()
+                {
+                    Name = storagesku.AsProvisioningParameter(infrastructure)
+                };
             });
 
         storage.Resource.Outputs["blobEndpoint"] = "https://myblob";
         storage.Resource.Outputs["queueEndpoint"] = "https://myqueue";
         storage.Resource.Outputs["tableEndpoint"] = "https://mytable";
 
+        // Check storage resource.
+        Assert.Equal("storage", storage.Resource.Name);
+
+        var storageManifest = await AzureManifestUtils.GetManifestWithBicep(storage.Resource);
+
+        var expectedStorageManifest = """
+            {
+              "type": "azure.bicep.v0",
+              "path": "storage.module.bicep",
+              "params": {
+                "storagesku": "{storagesku.value}"
+              }
+            }
+            """;
+        Assert.Equal(expectedStorageManifest, storageManifest.ManifestNode.ToString());
+
+        await Verify(storageManifest.BicepText, extension: "bicep");
+
+        // Check blob resource.
         var blob = storage.AddBlobs("blob");
+
+        var connectionStringBlobResource = (IResourceWithConnectionString)blob.Resource;
+
+        Assert.Equal("https://myblob", await connectionStringBlobResource.GetConnectionStringAsync());
+        var expectedBlobManifest = """
+            {
+              "type": "value.v0",
+              "connectionString": "{storage.outputs.blobEndpoint}"
+            }
+            """;
+        var blobManifest = await ManifestUtils.GetManifest(blob.Resource);
+        Assert.Equal(expectedBlobManifest, blobManifest.ToString());
+
+        // Check queue resource.
         var queue = storage.AddQueues("queue");
-        var table = storage.AddTables("table");
 
-        var manifest = await AzureManifestUtils.GetManifestWithBicep(storage.Resource);
-        var expectedManifest = """
+        var connectionStringQueueResource = (IResourceWithConnectionString)queue.Resource;
+
+        Assert.Equal("https://myqueue", await connectionStringQueueResource.GetConnectionStringAsync());
+        var expectedQueueManifest = """
             {
-              "type": "azure.bicep.v0",
-              "path": "storage.module.bicep"
+              "type": "value.v0",
+              "connectionString": "{storage.outputs.queueEndpoint}"
             }
             """;
-        Assert.Equal(expectedManifest, manifest.ManifestNode.ToString());
+        var queueManifest = await ManifestUtils.GetManifest(queue.Resource);
+        Assert.Equal(expectedQueueManifest, queueManifest.ToString());
 
-        Assert.Equal("storage", storage.Resource.Name);
-        Assert.Equal("https://myblob", await blob.Resource.ConnectionStringExpression.GetValueAsync(default));
-        Assert.Equal("https://myqueue", await queue.Resource.ConnectionStringExpression.GetValueAsync(default));
-        Assert.Equal("https://mytable", await table.Resource.ConnectionStringExpression.GetValueAsync(default));
+        // Check table resource.
+        var table = storage.AddTables("table");
 
-        await Verify(manifest.BicepText, extension: "bicep");
+        var connectionStringTableResource = (IResourceWithConnectionString)table.Resource;
+
+        Assert.Equal("https://mytable", await connectionStringTableResource.GetConnectionStringAsync());
+        var expectedTableManifest = """
+            {
+              "type": "value.v0",
+              "connectionString": "{storage.outputs.tableEndpoint}"
+            }
+            """;
+        var tableManifest = await ManifestUtils.GetManifest(table.Resource);
+        Assert.Equal(expectedTableManifest, tableManifest.ToString());
     }
 
     [Fact]
     public async Task AddAzureStorageViaRunModeAllowSharedKeyAccessOverridesDefaultFalse()
     {
         using var builder = TestDistributedApplicationBuilder.Create();
 
+        var storagesku = builder.AddParameter("storagesku");
         var storage = builder.AddAzureStorage("storage")
             .ConfigureInfrastructure(infrastructure =>
             {
-                var storageAccount = infrastructure.GetProvisionableResources().OfType<StorageAccount>().Single();
-                Assert.NotNull(storageAccount);
-                storageAccount.AllowSharedKeyAccess = true;
+                var sa = infrastructure.GetProvisionableResources().OfType<StorageAccount>().Single();
+                sa.Sku = new StorageSku()
+                {
+                    Name = storagesku.AsProvisioningParameter(infrastructure)
+                };
+                sa.AllowSharedKeyAccess = true;
             });
 
         storage.Resource.Outputs["blobEndpoint"] = "https://myblob";
+        storage.Resource.Outputs["queueEndpoint"] = "https://myqueue";
+        storage.Resource.Outputs["tableEndpoint"] = "https://mytable";
 
-        var blob = storage.AddBlobs("blob");
+        // Check storage resource.
+        Assert.Equal("storage", storage.Resource.Name);
 
-        var manifest = await AzureManifestUtils.GetManifestWithBicep(storage.Resource);
-        var expectedManifest = """
+        var storageManifest = await AzureManifestUtils.GetManifestWithBicep(storage.Resource);
+
+        var expectedStorageManifest = """
             {
               "type": "azure.bicep.v0",
-              "path": "storage.module.bicep"
+              "path": "storage.module.bicep",
+              "params": {
+                "storagesku": "{storagesku.value}"
+              }
             }
             """;
-        Assert.Equal(expectedManifest, manifest.ManifestNode.ToString());
+        Assert.Equal(expectedStorageManifest, storageManifest.ManifestNode.ToString());
 
-        Assert.Equal("storage", storage.Resource.Name);
-        Assert.Equal("https://myblob", await blob.Resource.ConnectionStringExpression.GetValueAsync(default));
+        await Verify(storageManifest.BicepText, extension: "bicep");
 
-        await Verify(manifest.BicepText, extension: "bicep");
+        // Check blob resource.
+        var blob = storage.AddBlobs("blob");
+
+        var connectionStringBlobResource = (IResourceWithConnectionString)blob.Resource;
+
+        Assert.Equal("https://myblob", await connectionStringBlobResource.GetConnectionStringAsync());
+        var expectedBlobManifest = """
+            {
+              "type": "value.v0",
+              "connectionString": "{storage.outputs.blobEndpoint}"
+            }
+            """;
+        var blobManifest = await ManifestUtils.GetManifest(blob.Resource);
+        Assert.Equal(expectedBlobManifest, blobManifest.ToString());
+
+        // Check queue resource.
+        var queue = storage.AddQueues("queue");
+
+        var connectionStringQueueResource = (IResourceWithConnectionString)queue.Resource;
+
+        Assert.Equal("https://myqueue", await connectionStringQueueResource.GetConnectionStringAsync());
+        var expectedQueueManifest = """
+            {
+              "type": "value.v0",
+              "connectionString": "{storage.outputs.queueEndpoint}"
+            }
+            """;
+        var queueManifest = await ManifestUtils.GetManifest(queue.Resource);
+        Assert.Equal(expectedQueueManifest, queueManifest.ToString());
+
+        // Check table resource.
+        var table = storage.AddTables("table");
+
+        var connectionStringTableResource = (IResourceWithConnectionString)table.Resource;
+
+        Assert.Equal("https://mytable", await connectionStringTableResource.GetConnectionStringAsync());
+        var expectedTableManifest = """
+            {
+              "type": "value.v0",
+              "connectionString": "{storage.outputs.tableEndpoint}"
+            }
+            """;
+        var tableManifest = await ManifestUtils.GetManifest(table.Resource);
+        Assert.Equal(expectedTableManifest, tableManifest.ToString());
     }
 
     [Fact]
     public async Task AddAzureStorageViaPublishMode()
     {
         using var builder = TestDistributedApplicationBuilder.Create(DistributedApplicationOperation.Publish);
 
+        var storagesku = builder.AddParameter("storagesku");
         var storage = builder.AddAzureStorage("storage")
             .ConfigureInfrastructure(infrastructure =>
             {
-                var storageAccount = infrastructure.GetProvisionableResources().OfType<StorageAccount>().Single();
-                Assert.NotNull(storageAccount);
+                var sa = infrastructure.GetProvisionableResources().OfType<StorageAccount>().Single();
+                sa.Sku = new StorageSku()
+                {
+                    Name = storagesku.AsProvisioningParameter(infrastructure)
+                };
             });
 
+        var blob = storage.AddBlobs("blob");
+        var queue = storage.AddQueues("queue");
+        var table = storage.AddTables("table");
+
         storage.Resource.Outputs["blobEndpoint"] = "https://myblob";
         storage.Resource.Outputs["queueEndpoint"] = "https://myqueue";
         storage.Resource.Outputs["tableEndpoint"] = "https://mytable";
 
-        var blob = storage.AddBlobs("blob");
-        var queue = storage.AddQueues("queue");
-        var table = storage.AddTables("table");
+        // Check storage resource.
+        Assert.Equal("storage", storage.Resource.Name);
 
-        var manifest = await AzureManifestUtils.GetManifestWithBicep(storage.Resource);
-        var expectedManifest = """
+        using var app = builder.Build();
+        var model = app.Services.GetRequiredService<DistributedApplicationModel>();
+        var storageManifest = await GetManifestWithBicep(model, storage.Resource);
+
+        var expectedStorageManifest = """
             {
               "type": "azure.bicep.v0",
-              "path": "storage.module.bicep"
+              "path": "storage.module.bicep",
+              "params": {
+                "storagesku": "{storagesku.value}"
+              }
             }
             """;
-        Assert.Equal(expectedManifest, manifest.ManifestNode.ToString());
+        Assert.Equal(expectedStorageManifest, storageManifest.ManifestNode.ToString());
 
-        Assert.Equal("storage", storage.Resource.Name);
-        Assert.Equal("https://myblob", await blob.Resource.ConnectionStringExpression.GetValueAsync(default));
-        Assert.Equal("https://myqueue", await queue.Resource.ConnectionStringExpression.GetValueAsync(default));
-        Assert.Equal("https://mytable", await table.Resource.ConnectionStringExpression.GetValueAsync(default));
+        await Verify(storageManifest.BicepText, extension: "bicep");
 
-        await Verify(manifest.BicepText, extension: "bicep");
+        var storageRoles = Assert.Single(model.Resources.OfType<AzureProvisioningResource>(), r => r.Name == "storage-roles");
+        var storageRolesManifest = await GetManifestWithBicep(storageRoles, skipPreparer: true);
+        var expectedBicep = """
+            @description('The location for the resource(s) to be deployed.')
+            param location string = resourceGroup().location
+
+            param storage_outputs_name string
+
+            param principalType string
+
+            param principalId string
+
+            resource storage 'Microsoft.Storage/storageAccounts@2024-01-01' existing = {
+              name: storage_outputs_name
+            }
+
+            resource storage_StorageBlobDataContributor 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
+              name: guid(storage.id, principalId, subscriptionResourceId('Microsoft.Authorization/roleDefinitions', 'ba92f5b4-2d11-453d-a403-e96b0029c9fe'))
+              properties: {
+                principalId: principalId
+                roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', 'ba92f5b4-2d11-453d-a403-e96b0029c9fe')
+                principalType: principalType
+              }
+              scope: storage
+            }
+
+            resource storage_StorageTableDataContributor 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
+              name: guid(storage.id, principalId, subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '0a9a7e1f-b9d0-4cc4-a60d-0319b160aaa3'))
+              properties: {
+                principalId: principalId
+                roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '0a9a7e1f-b9d0-4cc4-a60d-0319b160aaa3')
+                principalType: principalType
+              }
+              scope: storage
+            }
+
+            resource storage_StorageQueueDataContributor 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
+              name: guid(storage.id, principalId, subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '974c5e8b-45b9-4653-ba55-5f855dd0fb88'))
+              properties: {
+                principalId: principalId
+                roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '974c5e8b-45b9-4653-ba55-5f855dd0fb88')
+                principalType: principalType
+              }
+              scope: storage
+            }
+            """;
+        output.WriteLine(storageRolesManifest.BicepText);
+        Assert.Equal(expectedBicep, storageRolesManifest.BicepText);
+
+        // Check blob resource.
+
+        var connectionStringBlobResource = (IResourceWithConnectionString)blob.Resource;
+
+        Assert.Equal("https://myblob", await connectionStringBlobResource.GetConnectionStringAsync());
+        var expectedBlobManifest = """
+            {
+              "type": "value.v0",
+              "connectionString": "{storage.outputs.blobEndpoint}"
+            }
+            """;
+        var blobManifest = await ManifestUtils.GetManifest(blob.Resource);
+        Assert.Equal(expectedBlobManifest, blobManifest.ToString());
+
+        // Check queue resource.
+        var connectionStringQueueResource = (IResourceWithConnectionString)queue.Resource;
+
+        Assert.Equal("https://myqueue", await connectionStringQueueResource.GetConnectionStringAsync());
+        var expectedQueueManifest = """
+            {
+              "type": "value.v0",
+              "connectionString": "{storage.outputs.queueEndpoint}"
+            }
+            """;
+        var queueManifest = await ManifestUtils.GetManifest(queue.Resource);
+        Assert.Equal(expectedQueueManifest, queueManifest.ToString());
+
+        // Check table resource.
+        var connectionStringTableResource = (IResourceWithConnectionString)table.Resource;
+
+        Assert.Equal("https://mytable", await connectionStringTableResource.GetConnectionStringAsync());
+        var expectedTableManifest = """
+            {
+              "type": "value.v0",
+              "connectionString": "{storage.outputs.tableEndpoint}"
+            }
+            """;
+        var tableManifest = await ManifestUtils.GetManifest(table.Resource);
+        Assert.Equal(expectedTableManifest, tableManifest.ToString());
     }
 
     [Fact]
     public async Task AddAzureStorageViaPublishModeEnableAllowSharedKeyAccessOverridesDefaultFalse()
     {
         using var builder = TestDistributedApplicationBuilder.Create(DistributedApplicationOperation.Publish);
 
+        var storagesku = builder.AddParameter("storagesku");
         var storage = builder.AddAzureStorage("storage")
             .ConfigureInfrastructure(infrastructure =>
             {
-                var storageAccount = infrastructure.GetProvisionableResources().OfType<StorageAccount>().Single();
-                Assert.NotNull(storageAccount);
-                storageAccount.AllowSharedKeyAccess = true;
+                var sa = infrastructure.GetProvisionableResources().OfType<StorageAccount>().Single();
+                sa.Sku = new StorageSku()
+                {
+                    Name = storagesku.AsProvisioningParameter(infrastructure)
+                };
+                sa.AllowSharedKeyAccess = true;
             });
 
-        var blob = storage.AddBlobs("blob");
         storage.Resource.Outputs["blobEndpoint"] = "https://myblob";
+        storage.Resource.Outputs["queueEndpoint"] = "https://myqueue";
+        storage.Resource.Outputs["tableEndpoint"] = "https://mytable";
 
-        var manifest = await AzureManifestUtils.GetManifestWithBicep(storage.Resource);
-        var expectedManifest = """
+        // Check storage resource.
+        Assert.Equal("storage", storage.Resource.Name);
+
+        var storageManifest = await AzureManifestUtils.GetManifestWithBicep(storage.Resource);
+
+        var expectedStorageManifest = """
             {
               "type": "azure.bicep.v0",
-              "path": "storage.module.bicep"
+              "path": "storage.module.bicep",
+              "params": {
+                "storagesku": "{storagesku.value}"
+              }
             }
             """;
-        Assert.Equal(expectedManifest, manifest.ManifestNode.ToString());
 
-        Assert.Equal("storage", storage.Resource.Name);
-        Assert.Equal("https://myblob", await blob.Resource.ConnectionStringExpression.GetValueAsync(default));
+        Assert.Equal(expectedStorageManifest, storageManifest.ManifestNode.ToString());
 
-        await Verify(manifest.BicepText, extension: "bicep");
+        await Verify(storageManifest.BicepText, extension: "bicep");
+
+        // Check blob resource.
+        var blob = storage.AddBlobs("blob");
+
+        var connectionStringBlobResource = (IResourceWithConnectionString)blob.Resource;
+
+        Assert.Equal("https://myblob", await connectionStringBlobResource.GetConnectionStringAsync());
+        var expectedBlobManifest = """
+            {
+              "type": "value.v0",
+              "connectionString": "{storage.outputs.blobEndpoint}"
+            }
+            """;
+        var blobManifest = await ManifestUtils.GetManifest(blob.Resource);
+        Assert.Equal(expectedBlobManifest, blobManifest.ToString());
+
+        // Check queue resource.
+        var queue = storage.AddQueues("queue");
+
+        var connectionStringQueueResource = (IResourceWithConnectionString)queue.Resource;
+
+        Assert.Equal("https://myqueue", await connectionStringQueueResource.GetConnectionStringAsync());
+        var expectedQueueManifest = """
+            {
+              "type": "value.v0",
+              "connectionString": "{storage.outputs.queueEndpoint}"
+            }
+            """;
+        var queueManifest = await ManifestUtils.GetManifest(queue.Resource);
+        Assert.Equal(expectedQueueManifest, queueManifest.ToString());
+
+        // Check table resource.
+        var table = storage.AddTables("table");
+
+        var connectionStringTableResource = (IResourceWithConnectionString)table.Resource;
+
+        Assert.Equal("https://mytable", await connectionStringTableResource.GetConnectionStringAsync());
+        var expectedTableManifest = """
+            {
+              "type": "value.v0",
+              "connectionString": "{storage.outputs.tableEndpoint}"
+            }
+            """;
+        var tableManifest = await ManifestUtils.GetManifest(table.Resource);
+        Assert.Equal(expectedTableManifest, tableManifest.ToString());
     }
 }
---FILE---
@@ -1,18 +1,12 @@
 // Licensed to the .NET Foundation under one or more agreements.
 // The .NET Foundation licenses this file to you under the MIT license.
 
-#pragma warning disable IDE0005 // Using directive is unnecessary
 using System.Net.Sockets;
-using System.Threading.Tasks;
-using System.IO;
-using System.Linq;
-using System;
 using Aspire.Hosting.ApplicationModel;
 using Aspire.Hosting.Tests.Utils;
 using Aspire.Hosting.Utils;
 using Azure.Provisioning.Storage;
 using Microsoft.Extensions.DependencyInjection;
-using Xunit;
 using static Aspire.Hosting.Utils.AzureManifestUtils;
 
 namespace Aspire.Hosting.Azure.Tests;
---FILE---
@@ -1,12 +1,14 @@
 ﻿@description('The location for the resource(s) to be deployed.')
 param location string = resourceGroup().location
 
+param storagesku string
+
 resource storage 'Microsoft.Storage/storageAccounts@2024-01-01' = {
   name: take('storage${uniqueString(resourceGroup().id)}', 24)
   kind: 'StorageV2'
   location: location
   sku: {
-    name: 'Standard_GRS'
+    name: storagesku
   }
   properties: {
     accessTier: 'Hot'
@@ -32,4 +34,4 @@ output queueEndpoint string = storage.properties.primaryEndpoints.queue
 
 output tableEndpoint string = storage.properties.primaryEndpoints.table
 
-output name string = storage.name
\ No newline at end of file
+output name string = storage.name
---FILE---
@@ -1,12 +1,14 @@
 ﻿@description('The location for the resource(s) to be deployed.')
 param location string = resourceGroup().location
 
+param storagesku string
+
 resource storage 'Microsoft.Storage/storageAccounts@2024-01-01' = {
   name: take('storage${uniqueString(resourceGroup().id)}', 24)
   kind: 'StorageV2'
   location: location
   sku: {
-    name: 'Standard_GRS'
+    name: storagesku
   }
   properties: {
     accessTier: 'Hot'
@@ -32,4 +34,4 @@ output queueEndpoint string = storage.properties.primaryEndpoints.queue
 
 output tableEndpoint string = storage.properties.primaryEndpoints.table
 
-output name string = storage.name
\ No newline at end of file
+output name string = storage.name
---FILE---
@@ -1,12 +1,14 @@
 ﻿@description('The location for the resource(s) to be deployed.')
 param location string = resourceGroup().location
 
+param storagesku string
+
 resource storage 'Microsoft.Storage/storageAccounts@2024-01-01' = {
   name: take('storage${uniqueString(resourceGroup().id)}', 24)
   kind: 'StorageV2'
   location: location
   sku: {
-    name: 'Standard_GRS'
+    name: storagesku
   }
   properties: {
     accessTier: 'Hot'
@@ -32,4 +34,4 @@ output queueEndpoint string = storage.properties.primaryEndpoints.queue
 
 output tableEndpoint string = storage.properties.primaryEndpoints.table
 
-output name string = storage.name
\ No newline at end of file
+output name string = storage.name
---FILE---
@@ -1,12 +1,14 @@
 ﻿@description('The location for the resource(s) to be deployed.')
 param location string = resourceGroup().location
 
+param storagesku string
+
 resource storage 'Microsoft.Storage/storageAccounts@2024-01-01' = {
   name: take('storage${uniqueString(resourceGroup().id)}', 24)
   kind: 'StorageV2'
   location: location
   sku: {
-    name: 'Standard_GRS'
+    name: storagesku
   }
   properties: {
     accessTier: 'Hot'
@@ -32,4 +34,4 @@ output queueEndpoint string = storage.properties.primaryEndpoints.queue
 
 output tableEndpoint string = storage.properties.primaryEndpoints.table
 
-output name string = storage.name
\ No newline at end of file
+output name string = storage.name
---FILE---
@@ -267,7 +267,7 @@ public async Task AddAzureCosmosDBEmulator()
 
         var cosmos = builder.AddAzureCosmosDB("cosmos").RunAsEmulator(e =>
         {
-            e.WithEndpoint("emulator", e => e.AllocatedEndpoint = new(e, "localost", 10001));
+            e.WithEndpoint("emulator", e => e.AllocatedEndpoint = new(e, "localhost", 10001));
         });
 
         Assert.True(cosmos.Resource.IsContainer());
---FILE---
@@ -1,25 +0,0 @@
-﻿@description('The location for the resource(s) to be deployed.')
-param location string = resourceGroup().location
-
-param applicationType string = 'web'
-
-param kind string = 'web'
-
-param logAnalyticsWorkspaceId string
-
-resource appInsights 'Microsoft.Insights/components@2020-02-02' = {
-  name: take('appInsights-${uniqueString(resourceGroup().id)}', 260)
-  kind: kind
-  location: location
-  properties: {
-    Application_Type: applicationType
-    WorkspaceResourceId: logAnalyticsWorkspaceId
-  }
-  tags: {
-    'aspire-resource-name': 'appInsights'
-  }
-}
-
-output appInsightsConnectionString string = appInsights.properties.ConnectionString
-
-output name string = appInsights.name
\ No newline at end of file
---FILE---
@@ -1,25 +0,0 @@
-﻿@description('The location for the resource(s) to be deployed.')
-param location string = resourceGroup().location
-
-param applicationType string = 'web'
-
-param kind string = 'web'
-
-param logAnalyticsWorkspaceId string
-
-resource appInsights 'Microsoft.Insights/components@2020-02-02' = {
-  name: take('appInsights-${uniqueString(resourceGroup().id)}', 260)
-  kind: kind
-  location: location
-  properties: {
-    Application_Type: applicationType
-    WorkspaceResourceId: logAnalyticsWorkspaceId
-  }
-  tags: {
-    'aspire-resource-name': 'appInsights'
-  }
-}
-
-output appInsightsConnectionString string = appInsights.properties.ConnectionString
-
-output name string = appInsights.name
\ No newline at end of file
---FILE---
@@ -1,36 +0,0 @@
-﻿@description('The location for the resource(s) to be deployed.')
-param location string = resourceGroup().location
-
-param applicationType string = 'web'
-
-param kind string = 'web'
-
-resource law_appInsights 'Microsoft.OperationalInsights/workspaces@2023-09-01' = {
-  name: take('lawappInsights-${uniqueString(resourceGroup().id)}', 63)
-  location: location
-  properties: {
-    sku: {
-      name: 'PerGB2018'
-    }
-  }
-  tags: {
-    'aspire-resource-name': 'law_appInsights'
-  }
-}
-
-resource appInsights 'Microsoft.Insights/components@2020-02-02' = {
-  name: take('appInsights-${uniqueString(resourceGroup().id)}', 260)
-  kind: kind
-  location: location
-  properties: {
-    Application_Type: applicationType
-    WorkspaceResourceId: law_appInsights.id
-  }
-  tags: {
-    'aspire-resource-name': 'appInsights'
-  }
-}
-
-output appInsightsConnectionString string = appInsights.properties.ConnectionString
-
-output name string = appInsights.name
\ No newline at end of file
---FILE---
@@ -1,55 +0,0 @@
-﻿@description('The location for the resource(s) to be deployed.')
-param location string = resourceGroup().location
-
-resource cosmos 'Microsoft.DocumentDB/databaseAccounts@2024-08-15' = {
-  name: take('cosmos-${uniqueString(resourceGroup().id)}', 44)
-  location: location
-  properties: {
-    locations: [
-      {
-        locationName: location
-        failoverPriority: 0
-      }
-    ]
-    consistencyPolicy: {
-      defaultConsistencyLevel: 'Session'
-    }
-    databaseAccountOfferType: 'Standard'
-    disableLocalAuth: true
-  }
-  kind: 'GlobalDocumentDB'
-  tags: {
-    'aspire-resource-name': 'cosmos'
-  }
-}
-
-resource mydatabase 'Microsoft.DocumentDB/databaseAccounts/sqlDatabases@2024-08-15' = {
-  name: 'mydatabase'
-  location: location
-  properties: {
-    resource: {
-      id: 'mydatabase'
-    }
-  }
-  parent: cosmos
-}
-
-resource mycontainer 'Microsoft.DocumentDB/databaseAccounts/sqlDatabases/containers@2024-08-15' = {
-  name: 'mycontainer'
-  location: location
-  properties: {
-    resource: {
-      id: 'mycontainer'
-      partitionKey: {
-        paths: [
-          'mypartitionkeypath'
-        ]
-      }
-    }
-  }
-  parent: mydatabase
-}
-
-output connectionString string = cosmos.properties.documentEndpoint
-
-output name string = cosmos.name
\ No newline at end of file
---FILE---
@@ -1,83 +0,0 @@
-﻿@description('The location for the resource(s) to be deployed.')
-param location string = resourceGroup().location
-
-param keyVaultName string
-
-resource cosmos 'Microsoft.DocumentDB/databaseAccounts@2024-08-15' = {
-  name: take('cosmos-${uniqueString(resourceGroup().id)}', 44)
-  location: location
-  properties: {
-    locations: [
-      {
-        locationName: location
-        failoverPriority: 0
-      }
-    ]
-    consistencyPolicy: {
-      defaultConsistencyLevel: 'Session'
-    }
-    databaseAccountOfferType: 'Standard'
-    disableLocalAuth: false
-  }
-  kind: 'GlobalDocumentDB'
-  tags: {
-    'aspire-resource-name': 'cosmos'
-  }
-}
-
-resource mydatabase 'Microsoft.DocumentDB/databaseAccounts/sqlDatabases@2024-08-15' = {
-  name: 'mydatabase'
-  location: location
-  properties: {
-    resource: {
-      id: 'mydatabase'
-    }
-  }
-  parent: cosmos
-}
-
-resource mycontainer 'Microsoft.DocumentDB/databaseAccounts/sqlDatabases/containers@2024-08-15' = {
-  name: 'mycontainer'
-  location: location
-  properties: {
-    resource: {
-      id: 'mycontainer'
-      partitionKey: {
-        paths: [
-          'mypartitionkeypath'
-        ]
-      }
-    }
-  }
-  parent: mydatabase
-}
-
-resource keyVault 'Microsoft.KeyVault/vaults@2023-07-01' existing = {
-  name: keyVaultName
-}
-
-resource connectionString 'Microsoft.KeyVault/vaults/secrets@2023-07-01' = {
-  name: 'connectionstrings--cosmos'
-  properties: {
-    value: 'AccountEndpoint=${cosmos.properties.documentEndpoint};AccountKey=${cosmos.listKeys().primaryMasterKey}'
-  }
-  parent: keyVault
-}
-
-resource mydatabase_connectionString 'Microsoft.KeyVault/vaults/secrets@2023-07-01' = {
-  name: 'connectionstrings--mydatabase'
-  properties: {
-    value: 'AccountEndpoint=${cosmos.properties.documentEndpoint};AccountKey=${cosmos.listKeys().primaryMasterKey};Database=mydatabase'
-  }
-  parent: keyVault
-}
-
-resource mycontainer_connectionString 'Microsoft.KeyVault/vaults/secrets@2023-07-01' = {
-  name: 'connectionstrings--mycontainer'
-  properties: {
-    value: 'AccountEndpoint=${cosmos.properties.documentEndpoint};AccountKey=${cosmos.listKeys().primaryMasterKey};Database=mydatabase;Container=mycontainer'
-  }
-  parent: keyVault
-}
-
-output name string = cosmos.name
\ No newline at end of file
---FILE---
@@ -1,83 +0,0 @@
-﻿@description('The location for the resource(s) to be deployed.')
-param location string = resourceGroup().location
-
-param keyVaultName string
-
-resource cosmos 'Microsoft.DocumentDB/databaseAccounts@2024-08-15' = {
-  name: take('cosmos-${uniqueString(resourceGroup().id)}', 44)
-  location: location
-  properties: {
-    locations: [
-      {
-        locationName: location
-        failoverPriority: 0
-      }
-    ]
-    consistencyPolicy: {
-      defaultConsistencyLevel: 'Session'
-    }
-    databaseAccountOfferType: 'Standard'
-    disableLocalAuth: false
-  }
-  kind: 'GlobalDocumentDB'
-  tags: {
-    'aspire-resource-name': 'cosmos'
-  }
-}
-
-resource mydatabase 'Microsoft.DocumentDB/databaseAccounts/sqlDatabases@2024-08-15' = {
-  name: 'mydatabase'
-  location: location
-  properties: {
-    resource: {
-      id: 'mydatabase'
-    }
-  }
-  parent: cosmos
-}
-
-resource mycontainer 'Microsoft.DocumentDB/databaseAccounts/sqlDatabases/containers@2024-08-15' = {
-  name: 'mycontainer'
-  location: location
-  properties: {
-    resource: {
-      id: 'mycontainer'
-      partitionKey: {
-        paths: [
-          'mypartitionkeypath'
-        ]
-      }
-    }
-  }
-  parent: mydatabase
-}
-
-resource keyVault 'Microsoft.KeyVault/vaults@2023-07-01' existing = {
-  name: keyVaultName
-}
-
-resource connectionString 'Microsoft.KeyVault/vaults/secrets@2023-07-01' = {
-  name: 'connectionstrings--cosmos'
-  properties: {
-    value: 'AccountEndpoint=${cosmos.properties.documentEndpoint};AccountKey=${cosmos.listKeys().primaryMasterKey}'
-  }
-  parent: keyVault
-}
-
-resource mydatabase_connectionString 'Microsoft.KeyVault/vaults/secrets@2023-07-01' = {
-  name: 'connectionstrings--mydatabase'
-  properties: {
-    value: 'AccountEndpoint=${cosmos.properties.documentEndpoint};AccountKey=${cosmos.listKeys().primaryMasterKey};Database=mydatabase'
-  }
-  parent: keyVault
-}
-
-resource mycontainer_connectionString 'Microsoft.KeyVault/vaults/secrets@2023-07-01' = {
-  name: 'connectionstrings--mycontainer'
-  properties: {
-    value: 'AccountEndpoint=${cosmos.properties.documentEndpoint};AccountKey=${cosmos.listKeys().primaryMasterKey};Database=mydatabase;Container=mycontainer'
-  }
-  parent: keyVault
-}
-
-output name string = cosmos.name
\ No newline at end of file
---FILE---
@@ -1,55 +0,0 @@
-@description('The location for the resource(s) to be deployed.')
-param location string = resourceGroup().location
-
-resource cosmos 'Microsoft.DocumentDB/databaseAccounts@2024-08-15' = {
-  name: take('cosmos-${uniqueString(resourceGroup().id)}', 44)
-  location: location
-  properties: {
-    locations: [
-      {
-        locationName: location
-        failoverPriority: 0
-      }
-    ]
-    consistencyPolicy: {
-      defaultConsistencyLevel: 'Session'
-    }
-    databaseAccountOfferType: 'Standard'
-    disableLocalAuth: true
-  }
-  kind: 'GlobalDocumentDB'
-  tags: {
-    'aspire-resource-name': 'cosmos'
-  }
-}
-
-resource mydatabase 'Microsoft.DocumentDB/databaseAccounts/sqlDatabases@2024-08-15' = {
-  name: 'mydatabase'
-  location: location
-  properties: {
-    resource: {
-      id: 'mydatabase'
-    }
-  }
-  parent: cosmos
-}
-
-resource mycontainer 'Microsoft.DocumentDB/databaseAccounts/sqlDatabases/containers@2024-08-15' = {
-  name: 'mycontainer'
-  location: location
-  properties: {
-    resource: {
-      id: 'mycontainer'
-      partitionKey: {
-        paths: [
-          'mypartitionkeypath'
-        ]
-      }
-    }
-  }
-  parent: mydatabase
-}
-
-output connectionString string = cosmos.properties.documentEndpoint
-
-output name string = cosmos.name
---FILE---
@@ -1,83 +0,0 @@
-﻿@description('The location for the resource(s) to be deployed.')
-param location string = resourceGroup().location
-
-param keyVaultName string
-
-resource cosmos 'Microsoft.DocumentDB/databaseAccounts@2024-08-15' = {
-  name: take('cosmos-${uniqueString(resourceGroup().id)}', 44)
-  location: location
-  properties: {
-    locations: [
-      {
-        locationName: location
-        failoverPriority: 0
-      }
-    ]
-    consistencyPolicy: {
-      defaultConsistencyLevel: 'Session'
-    }
-    databaseAccountOfferType: 'Standard'
-    disableLocalAuth: false
-  }
-  kind: 'GlobalDocumentDB'
-  tags: {
-    'aspire-resource-name': 'cosmos'
-  }
-}
-
-resource db 'Microsoft.DocumentDB/databaseAccounts/sqlDatabases@2024-08-15' = {
-  name: 'mydatabase'
-  location: location
-  properties: {
-    resource: {
-      id: 'mydatabase'
-    }
-  }
-  parent: cosmos
-}
-
-resource container 'Microsoft.DocumentDB/databaseAccounts/sqlDatabases/containers@2024-08-15' = {
-  name: 'mycontainer'
-  location: location
-  properties: {
-    resource: {
-      id: 'mycontainer'
-      partitionKey: {
-        paths: [
-          'mypartitionkeypath'
-        ]
-      }
-    }
-  }
-  parent: db
-}
-
-resource keyVault 'Microsoft.KeyVault/vaults@2023-07-01' existing = {
-  name: keyVaultName
-}
-
-resource connectionString 'Microsoft.KeyVault/vaults/secrets@2023-07-01' = {
-  name: 'connectionstrings--cosmos'
-  properties: {
-    value: 'AccountEndpoint=${cosmos.properties.documentEndpoint};AccountKey=${cosmos.listKeys().primaryMasterKey}'
-  }
-  parent: keyVault
-}
-
-resource db_connectionString 'Microsoft.KeyVault/vaults/secrets@2023-07-01' = {
-  name: 'connectionstrings--db'
-  properties: {
-    value: 'AccountEndpoint=${cosmos.properties.documentEndpoint};AccountKey=${cosmos.listKeys().primaryMasterKey};Database=mydatabase'
-  }
-  parent: keyVault
-}
-
-resource container_connectionString 'Microsoft.KeyVault/vaults/secrets@2023-07-01' = {
-  name: 'connectionstrings--container'
-  properties: {
-    value: 'AccountEndpoint=${cosmos.properties.documentEndpoint};AccountKey=${cosmos.listKeys().primaryMasterKey};Database=mydatabase;Container=mycontainer'
-  }
-  parent: keyVault
-}
-
-output name string = cosmos.name
\ No newline at end of file
---FILE---
@@ -1,83 +0,0 @@
-﻿@description('The location for the resource(s) to be deployed.')
-param location string = resourceGroup().location
-
-param keyVaultName string
-
-resource cosmos 'Microsoft.DocumentDB/databaseAccounts@2024-08-15' = {
-  name: take('cosmos-${uniqueString(resourceGroup().id)}', 44)
-  location: location
-  properties: {
-    locations: [
-      {
-        locationName: location
-        failoverPriority: 0
-      }
-    ]
-    consistencyPolicy: {
-      defaultConsistencyLevel: 'Session'
-    }
-    databaseAccountOfferType: 'Standard'
-    disableLocalAuth: false
-  }
-  kind: 'GlobalDocumentDB'
-  tags: {
-    'aspire-resource-name': 'cosmos'
-  }
-}
-
-resource db 'Microsoft.DocumentDB/databaseAccounts/sqlDatabases@2024-08-15' = {
-  name: 'mydatabase'
-  location: location
-  properties: {
-    resource: {
-      id: 'mydatabase'
-    }
-  }
-  parent: cosmos
-}
-
-resource container 'Microsoft.DocumentDB/databaseAccounts/sqlDatabases/containers@2024-08-15' = {
-  name: 'mycontainer'
-  location: location
-  properties: {
-    resource: {
-      id: 'mycontainer'
-      partitionKey: {
-        paths: [
-          'mypartitionkeypath'
-        ]
-      }
-    }
-  }
-  parent: db
-}
-
-resource keyVault 'Microsoft.KeyVault/vaults@2023-07-01' existing = {
-  name: keyVaultName
-}
-
-resource connectionString 'Microsoft.KeyVault/vaults/secrets@2023-07-01' = {
-  name: 'connectionstrings--cosmos'
-  properties: {
-    value: 'AccountEndpoint=${cosmos.properties.documentEndpoint};AccountKey=${cosmos.listKeys().primaryMasterKey}'
-  }
-  parent: keyVault
-}
-
-resource db_connectionString 'Microsoft.KeyVault/vaults/secrets@2023-07-01' = {
-  name: 'connectionstrings--db'
-  properties: {
-    value: 'AccountEndpoint=${cosmos.properties.documentEndpoint};AccountKey=${cosmos.listKeys().primaryMasterKey};Database=mydatabase'
-  }
-  parent: keyVault
-}
-
-resource container_connectionString 'Microsoft.KeyVault/vaults/secrets@2023-07-01' = {
-  name: 'connectionstrings--container'
-  properties: {
-    value: 'AccountEndpoint=${cosmos.properties.documentEndpoint};AccountKey=${cosmos.listKeys().primaryMasterKey};Database=mydatabase;Container=mycontainer'
-  }
-  parent: keyVault
-}
-
-output name string = cosmos.name
\ No newline at end of file
---FILE---
@@ -1,58 +0,0 @@
-﻿@description('The location for the resource(s) to be deployed.')
-param location string = resourceGroup().location
-
-resource openai 'Microsoft.CognitiveServices/accounts@2024-10-01' = {
-  name: take('openai-${uniqueString(resourceGroup().id)}', 64)
-  location: location
-  kind: 'OpenAI'
-  properties: {
-    customSubDomainName: toLower(take(concat('openai', uniqueString(resourceGroup().id)), 24))
-    publicNetworkAccess: 'Enabled'
-    disableLocalAuth: true
-  }
-  sku: {
-    name: 'S0'
-  }
-  tags: {
-    'aspire-resource-name': 'openai'
-  }
-}
-
-resource mymodel 'Microsoft.CognitiveServices/accounts/deployments@2024-10-01' = {
-  name: 'mymodel'
-  properties: {
-    model: {
-      format: 'OpenAI'
-      name: 'gpt-35-turbo'
-      version: '0613'
-    }
-  }
-  sku: {
-    name: 'Basic'
-    capacity: 4
-  }
-  parent: openai
-}
-
-resource embedding_model 'Microsoft.CognitiveServices/accounts/deployments@2024-10-01' = {
-  name: 'embedding-model'
-  properties: {
-    model: {
-      format: 'OpenAI'
-      name: 'text-embedding-ada-002'
-      version: '2'
-    }
-  }
-  sku: {
-    name: 'Basic'
-    capacity: 4
-  }
-  parent: openai
-  dependsOn: [
-    mymodel
-  ]
-}
-
-output connectionString string = 'Endpoint=${openai.properties.endpoint}'
-
-output name string = openai.name
\ No newline at end of file
---FILE---
@@ -1,58 +0,0 @@
-﻿@description('The location for the resource(s) to be deployed.')
-param location string = resourceGroup().location
-
-resource openai 'Microsoft.CognitiveServices/accounts@2024-10-01' = {
-  name: take('openai-${uniqueString(resourceGroup().id)}', 64)
-  location: location
-  kind: 'OpenAI'
-  properties: {
-    customSubDomainName: toLower(take(concat('openai', uniqueString(resourceGroup().id)), 24))
-    publicNetworkAccess: 'Enabled'
-    disableLocalAuth: true
-  }
-  sku: {
-    name: 'S0'
-  }
-  tags: {
-    'aspire-resource-name': 'openai'
-  }
-}
-
-resource mymodel 'Microsoft.CognitiveServices/accounts/deployments@2024-10-01' = {
-  name: 'mymodel'
-  properties: {
-    model: {
-      format: 'OpenAI'
-      name: 'gpt-35-turbo'
-      version: '0613'
-    }
-  }
-  sku: {
-    name: 'Basic'
-    capacity: 4
-  }
-  parent: openai
-}
-
-resource embedding_model 'Microsoft.CognitiveServices/accounts/deployments@2024-10-01' = {
-  name: 'embedding-model'
-  properties: {
-    model: {
-      format: 'OpenAI'
-      name: 'text-embedding-ada-002'
-      version: '2'
-    }
-  }
-  sku: {
-    name: 'Basic'
-    capacity: 4
-  }
-  parent: openai
-  dependsOn: [
-    mymodel
-  ]
-}
-
-output connectionString string = 'Endpoint=${openai.properties.endpoint}'
-
-output name string = openai.name
\ No newline at end of file
---FILE---
@@ -1,58 +0,0 @@
-﻿@description('The location for the resource(s) to be deployed.')
-param location string = resourceGroup().location
-
-resource openai 'Microsoft.CognitiveServices/accounts@2024-10-01' = {
-  name: take('openai-${uniqueString(resourceGroup().id)}', 64)
-  location: location
-  kind: 'OpenAI'
-  properties: {
-    customSubDomainName: toLower(take(concat('openai', uniqueString(resourceGroup().id)), 24))
-    publicNetworkAccess: 'Enabled'
-    disableLocalAuth: false
-  }
-  sku: {
-    name: 'S0'
-  }
-  tags: {
-    'aspire-resource-name': 'openai'
-  }
-}
-
-resource mymodel 'Microsoft.CognitiveServices/accounts/deployments@2024-10-01' = {
-  name: 'mymodel'
-  properties: {
-    model: {
-      format: 'OpenAI'
-      name: 'gpt-35-turbo'
-      version: '0613'
-    }
-  }
-  sku: {
-    name: 'Basic'
-    capacity: 4
-  }
-  parent: openai
-}
-
-resource embedding_model 'Microsoft.CognitiveServices/accounts/deployments@2024-10-01' = {
-  name: 'embedding-model'
-  properties: {
-    model: {
-      format: 'OpenAI'
-      name: 'text-embedding-ada-002'
-      version: '2'
-    }
-  }
-  sku: {
-    name: 'Basic'
-    capacity: 4
-  }
-  parent: openai
-  dependsOn: [
-    mymodel
-  ]
-}
-
-output connectionString string = 'Endpoint=${openai.properties.endpoint}'
-
-output name string = openai.name
\ No newline at end of file
---FILE---
@@ -1,58 +0,0 @@
-﻿@description('The location for the resource(s) to be deployed.')
-param location string = resourceGroup().location
-
-resource openai 'Microsoft.CognitiveServices/accounts@2024-10-01' = {
-  name: take('openai-${uniqueString(resourceGroup().id)}', 64)
-  location: location
-  kind: 'OpenAI'
-  properties: {
-    customSubDomainName: toLower(take(concat('openai', uniqueString(resourceGroup().id)), 24))
-    publicNetworkAccess: 'Enabled'
-    disableLocalAuth: false
-  }
-  sku: {
-    name: 'S0'
-  }
-  tags: {
-    'aspire-resource-name': 'openai'
-  }
-}
-
-resource mymodel 'Microsoft.CognitiveServices/accounts/deployments@2024-10-01' = {
-  name: 'mymodel'
-  properties: {
-    model: {
-      format: 'OpenAI'
-      name: 'gpt-35-turbo'
-      version: '0613'
-    }
-  }
-  sku: {
-    name: 'Basic'
-    capacity: 4
-  }
-  parent: openai
-}
-
-resource embedding_model 'Microsoft.CognitiveServices/accounts/deployments@2024-10-01' = {
-  name: 'embedding-model'
-  properties: {
-    model: {
-      format: 'OpenAI'
-      name: 'text-embedding-ada-002'
-      version: '2'
-    }
-  }
-  sku: {
-    name: 'Basic'
-    capacity: 4
-  }
-  parent: openai
-  dependsOn: [
-    mymodel
-  ]
-}
-
-output connectionString string = 'Endpoint=${openai.properties.endpoint}'
-
-output name string = openai.name
\ No newline at end of file
---FILE---
@@ -1,25 +0,0 @@
-﻿@description('The location for the resource(s) to be deployed.')
-param location string = resourceGroup().location
-
-param searchSku string
-
-resource search 'Microsoft.Search/searchServices@2023-11-01' = {
-  name: take('search-${uniqueString(resourceGroup().id)}', 60)
-  location: location
-  properties: {
-    hostingMode: 'default'
-    disableLocalAuth: true
-    partitionCount: 1
-    replicaCount: 1
-  }
-  sku: {
-    name: searchSku
-  }
-  tags: {
-    'aspire-resource-name': 'search'
-  }
-}
-
-output connectionString string = 'Endpoint=https://${search.name}.search.windows.net'
-
-output name string = search.name
\ No newline at end of file
---FILE---
@@ -1,47 +0,0 @@
-﻿@description('The location for the resource(s) to be deployed.')
-param location string = resourceGroup().location
-
-param sku string = 'Standard'
-
-resource sb 'Microsoft.ServiceBus/namespaces@2024-01-01' = {
-  name: take('sb-${uniqueString(resourceGroup().id)}', 50)
-  location: location
-  properties: {
-    disableLocalAuth: true
-  }
-  sku: {
-    name: sku
-  }
-  tags: {
-    'aspire-resource-name': 'sb'
-  }
-}
-
-resource queue1 'Microsoft.ServiceBus/namespaces/queues@2024-01-01' = {
-  name: 'queue1'
-  parent: sb
-}
-
-resource queue2 'Microsoft.ServiceBus/namespaces/queues@2024-01-01' = {
-  name: 'queue2'
-  parent: sb
-}
-
-resource t1 'Microsoft.ServiceBus/namespaces/topics@2024-01-01' = {
-  name: 't1'
-  parent: sb
-}
-
-resource s3 'Microsoft.ServiceBus/namespaces/topics/subscriptions@2024-01-01' = {
-  name: 's3'
-  parent: t1
-}
-
-resource t2 'Microsoft.ServiceBus/namespaces/topics@2024-01-01' = {
-  name: 't2'
-  parent: sb
-}
-
-output serviceBusEndpoint string = sb.properties.serviceBusEndpoint
-
-output name string = sb.name
\ No newline at end of file
---FILE---
@@ -1,47 +0,0 @@
-﻿@description('The location for the resource(s) to be deployed.')
-param location string = resourceGroup().location
-
-param sku string = 'Standard'
-
-resource sb 'Microsoft.ServiceBus/namespaces@2024-01-01' = {
-  name: take('sb-${uniqueString(resourceGroup().id)}', 50)
-  location: location
-  properties: {
-    disableLocalAuth: true
-  }
-  sku: {
-    name: sku
-  }
-  tags: {
-    'aspire-resource-name': 'sb'
-  }
-}
-
-resource queue1 'Microsoft.ServiceBus/namespaces/queues@2024-01-01' = {
-  name: 'queue1'
-  parent: sb
-}
-
-resource queue2 'Microsoft.ServiceBus/namespaces/queues@2024-01-01' = {
-  name: 'queue2'
-  parent: sb
-}
-
-resource t1 'Microsoft.ServiceBus/namespaces/topics@2024-01-01' = {
-  name: 't1'
-  parent: sb
-}
-
-resource s3 'Microsoft.ServiceBus/namespaces/topics/subscriptions@2024-01-01' = {
-  name: 's3'
-  parent: t1
-}
-
-resource t2 'Microsoft.ServiceBus/namespaces/topics@2024-01-01' = {
-  name: 't2'
-  parent: sb
-}
-
-output serviceBusEndpoint string = sb.properties.serviceBusEndpoint
-
-output name string = sb.name
\ No newline at end of file
---FILE---
@@ -1,37 +0,0 @@
-﻿@description('The location for the resource(s) to be deployed.')
-param location string = resourceGroup().location
-
-param storagesku string
-
-resource storage 'Microsoft.Storage/storageAccounts@2024-01-01' = {
-  name: take('storage${uniqueString(resourceGroup().id)}', 24)
-  kind: 'StorageV2'
-  location: location
-  sku: {
-    name: storagesku
-  }
-  properties: {
-    accessTier: 'Hot'
-    allowSharedKeyAccess: false
-    minimumTlsVersion: 'TLS1_2'
-    networkAcls: {
-      defaultAction: 'Allow'
-    }
-  }
-  tags: {
-    'aspire-resource-name': 'storage'
-  }
-}
-
-resource blobs 'Microsoft.Storage/storageAccounts/blobServices@2024-01-01' = {
-  name: 'default'
-  parent: storage
-}
-
-output blobEndpoint string = storage.properties.primaryEndpoints.blob
-
-output queueEndpoint string = storage.properties.primaryEndpoints.queue
-
-output tableEndpoint string = storage.properties.primaryEndpoints.table
-
-output name string = storage.name
\ No newline at end of file
---FILE---
@@ -1,37 +0,0 @@
-﻿@description('The location for the resource(s) to be deployed.')
-param location string = resourceGroup().location
-
-param storagesku string
-
-resource storage 'Microsoft.Storage/storageAccounts@2024-01-01' = {
-  name: take('storage${uniqueString(resourceGroup().id)}', 24)
-  kind: 'StorageV2'
-  location: location
-  sku: {
-    name: storagesku
-  }
-  properties: {
-    accessTier: 'Hot'
-    allowSharedKeyAccess: true
-    minimumTlsVersion: 'TLS1_2'
-    networkAcls: {
-      defaultAction: 'Allow'
-    }
-  }
-  tags: {
-    'aspire-resource-name': 'storage'
-  }
-}
-
-resource blobs 'Microsoft.Storage/storageAccounts/blobServices@2024-01-01' = {
-  name: 'default'
-  parent: storage
-}
-
-output blobEndpoint string = storage.properties.primaryEndpoints.blob
-
-output queueEndpoint string = storage.properties.primaryEndpoints.queue
-
-output tableEndpoint string = storage.properties.primaryEndpoints.table
-
-output name string = storage.name
\ No newline at end of file
---FILE---
@@ -1,37 +0,0 @@
-﻿@description('The location for the resource(s) to be deployed.')
-param location string = resourceGroup().location
-
-param storagesku string
-
-resource storage 'Microsoft.Storage/storageAccounts@2024-01-01' = {
-  name: take('storage${uniqueString(resourceGroup().id)}', 24)
-  kind: 'StorageV2'
-  location: location
-  sku: {
-    name: storagesku
-  }
-  properties: {
-    accessTier: 'Hot'
-    allowSharedKeyAccess: false
-    minimumTlsVersion: 'TLS1_2'
-    networkAcls: {
-      defaultAction: 'Allow'
-    }
-  }
-  tags: {
-    'aspire-resource-name': 'storage'
-  }
-}
-
-resource blobs 'Microsoft.Storage/storageAccounts/blobServices@2024-01-01' = {
-  name: 'default'
-  parent: storage
-}
-
-output blobEndpoint string = storage.properties.primaryEndpoints.blob
-
-output queueEndpoint string = storage.properties.primaryEndpoints.queue
-
-output tableEndpoint string = storage.properties.primaryEndpoints.table
-
-output name string = storage.name
\ No newline at end of file
---FILE---
@@ -1,37 +0,0 @@
-﻿@description('The location for the resource(s) to be deployed.')
-param location string = resourceGroup().location
-
-param storagesku string
-
-resource storage 'Microsoft.Storage/storageAccounts@2024-01-01' = {
-  name: take('storage${uniqueString(resourceGroup().id)}', 24)
-  kind: 'StorageV2'
-  location: location
-  sku: {
-    name: storagesku
-  }
-  properties: {
-    accessTier: 'Hot'
-    allowSharedKeyAccess: true
-    minimumTlsVersion: 'TLS1_2'
-    networkAcls: {
-      defaultAction: 'Allow'
-    }
-  }
-  tags: {
-    'aspire-resource-name': 'storage'
-  }
-}
-
-resource blobs 'Microsoft.Storage/storageAccounts/blobServices@2024-01-01' = {
-  name: 'default'
-  parent: storage
-}
-
-output blobEndpoint string = storage.properties.primaryEndpoints.blob
-
-output queueEndpoint string = storage.properties.primaryEndpoints.queue
-
-output tableEndpoint string = storage.properties.primaryEndpoints.table
-
-output name string = storage.name
\ No newline at end of file
---FILE---
@@ -1,22 +0,0 @@
-﻿@description('The location for the resource(s) to be deployed.')
-param location string = resourceGroup().location
-
-param sku string = 'Free_F1'
-
-param capacity int = 1
-
-resource wps1 'Microsoft.SignalRService/webPubSub@2024-03-01' = {
-  name: take('wps1-${uniqueString(resourceGroup().id)}', 63)
-  location: location
-  sku: {
-    name: sku
-    capacity: capacity
-  }
-  tags: {
-    'aspire-resource-name': 'wps1'
-  }
-}
-
-output endpoint string = 'https://${wps1.properties.hostName}'
-
-output name string = wps1.name
\ No newline at end of file
---FILE---
@@ -1,22 +0,0 @@
-﻿@description('The location for the resource(s) to be deployed.')
-param location string = resourceGroup().location
-
-param sku string = 'Free_F1'
-
-param capacity int = 1
-
-resource wps1 'Microsoft.SignalRService/webPubSub@2024-03-01' = {
-  name: take('wps1-${uniqueString(resourceGroup().id)}', 63)
-  location: location
-  sku: {
-    name: sku
-    capacity: capacity
-  }
-  tags: {
-    'aspire-resource-name': 'wps1'
-  }
-}
-
-output endpoint string = 'https://${wps1.properties.hostName}'
-
-output name string = wps1.name
\ No newline at end of file
---FILE---
@@ -1,19 +0,0 @@
-﻿@description('The location for the resource(s) to be deployed.')
-param location string = resourceGroup().location
-
-resource logAnalyticsWorkspace 'Microsoft.OperationalInsights/workspaces@2023-09-01' = {
-  name: take('logAnalyticsWorkspace-${uniqueString(resourceGroup().id)}', 63)
-  location: location
-  properties: {
-    sku: {
-      name: 'PerGB2018'
-    }
-  }
-  tags: {
-    'aspire-resource-name': 'logAnalyticsWorkspace'
-  }
-}
-
-output logAnalyticsWorkspaceId string = logAnalyticsWorkspace.id
-
-output name string = logAnalyticsWorkspace.name
\ No newline at end of file
---FILE---
@@ -1,63 +0,0 @@
-﻿@description('The location for the resource(s) to be deployed.')
-param location string = resourceGroup().location
-
-param administratorLogin string
-
-@secure()
-param administratorLoginPassword string
-
-param keyVaultName string
-
-resource keyVault 'Microsoft.KeyVault/vaults@2023-07-01' existing = {
-  name: keyVaultName
-}
-
-resource postgres 'Microsoft.DBforPostgreSQL/flexibleServers@2024-08-01' = {
-  name: take('postgres-${uniqueString(resourceGroup().id)}', 63)
-  location: location
-  properties: {
-    administratorLogin: administratorLogin
-    administratorLoginPassword: administratorLoginPassword
-    availabilityZone: '1'
-    backup: {
-      backupRetentionDays: 7
-      geoRedundantBackup: 'Disabled'
-    }
-    highAvailability: {
-      mode: 'Disabled'
-    }
-    storage: {
-      storageSizeGB: 32
-    }
-    version: '16'
-  }
-  sku: {
-    name: 'Standard_B1ms'
-    tier: 'Burstable'
-  }
-  tags: {
-    'aspire-resource-name': 'postgres'
-  }
-}
-
-resource postgreSqlFirewallRule_AllowAllAzureIps 'Microsoft.DBforPostgreSQL/flexibleServers/firewallRules@2024-08-01' = {
-  name: 'AllowAllAzureIps'
-  properties: {
-    endIpAddress: '0.0.0.0'
-    startIpAddress: '0.0.0.0'
-  }
-  parent: postgres
-}
-
-resource db 'Microsoft.DBforPostgreSQL/flexibleServers/databases@2024-08-01' = {
-  name: 'dbName'
-  parent: postgres
-}
-
-resource connectionString 'Microsoft.KeyVault/vaults/secrets@2023-07-01' = {
-  name: 'connectionString'
-  properties: {
-    value: 'Host=${postgres.properties.fullyQualifiedDomainName};Username=${administratorLogin};Password=${administratorLoginPassword}'
-  }
-  parent: keyVault
-}
\ No newline at end of file
---FILE---
@@ -1,72 +0,0 @@
-﻿@description('The location for the resource(s) to be deployed.')
-param location string = resourceGroup().location
-
-param administratorLogin string
-
-@secure()
-param administratorLoginPassword string
-
-param keyVaultName string
-
-resource keyVault 'Microsoft.KeyVault/vaults@2023-07-01' existing = {
-  name: keyVaultName
-}
-
-resource postgres 'Microsoft.DBforPostgreSQL/flexibleServers@2024-08-01' = {
-  name: take('postgres-${uniqueString(resourceGroup().id)}', 63)
-  location: location
-  properties: {
-    administratorLogin: administratorLogin
-    administratorLoginPassword: administratorLoginPassword
-    availabilityZone: '1'
-    backup: {
-      backupRetentionDays: 7
-      geoRedundantBackup: 'Disabled'
-    }
-    highAvailability: {
-      mode: 'Disabled'
-    }
-    storage: {
-      storageSizeGB: 32
-    }
-    version: '16'
-  }
-  sku: {
-    name: 'Standard_B1ms'
-    tier: 'Burstable'
-  }
-  tags: {
-    'aspire-resource-name': 'postgres'
-  }
-}
-
-resource postgreSqlFirewallRule_AllowAllAzureIps 'Microsoft.DBforPostgreSQL/flexibleServers/firewallRules@2024-08-01' = {
-  name: 'AllowAllAzureIps'
-  properties: {
-    endIpAddress: '0.0.0.0'
-    startIpAddress: '0.0.0.0'
-  }
-  parent: postgres
-}
-
-resource postgreSqlFirewallRule_AllowAllIps 'Microsoft.DBforPostgreSQL/flexibleServers/firewallRules@2024-08-01' = {
-  name: 'AllowAllIps'
-  properties: {
-    endIpAddress: '255.255.255.255'
-    startIpAddress: '0.0.0.0'
-  }
-  parent: postgres
-}
-
-resource db 'Microsoft.DBforPostgreSQL/flexibleServers/databases@2024-08-01' = {
-  name: 'dbName'
-  parent: postgres
-}
-
-resource connectionString 'Microsoft.KeyVault/vaults/secrets@2023-07-01' = {
-  name: 'connectionString'
-  properties: {
-    value: 'Host=${postgres.properties.fullyQualifiedDomainName};Username=${administratorLogin};Password=${administratorLoginPassword}'
-  }
-  parent: keyVault
-}
\ No newline at end of file
---FILE---
@@ -1,48 +0,0 @@
-@description('The location for the resource(s) to be deployed.')
-param location string = resourceGroup().location
-
-resource sqlServerAdminManagedIdentity 'Microsoft.ManagedIdentity/userAssignedIdentities@2023-01-31' = {
-  name: take('sql-admin-${uniqueString(resourceGroup().id)}', 63)
-  location: location
-}
-
-resource sql 'Microsoft.Sql/servers@2021-11-01' = {
-  name: take('sql-${uniqueString(resourceGroup().id)}', 63)
-  location: location
-  properties: {
-    administrators: {
-      administratorType: 'ActiveDirectory'
-      login: sqlServerAdminManagedIdentity.name
-      sid: sqlServerAdminManagedIdentity.properties.principalId
-      tenantId: subscription().tenantId
-      azureADOnlyAuthentication: true
-    }
-    minimalTlsVersion: '1.2'
-    publicNetworkAccess: 'Enabled'
-    version: '12.0'
-  }
-  tags: {
-    'aspire-resource-name': 'sql'
-  }
-}
-
-resource sqlFirewallRule_AllowAllAzureIps 'Microsoft.Sql/servers/firewallRules@2021-11-01' = {
-  name: 'AllowAllAzureIps'
-  properties: {
-    endIpAddress: '0.0.0.0'
-    startIpAddress: '0.0.0.0'
-  }
-  parent: sql
-}
-
-resource db 'Microsoft.Sql/servers/databases@2023-08-01' = {
-  name: 'dbName'
-  location: location
-  parent: sql
-}
-
-output sqlServerFqdn string = sql.properties.fullyQualifiedDomainName
-
-output name string = sql.name
-
-output sqlServerAdminName string = sqlServerAdminManagedIdentity.name
\ No newline at end of file
---FILE---
@@ -1,57 +0,0 @@
-@description('The location for the resource(s) to be deployed.')
-param location string = resourceGroup().location
-
-resource sqlServerAdminManagedIdentity 'Microsoft.ManagedIdentity/userAssignedIdentities@2023-01-31' = {
-  name: take('sql-admin-${uniqueString(resourceGroup().id)}', 63)
-  location: location
-}
-
-resource sql 'Microsoft.Sql/servers@2021-11-01' = {
-  name: take('sql-${uniqueString(resourceGroup().id)}', 63)
-  location: location
-  properties: {
-    administrators: {
-      administratorType: 'ActiveDirectory'
-      login: sqlServerAdminManagedIdentity.name
-      sid: sqlServerAdminManagedIdentity.properties.principalId
-      tenantId: subscription().tenantId
-      azureADOnlyAuthentication: true
-    }
-    minimalTlsVersion: '1.2'
-    publicNetworkAccess: 'Enabled'
-    version: '12.0'
-  }
-  tags: {
-    'aspire-resource-name': 'sql'
-  }
-}
-
-resource sqlFirewallRule_AllowAllAzureIps 'Microsoft.Sql/servers/firewallRules@2021-11-01' = {
-  name: 'AllowAllAzureIps'
-  properties: {
-    endIpAddress: '0.0.0.0'
-    startIpAddress: '0.0.0.0'
-  }
-  parent: sql
-}
-
-resource sqlFirewallRule_AllowAllIps 'Microsoft.Sql/servers/firewallRules@2021-11-01' = {
-  name: 'AllowAllIps'
-  properties: {
-    endIpAddress: '255.255.255.255'
-    startIpAddress: '0.0.0.0'
-  }
-  parent: sql
-}
-
-resource db 'Microsoft.Sql/servers/databases@2023-08-01' = {
-  name: 'dbName'
-  location: location
-  parent: sql
-}
-
-output sqlServerFqdn string = sql.properties.fullyQualifiedDomainName
-
-output name string = sql.name
-
-output sqlServerAdminName string = sqlServerAdminManagedIdentity.name
---FILE---
@@ -1,33 +0,0 @@
-﻿@description('The location for the resource(s) to be deployed.')
-param location string = resourceGroup().location
-
-param keyVaultName string
-
-resource keyVault 'Microsoft.KeyVault/vaults@2023-07-01' existing = {
-  name: keyVaultName
-}
-
-resource cache 'Microsoft.Cache/redis@2024-03-01' = {
-  name: take('cache-${uniqueString(resourceGroup().id)}', 63)
-  location: location
-  properties: {
-    sku: {
-      name: 'Basic'
-      family: 'C'
-      capacity: 1
-    }
-    enableNonSslPort: false
-    minimumTlsVersion: '1.2'
-  }
-  tags: {
-    'aspire-resource-name': 'cache'
-  }
-}
-
-resource connectionString 'Microsoft.KeyVault/vaults/secrets@2023-07-01' = {
-  name: 'connectionString'
-  properties: {
-    value: '${cache.properties.hostName},ssl=true,password=${cache.listKeys().primaryKey}'
-  }
-  parent: keyVault
-}
\ No newline at end of file

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The PR description provides a comprehensive checklist of all test files created and specific tests moved, which matches the code changes showing new test classes and test migrations from AzureBicepResourceTests.cs.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The detailed checklist accurately describes the test file reorganization by resource type, and the code changes implement exactly what's described with new test files and moved test methods.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR description precisely documents the test splitting refactoring that is implemented in the code changes.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
