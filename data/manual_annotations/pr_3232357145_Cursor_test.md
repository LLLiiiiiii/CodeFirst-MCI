# PR Annotation: 3232357145

## 📊 PR Metadata

- **PR ID:** 3232357145
- **PR Number:** #3186
- **Agent:** Cursor
- **Task Type:** Test
- **GitHub URL:** https://github.com/odigos-io/odigos/pull/3186

## 📈 Code Change Statistics

- **Files Changed:** 117
  - Source files: 61
  - Test files: 5
  - Doc files: 12
  - Config files: 46
- **Lines:** +4484 / -2420 (total churn: 6904)
- **File types:** .go:39|.yaml:32|.mdx:9|.mod:8|.yml:7

---

## 📝 PR Title

```
Add helm upgrade test
```

## 📄 PR Description (Body)

```
## Description



Adds a new end-to-end test to validate the Helm upgrade process for Odigos. This test ensures that users can seamlessly upgrade their Odigos installations from a released version to a newer version while maintaining full functionality and instrumentation.


```

---

## 📁 Files Changed

tests/e2e/helm-upgrade/.gitignore|tests/e2e/helm-upgrade/chainsaw-test.yaml|.github/workflows/e2e.yaml|.github/workflows/release-artifactregistry.yml|.github/workflows/release.yml|.goreleaser.yaml|api/config/crd/bases/odigos.io_instrumentationconfigs.yaml|api/generated/odigos/applyconfiguration/odigos/v1alpha1/containeragentconfig.go|api/k8sconsts/odigoscentral.go|api/odigos/v1alpha1/instrumentationconfig_types.go|api/odigos/v1alpha1/zz_generated.deepcopy.go|cli/cmd/resources/centralodigos/centralbackend.go|cli/cmd/resources/odiglet.go|common/instrumentationdevice.go|common/instrumentationdevice_test.go|deviceplugin/cmd/main.go|deviceplugin/go.mod|deviceplugin/pkg/instrumentation/instrumentlang/dotnet.go|deviceplugin/pkg/instrumentation/instrumentlang/golang.go|deviceplugin/pkg/instrumentation/instrumentlang/java.go|deviceplugin/pkg/instrumentation/instrumentlang/nginx.go|deviceplugin/pkg/instrumentation/instrumentlang/nodejs.go|deviceplugin/pkg/instrumentation/instrumentlang/python.go|deviceplugin/pkg/instrumentation/lister.go|deviceplugin/pkg/instrumentation/plugin.go|deviceplugin/pkg/internal.go|distros/yamls/java-community.yaml|distros/yamls/nodejs-community.yaml|distros/yamls/python-community.yaml|docs/api-reference/odigos.io.v1alpha1.mdx|docs/permissions.mdx|frontend/webapp/.prettierrc|frontend/webapp/components/lib-imports/setup-header.tsx|frontend/webapp/package.json|frontend/webapp/yarn.lock|helm/odigos/templates/crds/odigos.io_instrumentationconfigs.yaml|helm/odigos/templates/odiglet/role.yaml|instrumentor/controllers/agentenabled/pods_webhook.go|instrumentor/controllers/agentenabled/sync.go|odiglet/pkg/kube/manager.go|operator/Makefile|operator/bundle/manifests/odigos-operator-odigos-version-8d6c8998d9_v1_configmap.yaml|operator/bundle/manifests/odigos-operator-odigos-version-f982d26dtt_v1_configmap.yaml|operator/bundle/manifests/odigos-operator.clusterserviceversion.yaml|operator/config/manager/kustomization.yaml|operator/config/manager/manager.yaml|operator/config/manifests/bases/odigos-operator.clusterserviceversion.yaml|tests/e2e/env-injection/assert-env-vars-loader.yaml|.github/workflows/check-operator-manifests.yml|.github/workflows/check-operator-rbac.yml|.github/workflows/create-release-candidate.yml|.github/workflows/full-build.yaml|.github/workflows/pr-policy.yml|.github/workflows/publish-modules.yml|Makefile|agents/Dockerfile|agents/Dockerfile.rhel|api/config/crd/bases/odigos.io_collectorsgroups.yaml|api/generated/odigos/applyconfiguration/odigos/v1alpha1/collectorsgroupspec.go|api/k8sconsts/cli.go|api/k8sconsts/odiglet.go|api/odigos/v1alpha1/collectorsgroup_types.go|autoscaler/controllers/clustercollector/configmap.go|cli/cmd/config.go|cli/cmd/resources/scheduler.go|cli/go.mod|cli/go.sum|collector/builder-config.yaml|collector/odigosotelcol/components.go|collector/odigosotelcol/go.mod|collector/odigosotelcol/go.sum|common/config/root_test.go|common/consts/consts.go|common/odigos_config.go|common/pipelinegen/config_builder.go|docs/cli/odigos_config.mdx|docs/instrumentations/overview.mdx|docs/instrumentations/ruby/enrichment.mdx|docs/instrumentations/ruby/native.mdx|docs/mint.json|docs/package.json|docs/snippets/languages-card.mdx|docs/telemetry-types.mdx|docs/yarn.lock|frontend/webapp/utils/constants/props.ts|helm/odigos/templates/autoscaler/clusterrole.yaml|helm/odigos/templates/crds/odigos.io_collectorsgroups.yaml|helm/odigos/templates/gateway/clusterrole.yaml|helm/odigos/templates/gateway/clusterrolebinding.yaml|helm/odigos/templates/gateway/role.yaml|helm/odigos/templates/odigos-configuration-cm.yaml|helm/odigos/templates/scheduler/clusterrole.yaml|helm/odigos/templates/scheduler/role.yaml|helm/odigos/values.yaml|instrumentation/go.mod|instrumentation/go.sum|k8sutils/pkg/instrumentation_instance/status.go|odiglet/go.mod|odiglet/go.sum|opampserver/pkg/server/handlers.go|operator/OWNERS|operator/bundle/manifests/odigos-operator-odigos-version-5472996t4d_v1_configmap.yaml|operator/config/rbac/role.yaml|operator/go.mod|operator/go.sum|operator/internal/controller/odigos_controller.go|scheduler/controllers/clustercollectorsgroup/common.go|scheduler/controllers/odigosconfiguration/odigosconfiguration_controller.go|scheduler/go.mod|scheduler/go.sum|scripts/cli-docgen/go.mod|scripts/cli-docgen/go.sum|tests/common/assert_collector_metrics_from_ui.sh|tests/common/assert/odigos-upgraded.yaml|distros/yamls/golang-community.yaml|docs/instrumentations/golang/ebpf.mdx|instrumentor/controllers/manager.go

---

## 🔧 Code Patches (Full Diffs)

@@ -0,0 +1,3 @@
+# temporary files that might be downloaded during the test
+*.tar.gz
+*.tgz
\ No newline at end of file
---FILE---
@@ -0,0 +1,227 @@
+apiVersion: chainsaw.kyverno.io/v1alpha1
+kind: Test
+metadata:
+  name: helm-upgrade
+spec:
+  description: Check successful upgrade from latest version of Helm chart
+  skipDelete: true
+  steps:
+    - name: Prepare destination
+      try:
+        - apply:
+            file: ../../common/apply/simple-trace-db-deployment.yaml
+    
+    - name: Install Odigos latest release from Helm repository for pre upgrade setup
+      try:
+        - script:
+            timeout: 6m # longer timeout since the images are being pulled from dockerhub
+            content: |
+              #!/bin/bash
+              
+              # Add Odigos Helm repository
+              helm repo add odigos https://keyval-dev.github.io/odigos-charts/
+              helm repo update
+              
+              # Get the latest chart version
+              LATEST_VERSION=$(helm search repo odigos/odigos --output json | jq -r '.[0].version')
+              echo "Installing Odigos Helm chart version: $LATEST_VERSION"
+              
+              # Cleanup any existing installation that might be left over from previous runs
+              helm uninstall odigos -n odigos-test --ignore-not-found
+              
+              # Install the latest version from the official repository
+              helm upgrade --install odigos odigos/odigos \
+                --version "$LATEST_VERSION" \
+                --create-namespace \
+                --namespace odigos-test \
+                --set nodeSelector."kubernetes\.io/os"=linux
+              
+              kubectl label namespace odigos-test odigos.io/system-object="true"
+        - assert:
+            timeout: 3m
+            file: ../../common/assert/odigos-installed.yaml
+    
+    - name: Assert Trace DB is up
+      try:
+        - assert:
+            timeout: 1m
+            file: ../../common/assert/simple-trace-db-running.yaml
+
+    - name: Install - Simple Demo Apps
+      try:
+        - apply:
+            file: ../../common/apply/install-simple-demo.yaml
+        - script:
+            timeout: 2m
+            content: |
+              kubectl wait --for=condition=ready pod -l app=coupon --timeout=120s
+              kubectl wait --for=condition=ready pod -l app=currency --timeout=120s
+              kubectl wait --for=condition=ready pod -l app=frontend --timeout=120s
+              kubectl wait --for=condition=ready pod -l app=geolocation --timeout=120s
+              kubectl wait --for=condition=ready pod -l app=inventory --timeout=120s
+              kubectl wait --for=condition=ready pod -l app=pricing --timeout=120s
+              kubectl wait --for=condition=ready pod -l app=membership --timeout=120s
+        - assert:
+            file: ../../common/assert/simple-demo-installed.yaml
+
+    - name: Instrument Namespace
+      try:
+        - apply:
+            file: ../../common/apply/instrument-default-ns.yaml
+
+    - name: Ruby Detected, Rollout Restart
+      try:
+        - assert:
+            timeout: 3m
+            file: ../../common/assert/ruby-partial-runtime-detected.yaml
+        - script:
+            timeout: 1m
+            content: |
+              kubectl rollout restart deployment geolocation
+              kubectl wait --for=condition=ready pod -l app=geolocation --timeout=60s
+
+    - name: Assert Runtime Detected
+      try:
+        - assert:
+            timeout: 3m
+            file: ../../common/assert/simple-demo-runtime-detected.yaml
+
+    - name: Add Destination
+      try:
+        - apply:
+            file: ../../common/apply/add-simple-trace-db-destination.yaml
+
+    - name: Odigos pipeline pods ready
+      # We make sure that the pipeline pods are ready before proceeding with the next steps
+      # This is intentionally different from pipeline-ready.yaml, which checks for the pipeline CRDs
+      # When adding a feature related to the pipeline, if we would use the same assert before the upgrade, the test would fail.
+      # Since the version installed here is latest official one.
+      try:
+        - script:
+            content: ../../common/assert_pipeline_pods_ready.sh
+            timeout: 5m
+
+    - name: Simple-demo instrumented after destination added
+      try:
+        - assert:
+            file: ../../common/assert/simple-demo-instrumented.yaml
+
+    - name: Upgrade to HEAD version with local Helm chart
+      try:
+        - script:
+            content: |
+              # The pwd is the directory of this file, so we have to walk up to the project root to find the helm chart
+              P="../../.."
+              if [ "$MODE" = "cross-cloud-tests" ]; then
+                helm upgrade odigos $P/helm/odigos \
+                  --namespace odigos-test \
+                  --set image.tag="$COMMIT_HASH" \
+                  --set imagePrefix=public.ecr.aws/y2v0v6s7 \
+                  --set nodeSelector."kubernetes\.io/os"=linux
+              else
+                helm upgrade odigos $P/helm/odigos \
+                  --namespace odigos-test \
+                  --set image.tag=e2e-test \
+                  --set nodeSelector."kubernetes\.io/os"=linux
+              fi
+            timeout: 3m
+        - assert:
+            file: ../../common/assert/odigos-upgraded.yaml
+            timeout: 3m
+      catch:
+        - get:
+            apiVersion: v1
+            kind: Pod
+
+    - name: Verify Helm upgrade version
+      try:
+        - script:
+            timeout: 2m
+            content: |
+              echo "Starting Odigos version check after upgrade..."
+              export ACTUAL_VERSION=$(../../../cli/odigos version --cluster)
+              echo "Actual Version: $ACTUAL_VERSION"
+              echo "Commit Hash: $COMMIT_HASH"
+
+              if [ "$MODE" = "cross-cloud-tests" ]; then
+                if [ "$ACTUAL_VERSION" != "$COMMIT_HASH" ]; then
+                  echo "❌ Odigos version is not the expected commit hash, got $ACTUAL_VERSION"
+                  exit 1
+                fi
+              else
+                if [ "$ACTUAL_VERSION" != "e2e-test" ]; then
+                  echo "❌ Odigos version is not e2e-test, got $ACTUAL_VERSION"
+                  exit 1
+                fi
+              fi
+              echo "✅ Odigos version verification passed"
+
+    - name: Odigos pipeline ready after upgrade
+      try:
+        - assert:
+            timeout: 1m
+            file: ../../common/assert/pipeline-ready.yaml
+
+    - name: Simple-demo instrumented after upgrade
+      try:
+        - assert:
+            file: ../../common/assert/simple-demo-instrumented.yaml
+
+    - name: Generate Traffic
+      try:
+        - apply:
+            file: ../../common/apply/generate-traffic-job.yaml
+        - script:
+            timeout: 1m
+            content: |
+              kubectl wait --for=condition=complete job/$(kubectl get -f ../../common/apply/generate-traffic-job.yaml -o=jsonpath='{.metadata.name}')
+        - delete:
+            file: ../../common/apply/generate-traffic-job.yaml
+
+    - name: Wait For Trace
+      try:
+        - script:
+            timeout: 1m
+            content: |
+              while true; do
+                ../../common/simple_trace_db_query_runner.sh ../../common/queries/wait-for-trace.yaml
+                if [ $? -eq 0 ]; then
+                  break
+                fi
+                sleep 1
+              done
+      catch:
+        - script:
+            content: |
+              java_pod_name=$(kubectl get pods -n default -o jsonpath="{.items[*].metadata.name}" | tr ' ' '\n' | grep ^frontend)
+              kubectl logs $java_pod_name -n default
+
+    - name: Verify Trace - Context Propagation
+      try:
+        - script:
+            content: |
+              ../../common/simple_trace_db_query_runner.sh ../../common/queries/context-propagation.yaml
+      catch:
+        - podLogs:
+            name: odiglet
+            namespace: odigos-test
+
+    - name: Verify Trace - Resource Attributes
+      try:
+        - script:
+            content: |
+              ../../common/simple_trace_db_query_runner.sh ../../common/queries/resource-attributes.yaml
+      catch:
+        - podLogs:
+            name: odiglet
+            namespace: odigos-test
+
+    - name: Verify Trace - Span Attributes
+      try:
+        - script:
+            content: |
+              ../../common/simple_trace_db_query_runner.sh ../../common/queries/span-attributes.yaml
+      catch:
+        - podLogs:
+            name: odiglet
+            namespace: odigos-test
\ No newline at end of file
---FILE---
@@ -81,6 +81,7 @@ jobs:
           - 'ui'
           - 'helm-chart'
           - 'cli-upgrade'
+          - 'helm-upgrade'
           - 'workload-lifecycle'
           - 'source'
           - 'webhooks'
---FILE---
@@ -19,7 +19,7 @@ spec:
               #!/bin/bash
               
               # Add Odigos Helm repository
-              helm repo add odigos https://keyval-dev.github.io/odigos-charts/
+              helm repo add odigos https://odigos-io.github.io/odigos --force-update
               helm repo update
               
               # Get the latest chart version
---FILE---
@@ -11,27 +11,44 @@ spec:
         - apply:
             file: ../../common/apply/simple-trace-db-deployment.yaml
     
-    - name: Install Odigos latest release from Helm repository for pre upgrade setup
+    - name: Install Odigos latest release from GitHub for pre upgrade setup
       try:
         - script:
             timeout: 6m # longer timeout since the images are being pulled from dockerhub
             content: |
               #!/bin/bash
-              
-              # Add Odigos Helm repository
-              helm repo add odigos https://odigos-io.github.io/odigos --force-update
-              helm repo update
-              
-              # Get the latest chart version
-              LATEST_VERSION=$(helm search repo odigos/odigos --output json | jq -r '.[0].version')
-              echo "Installing Odigos Helm chart version: $LATEST_VERSION"
-              
+
+              # Define variables
+              REPO_URL="https://api.github.com/repos/odigos-io/odigos/releases/latest"
+
+              # Fetch the release assets from GitHub API with retry
+              # --retry 5: retry up to 5 times
+              # --retry-delay 1: wait 1 second between retries
+              # --retry-max-time 30: maximum time to spend retrying (30 seconds)
+              ASSETS_JSON=$(curl -s --retry 5 --retry-delay 1 --retry-max-time 30 "$REPO_URL")
+
+              # Find the download URL for the helm chart
+              CHART_DOWNLOAD_URL=$(echo "$ASSETS_JSON" | grep "browser_download_url" | grep "helm-chart-odigos-" | cut -d '"' -f 4)
+
+              # Check if the download URL was found
+              if [ -z "$CHART_DOWNLOAD_URL" ]; then
+                  echo "No matching helm chart found in latest release"
+                  exit 1
+              fi
+
+              echo "Downloading Helm chart from: $CHART_DOWNLOAD_URL"
+
+              # Download the helm chart with retry
+              # --retry 5: retry up to 5 times
+              # --retry-delay 1: wait 1 second between retries
+              # --retry-max-time 60: maximum time to spend retrying (60 seconds for download)
+              curl -L -o odigos-latest-chart.tgz --retry 5 --retry-delay 1 --retry-max-time 60 "$CHART_DOWNLOAD_URL"
+
               # Cleanup any existing installation that might be left over from previous runs
               helm uninstall odigos -n odigos-test --ignore-not-found
-              
-              # Install the latest version from the official repository
-              helm upgrade --install odigos odigos/odigos \
-                --version "$LATEST_VERSION" \
+
+              # Install the latest version from the downloaded chart
+              helm upgrade --install odigos ./odigos-latest-chart.tgz \
                 --create-namespace \
                 --namespace odigos-test \
                 --set nodeSelector."kubernetes\.io/os"=linux
---FILE---
@@ -1,208 +0,0 @@
-name: Release Odigos
-
-on:
-  workflow_dispatch:
-    inputs:
-      tag:
-        description: "Tag"
-        required: true
-
-  repository_dispatch:
-    types: [release_cli]
-
-permissions:
-  contents: write
-  packages: write
-  id-token: 'write'
-
-env:
-  DOCKERHUB_ORG: "keyval"
-
-jobs:
-  release-cli:
-    runs-on: ubuntu-latest
-    steps:
-      - name: Determine Tag Value
-        run: |
-          if [ "${{ github.event_name }}" = "workflow_dispatch" ]; then
-            echo "TAG=${{ github.event.inputs.tag }}" >> $GITHUB_ENV
-          elif [ "${{ github.event_name }}" = "repository_dispatch" ]; then
-            echo "TAG=${{ github.event.client_payload.tag }}" >> $GITHUB_ENV
-          else
-            echo "Unknown event type"
-            exit 1
-          fi
-
-      - uses: actions/checkout@v4
-        with:
-          fetch-depth: 0
-
-      - name: Set env
-        id: vars
-        run: |
-          SHORT_COMMIT=$(git rev-parse --short HEAD)
-          echo "short_commit=${SHORT_COMMIT}" >> $GITHUB_ENV
-          echo "date=$(date -u +"%Y-%m-%dT%H:%M:%SZ")" >> $GITHUB_OUTPUT
-
-      - name: Notify Slack Start
-        env:
-          SLACK_WEBHOOK_URL: ${{ secrets.ODIGOS_RELEASE_STATUS_WEBHOOK_URL }}
-        run: |
-          curl -X POST -H 'Content-type: application/json' --data '{"description":"Starting Odigos CLI release", "tag":"${{ env.TAG }}"}' ${{ env.SLACK_WEBHOOK_URL }}
-
-      - name: Verify Components Image Ready
-        run: |
-          declare -a REPOS=("odigos-autoscaler" "odigos-scheduler" "odigos-instrumentor" "odigos-odiglet" "odigos-collector" "odigos-enterprise-odiglet" "odigos-ui" "odigos-enterprise-instrumentor")
-          for repo in "${REPOS[@]}"; do
-            REPOS+=("${repo}-ubi9")
-          done
-
-          TAG_TO_CHECK=${{ env.TAG }}
-
-          for REPO in "${REPOS[@]}"; do
-            echo "Checking tag $TAG_TO_CHECK in $REPO..."
-            HTTP_STATUS=$(curl -s -o /dev/null -w "%{http_code}" \
-            "https://artifactregistry.us-central1.rep.googleapis.com/v1/projects/odigos-cloud/locations/us-central1/repositories/components/packages/$REPO/tags/$TAG_TO_CHECK")
-
-            if [ "$HTTP_STATUS" -eq 200 ]; then
-              echo "Tag $TAG_TO_CHECK exists in $REPO."
-            else
-              echo "Tag $TAG_TO_CHECK does NOT exist in $REPO. HTTP status: $HTTP_STATUS"
-              exit 1
-            fi
-          done
-
-      - id: gcp-auth
-        name: Authenticate with Google Cloud
-        uses: google-github-actions/auth@v2
-        with:
-          token_format: 'access_token'
-          workload_identity_provider: ${{ secrets.GCP_WORKLOAD_IDENTITY_PROVIDER }}
-          service_account: ${{ secrets.GCP_SERVICE_ACCOUNT }}
-          access_token_lifetime: 1200s
-
-      - name: Login to Artifact Registry
-        uses: docker/login-action@v3
-        with:
-          registry: us-central1-docker.pkg.dev
-          username: oauth2accesstoken
-          password: ${{ steps.gcp-auth.outputs.access_token }}
-
-      - uses: actions/setup-go@v5
-        with:
-          go-version: "1.24"
-
-      - uses: actions/setup-node@v4
-        with:
-          node-version: 18
-
-      - uses: goreleaser/goreleaser-action@v6
-        with:
-          distribution: goreleaser
-          version: latest
-          args: release --clean
-        env:
-          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
-          HOMEBREW_GITHUB_API_TOKEN: ${{ secrets.HOMEBREW_GITHUB_API_TOKEN }}
-
-      - uses: ko-build/setup-ko@v0.9
-
-      - name: publish cli image to docker registries
-        working-directory: ./cli
-        env:
-          KO_DOCKER_REPO: us-central1-docker.pkg.dev/odigos-cloud/components/odigos-cli
-          KO_CONFIG_PATH: ./.ko.yaml
-          VERSION: ${{ env.TAG }}
-          SHORT_COMMIT: ${{ steps.vars.outputs.short_commit }}
-          DATE: ${{ steps.vars.outputs.date }}
-        run: |
-          ko build --bare --tags latest --tags ${{ env.TAG }} --platform=all .
-
-      - name: Notify Slack End
-        env:
-          SLACK_WEBHOOK_URL: ${{ secrets.ODIGOS_RELEASE_STATUS_WEBHOOK_URL }}
-        run: |
-          curl -X POST -H 'Content-type: application/json' --data '{"description":"Odigos CLI released successfully", "tag":"${{ env.TAG }}"}' ${{ env.SLACK_WEBHOOK_URL }}
-
-      - name: Notify Slack on Failure
-        if: ${{ failure() || cancelled() }}
-        env:
-          SLACK_WEBHOOK_URL: ${{ secrets.ODIGOS_RELEASE_STATUS_WEBHOOK_URL }}
-          GITHUB_REPOSITORY: ${{ github.repository }}
-          GITHUB_RUN_ID: ${{ github.run_id }}
-        run: |
-          curl -X POST -H 'Content-type: application/json' --data '{"link":"https://github.com/${{ env.GITHUB_REPOSITORY }}/actions/runs/${{ env.GITHUB_RUN_ID }}", "description":"ERROR: failed to publish odigos CLI", "tag":"${{ env.TAG }}"}' ${{ env.SLACK_WEBHOOK_URL }}
-
-  trigger-openshift-certification:
-    needs: release-cli
-    runs-on: ubuntu-latest
-    steps:
-      - name: Determine Tag Value
-        run: |
-          if [ "${{ github.event_name }}" = "workflow_dispatch" ]; then
-            echo "TAG=${{ github.event.inputs.tag }}" >> $GITHUB_ENV
-          elif [ "${{ github.event_name }}" = "repository_dispatch" ]; then
-            echo "TAG=${{ github.event.client_payload.tag }}" >> $GITHUB_ENV
-          else
-            echo "Unknown event type"
-            exit 1
-          fi
-
-      - name: Trigger OpenShift Preflight job
-        run: |
-          curl -X POST \
-            -H "Accept: application/vnd.github.v3+json" \
-            -H "Authorization: token ${{ secrets.RELEASE_BOT_TOKEN }}" \
-            https://api.github.com/repos/odigos-io/odigos/dispatches \
-            -d '{"event_type": "openshift_preflight", "client_payload": {"tag": "${{ env.TAG }}"}}'
-
-  release-helm:
-    needs: release-cli
-    runs-on: ubuntu-latest
-    steps:
-      - name: Determine Tag Value
-        run: |
-          if [ "${{ github.event_name }}" = "workflow_dispatch" ]; then
-            echo "TAG=${{ github.event.inputs.tag }}" >> $GITHUB_ENV
-          elif [ "${{ github.event_name }}" = "repository_dispatch" ]; then
-            echo "TAG=${{ github.event.client_payload.tag }}" >> $GITHUB_ENV
-          else
-            echo "Unknown event type"
-            echo "TAG=${GITHUB_REF#refs/*/}" >> $GITHUB_ENV
-            exit 1
-          fi
-
-      - name: Checkout
-        uses: actions/checkout@v4
-        with:
-          fetch-depth: 0
-
-      - name: Configure Git
-        run: |
-          git config --global user.email "bot@odigos.io"
-          git config --global user.name "Odigos Release Bot"
-
-      - name: Install Helm
-        uses: azure/setup-helm@v4.2.0
-        with:
-          version: v3.15.2
-
-      - name: Release Helm charts
-        env:
-          GH_TOKEN: ${{ github.token }}
-        run: bash ./scripts/release-charts.sh
-
-      - name: Notify Slack End
-        env:
-          SLACK_WEBHOOK_URL: ${{ secrets.ODIGOS_RELEASE_STATUS_WEBHOOK_URL }}
-        run: |
-          curl -X POST -H 'Content-type: application/json' --data '{"description":"Helm charts released successfully. new version is ready", "tag":"${{ env.TAG }}"}' ${{ env.SLACK_WEBHOOK_URL }}
-
-      - name: Notify Slack on Failure
-        if: ${{ failure() || cancelled() }}
-        env:
-          SLACK_WEBHOOK_URL: ${{ secrets.ODIGOS_RELEASE_STATUS_WEBHOOK_URL }}
-          GITHUB_REPOSITORY: ${{ github.repository }}
-          GITHUB_RUN_ID: ${{ github.run_id }}
-        run: |
-          curl -X POST -H 'Content-type: application/json' --data '{"link":"https://github.com/${{ env.GITHUB_REPOSITORY }}/actions/runs/${{ env.GITHUB_RUN_ID }}", "description":"ERROR: failed to release Helm charts", "tag":"${{ env.TAG }}"}' ${{ env.SLACK_WEBHOOK_URL }}
---FILE---
@@ -13,6 +13,7 @@ on:
 permissions:
   contents: write
   packages: write
+  id-token: 'write'
 
 env:
   DOCKERHUB_ORG: "keyval"
@@ -32,10 +33,20 @@ jobs:
             exit 1
           fi
 
+      - name: Check Release Candidate
+        run: |
+          if [[ "${{ env.TAG }}" == *"-rc"* ]]; then
+            echo "IS_RC=true" >> $GITHUB_ENV
+            echo "This is a Release Candidate build"
+          else
+            echo "IS_RC=false" >> $GITHUB_ENV
+            echo "This is a regular release build"
+          fi
+
       - uses: actions/checkout@v4
         with:
           fetch-depth: 0
-          ref: ${{ env.TAG }}
+          ref: ${{ env.TAG }} # checkout the tag we are releasing (main might have been updated since the tag was created)
 
       - name: Set env
         id: vars
@@ -52,25 +63,47 @@ jobs:
 
       - name: Verify Components Image Ready
         run: |
-          declare -a REPOS=("odigos-autoscaler" "odigos-scheduler" "odigos-instrumentor" "odigos-odiglet" "odigos-collector" "odigos-enterprise-odiglet" "odigos-ui")
+          declare -a REPOS=("odigos-autoscaler" "odigos-scheduler" "odigos-instrumentor" "odigos-odiglet" "odigos-collector" "odigos-enterprise-odiglet" "odigos-ui" "odigos-enterprise-instrumentor")
+          for repo in "${REPOS[@]}"; do
+            REPOS+=("${repo}-ubi9")
+          done
+
           TAG_TO_CHECK=${{ env.TAG }}
 
           for REPO in "${REPOS[@]}"; do
             echo "Checking tag $TAG_TO_CHECK in $REPO..."
-            TAGS_JSON=$(curl -s "https://hub.docker.com/v2/repositories/${{ env.DOCKERHUB_ORG }}/$REPO/tags/")
-            if echo "$TAGS_JSON" | grep -q "\"name\":\"$TAG_TO_CHECK\""; then
-                echo "Tag $TAG_TO_CHECK exists in Docker Hub repository $REPO."
+            HTTP_STATUS=$(curl -s -o /dev/null -w "%{http_code}" \
+            "https://artifactregistry.us-central1.rep.googleapis.com/v1/projects/odigos-cloud/locations/us-central1/repositories/components/packages/$REPO/tags/$TAG_TO_CHECK")
+
+            if [ "$HTTP_STATUS" -eq 200 ]; then
+              echo "Tag $TAG_TO_CHECK exists in $REPO."
             else
-                echo "Tag $TAG_TO_CHECK does not exist in Docker Hub repository $REPO."
-                exit 1
+              echo "Tag $TAG_TO_CHECK does NOT exist in $REPO. HTTP status: $HTTP_STATUS"
+              exit 1
             fi
           done
 
+      - id: gcp-auth
+        name: Authenticate with Google Cloud
+        uses: google-github-actions/auth@v2
+        with:
+          token_format: 'access_token'
+          workload_identity_provider: ${{ secrets.GCP_WORKLOAD_IDENTITY_PROVIDER }}
+          service_account: ${{ secrets.GCP_SERVICE_ACCOUNT }}
+          access_token_lifetime: 1200s
+
+      - name: Login to Artifact Registry
+        uses: docker/login-action@v3
+        with:
+          registry: us-central1-docker.pkg.dev
+          username: oauth2accesstoken
+          password: ${{ steps.gcp-auth.outputs.access_token }}
+
       - name: Login to Docker Hub
         uses: docker/login-action@v3
         with:
           username: ${{ secrets.DOCKERHUB_USERNAME }}
-          password: ${{ secrets.DOCKERHUB_TOKEN }}
+          password: ${{ secrets.DOCKERHUB_TOKEN }}  
 
       - uses: actions/setup-go@v5
         with:
@@ -80,19 +113,46 @@ jobs:
         with:
           node-version: 18
 
+      - uses: goreleaser/goreleaser-action@v6
+        with:
+          distribution: goreleaser
+          version: latest
+          args: release --clean
+        env:
+          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
+          HOMEBREW_GITHUB_API_TOKEN: ${{ secrets.HOMEBREW_GITHUB_API_TOKEN }}
+          IS_RC: ${{ env.IS_RC }}
+
       - uses: ko-build/setup-ko@v0.9
 
       - name: publish cli image to docker registries
         working-directory: ./cli
         env:
-          KO_DOCKER_REPO: ${{ env.DOCKERHUB_ORG }}/odigos-cli
+          KO_DOCKER_REPO: us-central1-docker.pkg.dev/odigos-cloud/components/odigos-cli
           KO_CONFIG_PATH: ./.ko.yaml
           VERSION: ${{ env.TAG }}
           SHORT_COMMIT: ${{ steps.vars.outputs.short_commit }}
           DATE: ${{ steps.vars.outputs.date }}
         run: |
           ko build --bare --tags latest --tags ${{ env.TAG }} --platform=all .
 
+      - name: Install crane
+        uses: imjasonh/setup-crane@v0.4
+        
+      - name: Copy CLI image to Docker Hub
+        env:
+          SOURCE_IMAGE: us-central1-docker.pkg.dev/odigos-cloud/components/odigos-cli
+          DEST_IMAGE: ${{ env.DOCKERHUB_ORG }}/odigos-cli
+        run: |
+          crane copy ${SOURCE_IMAGE}:${{ env.TAG }} ${DEST_IMAGE}:${{ env.TAG }}
+          crane copy ${SOURCE_IMAGE}:latest ${DEST_IMAGE}:latest
+
+      - name: Notify Slack End
+        env:
+          SLACK_WEBHOOK_URL: ${{ secrets.ODIGOS_RELEASE_STATUS_WEBHOOK_URL }}
+        run: |
+          curl -X POST -H 'Content-type: application/json' --data '{"description":"Odigos CLI released successfully", "tag":"${{ env.TAG }}"}' ${{ env.SLACK_WEBHOOK_URL }}
+
       - name: Notify Slack on Failure
         if: ${{ failure() || cancelled() }}
         env:
@@ -101,3 +161,77 @@ jobs:
           GITHUB_RUN_ID: ${{ github.run_id }}
         run: |
           curl -X POST -H 'Content-type: application/json' --data '{"link":"https://github.com/${{ env.GITHUB_REPOSITORY }}/actions/runs/${{ env.GITHUB_RUN_ID }}", "description":"ERROR: failed to publish odigos CLI", "tag":"${{ env.TAG }}"}' ${{ env.SLACK_WEBHOOK_URL }}
+
+  trigger-openshift-certification:
+    needs: release-cli
+    runs-on: ubuntu-latest
+    steps:
+      - name: Determine Tag Value
+        run: |
+          if [ "${{ github.event_name }}" = "workflow_dispatch" ]; then
+            echo "TAG=${{ github.event.inputs.tag }}" >> $GITHUB_ENV
+          elif [ "${{ github.event_name }}" = "repository_dispatch" ]; then
+            echo "TAG=${{ github.event.client_payload.tag }}" >> $GITHUB_ENV
+          else
+            echo "Unknown event type"
+            exit 1
+          fi
+
+      - name: Trigger OpenShift Preflight job
+        run: |
+          curl -X POST \
+            -H "Accept: application/vnd.github.v3+json" \
+            -H "Authorization: token ${{ secrets.RELEASE_BOT_TOKEN }}" \
+            https://api.github.com/repos/odigos-io/odigos/dispatches \
+            -d '{"event_type": "openshift_preflight", "client_payload": {"tag": "${{ env.TAG }}"}}'
+
+  release-helm:
+    needs: release-cli
+    runs-on: ubuntu-latest
+    steps:
+      - name: Determine Tag Value
+        run: |
+          if [ "${{ github.event_name }}" = "workflow_dispatch" ]; then
+            echo "TAG=${{ github.event.inputs.tag }}" >> $GITHUB_ENV
+          elif [ "${{ github.event_name }}" = "repository_dispatch" ]; then
+            echo "TAG=${{ github.event.client_payload.tag }}" >> $GITHUB_ENV
+          else
+            echo "Unknown event type"
+            exit 1
+          fi
+
+      - name: Checkout
+        uses: actions/checkout@v4
+        with:
+          fetch-depth: 0
+          ref: ${{ env.TAG }} # checkout the tag we are releasing (main might have been updated since the tag was created)
+
+      - name: Configure Git
+        run: |
+          git config --global user.email "bot@odigos.io"
+          git config --global user.name "Odigos Release Bot"
+
+      - name: Install Helm
+        uses: azure/setup-helm@v4.2.0
+        with:
+          version: v3.15.2
+
+      - name: Release Helm charts
+        env:
+          GH_TOKEN: ${{ github.token }}
+        run: bash ./scripts/release-charts.sh
+
+      - name: Notify Slack End
+        env:
+          SLACK_WEBHOOK_URL: ${{ secrets.ODIGOS_RELEASE_STATUS_WEBHOOK_URL }}
+        run: |
+          curl -X POST -H 'Content-type: application/json' --data '{"description":"Helm charts released successfully. new version is ready", "tag":"${{ env.TAG }}"}' ${{ env.SLACK_WEBHOOK_URL }}
+
+      - name: Notify Slack on Failure
+        if: ${{ failure() || cancelled() }}
+        env:
+          SLACK_WEBHOOK_URL: ${{ secrets.ODIGOS_RELEASE_STATUS_WEBHOOK_URL }}
+          GITHUB_REPOSITORY: ${{ github.repository }}
+          GITHUB_RUN_ID: ${{ github.run_id }}
+        run: |
+          curl -X POST -H 'Content-type: application/json' --data '{"link":"https://github.com/${{ env.GITHUB_REPOSITORY }}/actions/runs/${{ env.GITHUB_RUN_ID }}", "description":"ERROR: failed to release Helm charts", "tag":"${{ env.TAG }}"}' ${{ env.SLACK_WEBHOOK_URL }}
---FILE---
@@ -37,10 +37,12 @@ changelog:
     exclude:
       - "^docs:"
       - "^test:"
+release:
+  prerelease: "auto"
 brews:
   - repository:
-      owner: keyval-dev
-      name: homebrew-odigos-cli
+      owner: odigos-io
+      name: '{{ if eq .Env.IS_RC "true" }}homebrew-odigos-cli-rc{{ else }}homebrew-odigos-cli{{ end }}'
       token: "{{ .Env.HOMEBREW_GITHUB_API_TOKEN }}"
     commit_msg_template: "release: {{ .Tag }}"
     ids:
---FILE---
@@ -93,6 +93,19 @@ spec:
                       - RuntimeDetailsUnavailable
                       - CrashLoopBackOff
                       type: string
+                    agentInjectionMethod:
+                      description: |-
+                        this value is calculated (at the moment) based on the config, runtime inspection and the user defined overrides.
+                        This field carries the following semantics:
+                        - nil: do not inject any "append variables" (PYTHONPATH, NODE_OPTIONS, etc.) at all.
+                        - "loader": inject the LD_PRELOAD env var to the pod manifest which will trigger the odigos loader.
+                        - "pod-manifest": inject the runtime specific agent loading env vars (e.g PYTHONPATH, NODE_OPTIONS) to the pod manifest as specified in the distro manifest.
+                        - "loader-fallback-to-pod-manifest": use "pod-manifest". it means we tried LD_PRELOAD and it failed, so we falled-back to the pod manifest.
+                      enum:
+                      - loader
+                      - pod-manifest
+                      - loader-fallback-to-pod-manifest
+                      type: string
                     containerName:
                       description: The name of the container to which this configuration
                         applies.
---FILE---
@@ -19,6 +19,7 @@ package v1alpha1
 
 import (
 	odigosv1alpha1 "github.com/odigos-io/odigos/api/odigos/v1alpha1"
+	common "github.com/odigos-io/odigos/common"
 )
 
 // ContainerAgentConfigApplyConfiguration represents a declarative configuration of the ContainerAgentConfig type for use
@@ -30,6 +31,7 @@ type ContainerAgentConfigApplyConfiguration struct {
 	AgentEnabledMessage *string                            `json:"agentEnabledMessage,omitempty"`
 	OtelDistroName      *string                            `json:"otelDistroName,omitempty"`
 	DistroParams        map[string]string                  `json:"distroParams,omitempty"`
+	EnvInjectionMethod  *common.EnvInjectionMethod         `json:"agentInjectionMethod,omitempty"`
 	Traces              *odigosv1alpha1.AgentTracesConfig  `json:"traces,omitempty"`
 	Metrics             *odigosv1alpha1.AgentMetricsConfig `json:"metrics,omitempty"`
 	Logs                *odigosv1alpha1.AgentLogsConfig    `json:"logs,omitempty"`
@@ -95,6 +97,14 @@ func (b *ContainerAgentConfigApplyConfiguration) WithDistroParams(entries map[st
 	return b
 }
 
+// WithEnvInjectionMethod sets the EnvInjectionMethod field in the declarative configuration to the given value
+// and returns the receiver, so that objects can be built by chaining "With" function invocations.
+// If called multiple times, the EnvInjectionMethod field is set to the value of the last call.
+func (b *ContainerAgentConfigApplyConfiguration) WithEnvInjectionMethod(value common.EnvInjectionMethod) *ContainerAgentConfigApplyConfiguration {
+	b.EnvInjectionMethod = &value
+	return b
+}
+
 // WithTraces sets the Traces field in the declarative configuration to the given value
 // and returns the receiver, so that objects can be built by chaining "With" function invocations.
 // If called multiple times, the Traces field is set to the value of the last call.
---FILE---
@@ -27,6 +27,9 @@ const (
 	CentralBackendAppName = "central-backend"
 	CentralBackendName    = "central-backend"
 	CentralBackendImage   = "odigos-enterprise-central-backend"
+	CentralBackendServiceAccountName = "central-backend"
+	CentralBackendRoleName           = "central-backend"
+	CentralBackendRoleBindingName    = "central-backend"
 )
 
 const (
---FILE---
@@ -290,6 +290,14 @@ type ContainerAgentConfig struct {
 	// Keys are parameter names (like "libc") and values are the value to use for that parameter (glibc / musl)
 	DistroParams map[string]string `json:"distroParams,omitempty"`
 
+	// this value is calculated (at the moment) based on the config, runtime inspection and the user defined overrides.
+	// This field carries the following semantics:
+	// - nil: do not inject any "append variables" (PYTHONPATH, NODE_OPTIONS, etc.) at all.
+	// - "loader": inject the LD_PRELOAD env var to the pod manifest which will trigger the odigos loader.
+	// - "pod-manifest": inject the runtime specific agent loading env vars (e.g PYTHONPATH, NODE_OPTIONS) to the pod manifest as specified in the distro manifest.
+	// - "loader-fallback-to-pod-manifest": use "pod-manifest". it means we tried LD_PRELOAD and it failed, so we falled-back to the pod manifest.
+	EnvInjectionMethod *common.EnvInjectionMethod `json:"agentInjectionMethod,omitempty"`
+
 	// Each enabled signal must be set with a non-nil value (even if the config content is empty).
 	// nil means that the signal is disabled and should not be instrumented/collected by the agent.
 	Traces  *AgentTracesConfig  `json:"traces,omitempty"`
---FILE---
@@ -393,6 +393,11 @@ func (in *ContainerAgentConfig) DeepCopyInto(out *ContainerAgentConfig) {
 			(*out)[key] = val
 		}
 	}
+	if in.EnvInjectionMethod != nil {
+		in, out := &in.EnvInjectionMethod, &out.EnvInjectionMethod
+		*out = new(common.EnvInjectionMethod)
+		**out = **in
+	}
 	if in.Traces != nil {
 		in, out := &in.Traces, &out.Traces
 		*out = new(AgentTracesConfig)
---FILE---
@@ -11,6 +11,7 @@ import (
 	"github.com/odigos-io/odigos/cli/pkg/kube"
 	appsv1 "k8s.io/api/apps/v1"
 	corev1 "k8s.io/api/core/v1"
+	rbacv1 "k8s.io/api/rbac/v1"
 	"k8s.io/apimachinery/pkg/api/resource"
 	metav1 "k8s.io/apimachinery/pkg/apis/meta/v1"
 	"k8s.io/apimachinery/pkg/util/intstr"
@@ -31,6 +32,9 @@ func (m *centralBackendResourceManager) Name() string { return k8sconsts.Central
 
 func (m *centralBackendResourceManager) InstallFromScratch(ctx context.Context) error {
 	return m.client.ApplyResources(ctx, 1, []kube.Object{
+		NewCentralBackendServiceAccount(m.ns),
+		NewCentralBackendRole(m.ns),
+		NewCentralBackendRoleBinding(m.ns),
 		NewCentralBackendDeployment(m.ns, k8sconsts.OdigosImagePrefix, m.managerOpts.ImageReferences.CentralBackendImage, m.odigosVersion),
 		NewCentralBackendService(m.ns),
 	}, m.managerOpts)
@@ -56,6 +60,7 @@ func NewCentralBackendDeployment(ns, imagePrefix, imageName, version string) *ap
 					Labels: map[string]string{"app": k8sconsts.CentralBackendAppName},
 				},
 				Spec: corev1.PodSpec{
+					ServiceAccountName: k8sconsts.CentralBackendServiceAccountName,
 					Containers: []corev1.Container{
 						{
 							Name:  k8sconsts.CentralBackendAppName,
@@ -143,3 +148,61 @@ func NewCentralBackendService(ns string) *corev1.Service {
 func intstrFromInt(val int) intstr.IntOrString {
 	return intstr.IntOrString{Type: intstr.Int, IntVal: int32(val)}
 }
+
+func NewCentralBackendServiceAccount(ns string) *corev1.ServiceAccount {
+	return &corev1.ServiceAccount{
+		TypeMeta: metav1.TypeMeta{
+			Kind:       "ServiceAccount",
+			APIVersion: "v1",
+		},
+		ObjectMeta: metav1.ObjectMeta{
+			Name:      k8sconsts.CentralBackendServiceAccountName,
+			Namespace: ns,
+		},
+	}
+}
+
+func NewCentralBackendRole(ns string) *rbacv1.Role {
+	return &rbacv1.Role{
+		TypeMeta: metav1.TypeMeta{
+			Kind:       "Role",
+			APIVersion: "rbac.authorization.k8s.io/v1",
+		},
+		ObjectMeta: metav1.ObjectMeta{
+			Name:      k8sconsts.CentralBackendRoleName,
+			Namespace: ns,
+		},
+		Rules: []rbacv1.PolicyRule{
+			{
+				Verbs:     []string{"get"},
+				APIGroups: []string{""},
+				Resources: []string{"secrets"},
+			},
+		},
+	}
+}
+
+func NewCentralBackendRoleBinding(ns string) *rbacv1.RoleBinding {
+	return &rbacv1.RoleBinding{
+		TypeMeta: metav1.TypeMeta{
+			Kind:       "RoleBinding",
+			APIVersion: "rbac.authorization.k8s.io/v1",
+		},
+		ObjectMeta: metav1.ObjectMeta{
+			Name:      k8sconsts.CentralBackendRoleBindingName,
+			Namespace: ns,
+		},
+		Subjects: []rbacv1.Subject{
+			{
+				Kind:      "ServiceAccount",
+				Name:      k8sconsts.CentralBackendServiceAccountName,
+				Namespace: ns,
+			},
+		},
+		RoleRef: rbacv1.RoleRef{
+			Kind:     "Role",
+			Name:     k8sconsts.CentralBackendRoleName,
+			APIGroup: "rbac.authorization.k8s.io",
+		},
+	}
+}
---FILE---
@@ -40,28 +40,6 @@ func NewOdigletServiceAccount(ns string) *corev1.ServiceAccount {
 	}
 }
 
-func NewOdigletRole(ns string) *rbacv1.Role {
-	return &rbacv1.Role{
-		TypeMeta: metav1.TypeMeta{
-			Kind:       "Role",
-			APIVersion: "rbac.authorization.k8s.io/v1",
-		},
-		ObjectMeta: metav1.ObjectMeta{
-			Name:      k8sconsts.OdigletRoleName,
-			Namespace: ns,
-		},
-		Rules: []rbacv1.PolicyRule{
-			{
-				// Needed for reading the enabled signals for each source
-				// TODO: rely on inctr. config instead of collectorsgroups, then remove this
-				APIGroups: []string{"odigos.io"},
-				Resources: []string{"collectorsgroups", "collectorsgroups/status"},
-				Verbs:     []string{"get", "list", "watch"},
-			},
-		},
-	}
-}
-
 func NewOdigletRoleBinding(ns string) *rbacv1.RoleBinding {
 	return &rbacv1.RoleBinding{
 		TypeMeta: metav1.TypeMeta{
@@ -837,7 +815,6 @@ func (a *odigletResourceManager) InstallFromScratch(ctx context.Context) error {
 	}
 	resources := []kube.Object{
 		NewOdigletServiceAccount(a.ns),
-		NewOdigletRole(a.ns),
 		NewOdigletRoleBinding(a.ns),
 		NewOdigletClusterRole(a.config.Psp, a.config.OpenshiftEnabled),
 		NewOdigletClusterRoleBinding(a.ns),
---FILE---
@@ -1,7 +1,5 @@
 package common
 
-import "strings"
-
 type OdigosInstrumentationDevice string
 
 // This is the resource namespace of the lister in k8s device plugin manager.
@@ -31,29 +29,3 @@ func InstrumentationPluginName(language ProgrammingLanguage, otelSdk OtelSdk, li
 
 	return result
 }
-
-func InstrumentationPluginNameToComponents(pluginName string) (ProgrammingLanguage, OtelSdk) {
-	components := strings.Split(pluginName, "-")
-	if len(components) > 3 {
-		// This is a musl libc plugin
-		pluginName = strings.Join(components[1:], "-")
-		components = strings.Split(pluginName, "-")
-	}
-
-	otelSdk := OtelSdk{SdkType: OtelSdkType(components[1]), SdkTier: OtelSdkTier(components[2])}
-	return ProgrammingLanguage(components[0]), otelSdk
-}
-
-func InstrumentationDeviceName(language ProgrammingLanguage, otelSdk OtelSdk, libc *LibCType) OdigosInstrumentationDevice {
-	pluginName := InstrumentationPluginName(language, otelSdk, libc)
-	return OdigosInstrumentationDevice(OdigosResourceNamespace + "/" + pluginName)
-}
-
-func InstrumentationDeviceNameToComponents(deviceName string) (ProgrammingLanguage, OtelSdk) {
-	pluginName := strings.Split(deviceName, "/")[1]
-	return InstrumentationPluginNameToComponents(pluginName)
-}
-
-func IsResourceNameOdigosInstrumentation(resourceName string) bool {
-	return strings.HasPrefix(resourceName, OdigosResourceNamespace)
-}
---FILE---
@@ -44,72 +44,3 @@ func TestInstrumentationPluginNameGlib(t *testing.T) {
 		t.Errorf("InstrumentationPluginName() = %v, want %v", pluginName, want)
 	}
 }
-
-func TestInstrumentationDeviceName(t *testing.T) {
-	language := JavaProgrammingLanguage
-	otelSdk := OtelSdk{
-		SdkType: EbpfOtelSdkType,
-		SdkTier: EnterpriseOtelSdkTier,
-	}
-	deviceName := InstrumentationDeviceName(language, otelSdk, nil)
-	want := "instrumentation.odigos.io/java-ebpf-enterprise"
-	if string(deviceName) != want {
-		t.Errorf("InstrumentationDeviceName() = %v, want %v", deviceName, want)
-	}
-}
-
-func TestInstrumentationDeviceNameGlib(t *testing.T) {
-	language := JavaProgrammingLanguage
-	otelSdk := OtelSdk{
-		SdkType: EbpfOtelSdkType,
-		SdkTier: EnterpriseOtelSdkTier,
-	}
-	glib := Glibc
-	deviceName := InstrumentationDeviceName(language, otelSdk, &glib)
-	want := "instrumentation.odigos.io/java-ebpf-enterprise"
-	if string(deviceName) != want {
-		t.Errorf("InstrumentationDeviceName() = %v, want %v", deviceName, want)
-	}
-}
-
-func TestInstrumentationDeviceNameToComponents(t *testing.T) {
-	language := GoProgrammingLanguage
-	otelSdkType := EbpfOtelSdkType
-	otelSdkTier := CommunityOtelSdkTier
-	sdk := OtelSdk{SdkType: otelSdkType, SdkTier: otelSdkTier}
-
-	deviceName := InstrumentationDeviceName(language, sdk, nil)
-	gotLanguage, gotSdk := InstrumentationDeviceNameToComponents(string(deviceName))
-
-	if gotLanguage != language {
-		t.Errorf("InstrumentationDeviceNameToComponents() gotLanguage = %v, want %v", gotLanguage, language)
-	}
-	if gotSdk.SdkType != otelSdkType {
-		t.Errorf("InstrumentationDeviceNameToComponents() gotOtelSdkType = %v, want %v", gotSdk.SdkType, otelSdkType)
-	}
-	if gotSdk.SdkTier != otelSdkTier {
-		t.Errorf("InstrumentationDeviceNameToComponents() gotOtelSdkTier = %v, want %v", gotSdk.SdkTier, otelSdkTier)
-	}
-}
-
-func TestInstrumentationDeviceNameToComponentsMusl(t *testing.T) {
-
-	language := DotNetProgrammingLanguage
-	otelSdkType := NativeOtelSdkType
-	otelSdkTier := CommunityOtelSdkTier
-	sdk := OtelSdk{SdkType: otelSdkType, SdkTier: otelSdkTier}
-
-	musl := Musl
-	deviceName := InstrumentationDeviceName(language, sdk, &musl)
-	gotLanguage, gotSdk := InstrumentationDeviceNameToComponents(string(deviceName))
-
-	if gotLanguage != language {
-		t.Errorf("InstrumentationDeviceNameToComponents() gotLanguage = %v, want %v", gotLanguage, language)
-	}
-	if gotSdk.SdkType != otelSdkType {
-		t.Errorf("InstrumentationDeviceNameToComponents() gotOtelSdkType = %v, want %v", gotSdk.SdkType, otelSdkType)
-	}
-	if gotSdk.SdkTier != otelSdkTier {
-		t.Errorf("InstrumentationDeviceNameToComponents() gotOtelSdkTier = %v, want %v", gotSdk.SdkTier, otelSdkTier)
-	}
-}
---FILE---
@@ -6,7 +6,6 @@ import (
 	"github.com/odigos-io/odigos/common"
 	"github.com/odigos-io/odigos/deviceplugin/pkg"
 	"github.com/odigos-io/odigos/deviceplugin/pkg/instrumentation"
-	"github.com/odigos-io/odigos/deviceplugin/pkg/instrumentation/instrumentlang"
 	"github.com/odigos-io/odigos/deviceplugin/pkg/log"
 	"github.com/odigos-io/odigos/k8sutils/pkg/env"
 )
@@ -32,24 +31,7 @@ func main() {
 }
 
 func deviceInjectionCallbacks() instrumentation.OtelSdksLsf {
-	return map[common.ProgrammingLanguage]map[common.OtelSdk]instrumentation.LangSpecificFunc{
-		common.GoProgrammingLanguage: {
-			common.OtelSdkEbpfCommunity: instrumentlang.Go,
-		},
-		common.JavaProgrammingLanguage: {
-			common.OtelSdkNativeCommunity: instrumentlang.Java,
-		},
-		common.PythonProgrammingLanguage: {
-			common.OtelSdkNativeCommunity: instrumentlang.Python,
-		},
-		common.JavascriptProgrammingLanguage: {
-			common.OtelSdkNativeCommunity: instrumentlang.NodeJS,
-		},
-		common.DotNetProgrammingLanguage: {
-			common.OtelSdkNativeCommunity: instrumentlang.DotNet,
-		},
-		common.NginxProgrammingLanguage: {
-			common.OtelSdkNativeCommunity: instrumentlang.Nginx,
-		},
-	}
+	// still being used in enterprise.
+	// will be removed once dotnet-legacy is removed and we stay with only "generic" device.
+	return map[common.ProgrammingLanguage]map[common.OtelSdk]instrumentation.LangSpecificFunc{}
 }
---FILE---
@@ -24,8 +24,6 @@ require (
 	github.com/odigos-io/odigos/procdiscovery v0.0.0
 	github.com/odigos-io/opentelemetry-zap-bridge v0.0.5
 	go.uber.org/zap v1.27.0
-	k8s.io/apimachinery v0.33.1
-	k8s.io/client-go v0.33.1
 	k8s.io/kubelet v0.33.1
 )
 
@@ -53,7 +51,6 @@ require (
 	github.com/modern-go/concurrent v0.0.0-20180306012644-bacd9c7ef1dd // indirect
 	github.com/modern-go/reflect2 v1.0.2 // indirect
 	github.com/munnerz/goautoneg v0.0.0-20191010083416-a7dc8b61c822 // indirect
-	github.com/pkg/errors v0.9.1 // indirect
 	github.com/x448/float16 v0.8.4 // indirect
 	go.opentelemetry.io/auto/sdk v1.1.0 // indirect
 	go.opentelemetry.io/otel v1.36.0 // indirect
@@ -73,11 +70,12 @@ require (
 	google.golang.org/genproto/googleapis/rpc v0.0.0-20250519155744-55703ea1f237 // indirect
 	google.golang.org/grpc v1.72.1 // indirect
 	google.golang.org/protobuf v1.36.6 // indirect
-	gopkg.in/evanphx/json-patch.v4 v4.12.0 // indirect
 	gopkg.in/inf.v0 v0.9.1 // indirect
 	gopkg.in/yaml.v2 v2.4.0 // indirect
 	gopkg.in/yaml.v3 v3.0.1 // indirect
 	k8s.io/api v0.33.1 // indirect
+	k8s.io/apimachinery v0.33.1 // indirect
+	k8s.io/client-go v0.33.1 // indirect
 	k8s.io/klog/v2 v2.130.1 // indirect
 	k8s.io/kube-openapi v0.0.0-20250318190949-c8a335a9a2ff // indirect
 	k8s.io/utils v0.0.0-20241210054802-24370beab758 // indirect
---FILE---
@@ -1,64 +0,0 @@
-package instrumentlang
-
-import (
-	"fmt"
-	"runtime"
-
-	"github.com/odigos-io/odigos/common"
-	"github.com/odigos-io/odigos/k8sutils/pkg/env"
-	"github.com/odigos-io/odigos/k8sutils/pkg/service"
-	"k8s.io/kubelet/pkg/apis/deviceplugin/v1beta1"
-)
-
-const (
-	enableProfilingEnvVar = "CORECLR_ENABLE_PROFILING"
-	profilerEndVar        = "CORECLR_PROFILER"
-	profilerId            = "{918728DD-259F-4A6A-AC2B-B85E1B658318}"
-	profilerPathEnv       = "CORECLR_PROFILER_PATH"
-	profilerPath          = "/var/odigos/dotnet/linux-glibc-%s/OpenTelemetry.AutoInstrumentation.Native.so"
-	serviceNameEnv        = "OTEL_SERVICE_NAME"
-	collectorUrlEnv       = "OTEL_EXPORTER_OTLP_ENDPOINT"
-	tracerHomeEnv         = "OTEL_DOTNET_AUTO_HOME"
-	exportTypeEnv         = "OTEL_TRACES_EXPORTER"
-	tracerHome            = "/var/odigos/dotnet"
-	resourceAttrEnv       = "OTEL_RESOURCE_ATTRIBUTES"
-	startupHookEnv        = "DOTNET_STARTUP_HOOKS"
-	startupHook           = "/var/odigos/dotnet/net/OpenTelemetry.AutoInstrumentation.StartupHook.dll"
-	additonalDepsEnv      = "DOTNET_ADDITIONAL_DEPS"
-	additonalDeps         = "/var/odigos/dotnet/AdditionalDeps"
-	sharedStoreEnv        = "DOTNET_SHARED_STORE"
-	sharedStore           = "/var/odigos/dotnet/store"
-)
-
-func DotNet(deviceId string, uniqueDestinationSignals map[common.ObservabilitySignal]struct{}) *v1beta1.ContainerAllocateResponse {
-	return &v1beta1.ContainerAllocateResponse{
-		Envs: map[string]string{
-			enableProfilingEnvVar: "1",
-			profilerEndVar:        profilerId,
-			profilerPathEnv:       fmt.Sprintf(profilerPath, getArch()),
-			tracerHomeEnv:         tracerHome,
-			collectorUrlEnv:       service.LocalTrafficOTLPHttpDataCollectionEndpoint(env.Current.NodeIP),
-			serviceNameEnv:        deviceId,
-			exportTypeEnv:         "otlp",
-			resourceAttrEnv:       "odigos.device=dotnet",
-			startupHookEnv:        startupHook,
-			additonalDepsEnv:      additonalDeps,
-			sharedStoreEnv:        sharedStore,
-		},
-		Mounts: []*v1beta1.Mount{
-			{
-				ContainerPath: "/var/odigos/dotnet",
-				HostPath:      "/var/odigos/dotnet",
-				ReadOnly:      true,
-			},
-		},
-	}
-}
-
-func getArch() string {
-	if runtime.GOARCH == "arm64" {
-		return "arm64"
-	}
-
-	return "x64"
-}
---FILE---
@@ -1,12 +0,0 @@
-package instrumentlang
-
-import (
-	"github.com/odigos-io/odigos/common"
-	"k8s.io/kubelet/pkg/apis/deviceplugin/v1beta1"
-)
-
-// Go is a dummy device available only on eBPF nodes. This will help us schedule applications that needs eBPF
-// instrumentation on eBPF nodes only.
-func Go(deviceId string, uniqueDestinationSignals map[common.ObservabilitySignal]struct{}) *v1beta1.ContainerAllocateResponse {
-	return &v1beta1.ContainerAllocateResponse{}
-}
---FILE---
@@ -1,61 +0,0 @@
-package instrumentlang
-
-import (
-	"fmt"
-
-	"github.com/odigos-io/odigos/common"
-	"github.com/odigos-io/odigos/k8sutils/pkg/env"
-	"github.com/odigos-io/odigos/k8sutils/pkg/service"
-
-	"k8s.io/kubelet/pkg/apis/deviceplugin/v1beta1"
-)
-
-const (
-	otelResourceAttributesEnvVar = "OTEL_RESOURCE_ATTRIBUTES"
-	otelResourceAttrPattern      = "service.name=%s,odigos.device=java"
-
-	javaOtlpEndpointEnvVar        = "OTEL_EXPORTER_OTLP_ENDPOINT"
-	javaOtlpProtocolEnvVar        = "OTEL_EXPORTER_OTLP_PROTOCOL"
-	javaOtelLogsExporterEnvVar    = "OTEL_LOGS_EXPORTER"
-	javaOtelMetricsExporterEnvVar = "OTEL_METRICS_EXPORTER"
-	javaOtelTracesExporterEnvVar  = "OTEL_TRACES_EXPORTER"
-	javaOtelTracesSamplerEnvVar   = "OTEL_TRACES_SAMPLER"
-)
-
-func Java(deviceId string, uniqueDestinationSignals map[common.ObservabilitySignal]struct{}) *v1beta1.ContainerAllocateResponse {
-	logsExporter := "none"
-	metricsExporter := "none"
-	tracesExporter := "none"
-
-	// Set the values based on the signals exists in the map
-	if _, ok := uniqueDestinationSignals[common.LogsObservabilitySignal]; ok {
-		logsExporter = "otlp"
-	}
-	if _, ok := uniqueDestinationSignals[common.MetricsObservabilitySignal]; ok {
-		metricsExporter = "otlp"
-	}
-	if _, ok := uniqueDestinationSignals[common.TracesObservabilitySignal]; ok {
-		tracesExporter = "otlp"
-	}
-
-	return &v1beta1.ContainerAllocateResponse{
-		Envs: map[string]string{
-			otelResourceAttributesEnvVar: fmt.Sprintf(otelResourceAttrPattern, deviceId),
-			// OTEL javaagent seems to expect the endpoint to be in the format http://<host>:<port>
-			// in go, we can pass the endpoint as <host>:<port>
-			javaOtlpEndpointEnvVar:        fmt.Sprintf("http://%s", service.LocalTrafficOTLPGrpcDataCollectionEndpoint(env.Current.NodeIP)),
-			javaOtlpProtocolEnvVar:        "grpc",
-			javaOtelLogsExporterEnvVar:    logsExporter,
-			javaOtelMetricsExporterEnvVar: metricsExporter,
-			javaOtelTracesExporterEnvVar:  tracesExporter,
-			javaOtelTracesSamplerEnvVar:   "always_on",
-		},
-		Mounts: []*v1beta1.Mount{
-			{
-				ContainerPath: "/var/odigos/java",
-				HostPath:      "/var/odigos/java",
-				ReadOnly:      true,
-			},
-		},
-	}
-}
---FILE---
@@ -1,10 +0,0 @@
-package instrumentlang
-
-import (
-	"github.com/odigos-io/odigos/common"
-	"k8s.io/kubelet/pkg/apis/deviceplugin/v1beta1"
-)
-
-func Nginx(deviceId string, uniqueDestinationSignals map[common.ObservabilitySignal]struct{}) *v1beta1.ContainerAllocateResponse {
-	return &v1beta1.ContainerAllocateResponse{}
-}
---FILE---
@@ -1,36 +0,0 @@
-package instrumentlang
-
-import (
-	"github.com/odigos-io/odigos/common"
-	"github.com/odigos-io/odigos/k8sutils/pkg/env"
-	"github.com/odigos-io/odigos/k8sutils/pkg/service"
-	"k8s.io/kubelet/pkg/apis/deviceplugin/v1beta1"
-)
-
-const (
-	nodeMountPath         = "/var/odigos/nodejs"
-	nodeEnvEndpoint       = "OTEL_EXPORTER_OTLP_ENDPOINT"
-	nodeEnvServiceName    = "OTEL_SERVICE_NAME"
-	nodeOdigosOpampServer = "ODIGOS_OPAMP_SERVER_HOST"
-	nodeOdigosDeviceId    = "ODIGOS_INSTRUMENTATION_DEVICE_ID"
-)
-
-func NodeJS(deviceId string, uniqueDestinationSignals map[common.ObservabilitySignal]struct{}) *v1beta1.ContainerAllocateResponse {
-	opampServerHost := service.LocalTrafficOpAmpOdigletEndpoint(env.Current.NodeIP)
-
-	return &v1beta1.ContainerAllocateResponse{
-		Envs: map[string]string{
-			nodeEnvEndpoint:       service.LocalTrafficOTLPHttpDataCollectionEndpoint(env.Current.NodeIP),
-			nodeEnvServiceName:    deviceId, // temporary set the device id as well, so if opamp fails we can fallback to resolve k8s attributes in the collector
-			nodeOdigosOpampServer: opampServerHost,
-			nodeOdigosDeviceId:    deviceId,
-		},
-		Mounts: []*v1beta1.Mount{
-			{
-				ContainerPath: nodeMountPath,
-				HostPath:      nodeMountPath,
-				ReadOnly:      true,
-			},
-		},
-	}
-}
---FILE---
@@ -1,61 +0,0 @@
-package instrumentlang
-
-import (
-	"github.com/odigos-io/odigos/common"
-	"github.com/odigos-io/odigos/k8sutils/pkg/env"
-	"github.com/odigos-io/odigos/k8sutils/pkg/service"
-	"k8s.io/kubelet/pkg/apis/deviceplugin/v1beta1"
-)
-
-const (
-	envOtelTracesExporter              = "OTEL_TRACES_EXPORTER"
-	envOtelMetricsExporter             = "OTEL_METRICS_EXPORTER"
-	envOtelLogsExporter                = "OTEL_LOGS_EXPORTER"
-	envLogCorrelation                  = "OTEL_PYTHON_LOG_CORRELATION"
-	envOtelExporterOTLPTracesProtocol  = "OTEL_EXPORTER_OTLP_TRACES_PROTOCOL"
-	pythonConfiguratorEnvVar           = "OTEL_PYTHON_CONFIGURATOR"
-	pythonConfiguratorValue            = "odigos-python-configurator"
-	envOtelExporterOTLPMetricsProtocol = "OTEL_EXPORTER_OTLP_METRICS_PROTOCOL"
-	httpProtobufProtocol               = "http/protobuf"
-	pythonOdigosOpampServer            = "ODIGOS_OPAMP_SERVER_HOST"
-	pythonOdigosDeviceId               = "ODIGOS_INSTRUMENTATION_DEVICE_ID"
-)
-
-func Python(deviceId string, uniqueDestinationSignals map[common.ObservabilitySignal]struct{}) *v1beta1.ContainerAllocateResponse {
-	opampServerHost := service.LocalTrafficOpAmpOdigletEndpoint(env.Current.NodeIP)
-
-	logsExporter := "none"
-	metricsExporter := "none"
-	tracesExporter := "none"
-
-	if _, ok := uniqueDestinationSignals[common.MetricsObservabilitySignal]; ok {
-		metricsExporter = "otlp"
-	}
-	if _, ok := uniqueDestinationSignals[common.TracesObservabilitySignal]; ok {
-		tracesExporter = "otlp"
-	}
-
-	return &v1beta1.ContainerAllocateResponse{
-		Envs: map[string]string{
-			pythonOdigosDeviceId:          deviceId,
-			pythonOdigosOpampServer:       opampServerHost,
-			envLogCorrelation:             "true",
-			pythonConfiguratorEnvVar:      pythonConfiguratorValue,
-			"OTEL_EXPORTER_OTLP_ENDPOINT": service.LocalTrafficOTLPHttpDataCollectionEndpoint(env.Current.NodeIP),
-			envOtelTracesExporter:         tracesExporter,
-			envOtelMetricsExporter:        metricsExporter,
-			// Log exporter is currently set to "none" due to the data collection method, which collects logs from the file system.
-			// In the future, this will be changed to "otlp" to send logs directly from the agent to the gateway.
-			envOtelLogsExporter:                logsExporter,
-			envOtelExporterOTLPTracesProtocol:  httpProtobufProtocol,
-			envOtelExporterOTLPMetricsProtocol: httpProtobufProtocol,
-		},
-		Mounts: []*v1beta1.Mount{
-			{
-				ContainerPath: "/var/odigos/python",
-				HostPath:      "/var/odigos/python",
-				ReadOnly:      true,
-			},
-		},
-	}
-}
---FILE---
@@ -4,22 +4,13 @@ import (
 	"context"
 
 	"github.com/odigos-io/odigos-device-plugin/pkg/dpm"
-	odigosclientset "github.com/odigos-io/odigos/api/generated/odigos/clientset/versioned"
 	"github.com/odigos-io/odigos/api/k8sconsts"
-	"k8s.io/client-go/rest"
 	"k8s.io/kubelet/pkg/apis/deviceplugin/v1beta1"
 
 	"github.com/odigos-io/odigos/procdiscovery/pkg/libc"
 
 	"github.com/odigos-io/odigos/common"
-	"github.com/odigos-io/odigos/deviceplugin/pkg/log"
 	"github.com/odigos-io/odigos/k8sutils/pkg/env"
-	metav1 "k8s.io/apimachinery/pkg/apis/meta/v1"
-	"k8s.io/client-go/kubernetes"
-)
-
-const (
-	defaultMaxDevices = 100
 )
 
 type lister struct {
@@ -48,22 +39,15 @@ func (l *lister) NewPlugin(s string) dpm.PluginInterface {
 // Otel SDKs frequently requires to set some environment variables and mount some fs dirs for it to work.
 type OtelSdksLsf map[common.ProgrammingLanguage]map[common.OtelSdk]LangSpecificFunc
 
-func NewLister(ctx context.Context, clientset *kubernetes.Clientset, otelSdksLsf OtelSdksLsf) (dpm.ListerInterface, error) {
-	maxPods, err := getInitialDeviceAmount(clientset)
-	if err != nil {
-		return nil, err
-	}
+func NewLister(ctx context.Context, otelSdksLsf OtelSdksLsf) (dpm.ListerInterface, error) {
 
-	isEbpfSupported := env.Current.IsEBPFSupported()
+	// each "device" has an amount that it can offer to the node (like real device),
+	// and everytime it is used, it will be reduced by 1.
+	// we (as a virtual device) have no limits on how much "instrumentation" we can offer to the node,
+	// thus set it to a large number to avoid any pod being rejected due to no available device amount.
+	initialDeviceSize := int64(1024)
 
-	cfg, err := rest.InClusterConfig()
-	if err != nil {
-		log.Logger.Error(err, "Failed to init Kubernetes API client")
-	}
-	odigosKubeClient, err := odigosclientset.NewForConfig(cfg)
-	if err != nil {
-		log.Logger.Error(err, "Failed to init odigos client")
-	}
+	isEbpfSupported := env.Current.IsEBPFSupported()
 
 	availablePlugins := map[string]dpm.PluginInterface{}
 	for lang, otelSdkLsfMap := range otelSdksLsf {
@@ -72,19 +56,19 @@ func NewLister(ctx context.Context, clientset *kubernetes.Clientset, otelSdksLsf
 				continue
 			}
 			pluginName := common.InstrumentationPluginName(lang, otelSdk, nil)
-			availablePlugins[pluginName] = NewPlugin(maxPods, lsf, odigosKubeClient)
+			availablePlugins[pluginName] = NewPlugin(initialDeviceSize, lsf)
 
 			if libc.ShouldInspectForLanguage(lang) {
 				musl := common.Musl
 				pluginNameMusl := common.InstrumentationPluginName(lang, otelSdk, &musl)
-				availablePlugins[pluginNameMusl] = NewMuslPlugin(lang, maxPods, lsf, odigosKubeClient)
+				availablePlugins[pluginNameMusl] = NewMuslPlugin(lang, initialDeviceSize, lsf)
 			}
 		}
 	}
 
 	// device that only mounts the odigos agent directory.
 	// always present regardless of the otelSdksLsf
-	mountDeviceFunc := func(deviceId string, uniqueDestinationSignals map[common.ObservabilitySignal]struct{}) *v1beta1.ContainerAllocateResponse {
+	mountDeviceFunc := func(deviceId string) *v1beta1.ContainerAllocateResponse {
 		return &v1beta1.ContainerAllocateResponse{
 			Mounts: []*v1beta1.Mount{
 				{
@@ -95,25 +79,9 @@ func NewLister(ctx context.Context, clientset *kubernetes.Clientset, otelSdksLsf
 			},
 		}
 	}
-	availablePlugins["generic"] = NewPlugin(maxPods, mountDeviceFunc, odigosKubeClient)
+	availablePlugins["generic"] = NewPlugin(initialDeviceSize, mountDeviceFunc)
 
 	return &lister{
 		plugins: availablePlugins,
 	}, nil
 }
-
-func getInitialDeviceAmount(clientset *kubernetes.Clientset) (int64, error) {
-	// get max pods per current node
-	node, err := clientset.CoreV1().Nodes().Get(context.Background(), env.Current.NodeName, metav1.GetOptions{})
-	if err != nil {
-		return 0, err
-	}
-
-	maxPods, ok := node.Status.Allocatable.Pods().AsInt64()
-	if !ok {
-		log.Logger.V(0).Info("Failed to get max pods from node status, using default value", "default", defaultMaxDevices)
-		maxPods = defaultMaxDevices
-	}
-
-	return maxPods, nil
-}
---FILE---
@@ -2,50 +2,42 @@ package instrumentation
 
 import (
 	"context"
-	"errors"
 
 	"github.com/odigos-io/odigos-device-plugin/pkg/dpm"
 	"github.com/odigos-io/odigos/procdiscovery/pkg/libc"
 
-	odigosclientset "github.com/odigos-io/odigos/api/generated/odigos/clientset/versioned"
-	"github.com/odigos-io/odigos/api/k8sconsts"
 	"github.com/odigos-io/odigos/common"
 	"github.com/odigos-io/odigos/deviceplugin/pkg/instrumentation/devices"
 	"github.com/odigos-io/odigos/deviceplugin/pkg/log"
-	"github.com/odigos-io/odigos/k8sutils/pkg/env"
-	apierrors "k8s.io/apimachinery/pkg/api/errors"
-	metav1 "k8s.io/apimachinery/pkg/apis/meta/v1"
 	"k8s.io/kubelet/pkg/apis/deviceplugin/v1beta1"
 )
 
-type LangSpecificFunc func(deviceId string, uniqueDestinationSignals map[common.ObservabilitySignal]struct{}) *v1beta1.ContainerAllocateResponse
+type LangSpecificFunc func(deviceId string) *v1beta1.ContainerAllocateResponse
 
 type plugin struct {
 	idsManager       devices.DeviceManager
 	stopCh           chan struct{}
 	LangSpecificFunc LangSpecificFunc
-	odigosKubeClient *odigosclientset.Clientset
 }
 
-func NewPlugin(maxPods int64, lsf LangSpecificFunc, odigosKubeClient *odigosclientset.Clientset) dpm.PluginInterface {
-	idManager := devices.NewIDManager(maxPods)
+func NewPlugin(initialSize int64, lsf LangSpecificFunc) dpm.PluginInterface {
+	idManager := devices.NewIDManager(initialSize)
 
 	return &plugin{
 		idsManager:       idManager,
 		stopCh:           make(chan struct{}),
 		LangSpecificFunc: lsf,
-		odigosKubeClient: odigosKubeClient,
 	}
 }
 
-func NewMuslPlugin(lang common.ProgrammingLanguage, maxPods int64, lsf LangSpecificFunc, odigosKubeClient *odigosclientset.Clientset) dpm.PluginInterface {
-	wrappedLsf := func(deviceId string, uniqueDestinationSignals map[common.ObservabilitySignal]struct{}) *v1beta1.ContainerAllocateResponse {
-		res := lsf(deviceId, uniqueDestinationSignals)
+func NewMuslPlugin(lang common.ProgrammingLanguage, maxPods int64, lsf LangSpecificFunc) dpm.PluginInterface {
+	wrappedLsf := func(deviceId string) *v1beta1.ContainerAllocateResponse {
+		res := lsf(deviceId)
 		libc.ModifyEnvVarsForMusl(lang, res.Envs)
 		return res
 	}
 
-	return NewPlugin(maxPods, wrappedLsf, odigosKubeClient)
+	return NewPlugin(maxPods, wrappedLsf)
 }
 
 func (p *plugin) GetDevicePluginOptions(ctx context.Context, empty *v1beta1.Empty) (*v1beta1.DevicePluginOptions, error) {
@@ -86,35 +78,14 @@ func (p *plugin) GetPreferredAllocation(ctx context.Context, request *v1beta1.Pr
 func (p *plugin) Allocate(ctx context.Context, request *v1beta1.AllocateRequest) (*v1beta1.AllocateResponse, error) {
 	res := &v1beta1.AllocateResponse{}
 
-	// calculate the enabled signals from the collectors group status.
-	// in any error, just use empty enabled signals.
-	// If the Allocate returns an error, the pod will not be scheduled which we have to avoid no matter what.
-	enabledSignals := make(map[common.ObservabilitySignal]struct{})
-
-	odigosNs := env.GetCurrentNamespace()
-	nodeCollectorGroup, err := p.odigosKubeClient.OdigosV1alpha1().CollectorsGroups(odigosNs).Get(ctx, k8sconsts.OdigosNodeCollectorCollectorGroupName, metav1.GetOptions{})
-	if err != nil {
-		// we should have collectors group created for odigos device to trigger.
-		// however if we don't, just log and do not populate the enabled signals.
-		if apierrors.IsNotFound(err) {
-			log.Logger.Error(errors.New("pod with odigos device started, but collectors group not created. disabling all signals for this pod"), "collectorGroupName", k8sconsts.OdigosNodeCollectorCollectorGroupName)
-		} else {
-			log.Logger.Error(err, "error getting node collectors group, no enabled signals are set")
-		}
-	} else {
-		for _, signal := range nodeCollectorGroup.Status.ReceiverSignals {
-			enabledSignals[signal] = struct{}{}
-		}
-	}
-
 	for _, req := range request.ContainerRequests {
 		if len(req.DevicesIDs) != 1 {
 			log.Logger.V(0).Info("got  instrumentation device not equal to 1, skipping", "devices", req.DevicesIDs)
 			continue
 		}
 
 		deviceId := req.DevicesIDs[0]
-		res.ContainerResponses = append(res.ContainerResponses, p.LangSpecificFunc(deviceId, enabledSignals))
+		res.ContainerResponses = append(res.ContainerResponses, p.LangSpecificFunc(deviceId))
 	}
 
 	return res, nil
---FILE---
@@ -7,8 +7,6 @@ import (
 	"github.com/odigos-io/odigos-device-plugin/pkg/dpm"
 	"github.com/odigos-io/odigos/deviceplugin/pkg/instrumentation"
 	"github.com/odigos-io/odigos/deviceplugin/pkg/log"
-	"k8s.io/client-go/kubernetes"
-	"k8s.io/client-go/rest"
 )
 
 // Start device manager
@@ -18,20 +16,10 @@ import (
 func runDeviceManager(opts Options) error {
 	log.Logger.V(0).Info("Starting device manager")
 
-	cfg, err := rest.InClusterConfig()
-	if err != nil {
-		return fmt.Errorf("failed to create in-cluster config: %w", err)
-	}
-
-	clientset, err := kubernetes.NewForConfig(cfg)
-	if err != nil {
-		return fmt.Errorf("failed to create clientset: %w", err)
-	}
-
 	ctx, cancel := context.WithCancel(context.Background())
 	defer cancel()
 
-	lister, err := instrumentation.NewLister(ctx, clientset, opts.DeviceInjectionCallbacks)
+	lister, err := instrumentation.NewLister(ctx, opts.DeviceInjectionCallbacks)
 	if err != nil {
 		return fmt.Errorf("failed to create device manager lister: %w", err)
 	}
---FILE---
@@ -22,3 +22,4 @@ spec:
       - "{{ODIGOS_AGENTS_DIR}}/java"
     k8sAttrsViaEnvVars: true
     device: 'instrumentation.odigos.io/generic'
+    ldPreloadInjectionSupported: true
---FILE---
@@ -23,3 +23,4 @@ spec:
       - "{{ODIGOS_AGENTS_DIR}}/opentelemetry-node"
     device: 'instrumentation.odigos.io/generic'
     k8sAttrsViaEnvVars: true
+    ldPreloadInjectionSupported: true
---FILE---
@@ -25,3 +25,4 @@ spec:
       - "{{ODIGOS_AGENTS_DIR}}/python"
     device: 'instrumentation.odigos.io/generic'
     k8sAttrsViaEnvVars: true
+    ldPreloadInjectionSupported: true
---FILE---
@@ -1103,6 +1103,24 @@ Keys are parameter names (like &quot;libc&quot;) and values are the value to use
 </tr>
 <tr>
 <td>
+<code>agentInjectionMethod</code> <B>[Required]</B>
+</td>
+<td>
+<a href="https://pkg.go.dev/github.com/odigos-io/odigos/common#EnvInjectionMethod"><code>common.EnvInjectionMethod</code></a>
+</td>
+<td>
+   <p>this value is calculated (at the moment) based on the config, runtime inspection and the user defined overrides.
+This field carries the following semantics:</p>
+<ul>
+<li>nil: do not inject any &quot;append variables&quot; (PYTHONPATH, NODE_OPTIONS, etc.) at all.</li>
+<li>&quot;loader&quot;: inject the LD_PRELOAD env var to the pod manifest which will trigger the odigos loader.</li>
+<li>&quot;pod-manifest&quot;: inject the runtime specific agent loading env vars (e.g PYTHONPATH, NODE_OPTIONS) to the pod manifest as specified in the distro manifest.</li>
+<li>&quot;loader-fallback-to-pod-manifest&quot;: use &quot;pod-manifest&quot;. it means we tried LD_PRELOAD and it failed, so we falled-back to the pod manifest.</li>
+</ul>
+</td>
+</tr>
+<tr>
+<td>
 <code>traces</code> <B>[Required]</B>
 </td>
 <td>
---FILE---
@@ -162,12 +162,6 @@ Below are the Roles used by Odigos components. These Roles are only scoped to th
 | \* | events | \* | create<br />patch |
 | coordination.k8s.io | leases | \* | get<br />list<br />watch<br />create<br />update<br />patch<br />delete |
 
-### odiglet
-
-| APIGroups | Resources | Resource Names | Verbs |
-|---|---|---|---|
-| odigos.io | collectorsgroups<br />collectorsgroups/status | \* | get<br />list<br />watch |
-
 ### odigos-scheduler
 
 | APIGroups | Resources | Resource Names | Verbs |
---FILE---
@@ -8,6 +8,5 @@
   "trailingComma": "all",
   "bracketSpacing": true,
   "bracketSameLine": false,
-  "arrowParens": "always",
-  "parser": "typescript"
+  "arrowParens": "always"
 }
\ No newline at end of file
---FILE---
@@ -3,12 +3,12 @@ import { useRouter } from 'next/navigation';
 import { ROUTES } from '@/utils';
 import { safeJsonParse } from '@odigos/ui-kit/functions';
 import { ArrowIcon, OdigosLogoText } from '@odigos/ui-kit/icons';
+import { DEFAULT_DATA_STREAM_NAME } from '@odigos/ui-kit/constants';
 import { Destination, DestinationFormData } from '@odigos/ui-kit/types';
 import { useDataStreamStore, useSetupStore } from '@odigos/ui-kit/store';
 import { useDataStreamsCRUD, useDestinationCRUD, useSourceCRUD } from '@/hooks';
 import { Header, NavigationButtons, NavigationButtonsProps, Text } from '@odigos/ui-kit/components';
 import { type DataStreamSelectionFormRef, ToggleDarkMode, type SourceSelectionFormRef } from '@odigos/ui-kit/containers';
-import { DEFAULT_DATA_STREAM_NAME } from '@odigos/ui-kit/constants';
 
 interface SetupHeaderProps {
   step: number;
---FILE---
@@ -14,7 +14,7 @@
   "dependencies": {
     "@apollo/client": "^3.13.8",
     "@apollo/experimental-nextjs-app-support": "^0.12.2",
-    "@odigos/ui-kit": "^0.0.57",
+    "@odigos/ui-kit": "^0.0.58",
     "graphql": "^16.11.0",
     "next": "15.4.1",
     "react": "19.1.0",
@@ -28,7 +28,7 @@
     "@types/react": "19.1.8",
     "@types/react-dom": "19.1.6",
     "autoprefixer": "^10.4.21",
-    "cypress": "^14.5.1",
+    "cypress": "^14.5.2",
     "eslint": "9.31.0",
     "eslint-config-next": "15.4.1",
     "postcss": "^8.5.6",
---FILE---
@@ -443,10 +443,10 @@
   resolved "https://registry.yarnpkg.com/@nolyfill/is-core-module/-/is-core-module-1.0.39.tgz#3dc35ba0f1e66b403c00b39344f870298ebb1c8e"
   integrity sha512-nn5ozdjYQpUCZlWGuxcJY/KpxkWQs4DcbMCmKojjyrYDEAGy4Ce19NN4v5MduafTwJlbKc99UA8YhSVqq9yPZA==
 
-"@odigos/ui-kit@^0.0.57":
-  version "0.0.57"
-  resolved "https://registry.yarnpkg.com/@odigos/ui-kit/-/ui-kit-0.0.57.tgz#d8356740662ed71c3c3abc8970453a4165548474"
-  integrity sha512-em2SppDOCUKIb8sijXgK2hBlL4GHcCt1H6eef6CafusJKApLCnL6hJTOBG2xWalrUmJUB+bLEq+wdYygSFbl4w==
+"@odigos/ui-kit@^0.0.58":
+  version "0.0.58"
+  resolved "https://registry.yarnpkg.com/@odigos/ui-kit/-/ui-kit-0.0.58.tgz#58843b501b14912800d29f2e72456963817d39b9"
+  integrity sha512-FKz3YRBC+g9RsOfBwrhNYUOo/c2k/VkH2Ss4TzLube2G/kC/cNP9Fs/oqA4C7OJ9KR784hMAiL5+XedMYe7D+g==
   dependencies:
     "@xyflow/react" "^12.8.2"
     javascript-time-ago "^2.5.11"
@@ -1352,10 +1352,10 @@ csstype@3.1.3, csstype@^3.0.2:
   resolved "https://registry.yarnpkg.com/csstype/-/csstype-3.1.3.tgz#d80ff294d114fb0e6ac500fbf85b60137d7eff81"
   integrity sha512-M1uQkMl8rQK/szD0LNhtqxIPLpimGm8sOBwU7lLnCpSbTyY3yeU1Vc7l4KT5zT4s/yOxHH5O7tIuuLOCnLADRw==
 
-cypress@^14.5.1:
-  version "14.5.1"
-  resolved "https://registry.yarnpkg.com/cypress/-/cypress-14.5.1.tgz#0af3f2ce7beb82f8d88a8a3cb7d8e40326114ce2"
-  integrity sha512-vYBeZKW3UAtxwv5mFuSlOBCYhyO0H86TeDKRJ7TgARyHiREIaiDjeHtqjzrXRFrdz9KnNavqlm+z+hklC7v8XQ==
+cypress@^14.5.2:
+  version "14.5.2"
+  resolved "https://registry.yarnpkg.com/cypress/-/cypress-14.5.2.tgz#b45563bf9a96b815ab6e5d028b49ce0b0fe80cb2"
+  integrity sha512-O4E4CEBqDHLDrJD/dfStHPcM+8qFgVVZ89Li7xDU0yL/JxO/V0PEcfF2I8aGa7uA2MGNLkNUAnghPM83UcHOJw==
   dependencies:
     "@cypress/request" "^3.0.8"
     "@cypress/xvfb" "^1.2.4"
---FILE---
@@ -93,6 +93,19 @@ spec:
                       - RuntimeDetailsUnavailable
                       - CrashLoopBackOff
                       type: string
+                    agentInjectionMethod:
+                      description: |-
+                        this value is calculated (at the moment) based on the config, runtime inspection and the user defined overrides.
+                        This field carries the following semantics:
+                        - nil: do not inject any "append variables" (PYTHONPATH, NODE_OPTIONS, etc.) at all.
+                        - "loader": inject the LD_PRELOAD env var to the pod manifest which will trigger the odigos loader.
+                        - "pod-manifest": inject the runtime specific agent loading env vars (e.g PYTHONPATH, NODE_OPTIONS) to the pod manifest as specified in the distro manifest.
+                        - "loader-fallback-to-pod-manifest": use "pod-manifest". it means we tried LD_PRELOAD and it failed, so we falled-back to the pod manifest.
+                      enum:
+                      - loader
+                      - pod-manifest
+                      - loader-fallback-to-pod-manifest
+                      type: string
                     containerName:
                       description: The name of the container to which this configuration
                         applies.
---FILE---
@@ -1,17 +0,0 @@
-apiVersion: rbac.authorization.k8s.io/v1
-kind: Role
-metadata:
-  name: odiglet
-  namespace: '{{ .Release.Namespace }}'
-  labels:
-    odigos.io/system-object: "true"
-rules:
-  - apiGroups:
-      - odigos.io
-    resources:
-      - collectorsgroups
-      - collectorsgroups/status
-    verbs:
-      - get
-      - list
-      - watch
---FILE---
@@ -265,10 +265,11 @@ func (p *PodsWebhook) injectOdigosToContainer(containerConfig *odigosv1.Containe
 			}
 
 			// if loader is enabled, mount the loader directory
-			if config.AgentEnvVarsInjectionMethod != nil &&
+			if config.AgentEnvVarsInjectionMethod != nil && distroMetadata.RuntimeAgent.LdPreloadInjectionSupported &&
 				(*config.AgentEnvVarsInjectionMethod == common.LoaderFallbackToPodManifestInjectionMethod ||
 					*config.AgentEnvVarsInjectionMethod == common.LoaderEnvInjectionMethod) {
 				podswebhook.MountDirectory(podContainerSpec, filepath.Join(k8sconsts.OdigosAgentsDirectory, consts.OdigosLoaderDirName))
+				volumeMounted = true
 			}
 		}
 		if distroMetadata.RuntimeAgent.K8sAttrsViaEnvVars {
---FILE---
@@ -14,6 +14,7 @@ import (
 	"github.com/odigos-io/odigos/common"
 	commonconsts "github.com/odigos-io/odigos/common/consts"
 	"github.com/odigos-io/odigos/distros"
+	"github.com/odigos-io/odigos/distros/distro"
 	distroTypes "github.com/odigos-io/odigos/distros/distro"
 	"github.com/odigos-io/odigos/instrumentor/controllers/agentenabled/rollout"
 	"github.com/odigos-io/odigos/k8sutils/pkg/utils"
@@ -295,6 +296,115 @@ func getEnvVarFromRuntimeDetails(runtimeDetails *odigosv1.RuntimeDetailsByContai
 	return "", false
 }
 
+// will check if loader injection is supported based on the runtime inspection.
+// loader is only allowed if:
+// - LD_PRELOAD is not used in the container for some other purpose (other agent)
+// - container is not running in secure execution mode
+//
+// returns "nil" on success, and a container agent config with reason and message if not supported.
+func isLoaderInjectionSupportedByRuntimeDetails(containerName string, runtimeDetails *odigosv1.RuntimeDetailsByContainer) *odigosv1.ContainerAgentConfig {
+	// check for conditions to inject ldpreload when it is the only method configured.
+	secureExecution := runtimeDetails.SecureExecutionMode == nil || *runtimeDetails.SecureExecutionMode
+	if secureExecution {
+		return &odigosv1.ContainerAgentConfig{
+			ContainerName:       containerName,
+			AgentEnabled:        false,
+			AgentEnabledReason:  odigosv1.AgentEnabledReasonInjectionConflict,
+			AgentEnabledMessage: "container is running in secure execution mode and injection method is set to 'loader'",
+		}
+	}
+
+	odigosLoaderPath := filepath.Join(k8sconsts.OdigosAgentsDirectory, commonconsts.OdigosLoaderDirName, commonconsts.OdigosLoaderName)
+	ldPreloadVal, ldPreloadFoundInInspection := getEnvVarFromRuntimeDetails(runtimeDetails, commonconsts.LdPreloadEnvVarName)
+	ldPreloadUnsetOrExpected := !ldPreloadFoundInInspection || strings.Contains(ldPreloadVal, odigosLoaderPath)
+	if !ldPreloadUnsetOrExpected {
+		return &odigosv1.ContainerAgentConfig{
+			ContainerName:       containerName,
+			AgentEnabled:        false,
+			AgentEnabledReason:  odigosv1.AgentEnabledReasonInjectionConflict,
+			AgentEnabledMessage: "container is already using LD_PRELOAD env var, and injection method is set to 'loader'. current value: " + ldPreloadVal,
+		}
+	}
+
+	return nil
+}
+
+// Will calculate the env injection method for the container based on the relevant parameters.
+// returned paramters are:
+// - the env injection method to use for this container (may be nil if no injection should take place)
+// - a container agent config to signal any failures in using the loader in these conditions.
+//
+// second returned value acts as an "error" value, user should first check if it's not nil and handle any errors accordingly.
+func getEnvInjectionMethod(
+	containerName string,
+	effectiveConfig *common.OdigosConfiguration,
+	runtimeDetails *odigosv1.RuntimeDetailsByContainer,
+	distro *distro.OtelDistro,
+) (*common.EnvInjectionMethod, *odigosv1.ContainerAgentConfig) {
+
+	if effectiveConfig.AgentEnvVarsInjectionMethod == nil {
+		// this should never happen, as the config is reconciled with default value.
+		// it is only here as a safety net.
+		return nil, &odigosv1.ContainerAgentConfig{
+			ContainerName:       containerName,
+			AgentEnabled:        false,
+			AgentEnabledReason:  odigosv1.AgentEnabledReasonInjectionConflict,
+			AgentEnabledMessage: "no injection method configured for odigos agent",
+		}
+	}
+
+	// If we should try loader, check for this first
+	distroSupportsLoader := distro.RuntimeAgent != nil && distro.RuntimeAgent.LdPreloadInjectionSupported
+	loaderRequested := (*effectiveConfig.AgentEnvVarsInjectionMethod == common.LoaderEnvInjectionMethod || *effectiveConfig.AgentEnvVarsInjectionMethod == common.LoaderFallbackToPodManifestInjectionMethod)
+
+	if distroSupportsLoader && loaderRequested {
+		err := isLoaderInjectionSupportedByRuntimeDetails(containerName, runtimeDetails)
+		if err != nil {
+			// loader is requested by config and distro, but not supported by the runtime details.
+			if *effectiveConfig.AgentEnvVarsInjectionMethod == common.LoaderEnvInjectionMethod {
+				// config requires us to use loader when it is supported by distro,
+				// thus we can't use it and need fail the injection.
+				return nil, err
+			} // else - we will not return and continue to the next injection method.
+		} else {
+			// loader is requested by config and distro, and supported by the runtime details.
+			// thus, we can use the loader injection method in webhook.
+			loaderInjectionMethod := common.LoaderEnvInjectionMethod
+			return &loaderInjectionMethod, nil
+		}
+	}
+
+	// at this point, we know that if loader is requested supported, or required and not supported,
+	// the function has already returned.
+	// everything else from this point onwards is for using pod manifest injection.
+
+	distroHasAppendEnvVar := len(distro.EnvironmentVariables.AppendOdigosVariables) > 0
+	if !distroHasAppendEnvVar {
+		// this is a common case, where a distro doesn't support nor loader or append env var injection.
+		// at the time of writing, this is golang, dotnet, php, ruby.
+		// for those we don't mark env injection as nil to denote "no injection"
+		// and return err as nil to denote "no error".
+		return nil, nil
+	}
+
+	// at this point we know there are "append env vars" and that they should be used.
+	// we return the injection method accordingly.
+	if loaderRequested {
+		// loader is requested by config, but we falled-back to pod-maifest.
+		// return the 'loader-fallback-to-pod-manifest' to indicate that we tried loader and fallbacked to using pod-manifest.
+		// webhook should interpret this as "use pod-manifest injection method".
+		// ui and describe can enhance to show reason why use pod-manifest.
+		manifestInjectionMethod := common.LoaderFallbackToPodManifestInjectionMethod
+		return &manifestInjectionMethod, nil
+	} else {
+		// return the pod-manifest injection method to signal that:
+		// - this is what pod webhook should use to inject the agent.
+		// - this is the value configured by the user in the config.
+		manifestInjectionMethod := common.PodManifestEnvInjectionMethod
+		return &manifestInjectionMethod, nil
+	}
+}
+
 func calculateContainerInstrumentationConfig(containerName string,
 	effectiveConfig *common.OdigosConfiguration,
 	runtimeDetails *odigosv1.RuntimeDetailsByContainer,
@@ -378,6 +488,13 @@ func calculateContainerInstrumentationConfig(containerName string,
 		}
 	}
 
+	envInjectionMethod, unsupportedDetails := getEnvInjectionMethod(containerName, effectiveConfig, runtimeDetails, distro)
+	if unsupportedDetails != nil {
+		// if we have a container agent config with reason and message, we return it.
+		// this is a failure to inject the agent, and we should not proceed with other checks.
+		return *unsupportedDetails
+	}
+
 	// if no signals are enabled, we don't need to inject the agent.
 	// based on the rules, we can have a case where no signals are enabled for specific container.
 	// TODO: check if this distro supports no signals enabled (instead of checking for any signal)
@@ -390,37 +507,6 @@ func calculateContainerInstrumentationConfig(containerName string,
 		}
 	}
 
-	// check for injection method based on the distro and runtime details
-	containsAppendEnvVar := len(distro.EnvironmentVariables.AppendOdigosVariables) > 0
-	ldPreloadInjectionSupported := distro.RuntimeAgent != nil && distro.RuntimeAgent.LdPreloadInjectionSupported
-	if containsAppendEnvVar && ldPreloadInjectionSupported &&
-		(effectiveConfig.AgentEnvVarsInjectionMethod != nil && *effectiveConfig.AgentEnvVarsInjectionMethod == common.LoaderEnvInjectionMethod) {
-
-		// check for conditions to inject ldpreload when it is the only method configured.
-		secureExecution := runtimeDetails.SecureExecutionMode == nil || *runtimeDetails.SecureExecutionMode
-		if secureExecution {
-			return odigosv1.ContainerAgentConfig{
-				ContainerName:       containerName,
-				AgentEnabled:        false,
-				AgentEnabledReason:  odigosv1.AgentEnabledReasonInjectionConflict,
-				AgentEnabledMessage: "container is running in secure execution mode and injection method is set to 'loader'",
-			}
-		}
-
-		// check if the LD_PRELOAD env var is not already present in the manifest and the runtime details env var is not set or set to the odigos loader path.
-		odigosLoaderPath := filepath.Join(k8sconsts.OdigosAgentsDirectory, commonconsts.OdigosLoaderDirName, commonconsts.OdigosLoaderName)
-		ldPreloadValue, foundInInspection := getEnvVarFromRuntimeDetails(runtimeDetails, "LD_PRELOAD")
-		ldPreloadUnsetOrExpected := !foundInInspection || strings.Contains(ldPreloadValue, odigosLoaderPath)
-		if !ldPreloadUnsetOrExpected {
-			return odigosv1.ContainerAgentConfig{
-				ContainerName:       containerName,
-				AgentEnabled:        false,
-				AgentEnabledReason:  odigosv1.AgentEnabledReasonInjectionConflict,
-				AgentEnabledMessage: "container is already using LD_PRELOAD env var, and injection method is set to 'loader'. current value: " + ldPreloadValue,
-			}
-		}
-	}
-
 	// check if the runtime version is in supported range if it is provided
 	if runtimeDetails.RuntimeVersion != "" && len(distro.RuntimeEnvironments) == 1 {
 		constraint, err := version.NewConstraint(distro.RuntimeEnvironments[0].SupportedVersions)
@@ -533,6 +619,7 @@ func calculateContainerInstrumentationConfig(containerName string,
 				AgentEnabledMessage: fmt.Sprintf("we are operating alongside the %s, which is not the recommended configuration. We suggest disabling the %s for optimal performance.", runtimeDetails.OtherAgent.Name, runtimeDetails.OtherAgent.Name),
 				OtelDistroName:      distroName,
 				DistroParams:        distroParameters,
+				EnvInjectionMethod:  envInjectionMethod,
 				Traces:              tracesConfig,
 				Metrics:             metricsConfig,
 				Logs:                logsConfig,
@@ -541,13 +628,14 @@ func calculateContainerInstrumentationConfig(containerName string,
 	}
 
 	return odigosv1.ContainerAgentConfig{
-		ContainerName:  containerName,
-		AgentEnabled:   true,
-		OtelDistroName: distroName,
-		DistroParams:   distroParameters,
-		Traces:         tracesConfig,
-		Metrics:        metricsConfig,
-		Logs:           logsConfig,
+		ContainerName:      containerName,
+		AgentEnabled:       true,
+		OtelDistroName:     distroName,
+		DistroParams:       distroParameters,
+		EnvInjectionMethod: envInjectionMethod,
+		Traces:             tracesConfig,
+		Metrics:            metricsConfig,
+		Logs:               logsConfig,
 	}
 
 }
---FILE---
@@ -52,8 +52,6 @@ func CreateManager(instrumentationMgrOpts ebpf.InstrumentationManagerOptions) (c
 	log.Logger.V(0).Info("Starting reconcileres for runtime details")
 	ctrl.SetLogger(log.Logger)
 
-	odigosNs := env.Current.Namespace
-	nsSelector := client.InNamespace(odigosNs).AsSelector()
 	currentNodeSelector := fields.OneTermEqualSelector("spec.nodeName", env.Current.NodeName)
 
 	metricsBindAddress := "0"
@@ -73,9 +71,6 @@ func CreateManager(instrumentationMgrOpts ebpf.InstrumentationManagerOptions) (c
 				&corev1.Pod{}: {
 					Field: currentNodeSelector,
 				},
-				&odigosv1.CollectorsGroup{}: { // Used by OpAMP server to figure out which signals are collected
-					Field: nsSelector,
-				},
 			},
 		},
 		Metrics: metricsserver.Options{
---FILE---
@@ -3,7 +3,7 @@
 # To re-generate a bundle for another specific version without changing the standard setup, you can:
 # - use the VERSION as arg of the bundle target (e.g make bundle VERSION=0.0.2)
 # - use environment variables to overwrite this value (e.g export VERSION=0.0.2)
-VERSION ?= 1.0.205
+VERSION ?= 1.0.206
 
 # CHANNELS define the bundle channels used in the bundle.
 # Add a new line here if you would like to change its default config. (E.g CHANNELS = "candidate,fast,stable")
---FILE---
@@ -1,6 +0,0 @@
-apiVersion: v1
-data:
-  ODIGOS_VERSION: 1.0.205
-kind: ConfigMap
-metadata:
-  name: odigos-operator-odigos-version-8d6c8998d9
---FILE---
@@ -0,0 +1,6 @@
+apiVersion: v1
+data:
+  ODIGOS_VERSION: 1.0.206
+kind: ConfigMap
+metadata:
+  name: odigos-operator-odigos-version-f982d26dtt
---FILE---
@@ -19,8 +19,8 @@ metadata:
       ]
     capabilities: Basic Install
     categories: Logging & Tracing
-    containerImage: registry.connect.redhat.com/odigos/odigos-certified-operator-ubi9@sha256:a90a969dda387d05687d0ab7c65ab49d52feee4055895c7a0d5ed1f3b6cf894f
-    createdAt: "2025-07-03T18:43:07Z"
+    containerImage: registry.connect.redhat.com/odigos/odigos-certified-operator-ubi9@sha256:1826316c1e0f23833745654fdca52a2737c9e454f93ce38de2f4981e4d81f5c2
+    createdAt: "2025-07-09T15:00:38Z"
     description: Odigos enables automatic distributed tracing with OpenTelemetry and eBPF.
     features.operators.openshift.io/disconnected: "false"
     features.operators.openshift.io/fips-compliant: "true"
@@ -34,7 +34,7 @@ metadata:
     operators.operatorframework.io/builder: operator-sdk-v1.39.1
     operators.operatorframework.io/project_layout: go.kubebuilder.io/v4
     support: Odigos
-  name: odigos-operator.v1.0.205
+  name: odigos-operator.v1.0.206
   namespace: odigos-operator-system
 spec:
   apiservicedefinitions: {}
@@ -471,24 +471,24 @@ spec:
                         valueFrom:
                           configMapKeyRef:
                             key: ODIGOS_VERSION
-                            name: odigos-operator-odigos-version-8d6c8998d9
+                            name: odigos-operator-odigos-version-f982d26dtt
                       - name: RELATED_IMAGE_AUTOSCALER
-                        value: registry.connect.redhat.com/odigos/odigos-autoscaler-ubi9@sha256:dd582bdf80e3741b31d99b7263bb5f208687243098b1bf41ace7a5ab744c8dba
+                        value: registry.connect.redhat.com/odigos/odigos-autoscaler-ubi9@sha256:876be3b3e4784de3a8b78331db51d7a4b594db45c14137dae759ea137ea608db
                       - name: RELATED_IMAGE_COLLECTOR
-                        value: registry.connect.redhat.com/odigos/odigos-collector-ubi9@sha256:5c423e07a3198203417a2fbe8dbe7cc64c92ef1d578f47b50bbb28fe4b8cd066
+                        value: registry.connect.redhat.com/odigos/odigos-collector-ubi9@sha256:4dfc4bcb9c11025f0d0486299805ccc6fb7475c89fc3de587eb5e3a14ad6c17c
                       - name: RELATED_IMAGE_FRONTEND
-                        value: registry.connect.redhat.com/odigos/odigos-ui-ubi9@sha256:f70557fe92bb6f2bf733eb758512c20acfc6a4221ebeca1317f82277d4e87efb
+                        value: registry.connect.redhat.com/odigos/odigos-ui-ubi9@sha256:99478beea0da5d71ca9f704e20b0c5329569ad71853aaf5420c492c07fe3cb73
                       - name: RELATED_IMAGE_INSTRUMENTOR
-                        value: registry.connect.redhat.com/odigos/odigos-instrumentor-ubi9@sha256:39f30eaf3d975615594df09ada52203b5e3bdf224092b981ed5365b3a248fc6c
+                        value: registry.connect.redhat.com/odigos/odigos-instrumentor-ubi9@sha256:a20d214e31644bc13d1fffc8468603d817a61f1def57d09736720d01a5d7285b
                       - name: RELATED_IMAGE_ENTERPRISE_INSTRUMENTOR
-                        value: registry.connect.redhat.com/odigos/odigos-enterprise-instrumentor-ubi9@sha256:0ca99e160828ef89739eee9e11da559119a78e89e9b30640474a61a7873fa870
+                        value: registry.connect.redhat.com/odigos/odigos-enterprise-instrumentor-ubi9@sha256:01e233148f512fa1822a8bf97aa6780a3738b06c7d57eff79f714de130712033
                       - name: RELATED_IMAGE_ODIGLET
-                        value: registry.connect.redhat.com/odigos/odigos-odiglet-ubi9@sha256:5fe9d8b5799216d18862cb6cc0d3da6268c722cd5817aeb4022ed1b4a924ac02
+                        value: registry.connect.redhat.com/odigos/odigos-odiglet-ubi9@sha256:2c214d405eb84c095f296f071911e66947f6aea32284cd8db63d66d48089aed8
                       - name: RELATED_IMAGE_ENTERPRISE_ODIGLET
-                        value: registry.connect.redhat.com/odigos/odigos-enterprise-odiglet-ubi9@sha256:f460cb44d3cc9d2bc625e45f6a8b64d635aa8d2a17f91d827a98aa90a92e1377
+                        value: registry.connect.redhat.com/odigos/odigos-enterprise-odiglet-ubi9@sha256:34ce58dddff8aa978b6ce075b0aa8421efe7ed6ff8c9c2b78607532950a0b5d6
                       - name: RELATED_IMAGE_SCHEDULER
-                        value: registry.connect.redhat.com/odigos/odigos-scheduler-ubi9@sha256:6c292b186a4c798e320ce31585235cb6b58bcb9d7663fc7adfe1306e84e859d9
-                    image: registry.connect.redhat.com/odigos/odigos-certified-operator-ubi9@sha256:a90a969dda387d05687d0ab7c65ab49d52feee4055895c7a0d5ed1f3b6cf894f
+                        value: registry.connect.redhat.com/odigos/odigos-scheduler-ubi9@sha256:fa02ba4ef7cdbc127bf04a2e200de56ff75d6b18c33a48b80dd036a28a59a8f8
+                    image: registry.connect.redhat.com/odigos/odigos-certified-operator-ubi9@sha256:1826316c1e0f23833745654fdca52a2737c9e454f93ce38de2f4981e4d81f5c2
                     livenessProbe:
                       httpGet:
                         path: /healthz
@@ -591,28 +591,28 @@ spec:
     name: Odigos
     url: https://odigos.io
   relatedImages:
-    - image: registry.connect.redhat.com/odigos/odigos-instrumentor-ubi9@sha256:39f30eaf3d975615594df09ada52203b5e3bdf224092b981ed5365b3a248fc6c
+    - image: registry.connect.redhat.com/odigos/odigos-autoscaler-ubi9@sha256:876be3b3e4784de3a8b78331db51d7a4b594db45c14137dae759ea137ea608db
+      name: autoscaler
+    - image: registry.connect.redhat.com/odigos/odigos-collector-ubi9@sha256:4dfc4bcb9c11025f0d0486299805ccc6fb7475c89fc3de587eb5e3a14ad6c17c
+      name: collector
+    - image: registry.connect.redhat.com/odigos/odigos-instrumentor-ubi9@sha256:a20d214e31644bc13d1fffc8468603d817a61f1def57d09736720d01a5d7285b
       name: instrumentor
-    - image: registry.connect.redhat.com/odigos/odigos-enterprise-instrumentor-ubi9@sha256:0ca99e160828ef89739eee9e11da559119a78e89e9b30640474a61a7873fa870
+    - image: registry.connect.redhat.com/odigos/odigos-enterprise-instrumentor-ubi9@sha256:01e233148f512fa1822a8bf97aa6780a3738b06c7d57eff79f714de130712033
       name: enterprise-instrumentor
-    - image: registry.connect.redhat.com/odigos/odigos-odiglet-ubi9@sha256:5fe9d8b5799216d18862cb6cc0d3da6268c722cd5817aeb4022ed1b4a924ac02
-      name: odiglet
-    - image: registry.connect.redhat.com/odigos/odigos-enterprise-odiglet-ubi9@sha256:f460cb44d3cc9d2bc625e45f6a8b64d635aa8d2a17f91d827a98aa90a92e1377
+    - image: registry.connect.redhat.com/odigos/odigos-enterprise-odiglet-ubi9@sha256:34ce58dddff8aa978b6ce075b0aa8421efe7ed6ff8c9c2b78607532950a0b5d6
       name: enterprise-odiglet
-    - image: registry.connect.redhat.com/odigos/odigos-scheduler-ubi9@sha256:6c292b186a4c798e320ce31585235cb6b58bcb9d7663fc7adfe1306e84e859d9
+    - image: registry.connect.redhat.com/odigos/odigos-scheduler-ubi9@sha256:fa02ba4ef7cdbc127bf04a2e200de56ff75d6b18c33a48b80dd036a28a59a8f8
       name: scheduler
-    - image: registry.connect.redhat.com/odigos/odigos-certified-operator-ubi9@sha256:a90a969dda387d05687d0ab7c65ab49d52feee4055895c7a0d5ed1f3b6cf894f
+    - image: registry.connect.redhat.com/odigos/odigos-certified-operator-ubi9@sha256:1826316c1e0f23833745654fdca52a2737c9e454f93ce38de2f4981e4d81f5c2
       name: manager
-    - image: registry.connect.redhat.com/odigos/odigos-ui-ubi9@sha256:f70557fe92bb6f2bf733eb758512c20acfc6a4221ebeca1317f82277d4e87efb
+    - image: registry.connect.redhat.com/odigos/odigos-enterprise-odiglet-ubi9@sha256:34ce58dddff8aa978b6ce075b0aa8421efe7ed6ff8c9c2b78607532950a0b5d6
+      name: enterprise_odiglet
+    - image: registry.connect.redhat.com/odigos/odigos-ui-ubi9@sha256:99478beea0da5d71ca9f704e20b0c5329569ad71853aaf5420c492c07fe3cb73
       name: frontend
-    - image: registry.connect.redhat.com/odigos/odigos-enterprise-instrumentor-ubi9@sha256:0ca99e160828ef89739eee9e11da559119a78e89e9b30640474a61a7873fa870
+    - image: registry.connect.redhat.com/odigos/odigos-odiglet-ubi9@sha256:2c214d405eb84c095f296f071911e66947f6aea32284cd8db63d66d48089aed8
+      name: odiglet
+    - image: registry.connect.redhat.com/odigos/odigos-enterprise-instrumentor-ubi9@sha256:01e233148f512fa1822a8bf97aa6780a3738b06c7d57eff79f714de130712033
       name: enterprise_instrumentor
-    - image: registry.connect.redhat.com/odigos/odigos-enterprise-odiglet-ubi9@sha256:f460cb44d3cc9d2bc625e45f6a8b64d635aa8d2a17f91d827a98aa90a92e1377
-      name: enterprise_odiglet
-    - image: registry.connect.redhat.com/odigos/odigos-certified-operator-ubi9@sha256:a90a969dda387d05687d0ab7c65ab49d52feee4055895c7a0d5ed1f3b6cf894f
-      name: odigos-certified-operator-ubi9-a90a969dda387d05687d0ab7c65ab49d52feee4055895c7a0d5ed1f3b6cf894f-annotation
-    - image: registry.connect.redhat.com/odigos/odigos-autoscaler-ubi9@sha256:dd582bdf80e3741b31d99b7263bb5f208687243098b1bf41ace7a5ab744c8dba
-      name: autoscaler
-    - image: registry.connect.redhat.com/odigos/odigos-collector-ubi9@sha256:5c423e07a3198203417a2fbe8dbe7cc64c92ef1d578f47b50bbb28fe4b8cd066
-      name: collector
-  version: 1.0.205
+    - image: registry.connect.redhat.com/odigos/odigos-certified-operator-ubi9@sha256:1826316c1e0f23833745654fdca52a2737c9e454f93ce38de2f4981e4d81f5c2
+      name: odigos-certified-operator-ubi9-1826316c1e0f23833745654fdca52a2737c9e454f93ce38de2f4981e4d81f5c2-annotation
+  version: 1.0.206
---FILE---
@@ -5,32 +5,32 @@ kind: Kustomization
 images:
 - name: autoscaler
   newName: registry.connect.redhat.com/odigos/odigos-autoscaler-ubi9
-  newTag: v1.0.205
+  newTag: v1.0.206
 - name: collector
   newName: registry.connect.redhat.com/odigos/odigos-collector-ubi9
-  newTag: v1.0.205
+  newTag: v1.0.206
 - name: controller
   newName: registry.connect.redhat.com/odigos/odigos-certified-operator-ubi9
-  newTag: v1.0.205
+  newTag: v1.0.206
 - name: enterprise-instrumentor
   newName: registry.connect.redhat.com/odigos/odigos-enterprise-instrumentor-ubi9
-  newTag: v1.0.205
+  newTag: v1.0.206
 - name: enterprise-odiglet
   newName: registry.connect.redhat.com/odigos/odigos-enterprise-odiglet-ubi9
-  newTag: v1.0.205
+  newTag: v1.0.206
 - name: frontend
   newName: registry.connect.redhat.com/odigos/odigos-ui-ubi9
-  newTag: v1.0.205
+  newTag: v1.0.206
 - name: instrumentor
   newName: registry.connect.redhat.com/odigos/odigos-instrumentor-ubi9
-  newTag: v1.0.205
+  newTag: v1.0.206
 - name: odiglet
   newName: registry.connect.redhat.com/odigos/odigos-odiglet-ubi9
-  newTag: v1.0.205
+  newTag: v1.0.206
 - name: scheduler
   newName: registry.connect.redhat.com/odigos/odigos-scheduler-ubi9
-  newTag: v1.0.205
+  newTag: v1.0.206
 configMapGenerator:
 - literals:
-  - ODIGOS_VERSION=1.0.205
+  - ODIGOS_VERSION=1.0.206
   name: odigos-version
---FILE---
@@ -78,21 +78,21 @@ spec:
               name: odigos-version
               key: ODIGOS_VERSION
         - name: RELATED_IMAGE_AUTOSCALER
-          value: registry.connect.redhat.com/odigos/odigos-autoscaler-ubi9:v1.0.205
+          value: registry.connect.redhat.com/odigos/odigos-autoscaler-ubi9:v1.0.206
         - name: RELATED_IMAGE_COLLECTOR
-          value: registry.connect.redhat.com/odigos/odigos-collector-ubi9:v1.0.205
+          value: registry.connect.redhat.com/odigos/odigos-collector-ubi9:v1.0.206
         - name: RELATED_IMAGE_FRONTEND
-          value: registry.connect.redhat.com/odigos/odigos-ui-ubi9:v1.0.205
+          value: registry.connect.redhat.com/odigos/odigos-ui-ubi9:v1.0.206
         - name: RELATED_IMAGE_INSTRUMENTOR
-          value: registry.connect.redhat.com/odigos/odigos-instrumentor-ubi9:v1.0.205
+          value: registry.connect.redhat.com/odigos/odigos-instrumentor-ubi9:v1.0.206
         - name: RELATED_IMAGE_ENTERPRISE_INSTRUMENTOR
-          value: registry.connect.redhat.com/odigos/odigos-enterprise-instrumentor-ubi9:v1.0.205
+          value: registry.connect.redhat.com/odigos/odigos-enterprise-instrumentor-ubi9:v1.0.206
         - name: RELATED_IMAGE_ODIGLET
-          value: registry.connect.redhat.com/odigos/odigos-odiglet-ubi9:v1.0.205
+          value: registry.connect.redhat.com/odigos/odigos-odiglet-ubi9:v1.0.206
         - name: RELATED_IMAGE_ENTERPRISE_ODIGLET
-          value: registry.connect.redhat.com/odigos/odigos-enterprise-odiglet-ubi9:v1.0.205
+          value: registry.connect.redhat.com/odigos/odigos-enterprise-odiglet-ubi9:v1.0.206
         - name: RELATED_IMAGE_SCHEDULER
-          value: registry.connect.redhat.com/odigos/odigos-scheduler-ubi9:v1.0.205
+          value: registry.connect.redhat.com/odigos/odigos-scheduler-ubi9:v1.0.206
         securityContext:
           allowPrivilegeEscalation: false
           capabilities:
---FILE---
@@ -3,10 +3,10 @@ kind: ClusterServiceVersion
 metadata:
   annotations:
     alm-examples: '[{"apiVersion":"operator.odigos.io/v1alpha1", "kind":"Odigos",
-      "metadata":{"name":"odigos","namespace":"odigos-operator-system"}, "spec":{"version":"v1.0.205"}}]'
+      "metadata":{"name":"odigos","namespace":"odigos-operator-system"}, "spec":{"version":"v1.0.206"}}]'
     capabilities: Basic Install
     categories: Logging & Tracing
-    containerImage: registry.connect.redhat.com/odigos/odigos-certified-operator-ubi9:v1.0.205
+    containerImage: registry.connect.redhat.com/odigos/odigos-certified-operator-ubi9:v1.0.206
     description: Odigos enables automatic distributed tracing with OpenTelemetry and
       eBPF.
     features.operators.openshift.io/disconnected: "false"
@@ -19,7 +19,7 @@ metadata:
     operators.openshift.io/valid-subscription: Odigos Enterprise subscription (for
       enterprise features)
     support: Odigos
-  name: odigos-operator.v1.0.205
+  name: odigos-operator.v1.0.206
   namespace: odigos-operator-system
 spec:
   apiservicedefinitions: {}
@@ -152,4 +152,4 @@ spec:
   provider:
     name: Odigos
     url: https://odigos.io
-  version: 1.0.205
+  version: 1.0.206
---FILE---
@@ -42,8 +42,7 @@ spec:
       # LD_PRELOAD is declared in the Dockerfile, hence we can't add the loader
       # in this test the user specified the env var injection to be loader only,
       # hence we assert here that nothing is added from our side.
-      (env[?name=='JAVA_TOOL_OPTIONS']): []
-      (env[?name=='LD_PRELOAD']): []
+      (env == null): true
 ---
 apiVersion: v1
 kind: Pod
@@ -93,7 +92,7 @@ spec:
   containers:
     - image: registry.odigos.io/odigos-demo-frontend:v0.1.14
       name: frontend
-      # the user defined PYTHONPATH remains unchanged
+      # the user defined JAVA_TOOL_OPTIONS remains unchanged
       # and we add the loader.
       (env[?name=='JAVA_TOOL_OPTIONS']):
        - valueFrom:
---FILE---
@@ -17,6 +17,7 @@ jobs:
           go-version: '1.24'
 
       - name: Check operator manifests are up to date
+        id: check-manifests
         run: |
           cd operator
           USE_IMAGE_DIGESTS=true make generate manifests
@@ -26,4 +27,20 @@ jobs:
             echo "::error::Please run cd operator/ && USE_IMAGE_DIGESTS=true make generate manifests"
             git diff
             exit 1
-          fi 
\ No newline at end of file
+          fi
+
+      - name: Add operator owners as reviewers if check-operator-manifests failed
+        if: failure() && steps.check-manifests.outcome == 'failure'
+        uses: actions/github-script@v7
+        with:
+          script: |
+            const fs = require('fs');
+            const ownersText = fs.readFileSync('operator/OWNERS', 'utf8');
+            const usernames = ownersText.trim().split('\n').filter(line => line.trim() !== '');
+            
+            github.rest.pulls.requestReviewers({
+              owner: context.repo.owner,
+              repo: context.repo.repo,
+              pull_number: context.issue.number,
+              reviewers: usernames
+            }); 
\ No newline at end of file
---FILE---
@@ -48,3 +48,19 @@ jobs:
             echo "::error::Component RBAC updated without corresponding permissions changed in Operator, please see https://github.com/odigos-io/odigos/tree/main/operator#permissions or apply the 'operator-rbac-approved' label to bypass this check."
             exit 1
           fi
+
+      - name: Add operator owners as reviewers if check-operator-rbac failed
+        if: failure()
+        uses: actions/github-script@v7
+        with:
+          script: |
+            const fs = require('fs');
+            const ownersText = fs.readFileSync('operator/OWNERS', 'utf8');
+            const usernames = ownersText.trim().split('\n').filter(line => line.trim() !== '');
+            
+            github.rest.pulls.requestReviewers({
+              owner: context.repo.owner,
+              repo: context.repo.repo,
+              pull_number: context.issue.number,
+              reviewers: usernames
+            });
---FILE---
@@ -0,0 +1,145 @@
+name: 'Create Release Candidate'
+
+on:
+  workflow_dispatch:
+
+jobs:
+  create-release-candidate:
+    runs-on: ubuntu-latest
+    steps:
+      - uses: actions/checkout@v4
+        with:
+          fetch-depth: 0
+
+      - name: Get latest stable version
+        id: get_version
+        run: |
+          # Get all tags and filter for stable versions (no -rc or other suffixes)
+          # Sort them and get the latest one
+          LATEST_STABLE=$(git tag -l | grep -E '^v[0-9]+\.[0-9]+\.[0-9]+$' | sort -V | tail -n 1)
+          echo "Latest stable version is: $LATEST_STABLE"
+          echo "latest_stable=$LATEST_STABLE" >> $GITHUB_OUTPUT
+
+      - name: Calculate next stable version
+        id: next_version
+        run: |
+          LATEST_STABLE=${{ steps.get_version.outputs.latest_stable }}
+          
+          # Extract version components
+          IFS='.' read -r major minor patch <<< "${LATEST_STABLE#v}"
+          
+          # Increment patch version
+          next_patch=$((patch + 1))
+          
+          # Construct next stable version
+          NEXT_STABLE="v$major.$minor.$next_patch"
+          echo "Next stable version will be: $NEXT_STABLE"
+          echo "next_stable=$NEXT_STABLE" >> $GITHUB_OUTPUT
+
+      - name: Calculate RC version
+        id: rc_version
+        run: |
+          NEXT_STABLE="${{ steps.next_version.outputs.next_stable }}"
+          
+          # Find all RC versions for the next stable version
+          RC_VERSIONS=$(git tag -l "${NEXT_STABLE}-rc*" | sort -V)
+          
+          if [ -z "$RC_VERSIONS" ]; then
+            # No RC versions exist, start with rc0
+            RC_VERSION="${NEXT_STABLE}-rc0"
+          else
+            # Get the latest RC version and increment its number
+            LATEST_RC=$(echo "$RC_VERSIONS" | tail -n 1)
+            RC_NUM=$(echo "$LATEST_RC" | grep -oE 'rc[0-9]+' | grep -oE '[0-9]+')
+            NEXT_RC_NUM=$((RC_NUM + 1))
+            RC_VERSION="${NEXT_STABLE}-rc${NEXT_RC_NUM}"
+          fi
+          
+          echo "Release candidate version will be: $RC_VERSION"
+          echo "rc_version=$RC_VERSION" >> $GITHUB_OUTPUT
+
+      - name: Create release branch if not exists
+        id: create_branch
+        run: |
+          STABLE_RELEASE_BRANCH_NAME="releases/${{ steps.next_version.outputs.next_stable }}"
+          echo "stable_release_branch_name=$STABLE_RELEASE_BRANCH_NAME" >> $GITHUB_OUTPUT
+          # Escape all regex metacharacters properly
+          ESCAPED_BRANCH_NAME=$(echo "$STABLE_RELEASE_BRANCH_NAME" | sed 's/[[\.*^$()+?{|/]/\\&/g')
+          if ! git ls-remote --heads origin $STABLE_RELEASE_BRANCH_NAME | grep -q "^[0-9a-f]*\s*refs/heads/${ESCAPED_BRANCH_NAME}$"; then
+            echo "Creating new branch $STABLE_RELEASE_BRANCH_NAME from main"
+            git checkout main
+            git pull origin main
+            git checkout -b $STABLE_RELEASE_BRANCH_NAME
+            git push origin $STABLE_RELEASE_BRANCH_NAME
+          else
+            echo "Branch $STABLE_RELEASE_BRANCH_NAME already exists"
+            # Check out the existing branch and pull latest changes
+            git checkout $STABLE_RELEASE_BRANCH_NAME
+            git pull origin $STABLE_RELEASE_BRANCH_NAME
+          fi
+
+      - name: Create or Update Pre-release PR
+        env:
+          GH_TOKEN: ${{ secrets.GITHUB_TOKEN }}
+        run: |
+          # Configure Git user identity for the workflow using the actor who triggered it
+          git config --global user.email "${{ github.actor }}@users.noreply.github.com"
+          git config --global user.name "${{ github.actor }}"
+          
+          RELEASE_BRANCH="${{ steps.create_branch.outputs.stable_release_branch_name }}"
+          PR_BRANCH="pre-releases/${{ steps.rc_version.outputs.rc_version }}"
+          PR_TITLE="Pre-release PR for ${{ steps.rc_version.outputs.rc_version }}"
+          
+          # Escape all regex metacharacters properly for branch detection
+          ESCAPED_PR_BRANCH=$(echo "$PR_BRANCH" | sed 's/[[\.*^$()+?{|/]/\\&/g')
+          
+          # Check if the PR branch already exists
+          if git ls-remote --heads origin $PR_BRANCH | grep -q "^[0-9a-f]*\s*refs/heads/${ESCAPED_PR_BRANCH}$"; then
+            echo "PR branch $PR_BRANCH already exists, updating it..."
+            
+            # Check out the existing PR branch (create local tracking branch if needed)
+            if git show-ref --verify --quiet refs/heads/$PR_BRANCH; then
+              git checkout $PR_BRANCH
+            else
+              git checkout -b $PR_BRANCH origin/$PR_BRANCH
+            fi
+            git pull origin $PR_BRANCH
+            
+            # Reset the branch to point to the current release branch head
+            git reset --hard origin/$RELEASE_BRANCH
+            
+            # Create a new commit to trigger the PR checks
+            git commit --allow-empty -m "Update pre-release for ${{ steps.rc_version.outputs.rc_version }} - $(date)"
+            git push origin $PR_BRANCH --force
+            
+            echo "Updated existing PR branch $PR_BRANCH"
+            
+            # Check if PR exists for this branch, recreate if it doesn't
+            if ! gh pr list --head $PR_BRANCH --json number --jq '.[0].number' | grep -q '[0-9]'; then
+              echo "PR for branch $PR_BRANCH doesn't exist, creating new PR..."
+              gh pr create \
+                --base $RELEASE_BRANCH \
+                --head $PR_BRANCH \
+                --title "$PR_TITLE" \
+                --body "This is an automated PR for the release candidate ${{ steps.rc_version.outputs.rc_version }}"
+            else
+              echo "PR for branch $PR_BRANCH already exists"
+            fi
+          else
+            echo "Creating new PR branch $PR_BRANCH..."
+            
+            # Create a new branch for the PR
+            git checkout $RELEASE_BRANCH
+            git checkout -b $PR_BRANCH
+            
+            # Create empty commit
+            git commit --allow-empty -m "Pre-release commit for ${{ steps.rc_version.outputs.rc_version }}"
+            git push origin $PR_BRANCH
+            
+            # Create PR
+            gh pr create \
+              --base $RELEASE_BRANCH \
+              --head $PR_BRANCH \
+              --title "$PR_TITLE" \
+              --body "This is an automated PR for the release candidate ${{ steps.rc_version.outputs.rc_version }}"
+          fi
---FILE---
@@ -74,9 +74,9 @@ jobs:
       fail-fast: false
       matrix:
         kube-version:
-          - '1.20.15'
-          - '1.23'
-          - '1.32'
+          - "1.20.15"
+          - "1.23"
+          - "1.32"
         test-scenario:
           - 'ui'
           - 'helm-chart'
@@ -88,12 +88,12 @@ jobs:
           - 'env-injection'
           - 'data-streams'
         include:
-          - kube-version: '1.20.15'
-            kind-image: 'kindest/node:v1.20.15@sha256:a32bf55309294120616886b5338f95dd98a2f7231519c7dedcec32ba29699394'
-          - kube-version: '1.23'
-            kind-image: 'kindest/node:v1.23.17@sha256:14d0a9a892b943866d7e6be119a06871291c517d279aedb816a4b4bc0ec0a5b3'
-          - kube-version: '1.32'
-            kind-image: 'kindest/node:v1.32.0@sha256:2458b423d635d7b01637cac2d6de7e1c1dca1148a2ba2e90975e214ca849e7cb'
+          - kube-version: "1.20.15"
+            kind-image: "kindest/node:v1.20.15@sha256:a32bf55309294120616886b5338f95dd98a2f7231519c7dedcec32ba29699394"
+          - kube-version: "1.23"
+            kind-image: "kindest/node:v1.23.17@sha256:14d0a9a892b943866d7e6be119a06871291c517d279aedb816a4b4bc0ec0a5b3"
+          - kube-version: "1.32"
+            kind-image: "kindest/node:v1.32.0@sha256:2458b423d635d7b01637cac2d6de7e1c1dca1148a2ba2e90975e214ca849e7cb"
     steps:
       - name: Checkout
         uses: actions/checkout@v4
@@ -110,14 +110,15 @@ jobs:
         uses: helm/kind-action@v1.12.0
         with:
           node_image: ${{ matrix.kind-image }}
-          version: 'v0.25.0'
+          version: "v0.25.0"
           cluster_name: kind
           config: tests/common/apply/kind-config.yaml
 
       - name: Download Odigos Images
         uses: actions/download-artifact@v4
         with:
           name: odigos-images
+        timeout-minutes: 5
 
       - name: Load Odigos Images to Kind Cluster
         run: |
@@ -128,7 +129,10 @@ jobs:
         uses: actions/download-artifact@v4
         with:
           name: odigos-cli
-      - run: |
+        timeout-minutes: 1
+
+      - name: Move CLI binary & set permissions
+        run: |
           mv odigos cli/odigos
           chmod +x cli/odigos
 
---FILE---
@@ -0,0 +1,67 @@
+name: full odigos build
+
+on:
+  pull_request:
+    branches:
+      - 'releases/**'
+    types:
+      - opened
+      - synchronize
+      - reopened
+
+jobs:
+  build-all-services:
+    name: build-all-services
+    strategy:
+      matrix:
+        service: [autoscaler, scheduler, instrumentor, odigos-collector, odiglet, frontend, operator]
+        dockerfile_variant: [Dockerfile, Dockerfile.rhel]
+        include:
+          - service: autoscaler
+            dockerfile_path: .
+            build-args: SERVICE_NAME=autoscaler
+          - service: scheduler
+            dockerfile_path: .
+            build-args: SERVICE_NAME=scheduler
+          - service: instrumentor
+            dockerfile_path: .
+            build-args: SERVICE_NAME=instrumentor
+          - service: odigos-collector
+            dockerfile_path: collector
+          - service: odiglet
+            dockerfile_path: odiglet
+          - service: frontend
+            dockerfile_path: frontend
+          - service: operator
+            dockerfile_path: operator
+    runs-on: ubuntu-latest
+    steps:
+      - uses: actions/checkout@v4
+      - name: Set up Docker Buildx
+        uses: docker/setup-buildx-action@v3
+      - name: Set up QEMU
+        uses: docker/setup-qemu-action@v3
+      - name: Build ${{ matrix.service }} Image
+        uses: docker/build-push-action@v6
+        with:
+          platforms: linux/amd64,linux/arm64
+          push: false
+          tags: ${{ matrix.service }}:pr-${{ github.event.number }}
+          provenance: false
+          file: ${{ matrix.dockerfile_path }}/${{ matrix.dockerfile_variant }}
+          context: .
+          build-args: ${{ matrix.build-args }}
+
+  build-cli:
+    runs-on: ubuntu-latest
+    steps:
+      - uses: actions/checkout@v4
+      - name: Set up Go
+        uses: actions/setup-go@v5
+        with:
+          go-version: '1.24.0'
+      - name: Set up Goreleaser
+        uses: goreleaser/goreleaser-action@v6
+        with:
+          version: latest
+          args: build --snapshot --clean
---FILE---
@@ -0,0 +1,15 @@
+name: PR Policy
+
+permissions:
+  contents: read
+  pull-requests: read
+  statuses: write
+
+on:
+  pull_request:
+    types: [opened, edited, synchronize, reopened]
+
+jobs:
+  require-linear:
+      uses: odigos-io/ci-core/.github/workflows/require-linear.yml@v1
+      secrets: inherit
---FILE---
@@ -254,7 +254,7 @@ jobs:
     strategy:
       matrix:
         dockerfile: ['Dockerfile', 'Dockerfile.rhel']
-        service: ['autoscaler', 'scheduler', 'instrumentor', 'collector', 'odiglet', 'ui', 'operator']
+        service: ['autoscaler', 'scheduler', 'instrumentor', 'collector', 'odiglet', 'ui', 'operator', 'agents']
         include:
           - service: autoscaler
             runner: ubuntu-latest
@@ -284,6 +284,10 @@ jobs:
             runner: ubuntu-latest
             summary: 'Odigos Operator'
             description: 'The Odigos Operator installs and manages Odigos in a cluster'
+          - service: agents
+            runner: ubuntu-latest
+            summary: 'Odigos Agents'
+            description: 'The Odigos Agents used to copy Odigos agent relevant files into the user workloads.'
     runs-on: ${{ matrix.runner }}
     steps:
       - name: Checkout repository
@@ -332,7 +336,7 @@ jobs:
         with:
           registry: ghcr.io
           username: ${{ github.actor }}
-          password: ${{ secrets.GITHUB_TOKEN }}  
+          password: ${{ secrets.GITHUB_TOKEN }}
 
       - name: Build and Push Docker Image for ${{ matrix.service }}
         uses: docker/build-push-action@v6
@@ -359,6 +363,7 @@ jobs:
                 matrix.service == 'collector' && format('collector/{0}', matrix.dockerfile) ||
                 matrix.service == 'ui' && format('frontend/{0}', matrix.dockerfile) ||
                 matrix.service == 'operator' && format('operator/{0}', matrix.dockerfile) ||
+                matrix.service == 'agents' && format('agents/{0}', matrix.dockerfile) ||
                 matrix.dockerfile }}
 
       - name: Notify Slack End
---FILE---
@@ -91,6 +91,11 @@ build-operator:
 build-odiglet:
 	$(MAKE) build-image/odiglet DOCKERFILE=odiglet/$(DOCKERFILE) SUMMARY="Odiglet for Odigos" DESCRIPTION="Odiglet is the core component of Odigos managing auto-instrumentation. This container requires a root user to run and manage eBPF programs." TAG=$(TAG) ORG=$(ORG) IMG_SUFFIX=$(IMG_SUFFIX)
 
+.PHONY: build-agents
+build-agents:
+	$(MAKE) build-image/agents DOCKERFILE=agents/$(DOCKERFILE) SUMMARY="Init container for Odigos" DESCRIPTION="Init container for Odigos managing auto-instrumentation. This container requires a root user to run and manage eBPF programs." TAG=$(TAG) ORG=$(ORG) IMG_SUFFIX=$(IMG_SUFFIX)
+
+
 .PHONY: build-autoscaler
 build-autoscaler:
 	$(MAKE) build-image/autoscaler SUMMARY="Autoscaler for Odigos" DESCRIPTION="Autoscaler manages the installation of Odigos components." TAG=$(TAG) ORG=$(ORG) IMG_SUFFIX=$(IMG_SUFFIX)
@@ -214,7 +219,11 @@ restart-collector:
 	-kubectl -n odigos-system patch daemonset odigos-data-collection -p "{\"spec\":{\"template\":{\"metadata\":{\"annotations\":{\"kubectl.kubernetes.io/restartedAt\":\"$(date +%Y-%m-%dT%H:%M:%S%z)\"}}}}}"
 
 deploy-%:
-	make build-$* ORG=$(ORG) TAG=$(TAG) DOCKERFILE=$(DOCKERFILE) IMG_SUFFIX=$(IMG_SUFFIX) && make load-to-kind-$* ORG=$(ORG) TAG=$(TAG) IMG_SUFFIX=$(IMG_SUFFIX) && make restart-$*
+	make build-$* ORG=$(ORG) TAG=$(TAG) DOCKERFILE=$(DOCKERFILE) IMG_SUFFIX=$(IMG_SUFFIX)
+	make load-to-kind-$* ORG=$(ORG) TAG=$(TAG) IMG_SUFFIX=$(IMG_SUFFIX)
+	@if [ "$*" != "agents" ]; then \
+		make restart-$* ORG=$(ORG) TAG=$(TAG) IMG_SUFFIX=$(IMG_SUFFIX); \
+	fi
 
 .PHONY: deploy
 deploy:
@@ -360,7 +369,7 @@ helm-install-central:
 		--set onPremToken=$(ONPREM_TOKEN) \
 		--set auth.adminUsername=$(CENTRAL_ADMIN_USER) \
 		--set auth.adminPassword=$(CENTRAL_ADMIN_PASSWORD) \
-	kubectl label namespace odigos-central odigos.io/central-system-object="true" --overwrite 
+	kubectl label namespace odigos-central odigos.io/central-system-object="true" --overwrite
 
 
 .PHONY: api-all
---FILE---
@@ -0,0 +1,170 @@
+######### python Native Community Agent #########
+
+FROM python:3.11.9 AS python-builder
+ARG ODIGOS_VERSION
+WORKDIR /python-instrumentation
+COPY agents/python ./agents/configurator
+RUN pip install ./agents/configurator/  --target workspace
+RUN echo "VERSION = \"$ODIGOS_VERSION\";" > /python-instrumentation/workspace/initializer/version.py
+
+######### Node.js Native Community Agent #########
+#
+# The Node.js agent is built in multiple stages so it can be built with either upstream
+# @odigos/opentelemetry-node or with a local clone to test changes during development.
+# The implementation is based on the following blog post:
+# https://www.docker.com/blog/dockerfiles-now-support-multiple-build-contexts/
+
+# The first build stage 'nodejs-agent-clone' clones the agent sources from github main branch.
+FROM alpine AS nodejs-agent-clone
+RUN apk add git
+WORKDIR /src
+ARG NODEJS_AGENT_VERSION=main
+RUN git clone https://github.com/odigos-io/opentelemetry-node.git && cd opentelemetry-node && git checkout $NODEJS_AGENT_VERSION
+
+# The second build stage 'nodejs-agent-src' prepares the actual code we are going to compile and embed in odiglet.
+# By default, it uses the previous 'nodejs-agent-clone' stage, but one can override it by setting the
+# --build-context nodejs-agent-src=../opentelemetry-node flag in the docker build command.
+# This allows us to use the agent sources and test changes during development.
+# The output of this stage is the resolved source code to be used in the next stage.
+FROM scratch AS nodejs-agent-src
+COPY --from=nodejs-agent-clone /src/opentelemetry-node /
+
+# The third step 'nodejs-agent-build' compiles the agent sources and prepares it for
+# being dependency of the native-community agent.
+FROM node:18 AS nodejs-agent-build
+# Run yarn install to generate the production node_modules directory
+WORKDIR /opentelemetry-node-prod
+COPY --from=nodejs-agent-src package.json yarn.lock ./
+RUN yarn install --frozen-lockfile --production
+# Build the agent from typescript sources
+ARG ODIGOS_VERSION
+WORKDIR /opentelemetry-node
+COPY --from=nodejs-agent-src package.json yarn.lock ./
+RUN yarn --frozen-lockfile
+COPY --from=nodejs-agent-src / .
+RUN echo "export const VERSION = \"$ODIGOS_VERSION\";" > ./src/version.ts
+RUN yarn compile
+
+FROM --platform=$BUILDPLATFORM busybox:1.36.1 AS dotnet-builder
+WORKDIR /dotnet-instrumentation
+ARG DOTNET_OTEL_VERSION=v1.9.0
+ARG TARGETARCH
+RUN if [ "$TARGETARCH" = "arm64" ]; then \
+    echo "arm64" > /tmp/arch_suffix; \
+    else \
+    echo "x64" > /tmp/arch_suffix; \
+    fi
+
+RUN ARCH_SUFFIX=$(cat /tmp/arch_suffix) && \
+    wget https://github.com/open-telemetry/opentelemetry-dotnet-instrumentation/releases/download/${DOTNET_OTEL_VERSION}/opentelemetry-dotnet-instrumentation-linux-glibc-${ARCH_SUFFIX}.zip && \
+    unzip opentelemetry-dotnet-instrumentation-linux-glibc-${ARCH_SUFFIX}.zip && \
+    rm opentelemetry-dotnet-instrumentation-linux-glibc-${ARCH_SUFFIX}.zip && \
+    mv linux-$ARCH_SUFFIX linux-glibc
+RUN ARCH_SUFFIX=$(cat /tmp/arch_suffix) && \
+    wget https://github.com/open-telemetry/opentelemetry-dotnet-instrumentation/releases/download/${DOTNET_OTEL_VERSION}/opentelemetry-dotnet-instrumentation-linux-musl-${ARCH_SUFFIX}.zip && \
+    unzip -o opentelemetry-dotnet-instrumentation-linux-musl-${ARCH_SUFFIX}.zip && \
+    rm opentelemetry-dotnet-instrumentation-linux-musl-${ARCH_SUFFIX}.zip && \
+    mv linux-musl-$ARCH_SUFFIX linux-musl
+
+# TODO(edenfed): Currently .NET Automatic instrumentation does not work on dotnet 6.0 with glibc,
+# This is due to compilation of the .so file on a newer version of glibc than the one used by the dotnet runtime.
+# The following override the .so file with our own which is compiled on the same glibc version as the dotnet runtime.
+RUN ARCH_SUFFIX=$(cat /tmp/arch_suffix) && \
+    wget https://github.com/odigos-io/opentelemetry-dotnet-instrumentation/releases/download/${DOTNET_OTEL_VERSION}/OpenTelemetry.AutoInstrumentation.Native-${ARCH_SUFFIX}.so && \
+    mv OpenTelemetry.AutoInstrumentation.Native-${ARCH_SUFFIX}.so linux-glibc/OpenTelemetry.AutoInstrumentation.Native.so
+
+# PHP
+FROM --platform=$BUILDPLATFORM maniator/gh AS php-agents
+WORKDIR /php-agents
+ARG TARGETARCH
+ARG PHP_AGENT_VERSION="v0.1.21"
+ARG PHP_VERSIONS="8.0 8.1 8.2 8.3 8.4"
+ENV PHP_VERSIONS=${PHP_VERSIONS}
+# Clone agents repo (contains pre-compiled binaries, and pre-installed dependencies for each PHP version)
+RUN git clone https://github.com/odigos-io/opentelemetry-php \
+    && cd opentelemetry-php \
+    && git checkout tags/${PHP_AGENT_VERSION}
+# Move the pre-compiled binaries to the correct directories
+RUN for v in ${PHP_VERSIONS}; do \
+    mv opentelemetry-php/$v/bin/${TARGETARCH}/* opentelemetry-php/$v/; \
+    rm -rf opentelemetry-php/$v/bin; \
+    done
+
+
+# Ruby
+FROM --platform=$BUILDPLATFORM maniator/gh AS ruby-agents
+WORKDIR /ruby-agents
+ARG TARGETARCH
+ARG RUBY_AGENT_VERSION="v0.0.5"
+ARG RUBY_VERSIONS="3.1 3.2 3.3 3.4"
+ENV RUBY_VERSIONS=${RUBY_VERSIONS}
+# Clone agents repo (contains pre-compiled binaries, and pre-installed dependencies for each Ruby version)
+RUN git clone https://github.com/odigos-io/opentelemetry-ruby \
+    && cd opentelemetry-ruby \
+    && git checkout tags/${RUBY_AGENT_VERSION}
+# Move the gems & binaries to the correct directories
+RUN for v in ${RUBY_VERSIONS}; do \
+    mv opentelemetry-ruby/$v/${TARGETARCH}/* opentelemetry-ruby/$v/; \
+    cp opentelemetry-ruby/Gemfile opentelemetry-ruby/$v/Gemfile; \
+    cp opentelemetry-ruby/index.rb opentelemetry-ruby/$v/index.rb; \
+    rm -rf opentelemetry-ruby/$v/amd64; \
+    rm -rf opentelemetry-ruby/$v/arm64; \
+    done
+
+
+######### ODIGLET #########
+FROM --platform=$BUILDPLATFORM registry.odigos.io/odiglet-base:v1.8 AS builder
+
+
+WORKDIR /instrumentations
+
+# Java
+ARG JAVA_OTEL_VERSION=v2.10.0
+ADD https://github.com/open-telemetry/opentelemetry-java-instrumentation/releases/download/$JAVA_OTEL_VERSION/opentelemetry-javaagent.jar /instrumentations/java/javaagent.jar
+RUN chmod 644 /instrumentations/java/javaagent.jar
+
+# Python
+COPY --from=python-builder /python-instrumentation/workspace /instrumentations/python
+
+# NodeJS
+COPY --from=nodejs-agent-build /opentelemetry-node/package.json /instrumentations/opentelemetry-node/package.json
+COPY --from=nodejs-agent-build /opentelemetry-node/LICENSE /instrumentations/opentelemetry-node/LICENSE
+COPY --from=nodejs-agent-build /opentelemetry-node/build /instrumentations/opentelemetry-node/build
+COPY --from=nodejs-agent-build /opentelemetry-node-prod/node_modules /instrumentations/opentelemetry-node/node_modules
+
+# nodejs-community
+COPY --from=nodejs-agent-build /opentelemetry-node/build/src/nodejs-community/autoinstrumentation.js /instrumentations/nodejs-community/autoinstrumentation.js
+
+# .NET
+COPY --from=dotnet-builder /dotnet-instrumentation /instrumentations/dotnet
+
+# PHP
+COPY --from=php-agents /php-agents/opentelemetry-php/8.0 /instrumentations/php/8.0
+COPY --from=php-agents /php-agents/opentelemetry-php/8.1 /instrumentations/php/8.1
+COPY --from=php-agents /php-agents/opentelemetry-php/8.2 /instrumentations/php/8.2
+COPY --from=php-agents /php-agents/opentelemetry-php/8.3 /instrumentations/php/8.3
+COPY --from=php-agents /php-agents/opentelemetry-php/8.4 /instrumentations/php/8.4
+
+
+# Ruby
+COPY --from=ruby-agents /ruby-agents/opentelemetry-ruby/3.1 /instrumentations/ruby/3.1
+COPY --from=ruby-agents /ruby-agents/opentelemetry-ruby/3.2 /instrumentations/ruby/3.2
+COPY --from=ruby-agents /ruby-agents/opentelemetry-ruby/3.3 /instrumentations/ruby/3.3
+COPY --from=ruby-agents /ruby-agents/opentelemetry-ruby/3.4 /instrumentations/ruby/3.4
+
+# loader
+ARG TARGETARCH
+ARG ODIGOS_LOADER_VERSION=v0.0.4
+RUN wget --directory-prefix=loader https://storage.googleapis.com/odigos-loader/$ODIGOS_LOADER_VERSION/$TARGETARCH/loader.so
+
+
+# Use BusyBox for the final image instead of distroless.
+# Rationale:
+# - Provides built-in `sh`, `cp`, and other essential Unix tools.
+# - Allows `sh -c` command chaining (`cp dir1 dst1 && cp dir2 dst2`) in init containers.
+# - Very small (~1MB), making it good for init containers.
+FROM busybox:1.36.1
+WORKDIR /instrumentations/
+
+# Copy all instrumentation assets from the build stage
+COPY --from=builder /instrumentations/ .
---FILE---
@@ -0,0 +1,175 @@
+######### python Native Community Agent #########
+
+FROM python:3.11.9 AS python-builder
+ARG ODIGOS_VERSION
+WORKDIR /python-instrumentation
+COPY ../agents/python ./agents/configurator
+RUN pip install ./agents/configurator/  --target workspace
+RUN echo "VERSION = \"$ODIGOS_VERSION\";" > /python-instrumentation/workspace/initializer/version.py
+
+######### Node.js Native Community Agent #########
+#
+# The Node.js agent is built in multiple stages so it can be built with either upstream
+# @odigos/opentelemetry-node or with a local clone to test changes during development.
+# The implementation is based on the following blog post:
+# https://www.docker.com/blog/dockerfiles-now-support-multiple-build-contexts/
+
+# The first build stage 'nodejs-agent-clone' clones the agent sources from github main branch.
+FROM alpine AS nodejs-agent-clone
+RUN apk add git
+WORKDIR /src
+ARG NODEJS_AGENT_VERSION=main
+RUN git clone https://github.com/odigos-io/opentelemetry-node.git && cd opentelemetry-node && git checkout $NODEJS_AGENT_VERSION
+
+# The second build stage 'nodejs-agent-src' prepares the actual code we are going to compile and embed in odiglet.
+# By default, it uses the previous 'nodejs-agent-clone' stage, but one can override it by setting the
+# --build-context nodejs-agent-src=../opentelemetry-node flag in the docker build command.
+# This allows us to use the agent sources and test changes during development.
+# The output of this stage is the resolved source code to be used in the next stage.
+FROM scratch AS nodejs-agent-src
+COPY --from=nodejs-agent-clone /src/opentelemetry-node /
+
+# The third step 'nodejs-agent-build' compiles the agent sources and prepares it for
+# being dependency of the native-community agent.
+FROM node:18 AS nodejs-agent-build
+# Run yarn install to generate the production node_modules directory
+WORKDIR /opentelemetry-node-prod
+COPY --from=nodejs-agent-src package.json yarn.lock ./
+RUN yarn install --frozen-lockfile --production
+# Build the agent from typescript sources
+ARG ODIGOS_VERSION
+WORKDIR /opentelemetry-node
+COPY --from=nodejs-agent-src package.json yarn.lock ./
+RUN yarn --frozen-lockfile
+COPY --from=nodejs-agent-src / .
+RUN echo "export const VERSION = \"$ODIGOS_VERSION\";" > ./src/version.ts
+RUN yarn compile
+
+FROM --platform=$BUILDPLATFORM busybox:1.36.1 AS dotnet-builder
+WORKDIR /dotnet-instrumentation
+ARG DOTNET_OTEL_VERSION=v1.9.0
+ARG TARGETARCH
+RUN if [ "$TARGETARCH" = "arm64" ]; then \
+    echo "arm64" > /tmp/arch_suffix; \
+    else \
+    echo "x64" > /tmp/arch_suffix; \
+    fi
+
+RUN ARCH_SUFFIX=$(cat /tmp/arch_suffix) && \
+    wget https://github.com/open-telemetry/opentelemetry-dotnet-instrumentation/releases/download/${DOTNET_OTEL_VERSION}/opentelemetry-dotnet-instrumentation-linux-glibc-${ARCH_SUFFIX}.zip && \
+    unzip opentelemetry-dotnet-instrumentation-linux-glibc-${ARCH_SUFFIX}.zip && \
+    rm opentelemetry-dotnet-instrumentation-linux-glibc-${ARCH_SUFFIX}.zip && \
+    mv linux-$ARCH_SUFFIX linux-glibc
+RUN ARCH_SUFFIX=$(cat /tmp/arch_suffix) && \
+    wget https://github.com/open-telemetry/opentelemetry-dotnet-instrumentation/releases/download/${DOTNET_OTEL_VERSION}/opentelemetry-dotnet-instrumentation-linux-musl-${ARCH_SUFFIX}.zip && \
+    unzip -o opentelemetry-dotnet-instrumentation-linux-musl-${ARCH_SUFFIX}.zip && \
+    rm opentelemetry-dotnet-instrumentation-linux-musl-${ARCH_SUFFIX}.zip && \
+    mv linux-musl-$ARCH_SUFFIX linux-musl
+
+# TODO(edenfed): Currently .NET Automatic instrumentation does not work on dotnet 6.0 with glibc,
+# This is due to compilation of the .so file on a newer version of glibc than the one used by the dotnet runtime.
+# The following override the .so file with our own which is compiled on the same glibc version as the dotnet runtime.
+RUN ARCH_SUFFIX=$(cat /tmp/arch_suffix) && \
+    wget https://github.com/odigos-io/opentelemetry-dotnet-instrumentation/releases/download/${DOTNET_OTEL_VERSION}/OpenTelemetry.AutoInstrumentation.Native-${ARCH_SUFFIX}.so && \
+    mv OpenTelemetry.AutoInstrumentation.Native-${ARCH_SUFFIX}.so linux-glibc/OpenTelemetry.AutoInstrumentation.Native.so
+
+# PHP
+FROM --platform=$BUILDPLATFORM maniator/gh AS php-agents
+WORKDIR /php-agents
+ARG TARGETARCH
+ARG PHP_AGENT_VERSION="v0.1.21"
+ARG PHP_VERSIONS="8.0 8.1 8.2 8.3 8.4"
+ENV PHP_VERSIONS=${PHP_VERSIONS}
+# Clone agents repo (contains pre-compiled binaries, and pre-installed dependencies for each PHP version)
+RUN git clone https://github.com/odigos-io/opentelemetry-php \
+    && cd opentelemetry-php \
+    && git checkout tags/${PHP_AGENT_VERSION}
+# Move the pre-compiled binaries to the correct directories
+RUN for v in ${PHP_VERSIONS}; do \
+    mv opentelemetry-php/$v/bin/${TARGETARCH}/* opentelemetry-php/$v/; \
+    rm -rf opentelemetry-php/$v/bin; \
+    done
+
+
+# Ruby
+FROM --platform=$BUILDPLATFORM maniator/gh AS ruby-agents
+WORKDIR /ruby-agents
+ARG TARGETARCH
+ARG RUBY_AGENT_VERSION="v0.0.5"
+ARG RUBY_VERSIONS="3.1 3.2 3.3 3.4"
+ENV RUBY_VERSIONS=${RUBY_VERSIONS}
+# Clone agents repo (contains pre-compiled binaries, and pre-installed dependencies for each Ruby version)
+RUN git clone https://github.com/odigos-io/opentelemetry-ruby \
+    && cd opentelemetry-ruby \
+    && git checkout tags/${RUBY_AGENT_VERSION}
+# Move the gems & binaries to the correct directories
+RUN for v in ${RUBY_VERSIONS}; do \
+    mv opentelemetry-ruby/$v/${TARGETARCH}/* opentelemetry-ruby/$v/; \
+    cp opentelemetry-ruby/Gemfile opentelemetry-ruby/$v/Gemfile; \
+    cp opentelemetry-ruby/index.rb opentelemetry-ruby/$v/index.rb; \
+    rm -rf opentelemetry-ruby/$v/amd64; \
+    rm -rf opentelemetry-ruby/$v/arm64; \
+    done
+
+
+######### ODIGLET #########
+FROM --platform=$BUILDPLATFORM registry.odigos.io/odiglet-base:v1.8 AS builder
+
+
+WORKDIR /instrumentations
+
+# Java
+ARG JAVA_OTEL_VERSION=v2.10.0
+ADD https://github.com/open-telemetry/opentelemetry-java-instrumentation/releases/download/$JAVA_OTEL_VERSION/opentelemetry-javaagent.jar /instrumentations/java/javaagent.jar
+RUN chmod 644 /instrumentations/java/javaagent.jar
+
+# Python
+COPY --from=python-builder /python-instrumentation/workspace /instrumentations/python
+
+# NodeJS
+COPY --from=nodejs-agent-build /opentelemetry-node/package.json /instrumentations/opentelemetry-node/package.json
+COPY --from=nodejs-agent-build /opentelemetry-node/LICENSE /instrumentations/opentelemetry-node/LICENSE
+COPY --from=nodejs-agent-build /opentelemetry-node/build /instrumentations/opentelemetry-node/build
+COPY --from=nodejs-agent-build /opentelemetry-node-prod/node_modules /instrumentations/opentelemetry-node/node_modules
+
+# nodejs-community
+COPY --from=nodejs-agent-build /opentelemetry-node/build/src/nodejs-community/autoinstrumentation.js /instrumentations/nodejs-community/autoinstrumentation.js
+
+# .NET
+COPY --from=dotnet-builder /dotnet-instrumentation /instrumentations/dotnet
+
+# PHP
+COPY --from=php-agents /php-agents/opentelemetry-php/8.0 /instrumentations/php/8.0
+COPY --from=php-agents /php-agents/opentelemetry-php/8.1 /instrumentations/php/8.1
+COPY --from=php-agents /php-agents/opentelemetry-php/8.2 /instrumentations/php/8.2
+COPY --from=php-agents /php-agents/opentelemetry-php/8.3 /instrumentations/php/8.3
+COPY --from=php-agents /php-agents/opentelemetry-php/8.4 /instrumentations/php/8.4
+
+
+# Ruby
+COPY --from=ruby-agents /ruby-agents/opentelemetry-ruby/3.1 /instrumentations/ruby/3.1
+COPY --from=ruby-agents /ruby-agents/opentelemetry-ruby/3.2 /instrumentations/ruby/3.2
+COPY --from=ruby-agents /ruby-agents/opentelemetry-ruby/3.3 /instrumentations/ruby/3.3
+COPY --from=ruby-agents /ruby-agents/opentelemetry-ruby/3.4 /instrumentations/ruby/3.4
+
+# loader
+ARG TARGETARCH
+ARG ODIGOS_LOADER_VERSION=v0.0.4
+RUN wget --directory-prefix=loader https://storage.googleapis.com/odigos-loader/$ODIGOS_LOADER_VERSION/$TARGETARCH/loader.so
+
+FROM registry.access.redhat.com/ubi9/ubi-micro:latest
+ARG VERSION
+ARG RELEASE
+ARG SUMMARY
+ARG DESCRIPTION
+LABEL "name"="Odigos-Init-Container"
+LABEL "vendor"="Odigos"
+LABEL "maintainer"="Odigos"
+LABEL "version"=$VERSION
+LABEL "release"=$RELEASE
+LABEL "summary"=$SUMMARY
+LABEL "description"=$DESCRIPTION
+
+WORKDIR /instrumentations/
+COPY --from=builder /instrumentations/ .
+
---FILE---
@@ -41,6 +41,11 @@ spec:
           spec:
             description: CollectorsGroupSpec defines the desired state of Collector
             properties:
+              clusterMetricsEnabled:
+                description: |-
+                  ClusterMetricsEnabled is a feature that allows you to enable the cluster metrics.
+                  It is disabled by default and can be enabled by setting the enabled flag to true.
+                type: boolean
               collectorOwnMetricsPort:
                 description: |-
                   The port to use for exposing the collector's own metrics as a prometheus endpoint.
---FILE---
@@ -29,6 +29,7 @@ type CollectorsGroupSpecApplyConfiguration struct {
 	K8sNodeLogsDirectory    *string                                             `json:"k8sNodeLogsDirectory,omitempty"`
 	ResourcesSettings       *CollectorsGroupResourcesSettingsApplyConfiguration `json:"resourcesSettings,omitempty"`
 	ServiceGraphDisabled    *bool                                               `json:"serviceGraphDisabled,omitempty"`
+	ClusterMetricsEnabled   *bool                                               `json:"clusterMetricsEnabled,omitempty"`
 }
 
 // CollectorsGroupSpecApplyConfiguration constructs a declarative configuration of the CollectorsGroupSpec type for use with
@@ -76,3 +77,11 @@ func (b *CollectorsGroupSpecApplyConfiguration) WithServiceGraphDisabled(value b
 	b.ServiceGraphDisabled = &value
 	return b
 }
+
+// WithClusterMetricsEnabled sets the ClusterMetricsEnabled field in the declarative configuration to the given value
+// and returns the receiver, so that objects can be built by chaining "With" function invocations.
+// If called multiple times, the ClusterMetricsEnabled field is set to the value of the last call.
+func (b *CollectorsGroupSpecApplyConfiguration) WithClusterMetricsEnabled(value bool) *CollectorsGroupSpecApplyConfiguration {
+	b.ClusterMetricsEnabled = &value
+	return b
+}
---FILE---
@@ -7,3 +7,5 @@ const (
 	ProfileDir = "Profile"
 	MetricsDir = "Metrics"
 )
+
+const CliImageName = "odigos-cli"
---FILE---
@@ -29,6 +29,7 @@ const (
 	GoOffsetsFileName   = "go_offset_results.json"
 	GoOffsetsEnvVar     = "OTEL_GO_OFFSETS_FILE"
 	OffsetFileMountPath = "/offsets"
+	OffsetCronJobName   = "odigos-go-offsets-updater"
 
 	OdigletLocalTrafficServiceName = "odiglet-local"
 	OdigletMetricsServerPort       = 8080
---FILE---
@@ -101,6 +101,10 @@ type CollectorsGroupSpec struct {
 	// ServiceGraphEnabled is a feature that allows you to visualize the service graph of your application.
 	// It is enabled by default and can be disabled by setting the enabled flag to false.
 	ServiceGraphDisabled *bool `json:"serviceGraphDisabled,omitempty"`
+
+	// ClusterMetricsEnabled is a feature that allows you to enable the cluster metrics.
+	// It is disabled by default and can be enabled by setting the enabled flag to true.
+	ClusterMetricsEnabled *bool `json:"clusterMetricsEnabled,omitempty"`
 }
 
 // CollectorsGroupStatus defines the observed state of Collector
---FILE---
@@ -344,6 +344,11 @@ func (in *CollectorsGroupSpec) DeepCopyInto(out *CollectorsGroupSpec) {
 		*out = new(bool)
 		**out = **in
 	}
+	if in.ClusterMetricsEnabled != nil {
+		in, out := &in.ClusterMetricsEnabled, &out.ClusterMetricsEnabled
+		*out = new(bool)
+		**out = **in
+	}
 }
 
 // DeepCopy is an autogenerated deepcopy function, copying the receiver, creating a new CollectorsGroupSpec.
---FILE---
@@ -141,14 +141,20 @@ func syncConfigMap(dests *odigosv1.DestinationList, allProcessors *odigosv1.Proc
 
 	processors := common.FilterAndSortProcessorsByOrderHint(allProcessors, odigosv1.CollectorsGroupRoleClusterGateway)
 
+	gatewayOptions := pipelinegen.GatewayConfigOptions{
+		ServiceGraphDisabled:  gateway.Spec.ServiceGraphDisabled,
+		ClusterMetricsEnabled: gateway.Spec.ClusterMetricsEnabled,
+		OdigosNamespace:       env.GetCurrentNamespace(),
+	}
+
 	desiredData, err, status, signals := pipelinegen.GetGatewayConfig(
 		common.ToExporterConfigurerArray(dests),
 		common.ToProcessorConfigurerArray(processors),
 		memoryLimiterConfiguration,
 		func(c *config.Config, destinationPipelineNames []string, signalsRootPipelines []string) error {
 			return addSelfTelemetryPipeline(c, gateway.Spec.CollectorOwnMetricsPort, destinationPipelineNames, signalsRootPipelines)
 		},
-		dataStreams, gateway.Spec.ServiceGraphDisabled,
+		dataStreams, gatewayOptions,
 	)
 
 	if err != nil {
---FILE---
@@ -18,6 +18,7 @@ import (
 	"github.com/odigos-io/odigos/common/consts"
 	"github.com/odigos-io/odigos/k8sutils/pkg/getters"
 	"github.com/odigos-io/odigos/k8sutils/pkg/installationmethod"
+	"github.com/robfig/cron/v3"
 	"github.com/spf13/cobra"
 	corev1 "k8s.io/api/core/v1"
 	apierrors "k8s.io/apimachinery/pkg/api/errors"
@@ -59,6 +60,7 @@ var configCmd = &cobra.Command{
 	- "%s": Sets the client secret of the OIDC application.
 	- "%s": Sets the port for the Odiglet health probes (readiness/liveness).
   	- "%s": Enable or disable the service graph feature [default: false].
+	- "%s": Cron schedule for automatic Go offsets updates (e.g. "0 0 * * *" for daily at midnight). Set to empty string to disable.
 	`,
 		consts.TelemetryEnabledProperty,
 		consts.OpenshiftEnabledProperty,
@@ -89,6 +91,7 @@ var configCmd = &cobra.Command{
 		consts.OidcClientSecretProperty,
 		consts.OdigletHealthProbeBindPortProperty,
 		consts.ServiceGraphDisabledProperty,
+		consts.GoAutoOffsetsCronProperty,
 	),
 }
 
@@ -192,6 +195,7 @@ func validatePropertyValue(property string, value []string) error {
 		consts.OidcClientIdProperty,
 		consts.OidcClientSecretProperty,
 		consts.OdigletHealthProbeBindPortProperty,
+		consts.GoAutoOffsetsCronProperty,
 		consts.ServiceGraphDisabledProperty:
 
 		if len(value) != 1 {
@@ -412,6 +416,18 @@ func setConfigProperty(ctx context.Context, client *kube.Client, config *common.
 	case consts.OdigletHealthProbeBindPortProperty:
 		intValue, _ := strconv.Atoi(value[0])
 		config.OdigletHealthProbeBindPort = intValue
+	case consts.GoAutoOffsetsCronProperty:
+		if len(value) != 1 {
+			return fmt.Errorf("%s expects exactly one value", property)
+		}
+		cronValue := value[0]
+		if cronValue != "" {
+			parser := cron.NewParser(cron.Minute | cron.Hour | cron.Dom | cron.Month | cron.Dow)
+			if _, err := parser.Parse(cronValue); err != nil {
+				return fmt.Errorf("invalid cron schedule: %v", err)
+			}
+		}
+		config.GoAutoOffsetsCron = cronValue
 
 	default:
 		return fmt.Errorf("invalid property: %s", property)
---FILE---
@@ -74,7 +74,7 @@ func NewSchedulerRole(ns string) *rbacv1.Role {
 			{ // Needed to apply effective config after reconciling (defaulting and profile applying) and react to it
 				APIGroups:     []string{""},
 				Resources:     []string{"configmaps"},
-				ResourceNames: []string{consts.OdigosEffectiveConfigName, k8sconsts.OdigosDeploymentConfigMapName},
+				ResourceNames: []string{consts.OdigosEffectiveConfigName, k8sconsts.OdigosDeploymentConfigMapName, k8sconsts.GoOffsetsConfigMap},
 				Verbs:         []string{"patch", "create", "update"},
 			},
 			{ // Needed because the scheduler is managing the collectorsgroups
@@ -97,6 +97,18 @@ func NewSchedulerRole(ns string) *rbacv1.Role {
 				Resources: []string{"secrets"},
 				Verbs:     []string{"get", "list", "watch"},
 			},
+			{ // manage go offsets CronJob
+				APIGroups:     []string{"batch"},
+				Resources:     []string{"cronjobs"},
+				ResourceNames: []string{k8sconsts.OffsetCronJobName},
+				Verbs:         []string{"get", "list", "watch", "create", "update", "patch", "delete"},
+			},
+			{ // restart odiglet daemonset after updating go offsets
+				APIGroups:     []string{"apps"},
+				Resources:     []string{"daemonsets"},
+				ResourceNames: []string{k8sconsts.OdigletDaemonSetName},
+				Verbs:         []string{"patch"},
+			},
 		},
 	}
 }
@@ -132,6 +144,16 @@ func NewSchedulerClusterRole(openshiftEnabled bool) *rbacv1.ClusterRole {
 			Resources: []string{"instrumentationconfigs"},
 			Verbs:     []string{"get", "list", "watch"},
 		},
+		{ // manage go offsets CronJob
+			APIGroups: []string{"batch"},
+			Resources: []string{"cronjobs"},
+			Verbs:     []string{"list", "watch"},
+		},
+		{ // Needed to get Odigos namespace for update offsets cronjob
+			APIGroups: []string{""},
+			Resources: []string{"configmaps"},
+			Verbs:     []string{"list"},
+		},
 	}
 
 	if openshiftEnabled {
---FILE---
@@ -9,6 +9,7 @@ require (
 	github.com/odigos-io/odigos/common v0.0.0
 	github.com/odigos-io/odigos/k8sutils v0.0.0
 	github.com/odigos-io/odigos/profiles v0.0.0
+	github.com/robfig/cron/v3 v3.0.1
 	github.com/spf13/cobra v1.9.1
 	github.com/spf13/pflag v1.0.6
 	gopkg.in/yaml.v2 v2.4.0
---FILE---
@@ -73,6 +73,8 @@ github.com/pkg/errors v0.9.1/go.mod h1:bwawxfHBFNV+L2hUp1rHADufV3IMtnDRdf1r5NINE
 github.com/pmezard/go-difflib v1.0.0/go.mod h1:iKH77koFhYxTK1pcRnkKkqfTogsbg7gZNVY4sRDYZ/4=
 github.com/pmezard/go-difflib v1.0.1-0.20181226105442-5d4384ee4fb2 h1:Jamvg5psRIccs7FGNTlIRMkT8wgtp5eCXdBlqhYGL6U=
 github.com/pmezard/go-difflib v1.0.1-0.20181226105442-5d4384ee4fb2/go.mod h1:iKH77koFhYxTK1pcRnkKkqfTogsbg7gZNVY4sRDYZ/4=
+github.com/robfig/cron/v3 v3.0.1 h1:WdRxkvbJztn8LMz/QEvLN5sBU+xKpSqwwUO1Pjr4qDs=
+github.com/robfig/cron/v3 v3.0.1/go.mod h1:eQICP3HwyT7UooqI/z+Ov+PtYAWygg1TEWWzGIFLtro=
 github.com/rogpeppe/go-internal v1.13.1 h1:KvO1DLK/DRN07sQ1LQKScxyZJuNnedQ5/wKSR38lUII=
 github.com/rogpeppe/go-internal v1.13.1/go.mod h1:uMEvuHeurkdAXX61udpOXGD/AzZDWNMNyH2VO9fmH0o=
 github.com/russross/blackfriday/v2 v2.1.0/go.mod h1:+Rmxgy9KzJVeS9/2gXHxylqXiyQDYRxCVz55jmeOWTM=
---FILE---
@@ -13,6 +13,7 @@ extensions:
   - gomod: github.com/open-telemetry/opentelemetry-collector-contrib/extension/basicauthextension v0.126.0
   - gomod: github.com/open-telemetry/opentelemetry-collector-contrib/extension/bearertokenauthextension v0.126.0
   - gomod: github.com/open-telemetry/opentelemetry-collector-contrib/extension/oauth2clientauthextension v0.126.0
+  - gomod: github.com/open-telemetry/opentelemetry-collector-contrib/extension/k8sleaderelector v0.126.0
 
 exporters:
   - gomod: go.opentelemetry.io/collector/exporter/debugexporter v0.126.0
@@ -97,6 +98,7 @@ receivers:
   - gomod: github.com/open-telemetry/opentelemetry-collector-contrib/receiver/kubeletstatsreceiver v0.126.0
   - gomod: github.com/open-telemetry/opentelemetry-collector-contrib/receiver/hostmetricsreceiver v0.126.0
   - gomod: github.com/open-telemetry/opentelemetry-collector-contrib/receiver/prometheusreceiver v0.126.0
+  - gomod: github.com/open-telemetry/opentelemetry-collector-contrib/receiver/k8sclusterreceiver v0.126.0
 
 # https://github.com/open-telemetry/opentelemetry-collector/issues/8127
 excludes:
---FILE---
@@ -50,6 +50,7 @@ import (
 	basicauthextension "github.com/open-telemetry/opentelemetry-collector-contrib/extension/basicauthextension"
 	bearertokenauthextension "github.com/open-telemetry/opentelemetry-collector-contrib/extension/bearertokenauthextension"
 	healthcheckextension "github.com/open-telemetry/opentelemetry-collector-contrib/extension/healthcheckextension"
+	k8sleaderelector "github.com/open-telemetry/opentelemetry-collector-contrib/extension/k8sleaderelector"
 	oauth2clientauthextension "github.com/open-telemetry/opentelemetry-collector-contrib/extension/oauth2clientauthextension"
 	pprofextension "github.com/open-telemetry/opentelemetry-collector-contrib/extension/pprofextension"
 	azureblobstorageexporter "github.com/open-telemetry/opentelemetry-collector-contrib/odigos/exporter/azureblobstorageexporter"
@@ -80,6 +81,7 @@ import (
 	transformprocessor "github.com/open-telemetry/opentelemetry-collector-contrib/processor/transformprocessor"
 	filelogreceiver "github.com/open-telemetry/opentelemetry-collector-contrib/receiver/filelogreceiver"
 	hostmetricsreceiver "github.com/open-telemetry/opentelemetry-collector-contrib/receiver/hostmetricsreceiver"
+	k8sclusterreceiver "github.com/open-telemetry/opentelemetry-collector-contrib/receiver/k8sclusterreceiver"
 	kubeletstatsreceiver "github.com/open-telemetry/opentelemetry-collector-contrib/receiver/kubeletstatsreceiver"
 	prometheusreceiver "github.com/open-telemetry/opentelemetry-collector-contrib/receiver/prometheusreceiver"
 	zipkinreceiver "github.com/open-telemetry/opentelemetry-collector-contrib/receiver/zipkinreceiver"
@@ -118,6 +120,7 @@ func components() (otelcol.Factories, error) {
 		basicauthextension.NewFactory(),
 		bearertokenauthextension.NewFactory(),
 		oauth2clientauthextension.NewFactory(),
+		k8sleaderelector.NewFactory(),
 	)
 	if err != nil {
 		return otelcol.Factories{}, err
@@ -130,6 +133,7 @@ func components() (otelcol.Factories, error) {
 	factories.ExtensionModules[basicauthextension.NewFactory().Type()] = "github.com/open-telemetry/opentelemetry-collector-contrib/extension/basicauthextension v0.126.0"
 	factories.ExtensionModules[bearertokenauthextension.NewFactory().Type()] = "github.com/open-telemetry/opentelemetry-collector-contrib/extension/bearertokenauthextension v0.126.0"
 	factories.ExtensionModules[oauth2clientauthextension.NewFactory().Type()] = "github.com/open-telemetry/opentelemetry-collector-contrib/extension/oauth2clientauthextension v0.126.0"
+	factories.ExtensionModules[k8sleaderelector.NewFactory().Type()] = "github.com/open-telemetry/opentelemetry-collector-contrib/extension/k8sleaderelector v0.126.0"
 
 	factories.Receivers, err = otelcol.MakeFactoryMap[receiver.Factory](
 		otlpreceiver.NewFactory(),
@@ -138,6 +142,7 @@ func components() (otelcol.Factories, error) {
 		kubeletstatsreceiver.NewFactory(),
 		hostmetricsreceiver.NewFactory(),
 		prometheusreceiver.NewFactory(),
+		k8sclusterreceiver.NewFactory(),
 	)
 	if err != nil {
 		return otelcol.Factories{}, err
@@ -149,6 +154,7 @@ func components() (otelcol.Factories, error) {
 	factories.ReceiverModules[kubeletstatsreceiver.NewFactory().Type()] = "github.com/open-telemetry/opentelemetry-collector-contrib/receiver/kubeletstatsreceiver v0.126.0"
 	factories.ReceiverModules[hostmetricsreceiver.NewFactory().Type()] = "github.com/open-telemetry/opentelemetry-collector-contrib/receiver/hostmetricsreceiver v0.126.0"
 	factories.ReceiverModules[prometheusreceiver.NewFactory().Type()] = "github.com/open-telemetry/opentelemetry-collector-contrib/receiver/prometheusreceiver v0.126.0"
+	factories.ReceiverModules[k8sclusterreceiver.NewFactory().Type()] = "github.com/open-telemetry/opentelemetry-collector-contrib/receiver/k8sclusterreceiver v0.126.0"
 
 	factories.Exporters, err = otelcol.MakeFactoryMap[exporter.Factory](
 		debugexporter.NewFactory(),
---FILE---
@@ -55,6 +55,7 @@ require (
 	github.com/open-telemetry/opentelemetry-collector-contrib/extension/basicauthextension v0.126.0
 	github.com/open-telemetry/opentelemetry-collector-contrib/extension/bearertokenauthextension v0.126.0
 	github.com/open-telemetry/opentelemetry-collector-contrib/extension/healthcheckextension v0.126.0
+	github.com/open-telemetry/opentelemetry-collector-contrib/extension/k8sleaderelector v0.126.0
 	github.com/open-telemetry/opentelemetry-collector-contrib/extension/oauth2clientauthextension v0.126.0
 	github.com/open-telemetry/opentelemetry-collector-contrib/extension/pprofextension v0.126.0
 	github.com/open-telemetry/opentelemetry-collector-contrib/odigos/exporter/azureblobstorageexporter v0.126.0
@@ -85,6 +86,7 @@ require (
 	github.com/open-telemetry/opentelemetry-collector-contrib/processor/transformprocessor v0.126.0
 	github.com/open-telemetry/opentelemetry-collector-contrib/receiver/filelogreceiver v0.126.0
 	github.com/open-telemetry/opentelemetry-collector-contrib/receiver/hostmetricsreceiver v0.126.0
+	github.com/open-telemetry/opentelemetry-collector-contrib/receiver/k8sclusterreceiver v0.126.0
 	github.com/open-telemetry/opentelemetry-collector-contrib/receiver/kubeletstatsreceiver v0.126.0
 	github.com/open-telemetry/opentelemetry-collector-contrib/receiver/prometheusreceiver v0.126.0
 	github.com/open-telemetry/opentelemetry-collector-contrib/receiver/zipkinreceiver v0.126.0
---FILE---
@@ -1273,6 +1273,8 @@ github.com/open-telemetry/opentelemetry-collector-contrib/extension/encoding/otl
 github.com/open-telemetry/opentelemetry-collector-contrib/extension/encoding/otlpencodingextension v0.126.0/go.mod h1:+LJj/UrcAdk3ALRIwBQGSAVr57ocKsicNolUCBgzBfA=
 github.com/open-telemetry/opentelemetry-collector-contrib/extension/healthcheckextension v0.126.0 h1:IPzKUYR0CJ/+hyC85r+jbi1AYGnyYvAqoMozQvVQcVQ=
 github.com/open-telemetry/opentelemetry-collector-contrib/extension/healthcheckextension v0.126.0/go.mod h1:84W9MiVXcyPUz2j5FyJOPfBFoopPJI0CqbytMW8+mR0=
+github.com/open-telemetry/opentelemetry-collector-contrib/extension/k8sleaderelector v0.126.0 h1:fd0zlAYvRi22i89/CviwbVkYSb2jlgLa1/SwIGywu7M=
+github.com/open-telemetry/opentelemetry-collector-contrib/extension/k8sleaderelector v0.126.0/go.mod h1:OIXZlttdmZFYxNh3ZWparbOiG8jWH/Cq6l1JD3nYHhg=
 github.com/open-telemetry/opentelemetry-collector-contrib/extension/oauth2clientauthextension v0.126.0 h1:0osG0G6G2DNUnN3DCG6bxXTZPERuM5Me+1hBkhYb+9E=
 github.com/open-telemetry/opentelemetry-collector-contrib/extension/oauth2clientauthextension v0.126.0/go.mod h1:7/NufHSTKvNGv1KN9db5zu8qPenXOgmP7KUTBTrrR3E=
 github.com/open-telemetry/opentelemetry-collector-contrib/extension/pprofextension v0.126.0 h1:6xtTLFmApqn2NofbVI/+EvtrkxD43XTHPt5EaGgpV20=
@@ -1405,6 +1407,8 @@ github.com/open-telemetry/opentelemetry-collector-contrib/receiver/filelogreceiv
 github.com/open-telemetry/opentelemetry-collector-contrib/receiver/filelogreceiver v0.126.0/go.mod h1:R+kLdaJ9/ZlynI088ykveGhi93NWiXZfl6CnhNMrZXk=
 github.com/open-telemetry/opentelemetry-collector-contrib/receiver/hostmetricsreceiver v0.126.0 h1:T/ROQp12iQqkJtqR7m+lBgzyItcTMKoOMgRxoi2ZtZI=
 github.com/open-telemetry/opentelemetry-collector-contrib/receiver/hostmetricsreceiver v0.126.0/go.mod h1:L/A4JlnwZyu6EqWmssn2hfOw8nFu5WMpjF8oYp99Aq8=
+github.com/open-telemetry/opentelemetry-collector-contrib/receiver/k8sclusterreceiver v0.126.0 h1:7FIEJWt0czAYlly5J16mSencPLyfE74dj5XRB/6N8BA=
+github.com/open-telemetry/opentelemetry-collector-contrib/receiver/k8sclusterreceiver v0.126.0/go.mod h1:WJwzNOVkhi6tl3v57X63uvLVcSRK74XZ205gwayR1Ig=
 github.com/open-telemetry/opentelemetry-collector-contrib/receiver/kubeletstatsreceiver v0.126.0 h1:nfgPL8RExAwuJ6y9Uv7Q6q++kayLo8WNroB4xRi6bZQ=
 github.com/open-telemetry/opentelemetry-collector-contrib/receiver/kubeletstatsreceiver v0.126.0/go.mod h1:s1wM6q4xXH/YDrLB7O14i5jZVft973tfgwJ6SxeY2qs=
 github.com/open-telemetry/opentelemetry-collector-contrib/receiver/opencensusreceiver v0.126.0 h1:KF6vU9KE422VbOJt/wf8QTaYeKO2epehHXjaFtixTc8=
---FILE---
@@ -61,13 +61,17 @@ func openTestData(t *testing.T, path string) string {
 func TestCalculateMinimal(t *testing.T) {
 	want := openTestData(t, "testdata/minimal.yaml")
 
+	gatewayOptions := pipelinegen.GatewayConfigOptions{
+		ServiceGraphDisabled:  nil,
+		ClusterMetricsEnabled: nil,
+		OdigosNamespace:       "odigos-system",
+	}
 	config, err, statuses, signals := pipelinegen.GetGatewayConfig(
 		make([]config.ExporterConfigurer, 0),
 		make([]config.ProcessorConfigurer, 0),
 		make(config.GenericMap),
 		nil,
-		nil,
-		nil,
+		nil, gatewayOptions,
 	)
 	assert.Nil(t, err)
 	assert.Equal(t, config, want)
@@ -79,6 +83,11 @@ func TestCalculateMinimal(t *testing.T) {
 func TestCalculate(t *testing.T) {
 	want := openTestData(t, "testdata/debugexporter.yaml")
 
+	gatewayOptions := pipelinegen.GatewayConfigOptions{
+		ServiceGraphDisabled:  nil,
+		ClusterMetricsEnabled: nil,
+		OdigosNamespace:       "odigos-system",
+	}
 	config, err, statuses, signals := pipelinegen.GetGatewayConfig(
 		[]config.ExporterConfigurer{
 			DummyDestination{
@@ -88,8 +97,7 @@ func TestCalculate(t *testing.T) {
 		make([]config.ProcessorConfigurer, 0),
 		make(config.GenericMap),
 		nil,
-		nil,
-		nil,
+		nil, gatewayOptions,
 	)
 	assert.Nil(t, err)
 	assert.Equal(t, want, config)
@@ -102,6 +110,11 @@ func TestCalculate(t *testing.T) {
 func TestCalculateWithBaseMinimal(t *testing.T) {
 	want := openTestData(t, "testdata/withbaseminimal.yaml")
 
+	gatewayOptions := pipelinegen.GatewayConfigOptions{
+		ServiceGraphDisabled:  nil,
+		ClusterMetricsEnabled: nil,
+		OdigosNamespace:       "odigos-system",
+	}
 	config, err, statuses, signals := pipelinegen.CalculateGatewayConfig(
 		&config.Config{
 			Receivers: config.GenericMap{
@@ -125,8 +138,7 @@ func TestCalculateWithBaseMinimal(t *testing.T) {
 		[]config.ExporterConfigurer{},
 		[]config.ProcessorConfigurer{},
 		nil,
-		nil,
-		nil,
+		nil, gatewayOptions,
 	)
 	assert.Nil(t, err)
 	assert.Equal(t, config, want)
@@ -136,6 +148,11 @@ func TestCalculateWithBaseMinimal(t *testing.T) {
 }
 
 func TestCalculateWithBaseNoOTLP(t *testing.T) {
+	gatewayOptions := pipelinegen.GatewayConfigOptions{
+		ServiceGraphDisabled:  nil,
+		ClusterMetricsEnabled: nil,
+		OdigosNamespace:       "odigos-system",
+	}
 	_, err, statuses, signals := pipelinegen.CalculateGatewayConfig(
 		&config.Config{
 			Receivers:  config.GenericMap{},
@@ -149,8 +166,8 @@ func TestCalculateWithBaseNoOTLP(t *testing.T) {
 		},
 		[]config.ExporterConfigurer{},
 		[]config.ProcessorConfigurer{},
-		nil, nil,
 		nil,
+		nil, gatewayOptions,
 	)
 	assert.Contains(t, err.Error(), "required receiver")
 	assert.Equal(t, len(statuses.Destination), 0)
@@ -161,6 +178,11 @@ func TestCalculateWithBaseNoOTLP(t *testing.T) {
 // TestCalculateDataStreamAndDestinations tests the case where we have a datastream with sources and a destination
 func TestCalculateDataStreamAndDestinations(t *testing.T) {
 	want := openTestData(t, "testdata/withdatastream.yaml")
+	gatewayOptions := pipelinegen.GatewayConfigOptions{
+		ServiceGraphDisabled:  nil,
+		ClusterMetricsEnabled: nil,
+		OdigosNamespace:       "odigos-system",
+	}
 	dummyDest := DummyDestination{
 		ID: "dummy",
 	}
@@ -202,8 +224,7 @@ func TestCalculateDataStreamAndDestinations(t *testing.T) {
 		},
 		[]config.ExporterConfigurer{dummyDest},
 		dummyProcessors,
-		nil, dataStreamDetails,
-		nil,
+		nil, dataStreamDetails, gatewayOptions,
 	)
 
 	assert.Equal(t, config, want)
@@ -218,6 +239,11 @@ func TestCalculateDataStreamAndDestinations(t *testing.T) {
 func TestCalculateDataStreamMissingSources(t *testing.T) {
 	want := openTestData(t, "testdata/destnosources.yaml")
 
+	gatewayOptions := pipelinegen.GatewayConfigOptions{
+		ServiceGraphDisabled:  nil,
+		ClusterMetricsEnabled: nil,
+		OdigosNamespace:       "odigos-system",
+	}
 	dummyDest := DummyDestination{
 		ID: "dummy",
 	}
@@ -259,8 +285,7 @@ func TestCalculateDataStreamMissingSources(t *testing.T) {
 		},
 		[]config.ExporterConfigurer{dummyDest},
 		dummyProcessors,
-		nil, dataStreamDetails,
-		nil,
+		nil, dataStreamDetails, gatewayOptions,
 	)
 
 	assert.Equal(t, config, want)
@@ -275,6 +300,11 @@ func TestCalculateDataStreamMissingSources(t *testing.T) {
 func TestCalculateDataStreamMissingDestinatin(t *testing.T) {
 	want := openTestData(t, "testdata/sourcesnodest.yaml")
 
+	gatewayOptions := pipelinegen.GatewayConfigOptions{
+		ServiceGraphDisabled:  nil,
+		ClusterMetricsEnabled: nil,
+		OdigosNamespace:       "odigos-system",
+	}
 	dummyProcessors := []config.ProcessorConfigurer{
 		DummyProcessor{
 			ID: "dummy-processor",
@@ -318,8 +348,7 @@ func TestCalculateDataStreamMissingDestinatin(t *testing.T) {
 		},
 		[]config.ExporterConfigurer{},
 		dummyProcessors,
-		nil, dataStreamDetails,
-		nil,
+		nil, dataStreamDetails, gatewayOptions,
 	)
 
 	assert.Equal(t, config, want)
---FILE---
@@ -97,6 +97,7 @@ const (
 	OidcClientSecretProperty           = "oidc-client-secret"
 	OdigletHealthProbeBindPortProperty = "odiglet-health-probe-bind-port"
 	ServiceGraphDisabledProperty       = "service-graph-disabled"
+	GoAutoOffsetsCronProperty          = "go-auto-offsets-cron"
 )
 
 var (
---FILE---
@@ -105,6 +105,12 @@ type CollectorGatewayConfiguration struct {
 	// ServiceGraphDisabled is a feature that allows you to visualize the service graph of your application.
 	// It is enabled by default and can be disabled by setting the disabled flag to true.
 	ServiceGraphDisabled *bool `json:"serviceGraphDisabled,omitempty"`
+
+	// ClusterMetricsEnabled is a feature that allows you to enable the cluster metrics.
+	// https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/main/receiver/k8sclusterreceiver
+	// It is disabled by default and can be enabled by setting the enabled flag to true.
+	// This feature is only available when metrics destination is configured.
+	ClusterMetricsEnabled *bool `json:"clusterMetricsEnabled,omitempty"`
 }
 type UserInstrumentationEnvs struct {
 	Languages map[ProgrammingLanguage]LanguageConfig `json:"languages,omitempty"`
@@ -170,4 +176,5 @@ type OdigosConfiguration struct {
 	RollbackStabilityWindow          string                         `json:"rollbackStabilityWindow,omitempty"`
 	Oidc                             *OidcConfiguration             `json:"oidc,omitempty"`
 	OdigletHealthProbeBindPort       int                            `json:"odigletHealthProbeBindPort,omitempty"`
+	GoAutoOffsetsCron                string                         `json:"goAutoOffsetsCron,omitempty"`
 }
---FILE---
@@ -13,16 +13,22 @@ import (
 	"github.com/odigos-io/odigos/common/consts"
 )
 
+type GatewayConfigOptions struct {
+	ServiceGraphDisabled  *bool
+	ClusterMetricsEnabled *bool
+	OdigosNamespace       string
+}
+
 func GetGatewayConfig(
 	dests []config.ExporterConfigurer,
 	processors []config.ProcessorConfigurer,
 	memoryLimiterConfig config.GenericMap,
 	applySelfTelemetry func(c *config.Config, destinationPipelineNames []string, signalsRootPipelines []string) error,
 	dataStreamsDetails []DataStreams,
-	serviceGraphDisabled *bool,
+	gatewayOptions GatewayConfigOptions,
 ) (string, error, *config.ResourceStatuses, []common.ObservabilitySignal) {
 	currentConfig := GetBasicConfig(memoryLimiterConfig)
-	return CalculateGatewayConfig(currentConfig, dests, processors, applySelfTelemetry, dataStreamsDetails, serviceGraphDisabled)
+	return CalculateGatewayConfig(currentConfig, dests, processors, applySelfTelemetry, dataStreamsDetails, gatewayOptions)
 }
 
 //nolint:funlen // This function handles complex gateway configuration logic that is difficult to break down further
@@ -32,7 +38,7 @@ func CalculateGatewayConfig(
 	processors []config.ProcessorConfigurer,
 	applySelfTelemetry func(c *config.Config, destinationPipelineNames []string, signalsRootPipelines []string) error,
 	dataStreamsDetails []DataStreams,
-	serviceGraphDisabled *bool,
+	gatewayOptions GatewayConfigOptions,
 ) (string, error, *config.ResourceStatuses, []common.ObservabilitySignal) {
 	configers, err := config.LoadConfigers()
 	if err != nil {
@@ -146,9 +152,16 @@ func CalculateGatewayConfig(
 		}
 	}
 
-	if tracesEnabled && !*serviceGraphDisabled {
+	// Defensive nil-checks to avoid panic on optional *bool fields.
+	// Defaults:
+	// - ServiceGraphDisabled: assume false (enabled) if nil
+	// - ClusterMetricsEnabled: assume false (disabled) if nil
+	if tracesEnabled && (gatewayOptions.ServiceGraphDisabled == nil || !*gatewayOptions.ServiceGraphDisabled) {
 		insertServiceGraphPipeline(currentConfig)
 	}
+	if metricsEnabled && gatewayOptions.ClusterMetricsEnabled != nil && *gatewayOptions.ClusterMetricsEnabled {
+		insertClusterMetricsResources(currentConfig, gatewayOptions.OdigosNamespace)
+	}
 
 	// Final marshal to YAML
 	data, err := yaml.Marshal(currentConfig)
@@ -364,3 +377,29 @@ func AddServiceGraphScrapeConfig(c *config.Config) error {
 	c.Receivers["prometheus/self-metrics"] = receiver
 	return nil
 }
+
+func insertClusterMetricsResources(currentConfig *config.Config, odigosNs string) {
+	// setup the leader elector extension, this is to avoid all gateways instances to scrape the cluster metrics at the same time
+	currentConfig.Extensions["k8s_leader_elector"] = config.GenericMap{
+		"lease_name":      "odigos-gateway-leader",
+		"lease_namespace": odigosNs,
+	}
+
+	// add this to the service.extensions
+	currentConfig.Service.Extensions = append(currentConfig.Service.Extensions, "k8s_leader_elector")
+
+	// setup the k8s_cluster_receiver
+	currentConfig.Receivers["k8s_cluster"] = config.GenericMap{
+		"k8s_leader_elector": "k8s_leader_elector",
+	}
+
+	// Add the cluster metrics resources to the root metrics pipeline
+	rootPipelineName := GetTelemetryRootPipelineName(common.MetricsObservabilitySignal)
+	pipeline, exists := currentConfig.Service.Pipelines[rootPipelineName]
+	if !exists {
+		return
+	}
+
+	pipeline.Receivers = append(pipeline.Receivers, "k8s_cluster")
+	currentConfig.Service.Pipelines[rootPipelineName] = pipeline
+}
---FILE---
@@ -961,6 +961,18 @@ these settings are used to protect the collectors instances from:</p>
 It is enabled by default and can be disabled by setting the enabled flag to false.</p>
 </td>
 </tr>
+<tr>
+<td>
+<code>clusterMetricsEnabled</code> <B>[Required]</B>
+</td>
+<td>
+<code>bool</code>
+</td>
+<td>
+   <p>ClusterMetricsEnabled is a feature that allows you to enable the cluster metrics.
+It is disabled by default and can be enabled by setting the enabled flag to true.</p>
+</td>
+</tr>
 </tbody>
 </table>
 
---FILE---
@@ -40,6 +40,7 @@ Manage Odigos configuration settings to customize system behavior.
 	- "oidc-client-secret": Sets the client secret of the OIDC application.
 	- "odiglet-health-probe-bind-port": Sets the port for the Odiglet health probes (readiness/liveness).
   	- "service-graph-disabled": Enable or disable the service graph feature [default: false].
+	- "go-auto-offsets-cron": Cron schedule for automatic Go offsets updates (e.g. "0 0 * * *" for daily at midnight). Set to empty string to disable.
 	
 
 ### Options
---FILE---
@@ -2,28 +2,30 @@
 title: "Overview"
 description: "Odigos will automatically apply instrumentation to your selected workloads to record observability signals from your services such as collecting traces, metrics, and logs without any code changes."
 sidebarTitle: "Overview"
-icon: 'house'
+icon: "house"
 ---
 
-import { LanguagesCard } from '/snippets/languages-card.mdx';
+import { LanguagesCard } from "/snippets/languages-card.mdx";
 
 ## Supported Runtimes
 
 Odigos provides automatic instrumentations for the following runtimes:
 
 <LanguagesCard
-  golangUrl="/instrumentations/golang"
+  golangUrl="/instrumentations/golang/ebpf"
   golangDescription="Versions 1.17 and above are supported"
-  javascriptUrl="/instrumentations/nodejs"
+  javascriptUrl="/instrumentations/nodejs/native"
   javascriptDescription="Versions 14 and above are supported"
-  pythonUrl="/instrumentations/python"
+  pythonUrl="/instrumentations/python/native"
   pythonDescription="Versions 3.8 and above are supported"
-  javaUrl="/instrumentations/java"
+  javaUrl="/instrumentations/java/native"
   javaDescription="Versions 8 and above are supported"
-  dotnetUrl="/instrumentations/dotnet"
-  dotnetDescription="Versions 4.6.2 and above are supported"
-  phpUrl="/instrumentations/php"
+  phpUrl="/instrumentations/php/native"
   phpDescription="Versions 8.0.0 - 8.4.x are supported"
+  rubyUrl="/instrumentations/ruby/native"
+  rubyDescription="Versions 3.1.0 - 3.5.x are supported"
+  dotnetUrl="/instrumentations/dotnet/native"
+  dotnetDescription="Versions 4.6.2 and above are supported"
 />
 
 ## Enrich with OpenTelemetry APIs
@@ -33,7 +35,8 @@ Additional trace spans, metrics datapoints and log records can be added using th
 Odigos will automatically capture this data and deliver it to the chosen [destination](/backends-overview) alongside the automatically generated data.
 
 <Note>
-  No need to configure the OpenTelemetry SDK, Odigos will automatically configure it for you.
+  No need to configure the OpenTelemetry SDK, Odigos will automatically
+  configure it for you.
 </Note>
 
 Select a language to learn how to enrich your data with OpenTelemetry APIs:
@@ -51,6 +54,8 @@ Select a language to learn how to enrich your data with OpenTelemetry APIs:
   dotnetDescription="For applications written in C# or .NET"
   phpUrl="/instrumentations/php/enrichment"
   phpDescription="For applications written in PHP"
+  rubyUrl="/instrumentations/ruby/enrichment"
+  rubyDescription="For applications written in Ruby"
 />
 
 ## Instrumentation Flow:
@@ -63,4 +68,4 @@ Select a language to learn how to enrich your data with OpenTelemetry APIs:
 6. New pods are scheduled and started. Odiglet resolves the resource request by mounting the auto instrumentation code and relevant environment variables into the container.
 7. The auto instrumentation code starts the OpenTelemetry SDK and sends telemetry data to the odigos pipeline.
 
-In case of a failure to instrument a workload, Odigos will disable the instrumentation and rollback the workload, This behaviour can be disabled by running ```bash odigos config set rollback-disabled true``` or via the helm chart ```autoRollback.disabled=false```
+In case of a failure to instrument a workload, Odigos will disable the instrumentation and rollback the workload, This behaviour can be disabled by running `bash odigos config set rollback-disabled true` or via the helm chart `autoRollback.disabled=false`
---FILE---
@@ -0,0 +1,49 @@
+---
+title: "Enrich with OpenTelemetry API"
+sidebarTitle: "Enrichment"
+icon: "telescope"
+---
+
+import EnrichmentIntro from "/snippets/enrichment-intro.mdx";
+
+<EnrichmentIntro language="Ruby" />
+
+## Required Dependencies
+
+Add the following dependencies to your project by running:
+
+```bash
+gem install opentelemetry-sdk
+```
+
+## Creating a Span
+
+To acquire a tracer:
+
+```ruby
+# If in a Rails app, this lives in config/initializers/opentelemetry.rb
+require "opentelemetry/sdk"
+
+OpenTelemetry::SDK.configure do |c|
+  c.service_name = '<YOUR_SERVICE_NAME>'
+end
+
+# 'MyAppTracer' can be used throughout your code now
+MyAppTracer = OpenTelemetry.tracer_provider.tracer('<YOUR_TRACER_NAME>')
+```
+
+To create a new span:
+
+```ruby
+require "opentelemetry/sdk"
+
+def do_work
+  MyAppTracer.in_span("do_work") do |span|
+    # do some work that the 'do_work' span tracks!
+  end
+end
+```
+
+## Additional Information
+
+For more use cases, see the [OpenTelemetry Ruby API documentation](https://opentelemetry.io/docs/languages/ruby).
---FILE---
@@ -0,0 +1,83 @@
+---
+title: "Automatic Instrumentation"
+sidebarTitle: "Native"
+icon: "code"
+---
+
+<Info>
+
+This language instrumentation is using OpenTelemetry native-ruby SDK and
+instrumentation libraries.
+
+</Info>
+
+## Supported Versions
+
+The minimal supported version of Ruby is **3.1.0**.
+The maximal supported version of Ruby is **3.5.x**, when Ruby releases a new version we'll add the support for it.
+
+## Instrumentation Libraries
+
+The following Ruby gems will be auto instrumented by Odigos:
+
+### HTTP Clients:
+
+- [`http`](https://rubygems.org/gems/http) versions `*`
+- [`httpclient`](https://rubygems.org/gems/httpclient) versions `*`
+- [`restclient`](https://rubygems.org/gems/restclient) versions `*`
+- [`net-http`](https://rubygems.org/gems/net-http) versions `*`
+- [`faraday`](https://rubygems.org/gems/faraday) versions `*`
+- [`excon`](https://rubygems.org/gems/excon) versions `*`
+- [`ethon`](https://rubygems.org/gems/ethon) versions `*`
+
+### gRPC Clients:
+
+- [`grpc`](https://rubygems.org/gems/grpc) versions `*`
+
+### Web Frameworks & APIs:
+
+- [`rails`](https://rubygems.org/gems/rails) versions `*`
+- [`rack`](https://rubygems.org/gems/rack) versions `*`
+- [`sinatra`](https://rubygems.org/gems/sinatra) versions `*`
+- [`grape`](https://rubygems.org/gems/grape) versions `*`
+- [`gruf` (gRPC framework for Ruby)](https://rubygems.org/gems/gruf) versions `*`
+- [`racecar` (Kafka consumer framework for Rails)](https://rubygems.org/gems/racecar) versions `*`
+
+### Processing & Task Runners:
+
+- [`rake`](https://rubygems.org/gems/rake) versions `>=13.0`
+- [`concurrent-ruby` (Threading and scheduling utilities)](https://rubygems.org/gems/concurrent-ruby) versions `*`
+
+### Query & Schema APIs:
+
+- [`graphql`](https://rubygems.org/gems/graphql) versions `*`
+- [`koala` (Facebook Graph API client)](https://rubygems.org/gems/koala) versions `*`
+
+### Messaging & Background Jobs:
+
+- [`sidekiq`](https://rubygems.org/gems/sidekiq) versions `*`
+- [`resque`](https://rubygems.org/gems/resque) versions `*`
+- [`delayed_job`](https://rubygems.org/gems/delayed_job) versions `*`
+- [`que`](https://rubygems.org/gems/que) versions `*`
+- [`bunny` (RabbitMQ)](https://rubygems.org/gems/bunny) versions `*`
+- [`ruby-kafka`](https://rubygems.org/gems/ruby-kafka) versions `*`
+- [`rdkafka`](https://rubygems.org/gems/rdkafka) versions `*`
+
+### Databases & Caches:
+
+- [`pg` (PostgreSQL)](https://rubygems.org/gems/pg) versions `*`
+- [`mysql2`](https://rubygems.org/gems/mysql2) versions `*`
+- [`trilogy` (MySQL client by GitHub)](https://rubygems.org/gems/trilogy) versions `*`
+- [`mongo`](https://rubygems.org/gems/mongo) versions `*`
+- [`redis`](https://rubygems.org/gems/redis) versions `*`
+- [`dalli` (Memcached)](https://rubygems.org/gems/dalli) versions `*`
+- [`lmdb` (Lightning Memory-Mapped Database)](https://rubygems.org/gems/lmdb) versions `*`
+
+### Cloud SDKs:
+
+- [`aws-sdk`](https://rubygems.org/gems/aws-sdk) versions `*`
+- [`aws-sdk-lambda`](https://rubygems.org/gems/aws-sdk-lambda) versions `*`
+
+### Serialization:
+
+- [`active_model_serializers`](https://rubygems.org/gems/active_model_serializers) versions `>=0.10.0`
---FILE---
@@ -142,19 +142,27 @@
           ]
         },
         {
-          "group": ".NET",
+          "group": "PHP",
+          "icon": "php",
+          "pages": [
+            "instrumentations/php/native",
+            "instrumentations/php/enrichment"
+          ]
+        },
+        {
+          "group": "Ruby",
           "icon": "code",
           "pages": [
-            "instrumentations/dotnet/native",
-            "instrumentations/dotnet/enrichment"
+            "instrumentations/ruby/native",
+            "instrumentations/ruby/enrichment"
           ]
         },
         {
-          "group": "PHP",
-          "icon": "php",
+          "group": ".NET",
+          "icon": "code",
           "pages": [
-            "instrumentations/php/native",
-            "instrumentations/php/enrichment"
+            "instrumentations/dotnet/native",
+            "instrumentations/dotnet/enrichment"
           ]
         },
         {
---FILE---
@@ -11,6 +11,6 @@
   "author": "Odigos",
   "license": "Apache-2.0",
   "dependencies": {
-    "mintlify": "^4.1.97"
+    "mintlify": "^4.2.24"
   }
 }
---FILE---
@@ -80,6 +80,8 @@ Below are the ClusterRoles used by Odigos components.
 |---|---|---|---|
 | odigos.io | instrumentationconfigs | \* | get<br />list<br />watch |
 | \* | configmaps/finalizers | \* | update |
+| batch | cronjobs | \* | list<br />watch |
+| \* | configmaps | \* | list |
 
 ### odigos-ui
 
@@ -167,12 +169,14 @@ Below are the Roles used by Odigos components. These Roles are only scoped to th
 | APIGroups | Resources | Resource Names | Verbs |
 |---|---|---|---|
 | \* | configmaps | \* | get<br />list<br />watch |
-| \* | configmaps | effective-config<br />odigos-deployment | patch<br />create<br />update |
+| \* | configmaps | effective-config<br />odigos-deployment<br />odigos-go-offsets | patch<br />create<br />update |
 | \* | configmaps | odigos-config | delete |
 | odigos.io | collectorsgroups | \* | get<br />list<br />create<br />patch<br />update<br />watch<br />delete |
 | odigos.io | collectorsgroups/status | \* | get |
 | odigos.io | instrumentationrules<br />processors | \* | get<br />list<br />watch<br />patch<br />delete<br />create |
 | \* | secrets | \* | get<br />list<br />watch |
+| batch | cronjobs | odigos-go-offsets-updater | get<br />list<br />watch<br />create<br />update<br />patch<br />delete |
+| apps | daemonsets | odiglet | patch |
 
 ### odigos-ui
 
@@ -211,7 +215,7 @@ This section lists the RBAC policies used by the Odigos Operator. Many of these
 | apps | daemonsets/finalizers<br />deployments/finalizers<br />replicasets/finalizers<br />statefulsets/finalizers | \* | update |
 | apps | daemonsets/status<br />deployments/status<br />statefulsets/status | \* | get |
 | autoscaling | horizontalpodautoscalers | \* | create<br />delete<br />patch<br />update |
-| batch | cronjobs | \* | get<br />list<br />patch<br />update<br />watch |
+| batch | cronjobs | \* | create<br />delete<br />get<br />list<br />patch<br />update<br />watch |
 | coordination.k8s.io | leases | \* | create<br />delete<br />get<br />list<br />patch<br />update<br />watch |
 | odigos.io | \* | \* | \* |
 | odigos.io | collectorsgroups/finalizers<br />sources/finalizers | \* | update |
---FILE---
@@ -1,11 +1,34 @@
-export const LanguagesCard = ({ golangUrl, golangDescription, javascriptUrl, javascriptDescription, pythonUrl, pythonDescription, javaUrl, javaDescription, dotnetUrl, dotnetDescription, phpUrl, phpDescription }) => (
+export const LanguagesCard = ({
+  golangUrl,
+  golangDescription,
+  javascriptUrl,
+  javascriptDescription,
+  pythonUrl,
+  pythonDescription,
+  javaUrl,
+  javaDescription,
+  phpUrl,
+  phpDescription,
+  rubyUrl,
+  rubyDescription,
+  dotnetUrl,
+  dotnetDescription,
+}) => (
   <CardGroup cols={3}>
     <Card
       title="Go"
       href={golangUrl}
       icon={
-        <svg width="40" height="40" viewBox="0 0 512 192" xmlns="http://www.w3.org/2000/svg">
-          <path fill="#00ACD7" d="m292.533 13.295l1.124.75c13.212 8.725 22.685 20.691 28.917 35.15c1.496 2.243.499 3.49-2.493 4.237l-5.063 1.296c-11.447 2.949-20.53 5.429-31.827 8.378l-6.443 1.678c-2.32.574-2.96.333-5.428-2.477l-.348-.399c-3.519-3.988-6.155-6.652-10.817-9.03l-.899-.443c-15.705-7.727-30.911-5.484-45.12 3.74c-16.952 10.968-25.677 27.172-25.428 47.364c.25 19.942 13.96 36.395 33.654 39.137c16.951 2.244 31.16-3.739 42.378-16.452c2.244-2.743 4.238-5.734 6.73-9.224h-48.11c-5.235 0-6.481-3.24-4.736-7.478l.864-2.035c3.204-7.454 8.173-18.168 11.4-24.294l.704-1.319c.862-1.494 2.612-3.513 5.977-3.513h80.224c3.603-11.415 9.449-22.201 17.246-32.407c18.198-23.931 40.135-36.396 69.8-41.63c25.427-4.488 49.359-1.995 71.046 12.713c19.694 13.461 31.909 31.66 35.15 55.59c4.237 33.654-5.485 61.075-28.668 84.508c-16.453 16.702-36.645 27.172-59.829 31.908c-6.73 1.247-13.461 1.496-19.942 2.244c-22.685-.499-43.376-6.98-60.826-21.937c-12.273-10.61-20.727-23.648-24.928-38.828a104.937 104.937 0 0 1-10.47 16.89c-17.949 23.683-41.381 38.39-71.046 42.38c-24.43 3.24-47.115-1.497-67.058-16.454c-18.447-13.96-28.917-32.407-31.66-55.34c-3.24-27.173 4.737-51.603 21.19-73.041c17.7-23.184 41.132-37.891 69.8-43.126c22.999-4.16 45.037-1.595 64.936 11.464ZM411.12 49.017l-.798.178c-23.183 5.235-38.14 19.942-43.624 43.375c-4.488 19.444 4.985 39.138 22.934 47.115c13.71 5.983 27.421 5.235 40.633-1.496c19.694-10.22 30.413-26.175 31.66-47.613c-.25-3.24-.25-5.734-.749-8.227c-4.436-24.401-26.664-38.324-50.056-33.332ZM116.416 94.564c.997 0 1.496.748 1.496 1.745l-.499 5.983c0 .997-.997 1.745-1.745 1.745l-54.344-.249c-.997 0-1.246-.748-.748-1.496l3.49-6.232c.499-.748 1.496-1.496 2.493-1.496h49.857ZM121.9 71.63c.997 0 1.496.748 1.247 1.496l-1.995 5.983c-.249.997-1.246 1.495-2.243 1.495l-117.912.25c-.997 0-1.246-.499-.748-1.247l5.235-6.73c.499-.748 1.745-1.247 2.742-1.247H121.9Zm12.963-22.934c.997 0 1.246.748.748 1.496l-4.238 6.481c-.499.748-1.745 1.496-2.493 1.496l-90.24-.25c-.998 0-1.247-.498-.749-1.246l5.235-6.73c.499-.748 1.745-1.247 2.742-1.247h88.995Z" />
+        <svg
+          width="40px"
+          height="40px"
+          viewBox="0 0 512 192"
+          xmlns="http://www.w3.org/2000/svg"
+        >
+          <path
+            fill="#00ACD7"
+            d="m292.533 13.295l1.124.75c13.212 8.725 22.685 20.691 28.917 35.15c1.496 2.243.499 3.49-2.493 4.237l-5.063 1.296c-11.447 2.949-20.53 5.429-31.827 8.378l-6.443 1.678c-2.32.574-2.96.333-5.428-2.477l-.348-.399c-3.519-3.988-6.155-6.652-10.817-9.03l-.899-.443c-15.705-7.727-30.911-5.484-45.12 3.74c-16.952 10.968-25.677 27.172-25.428 47.364c.25 19.942 13.96 36.395 33.654 39.137c16.951 2.244 31.16-3.739 42.378-16.452c2.244-2.743 4.238-5.734 6.73-9.224h-48.11c-5.235 0-6.481-3.24-4.736-7.478l.864-2.035c3.204-7.454 8.173-18.168 11.4-24.294l.704-1.319c.862-1.494 2.612-3.513 5.977-3.513h80.224c3.603-11.415 9.449-22.201 17.246-32.407c18.198-23.931 40.135-36.396 69.8-41.63c25.427-4.488 49.359-1.995 71.046 12.713c19.694 13.461 31.909 31.66 35.15 55.59c4.237 33.654-5.485 61.075-28.668 84.508c-16.453 16.702-36.645 27.172-59.829 31.908c-6.73 1.247-13.461 1.496-19.942 2.244c-22.685-.499-43.376-6.98-60.826-21.937c-12.273-10.61-20.727-23.648-24.928-38.828a104.937 104.937 0 0 1-10.47 16.89c-17.949 23.683-41.381 38.39-71.046 42.38c-24.43 3.24-47.115-1.497-67.058-16.454c-18.447-13.96-28.917-32.407-31.66-55.34c-3.24-27.173 4.737-51.603 21.19-73.041c17.7-23.184 41.132-37.891 69.8-43.126c22.999-4.16 45.037-1.595 64.936 11.464ZM411.12 49.017l-.798.178c-23.183 5.235-38.14 19.942-43.624 43.375c-4.488 19.444 4.985 39.138 22.934 47.115c13.71 5.983 27.421 5.235 40.633-1.496c19.694-10.22 30.413-26.175 31.66-47.613c-.25-3.24-.25-5.734-.749-8.227c-4.436-24.401-26.664-38.324-50.056-33.332ZM116.416 94.564c.997 0 1.496.748 1.496 1.745l-.499 5.983c0 .997-.997 1.745-1.745 1.745l-54.344-.249c-.997 0-1.246-.748-.748-1.496l3.49-6.232c.499-.748 1.496-1.496 2.493-1.496h49.857ZM121.9 71.63c.997 0 1.496.748 1.247 1.496l-1.995 5.983c-.249.997-1.246 1.495-2.243 1.495l-117.912.25c-.997 0-1.246-.499-.748-1.247l5.235-6.73c.499-.748 1.745-1.247 2.742-1.247H121.9Zm12.963-22.934c.997 0 1.246.748.748 1.496l-4.238 6.481c-.499.748-1.745 1.496-2.493 1.496l-90.24-.25c-.998 0-1.247-.498-.749-1.246l5.235-6.73c.499-.748 1.745-1.247 2.742-1.247h88.995Z"
+          />
         </svg>
       }
     >
@@ -15,9 +38,17 @@ export const LanguagesCard = ({ golangUrl, golangDescription, javascriptUrl, jav
       title="Javascript"
       href={javascriptUrl}
       icon={
-        <svg width="35" height="35" viewBox="0 0 512 512" xmlns="http://www.w3.org/2000/svg">
+        <svg
+          width="35"
+          height="35"
+          viewBox="0 0 512 512"
+          xmlns="http://www.w3.org/2000/svg"
+        >
           <rect width="512" height="512" fill="#f7df1e" rx="15%" />
-          <path fill="#000000" d="M324 370c10 17 24 29 47 29 20 0 33-10 33-24 0-16-13-22-35-32l-12-5c-35-15-58-33-58-72 0-36 27-64 70-64 31 0 53 11 68 39l-37 24c-8-15-17-21-31-21s-23 9-23 21c0 14 9 20 30 29l12 5c41 18 64 35 64 76 0 43-34 67-80 67-45 0-74-21-88-49zm-170 4c8 13 14 25 31 25 16 0 26-6 26-30V203h48v164c0 50-29 72-72 72-39 0-61-20-72-44z" />
+          <path
+            fill="#000000"
+            d="M324 370c10 17 24 29 47 29 20 0 33-10 33-24 0-16-13-22-35-32l-12-5c-35-15-58-33-58-72 0-36 27-64 70-64 31 0 53 11 68 39l-37 24c-8-15-17-21-31-21s-23 9-23 21c0 14 9 20 30 29l12 5c41 18 64 35 64 76 0 43-34 67-80 67-45 0-74-21-88-49zm-170 4c8 13 14 25 31 25 16 0 26-6 26-30V203h48v164c0 50-29 72-72 72-39 0-61-20-72-44z"
+          />
         </svg>
       }
     >
@@ -27,19 +58,42 @@ export const LanguagesCard = ({ golangUrl, golangDescription, javascriptUrl, jav
       title="Python"
       href={pythonUrl}
       icon={
-        <svg width="35" height="35" viewBox="0 0 256 255" xmlns="http://www.w3.org/2000/svg">
+        <svg
+          width="35"
+          height="35"
+          viewBox="0 0 256 255"
+          xmlns="http://www.w3.org/2000/svg"
+        >
           <defs>
-            <linearGradient id="logosPython0" x1="12.959%" x2="79.639%" y1="12.039%" y2="78.201%">
+            <linearGradient
+              id="logosPython0"
+              x1="12.959%"
+              x2="79.639%"
+              y1="12.039%"
+              y2="78.201%"
+            >
               <stop offset="0%" stopColor="#387EB8" />
               <stop offset="100%" stopColor="#366994" />
             </linearGradient>
-            <linearGradient id="logosPython1" x1="19.128%" x2="90.742%" y1="20.579%" y2="88.429%">
+            <linearGradient
+              id="logosPython1"
+              x1="19.128%"
+              x2="90.742%"
+              y1="20.579%"
+              y2="88.429%"
+            >
               <stop offset="0%" stopColor="#FFE052" />
               <stop offset="100%" stopColor="#FFC331" />
             </linearGradient>
           </defs>
-          <path fill="url(#logosPython0)" d="M126.916.072c-64.832 0-60.784 28.115-60.784 28.115l.072 29.128h61.868v8.745H41.631S.145 61.355.145 126.77c0 65.417 36.21 63.097 36.21 63.097h21.61v-30.356s-1.165-36.21 35.632-36.21h61.362s34.475.557 34.475-33.319V33.97S194.67.072 126.916.072ZM92.802 19.66a11.12 11.12 0 0 1 11.13 11.13a11.12 11.12 0 0 1-11.13 11.13a11.12 11.12 0 0 1-11.13-11.13a11.12 11.12 0 0 1 11.13-11.13Z" />
-          <path fill="url(#logosPython1)" d="M128.757 254.126c64.832 0 60.784-28.115 60.784-28.115l-.072-29.127H127.6v-8.745h86.441s41.486 4.705 41.486-60.712c0-65.416-36.21-63.096-36.21-63.096h-21.61v30.355s1.165 36.21-35.632 36.21h-61.362s-34.475-.557-34.475 33.32v56.013s-5.235 33.897 62.518 33.897Zm34.114-19.586a11.12 11.12 0 0 1-11.13-11.13a11.12 11.12 0 0 1 11.13-11.131a11.12 11.12 0 0 1 11.13 11.13a11.12 11.12 0 0 1-11.13 11.13Z" />
+          <path
+            fill="url(#logosPython0)"
+            d="M126.916.072c-64.832 0-60.784 28.115-60.784 28.115l.072 29.128h61.868v8.745H41.631S.145 61.355.145 126.77c0 65.417 36.21 63.097 36.21 63.097h21.61v-30.356s-1.165-36.21 35.632-36.21h61.362s34.475.557 34.475-33.319V33.97S194.67.072 126.916.072ZM92.802 19.66a11.12 11.12 0 0 1 11.13 11.13a11.12 11.12 0 0 1-11.13 11.13a11.12 11.12 0 0 1-11.13-11.13a11.12 11.12 0 0 1 11.13-11.13Z"
+          />
+          <path
+            fill="url(#logosPython1)"
+            d="M128.757 254.126c64.832 0 60.784-28.115 60.784-28.115l-.072-29.127H127.6v-8.745h86.441s41.486 4.705 41.486-60.712c0-65.416-36.21-63.096-36.21-63.096h-21.61v30.355s1.165 36.21-35.632 36.21h-61.362s-34.475-.557-34.475 33.32v56.013s-5.235 33.897 62.518 33.897Zm34.114-19.586a11.12 11.12 0 0 1-11.13-11.13a11.12 11.12 0 0 1 11.13-11.131a11.12 11.12 0 0 1 11.13 11.13a11.12 11.12 0 0 1-11.13 11.13Z"
+          />
         </svg>
       }
     >
@@ -49,198 +103,931 @@ export const LanguagesCard = ({ golangUrl, golangDescription, javascriptUrl, jav
       title="Java"
       href={javaUrl}
       icon={
-        <svg width="35" height="35" viewBox="0 0 256 346" xmlns="http://www.w3.org/2000/svg">
-          <path fill="#5382A1" d="M82.554 267.473s-13.198 7.675 9.393 10.272c27.369 3.122 41.356 2.675 71.517-3.034c0 0 7.93 4.972 19.003 9.279c-67.611 28.977-153.019-1.679-99.913-16.517m-8.262-37.814s-14.803 10.958 7.805 13.296c29.236 3.016 52.324 3.263 92.276-4.43c0 0 5.526 5.602 14.215 8.666c-81.747 23.904-172.798 1.885-114.296-17.532" />
-          <path fill="#E76F00" d="M143.942 165.515c16.66 19.18-4.377 36.44-4.377 36.44s42.301-21.837 22.874-49.183c-18.144-25.5-32.059-38.172 43.268-81.858c0 0-118.238 29.53-61.765 94.6" />
-          <path fill="#5382A1" d="M233.364 295.442s9.767 8.047-10.757 14.273c-39.026 11.823-162.432 15.393-196.714.471c-12.323-5.36 10.787-12.8 18.056-14.362c7.581-1.644 11.914-1.337 11.914-1.337c-13.705-9.655-88.583 18.957-38.034 27.15c137.853 22.356 251.292-10.066 215.535-26.195M88.9 190.48s-62.771 14.91-22.228 20.323c17.118 2.292 51.243 1.774 83.03-.89c25.978-2.19 52.063-6.85 52.063-6.85s-9.16 3.923-15.787 8.448c-63.744 16.765-186.886 8.966-151.435-8.183c29.981-14.492 54.358-12.848 54.358-12.848m112.605 62.942c64.8-33.672 34.839-66.03 13.927-61.67c-5.126 1.066-7.411 1.99-7.411 1.99s1.903-2.98 5.537-4.27c41.37-14.545 73.187 42.897-13.355 65.647c0 .001 1.003-.895 1.302-1.697" />
-          <path fill="#E76F00" d="M162.439.371s35.887 35.9-34.037 91.101c-56.071 44.282-12.786 69.53-.023 98.377c-32.73-29.53-56.75-55.526-40.635-79.72C111.395 74.612 176.918 57.393 162.439.37" />
-          <path fill="#5382A1" d="M95.268 344.665c62.199 3.982 157.712-2.209 159.974-31.64c0 0-4.348 11.158-51.404 20.018c-53.088 9.99-118.564 8.824-157.399 2.421c.001 0 7.95 6.58 48.83 9.201" />
+        <svg
+          width="35"
+          height="35"
+          viewBox="0 0 256 346"
+          xmlns="http://www.w3.org/2000/svg"
+        >
+          <path
+            fill="#5382A1"
+            d="M82.554 267.473s-13.198 7.675 9.393 10.272c27.369 3.122 41.356 2.675 71.517-3.034c0 0 7.93 4.972 19.003 9.279c-67.611 28.977-153.019-1.679-99.913-16.517m-8.262-37.814s-14.803 10.958 7.805 13.296c29.236 3.016 52.324 3.263 92.276-4.43c0 0 5.526 5.602 14.215 8.666c-81.747 23.904-172.798 1.885-114.296-17.532"
+          />
+          <path
+            fill="#E76F00"
+            d="M143.942 165.515c16.66 19.18-4.377 36.44-4.377 36.44s42.301-21.837 22.874-49.183c-18.144-25.5-32.059-38.172 43.268-81.858c0 0-118.238 29.53-61.765 94.6"
+          />
+          <path
+            fill="#5382A1"
+            d="M233.364 295.442s9.767 8.047-10.757 14.273c-39.026 11.823-162.432 15.393-196.714.471c-12.323-5.36 10.787-12.8 18.056-14.362c7.581-1.644 11.914-1.337 11.914-1.337c-13.705-9.655-88.583 18.957-38.034 27.15c137.853 22.356 251.292-10.066 215.535-26.195M88.9 190.48s-62.771 14.91-22.228 20.323c17.118 2.292 51.243 1.774 83.03-.89c25.978-2.19 52.063-6.85 52.063-6.85s-9.16 3.923-15.787 8.448c-63.744 16.765-186.886 8.966-151.435-8.183c29.981-14.492 54.358-12.848 54.358-12.848m112.605 62.942c64.8-33.672 34.839-66.03 13.927-61.67c-5.126 1.066-7.411 1.99-7.411 1.99s1.903-2.98 5.537-4.27c41.37-14.545 73.187 42.897-13.355 65.647c0 .001 1.003-.895 1.302-1.697"
+          />
+          <path
+            fill="#E76F00"
+            d="M162.439.371s35.887 35.9-34.037 91.101c-56.071 44.282-12.786 69.53-.023 98.377c-32.73-29.53-56.75-55.526-40.635-79.72C111.395 74.612 176.918 57.393 162.439.37"
+          />
+          <path
+            fill="#5382A1"
+            d="M95.268 344.665c62.199 3.982 157.712-2.209 159.974-31.64c0 0-4.348 11.158-51.404 20.018c-53.088 9.99-118.564 8.824-157.399 2.421c.001 0 7.95 6.58 48.83 9.201"
+          />
         </svg>
       }
     >
       {javaDescription}
     </Card>
+    <Card
+      title="PHP"
+      href={phpUrl}
+      icon={
+        <svg
+          width="50px"
+          height="50px"
+          viewBox="0 0 32 32"
+          xmlns="http://www.w3.org/2000/svg"
+        >
+          <defs>
+            <linearGradient
+              id="a"
+              x1="-134.514"
+              y1="-206.113"
+              x2="-134.455"
+              y2="-206.235"
+              gradientTransform="matrix(247.636, 0, 0, -153.765, 33318.948, -31686.704)"
+              gradientUnits="userSpaceOnUse"
+            >
+              <stop offset="0" stop-color="#8a9fe0" />
+              <stop offset="0.588" stop-color="#7182b8" />
+              <stop offset="1" stop-color="#576490" />
+            </linearGradient>
+          </defs>
+          <path
+            d="M14.486,20.381a17.345,17.345,0,0,1-.046,3.133.835.835,0,0,1-.439.709c-.831.617-3.616.765-3.963-.546-.128-.005-.026-.429-.148-.413a1.561,1.561,0,0,1-1.2-.735c.005-1.434.163-6.607-2.4-5.214a2.506,2.506,0,0,0-1.168,1.429,4.91,4.91,0,0,0-.24,1.643c-.02.714.158,1.495.184,2.352.01.383.071.48-.214.806-.459.525-1.26.082-1.693-.495a1.893,1.893,0,0,1-.291-.969,31.065,31.065,0,0,1,1-11.148c.367-1.23.495-1.408,1.663-1.684a12.948,12.948,0,0,1,4.05-.24c1.051-.342,3.545-2.194,4.621-.724a12.527,12.527,0,0,1,9.579,1.75,37.083,37.083,0,0,0,4.259.077c.2-.128.434-.265.638-.383a1.381,1.381,0,0,1,.495-.209c.23-.036.53-.046.6.24a3.292,3.292,0,0,1,.061.893.808.808,0,0,1-.643.76,4.02,4.02,0,0,1-1.148-.372c-1.3.036-2.1-.036-3.4,0,.209.224.2.372.352.668a6.381,6.381,0,0,1-.775,5.979c-.092,1.49.02,2.995.031,4.49.005.515.041,1.005-.444,1.347a3.263,3.263,0,0,1-2.867.24,2.523,2.523,0,0,1-.668-.556,2.807,2.807,0,0,1-.5.01,1.213,1.213,0,0,1-.689-.505,3.606,3.606,0,0,1-.235-.525c0-.7-.026-.974-.026-1.673a10.67,10.67,0,0,1-4.346-.122Z"
+            fill="#ccc"
+          />
+          <path
+            d="M12.095,24.839a3.748,3.748,0,0,1-1.217-.184,1.452,1.452,0,0,1-.972-.864.46.46,0,0,1-.1-.322l0-.045a1.8,1.8,0,0,1-1.25-.811l-.024-.039,0-.26c.009-1.182.032-4.323-1.034-4.962a1.1,1.1,0,0,0-1.128.1,2.356,2.356,0,0,0-1.1,1.349,4.783,4.783,0,0,0-.228,1.588,8.525,8.525,0,0,0,.085,1.2c.043.366.087.746.1,1.145,0,.059,0,.11.007.156a.849.849,0,0,1-.26.76.817.817,0,0,1-.665.288,1.849,1.849,0,0,1-1.276-.792,1.973,1.973,0,0,1-.322-1.053A31.068,31.068,0,0,1,3.719,10.887c.375-1.255.54-1.5,1.779-1.793a13.117,13.117,0,0,1,4.068-.247,8.378,8.378,0,0,0,.875-.4c1.232-.616,2.91-1.453,3.831-.334a12.633,12.633,0,0,1,9.567,1.768A36.054,36.054,0,0,0,28,9.953c.2-.123.412-.251.606-.363l.056-.032a1.366,1.366,0,0,1,.494-.2c.444-.069.7.053.777.361a3.477,3.477,0,0,1,.065.939.97.97,0,0,1-.791.909l-.026,0-.025-.007c-.085-.022-.171-.042-.26-.062A3.127,3.127,0,0,1,28,11.2c-.633.016-1.155.007-1.659,0-.433-.007-.878-.015-1.394-.007.032.063.055.124.08.186a2.467,2.467,0,0,0,.112.256,6.533,6.533,0,0,1-.761,6.126c-.056.966-.027,1.957,0,2.916.015.491.03,1,.033,1.5v.086a1.448,1.448,0,0,1-.513,1.393,3.4,3.4,0,0,1-3.02.257,1.8,1.8,0,0,1-.564-.437c-.035-.036-.07-.072-.106-.106-.049,0-.1.006-.145.011a.952.952,0,0,1-.33-.006,1.375,1.375,0,0,1-.783-.571,1.779,1.779,0,0,1-.171-.361c-.023-.061-.047-.123-.076-.188l-.014-.031v-.034c0-.347-.006-.594-.013-.832-.005-.2-.01-.4-.012-.659a10.815,10.815,0,0,1-4-.092,17.55,17.55,0,0,1-.065,2.931.984.984,0,0,1-.5.813A3.748,3.748,0,0,1,12.095,24.839Zm-1.969-1.318h.036l.03.114a1.106,1.106,0,0,0,.791.718,3.912,3.912,0,0,0,2.922-.259.687.687,0,0,0,.375-.6,17.157,17.157,0,0,0,.055-2.976l-.085-.024L14.6,19.8l.041.463a10.678,10.678,0,0,0,4.169.088l.181-.024v.182c0,.347.006.594.013.832s.012.473.013.807c.025.059.047.116.069.171a1.524,1.524,0,0,0,.139.3,1.057,1.057,0,0,0,.6.44.729.729,0,0,0,.216,0,1.888,1.888,0,0,1,.244-.013l.06,0,.044.041c.054.05.108.105.162.16a1.537,1.537,0,0,0,.46.366,3.1,3.1,0,0,0,2.712-.224c.388-.274.383-.65.377-1.127v-.087c0-.5-.018-1-.033-1.492-.029-.987-.059-2.008,0-3.009l0-.066.05-.044a6.184,6.184,0,0,0,.739-5.785,2.755,2.755,0,0,1-.126-.287.911.911,0,0,0-.2-.346l-.241-.259.353-.01c.654-.018,1.188-.009,1.706,0s1.045.018,1.691,0h.047l.04.025a2.716,2.716,0,0,0,.835.289c.082.019.163.037.242.057a.671.671,0,0,0,.471-.609,3.141,3.141,0,0,0-.058-.847c-.014-.061-.041-.176-.416-.117a1.065,1.065,0,0,0-.384.158l-.056.032c-.2.114-.429.253-.631.379l-.037.023h-.043a36.326,36.326,0,0,1-4.278-.077l-.042,0-.035-.024a12.347,12.347,0,0,0-9.461-1.725l-.1.018-.059-.08c-.747-1.02-2.334-.227-3.493.352a7.889,7.889,0,0,1-.95.43l-.032.01-.033,0a12.792,12.792,0,0,0-4,.236c-1.121.264-1.2.4-1.547,1.574a30.75,30.75,0,0,0-1,11.09,1.683,1.683,0,0,0,.258.884,1.551,1.551,0,0,0,1.033.666.5.5,0,0,0,.413-.179.552.552,0,0,0,.182-.532c0-.049-.006-.1-.007-.164-.011-.386-.055-.758-.1-1.118a8.754,8.754,0,0,1-.087-1.243,5.022,5.022,0,0,1,.251-1.7,2.67,2.67,0,0,1,1.24-1.509,1.4,1.4,0,0,1,1.444-.1c1.223.733,1.2,3.89,1.19,5.238v.167a1.4,1.4,0,0,0,1.028.622.2.2,0,0,1,.15.045.4.4,0,0,1,.1.3C10.123,23.471,10.124,23.5,10.126,23.521Zm-.216-.1h0Z"
+            fill="#ccc"
+          />
+          <path
+            d="M13.891,19.981a17.345,17.345,0,0,1-.046,3.133.835.835,0,0,1-.439.709c-.831.617-3.616.765-3.963-.546-.128-.005-.026-.429-.148-.413a1.561,1.561,0,0,1-1.2-.735c.005-1.434.163-6.607-2.4-5.214a2.506,2.506,0,0,0-1.168,1.429,4.91,4.91,0,0,0-.24,1.643c-.02.714.158,1.495.184,2.352.01.383.071.48-.214.806-.459.525-1.26.082-1.693-.495a1.893,1.893,0,0,1-.291-.969,31.065,31.065,0,0,1,1-11.148c.367-1.23.495-1.408,1.663-1.684a12.948,12.948,0,0,1,4.05-.24c1.051-.342,3.545-2.194,4.621-.724a12.527,12.527,0,0,1,9.579,1.75,37.083,37.083,0,0,0,4.259.077c.2-.128.434-.265.638-.383a1.381,1.381,0,0,1,.495-.209c.23-.036.53-.046.6.24a3.292,3.292,0,0,1,.061.893.808.808,0,0,1-.643.76,4.02,4.02,0,0,1-1.148-.372c-1.3.036-2.1-.036-3.4,0,.209.224.2.372.352.668a6.381,6.381,0,0,1-.775,5.979c-.092,1.49.02,2.995.031,4.49.005.515.041,1.005-.444,1.347a3.263,3.263,0,0,1-2.867.24,2.523,2.523,0,0,1-.668-.556,2.807,2.807,0,0,1-.5.01,1.213,1.213,0,0,1-.689-.505,3.606,3.606,0,0,1-.235-.525c0-.7-.026-.974-.026-1.673a10.67,10.67,0,0,1-4.346-.122Z"
+            fill="#373435"
+          />
+          <path
+            d="M11.5,24.439a3.748,3.748,0,0,1-1.217-.184,1.452,1.452,0,0,1-.972-.864.46.46,0,0,1-.1-.322l0-.045a1.8,1.8,0,0,1-1.25-.811l-.024-.039,0-.26c.009-1.182.032-4.323-1.034-4.962a1.1,1.1,0,0,0-1.128.1,2.356,2.356,0,0,0-1.1,1.349,4.783,4.783,0,0,0-.228,1.588,8.522,8.522,0,0,0,.085,1.2c.043.367.087.746.1,1.146,0,.059,0,.11.007.156a.849.849,0,0,1-.26.76.816.816,0,0,1-.665.288,1.849,1.849,0,0,1-1.276-.792,1.974,1.974,0,0,1-.322-1.053A31.068,31.068,0,0,1,3.124,10.487c.375-1.255.54-1.5,1.779-1.793a13.115,13.115,0,0,1,4.068-.247,8.378,8.378,0,0,0,.875-.4c1.232-.616,2.91-1.454,3.831-.334a12.634,12.634,0,0,1,9.567,1.769,36.037,36.037,0,0,0,4.156.074c.195-.121.413-.252.606-.363l.056-.032a1.366,1.366,0,0,1,.494-.2c.444-.069.7.053.777.361a3.476,3.476,0,0,1,.065.939.97.97,0,0,1-.791.909l-.026,0-.025-.007c-.085-.022-.171-.042-.26-.062a3.127,3.127,0,0,1-.889-.3c-.633.016-1.155.007-1.659,0-.433-.007-.878-.015-1.394-.007.032.063.055.124.08.186a2.467,2.467,0,0,0,.112.256,6.534,6.534,0,0,1-.761,6.126c-.056.966-.027,1.957,0,2.915.014.492.029,1,.033,1.5v.086a1.448,1.448,0,0,1-.512,1.393,3.4,3.4,0,0,1-3.02.257,1.8,1.8,0,0,1-.564-.437c-.035-.036-.07-.072-.106-.106-.049,0-.1.006-.145.011a.95.95,0,0,1-.33-.006,1.375,1.375,0,0,1-.783-.571,1.769,1.769,0,0,1-.171-.361c-.023-.061-.047-.123-.076-.188l-.014-.031v-.034c0-.347-.006-.594-.013-.832-.005-.2-.011-.4-.012-.659a10.817,10.817,0,0,1-4-.092A17.56,17.56,0,0,1,14,23.135a.984.984,0,0,1-.5.813A3.748,3.748,0,0,1,11.5,24.439ZM9.531,23.121h.036l.03.114a1.106,1.106,0,0,0,.791.718,3.911,3.911,0,0,0,2.922-.259.687.687,0,0,0,.375-.6,17.162,17.162,0,0,0,.055-2.976l-.085-.024L14,19.405l.041.463a10.679,10.679,0,0,0,4.169.088l.181-.024v.182c0,.347.006.594.013.832s.012.473.013.807c.025.059.047.116.069.172a1.514,1.514,0,0,0,.139.3,1.057,1.057,0,0,0,.6.44.722.722,0,0,0,.216,0,1.888,1.888,0,0,1,.244-.013l.06,0,.044.041c.054.05.108.1.162.16a1.539,1.539,0,0,0,.46.366,3.1,3.1,0,0,0,2.712-.224c.388-.274.383-.65.377-1.127v-.087c0-.5-.018-1-.033-1.493-.029-.987-.059-2.007,0-3.008l0-.066.05-.044a6.185,6.185,0,0,0,.739-5.785,2.755,2.755,0,0,1-.126-.287.911.911,0,0,0-.2-.346l-.241-.259.353-.01c.654-.018,1.188-.009,1.706,0s1.045.018,1.691,0h.047l.04.025a2.716,2.716,0,0,0,.835.289c.082.019.163.037.242.057a.671.671,0,0,0,.471-.609,3.144,3.144,0,0,0-.058-.847c-.014-.061-.041-.175-.416-.117a1.064,1.064,0,0,0-.384.158l-.057.032c-.2.115-.431.254-.631.379L27.5,9.87h-.043a36.353,36.353,0,0,1-4.278-.077l-.042,0L23.1,9.767a12.347,12.347,0,0,0-9.461-1.725l-.1.018-.059-.08c-.747-1.02-2.334-.227-3.493.352a7.889,7.889,0,0,1-.95.43l-.032.01-.033,0a12.788,12.788,0,0,0-4,.236c-1.121.264-1.2.4-1.547,1.574a30.75,30.75,0,0,0-1,11.09,1.683,1.683,0,0,0,.258.884,1.551,1.551,0,0,0,1.033.666.493.493,0,0,0,.413-.179.552.552,0,0,0,.182-.532c0-.049-.006-.1-.007-.164-.011-.386-.055-.758-.1-1.118a8.743,8.743,0,0,1-.087-1.243,5.022,5.022,0,0,1,.251-1.7,2.67,2.67,0,0,1,1.24-1.509,1.4,1.4,0,0,1,1.444-.1c1.223.733,1.2,3.89,1.19,5.238v.167A1.4,1.4,0,0,0,9.28,22.7a.2.2,0,0,1,.15.045.4.4,0,0,1,.1.3C9.528,23.071,9.529,23.1,9.531,23.121Zm-.216-.1h0Z"
+            fill="#373435"
+          />
+          <path
+            d="M18.572,19.946a4.782,4.782,0,0,0,.946-.189,11.582,11.582,0,0,1,.137,2.749,1.177,1.177,0,0,1-1.134-.663A8.774,8.774,0,0,1,18.572,19.946Z"
+            fill="#6978ab"
+          />
+          <path
+            d="M19.622,22.666a1.33,1.33,0,0,1-1.242-.749l-.015-.028,0-.032a8.978,8.978,0,0,1,.052-1.932l.016-.124.124-.014a4.7,4.7,0,0,0,.915-.182l.164-.053.04.168a10.177,10.177,0,0,1,.147,2.484l-.008.459-.154,0Zm-.944-.87a1,1,0,0,0,.821.545l0-.144a10.985,10.985,0,0,0-.1-2.238,5.036,5.036,0,0,1-.683.13A8.609,8.609,0,0,0,18.677,21.8Z"
+            fill="#373435"
+          />
+          <path
+            d="M4.052,22.683c-.225-1.474-.454-4.075.6-5.315a3.452,3.452,0,0,1,.27-.321c1.663-1.566,3.112-.219,3.505,1.515a27.314,27.314,0,0,1,.051,3.295,1.109,1.109,0,0,0,1.051.6c.153.316.112.551.286.76a2.5,2.5,0,0,0,2.7.694,8.441,8.441,0,0,0,.913-.454,10.14,10.14,0,0,0-.1-4.045c0-.184-.061-.306-.061-.49a.626.626,0,0,1,.311.138c-.2.734,2.556,1.239,5.771.352.036-.128-.026-.286.051-.332a.4.4,0,0,1,.337-.041c.015.235.02.464.036.7a4.654,4.654,0,0,0,.75.01.838.838,0,0,1-.6.214c.056,0-.031.107.02.117.148.036.429-.02.546.031-.219.128-.464.056-.612.2.036.78.056,1.617.087,2.4a2.591,2.591,0,0,0,3.311-.148,28.633,28.633,0,0,0-.1-4.7c-.117-.015-.235-.036-.352-.051,1.827-2.458,2.179-4.973.648-7.243-.015-.1-.082-.2-.1-.3,1.332-.051,2.7.087,4.036.036a6.478,6.478,0,0,0,1.112.311c.393-.138.464-1.229.077-1.107s-.6.367-1.015.52c-1.531,0-3.23-.061-4.76-.061a9.5,9.5,0,0,0-9-1.551,8.371,8.371,0,0,1,.26,6.427c-.087.286-1.408,1.122-.327.209,1.092-.928.408-7.375-.934-7.386a6.327,6.327,0,0,0-4.25,1.7c-.209-.224-.194-.133-.1-.449a9.863,9.863,0,0,0-3.4.3,1.428,1.428,0,0,0-1.3.949,33.949,33.949,0,0,0-1.2,11.094,4.574,4.574,0,0,0,.352,1.3c.6.658.924.469,1.123.122Z"
+            fill="url(#a)"
+          />
+          <path
+            d="M6.446,10.422a2.187,2.187,0,0,0-1.063-.149.144.144,0,0,0-.153.1.2.2,0,0,0-.02.154c.031.087.036.082.112.1a.648.648,0,0,0,.3-.026.883.883,0,0,1,.746-.036c.112-.005.123-.051.087-.139Z"
+            fill="#373435"
+          />
+          <path
+            d="M5.406,10.791a.566.566,0,0,1-.118-.012l-.013,0a.246.246,0,0,1-.217-.2.367.367,0,0,1,.031-.284.294.294,0,0,1,.283-.18,2.335,2.335,0,0,1,1.1.149h.082l.041.1a.237.237,0,0,1-.227.359H6.344l-.027-.008a.722.722,0,0,0-.62.022l-.018.011-.02.005A.989.989,0,0,1,5.406,10.791Zm-.044-.323a.5.5,0,0,0,.2-.02l.054-.027c-.07,0-.141,0-.213.011H5.377l-.006.012A.075.075,0,0,0,5.362,10.468Z"
+            fill="#373435"
+          />
+          <path
+            d="M5.622,11.687a.549.549,0,0,1,.507-.311c.02-.128,0-.2-.164-.2a1.535,1.535,0,0,0-.578.51,1.051,1.051,0,0,0-.077.6.538.538,0,0,0,.2.352.666.666,0,0,0,.752-.031c.358-.209.716-.806.087-1.031a.963.963,0,0,0-.732.153c-.01.005-.015-.015,0-.041Z"
+            fill="#373435"
+          />
+          <path
+            d="M5.816,12.906a.622.622,0,0,1-.408-.142.7.7,0,0,1-.256-.458,1.154,1.154,0,0,1,.1-.7,1.7,1.7,0,0,1,.635-.568l.035-.021H5.96a.338.338,0,0,1,.269.095.348.348,0,0,1,.058.289h0a.683.683,0,0,1,.564.524.975.975,0,0,1-.508.823A1.067,1.067,0,0,1,5.816,12.906ZM5.493,11.84a1.082,1.082,0,0,0-.024.432.38.38,0,0,0,.145.248c.193.161.506-.011.567-.047a.674.674,0,0,0,.352-.518c-.009-.1-.089-.172-.237-.225a.824.824,0,0,0-.593.138l-.013.007-.107.054-.088-.089Z"
+            fill="#373435"
+          />
+          <path
+            d="M5.9,12.381a.4.4,0,0,0,.021.107.211.211,0,0,0,.021.046.215.215,0,0,1-.2.02c-.221-.1-.205-.41-.092-.578a.671.671,0,0,1,.529-.292c.118.061.154.118.092.133a.337.337,0,0,0-.1.036.183.183,0,0,0-.1.113c.051.015.077,0,.123.02v.159a.24.24,0,0,0-.159-.02c-.1.031-.139.174-.139.261Z"
+            fill="#fefefe"
+          />
+          <path
+            d="M6.323,16.459A2.19,2.19,0,0,0,8,13.834a1.1,1.1,0,0,1-.511-.138c-.01-.066-.015-.133-.026-.2.414.2,1,.26.924-.373.056-.015.143-.02.2-.036-.02.444-.1.485-.373.674a3.01,3.01,0,0,1-.9,2.666.881.881,0,0,0,.036.414,1.233,1.233,0,0,0-1.026-.373Z"
+            fill="#373435"
+          />
+          <path
+            d="M7.632,17.391l-.4-.442a1.081,1.081,0,0,0-.906-.32l-.162,0v-.28l.113-.045a2.02,2.02,0,0,0,1.584-2.327,1.028,1.028,0,0,1-.458-.147l-.062-.039L7.33,13.72c-.005-.035-.01-.07-.014-.105s-.007-.062-.012-.094l-.046-.3.273.132a.734.734,0,0,0,.625.08c.064-.045.088-.143.071-.291l-.015-.136.132-.036a.994.994,0,0,1,.119-.022.721.721,0,0,0,.08-.014l.212-.058-.01.219c-.021.456-.121.571-.361.742a3.172,3.172,0,0,1-.925,2.669.941.941,0,0,0,.035.252Zm-.7-1.008a1.2,1.2,0,0,1,.21.09.431.431,0,0,1,.021-.1l.011-.032.023-.025q.128-.137.237-.275A2.643,2.643,0,0,1,6.932,16.383Z"
+            fill="#373435"
+          />
+          <path
+            d="M22.157,23.213c-.025-.377-.071-.708-.082-1.086-.025-.866-.683-1.055-.719-.189-.02.454,0,.882,0,1.31A2.244,2.244,0,0,0,22.157,23.213Z"
+            fill="#8093d0"
+          />
+          <path
+            d="M21.739,23.32c-.1,0-.194-.006-.289-.012L21.3,23.3v-.05c0-.142,0-.283,0-.425,0-.286-.009-.582,0-.887.019-.453.2-.614.361-.614h0c.213,0,.447.283.463.8.006.231.026.442.046.665.013.136.025.274.035.418l0,.043-.041.012A1.523,1.523,0,0,1,21.739,23.32ZM21.41,23.2l.048,0a1.993,1.993,0,0,0,.643-.029c-.009-.128-.021-.251-.032-.372-.021-.225-.04-.437-.047-.672-.013-.431-.2-.7-.357-.7h0c-.108,0-.239.134-.255.512-.014.3-.009.6,0,.881C21.408,22.948,21.41,23.073,21.41,23.2Z"
+            fill="#373435"
+          />
+          <path
+            d="M21.368,23.257a6.358,6.358,0,0,1-.081-1.317c.056-.8-.7-1.643-.751-.158a7.955,7.955,0,0,0,.051,1.3A5.155,5.155,0,0,0,21.368,23.257Z"
+            fill="#8093d0"
+          />
+          <path
+            d="M21.429,23.321l-.069-.011a5.145,5.145,0,0,1-.79-.175l-.032-.011,0-.033a7.975,7.975,0,0,1-.051-1.31c.016-.479.1-.763.263-.845a.221.221,0,0,1,.234.023,1.2,1.2,0,0,1,.361.985A5.475,5.475,0,0,0,21.4,23.1Zm-.794-.277a5,5,0,0,0,.671.15l-.01-.083a5.645,5.645,0,0,1-.063-1.174,1.1,1.1,0,0,0-.313-.889.119.119,0,0,0-.126-.018c-.055.028-.185.159-.206.754A7.9,7.9,0,0,0,20.635,23.044Z"
+            fill="#373435"
+          />
+          <path
+            d="M20.588,23.15l-.107-1.7c-.077-1.269-.587-1.121-.628-.076-.02.494.02.764-.026,1.259.24.163.49.484.761.51Z"
+            fill="#8093d0"
+          />
+          <path
+            d="M20.583,23.2a1.1,1.1,0,0,1-.555-.331,2.5,2.5,0,0,0-.23-.188l-.026-.018,0-.031a6.217,6.217,0,0,0,.021-.72c0-.162,0-.329,0-.536.021-.533.162-.879.359-.881h0c.2,0,.338.357.374.956l.107,1.7h0v0l-.054,0Zm-.7-.589c.072.052.144.116.215.178a1.28,1.28,0,0,0,.432.293l-.1-1.624c-.038-.629-.181-.856-.268-.856h0c-.09,0-.233.249-.253.779-.009.2-.006.371,0,.531A6.444,6.444,0,0,1,19.883,22.609Z"
+            fill="#373435"
+          />
+          <path
+            d="M11.865,24.028a7.005,7.005,0,0,0-.061-1.191c-.214-.92-.484-1.033-.8-.353v1.528a3.474,3.474,0,0,0,.862.01Z"
+            fill="#8093d0"
+          />
+          <path
+            d="M11.542,24.1c-.166,0-.332-.015-.495-.03l-.1-.009,0-1.6c.153-.329.3-.482.448-.466.182.019.326.282.453.829l.01.087a6.605,6.605,0,0,1,.053,1.118h-.052l.007.046A2.073,2.073,0,0,1,11.542,24.1Zm-.486-.136h0a3.437,3.437,0,0,0,.757.013,6.638,6.638,0,0,0-.054-1.053l-.009-.081c-.146-.627-.288-.734-.359-.741-.055,0-.168.039-.335.395Z"
+            fill="#373435"
+          />
+          <path
+            d="M10.3,23.776c.005-.586.01-.974.01-1.56.214-.862.433-.775.647.26.005.556.01.918.01,1.473a1.647,1.647,0,0,1-.673-.173Z"
+            fill="#8093d0"
+          />
+          <path
+            d="M11.017,24.009l-.09-.01a1.627,1.627,0,0,1-.663-.177l-.175-.1h.154l0-.3c0-.41.007-.749.007-1.211l0-.013c.108-.434.214-.628.345-.628h0c.1,0,.241.105.4.89l0,.346c0,.385.007.7.007,1.139Zm-.667-.262a1.517,1.517,0,0,0,.561.142c0-.406,0-.711-.007-1.078l0-.335c-.157-.753-.277-.794-.3-.794s-.109.012-.241.54c0,.459,0,.8-.007,1.206Z"
+            fill="#373435"
+          />
+          <path
+            d="M9.5,22.623c.031-.49.133-.985.163-1.475-.2-.97-.418-1.143-.647-.51-.01.628-.015,1.261-.025,1.889a.711.711,0,0,0,.51.1Z"
+            fill="#8093d0"
+          />
+          <path
+            d="M9.373,22.7a.8.8,0,0,1-.348-.1l-.084-.038v-.035q.008-.471.013-.944t.013-.945l0-.017c.1-.287.206-.416.326-.408s.259.121.424.926v.014c-.015.247-.049.5-.082.741s-.066.49-.081.732v.046l-.042.009A.679.679,0,0,1,9.373,22.7Zm-.324-.2.02.009a.61.61,0,0,0,.385.082c.016-.235.048-.474.08-.705s.065-.486.081-.727c-.157-.763-.289-.831-.326-.834-.02,0-.1.017-.215.33q-.008.466-.013.935T9.049,22.492Z"
+            fill="#373435"
+          />
+          <path
+            d="M19.021,22.468c.041-.521-.015-.955,0-1.465.015-.618.626-.439.652.128s.056.858.087,1.424a1.309,1.309,0,0,1-.733-.087Z"
+            fill="#8093d0"
+          />
+          <path
+            d="M19.463,22.618a.922.922,0,0,1-.451-.1h-.044v-.057a7.342,7.342,0,0,0,.006-.836c-.006-.2-.013-.407-.006-.626.008-.322.167-.438.313-.439h0c.2,0,.427.215.442.566.015.289.03.5.044.721s.028.423.043.7l0,.054-.155.006C19.592,22.615,19.527,22.618,19.463,22.618Zm-.387-.184a1.1,1.1,0,0,0,.579.072l.048,0c-.014-.253-.027-.451-.04-.648-.014-.217-.028-.433-.044-.723s-.183-.465-.336-.465h0c-.125,0-.2.127-.208.336s0,.421.006.62A7.778,7.778,0,0,1,19.076,22.434Z"
+            fill="#373435"
+          />
+          <path
+            d="M18.989,22.487c-.015-.382-.01-.841-.025-1.223.036-.525-.326-1.3-.468-.438a8.571,8.571,0,0,0-.081.963A4.066,4.066,0,0,0,18.989,22.487Z"
+            fill="#b9c5ea"
+          />
+          <path
+            d="M19.046,22.595l-.089-.064A2.556,2.556,0,0,1,18.5,22c-.048-.067-.092-.128-.128-.174l-.013-.016v-.02c.007-.1.012-.2.016-.28a5.486,5.486,0,0,1,.066-.688c.018-.112.074-.452.253-.43.2.024.343.558.321.88.008.186.01.4.013.607s.005.42.013.61Zm-.578-.822c.035.045.075.1.119.162a3.567,3.567,0,0,0,.345.433c0-.158-.007-.327-.009-.491,0-.206-.005-.42-.013-.61.025-.372-.14-.763-.227-.773-.019-.006-.088.054-.136.341a5.4,5.4,0,0,0-.065.676C18.478,21.591,18.474,21.676,18.468,21.772Z"
+            fill="#373435"
+          />
+          <path
+            d="M14.443,15.459c.26-1.24.515-2.48.775-3.725.041-.291.117-.551.423-.577h.372c.224,0,.352.133.372.4l-.076.551c.01.225.148.352.423.373.372.015.75.036,1.122.051.561.036.938.276.9.975-.117.617-.235,1.235-.352,1.847a.725.725,0,0,1-.474.648c-.168-.01-.357.01-.525,0-.291.015-.459-.092-.352-.475.107-.485.24-1.092.352-1.577.041-.577-.173-.607-.4-.648-.194-.026-.382,0-.576-.026-.286.041-.393.316-.474.623-.122.515-.25,1.031-.372,1.551-.056.281-.117.464-.326.551h-.622q-.352-.077-.2-.551Z"
+            fill="#373435"
+          />
+          <path
+            d="M17.509,16.11c-.037,0-.073,0-.109,0a.468.468,0,0,1-.415-.137.511.511,0,0,1-.039-.473l.061-.278c.093-.422.2-.893.288-1.286.031-.465-.094-.488-.3-.526-.186-.025-.365,0-.565-.024-.2.036-.291.235-.373.542-.054.227-.11.458-.166.689-.069.286-.138.572-.206.86s-.123.514-.389.625l-.02.008-.666,0a.4.4,0,0,1-.276-.185.616.616,0,0,1,0-.5l.033-.1q.2-.969.4-1.939.172-.83.345-1.661c.028-.2.087-.625.519-.661h.381c.164,0,.445.064.478.5v.011l-.077.552c.007.113.054.242.324.262l.561.025.557.025a.928.928,0,0,1,1,1.087l0,.014c-.117.618-.235,1.235-.352,1.848a.829.829,0,0,1-.543.728l-.02.007h-.022c-.079,0-.164,0-.253,0C17.614,16.108,17.561,16.11,17.509,16.11Zm-.108-.216h.006c.079,0,.164,0,.253,0s.168,0,.25,0a.625.625,0,0,0,.385-.557q.176-.92.351-1.844c.031-.562-.208-.818-.8-.855l-.556-.025-.563-.026c-.44-.033-.518-.311-.525-.474V12.1l.076-.549c-.023-.256-.154-.289-.265-.289h-.372c-.184.016-.27.143-.318.485-.117.562-.232,1.115-.347,1.668q-.214,1.033-.43,2.064l-.04.193-.012-.012a.261.261,0,0,0,.023.151.187.187,0,0,0,.126.081h.587c.143-.068.192-.2.244-.466.069-.292.138-.579.207-.865q.084-.346.166-.691c.061-.228.172-.648.563-.7l.014,0,.015,0c.182.024.372,0,.576.026l.014,0c.286.052.519.145.476.759l0,.017c-.091.394-.2.868-.289,1.292l-.063.284c-.04.143-.04.241,0,.289s.157.061.243.057Z"
+            fill="#fefefe"
+          />
+          <path
+            d="M9.624,16.894c.255-1.322.515-2.644.771-3.961a.426.426,0,0,1,.449-.449h2.348a1.231,1.231,0,0,1,1.107.623,1.587,1.587,0,0,1,.189.934,2.35,2.35,0,0,1-.694,1.465,2.186,2.186,0,0,1-1.148.5c-.4.01-.8.015-1.2.026-.23-.02-.459.041-.515.225-.071.25-.122.5-.194.745a.42.42,0,0,1-.265.23c-.23.005-.464.005-.694.01C9.532,17.246,9.583,17.1,9.624,16.894Zm1.638-2.266c.066-.347.148-.74.209-1.046a.452.452,0,0,1,.449-.3,1.825,1.825,0,0,1,.715.092.766.766,0,0,1,.383,1.082,1.437,1.437,0,0,1-.852.7,1.651,1.651,0,0,1-.51.051c-.439-.046-.475-.163-.4-.582Z"
+            fill="#373435"
+          />
+          <path
+            d="M9.766,17.348a.283.283,0,0,1-.232-.085c-.076-.091-.05-.214-.023-.344l.009-.045q.211-1.092.425-2.184.172-.882.343-1.762a.5.5,0,0,1,.138-.377.559.559,0,0,1,.423-.173h2.343a1.327,1.327,0,0,1,1.2.681,1.693,1.693,0,0,1,.2.99,2.458,2.458,0,0,1-.724,1.532l-.012.011a2.288,2.288,0,0,1-1.2.521c-.206.006-.407.009-.607.013l-.6.013h-.012c-.161-.014-.364.016-.4.15s-.065.244-.1.367-.062.25-.1.377a.509.509,0,0,1-.326.3l-.019.008h-.02l-.345.005-.349.005Zm-.067-.22a.226.226,0,0,0,.076.007l.352-.005.322,0c.108-.048.17-.1.187-.154.035-.123.065-.245.1-.368s.062-.25.1-.376c.065-.214.3-.329.621-.3l.594-.013.6-.013a2.083,2.083,0,0,0,1.08-.474,2.246,2.246,0,0,0,.659-1.392,1.487,1.487,0,0,0-.178-.879,1.144,1.144,0,0,0-1.018-.564H10.844a.343.343,0,0,0-.263.107.285.285,0,0,0-.08.226l0,.015,0,.015q-.172.887-.346,1.777-.213,1.091-.425,2.184l-.01.047a.541.541,0,0,0-.02.166Zm2.052-1.812c-.035,0-.07,0-.106,0a.636.636,0,0,1-.458-.179c-.089-.119-.081-.277-.035-.528l.036-.2.007.007c.035-.179.073-.363.108-.536l.073-.343a.555.555,0,0,1,.552-.36,1.889,1.889,0,0,1,.745.1.806.806,0,0,1,.472.449.99.99,0,0,1-.03.776l-.007.013a1.536,1.536,0,0,1-.911.745A2.067,2.067,0,0,1,11.75,15.316Zm-.413-.512a.307.307,0,0,0,.021.2c.035.046.133.076.308.095a1.579,1.579,0,0,0,.476-.049,1.322,1.322,0,0,0,.781-.645.775.775,0,0,0,.025-.6.6.6,0,0,0-.351-.331,1.712,1.712,0,0,0-.674-.085.34.34,0,0,0-.35.23l-.061.3c-.048.236-.1.493-.145.729Z"
+            fill="#fefefe"
+          />
+          <path
+            d="M18.545,16.894c.255-1.322.515-2.644.771-3.961a.426.426,0,0,1,.449-.449h2.348a1.231,1.231,0,0,1,1.107.623,1.587,1.587,0,0,1,.189.934,2.35,2.35,0,0,1-.694,1.465,2.186,2.186,0,0,1-1.148.5c-.4.01-.8.015-1.2.026-.23-.02-.459.041-.515.225-.071.25-.122.5-.194.745a.42.42,0,0,1-.265.23c-.23.005-.464.005-.694.01C18.453,17.246,18.5,17.1,18.545,16.894Zm1.638-2.266c.066-.347.148-.74.209-1.046a.452.452,0,0,1,.449-.3,1.825,1.825,0,0,1,.715.092.766.766,0,0,1,.383,1.082,1.437,1.437,0,0,1-.852.7,1.651,1.651,0,0,1-.51.051c-.439-.046-.475-.163-.4-.582Z"
+            fill="#373435"
+          />
+          <path
+            d="M18.687,17.348a.284.284,0,0,1-.232-.085c-.076-.091-.05-.214-.023-.344l.009-.045q.21-1.089.423-2.176.173-.886.345-1.77a.5.5,0,0,1,.138-.377.559.559,0,0,1,.423-.173h2.343a1.327,1.327,0,0,1,1.2.681,1.694,1.694,0,0,1,.2.99,2.459,2.459,0,0,1-.724,1.532l-.012.011a2.288,2.288,0,0,1-1.2.521c-.206.006-.407.009-.607.013l-.6.013h-.012c-.162-.014-.364.016-.4.15s-.065.244-.1.366-.062.251-.1.377a.509.509,0,0,1-.326.3l-.019.008h-.02l-.345.005-.349.005Zm-.067-.22a.238.238,0,0,0,.076.007l.352-.005.322,0c.108-.048.17-.1.187-.154.035-.123.066-.246.1-.368s.062-.249.1-.375c.065-.214.3-.329.621-.3l.594-.013.6-.013a2.083,2.083,0,0,0,1.08-.474,2.246,2.246,0,0,0,.659-1.392,1.486,1.486,0,0,0-.178-.879,1.144,1.144,0,0,0-1.018-.564H19.765a.341.341,0,0,0-.263.107.285.285,0,0,0-.08.226l0,.015,0,.015q-.173.891-.347,1.785-.212,1.087-.423,2.176h0l-.01.047a.541.541,0,0,0-.02.166Zm2.052-1.812c-.035,0-.07,0-.106,0a.636.636,0,0,1-.458-.179c-.089-.119-.081-.277-.035-.528l.036-.2.007.007c.035-.18.073-.365.108-.539l.073-.341a.552.552,0,0,1,.552-.36,1.9,1.9,0,0,1,.745.1.806.806,0,0,1,.472.449.99.99,0,0,1-.03.776l-.007.013a1.536,1.536,0,0,1-.911.745A2.067,2.067,0,0,1,20.672,15.316Zm-.414-.511a.307.307,0,0,0,.021.2c.035.046.133.076.308.095a1.58,1.58,0,0,0,.476-.049,1.322,1.322,0,0,0,.781-.645.775.775,0,0,0,.025-.6.6.6,0,0,0-.351-.331,1.709,1.709,0,0,0-.674-.085.341.341,0,0,0-.35.23l-.061.3c-.048.237-.1.495-.145.731Z"
+            fill="#fefefe"
+          />
+          <path
+            d="M3.425,22.906a1.615,1.615,0,0,1-.3-.393,1.41,1.41,0,0,1-.173-.735c-.26-4.433-.031-8.31,1.382-11.478.173-.388.2-.505.561-.684a7.429,7.429,0,0,1,3.452-.4c.036-.1.107-.2.076-.3a9.955,9.955,0,0,0-3.146.25c-.7.112-1.382.235-1.55,1.347-1.412,3.739-1.31,7.28-1.163,10.759a2.433,2.433,0,0,0,.112.74c.275.877.541.847.75.893Z"
+            fill="#ebefff"
+          />
+          <path
+            d="M8.848,22.351c0-.923-.076-1.846-.076-2.773a5.413,5.413,0,0,0-.341-1.545,7.481,7.481,0,0,0-.7-1.025,7.387,7.387,0,0,1,.7,4.92C8.573,22.07,8.7,22.213,8.848,22.351Z"
+            fill="#ebefff"
+          />
+          <path
+            d="M8.924,22.534l-.071-.027a1.536,1.536,0,0,1-.66-.542l-.069-.087h.065c.015-.331.009-.634,0-.928-.006-.31-.013-.63.005-.982l0-.059.059.009a.788.788,0,0,1,.69.6l0,.008v.008c-.005.344-.009.65-.013.955s-.008.622-.013.97Zm-.631-.614a1.519,1.519,0,0,0,.526.458c0-.316.008-.6.012-.891,0-.3.008-.607.013-.947a.672.672,0,0,0-.544-.505c-.014.324-.008.623,0,.913C8.3,21.255,8.31,21.572,8.293,21.92Z"
+            fill="#373435"
+          />
+          <path
+            d="M10.252,23.657a1.022,1.022,0,0,1-.5-.423c-.036-1.648-.067-3.3-.1-4.949l.251.25a6.049,6.049,0,0,1,.077,1.051l.077.2A37.7,37.7,0,0,0,10.252,23.657Z"
+            fill="#ebefff"
+          />
+          <path
+            d="M10.335,24.023,10.265,24a1.209,1.209,0,0,1-.673-.586L9.585,23.4V23.38c0-.549.01-1.117.01-1.673v-.014l.007-.012c.151-.275.281-.452.423-.424.111.022.236.151.32.935,0,.583-.01,1.177-.01,1.758Zm-.643-.65a1.124,1.124,0,0,0,.537.5c0-.557.005-1.124.01-1.674-.078-.729-.19-.829-.234-.838s-.13.047-.3.359C9.7,22.27,9.7,22.831,9.692,23.374Zm-.044.009h0Z"
+            fill="#373435"
+          />
+          <path
+            d="M8.5,18.057a.708.708,0,0,0-.036-.25c.041.01.082.015.122.026l.647.526a.377.377,0,0,0,.2-.2.27.27,0,0,1,.214.1c.01.419-.02.832-.01,1.25a.356.356,0,0,1,.122.225,7.181,7.181,0,0,1,.8.077c.015.066.036.107.051.174a4.038,4.038,0,0,0-.9,0v.189a2.838,2.838,0,0,1,.7.051c.01.056.015.082.025.138a2.831,2.831,0,0,0-.749.01c.031,1.031.041,2.052,0,3.088-.082-.194-.239-.383-.326-.577a19.57,19.57,0,0,0,.061-3.976A2.746,2.746,0,0,0,8.5,18.057Z"
+            fill="#373435"
+          />
+          <path
+            d="M9.544,23.524a1.979,1.979,0,0,0-.155-.274,2.414,2.414,0,0,1-.17-.3L9.2,22.909l.006-.045a19.407,19.407,0,0,0,.062-3.9,2.7,2.7,0,0,0-.852-.767l-.09-.058.02-.106a.343.343,0,0,0-.018-.113c-.007-.027-.013-.053-.018-.079l-.046-.245.242.06.052.011c.023,0,.047.009.07.015l.034.009.584.474a.156.156,0,0,0,.039-.057l.039-.1h.111a.427.427,0,0,1,.345.171l.027.039v.048c.005.213,0,.427-.005.633,0,.183-.009.372-.006.558a.572.572,0,0,1,.086.131c.166.007.33.029.49.049l.206.025.112.013.025.11a.73.73,0,0,0,.021.072c.01.031.021.063.03.1l.049.212-.217-.017-.039,0,.073.4-.211-.022a2.894,2.894,0,0,0-.569-.009c.032,1.14.03,2.082,0,2.954ZM9.53,22.86l.019.036q0-.108,0-.219Q9.542,22.769,9.53,22.86ZM9.315,18.5a1.989,1.989,0,0,1,.175.215c0-.115,0-.231,0-.346A.62.62,0,0,1,9.315,18.5Z"
+            fill="#373435"
+          />
+          <path
+            d="M9.121,8.964a3.473,3.473,0,0,0,1.307-.449,5.948,5.948,0,0,1,2.593-.75,1.8,1.8,0,0,0-1.2-.1A7.176,7.176,0,0,0,9.121,8.964Z"
+            fill="#ebefff"
+          />
+          <path
+            d="M14.114,8.41a10.412,10.412,0,0,1,6.65.3,9.77,9.77,0,0,0-6.624-.447C14.139,8.365,14.114,8.314,14.114,8.41Z"
+            fill="#ebefff"
+          />
+        </svg>
+      }
+    >
+      {phpDescription}
+    </Card>
+    <Card
+      title="Ruby"
+      href={rubyUrl}
+      icon={
+        <svg
+          width="40px"
+          height="40px"
+          viewBox="0 0 32 32"
+          xmlns="http://www.w3.org/2000/svg"
+        >
+          <defs>
+            <linearGradient
+              id="a"
+              x1="-235.957"
+              y1="-308.579"
+              x2="-235.986"
+              y2="-308.527"
+              gradientTransform="matrix(202.935, 0, 0, -202.78, 47910.461, -62541.16)"
+              gradientUnits="userSpaceOnUse"
+            >
+              <stop offset="0" stop-color="#fb7655" />
+              <stop offset="0.41" stop-color="#e42b1e" />
+              <stop offset="0.99" stop-color="#900" />
+              <stop offset="1" stop-color="#900" />
+            </linearGradient>
+            <linearGradient
+              id="b"
+              x1="-235.571"
+              y1="-309.087"
+              x2="-235.697"
+              y2="-309.041"
+              gradientTransform="matrix(60.308, 0, 0, -111.778, 14236.351, -34525.395)"
+              gradientUnits="userSpaceOnUse"
+            >
+              <stop offset="0" stop-color="#871101" />
+              <stop offset="0.99" stop-color="#911209" />
+              <stop offset="1" stop-color="#911209" />
+            </linearGradient>
+            <linearGradient
+              id="c"
+              x1="-235.896"
+              y1="-313.362"
+              x2="-235.937"
+              y2="-313.129"
+              gradientTransform="matrix(188.32, 0, 0, -21.986, 44447.302, -6856.882)"
+              xlink:href="#b"
+            />
+            <linearGradient
+              id="d"
+              x1="-233.515"
+              y1="-309.082"
+              x2="-233.497"
+              y2="-309.161"
+              gradientTransform="matrix(65.222, 0, 0, -97.1, 15237.802, -29991.814)"
+              gradientUnits="userSpaceOnUse"
+            >
+              <stop offset="0" stop-color="#ffffff" />
+              <stop offset="0.23" stop-color="#e57252" />
+              <stop offset="0.46" stop-color="#de3b20" />
+              <stop offset="0.99" stop-color="#a60003" />
+              <stop offset="1" stop-color="#a60003" />
+            </linearGradient>
+            <linearGradient
+              id="e"
+              x1="-235.314"
+              y1="-309.534"
+              x2="-235.31"
+              y2="-309.607"
+              gradientTransform="matrix(105.32, 0, 0, -106.825, 24798.925, -33053.152)"
+              gradientUnits="userSpaceOnUse"
+            >
+              <stop offset="0" stop-color="#ffffff" />
+              <stop offset="0.23" stop-color="#e4714e" />
+              <stop offset="0.56" stop-color="#be1a0d" />
+              <stop offset="0.99" stop-color="#a80d00" />
+              <stop offset="1" stop-color="#a80d00" />
+            </linearGradient>
+            <linearGradient
+              id="f"
+              x1="-235.882"
+              y1="-311.851"
+              x2="-235.869"
+              y2="-311.935"
+              gradientTransform="matrix(94.321, 0, 0, -66.418, 22271.499, -20707.004)"
+              gradientUnits="userSpaceOnUse"
+            >
+              <stop offset="0" stop-color="#ffffff" />
+              <stop offset="0.18" stop-color="#e46342" />
+              <stop offset="0.4" stop-color="#c82410" />
+              <stop offset="0.99" stop-color="#a80d00" />
+              <stop offset="1" stop-color="#a80d00" />
+            </linearGradient>
+            <linearGradient
+              id="g"
+              x1="-235.412"
+              y1="-321.074"
+              x2="-235.333"
+              y2="-320.958"
+              gradientTransform="matrix(70.767, 0, 0, -24.301, 16678.116, -7798.647)"
+              gradientUnits="userSpaceOnUse"
+            >
+              <stop offset="0" stop-color="#ffffff" />
+              <stop offset="0.54" stop-color="#c81f11" />
+              <stop offset="0.99" stop-color="#bf0905" />
+              <stop offset="1" stop-color="#bf0905" />
+            </linearGradient>
+            <linearGradient
+              id="h"
+              x1="-223.821"
+              y1="-310.116"
+              x2="-223.796"
+              y2="-310.18"
+              gradientTransform="matrix(18.177, 0, 0, -72.645, 4071.017, -22510.233)"
+              gradientUnits="userSpaceOnUse"
+            >
+              <stop offset="0" stop-color="#ffffff" />
+              <stop offset="0.31" stop-color="#de4024" />
+              <stop offset="0.99" stop-color="#bf190b" />
+              <stop offset="1" stop-color="#bf190b" />
+            </linearGradient>
+            <linearGradient
+              id="i"
+              x1="-235.561"
+              y1="-309.258"
+              x2="-235.424"
+              y2="-309.116"
+              gradientTransform="matrix(158.162, 0, 0, -157.937, 37256.313, -48819.382)"
+              gradientUnits="userSpaceOnUse"
+            >
+              <stop offset="0" stop-color="#bd0012" />
+              <stop offset="0.07" stop-color="#ffffff" />
+              <stop offset="0.17" stop-color="#ffffff" />
+              <stop offset="0.27" stop-color="#c82f1c" />
+              <stop offset="0.33" stop-color="#820c01" />
+              <stop offset="0.46" stop-color="#a31601" />
+              <stop offset="0.72" stop-color="#b31301" />
+              <stop offset="0.99" stop-color="#e82609" />
+              <stop offset="1" stop-color="#e82609" />
+            </linearGradient>
+            <linearGradient
+              id="j"
+              x1="-235.424"
+              y1="-309.143"
+              x2="-235.476"
+              y2="-309.126"
+              gradientTransform="matrix(127.074, 0, 0, -97.409, 29932.229, -30086.947)"
+              gradientUnits="userSpaceOnUse"
+            >
+              <stop offset="0" stop-color="#8c0c01" />
+              <stop offset="0.54" stop-color="#990c00" />
+              <stop offset="0.99" stop-color="#a80d0e" />
+              <stop offset="1" stop-color="#a80d0e" />
+            </linearGradient>
+            <linearGradient
+              id="k"
+              x1="-235.839"
+              y1="-309.604"
+              x2="-235.901"
+              y2="-309.555"
+              gradientTransform="matrix(94.011, 0, 0, -105.603, 22198.743, -32676.856)"
+              gradientUnits="userSpaceOnUse"
+            >
+              <stop offset="0" stop-color="#7e110b" />
+              <stop offset="0.99" stop-color="#9e0c00" />
+              <stop offset="1" stop-color="#9e0c00" />
+            </linearGradient>
+            <linearGradient
+              id="l"
+              x1="-235.854"
+              y1="-311.24"
+              x2="-235.891"
+              y2="-311.202"
+              gradientTransform="matrix(79.702, 0, 0, -81.791, 18827.397, -25447.905)"
+              gradientUnits="userSpaceOnUse"
+            >
+              <stop offset="0" stop-color="#79130d" />
+              <stop offset="0.99" stop-color="#9e120b" />
+              <stop offset="1" stop-color="#9e120b" />
+            </linearGradient>
+            <radialGradient
+              id="m"
+              cx="-235.882"
+              cy="-312.543"
+              r="0.076"
+              gradientTransform="matrix(93.113, 0, 0, -48.655, 21986.073, -15193.61)"
+              gradientUnits="userSpaceOnUse"
+            >
+              <stop offset="0" stop-color="#a80d00" />
+              <stop offset="0.99" stop-color="#7e0e08" />
+              <stop offset="1" stop-color="#7e0e08" />
+            </radialGradient>
+            <radialGradient
+              id="n"
+              cx="-235.282"
+              cy="-309.704"
+              r="0.097"
+              gradientTransform="matrix(97.434, 0, 0, -75.848, 22937.057, -23467.84)"
+              gradientUnits="userSpaceOnUse"
+            >
+              <stop offset="0" stop-color="#a30c00" />
+              <stop offset="0.99" stop-color="#800e08" />
+              <stop offset="1" stop-color="#800e08" />
+            </radialGradient>
+            <linearGradient
+              id="o"
+              x1="-231.241"
+              y1="-309.435"
+              x2="-231.299"
+              y2="-309.337"
+              gradientTransform="matrix(40.137, 0, 0, -81.143, 9286.998, -25078.589)"
+              gradientUnits="userSpaceOnUse"
+            >
+              <stop offset="0" stop-color="#8b2114" />
+              <stop offset="0.43" stop-color="#9e100a" />
+              <stop offset="0.99" stop-color="#b3100c" />
+              <stop offset="1" stop-color="#b3100c" />
+            </linearGradient>
+            <linearGradient
+              id="p"
+              x1="-235.898"
+              y1="-317.466"
+              x2="-235.831"
+              y2="-317.537"
+              gradientTransform="matrix(78.099, 0, 0, -32.624, 18447.361, -10353.553)"
+              gradientUnits="userSpaceOnUse"
+            >
+              <stop offset="0" stop-color="#b31000" />
+              <stop offset="0.44" stop-color="#910f08" />
+              <stop offset="0.99" stop-color="#791c12" />
+              <stop offset="1" stop-color="#791c12" />
+            </linearGradient>
+          </defs>
+          <path
+            d="M23.693,20.469,7.707,29.961l20.7-1.4L30,7.685Z"
+            fill="url(#a)"
+          />
+          <path d="M28.44,28.542,26.661,16.263l-4.846,6.4Z" fill="url(#b)" />
+          <path d="M28.464,28.542,15.43,27.519,7.776,29.934Z" fill="url(#c)" />
+          <path d="M7.794,29.937,11.05,19.27,3.885,20.8Z" fill="url(#d)" />
+          <path d="M21.813,22.7l-3-11.735L10.243,19Z" fill="url(#e)" />
+          <path d="M29.32,11.127l-8.1-6.619-2.257,7.3Z" fill="url(#f)" />
+          <path d="M25.53,2.148,20.763,4.782l-3.007-2.67Z" fill="url(#g)" />
+          <path d="M2,24.38l2-3.642L2.382,16.4Z" fill="url(#h)" />
+          <path
+            d="M2.274,16.263,3.9,20.873l7.062-1.584L19.024,11.8,21.3,4.569l-3.583-2.53-6.091,2.28C9.706,6.1,5.982,9.635,5.848,9.7s-2.459,4.464-3.574,6.562Z"
+            fill="#fff"
+          />
+          <path
+            d="M7.981,7.981C12.14,3.858,17.5,1.421,19.559,3.5s-.124,7.121-4.283,11.244S5.821,21.434,3.765,19.358,3.822,12.1,7.981,7.981Z"
+            fill="url(#i)"
+          />
+          <path
+            d="M7.794,29.933l3.231-10.7,10.729,3.447c-3.879,3.638-8.194,6.713-13.96,7.254Z"
+            fill="url(#j)"
+          />
+          <path
+            d="M19.038,11.774l2.754,10.91c3.24-3.407,6.149-7.07,7.573-11.6l-10.328.691Z"
+            fill="url(#k)"
+          />
+          <path
+            d="M29.337,11.139c1.1-3.327,1.357-8.1-3.841-8.985L21.231,4.509l8.106,6.629Z"
+            fill="url(#l)"
+          />
+          <path
+            d="M2,24.332c.153,5.49,4.114,5.572,5.8,5.62l-3.9-9.1L2,24.332Z"
+            fill="#9e1209"
+          />
+          <path
+            d="M19.053,11.791c2.49,1.531,7.509,4.6,7.61,4.661a17.552,17.552,0,0,0,2.619-5.343l-10.229.683Z"
+            fill="url(#m)"
+          />
+          <path
+            d="M11.021,19.232l4.319,8.332a27.924,27.924,0,0,0,6.385-4.88l-10.7-3.452Z"
+            fill="url(#n)"
+          />
+          <path
+            d="M3.887,20.861l-.612,7.287c1.155,1.577,2.743,1.714,4.409,1.591-1.205-3-3.614-9-3.8-8.878Z"
+            fill="url(#o)"
+          />
+          <path
+            d="M21.206,4.528l8.58,1.2c-.458-1.94-1.864-3.192-4.261-3.584l-4.319,2.38Z"
+            fill="url(#p)"
+          />
+        </svg>
+      }
+    >
+      {rubyDescription}
+    </Card>
     <Card
       title=".NET"
       href={dotnetUrl}
       icon={
-        <svg width="50" height="50" viewBox="0 0 128 128" xmlns="http://www.w3.org/2000/svg">
-          <linearGradient id="deviconDotNet0" x1="61.631" x2="62.022" y1="563.347" y2="563.347" gradientTransform="matrix(0 149.735 149.735 0 -84296.266 -9188.014)" gradientUnits="userSpaceOnUse">
+        <svg
+          width="50"
+          height="50"
+          viewBox="0 0 128 128"
+          xmlns="http://www.w3.org/2000/svg"
+        >
+          <linearGradient
+            id="deviconDotNet0"
+            x1="61.631"
+            x2="62.022"
+            y1="563.347"
+            y2="563.347"
+            gradientTransform="matrix(0 149.735 149.735 0 -84296.266 -9188.014)"
+            gradientUnits="userSpaceOnUse"
+          >
             <stop offset="0" stopColor="#0994DC" />
             <stop offset=".35" stopColor="#66CEF5" />
             <stop offset=".35" stopColor="#66CEF5" />
             <stop offset=".846" stopColor="#127BCA" />
             <stop offset=".846" stopColor="#127BCA" />
             <stop offset="1" stopColor="#127BCA" />
           </linearGradient>
-          <path fill="url(#deviconDotNet0)" d="M45.288 49.559c4.417 13.507 6.09 37.601 19.006 37.601c.982 0 1.977-.096 2.974-.286c-11.74-2.737-13.132-26.569-20.297-38.912a61.601 61.601 0 0 0-1.683 1.597" />
-          <linearGradient id="deviconDotNet1" x1="61.705" x2="62.095" y1="563.34" y2="563.34" gradientTransform="matrix(0 153.551 153.551 0 -86442.719 -9435.969)" gradientUnits="userSpaceOnUse">
+          <path
+            fill="url(#deviconDotNet0)"
+            d="M45.288 49.559c4.417 13.507 6.09 37.601 19.006 37.601c.982 0 1.977-.096 2.974-.286c-11.74-2.737-13.132-26.569-20.297-38.912a61.601 61.601 0 0 0-1.683 1.597"
+          />
+          <linearGradient
+            id="deviconDotNet1"
+            x1="61.705"
+            x2="62.095"
+            y1="563.34"
+            y2="563.34"
+            gradientTransform="matrix(0 153.551 153.551 0 -86442.719 -9435.969)"
+            gradientUnits="userSpaceOnUse"
+          >
             <stop offset="0" stopColor="#0E76BC" />
             <stop offset=".36" stopColor="#36AEE8" />
             <stop offset=".36" stopColor="#36AEE8" />
             <stop offset=".846" stopColor="#00ADEF" />
             <stop offset=".846" stopColor="#00ADEF" />
             <stop offset="1" stopColor="#00ADEF" />
           </linearGradient>
-          <path fill="url(#deviconDotNet1)" d="M46.971 47.962c7.165 12.342 8.557 36.174 20.297 38.912a18.621 18.621 0 0 0 2.773-.749C59.502 80.961 56.59 57.819 48.453 46.678c-.492.41-.987.839-1.482 1.284" />
-          <path fill="#14559A" d="M57.294 40.623c-.98 0-1.977.096-2.977.286c-2.612.493-5.268 1.618-7.944 3.321c.73.722 1.427 1.547 2.081 2.448c2.723-2.259 5.427-3.928 8.12-4.932a18.177 18.177 0 0 1 3.029-.842a9.393 9.393 0 0 0-2.309-.281" />
-          <linearGradient id="deviconDotNet2" x1="67.486" x2="67.876" y1="564.985" y2="564.985" gradientTransform="matrix(0 -122.178 -122.178 0 69099.289 8331.043)" gradientUnits="userSpaceOnUse">
+          <path
+            fill="url(#deviconDotNet1)"
+            d="M46.971 47.962c7.165 12.342 8.557 36.174 20.297 38.912a18.621 18.621 0 0 0 2.773-.749C59.502 80.961 56.59 57.819 48.453 46.678c-.492.41-.987.839-1.482 1.284"
+          />
+          <path
+            fill="#14559A"
+            d="M57.294 40.623c-.98 0-1.977.096-2.977.286c-2.612.493-5.268 1.618-7.944 3.321c.73.722 1.427 1.547 2.081 2.448c2.723-2.259 5.427-3.928 8.12-4.932a18.177 18.177 0 0 1 3.029-.842a9.393 9.393 0 0 0-2.309-.281"
+          />
+          <linearGradient
+            id="deviconDotNet2"
+            x1="67.486"
+            x2="67.876"
+            y1="564.985"
+            y2="564.985"
+            gradientTransform="matrix(0 -122.178 -122.178 0 69099.289 8331.043)"
+            gradientUnits="userSpaceOnUse"
+          >
             <stop offset="0" stopColor="#1C63B7" />
             <stop offset=".5" stopColor="#33BDF2" />
             <stop offset="1" stopColor="#33BDF2" stopOpacity=".42" />
           </linearGradient>
-          <path fill="url(#deviconDotNet2)" d="M78.268 81.366a47.16 47.16 0 0 0 3.24-2.84c-4.488-13.443-6.095-37.883-19.101-37.883c-.93 0-1.868.087-2.804.26C71.45 43.85 72.968 69.625 78.268 81.366" />
-          <path fill="#3092C4" d="M59.604 40.904a9.355 9.355 0 0 0-2.311-.282l5.114.019c-.929 0-1.867.086-2.803.263" />
-          <path fill="#1969BC" d="M78.04 84.221a19.441 19.441 0 0 1-1.466-1.584c-2.188 1.549-4.368 2.724-6.533 3.489c.771.376 1.578.656 2.436.829c.664.136 1.353.206 2.075.206c2.431 0 4.353-.288 5.987-1.072c-.9-.488-1.726-1.118-2.499-1.868" />
-          <linearGradient id="deviconDotNet3" x1="61.852" x2="62.243" y1="563.281" y2="563.281" gradientTransform="matrix(0 159.425 159.425 0 -89733.742 -9828.116)" gradientUnits="userSpaceOnUse">
+          <path
+            fill="url(#deviconDotNet2)"
+            d="M78.268 81.366a47.16 47.16 0 0 0 3.24-2.84c-4.488-13.443-6.095-37.883-19.101-37.883c-.93 0-1.868.087-2.804.26C71.45 43.85 72.968 69.625 78.268 81.366"
+          />
+          <path
+            fill="#3092C4"
+            d="M59.604 40.904a9.355 9.355 0 0 0-2.311-.282l5.114.019c-.929 0-1.867.086-2.803.263"
+          />
+          <path
+            fill="#1969BC"
+            d="M78.04 84.221a19.441 19.441 0 0 1-1.466-1.584c-2.188 1.549-4.368 2.724-6.533 3.489c.771.376 1.578.656 2.436.829c.664.136 1.353.206 2.075.206c2.431 0 4.353-.288 5.987-1.072c-.9-.488-1.726-1.118-2.499-1.868"
+          />
+          <linearGradient
+            id="deviconDotNet3"
+            x1="61.852"
+            x2="62.243"
+            y1="563.281"
+            y2="563.281"
+            gradientTransform="matrix(0 159.425 159.425 0 -89733.742 -9828.116)"
+            gradientUnits="userSpaceOnUse"
+          >
             <stop offset="0" stopColor="#166AB8" />
             <stop offset=".4" stopColor="#36AEE8" />
             <stop offset=".4" stopColor="#36AEE8" />
             <stop offset=".846" stopColor="#0798DD" />
             <stop offset=".846" stopColor="#0798DD" />
             <stop offset="1" stopColor="#0798DD" />
           </linearGradient>
-          <path fill="url(#deviconDotNet3)" d="M56.573 41.748c10.611 5.55 11.534 30.684 20.001 40.889c.568-.4 1.13-.824 1.691-1.271c-5.3-11.741-6.815-37.519-18.66-40.463c-1.011.189-2.02.469-3.032.845" />
-          <linearGradient id="deviconDotNet4" x1="61.975" x2="62.366" y1="563.367" y2="563.367" gradientTransform="matrix(0 169.528 169.528 0 -95443.742 -10473.372)" gradientUnits="userSpaceOnUse">
+          <path
+            fill="url(#deviconDotNet3)"
+            d="M56.573 41.748c10.611 5.55 11.534 30.684 20.001 40.889c.568-.4 1.13-.824 1.691-1.271c-5.3-11.741-6.815-37.519-18.66-40.463c-1.011.189-2.02.469-3.032.845"
+          />
+          <linearGradient
+            id="deviconDotNet4"
+            x1="61.975"
+            x2="62.366"
+            y1="563.367"
+            y2="563.367"
+            gradientTransform="matrix(0 169.528 169.528 0 -95443.742 -10473.372)"
+            gradientUnits="userSpaceOnUse"
+          >
             <stop offset="0" stopColor="#124379" />
             <stop offset=".39" stopColor="#1487CB" />
             <stop offset=".39" stopColor="#1487CB" />
             <stop offset=".78" stopColor="#165197" />
             <stop offset=".78" stopColor="#165197" />
             <stop offset="1" stopColor="#165197" />
           </linearGradient>
-          <path fill="url(#deviconDotNet4)" d="M48.453 46.678c8.137 11.141 11.049 34.284 21.588 39.448c2.166-.765 4.346-1.939 6.533-3.489c-8.467-10.205-9.39-35.338-20.001-40.889c-2.693 1.002-5.397 2.671-8.12 4.93" />
-          <linearGradient id="deviconDotNet5" x1="1006.454" x2="1008.771" y1="-1412.08" y2="-1412.08" gradientTransform="matrix(4.038 0 0 -4.038 -4028.633 -5649.283)" gradientUnits="userSpaceOnUse">
+          <path
+            fill="url(#deviconDotNet4)"
+            d="M48.453 46.678c8.137 11.141 11.049 34.284 21.588 39.448c2.166-.765 4.346-1.939 6.533-3.489c-8.467-10.205-9.39-35.338-20.001-40.889c-2.693 1.002-5.397 2.671-8.12 4.93"
+          />
+          <linearGradient
+            id="deviconDotNet5"
+            x1="1006.454"
+            x2="1008.771"
+            y1="-1412.08"
+            y2="-1412.08"
+            gradientTransform="matrix(4.038 0 0 -4.038 -4028.633 -5649.283)"
+            gradientUnits="userSpaceOnUse"
+          >
             <stop offset="0" stopColor="#33BDF2" stopOpacity=".698" />
             <stop offset="1" stopColor="#1DACD8" />
           </linearGradient>
-          <path fill="url(#deviconDotNet5)" d="M40.083 49.234c-1.275 2.883-2.578 6.674-4.152 11.621c3.131-4.413 6.253-8.214 9.357-11.295a33.873 33.873 0 0 0-1.382-3.606a46.113 46.113 0 0 0-3.823 3.28" />
-          <path fill="#2B74B1" d="M45.037 45.121c-.374.268-.751.542-1.13.832c.495 1.08.953 2.292 1.38 3.607a66.502 66.502 0 0 1 1.684-1.597a22.346 22.346 0 0 0-1.934-2.842" />
-          <path fill="#125A9E" d="M46.373 44.229c-.445.282-.888.58-1.337.891c.695.855 1.333 1.81 1.936 2.844c.495-.448.989-.879 1.482-1.287c-.654-.9-1.35-1.726-2.081-2.448" />
-          <linearGradient id="deviconDotNet6" x1="67.564" x2="67.954" y1="565.48" y2="565.48" gradientTransform="matrix(0 -119.018 -119.018 0 67408.578 8125.832)" gradientUnits="userSpaceOnUse">
+          <path
+            fill="url(#deviconDotNet5)"
+            d="M40.083 49.234c-1.275 2.883-2.578 6.674-4.152 11.621c3.131-4.413 6.253-8.214 9.357-11.295a33.873 33.873 0 0 0-1.382-3.606a46.113 46.113 0 0 0-3.823 3.28"
+          />
+          <path
+            fill="#2B74B1"
+            d="M45.037 45.121c-.374.268-.751.542-1.13.832c.495 1.08.953 2.292 1.38 3.607a66.502 66.502 0 0 1 1.684-1.597a22.346 22.346 0 0 0-1.934-2.842"
+          />
+          <path
+            fill="#125A9E"
+            d="M46.373 44.229c-.445.282-.888.58-1.337.891c.695.855 1.333 1.81 1.936 2.844c.495-.448.989-.879 1.482-1.287c-.654-.9-1.35-1.726-2.081-2.448"
+          />
+          <linearGradient
+            id="deviconDotNet6"
+            x1="67.564"
+            x2="67.954"
+            y1="565.48"
+            y2="565.48"
+            gradientTransform="matrix(0 -119.018 -119.018 0 67408.578 8125.832)"
+            gradientUnits="userSpaceOnUse"
+          >
             <stop offset="0" stopColor="#136AB4" />
             <stop offset=".6" stopColor="#59CAF5" stopOpacity=".549" />
             <stop offset="1" stopColor="#59CAF5" stopOpacity=".235" />
           </linearGradient>
-          <path fill="url(#deviconDotNet6)" d="M118.751 39.594c-6.001 23.144-18.536 41.734-29.044 46.42h-.021l-.567.243l-.069.027l-.161.062l-.072.03l-.263.093l-.108.038l-.131.043l-.126.044l-.112.038l-.224.068l-.096.025l-.151.041l-.103.028l-.165.043l-.201.044c.475.175.97.264 1.503.264c9.965 0 20.013-17.858 36.638-47.556h-6.528l.001.005z" />
-          <linearGradient id="deviconDotNet7" x1="998.231" x2="1006.826" y1="-1414.829" y2="-1414.829" gradientTransform="matrix(4.038 0 0 -4.038 -4028.633 -5649.283)" gradientUnits="userSpaceOnUse">
+          <path
+            fill="url(#deviconDotNet6)"
+            d="M118.751 39.594c-6.001 23.144-18.536 41.734-29.044 46.42h-.021l-.567.243l-.069.027l-.161.062l-.072.03l-.263.093l-.108.038l-.131.043l-.126.044l-.112.038l-.224.068l-.096.025l-.151.041l-.103.028l-.165.043l-.201.044c.475.175.97.264 1.503.264c9.965 0 20.013-17.858 36.638-47.556h-6.528l.001.005z"
+          />
+          <linearGradient
+            id="deviconDotNet7"
+            x1="998.231"
+            x2="1006.826"
+            y1="-1414.829"
+            y2="-1414.829"
+            gradientTransform="matrix(4.038 0 0 -4.038 -4028.633 -5649.283)"
+            gradientUnits="userSpaceOnUse"
+          >
             <stop offset="0" stopColor="#05A1E6" stopOpacity=".247" />
             <stop offset="1" stopColor="#05A1E6" />
           </linearGradient>
-          <path fill="url(#deviconDotNet7)" d="m33.766 41.563l.019-.016l.023-.015h.013l.161-.062l.032-.016l.042-.017l.173-.062h.009l.383-.134l.057-.015l.164-.049l.075-.024l.165-.049l.063-.017l.548-.142l.075-.017l.16-.031l.078-.024l.161-.03h.038l.333-.062h.066l.154-.027l.087-.015l.147-.022l.081-.016l.358-.032a11.467 11.467 0 0 0-1.061-.054c-11.223 0-26.685 20.822-33.649 47.788h1.343a390.312 390.312 0 0 0 6.062-11.266c4.879-19.1 14.814-32.126 23.64-35.577" />
-          <path fill="#0D82CA" d="M40.083 49.234a46.488 46.488 0 0 1 3.823-3.281a17.961 17.961 0 0 0-.911-1.761c-1.026 1.246-1.964 2.89-2.912 5.042" />
-          <path fill="#0D82CA" d="M41.005 41.72c.733.614 1.39 1.46 1.99 2.473c.189-.232.381-.447.58-.649a11.263 11.263 0 0 0-2.712-1.897l.12.057l.022.016" />
-          <linearGradient id="deviconDotNet8" x1="67.491" x2="67.881" y1="564.359" y2="564.359" gradientTransform="matrix(0 -121.865 -121.865 0 68797.742 8310.488)" gradientUnits="userSpaceOnUse">
+          <path
+            fill="url(#deviconDotNet7)"
+            d="m33.766 41.563l.019-.016l.023-.015h.013l.161-.062l.032-.016l.042-.017l.173-.062h.009l.383-.134l.057-.015l.164-.049l.075-.024l.165-.049l.063-.017l.548-.142l.075-.017l.16-.031l.078-.024l.161-.03h.038l.333-.062h.066l.154-.027l.087-.015l.147-.022l.081-.016l.358-.032a11.467 11.467 0 0 0-1.061-.054c-11.223 0-26.685 20.822-33.649 47.788h1.343a390.312 390.312 0 0 0 6.062-11.266c4.879-19.1 14.814-32.126 23.64-35.577"
+          />
+          <path
+            fill="#0D82CA"
+            d="M40.083 49.234a46.488 46.488 0 0 1 3.823-3.281a17.961 17.961 0 0 0-.911-1.761c-1.026 1.246-1.964 2.89-2.912 5.042"
+          />
+          <path
+            fill="#0D82CA"
+            d="M41.005 41.72c.733.614 1.39 1.46 1.99 2.473c.189-.232.381-.447.58-.649a11.263 11.263 0 0 0-2.712-1.897l.12.057l.022.016"
+          />
+          <linearGradient
+            id="deviconDotNet8"
+            x1="67.491"
+            x2="67.881"
+            y1="564.359"
+            y2="564.359"
+            gradientTransform="matrix(0 -121.865 -121.865 0 68797.742 8310.488)"
+            gradientUnits="userSpaceOnUse"
+          >
             <stop offset="0" stopColor="#318ED5" />
             <stop offset="1" stopColor="#38A7E4" />
           </linearGradient>
-          <path fill="url(#deviconDotNet8)" d="M10.127 77.138c10.233-19.719 15.081-32.199 23.64-35.577c-8.825 3.454-18.762 16.479-23.64 35.577" />
-          <path fill="#127BCA" d="M43.574 43.544c-.199.204-.389.417-.58.649c.322.538.621 1.124.913 1.76c.378-.29.756-.563 1.129-.832a15.351 15.351 0 0 0-1.462-1.577" />
-          <linearGradient id="deviconDotNet9" x1="67.593" x2="67.984" y1="564.41" y2="564.41" gradientTransform="matrix(0 -118.46 -118.46 0 66884.703 8093.017)" gradientUnits="userSpaceOnUse">
+          <path
+            fill="url(#deviconDotNet8)"
+            d="M10.127 77.138c10.233-19.719 15.081-32.199 23.64-35.577c-8.825 3.454-18.762 16.479-23.64 35.577"
+          />
+          <path
+            fill="#127BCA"
+            d="M43.574 43.544c-.199.204-.389.417-.58.649c.322.538.621 1.124.913 1.76c.378-.29.756-.563 1.129-.832a15.351 15.351 0 0 0-1.462-1.577"
+          />
+          <linearGradient
+            id="deviconDotNet9"
+            x1="67.593"
+            x2="67.984"
+            y1="564.41"
+            y2="564.41"
+            gradientTransform="matrix(0 -118.46 -118.46 0 66884.703 8093.017)"
+            gradientUnits="userSpaceOnUse"
+          >
             <stop offset="0" stopColor="#05A1E6" />
             <stop offset="1" stopColor="#05A1E6" stopOpacity=".549" />
           </linearGradient>
-          <path fill="url(#deviconDotNet9)" d="m14.773 88.315l-.186.022h-.035l-.158.016h-.026l-.376.025h-.039c10.356-.29 15.091-5.475 17.44-12.997c1.785-5.701 3.252-10.505 4.537-14.535c-4.338 6.106-8.696 13.384-13.077 21.539c-2.112 3.93-5.325 5.572-8.08 5.922" />
-          <linearGradient id="deviconDotNeta" x1="68.291" x2="68.682" y1="564.525" y2="564.525" gradientTransform="matrix(0 -100.1 -100.1 0 56536.551 6924.301)" gradientUnits="userSpaceOnUse">
+          <path
+            fill="url(#deviconDotNet9)"
+            d="m14.773 88.315l-.186.022h-.035l-.158.016h-.026l-.376.025h-.039c10.356-.29 15.091-5.475 17.44-12.997c1.785-5.701 3.252-10.505 4.537-14.535c-4.338 6.106-8.696 13.384-13.077 21.539c-2.112 3.93-5.325 5.572-8.08 5.922"
+          />
+          <linearGradient
+            id="deviconDotNeta"
+            x1="68.291"
+            x2="68.682"
+            y1="564.525"
+            y2="564.525"
+            gradientTransform="matrix(0 -100.1 -100.1 0 56536.551 6924.301)"
+            gradientUnits="userSpaceOnUse"
+          >
             <stop offset="0" stopColor="#1959A6" />
             <stop offset=".5" stopColor="#05A1E6" />
             <stop offset=".5" stopColor="#05A1E6" />
             <stop offset=".918" stopColor="#7EC5EA" />
             <stop offset="1" stopColor="#7EC5EA" />
           </linearGradient>
-          <path fill="url(#deviconDotNeta)" d="M14.773 88.311c2.755-.351 5.968-1.991 8.08-5.923c4.381-8.151 8.741-15.431 13.075-21.538c1.577-4.949 2.878-8.737 4.154-11.621c-8.639 8.223-17.311 21.896-25.31 39.077" />
-          <path fill="#05A1E6" d="M10.127 77.139a388.004 388.004 0 0 1-6.063 11.266h3.904a95.502 95.502 0 0 1 2.158-11.264" />
-          <linearGradient id="deviconDotNetb" x1="67.892" x2="68.282" y1="563.82" y2="563.82" gradientTransform="scale(-110.211 110.211) rotate(-80 -301.688 322.91)" gradientUnits="userSpaceOnUse">
+          <path
+            fill="url(#deviconDotNeta)"
+            d="M14.773 88.311c2.755-.351 5.968-1.991 8.08-5.923c4.381-8.151 8.741-15.431 13.075-21.538c1.577-4.949 2.878-8.737 4.154-11.621c-8.639 8.223-17.311 21.896-25.31 39.077"
+          />
+          <path
+            fill="#05A1E6"
+            d="M10.127 77.139a388.004 388.004 0 0 1-6.063 11.266h3.904a95.502 95.502 0 0 1 2.158-11.264"
+          />
+          <linearGradient
+            id="deviconDotNetb"
+            x1="67.892"
+            x2="68.282"
+            y1="563.82"
+            y2="563.82"
+            gradientTransform="scale(-110.211 110.211) rotate(-80 -301.688 322.91)"
+            gradientUnits="userSpaceOnUse"
+          >
             <stop offset="0" stopColor="#165096" />
             <stop offset="1" stopColor="#0D82CA" />
           </linearGradient>
-          <path fill="url(#deviconDotNetb)" d="m37.073 40.709l-.083.016l-.146.021l-.086.015l-.154.027l-.066.016l-.333.058h-.038l-.162.032l-.081.022l-.157.031l-.074.018l-.549.142l-.063.018l-.166.049l-.075.021l-.163.049l-.06.016l-.381.134l-.173.06l-.072.03l-.161.06l-.054.026c-8.558 3.377-13.406 15.857-23.639 35.576A94.655 94.655 0 0 0 7.979 88.41h.547l3.755-.016h1.723l.375-.025h.024l.158-.016h.037l.186-.022c8-17.182 16.672-30.854 25.31-39.077c.95-2.152 1.887-3.796 2.911-5.04c-.6-1.013-1.256-1.861-1.988-2.476l-.021-.016l-.122-.059l-.121-.061l-.117-.057l-.139-.058l-.108-.047l-.227-.095l-.097-.036l-.169-.068l-.091-.03l-.235-.081h-.019l-.272-.077l-.061-.019l-.229-.064l-.053-.015a7.851 7.851 0 0 0-.569-.125l-.059-.016l-.247-.04l-.049-.015l-.292-.039h-.051l-.226-.025l-.358.033" />
-          <linearGradient id="deviconDotNetc" x1="70.847" x2="71.237" y1="566.882" y2="566.882" gradientTransform="matrix(0 -56.721 -56.721 0 32252.127 4080.282)" gradientUnits="userSpaceOnUse">
+          <path
+            fill="url(#deviconDotNetb)"
+            d="m37.073 40.709l-.083.016l-.146.021l-.086.015l-.154.027l-.066.016l-.333.058h-.038l-.162.032l-.081.022l-.157.031l-.074.018l-.549.142l-.063.018l-.166.049l-.075.021l-.163.049l-.06.016l-.381.134l-.173.06l-.072.03l-.161.06l-.054.026c-8.558 3.377-13.406 15.857-23.639 35.576A94.655 94.655 0 0 0 7.979 88.41h.547l3.755-.016h1.723l.375-.025h.024l.158-.016h.037l.186-.022c8-17.182 16.672-30.854 25.31-39.077c.95-2.152 1.887-3.796 2.911-5.04c-.6-1.013-1.256-1.861-1.988-2.476l-.021-.016l-.122-.059l-.121-.061l-.117-.057l-.139-.058l-.108-.047l-.227-.095l-.097-.036l-.169-.068l-.091-.03l-.235-.081h-.019l-.272-.077l-.061-.019l-.229-.064l-.053-.015a7.851 7.851 0 0 0-.569-.125l-.059-.016l-.247-.04l-.049-.015l-.292-.039h-.051l-.226-.025l-.358.033"
+          />
+          <linearGradient
+            id="deviconDotNetc"
+            x1="70.847"
+            x2="71.237"
+            y1="566.882"
+            y2="566.882"
+            gradientTransform="matrix(0 -56.721 -56.721 0 32252.127 4080.282)"
+            gradientUnits="userSpaceOnUse"
+          >
             <stop offset="0" stopColor="#05A1E6" />
             <stop offset=".874" stopColor="#0495D6" />
             <stop offset="1" stopColor="#0495D6" />
           </linearGradient>
-          <path fill="url(#deviconDotNetc)" d="M95.311 52.407c-1.97 6.307-3.563 11.51-4.952 15.791c5.403-7.435 10.725-16.787 15.792-27.579c-5.913 1.857-9.065 6.107-10.84 11.788" />
-          <linearGradient id="deviconDotNetd" x1="61.634" x2="62.024" y1="562.213" y2="562.213" gradientTransform="scale(-132.813 132.813) rotate(80 365.248 244.034)" gradientUnits="userSpaceOnUse">
+          <path
+            fill="url(#deviconDotNetc)"
+            d="M95.311 52.407c-1.97 6.307-3.563 11.51-4.952 15.791c5.403-7.435 10.725-16.787 15.792-27.579c-5.913 1.857-9.065 6.107-10.84 11.788"
+          />
+          <linearGradient
+            id="deviconDotNetd"
+            x1="61.634"
+            x2="62.024"
+            y1="562.213"
+            y2="562.213"
+            gradientTransform="scale(-132.813 132.813) rotate(80 365.248 244.034)"
+            gradientUnits="userSpaceOnUse"
+          >
             <stop offset="0" stopColor="#38A7E4" stopOpacity=".329" />
             <stop offset=".962" stopColor="#0E88D3" />
             <stop offset=".962" stopColor="#0E88D3" />
             <stop offset="1" stopColor="#0E88D3" />
           </linearGradient>
-          <path fill="url(#deviconDotNetd)" d="M90.53 85.621c-.275.14-.552.273-.823.394c10.508-4.687 23.044-23.277 29.044-46.421h-1.216c-13.788 24.631-18.222 41.12-27.005 46.027" />
-          <path fill="#079AE1" d="M83.668 83.552c2.287-2.791 4.148-7.535 6.691-15.354c-2.933 4.029-5.885 7.492-8.84 10.316l-.015.025c.645 1.931 1.352 3.636 2.158 5.012" />
-          <path fill="#1969BC" d="M83.668 83.552c-.778.95-1.603 1.673-2.519 2.209c-.2.117-.404.227-.61.327a8.839 8.839 0 0 0 3.206 1.011l.524.046h.031l.252.016h.855l.097-.016l.189-.016h.092l.205-.022h.017l.063-.015l.219-.034h.064l.246-.041h.04l.491-.104c-1.357-.496-2.492-1.667-3.469-3.334" />
-          <path fill="#1E5CB3" d="M64.295 87.161c.982 0 1.976-.096 2.973-.288a18.309 18.309 0 0 0 2.773-.747c.771.376 1.579.656 2.435.831c.664.135 1.354.205 2.077.205H64.295zm10.258 0c2.429 0 4.353-.288 5.986-1.073a8.84 8.84 0 0 0 3.206 1.012l.524.045h.031l.252.016h.302h-10.301z" />
-          <path fill="#1D60B5" d="M84.854 87.161h.561l.097-.016l.191-.016h.092l.204-.022h.017l.062-.016l.219-.033l.067-.015l.247-.04h.039l.491-.104c.475.175.97.264 1.503.264l-3.788.016l-.002-.018z" />
-          <path fill="#175FAB" d="M81.511 78.54v-.016a47.16 47.16 0 0 1-3.24 2.84a36.81 36.81 0 0 1-1.693 1.271c.476.568.959 1.1 1.468 1.585c.772.749 1.597 1.38 2.498 1.867c.205-.101.41-.211.609-.327c.918-.536 1.741-1.26 2.52-2.209c-.806-1.376-1.513-3.082-2.157-5.012" />
-          <linearGradient id="deviconDotNete" x1="61.149" x2="61.539" y1="562.654" y2="562.654" gradientTransform="matrix(0 123.742 123.742 0 -69523.625 -7527.189)" gradientUnits="userSpaceOnUse">
+          <path
+            fill="url(#deviconDotNetd)"
+            d="M90.53 85.621c-.275.14-.552.273-.823.394c10.508-4.687 23.044-23.277 29.044-46.421h-1.216c-13.788 24.631-18.222 41.12-27.005 46.027"
+          />
+          <path
+            fill="#079AE1"
+            d="M83.668 83.552c2.287-2.791 4.148-7.535 6.691-15.354c-2.933 4.029-5.885 7.492-8.84 10.316l-.015.025c.645 1.931 1.352 3.636 2.158 5.012"
+          />
+          <path
+            fill="#1969BC"
+            d="M83.668 83.552c-.778.95-1.603 1.673-2.519 2.209c-.2.117-.404.227-.61.327a8.839 8.839 0 0 0 3.206 1.011l.524.046h.031l.252.016h.855l.097-.016l.189-.016h.092l.205-.022h.017l.063-.015l.219-.034h.064l.246-.041h.04l.491-.104c-1.357-.496-2.492-1.667-3.469-3.334"
+          />
+          <path
+            fill="#1E5CB3"
+            d="M64.295 87.161c.982 0 1.976-.096 2.973-.288a18.309 18.309 0 0 0 2.773-.747c.771.376 1.579.656 2.435.831c.664.135 1.354.205 2.077.205H64.295zm10.258 0c2.429 0 4.353-.288 5.986-1.073a8.84 8.84 0 0 0 3.206 1.012l.524.045h.031l.252.016h.302h-10.301z"
+          />
+          <path
+            fill="#1D60B5"
+            d="M84.854 87.161h.561l.097-.016l.191-.016h.092l.204-.022h.017l.062-.016l.219-.033l.067-.015l.247-.04h.039l.491-.104c.475.175.97.264 1.503.264l-3.788.016l-.002-.018z"
+          />
+          <path
+            fill="#175FAB"
+            d="M81.511 78.54v-.016a47.16 47.16 0 0 1-3.24 2.84a36.81 36.81 0 0 1-1.693 1.271c.476.568.959 1.1 1.468 1.585c.772.749 1.597 1.38 2.498 1.867c.205-.101.41-.211.609-.327c.918-.536 1.741-1.26 2.52-2.209c-.806-1.376-1.513-3.082-2.157-5.012"
+          />
+          <linearGradient
+            id="deviconDotNete"
+            x1="61.149"
+            x2="61.539"
+            y1="562.654"
+            y2="562.654"
+            gradientTransform="matrix(0 123.742 123.742 0 -69523.625 -7527.189)"
+            gradientUnits="userSpaceOnUse"
+          >
             <stop offset="0" stopColor="#168CD4" />
             <stop offset=".5" stopColor="#1C87CC" />
             <stop offset="1" stopColor="#154B8D" />
           </linearGradient>
-          <path fill="url(#deviconDotNete)" d="M113.685 39.594h-6.121l-.97.047l-.451.966c-5.068 10.793-10.388 20.145-15.791 27.58c-2.54 7.818-4.404 12.563-6.69 15.353c.977 1.668 2.114 2.84 3.466 3.337l.106-.023h.022l.075-.016l.17-.042l.101-.029l.151-.039l.094-.027l.226-.068l.112-.038l.126-.046l.13-.041l.106-.04l.264-.093l.073-.027l.162-.063l.068-.025l.568-.243h.02c.271-.119.547-.254.821-.394c8.785-4.908 13.22-21.396 27.008-46.026h-3.851l.005-.003z" />
-          <path fill="#7DCBEC" d="m37.433 40.677l.063.016l.16.017h.054l.292.038l.049.016l.246.041l.062.015l.567.126l.052.016l.228.064l.063.019l.271.077l.021.016l.237.081l.09.029l.17.069l.096.034l.226.094l.11.047l.136.059l.12.057l.119.062c.979.48 1.879 1.121 2.713 1.898c.308-.323.628-.613.962-.874c-1.823-1.293-3.89-2.03-6.271-2.03c-.276 0-.552.016-.832.037" />
-          <path fill="#5EC5ED" d="M43.574 43.544c.511.475 1 1.005 1.462 1.577c.448-.311.892-.611 1.337-.891a14.13 14.13 0 0 0-1.839-1.56c-.333.26-.652.552-.96.874" />
+          <path
+            fill="url(#deviconDotNete)"
+            d="M113.685 39.594h-6.121l-.97.047l-.451.966c-5.068 10.793-10.388 20.145-15.791 27.58c-2.54 7.818-4.404 12.563-6.69 15.353c.977 1.668 2.114 2.84 3.466 3.337l.106-.023h.022l.075-.016l.17-.042l.101-.029l.151-.039l.094-.027l.226-.068l.112-.038l.126-.046l.13-.041l.106-.04l.264-.093l.073-.027l.162-.063l.068-.025l.568-.243h.02c.271-.119.547-.254.821-.394c8.785-4.908 13.22-21.396 27.008-46.026h-3.851l.005-.003z"
+          />
+          <path
+            fill="#7DCBEC"
+            d="m37.433 40.677l.063.016l.16.017h.054l.292.038l.049.016l.246.041l.062.015l.567.126l.052.016l.228.064l.063.019l.271.077l.021.016l.237.081l.09.029l.17.069l.096.034l.226.094l.11.047l.136.059l.12.057l.119.062c.979.48 1.879 1.121 2.713 1.898c.308-.323.628-.613.962-.874c-1.823-1.293-3.89-2.03-6.271-2.03c-.276 0-.552.016-.832.037"
+          />
+          <path
+            fill="#5EC5ED"
+            d="M43.574 43.544c.511.475 1 1.005 1.462 1.577c.448-.311.892-.611 1.337-.891a14.13 14.13 0 0 0-1.839-1.56c-.333.26-.652.552-.96.874"
+          />
           <g transform="matrix(5.048 0 0 -5.048 -9064.26 2270.61)">
-            <linearGradient id="deviconDotNetf" x1="1806.96" x2="1807.35" y1="336.158" y2="336.158" gradientTransform="scale(30.857 -30.857) rotate(22.527 1812.675 -4228.953)" gradientUnits="userSpaceOnUse">
+            <linearGradient
+              id="deviconDotNetf"
+              x1="1806.96"
+              x2="1807.35"
+              y1="336.158"
+              y2="336.158"
+              gradientTransform="scale(30.857 -30.857) rotate(22.527 1812.675 -4228.953)"
+              gradientUnits="userSpaceOnUse"
+            >
               <stop offset="0" stopColor="#97D6EE" />
               <stop offset=".703" stopColor="#55C1EA" />
               <stop offset="1" stopColor="#55C1EA" />
             </linearGradient>
-            <path fill="url(#deviconDotNetf)" d="m1802.977 441.733l.165.007c.472 0 .881-.146 1.242-.402c.381.301.842.406 1.482.406h-3.099l.21-.011" />
+            <path
+              fill="url(#deviconDotNetf)"
+              d="m1802.977 441.733l.165.007c.472 0 .881-.146 1.242-.402c.381.301.842.406 1.482.406h-3.099l.21-.011"
+            />
           </g>
           <g transform="matrix(5.048 0 0 -5.048 -9064.26 2270.61)">
-            <linearGradient id="deviconDotNetg" x1="1808.848" x2="1809.238" y1="335.171" y2="335.171" gradientTransform="scale(24.717 -24.717) rotate(-24.385 124.122 4175.416)" gradientUnits="userSpaceOnUse">
+            <linearGradient
+              id="deviconDotNetg"
+              x1="1808.848"
+              x2="1809.238"
+              y1="335.171"
+              y2="335.171"
+              gradientTransform="scale(24.717 -24.717) rotate(-24.385 124.122 4175.416)"
+              gradientUnits="userSpaceOnUse"
+            >
               <stop offset="0" stopColor="#7ACCEC" />
               <stop offset="1" stopColor="#3FB7ED" />
             </linearGradient>
-            <path fill="url(#deviconDotNetg)" d="M1805.866 441.744c-.64 0-1.1-.105-1.482-.406c.126-.089.248-.193.364-.309c.531.337 1.056.561 1.574.658c.198.037.395.056.589.056h-1.045v.001z" />
+            <path
+              fill="url(#deviconDotNetg)"
+              d="M1805.866 441.744c-.64 0-1.1-.105-1.482-.406c.126-.089.248-.193.364-.309c.531.337 1.056.561 1.574.658c.198.037.395.056.589.056h-1.045v.001z"
+            />
           </g>
-          <linearGradient id="deviconDotNeth" x1="61.049" x2="61.439" y1="562.706" y2="562.706" gradientTransform="matrix(0 121.032 121.032 0 -68011.711 -7346.748)" gradientUnits="userSpaceOnUse">
+          <linearGradient
+            id="deviconDotNeth"
+            x1="61.049"
+            x2="61.439"
+            y1="562.706"
+            y2="562.706"
+            gradientTransform="matrix(0 121.032 121.032 0 -68011.711 -7346.748)"
+            gradientUnits="userSpaceOnUse"
+          >
             <stop offset="0" stopColor="#1DA7E7" />
             <stop offset="1" stopColor="#37ABE7" stopOpacity="0" />
           </linearGradient>
-          <path fill="url(#deviconDotNeth)" d="M90.359 68.202c1.391-4.284 2.98-9.485 4.954-15.794c1.777-5.684 4.925-9.934 10.835-11.788l.456-.966c-9.636.577-14.14 5.479-16.405 12.738c-3.964 12.673-6.365 20.888-8.677 26.123c2.952-2.823 5.904-6.288 8.837-10.313" />
-        </svg>
-      }
-    >
-      {dotnetDescription}
-    </Card>
-    <Card
-      title="PHP"
-      href={phpUrl}
-      icon={
-        <svg width="50px" height="50px" viewBox="0 0 32 32" xmlns="http://www.w3.org/2000/svg">
-          <defs>
-            <radialGradient id="a" cx="-16.114" cy="20.532" r="18.384" gradientTransform="translate(26.52 -9.307)"
-              gradientUnits="userSpaceOnUse">
-              <stop offset="0" stop-color="#ffffff" />
-              <stop offset="0.5" stop-color="#4c6b96" />
-              <stop offset="1" stop-color="#231f20" />
-            </radialGradient>
-          </defs>
-          <title>file_type_php</title>
-          <ellipse cx="16" cy="16" rx="14" ry="7.365" fill="url(#a)" />
-          <ellipse cx="16" cy="16" rx="13.453" ry="6.818" fill="#6280b6" />
-          <path
-            d="M18.725,18.2l.667-3.434a1.752,1.752,0,0,0-.372-1.719,2.929,2.929,0,0,0-2-.525H15.867l.331-1.7a.219.219,0,0,0-.215-.26h-1.6a.219.219,0,0,0-.215.177l-.709,3.646a2.051,2.051,0,0,0-.477-1.054,2.783,2.783,0,0,0-2.2-.807H7.7a.219.219,0,0,0-.215.177l-1.434,7.38a.219.219,0,0,0,.215.26H7.869a.219.219,0,0,0,.215-.177l.347-1.785h1.2a5.167,5.167,0,0,0,1.568-.2,3.068,3.068,0,0,0,1.15-.689,3.538,3.538,0,0,0,.68-.844l-.287,1.475a.219.219,0,0,0,.215.26h1.6a.219.219,0,0,0,.215-.177l.787-4.051h1.094c.466,0,.6.093.64.133s.1.165.025.569l-.635,3.265a.219.219,0,0,0,.215.26h1.62A.219.219,0,0,0,18.725,18.2ZM11.33,15.366a1.749,1.749,0,0,1-.561,1.092,2.171,2.171,0,0,1-1.315.321H8.742l.515-2.651h.921c.677,0,.949.145,1.059.266A1.181,1.181,0,0,1,11.33,15.366Z"
-            fill="#fff" />
-          <path
-            d="M25.546,13.332a2.783,2.783,0,0,0-2.2-.807H20.255a.219.219,0,0,0-.215.177l-1.434,7.38a.219.219,0,0,0,.215.26h1.608a.219.219,0,0,0,.215-.177l.347-1.785h1.2a5.167,5.167,0,0,0,1.568-.2,3.068,3.068,0,0,0,1.15-.689,3.425,3.425,0,0,0,1.076-1.927A2.512,2.512,0,0,0,25.546,13.332Zm-1.667,2.034a1.749,1.749,0,0,1-.561,1.092A2.171,2.171,0,0,1,22,16.778H21.29l.515-2.651h.921c.677,0,.949.145,1.059.266A1.181,1.181,0,0,1,23.879,15.366Z"
-            fill="#fff" />
           <path
-            d="M10.178,13.908a1.645,1.645,0,0,1,1.221.338,1.34,1.34,0,0,1,.145,1.161,1.945,1.945,0,0,1-.642,1.223A2.361,2.361,0,0,1,9.454,17H8.476l.6-3.089ZM6.261,20.124H7.869l.381-1.962H9.627a4.931,4.931,0,0,0,1.5-.191,2.84,2.84,0,0,0,1.07-.642,3.207,3.207,0,0,0,1.01-1.808,2.3,2.3,0,0,0-.385-2.044,2.568,2.568,0,0,0-2.035-.732H7.7Z"
-            fill="#000004" />
-          <path
-            d="M14.387,10.782h1.6L15.6,12.744h1.421a2.767,2.767,0,0,1,1.85.468,1.548,1.548,0,0,1,.305,1.516l-.667,3.434H16.89l.635-3.265a.886.886,0,0,0-.08-.76,1.121,1.121,0,0,0-.8-.2H15.37l-.822,4.228h-1.6Z"
-            fill="#000004" />
-          <path
-            d="M22.727,13.908a1.645,1.645,0,0,1,1.221.338,1.34,1.34,0,0,1,.145,1.161,1.945,1.945,0,0,1-.642,1.223A2.361,2.361,0,0,1,22,17h-.978l.6-3.089ZM18.81,20.124h1.608l.381-1.962h1.377a4.931,4.931,0,0,0,1.5-.191,2.84,2.84,0,0,0,1.07-.642,3.207,3.207,0,0,0,1.01-1.808,2.3,2.3,0,0,0-.385-2.044,2.568,2.568,0,0,0-2.035-.732H20.244Z"
-            fill="#000004" />
+            fill="url(#deviconDotNeth)"
+            d="M90.359 68.202c1.391-4.284 2.98-9.485 4.954-15.794c1.777-5.684 4.925-9.934 10.835-11.788l.456-.966c-9.636.577-14.14 5.479-16.405 12.738c-3.964 12.673-6.365 20.888-8.677 26.123c2.952-2.823 5.904-6.288 8.837-10.313"
+          />
         </svg>
       }
     >
-      {phpDescription}
+      {dotnetDescription}
     </Card>
   </CardGroup>
-)
+);
---FILE---
@@ -2,7 +2,7 @@
 title: "Telemetry Types"
 ---
 
-import { LanguagesCard } from '/snippets/languages-card.mdx';
+import { LanguagesCard } from "/snippets/languages-card.mdx";
 
 Odigos supports the producing and correlation of the following telemetry types:
 
@@ -49,6 +49,8 @@ libraries for every language:
   dotnetDescription="opentelemetry-dotnet-instrumentation/ docs/ config.md"
   phpUrl="https://github.com/open-telemetry/opentelemetry-php-contrib/tree/main/src/Instrumentation"
   phpDescription="opentelemetry-php-contrib/ src/ Instrumentation/"
+  rubyUrl="https://github.com/open-telemetry/opentelemetry-ruby-contrib/tree/main/instrumentation"
+  rubyDescription="opentelemetry-ruby-contrib/ instrumentation/"
 />
 
 ## Metrics
---FILE---
@@ -14,23 +14,23 @@
   "dependencies": {
     "@apollo/client": "^3.13.8",
     "@apollo/experimental-nextjs-app-support": "^0.12.2",
-    "@odigos/ui-kit": "^0.0.58",
+    "@odigos/ui-kit": "^0.0.63",
     "graphql": "^16.11.0",
-    "next": "15.4.1",
+    "next": "15.4.2",
     "react": "19.1.0",
     "react-dom": "19.1.0",
     "react-error-boundary": "^6.0.0",
     "styled-components": "6.1.19",
     "zustand": "^5.0.6"
   },
   "devDependencies": {
-    "@types/node": "24.0.14",
+    "@types/node": "24.0.15",
     "@types/react": "19.1.8",
     "@types/react-dom": "19.1.6",
     "autoprefixer": "^10.4.21",
     "cypress": "^14.5.2",
     "eslint": "9.31.0",
-    "eslint-config-next": "15.4.1",
+    "eslint-config-next": "15.4.2",
     "postcss": "^8.5.6",
     "typescript": "5.8.3"
   }
---FILE---
@@ -1,5 +1,5 @@
-export const HEADER_HEIGHT = 62;
-export const MENU_BAR_HEIGHT = 92;
+export const HEADER_HEIGHT = 60;
+export const MENU_BAR_HEIGHT = 84;
 
 export const DATA_FLOW_HEIGHT = `calc(100vh - ${HEADER_HEIGHT + MENU_BAR_HEIGHT}px)`;
 
---FILE---
@@ -365,57 +365,57 @@
     "@emnapi/runtime" "^1.4.3"
     "@tybys/wasm-util" "^0.9.0"
 
-"@next/env@15.4.1":
-  version "15.4.1"
-  resolved "https://registry.yarnpkg.com/@next/env/-/env-15.4.1.tgz#17d2067266636cfa65c0803738e6208f729070ee"
-  integrity sha512-DXQwFGAE2VH+f2TJsKepRXpODPU+scf5fDbKOME8MMyeyswe4XwgRdiiIYmBfkXU+2ssliLYznajTrOQdnLR5A==
+"@next/env@15.4.2":
+  version "15.4.2"
+  resolved "https://registry.yarnpkg.com/@next/env/-/env-15.4.2.tgz#1f0536974e6d81cc1f0e7f1221b824a61310e324"
+  integrity sha512-kd7MvW3pAP7tmk1NaiX4yG15xb2l4gNhteKQxt3f+NGR22qwPymn9RBuv26QKfIKmfo6z2NpgU8W2RT0s0jlvg==
 
-"@next/eslint-plugin-next@15.4.1":
-  version "15.4.1"
-  resolved "https://registry.yarnpkg.com/@next/eslint-plugin-next/-/eslint-plugin-next-15.4.1.tgz#1073fd7cc2d9e154249dc2bb40ce886a8606f73d"
-  integrity sha512-lQnHUxN7mMksK7IxgKDIXNMWFOBmksVrjamMEURXiYfo7zgsc30lnU8u4y/MJktSh+nB80ktTQeQbWdQO6c8Ow==
+"@next/eslint-plugin-next@15.4.2":
+  version "15.4.2"
+  resolved "https://registry.yarnpkg.com/@next/eslint-plugin-next/-/eslint-plugin-next-15.4.2.tgz#283d342e004d5598ea6a2583613ec448348da314"
+  integrity sha512-k0rjdWjXBY6tAOty1ckrMETE6Mx66d85NsgcAIdDp7/cXOsTJ93ywmbg3uUcpxX5TUHFEcCWI5mb8nPhwCe9jg==
   dependencies:
     fast-glob "3.3.1"
 
-"@next/swc-darwin-arm64@15.4.1":
-  version "15.4.1"
-  resolved "https://registry.yarnpkg.com/@next/swc-darwin-arm64/-/swc-darwin-arm64-15.4.1.tgz#490444a0905fcd63b15ec9da6f32683d3b81914a"
-  integrity sha512-L+81yMsiHq82VRXS2RVq6OgDwjvA4kDksGU8hfiDHEXP+ncKIUhUsadAVB+MRIp2FErs/5hpXR0u2eluWPAhig==
-
-"@next/swc-darwin-x64@15.4.1":
-  version "15.4.1"
-  resolved "https://registry.yarnpkg.com/@next/swc-darwin-x64/-/swc-darwin-x64-15.4.1.tgz#8eac522eca30f20dedc93c8dccfb7efd91226d16"
-  integrity sha512-jfz1RXu6SzL14lFl05/MNkcN35lTLMJWPbqt7Xaj35+ZWAX342aePIJrN6xBdGeKl6jPXJm0Yqo3Xvh3Gpo3Uw==
-
-"@next/swc-linux-arm64-gnu@15.4.1":
-  version "15.4.1"
-  resolved "https://registry.yarnpkg.com/@next/swc-linux-arm64-gnu/-/swc-linux-arm64-gnu-15.4.1.tgz#7e62ddf0e09d4d5198562242e0def3a43b9ee333"
-  integrity sha512-k0tOFn3dsnkaGfs6iQz8Ms6f1CyQe4GacXF979sL8PNQxjYS1swx9VsOyUQYaPoGV8nAZ7OX8cYaeiXGq9ahPQ==
-
-"@next/swc-linux-arm64-musl@15.4.1":
-  version "15.4.1"
-  resolved "https://registry.yarnpkg.com/@next/swc-linux-arm64-musl/-/swc-linux-arm64-musl-15.4.1.tgz#6ea7cf91e898e3bae079e4ccc56fc8ef69130489"
-  integrity sha512-4ogGQ/3qDzbbK3IwV88ltihHFbQVq6Qr+uEapzXHXBH1KsVBZOB50sn6BWHPcFjwSoMX2Tj9eH/fZvQnSIgc3g==
-
-"@next/swc-linux-x64-gnu@15.4.1":
-  version "15.4.1"
-  resolved "https://registry.yarnpkg.com/@next/swc-linux-x64-gnu/-/swc-linux-x64-gnu-15.4.1.tgz#a879a19ccbb5a12f218a543adf0d9312f5ce70f9"
-  integrity sha512-Jj0Rfw3wIgp+eahMz/tOGwlcYYEFjlBPKU7NqoOkTX0LY45i5W0WcDpgiDWSLrN8KFQq/LW7fZq46gxGCiOYlQ==
-
-"@next/swc-linux-x64-musl@15.4.1":
-  version "15.4.1"
-  resolved "https://registry.yarnpkg.com/@next/swc-linux-x64-musl/-/swc-linux-x64-musl-15.4.1.tgz#025a2798d0beb242d878afedfc4968f0f1a02cf1"
-  integrity sha512-9WlEZfnw1vFqkWsTMzZDgNL7AUI1aiBHi0S2m8jvycPyCq/fbZjtE/nDkhJRYbSjXbtRHYLDBlmP95kpjEmJbw==
-
-"@next/swc-win32-arm64-msvc@15.4.1":
-  version "15.4.1"
-  resolved "https://registry.yarnpkg.com/@next/swc-win32-arm64-msvc/-/swc-win32-arm64-msvc-15.4.1.tgz#27928627e2c2d04075846c1e5a47d23760ce444e"
-  integrity sha512-WodRbZ9g6CQLRZsG3gtrA9w7Qfa9BwDzhFVdlI6sV0OCPq9JrOrJSp9/ioLsezbV8w9RCJ8v55uzJuJ5RgWLZg==
-
-"@next/swc-win32-x64-msvc@15.4.1":
-  version "15.4.1"
-  resolved "https://registry.yarnpkg.com/@next/swc-win32-x64-msvc/-/swc-win32-x64-msvc-15.4.1.tgz#7eb5ac6ffd8c945863f14a5d32ded6859d4ebe17"
-  integrity sha512-y+wTBxelk2xiNofmDOVU7O5WxTHcvOoL3srOM0kxTzKDjQ57kPU0tpnPJ/BWrRnsOwXEv0+3QSbGR7hY4n9LkQ==
+"@next/swc-darwin-arm64@15.4.2":
+  version "15.4.2"
+  resolved "https://registry.yarnpkg.com/@next/swc-darwin-arm64/-/swc-darwin-arm64-15.4.2.tgz#f729096e4ccb13c4d8926c279a5de7157b36b261"
+  integrity sha512-ovqjR8NjCBdBf1U+R/Gvn0RazTtXS9n6wqs84iFaCS1NHbw9ksVE4dfmsYcLoyUVd9BWE0bjkphOWrrz8uz/uw==
+
+"@next/swc-darwin-x64@15.4.2":
+  version "15.4.2"
+  resolved "https://registry.yarnpkg.com/@next/swc-darwin-x64/-/swc-darwin-x64-15.4.2.tgz#fe4c32c93e9615ebdd1850eaee187623e59dd3b0"
+  integrity sha512-I8d4W7tPqbdbHRI4z1iBfaoJIBrEG4fnWKIe+Rj1vIucNZ5cEinfwkBt3RcDF00bFRZRDpvKuDjgMFD3OyRBnw==
+
+"@next/swc-linux-arm64-gnu@15.4.2":
+  version "15.4.2"
+  resolved "https://registry.yarnpkg.com/@next/swc-linux-arm64-gnu/-/swc-linux-arm64-gnu-15.4.2.tgz#b8df15297ba6a57a144636cac72c54884acab88d"
+  integrity sha512-lvhz02dU3Ec5thzfQ2RCUeOFADjNkS/px1W7MBt7HMhf0/amMfT8Z/aXOwEA+cVWN7HSDRSUc8hHILoHmvajsg==
+
+"@next/swc-linux-arm64-musl@15.4.2":
+  version "15.4.2"
+  resolved "https://registry.yarnpkg.com/@next/swc-linux-arm64-musl/-/swc-linux-arm64-musl-15.4.2.tgz#c32591a82c03bf73d2d9b869801b51aa7a3de22d"
+  integrity sha512-v+5PPfL8UP+KKHS3Mox7QMoeFdMlaV0zeNMIF7eLC4qTiVSO0RPNnK0nkBZSD5BEkkf//c+vI9s/iHxddCZchA==
+
+"@next/swc-linux-x64-gnu@15.4.2":
+  version "15.4.2"
+  resolved "https://registry.yarnpkg.com/@next/swc-linux-x64-gnu/-/swc-linux-x64-gnu-15.4.2.tgz#1bbbf8f5e5bea7ca11e8fad57d97ac9aa13d6ea2"
+  integrity sha512-PHLYOC9W2cu6I/JEKo77+LW4uPNvyEQiSkVRUQPsOIsf01PRr8PtPhwtz3XNnC9At8CrzPkzqQ9/kYDg4R4Inw==
+
+"@next/swc-linux-x64-musl@15.4.2":
+  version "15.4.2"
+  resolved "https://registry.yarnpkg.com/@next/swc-linux-x64-musl/-/swc-linux-x64-musl-15.4.2.tgz#27ca1a65a270ad4a2ae8d5e3f47851949710405e"
+  integrity sha512-lpmUF9FfLFns4JbTu+5aJGA8aR9dXaA12eoNe9CJbVkGib0FDiPa4kBGTwy0xDxKNGlv3bLDViyx1U+qafmuJQ==
+
+"@next/swc-win32-arm64-msvc@15.4.2":
+  version "15.4.2"
+  resolved "https://registry.yarnpkg.com/@next/swc-win32-arm64-msvc/-/swc-win32-arm64-msvc-15.4.2.tgz#3b426ad43cfaab72946e1ebe059b4ead81b28522"
+  integrity sha512-aMjogoGnRepas0LQ/PBPsvvUzj+IoXw2IoDSEShEtrsu2toBiaxEWzOQuPZ8nie8+1iF7TA63S7rlp3YWAjNEg==
+
+"@next/swc-win32-x64-msvc@15.4.2":
+  version "15.4.2"
+  resolved "https://registry.yarnpkg.com/@next/swc-win32-x64-msvc/-/swc-win32-x64-msvc-15.4.2.tgz#c23402879f14a0647a9e6890537fa07068452912"
+  integrity sha512-FxwauyexSFu78wEqR/+NB9MnqXVj6SxJKwcVs2CRjeSX/jBagDCgtR2W36PZUYm0WPgY1pQ3C1+nn7zSnwROuw==
 
 "@nodelib/fs.scandir@2.1.5":
   version "2.1.5"
@@ -443,10 +443,10 @@
   resolved "https://registry.yarnpkg.com/@nolyfill/is-core-module/-/is-core-module-1.0.39.tgz#3dc35ba0f1e66b403c00b39344f870298ebb1c8e"
   integrity sha512-nn5ozdjYQpUCZlWGuxcJY/KpxkWQs4DcbMCmKojjyrYDEAGy4Ce19NN4v5MduafTwJlbKc99UA8YhSVqq9yPZA==
 
-"@odigos/ui-kit@^0.0.58":
-  version "0.0.58"
-  resolved "https://registry.yarnpkg.com/@odigos/ui-kit/-/ui-kit-0.0.58.tgz#58843b501b14912800d29f2e72456963817d39b9"
-  integrity sha512-FKz3YRBC+g9RsOfBwrhNYUOo/c2k/VkH2Ss4TzLube2G/kC/cNP9Fs/oqA4C7OJ9KR784hMAiL5+XedMYe7D+g==
+"@odigos/ui-kit@^0.0.63":
+  version "0.0.63"
+  resolved "https://registry.yarnpkg.com/@odigos/ui-kit/-/ui-kit-0.0.63.tgz#9f119b0910731cb8f14671edab18df29a396b782"
+  integrity sha512-vRfebFa9Etw3TnVdgSRbhmwnXtMlfg+hMvTgyRjZ0WrXeV8KxxTri4KSOKhhZZr0zkEL9PdN1QL4wsjQpS8L/Q==
   dependencies:
     "@xyflow/react" "^12.8.2"
     javascript-time-ago "^2.5.11"
@@ -543,10 +543,10 @@
   dependencies:
     undici-types "~7.8.0"
 
-"@types/node@24.0.14":
-  version "24.0.14"
-  resolved "https://registry.yarnpkg.com/@types/node/-/node-24.0.14.tgz#6e3d4fb6d858c48c69707394e1a0e08ce1ecc1bc"
-  integrity sha512-4zXMWD91vBLGRtHK3YbIoFMia+1nqEz72coM42C5ETjnNCa/heoj7NT1G67iAfOqMmcfhuCZ4uNpyz8EjlAejw==
+"@types/node@24.0.15":
+  version "24.0.15"
+  resolved "https://registry.yarnpkg.com/@types/node/-/node-24.0.15.tgz#f34fbc973e7d64217106e0c59ed8761e6b51381e"
+  integrity sha512-oaeTSbCef7U/z7rDeJA138xpG3NuKc64/rZ2qmUFkFJmnMsAPaluIifqyWd8hSSMxyP9oie3dLAqYPblag9KgA==
   dependencies:
     undici-types "~7.8.0"
 
@@ -1749,12 +1749,12 @@ escape-string-regexp@^4.0.0:
   resolved "https://registry.yarnpkg.com/escape-string-regexp/-/escape-string-regexp-4.0.0.tgz#14ba83a5d373e3d311e5afca29cf5bfad965bf34"
   integrity sha512-TtpcNJ3XAzx3Gq8sWRzJaVajRs0uVxA2YAkdb1jm2YkPz4G6egUFAyA3n5vtEIZefPk5Wa4UXbKuS5fKkJWdgA==
 
-eslint-config-next@15.4.1:
-  version "15.4.1"
-  resolved "https://registry.yarnpkg.com/eslint-config-next/-/eslint-config-next-15.4.1.tgz#bd9457fab7c7084d034a643f4e1770d45dcca97d"
-  integrity sha512-XIIN+lq8XuSwXUrcv+0uHMDFGJFPxLAw04/a4muFZYygSvStvVa15nY7kh4Il6yOVJyxdMUyVdQ9ApGedaeupw==
+eslint-config-next@15.4.2:
+  version "15.4.2"
+  resolved "https://registry.yarnpkg.com/eslint-config-next/-/eslint-config-next-15.4.2.tgz#7a9f71def0bd2f73c74f942142a9dd553a403bb6"
+  integrity sha512-rAeZyTWn1/36Y+S+KpJ/W+RAUmM6fpBWsON4Uci+5l9DIKrhkMK0rgAZQ45ktx+xFk5tyYwkTBGit/9jalsHrw==
   dependencies:
-    "@next/eslint-plugin-next" "15.4.1"
+    "@next/eslint-plugin-next" "15.4.2"
     "@rushstack/eslint-patch" "^1.10.3"
     "@typescript-eslint/eslint-plugin" "^5.4.2 || ^6.0.0 || ^7.0.0 || ^8.0.0"
     "@typescript-eslint/parser" "^5.4.2 || ^6.0.0 || ^7.0.0 || ^8.0.0"
@@ -2936,25 +2936,25 @@ natural-compare@^1.4.0:
   resolved "https://registry.yarnpkg.com/natural-compare/-/natural-compare-1.4.0.tgz#4abebfeed7541f2c27acfb29bdbbd15c8d5ba4f7"
   integrity sha512-OWND8ei3VtNC9h7V60qff3SVobHr996CTwgxubgyQYEpg290h9J0buyECNNJexkFm5sOajh5G116RYA1c8ZMSw==
 
-next@15.4.1:
-  version "15.4.1"
-  resolved "https://registry.yarnpkg.com/next/-/next-15.4.1.tgz#05c96856177b5077d98de1714a3e414b7b0959f3"
-  integrity sha512-eNKB1q8C7o9zXF8+jgJs2CzSLIU3T6bQtX6DcTnCq1sIR1CJ0GlSyRs1BubQi3/JgCnr9Vr+rS5mOMI38FFyQw==
+next@15.4.2:
+  version "15.4.2"
+  resolved "https://registry.yarnpkg.com/next/-/next-15.4.2.tgz#47f31a94bdb6a8e2d8eb7698a9cfc9886728eedb"
+  integrity sha512-oH1rmFso+84NIkocfuxaGKcXIjMUTmnzV2x0m8qsYtB4gD6iflLMESXt5XJ8cFgWMBei4v88rNr/j+peNg72XA==
   dependencies:
-    "@next/env" "15.4.1"
+    "@next/env" "15.4.2"
     "@swc/helpers" "0.5.15"
     caniuse-lite "^1.0.30001579"
     postcss "8.4.31"
     styled-jsx "5.1.6"
   optionalDependencies:
-    "@next/swc-darwin-arm64" "15.4.1"
-    "@next/swc-darwin-x64" "15.4.1"
-    "@next/swc-linux-arm64-gnu" "15.4.1"
-    "@next/swc-linux-arm64-musl" "15.4.1"
-    "@next/swc-linux-x64-gnu" "15.4.1"
-    "@next/swc-linux-x64-musl" "15.4.1"
-    "@next/swc-win32-arm64-msvc" "15.4.1"
-    "@next/swc-win32-x64-msvc" "15.4.1"
+    "@next/swc-darwin-arm64" "15.4.2"
+    "@next/swc-darwin-x64" "15.4.2"
+    "@next/swc-linux-arm64-gnu" "15.4.2"
+    "@next/swc-linux-arm64-musl" "15.4.2"
+    "@next/swc-linux-x64-gnu" "15.4.2"
+    "@next/swc-linux-x64-musl" "15.4.2"
+    "@next/swc-win32-arm64-msvc" "15.4.2"
+    "@next/swc-win32-x64-msvc" "15.4.2"
     sharp "^0.34.3"
 
 node-releases@^2.0.19:
---FILE---
@@ -46,4 +46,4 @@ rules:
     resourceNames:
       - action-validating-webhook-configuration
     verbs:
-      - update
\ No newline at end of file
+      - update
---FILE---
@@ -41,6 +41,11 @@ spec:
           spec:
             description: CollectorsGroupSpec defines the desired state of Collector
             properties:
+              clusterMetricsEnabled:
+                description: |-
+                  ClusterMetricsEnabled is a feature that allows you to enable the cluster metrics.
+                  It is disabled by default and can be enabled by setting the enabled flag to true.
+                type: boolean
               collectorOwnMetricsPort:
                 description: |-
                   The port to use for exposing the collector's own metrics as a prometheus endpoint.
---FILE---
@@ -0,0 +1,65 @@
+{{- if .Values.collectorGateway.clusterMetricsEnabled }}
+apiVersion: rbac.authorization.k8s.io/v1
+kind: ClusterRole
+metadata:
+  name: odigos-gateway
+  labels:
+    odigos.io/system-object: "true"
+rules:
+  - apiGroups:
+      - ""
+    resources:
+      - events
+      - namespaces
+      - namespaces/status
+      - nodes
+      - nodes/spec
+      - pods
+      - pods/status
+      - replicationcontrollers
+      - replicationcontrollers/status
+      - resourcequotas
+      - services
+    verbs:
+      - get
+      - list
+      - watch
+  - apiGroups:
+      - apps
+    resources:
+      - daemonsets
+      - deployments
+      - replicasets
+      - statefulsets
+    verbs:
+      - get
+      - list
+      - watch
+  - apiGroups:
+      - extensions
+    resources:
+      - daemonsets
+      - deployments
+      - replicasets
+    verbs:
+      - get
+      - list
+      - watch
+  - apiGroups:
+      - batch
+    resources:
+      - jobs
+      - cronjobs
+    verbs:
+      - get
+      - list
+      - watch
+  - apiGroups:
+      - autoscaling
+    resources:
+      - horizontalpodautoscalers
+    verbs:
+      - get
+      - list
+      - watch
+{{- end }}
---FILE---
@@ -0,0 +1,16 @@
+{{- if .Values.collectorGateway.clusterMetricsEnabled }}
+apiVersion: rbac.authorization.k8s.io/v1
+kind: ClusterRoleBinding
+metadata:
+  name: odigos-gateway
+  labels:
+    odigos.io/system-object: "true"
+roleRef:
+  apiGroup: rbac.authorization.k8s.io
+  kind: ClusterRole
+  name: odigos-gateway
+subjects:
+- kind: ServiceAccount
+  name: odigos-gateway
+  namespace: {{ .Release.Namespace }}
+{{- end }}
---FILE---
@@ -15,4 +15,18 @@ rules:
     verbs:
       - get
       - list
-      - watch
\ No newline at end of file
+      - watch
+{{- if .Values.collectorGateway.clusterMetricsEnabled }}
+  - apiGroups:
+    - coordination.k8s.io
+    resources:
+    - leases
+    verbs:
+    - get
+    - list
+    - watch
+    - create
+    - update
+    - patch
+    - delete
+{{- end }}
---FILE---
@@ -70,6 +70,7 @@ data:
       goMemLimitMiB: {{ . }}
       {{- end }}
       serviceGraphDisabled: {{ .Values.collectorGateway.serviceGraphDisabled }}
+      clusterMetricsEnabled: {{ .Values.collectorGateway.clusterMetricsEnabled }}
     {{- end }}
     {{- if .Values.collectorNode }}
     collectorNode:
@@ -169,4 +170,4 @@ data:
       {{- if .Values.rollout.automaticRolloutDisabled }}
       automaticRolloutDisabled: {{ .Values.rollout.automaticRolloutDisabled }}
       {{- end }}
-    {{- end }}
\ No newline at end of file
+    {{- end }}
---FILE---
@@ -21,3 +21,16 @@ rules:
     verbs:
       - update
 {{- end }}
+  - apiGroups:
+      - 'batch'
+    resources:
+      - cronjobs
+    verbs:
+      - list
+      - watch
+  - apiGroups:
+      - ''
+    resources:
+      - configmaps
+    verbs:
+      - list
---FILE---
@@ -21,6 +21,7 @@ rules:
     resourceNames:
       - effective-config
       - odigos-deployment
+      - odigos-go-offsets
     verbs:
       - patch
       - create
@@ -72,3 +73,25 @@ rules:
       - get
       - list
       - watch
+  - apiGroups:
+      - 'batch'
+    resources:
+      - cronjobs
+    resourceNames:
+      - 'odigos-go-offsets-updater'
+    verbs:
+      - get
+      - list
+      - watch
+      - create
+      - update
+      - patch
+      - delete
+  - apiGroups:
+      - 'apps'
+    resources:
+      - 'daemonsets'
+    resourceNames:
+      - 'odiglet'
+    verbs:
+      - 'patch'
---FILE---
@@ -99,6 +99,11 @@ collectorGateway:
   # Service Graph is a feature that allows you to visualize the service graph of your application.
   # It is enabled by default and can be disabled by setting the disabled flag to true.
   serviceGraphDisabled: false
+  # Cluster Metrics settings
+  # Cluster Metrics is a feature that allows you to enable the cluster metrics.
+  # [https://github.com/open-telemetry/opentelemetry-collector-contrib/blob/main/receiver/k8sclusterreceiver]
+  # It is disabled by default and can be enabled by setting the enabled flag to true.
+  clusterMetricsEnabled: false
 
 
 collectorNode:
---FILE---
@@ -5,7 +5,7 @@ go 1.24.0
 require (
 	github.com/go-logr/logr v1.4.3
 	github.com/odigos-io/odigos/distros v0.0.0
-	github.com/odigos-io/runtime-detector v0.0.8
+	github.com/odigos-io/runtime-detector v0.0.9
 	go.opentelemetry.io/otel v1.35.0
 	go.opentelemetry.io/otel/metric v1.35.0
 	golang.org/x/sync v0.14.0
@@ -18,7 +18,6 @@ require (
 	github.com/odigos-io/odigos/common v0.0.0 // indirect
 	go.opentelemetry.io/auto/sdk v1.1.0 // indirect
 	go.opentelemetry.io/otel/trace v1.35.0 // indirect
-	golang.org/x/net v0.40.0 // indirect
 	golang.org/x/sys v0.33.0 // indirect
 )
 
---FILE---
@@ -25,8 +25,8 @@ github.com/mdlayher/netlink v1.7.2 h1:/UtM3ofJap7Vl4QWCPDGXY8d3GIY2UGSDbK+QWmY8/
 github.com/mdlayher/netlink v1.7.2/go.mod h1:xraEF7uJbxLhc5fpHL4cPe221LI2bdttWlU+ZGLfQSw=
 github.com/mdlayher/socket v0.4.1 h1:eM9y2/jlbs1M615oshPQOHZzj6R6wMT7bX5NPiQvn2U=
 github.com/mdlayher/socket v0.4.1/go.mod h1:cAqeGjoufqdxWkD7DkpyS+wcefOtmu5OQ8KuoJGIReA=
-github.com/odigos-io/runtime-detector v0.0.8 h1:cP3oDchHsv1gSq8wvFZGVALy451NQms+xVI8dzaHr20=
-github.com/odigos-io/runtime-detector v0.0.8/go.mod h1:K1EaeI2hpR/SmDUNredYgQocqw6wdJeaBLFlMqUVKwA=
+github.com/odigos-io/runtime-detector v0.0.9 h1:hU2wtc8F3Ka8bANkn+YF3/DG4sz+gq5J42Ij/tQ6mfU=
+github.com/odigos-io/runtime-detector v0.0.9/go.mod h1:K1EaeI2hpR/SmDUNredYgQocqw6wdJeaBLFlMqUVKwA=
 github.com/pmezard/go-difflib v1.0.1-0.20181226105442-5d4384ee4fb2 h1:Jamvg5psRIccs7FGNTlIRMkT8wgtp5eCXdBlqhYGL6U=
 github.com/pmezard/go-difflib v1.0.1-0.20181226105442-5d4384ee4fb2/go.mod h1:iKH77koFhYxTK1pcRnkKkqfTogsbg7gZNVY4sRDYZ/4=
 github.com/rogpeppe/go-internal v1.13.1 h1:KvO1DLK/DRN07sQ1LQKScxyZJuNnedQ5/wKSR38lUII=
@@ -41,8 +41,8 @@ go.opentelemetry.io/otel/metric v1.35.0 h1:0znxYu2SNyuMSQT4Y9WDWej0VpcsxkuklLa4/
 go.opentelemetry.io/otel/metric v1.35.0/go.mod h1:nKVFgxBZ2fReX6IlyW28MgZojkoAkJGaE8CpgeAU3oE=
 go.opentelemetry.io/otel/trace v1.35.0 h1:dPpEfJu1sDIqruz7BHFG3c7528f6ddfSWfFDVt/xgMs=
 go.opentelemetry.io/otel/trace v1.35.0/go.mod h1:WUk7DtFp1Aw2MkvqGdwiXYDZZNvA/1J8o6xRXLrIkyc=
-golang.org/x/net v0.40.0 h1:79Xs7wF06Gbdcg4kdCCIQArK11Z1hr5POQ6+fIYHNuY=
-golang.org/x/net v0.40.0/go.mod h1:y0hY0exeL2Pku80/zKK7tpntoX23cqL3Oa6njdgRtds=
+golang.org/x/net v0.38.0 h1:vRMAPTMaeGqVhG5QyLJHqNDwecKTomGeqbnfZyKlBI8=
+golang.org/x/net v0.38.0/go.mod h1:ivrbrMbzFq5J41QOQh0siUuly180yBYtLp+CKbEaFx8=
 golang.org/x/sync v0.14.0 h1:woo0S4Yywslg6hp4eUFjTVOyKt0RookbpAHG4c1HmhQ=
 golang.org/x/sync v0.14.0/go.mod h1:1dzgHSNfp02xaA81J2MS99Qcpr2w7fw1gpm99rleRqA=
 golang.org/x/sys v0.33.0 h1:q3i8TbbEz+JRD9ywIRlyRAQbM0qF7hu24q3teo2hbuw=
---FILE---
@@ -57,6 +57,13 @@ func WithAttributes(identifying []odigosv1.Attribute, nonIdentifying []odigosv1.
 	})
 }
 
+func WithComponents(components []odigosv1.InstrumentationLibraryStatus) InstrumentationInstanceOption {
+	return updateInstrumentationInstanceStatusOpt(func(s odigosv1.InstrumentationInstanceStatus) odigosv1.InstrumentationInstanceStatus {
+		s.Components = components
+		return s
+	})
+}
+
 //nolint:all
 func updateInstrumentationInstanceStatus(status odigosv1.InstrumentationInstanceStatus, options ...InstrumentationInstanceOption) odigosv1.InstrumentationInstanceStatus {
 	for _, option := range options {
---FILE---
@@ -14,7 +14,7 @@ require (
 	github.com/odigos-io/odigos/opampserver v0.0.0
 	github.com/odigos-io/odigos/procdiscovery v0.0.0
 	github.com/odigos-io/opentelemetry-zap-bridge v0.0.5
-	github.com/odigos-io/runtime-detector v0.0.8
+	github.com/odigos-io/runtime-detector v0.0.9
 	go.opentelemetry.io/auto v0.21.0
 	go.opentelemetry.io/otel v1.36.0
 	go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracegrpc v1.36.0
---FILE---
@@ -100,8 +100,8 @@ github.com/munnerz/goautoneg v0.0.0-20191010083416-a7dc8b61c822 h1:C3w9PqII01/Oq
 github.com/munnerz/goautoneg v0.0.0-20191010083416-a7dc8b61c822/go.mod h1:+n7T8mK8HuQTcFwEeznm/DIxMOiR9yIdICNftLE1DvQ=
 github.com/odigos-io/opentelemetry-zap-bridge v0.0.5 h1:UDEKtgab42nGVSvA/F3lLKUYFPETtpl7kpxM9BKBlWk=
 github.com/odigos-io/opentelemetry-zap-bridge v0.0.5/go.mod h1:K98wHhktQ6vCTqeFztcpBDtPTe88vxVgZFlbeGobt24=
-github.com/odigos-io/runtime-detector v0.0.8 h1:cP3oDchHsv1gSq8wvFZGVALy451NQms+xVI8dzaHr20=
-github.com/odigos-io/runtime-detector v0.0.8/go.mod h1:K1EaeI2hpR/SmDUNredYgQocqw6wdJeaBLFlMqUVKwA=
+github.com/odigos-io/runtime-detector v0.0.9 h1:hU2wtc8F3Ka8bANkn+YF3/DG4sz+gq5J42Ij/tQ6mfU=
+github.com/odigos-io/runtime-detector v0.0.9/go.mod h1:K1EaeI2hpR/SmDUNredYgQocqw6wdJeaBLFlMqUVKwA=
 github.com/onsi/ginkgo/v2 v2.22.0 h1:Yed107/8DjTr0lKCNt7Dn8yQ6ybuDRQoMGrNFKzMfHg=
 github.com/onsi/ginkgo/v2 v2.22.0/go.mod h1:7Du3c42kxCUegi0IImZ1wUQzMBVecgIHjR1C+NkhLQo=
 github.com/onsi/gomega v1.36.1 h1:bJDPBO7ibjxcbHMgSCoo4Yj18UWbKDlLwX1x9sybDcw=
---FILE---
@@ -3,6 +3,7 @@ package server
 import (
 	"bytes"
 	"context"
+	"encoding/json"
 	"fmt"
 
 	"github.com/go-logr/logr"
@@ -183,6 +184,42 @@ func (c *ConnectionHandlers) UpdateInstrumentationInstanceStatus(ctx context.Con
 		// always record healthy status into the CRD, to reflect the current state
 		healthy := message.Health.Healthy
 		dynamicOptions = append(dynamicOptions, instrumentation_instance.WithHealthy(&healthy, message.Health.Status, &message.Health.LastError))
+
+		if len(message.Health.ComponentHealthMap) > 0 {
+			components := make([]odigosv1.InstrumentationLibraryStatus, 0, len(message.Health.ComponentHealthMap))
+			for name, comp := range message.Health.ComponentHealthMap {
+				libStatus := odigosv1.InstrumentationLibraryStatus{
+					Name:           name,
+					Type:           odigosv1.InstrumentationLibraryTypeInstrumentation,
+					Healthy:        &comp.Healthy,
+					LastStatusTime: metav1.Now(),
+				}
+
+				// Try parsing comp.Status JSON string into NonIdentifyingAttributes
+				if comp.Status != "" {
+					var parsed map[string]interface{}
+					err := json.Unmarshal([]byte(comp.Status), &parsed)
+					if err != nil {
+						// fallback to setting it as plain message if parsing fails
+						libStatus.Reason = "instrumentation.details"
+						libStatus.Message = comp.Status
+					} else {
+						// set key-value pairs as NonIdentifyingAttributes
+						attrs := make([]odigosv1.Attribute, 0, len(parsed))
+						for k, v := range parsed {
+							attrs = append(attrs, odigosv1.Attribute{
+								Key:   k,
+								Value: fmt.Sprintf("%v", v),
+							})
+						}
+						libStatus.NonIdentifyingAttributes = attrs
+					}
+				}
+
+				components = append(components, libStatus)
+			}
+			dynamicOptions = append(dynamicOptions, instrumentation_instance.WithComponents(components))
+		}
 	}
 
 	if len(dynamicOptions) > 0 {
---FILE---
@@ -3,7 +3,7 @@
 # To re-generate a bundle for another specific version without changing the standard setup, you can:
 # - use the VERSION as arg of the bundle target (e.g make bundle VERSION=0.0.2)
 # - use environment variables to overwrite this value (e.g export VERSION=0.0.2)
-VERSION ?= 1.0.206
+VERSION ?= 1.0.212
 
 # CHANNELS define the bundle channels used in the bundle.
 # Add a new line here if you would like to change its default config. (E.g CHANNELS = "candidate,fast,stable")
---FILE---
@@ -0,0 +1 @@
+damemi
---FILE---
@@ -0,0 +1,6 @@
+apiVersion: v1
+data:
+  ODIGOS_VERSION: 1.0.212
+kind: ConfigMap
+metadata:
+  name: odigos-operator-odigos-version-5472996t4d
---FILE---
@@ -1,6 +0,0 @@
-apiVersion: v1
-data:
-  ODIGOS_VERSION: 1.0.206
-kind: ConfigMap
-metadata:
-  name: odigos-operator-odigos-version-f982d26dtt
---FILE---
@@ -19,8 +19,8 @@ metadata:
       ]
     capabilities: Basic Install
     categories: Logging & Tracing
-    containerImage: registry.connect.redhat.com/odigos/odigos-certified-operator-ubi9@sha256:1826316c1e0f23833745654fdca52a2737c9e454f93ce38de2f4981e4d81f5c2
-    createdAt: "2025-07-09T15:00:38Z"
+    containerImage: registry.connect.redhat.com/odigos/odigos-certified-operator-ubi9@sha256:c221eb2be22c2fcabcee728429bbca1255e0e31642c572e4dc40096d1d35e0d1
+    createdAt: "2025-07-18T13:23:10Z"
     description: Odigos enables automatic distributed tracing with OpenTelemetry and eBPF.
     features.operators.openshift.io/disconnected: "false"
     features.operators.openshift.io/fips-compliant: "true"
@@ -29,12 +29,11 @@ metadata:
     features.operators.openshift.io/token-auth-aws: "false"
     features.operators.openshift.io/token-auth-azure: "false"
     features.operators.openshift.io/token-auth-gcp: "false"
-    operators.openshift.io/valid-subscription: Odigos Enterprise subscription (for
-      enterprise features)
-    operators.operatorframework.io/builder: operator-sdk-v1.39.1
+    operators.openshift.io/valid-subscription: Odigos Enterprise subscription (for enterprise features)
+    operators.operatorframework.io/builder: operator-sdk-v1.40.0
     operators.operatorframework.io/project_layout: go.kubebuilder.io/v4
     support: Odigos
-  name: odigos-operator.v1.0.206
+  name: odigos-operator.v1.0.212
   namespace: odigos-operator-system
 spec:
   apiservicedefinitions: {}
@@ -126,325 +125,320 @@ spec:
     With Odigos installed, follow the Odigos docs at docs.odigos.io for instructions on instrumenting applications and configuring destinations.
   displayName: Odigos Operator
   icon:
-  - base64data: PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxNiIgaGVpZ2h0PSIxNiIgdmlld0JveD0iMCAtMiAxNiAxNiIgZmlsbD0iIzE1MTUxNSI+CiAgPHBhdGgKICAgIGQ9Ik01LjE3MjE1IDkuMDE4ODRMMi4xODM3NyA3LjY5ODEzQzEuNDgxNTkgNy4zODczMiAxLjA0NDggNi43MzY3NyAxLjA0NDggNS45OTk0OEMxLjA0NDggNS4yNjIyIDEuNDgwNTYgNC42MTE2NSAyLjE4Mzc3IDQuMzAwODNMNi4zNjE3MiAyLjQ1MzQ5TDYuNDUxNTYgMi40MTQyNVYwSDEuNjYxMjdDMS4wNDE3IDAgMC41Mzg4MTggMC40NzgxIDAuNTM4ODE4IDEuMDY3NzJWMTAuOTMxMkMwLjUzODgxOCAxMS41MjA5IDEuMDQxNyAxMS45OTkgMS42NjEyNyAxMS45OTlINS44MzMwM0g2LjQ1MjU5VjkuNTY4Mkw1LjE3MzE5IDkuMDE3ODFINS4xNzIxNVY5LjAxODg0WiIgLz4KICA8cGF0aAogICAgZD0iTTE0LjMzOTcgMEg5LjU0ODRWMi40NDExTDEwLjgwNDEgMi45ODExNUwxMC44MDEgMi45Njk4TDEzLjgxNjIgNC4zMDI5QzE0LjUxODQgNC42MTM3MiAxNC45NTUyIDUuMjY0MjYgMTQuOTU1MiA2LjAwMTU1QzE0Ljk1NTIgNi43Mzg4MyAxNC41MTk0IDcuMzg5MzggMTMuODE2MiA3LjcwMDJMMTAuMTY0OSA5LjMxNDE3TDkuNTQ3MzYgOS41NzY0NlYxMkgxNC4zMzg3QzE0Ljk1ODMgMTIgMTUuNDYxMSAxMS41MjE5IDE1LjQ2MTEgMTAuOTMyM1YxLjA2NzcyQzE1LjQ2MTEgMC40NzgxIDE0Ljk1ODMgMCAxNC4zMzg3IDBIMTQuMzM5N1oiIC8+CiAgPHBhdGgKICAgIGQ9Ik04LjAwMDQ4IDguNDc5NzJDOS4zNjk3MiA4LjQ3OTcyIDEwLjQ4MDggNy4zNjk2NiAxMC40ODA4IDUuOTk5MzhDMTAuNDgwOCA0LjYyOTEgOS4zNzA3NiAzLjUxOTA0IDguMDAwNDggMy41MTkwNEM2LjYzMDIgMy41MTkwNCA1LjUyMDE0IDQuNjI5MSA1LjUyMDE0IDUuOTk5MzhDNS41MjAxNCA3LjM2OTY2IDYuNjMwMiA4LjQ3OTcyIDguMDAwNDggOC40Nzk3MloiIC8+Cjwvc3ZnPg==
-    mediatype: image/svg+xml
+    - base64data: PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxNiIgaGVpZ2h0PSIxNiIgdmlld0JveD0iMCAtMiAxNiAxNiIgZmlsbD0iIzE1MTUxNSI+CiAgPHBhdGgKICAgIGQ9Ik01LjE3MjE1IDkuMDE4ODRMMi4xODM3NyA3LjY5ODEzQzEuNDgxNTkgNy4zODczMiAxLjA0NDggNi43MzY3NyAxLjA0NDggNS45OTk0OEMxLjA0NDggNS4yNjIyIDEuNDgwNTYgNC42MTE2NSAyLjE4Mzc3IDQuMzAwODNMNi4zNjE3MiAyLjQ1MzQ5TDYuNDUxNTYgMi40MTQyNVYwSDEuNjYxMjdDMS4wNDE3IDAgMC41Mzg4MTggMC40NzgxIDAuNTM4ODE4IDEuMDY3NzJWMTAuOTMxMkMwLjUzODgxOCAxMS41MjA5IDEuMDQxNyAxMS45OTkgMS42NjEyNyAxMS45OTlINS44MzMwM0g2LjQ1MjU5VjkuNTY4Mkw1LjE3MzE5IDkuMDE3ODFINS4xNzIxNVY5LjAxODg0WiIgLz4KICA8cGF0aAogICAgZD0iTTE0LjMzOTcgMEg5LjU0ODRWMi40NDExTDEwLjgwNDEgMi45ODExNUwxMC44MDEgMi45Njk4TDEzLjgxNjIgNC4zMDI5QzE0LjUxODQgNC42MTM3MiAxNC45NTUyIDUuMjY0MjYgMTQuOTU1MiA2LjAwMTU1QzE0Ljk1NTIgNi43Mzg4MyAxNC41MTk0IDcuMzg5MzggMTMuODE2MiA3LjcwMDJMMTAuMTY0OSA5LjMxNDE3TDkuNTQ3MzYgOS41NzY0NlYxMkgxNC4zMzg3QzE0Ljk1ODMgMTIgMTUuNDYxMSAxMS41MjE5IDE1LjQ2MTEgMTAuOTMyM1YxLjA2NzcyQzE1LjQ2MTEgMC40NzgxIDE0Ljk1ODMgMCAxNC4zMzg3IDBIMTQuMzM5N1oiIC8+CiAgPHBhdGgKICAgIGQ9Ik04LjAwMDQ4IDguNDc5NzJDOS4zNjk3MiA4LjQ3OTcyIDEwLjQ4MDggNy4zNjk2NiAxMC40ODA4IDUuOTk5MzhDMTAuNDgwOCA0LjYyOTEgOS4zNzA3NiAzLjUxOTA0IDguMDAwNDggMy41MTkwNEM2LjYzMDIgMy41MTkwNCA1LjUyMDE0IDQuNjI5MSA1LjUyMDE0IDUuOTk5MzhDNS41MjAxNCA3LjM2OTY2IDYuNjMwMiA4LjQ3OTcyIDguMDAwNDggOC40Nzk3MloiIC8+Cjwvc3ZnPg==
+      mediatype: image/svg+xml
   install:
     spec:
       clusterPermissions:
-      - rules:
-        - apiGroups:
-          - ""
-          resources:
-          - configmaps
-          - endpoints
-          - secrets
-          verbs:
-          - create
-          - delete
-          - get
-          - list
-          - patch
-          - update
-          - watch
-        - apiGroups:
-          - ""
-          resources:
-          - configmaps/finalizers
-          - pods/finalizers
-          verbs:
-          - update
-        - apiGroups:
-          - ""
-          resources:
-          - events
-          verbs:
-          - create
-          - patch
-        - apiGroups:
-          - ""
-          resources:
-          - namespaces
-          verbs:
-          - get
-          - list
-          - patch
-          - watch
-        - apiGroups:
-          - ""
-          resources:
-          - nodes
-          verbs:
-          - get
-          - list
-          - patch
-          - update
-          - watch
-        - apiGroups:
-          - ""
-          resources:
-          - nodes/proxy
-          - nodes/stats
-          verbs:
-          - get
-          - list
-        - apiGroups:
-          - ""
-          resources:
-          - pods
-          verbs:
-          - get
-          - list
-          - watch
-        - apiGroups:
-          - ""
-          resources:
-          - pods/status
-          verbs:
-          - get
-        - apiGroups:
-          - ""
-          resources:
-          - serviceaccounts
-          verbs:
-          - create
-          - delete
-          - get
-          - list
-          - patch
-          - watch
-        - apiGroups:
-          - ""
-          resources:
-          - services
-          verbs:
-          - create
-          - delete
-          - deletecollection
-          - get
-          - list
-          - patch
-          - update
-          - watch
-        - apiGroups:
-          - actions.odigos.io
-          resources:
-          - '*'
-          verbs:
-          - create
-          - delete
-          - get
-          - list
-          - patch
-          - update
-          - watch
-        - apiGroups:
-          - actions.odigos.io
-          resources:
-          - '*/status'
-          verbs:
-          - get
-          - patch
-          - update
-        - apiGroups:
-          - admissionregistration.k8s.io
-          resources:
-          - mutatingwebhookconfigurations
-          - validatingwebhookconfigurations
-          verbs:
-          - create
-          - delete
-          - get
-          - list
-          - patch
-          - update
-          - watch
-        - apiGroups:
-          - apiextensions.k8s.io
-          resources:
-          - customresourcedefinitions
-          verbs:
-          - create
-          - delete
-          - get
-          - list
-          - patch
-          - update
-          - watch
-        - apiGroups:
-          - apps
-          resources:
-          - daemonsets
-          - deployments
-          - replicasets
-          - statefulsets
-          verbs:
-          - create
-          - delete
-          - deletecollection
-          - get
-          - list
-          - patch
-          - update
-          - watch
-        - apiGroups:
-          - apps
-          resources:
-          - daemonsets/finalizers
-          - deployments/finalizers
-          - replicasets/finalizers
-          - statefulsets/finalizers
-          verbs:
-          - update
-        - apiGroups:
-          - apps
-          resources:
-          - daemonsets/status
-          - deployments/status
-          - statefulsets/status
-          verbs:
-          - get
-        - apiGroups:
-          - autoscaling
-          resources:
-          - horizontalpodautoscalers
-          verbs:
-          - create
-          - delete
-          - patch
-          - update
-        - apiGroups:
-          - batch
-          resources:
-          - cronjobs
-          verbs:
-          - get
-          - list
-          - patch
-          - update
-          - watch
-        - apiGroups:
-          - coordination.k8s.io
-          resources:
-          - leases
-          verbs:
-          - create
-          - delete
-          - get
-          - list
-          - patch
-          - update
-          - watch
-        - apiGroups:
-          - odigos.io
-          resources:
-          - '*'
-          verbs:
-          - '*'
-        - apiGroups:
-          - odigos.io
-          resources:
-          - collectorsgroups/finalizers
-          - sources/finalizers
-          verbs:
-          - update
-        - apiGroups:
-          - odigos.io
-          resources:
-          - collectorsgroups/status
-          - destinations/status
-          - instrumentationconfigs/status
-          - instrumentationinstances/status
-          verbs:
-          - get
-          - list
-          - patch
-          - update
-          - watch
-        - apiGroups:
-          - operator.odigos.io
-          resources:
-          - odigos
-          verbs:
-          - create
-          - delete
-          - get
-          - list
-          - patch
-          - update
-          - watch
-        - apiGroups:
-          - operator.odigos.io
-          resources:
-          - odigos/finalizers
-          verbs:
-          - update
-        - apiGroups:
-          - operator.odigos.io
-          resources:
-          - odigos/status
-          verbs:
-          - get
-          - patch
-          - update
-        - apiGroups:
-          - policy
-          resourceNames:
-          - privileged
-          resources:
-          - podsecuritypolicies
-          verbs:
-          - use
-        - apiGroups:
-          - rbac.authorization.k8s.io
-          resources:
-          - clusterrolebindings
-          - clusterroles
-          - rolebindings
-          - roles
-          verbs:
-          - create
-          - delete
-          - get
-          - list
-          - patch
-          - update
-          - watch
-        - apiGroups:
-          - security.openshift.io
-          resources:
-          - securitycontextconstraints
-          verbs:
-          - use
-        - apiGroups:
-          - authentication.k8s.io
-          resources:
-          - tokenreviews
-          verbs:
-          - create
-        - apiGroups:
-          - authorization.k8s.io
-          resources:
-          - subjectaccessreviews
-          verbs:
-          - create
-        serviceAccountName: odigos-operator-controller-manager
+        - rules:
+            - apiGroups:
+                - ""
+              resources:
+                - configmaps
+                - endpoints
+                - secrets
+              verbs:
+                - create
+                - delete
+                - get
+                - list
+                - patch
+                - update
+                - watch
+            - apiGroups:
+                - ""
+              resources:
+                - configmaps/finalizers
+                - pods/finalizers
+              verbs:
+                - update
+            - apiGroups:
+                - ""
+              resources:
+                - events
+              verbs:
+                - create
+                - patch
+            - apiGroups:
+                - ""
+              resources:
+                - namespaces
+              verbs:
+                - get
+                - list
+                - patch
+                - watch
+            - apiGroups:
+                - ""
+              resources:
+                - nodes
+              verbs:
+                - get
+                - list
+                - patch
+                - update
+                - watch
+            - apiGroups:
+                - ""
+              resources:
+                - nodes/proxy
+                - nodes/stats
+              verbs:
+                - get
+                - list
+            - apiGroups:
+                - ""
+              resources:
+                - pods
+              verbs:
+                - get
+                - list
+                - watch
+            - apiGroups:
+                - ""
+              resources:
+                - pods/status
+              verbs:
+                - get
+            - apiGroups:
+                - ""
+              resources:
+                - serviceaccounts
+              verbs:
+                - create
+                - delete
+                - get
+                - list
+                - patch
+                - watch
+            - apiGroups:
+                - ""
+              resources:
+                - services
+              verbs:
+                - create
+                - delete
+                - deletecollection
+                - get
+                - list
+                - patch
+                - update
+                - watch
+            - apiGroups:
+                - actions.odigos.io
+              resources:
+                - '*'
+              verbs:
+                - create
+                - delete
+                - get
+                - list
+                - patch
+                - update
+                - watch
+            - apiGroups:
+                - actions.odigos.io
+              resources:
+                - '*/status'
+              verbs:
+                - get
+                - patch
+                - update
+            - apiGroups:
+                - admissionregistration.k8s.io
+              resources:
+                - mutatingwebhookconfigurations
+                - validatingwebhookconfigurations
+              verbs:
+                - create
+                - delete
+                - get
+                - list
+                - patch
+                - update
+                - watch
+            - apiGroups:
+                - apiextensions.k8s.io
+              resources:
+                - customresourcedefinitions
+              verbs:
+                - create
+                - delete
+                - get
+                - list
+                - patch
+                - update
+                - watch
+            - apiGroups:
+                - apps
+              resources:
+                - daemonsets
+                - deployments
+                - replicasets
+                - statefulsets
+              verbs:
+                - create
+                - delete
+                - deletecollection
+                - get
+                - list
+                - patch
+                - update
+                - watch
+            - apiGroups:
+                - apps
+              resources:
+                - daemonsets/finalizers
+                - deployments/finalizers
+                - replicasets/finalizers
+                - statefulsets/finalizers
+              verbs:
+                - update
+            - apiGroups:
+                - apps
+              resources:
+                - daemonsets/status
+                - deployments/status
+                - statefulsets/status
+              verbs:
+                - get
+            - apiGroups:
+                - autoscaling
+              resources:
+                - horizontalpodautoscalers
+              verbs:
+                - create
+                - delete
+                - patch
+                - update
+            - apiGroups:
+                - batch
+              resources:
+                - cronjobs
+              verbs:
+                - create
+                - delete
+                - get
+                - list
+                - patch
+                - update
+                - watch
+            - apiGroups:
+                - coordination.k8s.io
+              resources:
+                - leases
+              verbs:
+                - create
+                - delete
+                - get
+                - list
+                - patch
+                - update
+                - watch
+            - apiGroups:
+                - odigos.io
+              resources:
+                - '*'
+              verbs:
+                - '*'
+            - apiGroups:
+                - odigos.io
+              resources:
+                - collectorsgroups/finalizers
+                - sources/finalizers
+              verbs:
+                - update
+            - apiGroups:
+                - odigos.io
+              resources:
+                - collectorsgroups/status
+                - destinations/status
+                - instrumentationconfigs/status
+                - instrumentationinstances/status
+              verbs:
+                - get
+                - list
+                - patch
+                - update
+                - watch
+            - apiGroups:
+                - operator.odigos.io
+              resources:
+                - odigos
+              verbs:
+                - create
+                - delete
+                - get
+                - list
+                - patch
+                - update
+                - watch
+            - apiGroups:
+                - operator.odigos.io
+              resources:
+                - odigos/finalizers
+              verbs:
+                - update
+            - apiGroups:
+                - operator.odigos.io
+              resources:
+                - odigos/status
+              verbs:
+                - get
+                - patch
+                - update
+            - apiGroups:
+                - policy
+              resourceNames:
+                - privileged
+              resources:
+                - podsecuritypolicies
+              verbs:
+                - use
+            - apiGroups:
+                - rbac.authorization.k8s.io
+              resources:
+                - clusterrolebindings
+                - clusterroles
+                - rolebindings
+                - roles
+              verbs:
+                - create
+                - delete
+                - get
+                - list
+                - patch
+                - update
+                - watch
+            - apiGroups:
+                - security.openshift.io
+              resources:
+                - securitycontextconstraints
+              verbs:
+                - use
+            - apiGroups:
+                - authentication.k8s.io
+              resources:
+                - tokenreviews
+              verbs:
+                - create
+            - apiGroups:
+                - authorization.k8s.io
+              resources:
+                - subjectaccessreviews
+              verbs:
+                - create
+          serviceAccountName: odigos-operator-controller-manager
       deployments:
-      - label:
-          app.kubernetes.io/managed-by: kustomize
-          app.kubernetes.io/name: odigos-operator
-          control-plane: controller-manager
-        name: odigos-operator-controller-manager
-        spec:
-          replicas: 1
-          selector:
-            matchLabels:
-              control-plane: controller-manager
-          strategy: {}
-          template:
-            metadata:
-              annotations:
-                kubectl.kubernetes.io/default-container: manager
-              labels:
+        - label:
+            app.kubernetes.io/managed-by: kustomize
+            app.kubernetes.io/name: odigos-operator
+            control-plane: controller-manager
+          name: odigos-operator-controller-manager
+          spec:
+            replicas: 1
+            selector:
+              matchLabels:
                 control-plane: controller-manager
             strategy: {}
             template:
@@ -471,24 +465,24 @@ spec:
                         valueFrom:
                           configMapKeyRef:
                             key: ODIGOS_VERSION
-                            name: odigos-operator-odigos-version-f982d26dtt
+                            name: odigos-operator-odigos-version-5472996t4d
                       - name: RELATED_IMAGE_AUTOSCALER
-                        value: registry.connect.redhat.com/odigos/odigos-autoscaler-ubi9@sha256:876be3b3e4784de3a8b78331db51d7a4b594db45c14137dae759ea137ea608db
+                        value: registry.connect.redhat.com/odigos/odigos-autoscaler-ubi9@sha256:692193851b40f72ca79f7c82903136686d721c7fed77ef599037269ac6e55fdb
                       - name: RELATED_IMAGE_COLLECTOR
-                        value: registry.connect.redhat.com/odigos/odigos-collector-ubi9@sha256:4dfc4bcb9c11025f0d0486299805ccc6fb7475c89fc3de587eb5e3a14ad6c17c
+                        value: registry.connect.redhat.com/odigos/odigos-collector-ubi9@sha256:b67138d3ffd9e721602c5bf83f0c03ae1dcee230eca5e15335dcb9abced281ba
                       - name: RELATED_IMAGE_FRONTEND
-                        value: registry.connect.redhat.com/odigos/odigos-ui-ubi9@sha256:99478beea0da5d71ca9f704e20b0c5329569ad71853aaf5420c492c07fe3cb73
+                        value: registry.connect.redhat.com/odigos/odigos-ui-ubi9@sha256:b2a27cdfc94f1968a06ae18de1977127bb7d4e7d553e875d09a212693302f9c6
                       - name: RELATED_IMAGE_INSTRUMENTOR
-                        value: registry.connect.redhat.com/odigos/odigos-instrumentor-ubi9@sha256:a20d214e31644bc13d1fffc8468603d817a61f1def57d09736720d01a5d7285b
+                        value: registry.connect.redhat.com/odigos/odigos-instrumentor-ubi9@sha256:16712373c8e927b7208e43e9fe6e21180289975dbf3a81df60578e8550cf7150
                       - name: RELATED_IMAGE_ENTERPRISE_INSTRUMENTOR
-                        value: registry.connect.redhat.com/odigos/odigos-enterprise-instrumentor-ubi9@sha256:01e233148f512fa1822a8bf97aa6780a3738b06c7d57eff79f714de130712033
+                        value: registry.connect.redhat.com/odigos/odigos-enterprise-instrumentor-ubi9@sha256:647e526cdbe38023bb221a802b180f0b95cb25734a0b39fa11cbbe22a07482a3
                       - name: RELATED_IMAGE_ODIGLET
-                        value: registry.connect.redhat.com/odigos/odigos-odiglet-ubi9@sha256:2c214d405eb84c095f296f071911e66947f6aea32284cd8db63d66d48089aed8
+                        value: registry.connect.redhat.com/odigos/odigos-odiglet-ubi9@sha256:770193901b4e5abcec59833f56f1530b43d4ec9514f3b5a5cb0bbb4356e06c67
                       - name: RELATED_IMAGE_ENTERPRISE_ODIGLET
-                        value: registry.connect.redhat.com/odigos/odigos-enterprise-odiglet-ubi9@sha256:34ce58dddff8aa978b6ce075b0aa8421efe7ed6ff8c9c2b78607532950a0b5d6
+                        value: registry.connect.redhat.com/odigos/odigos-enterprise-odiglet-ubi9@sha256:aec9b66461375994dc9aa92e5b2cc7d4151cf0332150726840cec049a7cbe7d9
                       - name: RELATED_IMAGE_SCHEDULER
-                        value: registry.connect.redhat.com/odigos/odigos-scheduler-ubi9@sha256:fa02ba4ef7cdbc127bf04a2e200de56ff75d6b18c33a48b80dd036a28a59a8f8
-                    image: registry.connect.redhat.com/odigos/odigos-certified-operator-ubi9@sha256:1826316c1e0f23833745654fdca52a2737c9e454f93ce38de2f4981e4d81f5c2
+                        value: registry.connect.redhat.com/odigos/odigos-scheduler-ubi9@sha256:9e613c9b22d2fbfa3d21cc24f3b1e2dbc2e7287790e1f4286f1817c92565c865
+                    image: registry.connect.redhat.com/odigos/odigos-certified-operator-ubi9@sha256:c221eb2be22c2fcabcee728429bbca1255e0e31642c572e4dc40096d1d35e0d1
                     livenessProbe:
                       httpGet:
                         path: /healthz
@@ -515,104 +509,99 @@ spec:
                         drop:
                           - ALL
                 securityContext:
-                  allowPrivilegeEscalation: false
-                  capabilities:
-                    drop:
-                    - ALL
-              securityContext:
-                runAsNonRoot: true
-              serviceAccountName: odigos-operator-controller-manager
-              terminationGracePeriodSeconds: 10
+                  runAsNonRoot: true
+                serviceAccountName: odigos-operator-controller-manager
+                terminationGracePeriodSeconds: 10
       permissions:
-      - rules:
-        - apiGroups:
-          - ""
-          resources:
-          - configmaps
-          verbs:
-          - get
-          - list
-          - watch
-          - create
-          - update
-          - patch
-          - delete
-        - apiGroups:
-          - coordination.k8s.io
-          resources:
-          - leases
-          verbs:
-          - get
-          - list
-          - watch
-          - create
-          - update
-          - patch
-          - delete
-        - apiGroups:
-          - ""
-          resources:
-          - events
-          verbs:
-          - create
-          - patch
-        serviceAccountName: odigos-operator-controller-manager
+        - rules:
+            - apiGroups:
+                - ""
+              resources:
+                - configmaps
+              verbs:
+                - get
+                - list
+                - watch
+                - create
+                - update
+                - patch
+                - delete
+            - apiGroups:
+                - coordination.k8s.io
+              resources:
+                - leases
+              verbs:
+                - get
+                - list
+                - watch
+                - create
+                - update
+                - patch
+                - delete
+            - apiGroups:
+                - ""
+              resources:
+                - events
+              verbs:
+                - create
+                - patch
+          serviceAccountName: odigos-operator-controller-manager
     strategy: deployment
   installModes:
-  - supported: true
-    type: OwnNamespace
-  - supported: false
-    type: SingleNamespace
-  - supported: false
-    type: MultiNamespace
-  - supported: false
-    type: AllNamespaces
+    - supported: true
+      type: OwnNamespace
+    - supported: false
+      type: SingleNamespace
+    - supported: false
+      type: MultiNamespace
+    - supported: false
+      type: AllNamespaces
   keywords:
-  - OpenTelemetry
-  - eBPF
-  - tracing
-  - observability
-  - distributed tracing
-  - otel
-  - monitoring
+    - OpenTelemetry
+    - eBPF
+    - tracing
+    - observability
+    - distributed tracing
+    - otel
+    - monitoring
   links:
-  - name: Odigos
-    url: https://odigos.io
-  - name: Odigos Documentation
-    url: https://docs.odigos.io
-  - name: Odigos on Github
-    url: https://github.com/odigos-io/odigos
+    - name: Odigos
+      url: https://odigos.io
+    - name: Odigos Documentation
+      url: https://docs.odigos.io
+    - name: Odigos on Github
+      url: https://github.com/odigos-io/odigos
   maintainers:
-  - email: mike@odigos.io
-    name: Mike Dame
+    - email: mike@odigos.io
+      name: Mike Dame
   maturity: alpha
   minKubeVersion: 1.20.15
   provider:
     name: Odigos
     url: https://odigos.io
   relatedImages:
-    - image: registry.connect.redhat.com/odigos/odigos-autoscaler-ubi9@sha256:876be3b3e4784de3a8b78331db51d7a4b594db45c14137dae759ea137ea608db
+    - image: registry.connect.redhat.com/odigos/odigos-certified-operator-ubi9@sha256:c221eb2be22c2fcabcee728429bbca1255e0e31642c572e4dc40096d1d35e0d1
+      name: odigos-certified-operator-ubi9-c221eb2be22c2fcabcee728429bbca1255e0e31642c572e4dc40096d1d35e0d1-annotation
+    - image: registry.connect.redhat.com/odigos/odigos-ui-ubi9@sha256:b2a27cdfc94f1968a06ae18de1977127bb7d4e7d553e875d09a212693302f9c6
+      name: frontend
+    - image: registry.connect.redhat.com/odigos/odigos-odiglet-ubi9@sha256:770193901b4e5abcec59833f56f1530b43d4ec9514f3b5a5cb0bbb4356e06c67
+      name: odiglet
+    - image: registry.connect.redhat.com/odigos/odigos-enterprise-odiglet-ubi9@sha256:aec9b66461375994dc9aa92e5b2cc7d4151cf0332150726840cec049a7cbe7d9
+      name: enterprise-odiglet
+    - image: registry.connect.redhat.com/odigos/odigos-enterprise-instrumentor-ubi9@sha256:647e526cdbe38023bb221a802b180f0b95cb25734a0b39fa11cbbe22a07482a3
+      name: enterprise_instrumentor
+    - image: registry.connect.redhat.com/odigos/odigos-enterprise-odiglet-ubi9@sha256:aec9b66461375994dc9aa92e5b2cc7d4151cf0332150726840cec049a7cbe7d9
+      name: enterprise_odiglet
+    - image: registry.connect.redhat.com/odigos/odigos-autoscaler-ubi9@sha256:692193851b40f72ca79f7c82903136686d721c7fed77ef599037269ac6e55fdb
       name: autoscaler
-    - image: registry.connect.redhat.com/odigos/odigos-collector-ubi9@sha256:4dfc4bcb9c11025f0d0486299805ccc6fb7475c89fc3de587eb5e3a14ad6c17c
+    - image: registry.connect.redhat.com/odigos/odigos-collector-ubi9@sha256:b67138d3ffd9e721602c5bf83f0c03ae1dcee230eca5e15335dcb9abced281ba
       name: collector
-    - image: registry.connect.redhat.com/odigos/odigos-instrumentor-ubi9@sha256:a20d214e31644bc13d1fffc8468603d817a61f1def57d09736720d01a5d7285b
+    - image: registry.connect.redhat.com/odigos/odigos-instrumentor-ubi9@sha256:16712373c8e927b7208e43e9fe6e21180289975dbf3a81df60578e8550cf7150
       name: instrumentor
-    - image: registry.connect.redhat.com/odigos/odigos-enterprise-instrumentor-ubi9@sha256:01e233148f512fa1822a8bf97aa6780a3738b06c7d57eff79f714de130712033
+    - image: registry.connect.redhat.com/odigos/odigos-enterprise-instrumentor-ubi9@sha256:647e526cdbe38023bb221a802b180f0b95cb25734a0b39fa11cbbe22a07482a3
       name: enterprise-instrumentor
-    - image: registry.connect.redhat.com/odigos/odigos-enterprise-odiglet-ubi9@sha256:34ce58dddff8aa978b6ce075b0aa8421efe7ed6ff8c9c2b78607532950a0b5d6
-      name: enterprise-odiglet
-    - image: registry.connect.redhat.com/odigos/odigos-scheduler-ubi9@sha256:fa02ba4ef7cdbc127bf04a2e200de56ff75d6b18c33a48b80dd036a28a59a8f8
+    - image: registry.connect.redhat.com/odigos/odigos-scheduler-ubi9@sha256:9e613c9b22d2fbfa3d21cc24f3b1e2dbc2e7287790e1f4286f1817c92565c865
       name: scheduler
-    - image: registry.connect.redhat.com/odigos/odigos-certified-operator-ubi9@sha256:1826316c1e0f23833745654fdca52a2737c9e454f93ce38de2f4981e4d81f5c2
+    - image: registry.connect.redhat.com/odigos/odigos-certified-operator-ubi9@sha256:c221eb2be22c2fcabcee728429bbca1255e0e31642c572e4dc40096d1d35e0d1
       name: manager
-    - image: registry.connect.redhat.com/odigos/odigos-enterprise-odiglet-ubi9@sha256:34ce58dddff8aa978b6ce075b0aa8421efe7ed6ff8c9c2b78607532950a0b5d6
-      name: enterprise_odiglet
-    - image: registry.connect.redhat.com/odigos/odigos-ui-ubi9@sha256:99478beea0da5d71ca9f704e20b0c5329569ad71853aaf5420c492c07fe3cb73
-      name: frontend
-    - image: registry.connect.redhat.com/odigos/odigos-odiglet-ubi9@sha256:2c214d405eb84c095f296f071911e66947f6aea32284cd8db63d66d48089aed8
-      name: odiglet
-    - image: registry.connect.redhat.com/odigos/odigos-enterprise-instrumentor-ubi9@sha256:01e233148f512fa1822a8bf97aa6780a3738b06c7d57eff79f714de130712033
-      name: enterprise_instrumentor
-    - image: registry.connect.redhat.com/odigos/odigos-certified-operator-ubi9@sha256:1826316c1e0f23833745654fdca52a2737c9e454f93ce38de2f4981e4d81f5c2
-      name: odigos-certified-operator-ubi9-1826316c1e0f23833745654fdca52a2737c9e454f93ce38de2f4981e4d81f5c2-annotation
-  version: 1.0.206
+  version: 1.0.212
---FILE---
@@ -5,32 +5,32 @@ kind: Kustomization
 images:
 - name: autoscaler
   newName: registry.connect.redhat.com/odigos/odigos-autoscaler-ubi9
-  newTag: v1.0.206
+  newTag: v1.0.212
 - name: collector
   newName: registry.connect.redhat.com/odigos/odigos-collector-ubi9
-  newTag: v1.0.206
+  newTag: v1.0.212
 - name: controller
   newName: registry.connect.redhat.com/odigos/odigos-certified-operator-ubi9
-  newTag: v1.0.206
+  newTag: v1.0.212
 - name: enterprise-instrumentor
   newName: registry.connect.redhat.com/odigos/odigos-enterprise-instrumentor-ubi9
-  newTag: v1.0.206
+  newTag: v1.0.212
 - name: enterprise-odiglet
   newName: registry.connect.redhat.com/odigos/odigos-enterprise-odiglet-ubi9
-  newTag: v1.0.206
+  newTag: v1.0.212
 - name: frontend
   newName: registry.connect.redhat.com/odigos/odigos-ui-ubi9
-  newTag: v1.0.206
+  newTag: v1.0.212
 - name: instrumentor
   newName: registry.connect.redhat.com/odigos/odigos-instrumentor-ubi9
-  newTag: v1.0.206
+  newTag: v1.0.212
 - name: odiglet
   newName: registry.connect.redhat.com/odigos/odigos-odiglet-ubi9
-  newTag: v1.0.206
+  newTag: v1.0.212
 - name: scheduler
   newName: registry.connect.redhat.com/odigos/odigos-scheduler-ubi9
-  newTag: v1.0.206
+  newTag: v1.0.212
 configMapGenerator:
 - literals:
-  - ODIGOS_VERSION=1.0.206
+  - ODIGOS_VERSION=1.0.212
   name: odigos-version
---FILE---
@@ -78,21 +78,21 @@ spec:
               name: odigos-version
               key: ODIGOS_VERSION
         - name: RELATED_IMAGE_AUTOSCALER
-          value: registry.connect.redhat.com/odigos/odigos-autoscaler-ubi9:v1.0.206
+          value: registry.connect.redhat.com/odigos/odigos-autoscaler-ubi9:v1.0.212
         - name: RELATED_IMAGE_COLLECTOR
-          value: registry.connect.redhat.com/odigos/odigos-collector-ubi9:v1.0.206
+          value: registry.connect.redhat.com/odigos/odigos-collector-ubi9:v1.0.212
         - name: RELATED_IMAGE_FRONTEND
-          value: registry.connect.redhat.com/odigos/odigos-ui-ubi9:v1.0.206
+          value: registry.connect.redhat.com/odigos/odigos-ui-ubi9:v1.0.212
         - name: RELATED_IMAGE_INSTRUMENTOR
-          value: registry.connect.redhat.com/odigos/odigos-instrumentor-ubi9:v1.0.206
+          value: registry.connect.redhat.com/odigos/odigos-instrumentor-ubi9:v1.0.212
         - name: RELATED_IMAGE_ENTERPRISE_INSTRUMENTOR
-          value: registry.connect.redhat.com/odigos/odigos-enterprise-instrumentor-ubi9:v1.0.206
+          value: registry.connect.redhat.com/odigos/odigos-enterprise-instrumentor-ubi9:v1.0.212
         - name: RELATED_IMAGE_ODIGLET
-          value: registry.connect.redhat.com/odigos/odigos-odiglet-ubi9:v1.0.206
+          value: registry.connect.redhat.com/odigos/odigos-odiglet-ubi9:v1.0.212
         - name: RELATED_IMAGE_ENTERPRISE_ODIGLET
-          value: registry.connect.redhat.com/odigos/odigos-enterprise-odiglet-ubi9:v1.0.206
+          value: registry.connect.redhat.com/odigos/odigos-enterprise-odiglet-ubi9:v1.0.212
         - name: RELATED_IMAGE_SCHEDULER
-          value: registry.connect.redhat.com/odigos/odigos-scheduler-ubi9:v1.0.206
+          value: registry.connect.redhat.com/odigos/odigos-scheduler-ubi9:v1.0.212
         securityContext:
           allowPrivilegeEscalation: false
           capabilities:
---FILE---
@@ -3,10 +3,10 @@ kind: ClusterServiceVersion
 metadata:
   annotations:
     alm-examples: '[{"apiVersion":"operator.odigos.io/v1alpha1", "kind":"Odigos",
-      "metadata":{"name":"odigos","namespace":"odigos-operator-system"}, "spec":{"version":"v1.0.206"}}]'
+      "metadata":{"name":"odigos","namespace":"odigos-operator-system"}, "spec":{"version":"v1.0.212"}}]'
     capabilities: Basic Install
     categories: Logging & Tracing
-    containerImage: registry.connect.redhat.com/odigos/odigos-certified-operator-ubi9:v1.0.206
+    containerImage: registry.connect.redhat.com/odigos/odigos-certified-operator-ubi9:v1.0.212
     description: Odigos enables automatic distributed tracing with OpenTelemetry and
       eBPF.
     features.operators.openshift.io/disconnected: "false"
@@ -19,7 +19,7 @@ metadata:
     operators.openshift.io/valid-subscription: Odigos Enterprise subscription (for
       enterprise features)
     support: Odigos
-  name: odigos-operator.v1.0.206
+  name: odigos-operator.v1.0.212
   namespace: odigos-operator-system
 spec:
   apiservicedefinitions: {}
@@ -152,4 +152,4 @@ spec:
   provider:
     name: Odigos
     url: https://odigos.io
-  version: 1.0.206
+  version: 1.0.212
---FILE---
@@ -189,6 +189,8 @@ rules:
   resources:
   - cronjobs
   verbs:
+  - create
+  - delete
   - get
   - list
   - patch
---FILE---
@@ -61,6 +61,7 @@ require (
 	github.com/prometheus/client_model v0.6.2 // indirect
 	github.com/prometheus/common v0.64.0 // indirect
 	github.com/prometheus/procfs v0.16.1 // indirect
+	github.com/robfig/cron/v3 v3.0.1 // indirect
 	github.com/spf13/cobra v1.9.1 // indirect
 	github.com/spf13/pflag v1.0.6 // indirect
 	github.com/stoewer/go-strcase v1.3.0 // indirect
---FILE---
@@ -116,6 +116,8 @@ github.com/prometheus/common v0.64.0 h1:pdZeA+g617P7oGv1CzdTzyeShxAGrTBsolKNOLQP
 github.com/prometheus/common v0.64.0/go.mod h1:0gZns+BLRQ3V6NdaerOhMbwwRbNh9hkGINtQAsP5GS8=
 github.com/prometheus/procfs v0.16.1 h1:hZ15bTNuirocR6u0JZ6BAHHmwS1p8B4P6MRqxtzMyRg=
 github.com/prometheus/procfs v0.16.1/go.mod h1:teAbpZRB1iIAJYREa1LsoWUXykVXA1KlTmWl8x/U+Is=
+github.com/robfig/cron/v3 v3.0.1 h1:WdRxkvbJztn8LMz/QEvLN5sBU+xKpSqwwUO1Pjr4qDs=
+github.com/robfig/cron/v3 v3.0.1/go.mod h1:eQICP3HwyT7UooqI/z+Ov+PtYAWygg1TEWWzGIFLtro=
 github.com/rogpeppe/go-internal v1.13.1 h1:KvO1DLK/DRN07sQ1LQKScxyZJuNnedQ5/wKSR38lUII=
 github.com/rogpeppe/go-internal v1.13.1/go.mod h1:uMEvuHeurkdAXX61udpOXGD/AzZDWNMNyH2VO9fmH0o=
 github.com/russross/blackfriday/v2 v2.1.0/go.mod h1:+Rmxgy9KzJVeS9/2gXHxylqXiyQDYRxCVz55jmeOWTM=
---FILE---
@@ -113,7 +113,7 @@ var relatedImageEnvVars = map[string]string{
 // +kubebuilder:rbac:groups=apps,resources=deployments;replicasets;daemonsets;statefulsets,verbs=get;list;watch;create;update;patch;delete;deletecollection
 // +kubebuilder:rbac:groups=apps,resources=deployments/finalizers;replicasets/finalizers;daemonsets/finalizers;statefulsets/finalizers,verbs=update
 // +kubebuilder:rbac:groups=apps,resources=deployments/status;daemonsets/status;statefulsets/status,verbs=get
-// +kubebuilder:rbac:groups=batch,resources=cronjobs,verbs=get;list;update;patch;watch
+// +kubebuilder:rbac:groups=batch,resources=cronjobs,verbs=get;list;create;update;patch;watch;delete
 // +kubebuilder:rbac:groups=rbac.authorization.k8s.io,resources=clusterroles;clusterrolebindings;roles;rolebindings,verbs=get;list;watch;create;update;patch;delete
 // +kubebuilder:rbac:groups=security.openshift.io,resources=securitycontextconstraints,verbs=use
 // +kubebuilder:rbac:groups=coordination.k8s.io,resources=leases,verbs=get;list;watch;create;update;patch;delete
---FILE---
@@ -11,7 +11,7 @@ import (
 	"sigs.k8s.io/controller-runtime/pkg/client"
 )
 
-func newClusterCollectorGroup(namespace string, resourcesSettings *odigosv1.CollectorsGroupResourcesSettings, serviceGraphDisabled *bool) *odigosv1.CollectorsGroup {
+func newClusterCollectorGroup(namespace string, resourcesSettings *odigosv1.CollectorsGroupResourcesSettings, serviceGraphDisabled *bool, clusterMetricsEnabled *bool) *odigosv1.CollectorsGroup {
 	return &odigosv1.CollectorsGroup{
 		TypeMeta: metav1.TypeMeta{
 			Kind:       "CollectorsGroup",
@@ -26,6 +26,7 @@ func newClusterCollectorGroup(namespace string, resourcesSettings *odigosv1.Coll
 			CollectorOwnMetricsPort: k8sconsts.OdigosClusterCollectorOwnTelemetryPortDefault,
 			ResourcesSettings:       *resourcesSettings,
 			ServiceGraphDisabled:    serviceGraphDisabled,
+			ClusterMetricsEnabled:   clusterMetricsEnabled,
 		},
 	}
 }
@@ -47,12 +48,19 @@ func sync(ctx context.Context, c client.Client) error {
 		serviceGraphDisabled = &result
 	}
 
+	// default cluster metrics is disabled (clusterMetricsEnabled to false)
+	clusterMetricsEnabled := odigosConfiguration.CollectorGateway.ClusterMetricsEnabled
+	if clusterMetricsEnabled == nil {
+		result := false
+		clusterMetricsEnabled = &result
+	}
+
 	// cluster collector is always set and never deleted at the moment.
 	// this is to accelerate spinup time and avoid errors while things are gradually being reconciled
 	// and started.
 	// in the future we might want to support a deployment of instrumentations only and allow user
 	// to setup their own collectors, then we would avoid adding the cluster collector by default.
-	err = utils.ApplyCollectorGroup(ctx, c, newClusterCollectorGroup(namespace, resourceSettings, serviceGraphDisabled))
+	err = utils.ApplyCollectorGroup(ctx, c, newClusterCollectorGroup(namespace, resourceSettings, serviceGraphDisabled, clusterMetricsEnabled))
 	if err != nil {
 		return err
 	}
---FILE---
@@ -13,14 +13,19 @@ import (
 	"github.com/odigos-io/odigos/profiles"
 	"github.com/odigos-io/odigos/profiles/manifests"
 	"github.com/odigos-io/odigos/profiles/sizing"
+
+	batchv1 "k8s.io/api/batch/v1"
+	batchv1beta1 "k8s.io/api/batch/v1beta1"
 	corev1 "k8s.io/api/core/v1"
+	apierrors "k8s.io/apimachinery/pkg/api/errors"
 	metav1 "k8s.io/apimachinery/pkg/apis/meta/v1"
 	"k8s.io/apimachinery/pkg/apis/meta/v1/unstructured"
 	"k8s.io/apimachinery/pkg/labels"
 	"k8s.io/apimachinery/pkg/runtime"
 	"k8s.io/apimachinery/pkg/runtime/schema"
 	"k8s.io/apimachinery/pkg/selection"
 	"k8s.io/apimachinery/pkg/types"
+	"k8s.io/client-go/discovery"
 	"k8s.io/client-go/dynamic"
 	ctrl "sigs.k8s.io/controller-runtime"
 	"sigs.k8s.io/controller-runtime/pkg/client"
@@ -95,6 +100,12 @@ func (r *odigosConfigurationController) Reconcile(ctx context.Context, _ ctrl.Re
 	resolveMountMethod(&odigosConfiguration)
 	resolveEnvInjectionMethod(&odigosConfiguration)
 
+	// Handle the Go offsets CronJob
+	err = r.handleGoOffsetsCronJob(ctx, &odigosConfiguration, env.GetCurrentNamespace())
+	if err != nil {
+		return ctrl.Result{}, err
+	}
+
 	err = r.persistEffectiveConfig(ctx, &odigosConfiguration, odigosConfigMap)
 	if err != nil {
 		return ctrl.Result{}, err
@@ -168,6 +179,120 @@ func (r *odigosConfigurationController) persistEffectiveConfig(ctx context.Conte
 	return nil
 }
 
+func (r *odigosConfigurationController) handleGoOffsetsCronJob(ctx context.Context, config *common.OdigosConfiguration, ns string) error {
+	// Get the Kubernetes server version to determine the API version to use for the CronJob
+	cfg := ctrl.GetConfigOrDie()
+	discoveryClient, err := discovery.NewDiscoveryClientForConfig(cfg)
+	if err != nil {
+		return fmt.Errorf("failed to get Kubernetes server version: %v", err)
+	}
+	verInfo, err := discoveryClient.ServerVersion()
+	if err != nil {
+		return fmt.Errorf("failed to get Kubernetes server version: %v", err)
+	}
+	apiVersion := "batch/v1beta1"
+	if verInfo.Minor >= "21" {
+		apiVersion = "batch/v1"
+	}
+
+	if config.GoAutoOffsetsCron == "" {
+		return deleteCronJob(ctx, r.Client, ns, apiVersion)
+	}
+
+	typeMeta := metav1.TypeMeta{
+		Kind:       "CronJob",
+		APIVersion: apiVersion,
+	}
+	objectMeta := metav1.ObjectMeta{
+		Name:      k8sconsts.OffsetCronJobName,
+		Namespace: ns,
+		Labels: map[string]string{
+			k8sconsts.OdigosSystemLabelKey: k8sconsts.OdigosSystemLabelValue,
+		},
+	}
+	template := corev1.PodTemplateSpec{
+		Spec: corev1.PodSpec{
+			ServiceAccountName: k8sconsts.SchedulerServiceAccountName,
+			Containers: []corev1.Container{
+				{
+					Name:  k8sconsts.CliImageName,
+					Image: fmt.Sprintf("%s/%s:%s", config.ImagePrefix, k8sconsts.CliImageName, r.OdigosVersion),
+					Args:  []string{"pro", "update-offsets"},
+				},
+			},
+			RestartPolicy: corev1.RestartPolicyNever,
+		},
+	}
+
+	if apiVersion == "batch/v1beta1" {
+		cronJob := &batchv1beta1.CronJob{
+			TypeMeta:   typeMeta,
+			ObjectMeta: objectMeta,
+			Spec: batchv1beta1.CronJobSpec{
+				Schedule: config.GoAutoOffsetsCron,
+				JobTemplate: batchv1beta1.JobTemplateSpec{
+					Spec: batchv1.JobSpec{
+						Template: template,
+					},
+				},
+			},
+		}
+		return applyCronJob(ctx, r.Client, ns, cronJob, config)
+	}
+	cronJob := &batchv1.CronJob{
+		TypeMeta:   typeMeta,
+		ObjectMeta: objectMeta,
+		Spec: batchv1.CronJobSpec{
+			Schedule: config.GoAutoOffsetsCron,
+			JobTemplate: batchv1.JobTemplateSpec{
+				Spec: batchv1.JobSpec{
+					Template: template,
+				},
+			},
+		},
+	}
+	return applyCronJob(ctx, r.Client, ns, cronJob, config)
+}
+
+func deleteCronJob(ctx context.Context, kubeClient client.Client, ns string, apiVersion string) error {
+	var cronJob client.Object
+	if apiVersion == "batch/v1" {
+		cronJob = &batchv1.CronJob{}
+	} else {
+		cronJob = &batchv1beta1.CronJob{}
+	}
+	err := kubeClient.Get(ctx, types.NamespacedName{Namespace: ns, Name: k8sconsts.OffsetCronJobName}, cronJob)
+	if err != nil {
+		if apierrors.IsNotFound(err) {
+			return nil
+		}
+		return err
+	}
+	err = kubeClient.Delete(ctx, cronJob)
+	if err != nil {
+		if !apierrors.IsNotFound(err) {
+			return fmt.Errorf("failed to delete go offsets CronJob: %v", err)
+		}
+		return nil
+	}
+	return nil
+}
+
+func applyCronJob(ctx context.Context, kubeClient client.Client, ns string, cronJob client.Object, config *common.OdigosConfiguration) error {
+	// Apply the CronJob
+	objApplyBytes, err := yaml.Marshal(cronJob)
+	if err != nil {
+		return err
+	}
+
+	err = kubeClient.Patch(ctx, cronJob, client.RawPatch(types.ApplyYAMLPatchType, objApplyBytes), client.ForceOwnership, client.FieldOwner("scheduler-odigosconfig"))
+	if err != nil {
+		return fmt.Errorf("failed to apply go offsets CronJob: %v", err)
+	}
+
+	return nil
+}
+
 func (r *odigosConfigurationController) applyProfileManifests(ctx context.Context, effectiveProfiles []common.ProfileName) error {
 
 	profileDeploymentHash := calculateProfilesDeploymentHash(effectiveProfiles, r.OdigosVersion)
---FILE---
@@ -74,7 +74,7 @@ require (
 	gomodules.xyz/jsonpatch/v2 v2.4.0 // indirect
 	google.golang.org/genproto/googleapis/api v0.0.0-20250218202821-56aae31c358a // indirect
 	google.golang.org/genproto/googleapis/rpc v0.0.0-20250218202821-56aae31c358a // indirect
-	google.golang.org/grpc v1.72.0 // indirect
+	google.golang.org/grpc v1.72.1 // indirect
 	google.golang.org/protobuf v1.36.6 // indirect
 	gopkg.in/evanphx/json-patch.v4 v4.12.0 // indirect
 	gopkg.in/inf.v0 v0.9.1 // indirect
---FILE---
@@ -228,8 +228,8 @@ google.golang.org/genproto/googleapis/api v0.0.0-20250218202821-56aae31c358a h1:
 google.golang.org/genproto/googleapis/api v0.0.0-20250218202821-56aae31c358a/go.mod h1:3kWAYMk1I75K4vykHtKt2ycnOgpA6974V7bREqbsenU=
 google.golang.org/genproto/googleapis/rpc v0.0.0-20250218202821-56aae31c358a h1:51aaUVRocpvUOSQKM6Q7VuoaktNIaMCLuhZB6DKksq4=
 google.golang.org/genproto/googleapis/rpc v0.0.0-20250218202821-56aae31c358a/go.mod h1:uRxBH1mhmO8PGhU89cMcHaXKZqO+OfakD8QQO0oYwlQ=
-google.golang.org/grpc v1.72.0 h1:S7UkcVa60b5AAQTaO6ZKamFp1zMZSU0fGDK2WZLbBnM=
-google.golang.org/grpc v1.72.0/go.mod h1:wH5Aktxcg25y1I3w7H69nHfXdOG3UiadoBtjh3izSDM=
+google.golang.org/grpc v1.72.1 h1:HR03wO6eyZ7lknl75XlxABNVLLFc2PAb6mHlYh756mA=
+google.golang.org/grpc v1.72.1/go.mod h1:wH5Aktxcg25y1I3w7H69nHfXdOG3UiadoBtjh3izSDM=
 google.golang.org/protobuf v0.0.0-20200109180630-ec00e32a8dfd/go.mod h1:DFci5gLYBciE7Vtevhsrf46CRTquxDuWsQurQQe4oz8=
 google.golang.org/protobuf v0.0.0-20200221191635-4d8936d0db64/go.mod h1:kwYJMbMJ01Woi6D6+Kah6886xMZcty6N08ah7+eCXa0=
 google.golang.org/protobuf v0.0.0-20200228230310-ab0ca4ff8a60/go.mod h1:cfTl7dwQJ+fmap5saPgwCLgHXTUD7jkjRqWcaiX5VyM=
---FILE---
@@ -37,6 +37,7 @@ require (
 	github.com/odigos-io/odigos/k8sutils v0.0.0 // indirect
 	github.com/odigos-io/odigos/profiles v0.0.0 // indirect
 	github.com/pkg/errors v0.9.1 // indirect
+	github.com/robfig/cron/v3 v3.0.1 // indirect
 	github.com/russross/blackfriday/v2 v2.1.0 // indirect
 	github.com/spf13/pflag v1.0.6 // indirect
 	github.com/x448/float16 v0.8.4 // indirect
---FILE---
@@ -74,6 +74,8 @@ github.com/pkg/errors v0.9.1/go.mod h1:bwawxfHBFNV+L2hUp1rHADufV3IMtnDRdf1r5NINE
 github.com/pmezard/go-difflib v1.0.0/go.mod h1:iKH77koFhYxTK1pcRnkKkqfTogsbg7gZNVY4sRDYZ/4=
 github.com/pmezard/go-difflib v1.0.1-0.20181226105442-5d4384ee4fb2 h1:Jamvg5psRIccs7FGNTlIRMkT8wgtp5eCXdBlqhYGL6U=
 github.com/pmezard/go-difflib v1.0.1-0.20181226105442-5d4384ee4fb2/go.mod h1:iKH77koFhYxTK1pcRnkKkqfTogsbg7gZNVY4sRDYZ/4=
+github.com/robfig/cron/v3 v3.0.1 h1:WdRxkvbJztn8LMz/QEvLN5sBU+xKpSqwwUO1Pjr4qDs=
+github.com/robfig/cron/v3 v3.0.1/go.mod h1:eQICP3HwyT7UooqI/z+Ov+PtYAWygg1TEWWzGIFLtro=
 github.com/rogpeppe/go-internal v1.13.1 h1:KvO1DLK/DRN07sQ1LQKScxyZJuNnedQ5/wKSR38lUII=
 github.com/rogpeppe/go-internal v1.13.1/go.mod h1:uMEvuHeurkdAXX61udpOXGD/AzZDWNMNyH2VO9fmH0o=
 github.com/russross/blackfriday/v2 v2.1.0 h1:JIOH55/0cWyOuilr9/qlrm0BSXldqnqwMsf35Ld67mk=
---FILE---
@@ -75,7 +75,7 @@ if ! nc -z localhost $LOCAL_PORT 2>/dev/null; then
     exit 1
 fi
 
-grahphqlPayload='{
+grahphqlOverviewPayload='{
   "operationName": "GetOverviewMetrics",
   "variables": {},
   "query": "query GetOverviewMetrics { getOverviewMetrics { sources { namespace kind name totalDataSent throughput } destinations { id totalDataSent throughput } } }"
@@ -84,7 +84,7 @@ grahphqlPayload='{
 # Send the GraphQL request and store the response
 response=$(curl -s -X POST http://localhost:$LOCAL_PORT/graphql \
     -H "Content-Type: application/json" \
-    -d "$grahphqlPayload")
+    -d "$grahphqlOverviewPayload")
 
 if [[ -z "$response" ]]; then
     echo "❌ Error: Empty response from server."
@@ -117,5 +117,64 @@ if [[ "$valid_destinations_count" -lt "1" ]]; then
     exit 1
 fi
 
-echo "✅ All checks passed: Sources ($valid_sources_count) and Destinations ($valid_destinations_count) meet the expected criteria."
+grahphqlServiceGraphPayload='{
+  "operationName": "GetServiceMap",
+  "variables": {},
+  "query": "query GetServiceMap { getServiceMap { services { serviceName services { serviceName requests dateTime } } } }"
+}'
+
+# Send the GraphQL request and store the response
+response=$(curl -s -X POST http://localhost:$LOCAL_PORT/graphql \
+    -H "Content-Type: application/json" \
+    -d "$grahphqlServiceGraphPayload")
+
+echo "🔍 Service Graph Response: $response"
+
+if [[ -z "$response" ]]; then
+    echo "❌ Error: Empty response from server."
+    exit 1
+fi
+
+# Check for GraphQL errors
+error_message=$(echo "$response" | jq -r '.errors[0].message // empty')
+if [[ -n "$error_message" ]]; then
+    echo "❌ GraphQL Error: $error_message"
+    exit 1
+fi
+
+# Validate presence of getServiceMap.services
+services_node=$(echo "$response" | jq '.data.getServiceMap.services')
+if [[ "$services_node" == "null" || -z "$services_node" ]]; then
+    echo "❌ Error: Missing 'getServiceMap.services' in the response."
+    exit 1
+fi
+
+
+# Assert total number of top-level services [user, frontend, coupon]
+service_count=$(echo "$services_node" | jq 'length')
+if [[ "$service_count" -ne 3 ]]; then
+    echo "❌ Error: Expected 3 top-level services, found $service_count."
+    exit 1
+fi
+
+# Try to get the downstream count for 'frontend'
+frontend_count=$(echo "$services_node" | jq '[.[] | select(.serviceName == "frontend") | .services | length] | first')
+
+# If not found, fallback to 'frontend-reported', e.g for the source e2e test
+if [[ -z "$frontend_count" || "$frontend_count" == "null" ]]; then
+    frontend_count=$(echo "$services_node" | jq '[.[] | select(.serviceName == "frontend-reported") | .services | length] | first')
+fi
+
+if [[ -z "$frontend_count" || "$frontend_count" == "null" ]]; then
+    echo "❌ Error: Neither 'frontend' nor 'frontend-reported' services found in Service Graph."
+    exit 1
+fi
+
+if [[ "$frontend_count" -ne 5 ]]; then
+    echo "❌ Error: Expected 'frontend' or 'frontend-reported' to have 5 downstream services, found $frontend_count."
+    exit 1
+fi
+
+
+echo "✅ All checks passed: Sources ($valid_sources_count), Destinations ($valid_destinations_count), and Service Graph structure (frontend with $frontend_count downstream services) meet the expected criteria."
 exit 0
---FILE---
@@ -78,15 +78,15 @@ jobs:
           - "1.23"
           - "1.32"
         test-scenario:
-          - 'ui'
-          - 'helm-chart'
-          - 'cli-upgrade'
-          - 'helm-upgrade'
-          - 'workload-lifecycle'
-          - 'source'
-          - 'webhooks'
-          - 'env-injection'
-          - 'data-streams'
+          - "ui"
+          - "helm-chart"
+          - "cli-upgrade"
+          - "helm-upgrade"
+          - "workload-lifecycle"
+          - "source"
+          - "webhooks"
+          - "env-injection"
+          - "data-streams"
         include:
           - kube-version: "1.20.15"
             kind-image: "kindest/node:v1.20.15@sha256:a32bf55309294120616886b5338f95dd98a2f7231519c7dedcec32ba29699394"
@@ -139,9 +139,11 @@ jobs:
       - name: Run E2E Tests
         run: |
           MINOR_VERSION=$(echo ${{ matrix.kube-version }} | sed -E 's/^1\.([0-9]+).*$/\1/')
+          IS_HELM=${{ matrix.test-scenario == 'helm-chart' || matrix.test-scenario == 'helm-upgrade' }}
 
           chainsaw test tests/e2e/${{ matrix.test-scenario }} --values - <<EOF
           k8sMinorVersion: ${MINOR_VERSION}
+          isHelm: ${IS_HELM}
           EOF
 
       - name: Run diagnose command
---FILE---
@@ -236,14 +236,14 @@ apiVersion: apiextensions.k8s.io/v1
 kind: CustomResourceDefinition
 metadata:
   labels:
-    odigos.io/config: "2"
+    (($values.isHelm == false && odigos.io/config == "2") || ($values.isHelm == true && odigos.io/config == null)): true
     odigos.io/system-object: "true"
   name: destinations.odigos.io
 ---
 apiVersion: apiextensions.k8s.io/v1
 kind: CustomResourceDefinition
 metadata:
   labels:
-    odigos.io/config: "2"
+    (($values.isHelm == false && odigos.io/config == "2") || ($values.isHelm == true && odigos.io/config == null)): true
     odigos.io/system-object: "true"
   name: processors.odigos.io
---FILE---
@@ -139,11 +139,10 @@ jobs:
       - name: Run E2E Tests
         run: |
           MINOR_VERSION=$(echo ${{ matrix.kube-version }} | sed -E 's/^1\.([0-9]+).*$/\1/')
-          IS_HELM=${{ matrix.test-scenario == 'helm-chart' || matrix.test-scenario == 'helm-upgrade' }}
 
           chainsaw test tests/e2e/${{ matrix.test-scenario }} --values - <<EOF
           k8sMinorVersion: ${MINOR_VERSION}
-          isHelm: ${IS_HELM}
+          isHelm: ${{ matrix.test-scenario == 'helm-chart' || matrix.test-scenario == 'helm-upgrade' }}
           EOF
 
       - name: Run diagnose command
---FILE---
@@ -140,9 +140,15 @@ jobs:
         run: |
           MINOR_VERSION=$(echo ${{ matrix.kube-version }} | sed -E 's/^1\.([0-9]+).*$/\1/')
 
+          if [[ "${{ matrix.test-scenario }}" == "helm-chart" || "${{ matrix.test-scenario }}" == "helm-upgrade" ]]; then
+            IS_HELM="true"
+          else
+            IS_HELM="false"
+          fi
+
           chainsaw test tests/e2e/${{ matrix.test-scenario }} --values - <<EOF
           k8sMinorVersion: ${MINOR_VERSION}
-          isHelm: ${{ matrix.test-scenario == 'helm-chart' || matrix.test-scenario == 'helm-upgrade' }}
+          isHelm: ${IS_HELM}
           EOF
 
       - name: Run diagnose command
---FILE---
@@ -236,14 +236,14 @@ apiVersion: apiextensions.k8s.io/v1
 kind: CustomResourceDefinition
 metadata:
   labels:
-    (($values.isHelm == false && odigos.io/config == "2") || ($values.isHelm == true && odigos.io/config == null)): true
+    odigos.io/config: (($values.isHelm == false && "2") || null)
     odigos.io/system-object: "true"
   name: destinations.odigos.io
 ---
 apiVersion: apiextensions.k8s.io/v1
 kind: CustomResourceDefinition
 metadata:
   labels:
-    (($values.isHelm == false && odigos.io/config == "2") || ($values.isHelm == true && odigos.io/config == null)): true
+    odigos.io/config: (($values.isHelm == false && "2") || null)
     odigos.io/system-object: "true"
   name: processors.odigos.io
---FILE---
@@ -140,15 +140,9 @@ jobs:
         run: |
           MINOR_VERSION=$(echo ${{ matrix.kube-version }} | sed -E 's/^1\.([0-9]+).*$/\1/')
 
-          if [[ "${{ matrix.test-scenario }}" == "helm-chart" || "${{ matrix.test-scenario }}" == "helm-upgrade" ]]; then
-            IS_HELM="true"
-          else
-            IS_HELM="false"
-          fi
-
           chainsaw test tests/e2e/${{ matrix.test-scenario }} --values - <<EOF
           k8sMinorVersion: ${MINOR_VERSION}
-          isHelm: ${IS_HELM}
+          isHelm: ${{ matrix.test-scenario == 'helm-chart' || matrix.test-scenario == 'helm-upgrade' }}
           EOF
 
       - name: Run diagnose command
---FILE---
@@ -236,14 +236,14 @@ apiVersion: apiextensions.k8s.io/v1
 kind: CustomResourceDefinition
 metadata:
   labels:
-    odigos.io/config: (($values.isHelm == false && "2") || null)
+    (($values.isHelm == false && odigos.io/config == "2") || ($values.isHelm == true && odigos.io/config == null)): true
     odigos.io/system-object: "true"
   name: destinations.odigos.io
 ---
 apiVersion: apiextensions.k8s.io/v1
 kind: CustomResourceDefinition
 metadata:
   labels:
-    odigos.io/config: (($values.isHelm == false && "2") || null)
+    (($values.isHelm == false && odigos.io/config == "2") || ($values.isHelm == true && odigos.io/config == null)): true
     odigos.io/system-object: "true"
   name: processors.odigos.io
---FILE---
@@ -236,14 +236,14 @@ apiVersion: apiextensions.k8s.io/v1
 kind: CustomResourceDefinition
 metadata:
   labels:
-    (($values.isHelm == false && odigos.io/config == "2") || ($values.isHelm == true && odigos.io/config == null)): true
+    (($values.isHelm == `false` && odigos.io/config == "2") || ($values.isHelm == `true` && odigos.io/config == null)): true
     odigos.io/system-object: "true"
   name: destinations.odigos.io
 ---
 apiVersion: apiextensions.k8s.io/v1
 kind: CustomResourceDefinition
 metadata:
   labels:
-    (($values.isHelm == false && odigos.io/config == "2") || ($values.isHelm == true && odigos.io/config == null)): true
+    (($values.isHelm == `false` && odigos.io/config == "2") || ($values.isHelm == `true` && odigos.io/config == null)): true
     odigos.io/system-object: "true"
   name: processors.odigos.io
---FILE---
@@ -7,7 +7,7 @@ spec:
   language: go
   runtimeEnvironments:
     - name: go-runtime
-      supportedVersions: '>= 1.17'
+      supportedVersions: '>= 1.19'
   displayName: Golang Community eBPF Instrumentation
   description: |
     This distribution is for Golang applications using OpenTelemetry eBPF-based SDK and eBPF-based instrumentation libraries from the OpenTelemetry community.
---FILE---
@@ -16,7 +16,7 @@ import EbpfKernelVersionNote from '/snippets/ebpf-kernel-version-note.mdx';
 
 Odigos uses the official [opentelemetry-go-instrumentation](https://github.com/open-telemetry/opentelemetry-go-instrumentation) OpenTelemetry Auto Instrumentation using eBPF, thus it supports the same golang versions as this project.
 
-- Go runtime versions **1.17** and above are supported.
+- Go runtime versions **1.19** and above are supported.
 
 <EbpfKernelVersionNote />
 
---FILE---
@@ -31,7 +31,6 @@ import (
 
 	clientgoscheme "k8s.io/client-go/kubernetes/scheme"
 
-	appsv1 "k8s.io/api/apps/v1"
 	corev1 "k8s.io/api/core/v1"
 
 	odigosv1 "github.com/odigos-io/odigos/api/odigos/v1alpha1"
@@ -59,9 +58,6 @@ func CreateManager(opts KubeManagerOptions) (ctrl.Manager, error) {
 	odigosEffectiveConfigNameSelector := fields.OneTermEqualSelector("metadata.name", consts.OdigosEffectiveConfigName)
 	odigosEffectiveConfigSelector := fields.AndSelectors(nsSelector, odigosEffectiveConfigNameSelector)
 
-	odigletDaemonsetNameSelector := fields.OneTermEqualSelector("metadata.name", k8sconsts.OdigletDaemonSetName)
-	odigletDaemonsetSelector := fields.AndSelectors(nsSelector, odigletDaemonsetNameSelector)
-
 	instrumentedPodReq, _ := labels.NewRequirement(k8sconsts.OdigosAgentsMetaHashLabel, selection.Exists, []string{})
 	instrumentedPodSelector := labels.NewSelector().Add(*instrumentedPodReq)
 
@@ -131,9 +127,6 @@ func CreateManager(opts KubeManagerOptions) (ctrl.Manager, error) {
 				&corev1.ConfigMap{}: {
 					Field: odigosEffectiveConfigSelector,
 				},
-				&appsv1.DaemonSet{}: {
-					Field: odigletDaemonsetSelector,
-				},
 				&odigosv1.CollectorsGroup{}: {
 					Field: nsSelector,
 				},

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** medium

**Notes (brief reason):** PR adds the helm upgrade e2e test but also updates dependencies, CRD labels, and docs that go beyond the stated scope.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Most edits implement the new helm upgrade scenario and necessary test, workflow, and config adjustments to validate that upgrade path end to end.

---

### Consensus (after discussion)

**Consensus Label:** partial

**Consensus Notes:** The change set mainly serves the new helm upgrade test but also includes broader platform and version tweaks not mentioned in the description, so alignment is only partial.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
