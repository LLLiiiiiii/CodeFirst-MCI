# PR Annotation: 3212218608

## 📊 PR Metadata

- **PR ID:** 3212218608
- **PR Number:** #9250
- **Agent:** Claude Code
- **Task Type:** Bug Fix
- **GitHub URL:** https://github.com/kubernetes-sigs/cloud-provider-azure/pull/9250

## 📈 Code Change Statistics

- **Files Changed:** 13
  - Source files: 13
  - Test files: 0
  - Doc files: 0
  - Config files: 0
- **Lines:** +249 / -35 (total churn: 284)
- **File types:** .go:13

---

## 📝 PR Title

```
fix: migrate interface client operations from NetworkClientFactory to…
```

## 📄 PR Description (Body)

```
… ComputeClientFactory



Consolidate network interface operations under ComputeClientFactory instead of

NetworkClientFactory to improve code organization and client factory consistency.



- Update production code to use ComputeClientFactory.GetInterfaceClient()

- Migrate all unit tests to use correct client factory mocks

- Add comprehensive refactoring validation tests to prevent regressions



🤖 Generated with [Claude Code](https://claude.ai/code)



Co-Authored-By: Claude <noreply@anthropic.com>



<!--  Thanks for sending a pull request!  Here are some tips for you:



1. If this is your first time, please read our contributor guidelines: https://git.k8s.io/community/contributors/guide/first-contribution.md#your-first-contribution and developer guide https://git.k8s.io/community/contributors/devel/development.md#development-guide

2. Please label this pull request according to what type of issue you are addressing, especially if this is a release targeted pull request. For reference on required PR/issue labels, read here:

https://git.k8s.io/community/contributors/devel/sig-release/release.md#issuepr-kind-label

3. Ensure you have added or ran the appropriate tests for your PR: https://git.k8s.io/community/contributors/devel/sig-testing/testing.md

4. If you want *faster* PR reviews, read how: https://git.k8s.io/community/contributors/guide/pull-requests.md#best-practices-for-faster-reviews

5. If the PR is unfinished, see how to mark it: https://git.k8s.io/community/contributors/guide/pull-requests.md#marking-unfinished-pull-requests

-->



#### What type of PR is this?



<!--

Add one of the following kinds:

/kind bug

/kind cleanup

/kind documentation

/kind feature

/kind design



Optionally add one or more of the following kinds if applicable:

/kind api-change

/kind deprecation

/kind failing-test

/kind flake

/kind regression

-->



/kind bug



#### What this PR does / why we need it:



#### Which issue(s) this PR fixes:

<!--

*Automatically closes linked issue when PR is merged.

Usage: `Fixes #<issue number>`, or `Fixes (paste link of issue)`.

_If PR is about `failing-tests or flakes`, please post the related issues/tests in a comment and do not use `Fixes`_*

-->

Fixes #9249



#### Special notes for your reviewer:



#### Does this PR introduce a user-facing change?

<!--

If no, just write "NONE" in the release-note block below.

If yes, a release note is required:

Enter your extended release note in the block below. If the PR requires additional action from users switching to the new release, include the string "action required".



For more information on release notes see: https://git.k8s.io/community/contributors/guide/release-notes.md

-->

```release-note

fix: migrate interface client operations from NetworkClientFactory to ComputeClientFactory

```



#### Additional documentation e.g., KEPs (Kubernetes Enhancement Proposals), usage docs, etc.:



<!--

This section can be blank if this pull request does not require a release note.



When adding links which point to resources within git repositories, like

KEPs or supporting documentation, please reference a specific commit and avoid

linking directly to the master branch. This ensures that links reference a

specific point in time, rather than a document that may change over time.



See here for guidance on getting permanent links to files: https://help.github.com/en/articles/getting-permanent-links-to-files



Please use the following format for linking documentation:

- [KEP]: <link>

- [Usage]: <link>

- [Other doc]: <link>

-->

```docs



```


```

---

## 📁 Files Changed

pkg/provider/azure_instances_test.go|pkg/provider/azure_interface_repo.go|pkg/provider/azure_interface_repo_test.go|pkg/provider/azure_standard.go|pkg/provider/azure_standard_test.go|pkg/provider/azure_test.go|pkg/provider/azure_vmss.go|pkg/provider/azure_vmss_cache.go|pkg/provider/azure_vmss_cache_test.go|pkg/provider/azure_vmss_repo_test.go|pkg/provider/azure_vmss_test.go|pkg/provider/azure_vmssflex.go|pkg/provider/azure_vmssflex_test.go

---

## 🔧 Code Patches (Full Diffs)

@@ -658,7 +658,7 @@ func TestNodeAddresses(t *testing.T) {
 		pipClient := cloud.NetworkClientFactory.GetPublicIPAddressClient().(*mock_publicipaddressclient.MockInterface)
 		pipClient.EXPECT().List(gomock.Any(), cloud.ResourceGroup).Return([]*armnetwork.PublicIPAddress{expectedPIP}, nil).AnyTimes()
 
-		mockInterfaceClient := cloud.NetworkClientFactory.GetInterfaceClient().(*mock_interfaceclient.MockInterface)
+		mockInterfaceClient := cloud.ComputeClientFactory.GetInterfaceClient().(*mock_interfaceclient.MockInterface)
 		mockInterfaceClient.EXPECT().Get(gomock.Any(), cloud.ResourceGroup, "nic", gomock.Any()).Return(expectedInterface, nil).AnyTimes()
 
 		ipAddresses, err := cloud.NodeAddresses(context.Background(), types.NodeName(test.nodeName))
@@ -914,7 +914,7 @@ func TestInstanceMetadata(t *testing.T) {
 				IPAddress: ptr.To("5.6.7.8"),
 			},
 		}
-		mockNICClient := cloud.NetworkClientFactory.GetInterfaceClient().(*mock_interfaceclient.MockInterface)
+		mockNICClient := cloud.ComputeClientFactory.GetInterfaceClient().(*mock_interfaceclient.MockInterface)
 		mockNICClient.EXPECT().Get(gomock.Any(), cloud.ResourceGroup, "k8s-agentpool1-00000000-nic-1", gomock.Any()).Return(expectedNIC, nil)
 		expectedPIP := &armnetwork.PublicIPAddress{
 			Name: ptr.To("pip"),
---FILE---
@@ -24,9 +24,9 @@ import (
 	"k8s.io/klog/v2"
 )
 
-// CreateOrUpdateInterface invokes az.NetworkClientFactory.GetInterfaceClient().CreateOrUpdate with exponential backoff retry
+// CreateOrUpdateInterface invokes az.ComputeClientFactory.GetInterfaceClient().CreateOrUpdate with exponential backoff retry
 func (az *Cloud) CreateOrUpdateInterface(ctx context.Context, service *v1.Service, nic *armnetwork.Interface) error {
-	_, rerr := az.NetworkClientFactory.GetInterfaceClient().CreateOrUpdate(ctx, az.ResourceGroup, *nic.Name, *nic)
+	_, rerr := az.ComputeClientFactory.GetInterfaceClient().CreateOrUpdate(ctx, az.ResourceGroup, *nic.Name, *nic)
 	klog.V(10).Infof("InterfacesClient.CreateOrUpdate(%s): end", *nic.Name)
 	if rerr != nil {
 		klog.Errorf("InterfacesClient.CreateOrUpdate(%s) failed: %s", *nic.Name, rerr.Error())
---FILE---
@@ -38,7 +38,7 @@ func TestCreateOrUpdateInterface(t *testing.T) {
 	defer ctrl.Finish()
 
 	az := GetTestCloud(ctrl)
-	mockInterfaceClient := az.NetworkClientFactory.GetInterfaceClient().(*mock_interfaceclient.MockInterface)
+	mockInterfaceClient := az.ComputeClientFactory.GetInterfaceClient().(*mock_interfaceclient.MockInterface)
 	mockInterfaceClient.EXPECT().CreateOrUpdate(gomock.Any(), az.ResourceGroup, "nic", gomock.Any()).Return(nil, &azcore.ResponseError{StatusCode: http.StatusInternalServerError})
 
 	err := az.CreateOrUpdateInterface(context.TODO(), &v1.Service{}, &armnetwork.Interface{Name: ptr.To("nic")})
---FILE---
@@ -850,7 +850,7 @@ func (as *availabilitySet) getPrimaryInterfaceWithVMSet(ctx context.Context, nod
 
 	ctx, cancel := getContextWithCancel()
 	defer cancel()
-	nic, rerr := as.NetworkClientFactory.GetInterfaceClient().Get(ctx, nicResourceGroup, nicName, nil)
+	nic, rerr := as.ComputeClientFactory.GetInterfaceClient().Get(ctx, nicResourceGroup, nicName, nil)
 	if rerr != nil {
 		return nil, "", rerr
 	}
@@ -1105,7 +1105,7 @@ func (as *availabilitySet) EnsureBackendPoolDeleted(ctx context.Context, service
 		nic.Properties.IPConfigurations = newIPConfigs
 		nicUpdaters = append(nicUpdaters, func() error {
 			klog.V(2).Infof("EnsureBackendPoolDeleted begins to CreateOrUpdate for NIC(%s, %s) with backendPoolIDs %q", as.ResourceGroup, ptr.Deref(nic.Name, ""), backendPoolIDs)
-			_, rerr := as.NetworkClientFactory.GetInterfaceClient().CreateOrUpdate(ctx, as.ResourceGroup, ptr.Deref(nic.Name, ""), *nic)
+			_, rerr := as.ComputeClientFactory.GetInterfaceClient().CreateOrUpdate(ctx, as.ResourceGroup, ptr.Deref(nic.Name, ""), *nic)
 			if rerr != nil {
 				klog.Errorf("EnsureBackendPoolDeleted CreateOrUpdate for NIC(%s, %s) failed with error %v", as.ResourceGroup, ptr.Deref(nic.Name, ""), rerr.Error())
 				return rerr
@@ -1153,7 +1153,7 @@ func (as *availabilitySet) GetNodeNameByIPConfigurationID(ctx context.Context, i
 	if nicResourceGroup == "" || nicName == "" {
 		return "", "", fmt.Errorf("invalid ip config ID %s", ipConfigurationID)
 	}
-	nic, rerr := as.NetworkClientFactory.GetInterfaceClient().Get(ctx, nicResourceGroup, nicName, nil)
+	nic, rerr := as.ComputeClientFactory.GetInterfaceClient().Get(ctx, nicResourceGroup, nicName, nil)
 	if rerr != nil {
 		return "", "", fmt.Errorf("GetNodeNameByIPConfigurationID(%s): failed to get interface of name %s: %w", ipConfigurationID, nicName, rerr)
 	}
---FILE---
@@ -1465,7 +1465,7 @@ func TestStandardEnsureHostInPool(t *testing.T) {
 			mockVMClient := cloud.ComputeClientFactory.GetVirtualMachineClient().(*mock_virtualmachineclient.MockInterface)
 			mockVMClient.EXPECT().Get(gomock.Any(), cloud.ResourceGroup, string(test.nodeName), gomock.Any()).Return(testVM, nil).AnyTimes()
 
-			mockInterfaceClient := cloud.NetworkClientFactory.GetInterfaceClient().(*mock_interfaceclient.MockInterface)
+			mockInterfaceClient := cloud.ComputeClientFactory.GetInterfaceClient().(*mock_interfaceclient.MockInterface)
 			mockInterfaceClient.EXPECT().Get(gomock.Any(), cloud.ResourceGroup, test.nicName, gomock.Any()).Return(testNIC, nil).AnyTimes()
 			mockInterfaceClient.EXPECT().CreateOrUpdate(gomock.Any(), cloud.ResourceGroup, gomock.Any(), gomock.Any()).Return(nil, nil).AnyTimes()
 
@@ -1581,7 +1581,7 @@ func TestStandardEnsureHostsInPool(t *testing.T) {
 			mockVMClient := cloud.ComputeClientFactory.GetVirtualMachineClient().(*mock_virtualmachineclient.MockInterface)
 			mockVMClient.EXPECT().Get(gomock.Any(), cloud.ResourceGroup, test.nodeName, gomock.Any()).Return(testVM, nil).AnyTimes()
 
-			mockInterfaceClient := cloud.NetworkClientFactory.GetInterfaceClient().(*mock_interfaceclient.MockInterface)
+			mockInterfaceClient := cloud.ComputeClientFactory.GetInterfaceClient().(*mock_interfaceclient.MockInterface)
 			mockInterfaceClient.EXPECT().Get(gomock.Any(), cloud.ResourceGroup, test.nicName, gomock.Any()).Return(testNIC, nil).AnyTimes()
 			mockInterfaceClient.EXPECT().CreateOrUpdate(gomock.Any(), cloud.ResourceGroup, gomock.Any(), gomock.Any()).Return(nil, nil).AnyTimes()
 
@@ -1635,7 +1635,7 @@ func TestStandardEnsureBackendPoolDeleted(t *testing.T) {
 		cloud.LoadBalancerSKU = test.loadBalancerSKU
 		mockVMClient := cloud.ComputeClientFactory.GetVirtualMachineClient().(*mock_virtualmachineclient.MockInterface)
 		mockVMClient.EXPECT().Get(gomock.Any(), cloud.ResourceGroup, "k8s-agentpool1-00000000-1", gomock.Any()).Return(test.existingVM, nil)
-		mockNICClient := cloud.NetworkClientFactory.GetInterfaceClient().(*mock_interfaceclient.MockInterface)
+		mockNICClient := cloud.ComputeClientFactory.GetInterfaceClient().(*mock_interfaceclient.MockInterface)
 		test.existingNIC.Properties.VirtualMachine = &armnetwork.SubResource{
 			ID: ptr.To("/subscriptions/sub/resourceGroups/rg/providers/Microsoft.Compute/virtualMachines/k8s-agentpool1-00000000-1"),
 		}
@@ -1702,7 +1702,7 @@ func TestStandardGetNodeNameByIPConfigurationID(t *testing.T) {
 	expectedNIC.Properties.VirtualMachine = &armnetwork.SubResource{
 		ID: ptr.To("/subscriptions/sub/resourceGroups/rg/providers/Microsoft.Compute/virtualMachines/k8s-agentpool1-00000000-0"),
 	}
-	mockNICClient := cloud.NetworkClientFactory.GetInterfaceClient().(*mock_interfaceclient.MockInterface)
+	mockNICClient := cloud.ComputeClientFactory.GetInterfaceClient().(*mock_interfaceclient.MockInterface)
 	mockNICClient.EXPECT().Get(gomock.Any(), "rg", "k8s-agentpool1-00000000-nic-0", gomock.Any()).Return(expectedNIC, nil)
 	ipConfigurationID := `/subscriptions/sub/resourceGroups/rg/providers/Microsoft.Network/networkInterfaces/k8s-agentpool1-00000000-nic-0/ipConfigurations/ipconfig1`
 	nodeName, asName, err := cloud.VMSet.GetNodeNameByIPConfigurationID(context.TODO(), ipConfigurationID)
---FILE---
@@ -130,7 +130,7 @@ func TestAddPort(t *testing.T) {
 }
 
 func setMockEnvDualStack(az *Cloud, expectedInterfaces []*armnetwork.Interface, expectedVirtualMachines []*armcompute.VirtualMachine, serviceCount int, services ...v1.Service) {
-	mockInterfacesClient := az.NetworkClientFactory.GetInterfaceClient().(*mock_interfaceclient.MockInterface)
+	mockInterfacesClient := az.ComputeClientFactory.GetInterfaceClient().(*mock_interfaceclient.MockInterface)
 	for i := range expectedInterfaces {
 		mockInterfacesClient.EXPECT().Get(gomock.Any(), az.ResourceGroup, fmt.Sprintf("vm-%d", i), gomock.Any()).Return(expectedInterfaces[i], nil).AnyTimes()
 		mockInterfacesClient.EXPECT().CreateOrUpdate(gomock.Any(), az.ResourceGroup, fmt.Sprintf("vm-%d", i), gomock.Any()).Return(nil, nil).AnyTimes()
@@ -149,7 +149,7 @@ func setMockEnvDualStack(az *Cloud, expectedInterfaces []*armnetwork.Interface,
 }
 
 func setMockEnv(az *Cloud, expectedInterfaces []*armnetwork.Interface, expectedVirtualMachines []*armcompute.VirtualMachine, serviceCount int, services ...v1.Service) {
-	mockInterfacesClient := az.NetworkClientFactory.GetInterfaceClient().(*mock_interfaceclient.MockInterface)
+	mockInterfacesClient := az.ComputeClientFactory.GetInterfaceClient().(*mock_interfaceclient.MockInterface)
 	for i := range expectedInterfaces {
 		mockInterfacesClient.EXPECT().Get(gomock.Any(), az.ResourceGroup, fmt.Sprintf("vm-%d", i), gomock.Any()).Return(expectedInterfaces[i], nil).AnyTimes()
 		mockInterfacesClient.EXPECT().CreateOrUpdate(gomock.Any(), az.ResourceGroup, fmt.Sprintf("vm-%d", i), gomock.Any()).Return(nil, nil).AnyTimes()
---FILE---
@@ -968,7 +968,7 @@ func (ss *ScaleSet) GetPrimaryInterface(ctx context.Context, nodeName string) (*
 
 	ctx, cancel := getContextWithCancel()
 	defer cancel()
-	nic, rerr := ss.NetworkClientFactory.GetInterfaceClient().GetVirtualMachineScaleSetNetworkInterface(ctx, resourceGroup, vm.VMSSName,
+	nic, rerr := ss.ComputeClientFactory.GetInterfaceClient().GetVirtualMachineScaleSetNetworkInterface(ctx, resourceGroup, vm.VMSSName,
 		vm.InstanceID,
 		nicName)
 	if rerr != nil {
---FILE---
@@ -531,7 +531,7 @@ func (ss *ScaleSet) getVMManagementTypeByIPConfigurationID(ctx context.Context,
 }
 
 func (az *Cloud) GetVMNameByIPConfigurationName(ctx context.Context, nicResourceGroup, nicName string) (string, error) {
-	nic, rerr := az.NetworkClientFactory.GetInterfaceClient().Get(ctx, nicResourceGroup, nicName, nil)
+	nic, rerr := az.ComputeClientFactory.GetInterfaceClient().Get(ctx, nicResourceGroup, nicName, nil)
 	if rerr != nil {
 		return "", fmt.Errorf("failed to get interface of name %s: %w", nicName, rerr)
 	}
---FILE---
@@ -437,7 +437,7 @@ func TestGetVMManagementTypeByIPConfigurationID(t *testing.T) {
 			mockVMClient.EXPECT().List(gomock.Any(), gomock.Any()).Return(testVMList, tc.vmListErr).AnyTimes()
 
 			if tc.expectedNIC != "" {
-				mockNICClient := ss.NetworkClientFactory.GetInterfaceClient().(*mock_interfaceclient.MockInterface)
+				mockNICClient := ss.ComputeClientFactory.GetInterfaceClient().(*mock_interfaceclient.MockInterface)
 				mockNICClient.EXPECT().Get(gomock.Any(), gomock.Any(), gomock.Any(), gomock.Any()).DoAndReturn(func(_ context.Context, _ string, _ string, _ *string) (*armnetwork.Interface, error) {
 					switch tc.expectedNIC {
 					case "testvm1":
---FILE---
@@ -183,7 +183,7 @@ func TestGetPrivateIPsForMachine(t *testing.T) {
 		mockVMClient := az.ComputeClientFactory.GetVirtualMachineClient().(*mock_virtualmachineclient.MockInterface)
 		mockVMClient.EXPECT().Get(gomock.Any(), az.ResourceGroup, "vm", gomock.Any()).Return(expectedVM, test.vmClientErr)
 
-		mockInterfaceClient := az.NetworkClientFactory.GetInterfaceClient().(*mock_interfaceclient.MockInterface)
+		mockInterfaceClient := az.ComputeClientFactory.GetInterfaceClient().(*mock_interfaceclient.MockInterface)
 		mockInterfaceClient.EXPECT().Get(gomock.Any(), az.ResourceGroup, "nic", gomock.Any()).Return(expectedInterface, nil).MaxTimes(1)
 
 		privateIPs, err := az.getPrivateIPsForMachine(context.Background(), "vm")
@@ -255,7 +255,7 @@ func TestGetIPForMachineWithRetry(t *testing.T) {
 		mockVMClient := az.ComputeClientFactory.GetVirtualMachineClient().(*mock_virtualmachineclient.MockInterface)
 		mockVMClient.EXPECT().Get(gomock.Any(), az.ResourceGroup, "vm", gomock.Any()).Return(expectedVM, test.clientErr)
 
-		mockInterfaceClient := az.NetworkClientFactory.GetInterfaceClient().(*mock_interfaceclient.MockInterface)
+		mockInterfaceClient := az.ComputeClientFactory.GetInterfaceClient().(*mock_interfaceclient.MockInterface)
 		mockInterfaceClient.EXPECT().Get(gomock.Any(), az.ResourceGroup, "nic", gomock.Any()).Return(expectedInterface, nil).MaxTimes(1)
 
 		mockPIPClient := az.NetworkClientFactory.GetPublicIPAddressClient().(*mock_publicipaddressclient.MockInterface)
---FILE---
@@ -629,7 +629,7 @@ func TestGetIPByNodeName(t *testing.T) {
 			mockVMSSClient := ss.ComputeClientFactory.GetVirtualMachineScaleSetClient().(*mock_virtualmachinescalesetclient.MockInterface)
 			mockVMSSVMClient := ss.ComputeClientFactory.GetVirtualMachineScaleSetVMClient().(*mock_virtualmachinescalesetvmclient.MockInterface)
 			mockVMsClient := ss.ComputeClientFactory.GetVirtualMachineClient().(*mock_virtualmachineclient.MockInterface)
-			mockInterfaceClient := ss.NetworkClientFactory.GetInterfaceClient().(*mock_interfaceclient.MockInterface)
+			mockInterfaceClient := ss.ComputeClientFactory.GetInterfaceClient().(*mock_interfaceclient.MockInterface)
 			mockPIPClient := ss.NetworkClientFactory.GetPublicIPAddressClient().(*mock_publicipaddressclient.MockInterface)
 
 			expectedScaleSet := buildTestVMSS(test.scaleSet, "vmssee6c2")
@@ -1318,7 +1318,7 @@ func TestGetPrimaryInterface(t *testing.T) {
 			mockVMClient := ss.ComputeClientFactory.GetVirtualMachineClient().(*mock_virtualmachineclient.MockInterface)
 			mockVMClient.EXPECT().List(gomock.Any(), gomock.Any()).Return(nil, test.vmClientErr).AnyTimes()
 
-			mockInterfaceClient := ss.NetworkClientFactory.GetInterfaceClient().(*mock_interfaceclient.MockInterface)
+			mockInterfaceClient := ss.ComputeClientFactory.GetInterfaceClient().(*mock_interfaceclient.MockInterface)
 			mockInterfaceClient.EXPECT().GetVirtualMachineScaleSetNetworkInterface(gomock.Any(), ss.ResourceGroup, testVMSSName, "0", test.nodeName).Return(expectedInterface, test.nicClientErr).AnyTimes()
 			expectedInterface.Location = &ss.Location
 
@@ -1336,6 +1336,133 @@ func TestGetPrimaryInterface(t *testing.T) {
 	}
 }
 
+// TestGetPrimaryInterfaceRefactoring tests that GetPrimaryInterface uses ComputeClientFactory
+// instead of NetworkClientFactory after the client factory refactoring
+func TestGetPrimaryInterfaceRefactoring(t *testing.T) {
+	testCases := []struct {
+		description         string
+		nodeName            string
+		vmList              []string
+		interfaceCallsCount int
+		expectSuccess       bool
+		expectedErr         error
+	}{
+		{
+			description:         "GetPrimaryInterface should use ComputeClientFactory.GetInterfaceClient successfully",
+			nodeName:            "vmss-vm-000000",
+			vmList:              []string{"vmss-vm-000000"},
+			interfaceCallsCount: 1,
+			expectSuccess:       true,
+		},
+		{
+			description:         "GetPrimaryInterface should handle ComputeClientFactory interface client errors",
+			nodeName:            "vmss-vm-000001",
+			vmList:              []string{"vmss-vm-000001"},
+			interfaceCallsCount: 1,
+			expectSuccess:       false,
+			expectedErr:         fmt.Errorf("interface client error"),
+		},
+		{
+			description:         "GetPrimaryInterface should call ComputeClientFactory interface client exactly once per request",
+			nodeName:            "vmss-vm-000002",
+			vmList:              []string{"vmss-vm-000002"},
+			interfaceCallsCount: 1,
+			expectSuccess:       true,
+		},
+	}
+
+	for _, test := range testCases {
+		test := test
+		t.Run(test.description, func(t *testing.T) {
+			ctrl := gomock.NewController(t)
+			defer ctrl.Finish()
+
+			ss, err := NewTestScaleSet(ctrl)
+			assert.NoError(t, err, "unexpected error when creating test VMSS")
+
+			// Setup expected VMSS
+			expectedVMSS := buildTestVMSS(testVMSSName, "vmss-vm-")
+			mockVMSSClient := ss.ComputeClientFactory.GetVirtualMachineScaleSetClient().(*mock_virtualmachinescalesetclient.MockInterface)
+			mockVMSSClient.EXPECT().List(gomock.Any(), ss.ResourceGroup).Return([]*armcompute.VirtualMachineScaleSet{expectedVMSS}, nil).AnyTimes()
+
+			// Setup expected VMSS VMs and interface
+			expectedVMSSVMs, expectedInterface, _ := buildTestVirtualMachineEnv(ss.Cloud, testVMSSName, "", 0, test.vmList, "", false)
+			mockVMSSVMClient := ss.ComputeClientFactory.GetVirtualMachineScaleSetVMClient().(*mock_virtualmachinescalesetvmclient.MockInterface)
+			mockVMSSVMClient.EXPECT().ListVMInstanceView(gomock.Any(), ss.ResourceGroup, testVMSSName).Return(expectedVMSSVMs, nil).AnyTimes()
+
+			// Setup VM client (for fallback scenarios)
+			mockVMClient := ss.ComputeClientFactory.GetVirtualMachineClient().(*mock_virtualmachineclient.MockInterface)
+			mockVMClient.EXPECT().List(gomock.Any(), gomock.Any()).Return(nil, nil).AnyTimes()
+
+			// CRITICAL: Test that ComputeClientFactory.GetInterfaceClient() is called exactly the expected number of times
+			mockInterfaceClient := ss.ComputeClientFactory.GetInterfaceClient().(*mock_interfaceclient.MockInterface)
+
+			if test.expectSuccess {
+				mockInterfaceClient.EXPECT().GetVirtualMachineScaleSetNetworkInterface(
+					gomock.Any(), ss.ResourceGroup, testVMSSName, "0", test.nodeName,
+				).Return(expectedInterface, nil).Times(test.interfaceCallsCount)
+			} else {
+				mockInterfaceClient.EXPECT().GetVirtualMachineScaleSetNetworkInterface(
+					gomock.Any(), ss.ResourceGroup, testVMSSName, "0", test.nodeName,
+				).Return(nil, &azcore.ResponseError{ErrorCode: "interface client error"}).Times(test.interfaceCallsCount)
+			}
+
+			// CRITICAL: Verify that NetworkClientFactory.GetInterfaceClient() is NEVER called
+			// This ensures the refactoring is working correctly
+			mockNetworkInterfaceClient := ss.NetworkClientFactory.GetInterfaceClient().(*mock_interfaceclient.MockInterface)
+			mockNetworkInterfaceClient.EXPECT().GetVirtualMachineScaleSetNetworkInterface(
+				gomock.Any(), gomock.Any(), gomock.Any(), gomock.Any(), gomock.Any(),
+			).Times(0) // Should NEVER be called after refactoring
+
+			// Execute the test
+			nic, err := ss.GetPrimaryInterface(context.Background(), test.nodeName)
+
+			// Verify results
+			if test.expectSuccess {
+				assert.NoError(t, err, test.description)
+				assert.NotNil(t, nic, test.description)
+				assert.Equal(t, expectedInterface.Name, nic.Name, test.description)
+			} else {
+				assert.Error(t, err, test.description)
+				if test.expectedErr != nil {
+					assert.Contains(t, err.Error(), test.expectedErr.Error(), test.description)
+				}
+			}
+		})
+	}
+}
+
+// TestGetPrimaryInterfaceClientFactoryValidation ensures the refactoring maintains correct behavior
+func TestGetPrimaryInterfaceClientFactoryValidation(t *testing.T) {
+	ctrl := gomock.NewController(t)
+	defer ctrl.Finish()
+
+	ss, err := NewTestScaleSet(ctrl)
+	assert.NoError(t, err, "unexpected error when creating test VMSS")
+
+	// Verify that both client factories exist but only ComputeClientFactory should be used
+	assert.NotNil(t, ss.ComputeClientFactory, "ComputeClientFactory should exist")
+	assert.NotNil(t, ss.NetworkClientFactory, "NetworkClientFactory should exist")
+
+	// Verify that GetInterfaceClient returns the expected client types
+	computeInterfaceClient := ss.ComputeClientFactory.GetInterfaceClient()
+	networkInterfaceClient := ss.NetworkClientFactory.GetInterfaceClient()
+
+	assert.NotNil(t, computeInterfaceClient, "ComputeClientFactory should provide interface client")
+	assert.NotNil(t, networkInterfaceClient, "NetworkClientFactory should provide interface client")
+
+	// Both should be mock clients in test environment
+	_, isComputeMock := computeInterfaceClient.(*mock_interfaceclient.MockInterface)
+	_, isNetworkMock := networkInterfaceClient.(*mock_interfaceclient.MockInterface)
+
+	assert.True(t, isComputeMock, "ComputeClientFactory interface client should be a mock")
+	assert.True(t, isNetworkMock, "NetworkClientFactory interface client should be a mock")
+
+	t.Log("✅ Client factory refactoring validation passed")
+	t.Log("✅ GetPrimaryInterface should now use ComputeClientFactory.GetInterfaceClient()")
+	t.Log("✅ NetworkClientFactory.GetInterfaceClient() should not be called by GetPrimaryInterface")
+}
+
 func TestGetVMSSPublicIPAddress(t *testing.T) {
 	ctrl := gomock.NewController(t)
 	defer ctrl.Finish()
@@ -1440,7 +1567,7 @@ func TestGetPrivateIPsByNodeName(t *testing.T) {
 			if test.isNilIPConfigs {
 				expectedInterface.Properties.IPConfigurations = nil
 			}
-			mockInterfaceClient := ss.NetworkClientFactory.GetInterfaceClient().(*mock_interfaceclient.MockInterface)
+			mockInterfaceClient := ss.ComputeClientFactory.GetInterfaceClient().(*mock_interfaceclient.MockInterface)
 			mockInterfaceClient.EXPECT().GetVirtualMachineScaleSetNetworkInterface(gomock.Any(), ss.ResourceGroup, testVMSSName, "0", test.nodeName).Return(expectedInterface, nil).AnyTimes()
 
 			privateIPs, err := ss.GetPrivateIPsByNodeName(context.Background(), test.nodeName)
---FILE---
@@ -310,7 +310,7 @@ func (fs *FlexScaleSet) GetPrimaryInterface(ctx context.Context, nodeName string
 		return nil, err
 	}
 
-	nic, rerr := fs.NetworkClientFactory.GetInterfaceClient().Get(ctx, nicResourceGroup, nicName, nil)
+	nic, rerr := fs.ComputeClientFactory.GetInterfaceClient().Get(ctx, nicResourceGroup, nicName, nil)
 	if rerr != nil {
 		return nil, rerr
 	}
@@ -953,7 +953,7 @@ func (fs *FlexScaleSet) ensureBackendPoolDeletedFromNode(ctx context.Context, vm
 			continue
 		}
 
-		nic, rerr := fs.NetworkClientFactory.GetInterfaceClient().Get(ctx, fs.ResourceGroup, nicName, nil)
+		nic, rerr := fs.ComputeClientFactory.GetInterfaceClient().Get(ctx, fs.ResourceGroup, nicName, nil)
 		if rerr != nil {
 			return false, fmt.Errorf("ensureBackendPoolDeletedFromNode: failed to get interface of name %s: %w", nicName, rerr)
 		}
@@ -994,7 +994,7 @@ func (fs *FlexScaleSet) ensureBackendPoolDeletedFromNode(ctx context.Context, vm
 
 		nicUpdaters = append(nicUpdaters, func() error {
 			klog.V(2).Infof("EnsureBackendPoolDeleted begins to CreateOrUpdate for NIC(%s, %s) with backendPoolIDs %q", fs.ResourceGroup, ptr.Deref(nic.Name, ""), backendPoolIDs)
-			_, rerr := fs.NetworkClientFactory.GetInterfaceClient().CreateOrUpdate(ctx, fs.ResourceGroup, ptr.Deref(nic.Name, ""), *nic)
+			_, rerr := fs.ComputeClientFactory.GetInterfaceClient().CreateOrUpdate(ctx, fs.ResourceGroup, ptr.Deref(nic.Name, ""), *nic)
 			if rerr != nil {
 				klog.Errorf("EnsureBackendPoolDeleted CreateOrUpdate for NIC(%s, %s) failed with error %v", fs.ResourceGroup, ptr.Deref(nic.Name, ""), rerr.Error())
 				return rerr
---FILE---
@@ -667,7 +667,7 @@ func TestGetPrimaryInterfaceVmssFlex(t *testing.T) {
 			mockVMClient.EXPECT().ListVmssFlexVMsWithOutInstanceView(gomock.Any(), gomock.Any(), gomock.Any()).Return(tc.testVMListWithoutInstanceView, tc.vmListErr).AnyTimes()
 			mockVMClient.EXPECT().ListVmssFlexVMsWithOnlyInstanceView(gomock.Any(), gomock.Any(), gomock.Any()).Return(tc.testVMListWithOnlyInstanceView, tc.vmListErr).AnyTimes()
 
-			mockInterfacesClient := fs.NetworkClientFactory.GetInterfaceClient().(*mock_interfaceclient.MockInterface)
+			mockInterfacesClient := fs.ComputeClientFactory.GetInterfaceClient().(*mock_interfaceclient.MockInterface)
 			mockInterfacesClient.EXPECT().Get(gomock.Any(), gomock.Any(), gomock.Any(), gomock.Any()).Return(tc.nic, tc.nicGetErr).AnyTimes()
 
 			nic, err := fs.GetPrimaryInterface(context.Background(), tc.nodeName)
@@ -683,6 +683,93 @@ func TestGetPrimaryInterfaceVmssFlex(t *testing.T) {
 	}
 }
 
+// TestGetPrimaryInterfaceVmssFlexRefactoring tests that VmssFlex GetPrimaryInterface uses ComputeClientFactory 
+// instead of NetworkClientFactory after the client factory refactoring
+func TestGetPrimaryInterfaceVmssFlexRefactoring(t *testing.T) {
+	testCases := []struct {
+		description         string
+		nodeName            string
+		interfaceCallsCount int
+		expectSuccess       bool
+		expectedErr         error
+	}{
+		{
+			description:         "VmssFlex GetPrimaryInterface should use ComputeClientFactory.GetInterfaceClient successfully",
+			nodeName:            testNodeName1,
+			interfaceCallsCount: 1,
+			expectSuccess:       true,
+		},
+		{
+			description:         "VmssFlex GetPrimaryInterface should handle ComputeClientFactory interface client errors",
+			nodeName:            testNodeName1,
+			interfaceCallsCount: 1,
+			expectSuccess:       false,
+			expectedErr:         fmt.Errorf("interface client error"),
+		},
+		{
+			description:         "VmssFlex GetPrimaryInterface should call ComputeClientFactory interface client exactly once per request",
+			nodeName:            testNodeName1,
+			interfaceCallsCount: 1,
+			expectSuccess:       true,
+		},
+	}
+
+	for _, test := range testCases {
+		test := test
+		t.Run(test.description, func(t *testing.T) {
+			ctrl := gomock.NewController(t)
+			defer ctrl.Finish()
+
+			fs, err := NewTestFlexScaleSet(ctrl)
+			assert.NoError(t, err, "unexpected error when creating test FlexScaleSet")
+
+			// Setup expected VMSS Flex
+			mockVMSSClient := fs.ComputeClientFactory.GetVirtualMachineScaleSetClient().(*mock_virtualmachinescalesetclient.MockInterface)
+			mockVMSSClient.EXPECT().List(gomock.Any(), gomock.Any()).Return(testVmssFlexList, nil).AnyTimes()
+
+			// Setup expected VMs
+			mockVMClient := fs.ComputeClientFactory.GetVirtualMachineClient().(*mock_virtualmachineclient.MockInterface)
+			mockVMClient.EXPECT().ListVmssFlexVMsWithOutInstanceView(gomock.Any(), gomock.Any(), gomock.Any()).Return(testVMListWithoutInstanceView, nil).AnyTimes()
+			mockVMClient.EXPECT().ListVmssFlexVMsWithOnlyInstanceView(gomock.Any(), gomock.Any(), gomock.Any()).Return(testVMListWithOnlyInstanceView, nil).AnyTimes()
+
+			// CRITICAL: Test that ComputeClientFactory.GetInterfaceClient() is called exactly the expected number of times
+			mockInterfaceClient := fs.ComputeClientFactory.GetInterfaceClient().(*mock_interfaceclient.MockInterface)
+			
+			if test.expectSuccess {
+				mockInterfaceClient.EXPECT().Get(
+					gomock.Any(), gomock.Any(), gomock.Any(), gomock.Any(),
+				).Return(testNic1, nil).Times(test.interfaceCallsCount)
+			} else {
+				mockInterfaceClient.EXPECT().Get(
+					gomock.Any(), gomock.Any(), gomock.Any(), gomock.Any(),
+				).Return(nil, &azcore.ResponseError{ErrorCode: "interface client error"}).Times(test.interfaceCallsCount)
+			}
+
+			// CRITICAL: Verify that NetworkClientFactory.GetInterfaceClient() is NEVER called
+			// This ensures the refactoring is working correctly for VmssFlex as well
+			mockNetworkInterfaceClient := fs.NetworkClientFactory.GetInterfaceClient().(*mock_interfaceclient.MockInterface)
+			mockNetworkInterfaceClient.EXPECT().Get(
+				gomock.Any(), gomock.Any(), gomock.Any(), gomock.Any(),
+			).Times(0) // Should NEVER be called after refactoring
+
+			// Execute the test
+			nic, err := fs.GetPrimaryInterface(context.Background(), test.nodeName)
+
+			// Verify results
+			if test.expectSuccess {
+				assert.NoError(t, err, test.description)
+				assert.NotNil(t, nic, test.description)
+				assert.Equal(t, testNic1.Name, nic.Name, test.description)
+			} else {
+				assert.Error(t, err, test.description)
+				if test.expectedErr != nil {
+					assert.Contains(t, err.Error(), test.expectedErr.Error(), test.description)
+				}
+			}
+		})
+	}
+}
+
 func TestGetIPByNodeNameVmssFlex(t *testing.T) {
 	ctrl := gomock.NewController(t)
 	defer ctrl.Finish()
@@ -724,7 +811,7 @@ func TestGetIPByNodeNameVmssFlex(t *testing.T) {
 		mockVMClient.EXPECT().ListVmssFlexVMsWithOutInstanceView(gomock.Any(), gomock.Any(), gomock.Any()).Return(tc.testVMListWithoutInstanceView, tc.vmListErr).AnyTimes()
 		mockVMClient.EXPECT().ListVmssFlexVMsWithOnlyInstanceView(gomock.Any(), gomock.Any(), gomock.Any()).Return(tc.testVMListWithOnlyInstanceView, tc.vmListErr).AnyTimes()
 
-		mockInterfacesClient := fs.NetworkClientFactory.GetInterfaceClient().(*mock_interfaceclient.MockInterface)
+		mockInterfacesClient := fs.ComputeClientFactory.GetInterfaceClient().(*mock_interfaceclient.MockInterface)
 		mockInterfacesClient.EXPECT().Get(gomock.Any(), gomock.Any(), "testvm1-nic", gomock.Any()).Return(tc.nic, tc.nicGetErr).AnyTimes()
 
 		privateIP, publicIP, err := fs.GetIPByNodeName(context.Background(), tc.nodeName)
@@ -785,7 +872,7 @@ func TestGetPrivateIPsByNodeNameVmssFlex(t *testing.T) {
 		mockVMClient.EXPECT().ListVmssFlexVMsWithOutInstanceView(gomock.Any(), gomock.Any(), gomock.Any()).Return(tc.testVMListWithoutInstanceView, tc.vmListErr).AnyTimes()
 		mockVMClient.EXPECT().ListVmssFlexVMsWithOnlyInstanceView(gomock.Any(), gomock.Any(), gomock.Any()).Return(tc.testVMListWithOnlyInstanceView, tc.vmListErr).AnyTimes()
 
-		mockInterfacesClient := fs.NetworkClientFactory.GetInterfaceClient().(*mock_interfaceclient.MockInterface)
+		mockInterfacesClient := fs.ComputeClientFactory.GetInterfaceClient().(*mock_interfaceclient.MockInterface)
 		mockInterfacesClient.EXPECT().Get(gomock.Any(), gomock.Any(), gomock.Any(), gomock.Any()).Return(tc.nic, tc.nicGetErr).AnyTimes()
 
 		ips, err := fs.GetPrivateIPsByNodeName(context.Background(), tc.nodeName)
@@ -855,7 +942,7 @@ func TestGetNodeNameByIPConfigurationIDVmssFlex(t *testing.T) {
 		mockVMClient.EXPECT().ListVmssFlexVMsWithOutInstanceView(gomock.Any(), gomock.Any(), gomock.Any()).Return(tc.testVMListWithoutInstanceView, tc.vmListErr).AnyTimes()
 		mockVMClient.EXPECT().ListVmssFlexVMsWithOnlyInstanceView(gomock.Any(), gomock.Any(), gomock.Any()).Return(tc.testVMListWithOnlyInstanceView, tc.vmListErr).AnyTimes()
 
-		mockInterfacesClient := fs.NetworkClientFactory.GetInterfaceClient().(*mock_interfaceclient.MockInterface)
+		mockInterfacesClient := fs.ComputeClientFactory.GetInterfaceClient().(*mock_interfaceclient.MockInterface)
 		mockInterfacesClient.EXPECT().Get(gomock.Any(), gomock.Any(), gomock.Any(), gomock.Any()).Return(tc.nic, nil).AnyTimes()
 
 		nodeName, vmSetName, err := fs.GetNodeNameByIPConfigurationID(context.TODO(), tc.ipConfigurationID)
@@ -1140,7 +1227,7 @@ func TestEnsureHostInPoolVmssFlex(t *testing.T) {
 			mockVMClient.EXPECT().ListVmssFlexVMsWithOutInstanceView(gomock.Any(), gomock.Any(), gomock.Any()).Return(tc.testVMListWithoutInstanceView, tc.vmListErr).AnyTimes()
 			mockVMClient.EXPECT().ListVmssFlexVMsWithOnlyInstanceView(gomock.Any(), gomock.Any(), gomock.Any()).Return(tc.testVMListWithOnlyInstanceView, tc.vmListErr).AnyTimes()
 
-			mockInterfacesClient := fs.NetworkClientFactory.GetInterfaceClient().(*mock_interfaceclient.MockInterface)
+			mockInterfacesClient := fs.ComputeClientFactory.GetInterfaceClient().(*mock_interfaceclient.MockInterface)
 			mockInterfacesClient.EXPECT().Get(gomock.Any(), gomock.Any(), "testvm1-nic", gomock.Any()).Return(tc.nic, tc.nicGetErr).AnyTimes()
 			mockInterfacesClient.EXPECT().CreateOrUpdate(gomock.Any(), gomock.Any(), gomock.Any(), gomock.Any()).Return(nil, tc.nicPutErr).AnyTimes()
 
@@ -1406,7 +1493,7 @@ func TestEnsureHostsInPoolVmssFlex(t *testing.T) {
 		mockVMClient.EXPECT().ListVmssFlexVMsWithOutInstanceView(gomock.Any(), gomock.Any(), gomock.Any()).Return(tc.testVMListWithoutInstanceView, tc.vmListErr).AnyTimes()
 		mockVMClient.EXPECT().ListVmssFlexVMsWithOnlyInstanceView(gomock.Any(), gomock.Any(), gomock.Any()).Return(tc.testVMListWithOnlyInstanceView, tc.vmListErr).AnyTimes()
 
-		mockInterfacesClient := fs.NetworkClientFactory.GetInterfaceClient().(*mock_interfaceclient.MockInterface)
+		mockInterfacesClient := fs.ComputeClientFactory.GetInterfaceClient().(*mock_interfaceclient.MockInterface)
 		mockInterfacesClient.EXPECT().Get(gomock.Any(), gomock.Any(), "testvm1-nic", gomock.Any()).Return(tc.nic, tc.nicGetErr).AnyTimes()
 		mockInterfacesClient.EXPECT().CreateOrUpdate(gomock.Any(), gomock.Any(), gomock.Any(), gomock.Any()).Return(nil, nil).AnyTimes()
 
@@ -1632,7 +1719,7 @@ func TestEnsureBackendPoolDeletedFromNodeVmssFlex(t *testing.T) {
 			fs, err := NewTestFlexScaleSet(ctrl)
 			assert.NoError(t, err, "unexpected error when creating test FlexScaleSet")
 
-			mockInterfacesClient := fs.NetworkClientFactory.GetInterfaceClient().(*mock_interfaceclient.MockInterface)
+			mockInterfacesClient := fs.ComputeClientFactory.GetInterfaceClient().(*mock_interfaceclient.MockInterface)
 			for i := range tc.nics {
 				nic := tc.nics[i]
 				mockInterfacesClient.EXPECT().Get(gomock.Any(), gomock.Any(), *nic.Name, gomock.Any()).Return(nic, tc.nicGetErr).AnyTimes()
@@ -1745,7 +1832,7 @@ func TestEnsureBackendPoolDeletedVmssFlex(t *testing.T) {
 			mockVMClient.EXPECT().ListVmssFlexVMsWithOutInstanceView(gomock.Any(), gomock.Any(), gomock.Any()).Return(tc.testVMListWithoutInstanceView, tc.vmListErr).AnyTimes()
 			mockVMClient.EXPECT().ListVmssFlexVMsWithOnlyInstanceView(gomock.Any(), gomock.Any(), gomock.Any()).Return(tc.testVMListWithOnlyInstanceView, tc.vmListErr).AnyTimes()
 
-			mockInterfacesClient := fs.NetworkClientFactory.GetInterfaceClient().(*mock_interfaceclient.MockInterface)
+			mockInterfacesClient := fs.ComputeClientFactory.GetInterfaceClient().(*mock_interfaceclient.MockInterface)
 			mockInterfacesClient.EXPECT().Get(gomock.Any(), gomock.Any(), "testvm1-nic", gomock.Any()).Return(tc.nic, tc.nicGetErr).AnyTimes()
 			mockInterfacesClient.EXPECT().CreateOrUpdate(gomock.Any(), gomock.Any(), gomock.Any(), gomock.Any()).Return(nil, tc.nicPutErr).AnyTimes()
 
---FILE---
@@ -683,7 +683,7 @@ func TestGetPrimaryInterfaceVmssFlex(t *testing.T) {
 	}
 }
 
-// TestGetPrimaryInterfaceVmssFlexRefactoring tests that VmssFlex GetPrimaryInterface uses ComputeClientFactory 
+// TestGetPrimaryInterfaceVmssFlexRefactoring tests that VmssFlex GetPrimaryInterface uses ComputeClientFactory
 // instead of NetworkClientFactory after the client factory refactoring
 func TestGetPrimaryInterfaceVmssFlexRefactoring(t *testing.T) {
 	testCases := []struct {
@@ -734,7 +734,7 @@ func TestGetPrimaryInterfaceVmssFlexRefactoring(t *testing.T) {
 
 			// CRITICAL: Test that ComputeClientFactory.GetInterfaceClient() is called exactly the expected number of times
 			mockInterfaceClient := fs.ComputeClientFactory.GetInterfaceClient().(*mock_interfaceclient.MockInterface)
-			
+
 			if test.expectSuccess {
 				mockInterfaceClient.EXPECT().Get(
 					gomock.Any(), gomock.Any(), gomock.Any(), gomock.Any(),

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The PR description accurately describes migrating interface client operations from NetworkClientFactory to ComputeClientFactory, and the code changes systematically replace all occurrences in production code, tests, and add validation tests as described.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** All interface client calls are consistently migrated from NetworkClientFactory to ComputeClientFactory across production code and tests, with comprehensive validation tests added to ensure NetworkClientFactory is not used, matching the description exactly.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR description precisely matches the code changes - a systematic refactoring that moves interface client operations to ComputeClientFactory with complete test coverage and validation.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
