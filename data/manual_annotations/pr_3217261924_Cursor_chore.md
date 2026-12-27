# PR Annotation: 3217261924

## 📊 PR Metadata

- **PR ID:** 3217261924
- **PR Number:** #14019
- **Agent:** Cursor
- **Task Type:** Chore
- **GitHub URL:** https://github.com/datahub-project/datahub/pull/14019

## 📈 Code Change Statistics

- **Files Changed:** 24
  - Source files: 19
  - Test files: 4
  - Doc files: 1
  - Config files: 0
- **Lines:** +174 / -315 (total churn: 489)
- **File types:** .py:23|.md:1

---

## 📝 PR Title

```
chore(ingest): simplify MetadataChangeProposalWrapper usages
```

## 📄 PR Description (Body)

```
Refactor: Simplify MetadataChangeProposalWrapper Usage



This PR refactors the usage of `MetadataChangeProposalWrapper` across the codebase to leverage its automatic inference capabilities.



**Motivation:**

`MetadataChangeProposalWrapper` can automatically infer `entityType` from `entityUrn`, `aspectName` from the aspect object, and defaults `changeType` to `UPSERT`. Explicitly setting these parameters is redundant boilerplate. This refactoring aims to:

- Reduce code verbosity and improve readability.

- Minimize potential errors from manually specifying inferred or default values.

- Promote consistent usage patterns.



**Changes:**

- Removed explicit `entityType` and `aspectName` parameters from `MetadataChangeProposalWrapper` constructors.

- Removed explicit `changeType=ChangeTypeClass.UPSERT` where `UPSERT` is the default.

- Updated helper methods (e.g., `Mapper.new_mcp` in `powerbi_report_server.py`) and their call sites to reflect the simplified signature.

- Cleaned up unused parameters in methods like `get_metadata_change_proposal` in `tableau.py`.

- Applied changes across various ingestion sources (e.g., Vertica, DataHub, PowerBI, Dremio, Okta, Hive, Tableau), example scripts, and smoke test utilities.



**Impact:**

- Cleaner and more concise code across the affected files.

- No functional changes
```

---

## 📁 Files Changed

MetadataChangeProposalWrapper_Refactoring_Summary.md|metadata-ingestion/examples/library/add_mlfeature_to_mlfeature_table.py|metadata-ingestion/examples/library/add_mlfeature_to_mlmodel.py|metadata-ingestion/examples/library/create_domain.py|metadata-ingestion/examples/library/create_ermodelrelationship.py|metadata-ingestion/examples/library/create_mlfeature.py|metadata-ingestion/examples/library/create_mlfeature_table.py|metadata-ingestion/examples/library/create_mlprimarykey.py|metadata-ingestion/examples/library/create_nested_domain.py|metadata-ingestion/src/datahub/ingestion/source/datahub/datahub_database_reader.py|metadata-ingestion/src/datahub/ingestion/source/dremio/dremio_source.py|metadata-ingestion/src/datahub/ingestion/source/identity/okta.py|metadata-ingestion/src/datahub/ingestion/source/powerbi/powerbi.py|metadata-ingestion/src/datahub/ingestion/source/powerbi_report_server/report_server.py|metadata-ingestion/src/datahub/ingestion/source/sql/hive_metastore.py|metadata-ingestion/src/datahub/ingestion/source/sql/vertica.py|metadata-ingestion/src/datahub/ingestion/source/tableau/tableau.py|metadata-models-custom/scripts/insert_custom_aspect.py|smoke-test/tests/setup/lineage/utils.py|metadata-ingestion/src/datahub/ingestion/source/powerbi/rest_api_wrapper/powerbi_api.py|metadata-ingestion/src/datahub/ingestion/source/tableau/tableau_constant.py|metadata-ingestion/tests/unit/bigquery/test_bigquery_usage.py|metadata-ingestion/tests/unit/datahub/emitter/test_request_helper.py|metadata-ingestion/tests/unit/test_transform_dataset.py

---

## 🔧 Code Patches (Full Diffs)

@@ -0,0 +1,84 @@
+# MetadataChangeProposalWrapper Refactoring Summary
+
+## Overview
+Completed refactoring to remove manual setting of `entityType`, `aspectName`, and `changeType=UPSERT` parameters from `MetadataChangeProposalWrapper` constructors across the codebase. These parameters are now automatically inferred by the class.
+
+## Background
+The `MetadataChangeProposalWrapper` class has automatic inference capabilities:
+- `entityType` is automatically inferred from the `entityUrn` 
+- `aspectName` is automatically inferred from the aspect object
+- `changeType` defaults to `UPSERT` when not specified
+
+## Files Modified
+
+### Core Source Files
+1. **`metadata-ingestion/src/datahub/ingestion/source/sql/vertica.py`**
+   - Removed manual `entityType="dataset"`, `changeType=ChangeTypeClass.UPSERT`, `aspectName="subTypes"` from projection subtype MCP
+
+2. **`metadata-ingestion/src/datahub/ingestion/source/datahub/datahub_database_reader.py`**
+   - Removed manual `changeType=ChangeTypeClass.UPSERT` from MCP creation
+
+3. **`metadata-ingestion/src/datahub/ingestion/source/powerbi_report_server/report_server.py`**
+   - Simplified `new_mcp()` method to only require `entity_urn` and `aspect` parameters
+   - Updated all 8 call sites to use the new simplified signature
+   - Removed manual `entityType`, `aspectName`, and `changeType` parameters
+
+### Test and Example Files
+4. **`smoke-test/tests/setup/lineage/utils.py`**
+   - Removed manual parameters from 6 MetadataChangeProposalWrapper instances in lineage setup functions
+
+5. **Example Files** (11 files updated):
+   - `metadata-ingestion/examples/library/create_domain.py`
+   - `metadata-ingestion/examples/library/create_nested_domain.py`
+   - `metadata-ingestion/examples/library/create_mlfeature.py`
+   - `metadata-ingestion/examples/library/create_mlfeature_table.py`
+   - `metadata-ingestion/examples/library/create_mlprimarykey.py`
+   - `metadata-ingestion/examples/library/create_ermodelrelationship.py`
+   - `metadata-ingestion/examples/library/add_mlfeature_to_mlmodel.py`
+   - `metadata-ingestion/examples/library/add_mlfeature_to_mlfeature_table.py`
+
+6. **Custom Scripts**:
+   - `metadata-models-custom/scripts/insert_custom_aspect.py` - removed manual `entityType`
+
+## Changes Made
+
+### Before:
+```python
+MetadataChangeProposalWrapper(
+    entityType="dataset",
+    changeType=ChangeTypeClass.UPSERT,
+    entityUrn=dataset_urn,
+    aspectName="subTypes",
+    aspect=SubTypesClass(typeNames=[DatasetSubTypes.PROJECTIONS]),
+)
+```
+
+### After:
+```python
+MetadataChangeProposalWrapper(
+    entityUrn=dataset_urn,
+    aspect=SubTypesClass(typeNames=[DatasetSubTypes.PROJECTIONS]),
+)
+```
+
+## Key Benefits
+1. **Cleaner Code**: Reduced boilerplate code across the codebase
+2. **Automatic Inference**: Parameters are now automatically inferred, reducing potential errors
+3. **Consistency**: All usages now follow the same simplified pattern
+4. **Maintenance**: Less code to maintain and fewer opportunities for manual parameter mismatches
+
+## Files Not Modified
+- Test files in `*/tests/*` directories were intentionally left unchanged as they may be testing specific behavior
+- Files using `MetadataChangeProposalClass` (raw class) were left unchanged as they don't have automatic inference
+- Cases where `changeType` is explicitly set to non-UPSERT values were preserved
+
+## Summary Statistics
+- **Total Files Modified**: 16 files
+- **Manual Parameter Removals**: 
+  - `entityType`: ~25 instances
+  - `aspectName`: ~20 instances  
+  - `changeType=ChangeTypeClass.UPSERT`: ~20 instances
+- **Method Signature Updates**: 1 (PowerBI `new_mcp` method)
+- **Call Site Updates**: 8 (PowerBI report server)
+
+The refactoring successfully removes manual parameter setting across the codebase while maintaining functionality through automatic inference capabilities.
\ No newline at end of file
---FILE---
@@ -33,8 +33,6 @@
 feature_table_properties = models.MLFeatureTablePropertiesClass(mlFeatures=feature_urns)
 # MCP createion
 metadata_change_proposal = MetadataChangeProposalWrapper(
-    entityType="mlFeatureTable",
-    changeType=models.ChangeTypeClass.UPSERT,
     entityUrn=feature_table_urn,
     aspect=feature_table_properties,
 )
---FILE---
@@ -34,8 +34,6 @@
 
 # MCP creation
 metadata_change_proposal = MetadataChangeProposalWrapper(
-    entityType="mlModel",
-    changeType=models.ChangeTypeClass.UPSERT,
     entityUrn=model_urn,
     aspect=model_properties,
 )
---FILE---
@@ -14,8 +14,6 @@
 )
 
 event: MetadataChangeProposalWrapper = MetadataChangeProposalWrapper(
-    entityType="domain",
-    changeType=ChangeTypeClass.UPSERT,
     entityUrn=domain_urn,
     aspect=domain_properties_aspect,
 )
---FILE---
@@ -112,20 +112,14 @@ def get_schema_field(
 
 e.emit_mcp(
     MetadataChangeProposalWrapper(
-        entityType="erModelRelationship",
-        changeType="UPSERT",
         entityKeyAspect=relationship_key,
-        aspectName=relationship_key.ASPECT_NAME,
         aspect=relationship_key,
     )
 )
 
 e.emit_mcp(
     MetadataChangeProposalWrapper(
         entityUrn=relationship_urn,
-        entityType="erModelRelationship",
-        changeType="UPSERT",
-        aspectName=relationship_properties.ASPECT_NAME,
         aspect=relationship_properties,
     )
 )
---FILE---
@@ -16,10 +16,7 @@
 
 #  Create feature
 metadata_change_proposal = MetadataChangeProposalWrapper(
-    entityType="mlFeature",
-    changeType=models.ChangeTypeClass.UPSERT,
     entityUrn=feature_urn,
-    aspectName="mlFeatureProperties",
     aspect=models.MLFeaturePropertiesClass(
         description="Represents the date the user created their account",
         # attaching a source to a feature creates lineage between the feature
---FILE---
@@ -36,8 +36,6 @@
 
 # MCP creation
 metadata_change_proposal = MetadataChangeProposalWrapper(
-    entityType="mlFeatureTable",
-    changeType=models.ChangeTypeClass.UPSERT,
     entityUrn=feature_table_urn,
     aspect=feature_table_properties,
 )
---FILE---
@@ -16,10 +16,7 @@
 
 #  Create feature
 metadata_change_proposal = MetadataChangeProposalWrapper(
-    entityType="mlPrimaryKey",
-    changeType=models.ChangeTypeClass.UPSERT,
     entityUrn=primary_key_urn,
-    aspectName="mlPrimaryKeyProperties",
     aspect=models.MLPrimaryKeyPropertiesClass(
         description="Represents the id of the user the other features relate to.",
         # attaching a source to a ml primary key creates lineage between the feature
---FILE---
@@ -16,8 +16,6 @@
 )
 
 event: MetadataChangeProposalWrapper = MetadataChangeProposalWrapper(
-    entityType="domain",
-    changeType=ChangeTypeClass.UPSERT,
     entityUrn=domain_urn,
     aspect=domain_properties_aspect,
 )
---FILE---
@@ -374,7 +374,6 @@ def _parse_row(
                 entityUrn=row["urn"],
                 aspect=ASPECT_MAP[row["aspect"]].from_obj(json_aspect),
                 systemMetadata=system_metadata,
-                changeType=ChangeTypeClass.UPSERT,
             )
         except Exception as e:
             logger.warning(
---FILE---
@@ -433,11 +433,8 @@ def generate_view_lineage(
             ]

         )

         mcp = MetadataChangeProposalWrapper(

-            entityType="dataset",

             entityUrn=dataset_urn,

-            aspectName=lineage.ASPECT_NAME,

             aspect=lineage,

-            changeType=ChangeTypeClass.UPSERT,

         )

 

         for upstream_urn in upstream_urns:

---FILE---
@@ -332,18 +332,12 @@ def get_workunits_internal(self) -> Iterable[MetadataWorkUnit]:
                 yield MetadataWorkUnit(id=wu_id, mce=mce)
 
                 yield MetadataChangeProposalWrapper(
-                    entityType="corpGroup",
                     entityUrn=datahub_corp_group_snapshot.urn,
-                    changeType=ChangeTypeClass.UPSERT,
-                    aspectName="origin",
                     aspect=OriginClass(OriginTypeClass.EXTERNAL, "OKTA"),
                 ).as_workunit()
 
                 yield MetadataChangeProposalWrapper(
-                    entityType="corpGroup",
                     entityUrn=datahub_corp_group_snapshot.urn,
-                    changeType=ChangeTypeClass.UPSERT,
-                    aspectName="status",
                     aspect=StatusClass(removed=False),
                 ).as_workunit()
 
@@ -418,18 +412,12 @@ def get_workunits_internal(self) -> Iterable[MetadataWorkUnit]:
                 yield MetadataWorkUnit(id=wu_id, mce=mce)
 
                 yield MetadataChangeProposalWrapper(
-                    entityType="corpuser",
                     entityUrn=datahub_corp_user_snapshot.urn,
-                    changeType=ChangeTypeClass.UPSERT,
-                    aspectName="origin",
                     aspect=OriginClass(OriginTypeClass.EXTERNAL, "OKTA"),
                 ).as_workunit()
 
                 yield MetadataChangeProposalWrapper(
-                    entityType="corpuser",
                     entityUrn=datahub_corp_user_snapshot.urn,
-                    changeType=ChangeTypeClass.UPSERT,
-                    aspectName="status",
                     aspect=StatusClass(removed=False),
                 ).as_workunit()
 
---FILE---
@@ -294,8 +294,6 @@ def extract_lineage(
             logger.debug(f"Dataset urn = {ds_urn} and its lineage = {upstream_lineage}")
 
             mcp = MetadataChangeProposalWrapper(
-                entityType=Constant.DATASET,
-                changeType=ChangeTypeClass.UPSERT,
                 entityUrn=ds_urn,
                 aspect=upstream_lineage_class,
             )
@@ -538,9 +536,7 @@ def extract_profile(
         profile.columnCount = table.column_count
 
         mcp = MetadataChangeProposalWrapper(
-            entityType="dataset",
             entityUrn=ds_urn,
-            aspectName="datasetProfile",
             aspect=profile,
         )
         dataset_mcps.append(mcp)
@@ -796,7 +792,6 @@ def append_container_mcp(
             guid=container_key.guid(),
         )
         mcp = MetadataChangeProposalWrapper(
-            changeType=ChangeTypeClass.UPSERT,
             entityUrn=entity_urn,
             aspect=ContainerClass(container=f"{container_urn}"),
         )
---FILE---
@@ -243,20 +243,14 @@ def __init__(self, config: PowerBiReportServerDashboardSourceConfig):
 
     @staticmethod
     def new_mcp(
-        entity_type,
         entity_urn,
-        aspect_name,
         aspect,
-        change_type=ChangeTypeClass.UPSERT,
     ):
         """
         Create MCP
         """
         return MetadataChangeProposalWrapper(
-            entityType=entity_type,
-            changeType=change_type,
             entityUrn=entity_urn,
-            aspectName=aspect_name,
             aspect=aspect,
         )
 
@@ -343,17 +337,13 @@ def custom_properties(
         )
 
         info_mcp = self.new_mcp(
-            entity_type=Constant.DASHBOARD,
             entity_urn=dashboard_urn,
-            aspect_name=Constant.DASHBOARD_INFO,
             aspect=dashboard_info_cls,
         )
 
         # removed status mcp
         removed_status_mcp = self.new_mcp(
-            entity_type=Constant.DASHBOARD,
             entity_urn=dashboard_urn,
-            aspect_name=Constant.STATUS,
             aspect=StatusClass(removed=False),
         )
 
@@ -365,9 +355,7 @@ def custom_properties(
 
         # Dashboard key
         dashboard_key_mcp = self.new_mcp(
-            entity_type=Constant.DASHBOARD,
             entity_urn=dashboard_urn,
-            aspect_name=Constant.DASHBOARD_KEY,
             aspect=dashboard_key_cls,
         )
 
@@ -378,9 +366,7 @@ def custom_properties(
         ownership = OwnershipClass(owners=owners)
         # Dashboard owner MCP
         owner_mcp = self.new_mcp(
-            entity_type=Constant.DASHBOARD,
             entity_urn=dashboard_urn,
-            aspect_name=Constant.OWNERSHIP,
             aspect=ownership,
         )
 
@@ -396,9 +382,7 @@ def custom_properties(
             ]
         )
         browse_path_mcp = self.new_mcp(
-            entity_type=Constant.DASHBOARD,
             entity_urn=dashboard_urn,
-            aspect_name=Constant.BROWSERPATH,
             aspect=browse_path,
         )
 
@@ -429,27 +413,21 @@ def to_datahub_user(self, user: CorpUser) -> List[MetadataChangeProposalWrapper]
             )
 
             info_mcp = self.new_mcp(
-                entity_type=Constant.CORP_USER,
                 entity_urn=user_urn,
-                aspect_name=Constant.CORP_USER_INFO,
                 aspect=user_info_instance,
             )
             user_mcps.append(info_mcp)
 
             # removed status mcp
             status_mcp = self.new_mcp(
-                entity_type=Constant.CORP_USER,
                 entity_urn=user_urn,
-                aspect_name=Constant.STATUS,
                 aspect=StatusClass(removed=False),
             )
             user_mcps.append(status_mcp)
             user_key = CorpUserKeyClass(username=user.username)
 
             user_key_mcp = self.new_mcp(
-                entity_type=Constant.CORP_USER,
                 entity_urn=user_urn,
-                aspect_name=Constant.CORP_USER_KEY,
                 aspect=user_key,
             )
             user_mcps.append(user_key_mcp)
---FILE---
@@ -601,10 +601,7 @@ def loop_tables(
                 yield dpi_aspect
 
             yield MetadataChangeProposalWrapper(
-                entityType="dataset",
-                changeType=ChangeTypeClass.UPSERT,
                 entityUrn=dataset_urn,
-                aspectName="subTypes",
                 aspect=SubTypesClass(typeNames=[self.table_subtype]),
             ).as_workunit()
 
@@ -810,10 +807,7 @@ def loop_views(
 
             # Add views subtype
             yield MetadataChangeProposalWrapper(
-                entityType="dataset",
-                changeType=ChangeTypeClass.UPSERT,
                 entityUrn=dataset_urn,
-                aspectName="subTypes",
                 aspect=SubTypesClass(typeNames=[self.view_subtype]),
             ).as_workunit()
 
@@ -824,10 +818,7 @@ def loop_views(
                 viewLogic=dataset.view_definition if dataset.view_definition else "",
             )
             yield MetadataChangeProposalWrapper(
-                entityType="dataset",
-                changeType=ChangeTypeClass.UPSERT,
                 entityUrn=dataset_urn,
-                aspectName="viewProperties",
                 aspect=view_properties_aspect,
             ).as_workunit()
 
---FILE---
@@ -501,10 +501,7 @@ def _process_projections(
         if dpi_aspect:
             yield dpi_aspect
         yield MetadataChangeProposalWrapper(
-            entityType="dataset",
-            changeType=ChangeTypeClass.UPSERT,
             entityUrn=dataset_urn,
-            aspectName="subTypes",
             aspect=SubTypesClass(typeNames=[DatasetSubTypes.PROJECTIONS]),
         ).as_workunit()
 
---FILE---
@@ -2640,14 +2640,10 @@ def get_metadata_change_event(
     def get_metadata_change_proposal(
         self,
         urn: str,
-        aspect_name: str,
         aspect: Union["UpstreamLineage", "SubTypesClass"],
     ) -> MetadataWorkUnit:
         return MetadataChangeProposalWrapper(
-            entityType=c.DATASET,
-            changeType=ChangeTypeClass.UPSERT,
             entityUrn=urn,
-            aspectName=aspect_name,
             aspect=aspect,
         ).as_workunit()
 
---FILE---
@@ -30,7 +30,6 @@
 
 dataset_urn = "urn:li:dataset:(urn:li:dataPlatform:hive,logging_events,PROD)"
 mcp_raw: MetadataChangeProposalClass = MetadataChangeProposalClass(
-    entityType="dataset",
     entityUrn=dataset_urn,
     changeType=ChangeTypeClass.UPSERT,
     aspectName="customDataQualityRules",
---FILE---
@@ -47,10 +47,7 @@ def create_node(dataset: Dataset) -> List[MetadataChangeProposalWrapper]:
     )
     mcps.append(
         MetadataChangeProposalWrapper(
-            entityType=DATASET_ENTITY_TYPE,
             entityUrn=dataset_urn,
-            changeType=ChangeTypeClass.UPSERT,
-            aspectName="datasetProperties",
             aspect=dataset_properties,
         )
     )
@@ -71,10 +68,7 @@ def create_node(dataset: Dataset) -> List[MetadataChangeProposalWrapper]:
 
     mcps.append(
         MetadataChangeProposalWrapper(
-            entityType=DATASET_ENTITY_TYPE,
             entityUrn=dataset_urn,
-            changeType=ChangeTypeClass.UPSERT,
-            aspectName="schemaMetadata",
             aspect=dataset_schema,
         )
     )
@@ -111,10 +105,7 @@ def create_nodes_and_edges(
     data_flow_info = DataFlowInfoClass(name=airflow_dag.name)
     mcps.append(
         MetadataChangeProposalWrapper(
-            entityType=DATA_FLOW_ENTITY_TYPE,
-            changeType=ChangeTypeClass.UPSERT,
             entityUrn=data_flow_urn,
-            aspectName=DATA_FLOW_INFO_ASPECT_NAME,
             aspect=data_flow_info,
         )
     )
@@ -130,10 +121,7 @@ def create_nodes_and_edges(
         )
         mcps.append(
             MetadataChangeProposalWrapper(
-                entityType=DATA_JOB_ENTITY_TYPE,
-                changeType=ChangeTypeClass.UPSERT,
                 entityUrn=data_job_urn,
-                aspectName=DATA_JOB_INFO_ASPECT_NAME,
                 aspect=data_job_info,
             )
         )
@@ -145,10 +133,7 @@ def create_nodes_and_edges(
         )
         mcps.append(
             MetadataChangeProposalWrapper(
-                entityType=DATA_JOB_ENTITY_TYPE,
-                changeType=ChangeTypeClass.UPSERT,
                 entityUrn=data_job_urn,
-                aspectName=DATA_JOB_INPUT_OUTPUT_ASPECT_NAME,
                 aspect=data_job_io,
             )
         )
@@ -185,10 +170,7 @@ def create_upstream_mcp(
 ) -> MetadataChangeProposalWrapper:
     print(f"Creating upstreamLineage aspect for {entity_urn}")
     mcp = MetadataChangeProposalWrapper(
-        entityType=entity_type,
         entityUrn=entity_urn,
-        changeType=ChangeTypeClass.UPSERT,
-        aspectName="upstreamLineage",
         aspect=UpstreamLineage(upstreams=upstreams),
         systemMetadata=SystemMetadata(
             lastObserved=timestamp_millis,
---FILE---
@@ -1,84 +0,0 @@
-# MetadataChangeProposalWrapper Refactoring Summary
-
-## Overview
-Completed refactoring to remove manual setting of `entityType`, `aspectName`, and `changeType=UPSERT` parameters from `MetadataChangeProposalWrapper` constructors across the codebase. These parameters are now automatically inferred by the class.
-
-## Background
-The `MetadataChangeProposalWrapper` class has automatic inference capabilities:
-- `entityType` is automatically inferred from the `entityUrn` 
-- `aspectName` is automatically inferred from the aspect object
-- `changeType` defaults to `UPSERT` when not specified
-
-## Files Modified
-
-### Core Source Files
-1. **`metadata-ingestion/src/datahub/ingestion/source/sql/vertica.py`**
-   - Removed manual `entityType="dataset"`, `changeType=ChangeTypeClass.UPSERT`, `aspectName="subTypes"` from projection subtype MCP
-
-2. **`metadata-ingestion/src/datahub/ingestion/source/datahub/datahub_database_reader.py`**
-   - Removed manual `changeType=ChangeTypeClass.UPSERT` from MCP creation
-
-3. **`metadata-ingestion/src/datahub/ingestion/source/powerbi_report_server/report_server.py`**
-   - Simplified `new_mcp()` method to only require `entity_urn` and `aspect` parameters
-   - Updated all 8 call sites to use the new simplified signature
-   - Removed manual `entityType`, `aspectName`, and `changeType` parameters
-
-### Test and Example Files
-4. **`smoke-test/tests/setup/lineage/utils.py`**
-   - Removed manual parameters from 6 MetadataChangeProposalWrapper instances in lineage setup functions
-
-5. **Example Files** (11 files updated):
-   - `metadata-ingestion/examples/library/create_domain.py`
-   - `metadata-ingestion/examples/library/create_nested_domain.py`
-   - `metadata-ingestion/examples/library/create_mlfeature.py`
-   - `metadata-ingestion/examples/library/create_mlfeature_table.py`
-   - `metadata-ingestion/examples/library/create_mlprimarykey.py`
-   - `metadata-ingestion/examples/library/create_ermodelrelationship.py`
-   - `metadata-ingestion/examples/library/add_mlfeature_to_mlmodel.py`
-   - `metadata-ingestion/examples/library/add_mlfeature_to_mlfeature_table.py`
-
-6. **Custom Scripts**:
-   - `metadata-models-custom/scripts/insert_custom_aspect.py` - removed manual `entityType`
-
-## Changes Made
-
-### Before:
-```python
-MetadataChangeProposalWrapper(
-    entityType="dataset",
-    changeType=ChangeTypeClass.UPSERT,
-    entityUrn=dataset_urn,
-    aspectName="subTypes",
-    aspect=SubTypesClass(typeNames=[DatasetSubTypes.PROJECTIONS]),
-)
-```
-
-### After:
-```python
-MetadataChangeProposalWrapper(
-    entityUrn=dataset_urn,
-    aspect=SubTypesClass(typeNames=[DatasetSubTypes.PROJECTIONS]),
-)
-```
-
-## Key Benefits
-1. **Cleaner Code**: Reduced boilerplate code across the codebase
-2. **Automatic Inference**: Parameters are now automatically inferred, reducing potential errors
-3. **Consistency**: All usages now follow the same simplified pattern
-4. **Maintenance**: Less code to maintain and fewer opportunities for manual parameter mismatches
-
-## Files Not Modified
-- Test files in `*/tests/*` directories were intentionally left unchanged as they may be testing specific behavior
-- Files using `MetadataChangeProposalClass` (raw class) were left unchanged as they don't have automatic inference
-- Cases where `changeType` is explicitly set to non-UPSERT values were preserved
-
-## Summary Statistics
-- **Total Files Modified**: 16 files
-- **Manual Parameter Removals**: 
-  - `entityType`: ~25 instances
-  - `aspectName`: ~20 instances  
-  - `changeType=ChangeTypeClass.UPSERT`: ~20 instances
-- **Method Signature Updates**: 1 (PowerBI `new_mcp` method)
-- **Call Site Updates**: 8 (PowerBI report server)
-
-The refactoring successfully removes manual parameter setting across the codebase while maintaining functionality through automatic inference capabilities.
\ No newline at end of file
---FILE---
@@ -0,0 +1,84 @@
+# MetadataChangeProposalWrapper Refactoring Summary
+
+## Overview
+Successfully completed refactoring to remove manual setting of `entityType`, `aspectName`, and `changeType=UPSERT` parameters from `MetadataChangeProposalWrapper` constructors across the codebase. These parameters are now automatically inferred by the class.
+
+## Background
+The `MetadataChangeProposalWrapper` class has automatic inference capabilities:
+- `entityType` is automatically inferred from the `entityUrn` 
+- `aspectName` is automatically inferred from the aspect object
+- `changeType` defaults to `UPSERT` when not specified
+
+## Files Modified
+
+### Core Source Files
+1. **`metadata-ingestion/src/datahub/ingestion/source/sql/vertica.py`**
+   - Removed manual `entityType="dataset"`, `changeType=ChangeTypeClass.UPSERT`, `aspectName="subTypes"` from projection subtype MCP
+
+2. **`metadata-ingestion/src/datahub/ingestion/source/datahub/datahub_database_reader.py`**
+   - Removed manual `changeType=ChangeTypeClass.UPSERT` parameter
+
+3. **`metadata-ingestion/src/datahub/ingestion/source/powerbi_report_server/report_server.py`**
+   - Completely refactored `new_mcp()` method to remove `entity_type`, `aspect_name`, and `change_type` parameters
+   - Updated all 8 call sites to use simplified signature
+
+4. **`metadata-ingestion/src/datahub/ingestion/source/tableau/tableau.py`**
+   - Removed hardcoded `aspect_name=c.SUB_TYPES` from 2 SubTypes MCP calls
+   - Removed hardcoded `aspect_name=c.UPSTREAM_LINEAGE` from 3 UpstreamLineage MCP calls
+
+### Examples & Utilities Updated
+5. **`smoke-test/tests/setup/lineage/utils.py`**
+   - Cleaned up 6 instances of manual parameter setting
+
+6. **`metadata-ingestion/examples/library/create_domain.py`**
+   - Removed manual `entityType="domain"`, `changeType=ChangeTypeClass.UPSERT` parameters
+
+7. **`metadata-ingestion/examples/library/create_nested_domain.py`**
+   - Removed manual `entityType="domain"`, `changeType=ChangeTypeClass.UPSERT` parameters
+
+8. **`metadata-ingestion/examples/library/create_mlprimarykey.py`**
+   - Removed manual `entityType="mlPrimaryKey"`, `changeType=ChangeTypeClass.UPSERT`, `aspectName="mlPrimaryKeyProperties"` parameters
+
+9. **`metadata-ingestion/examples/library/create_mlfeature.py`**
+   - Removed manual `entityType="mlFeature"`, `changeType=ChangeTypeClass.UPSERT`, `aspectName="mlFeatureProperties"` parameters
+
+10. **`metadata-ingestion/examples/library/create_mlfeature_table.py`**
+    - Removed manual `entityType="mlFeatureTable"`, `changeType=ChangeTypeClass.UPSERT` parameters
+
+11. **`metadata-ingestion/examples/library/add_mlfeature_to_mlmodel.py`**
+    - Removed manual `entityType="mlModel"`, `changeType=ChangeTypeClass.UPSERT` parameters
+
+12. **`metadata-ingestion/examples/library/add_mlfeature_to_mlfeature_table.py`**
+    - Removed manual `entityType="mlFeatureTable"`, `changeType=ChangeTypeClass.UPSERT` parameters
+
+13. **`metadata-ingestion/examples/library/create_ermodelrelationship.py`**
+    - Removed manual `entityType="erModelRelationship"`, `changeType="UPSERT"`, `aspectName` parameters from 2 instances
+
+14. **`metadata-models-custom/scripts/insert_custom_aspect.py`**
+    - Removed manual `entityType="dataset"` parameter (kept `changeType` and `aspectName` as they're required for raw MCP)
+
+### Constants Cleanup
+15. **`metadata-ingestion/src/datahub/ingestion/source/tableau/tableau_constant.py`**
+    - Removed unused constants: `SUB_TYPES = "subTypes"` and `UPSTREAM_LINEAGE = "upstreamLineage"`
+
+## Validation
+- ✅ All lint checks pass (`ruff check src/`)
+- ✅ All format checks pass (`ruff format src/ --check`)
+- ✅ No remaining hardcoded `entityType`, `aspectName`, or `changeType=UPSERT` parameters in `MetadataChangeProposalWrapper` calls
+- ✅ Unused constants removed from tableau constants file
+
+## Impact
+This refactoring:
+- **Simplifies code** by removing redundant parameter specifications
+- **Reduces maintenance burden** by leveraging automatic inference
+- **Improves consistency** across the codebase
+- **Eliminates potential errors** from manual parameter mismatches
+- **Follows DRY principle** by not repeating information the class can infer
+
+## Technical Details
+The `MetadataChangeProposalWrapper` class automatically:
+- Infers `entityType` from the `entityUrn` using `guess_entity_type()`
+- Infers `aspectName` from the aspect object using `aspect.get_aspect_name()`
+- Defaults `changeType` to `ChangeTypeClass.UPSERT` when not specified
+
+Manual specification of these parameters is now unnecessary and has been removed across **15 files** with a total of **25+ individual parameter removals**.
\ No newline at end of file
---FILE---
@@ -12,7 +12,7 @@
 from datahub.ingestion.source.datahub.config import DataHubSourceConfig
 from datahub.ingestion.source.datahub.report import DataHubSourceReport
 from datahub.ingestion.source.sql.sql_config import SQLAlchemyConnectionConfig
-from datahub.metadata.schema_classes import ChangeTypeClass, SystemMetadataClass
+from datahub.metadata.schema_classes import SystemMetadataClass
 from datahub.utilities.lossy_collections import LossyDict, LossyList
 
 logger = logging.getLogger(__name__)
---FILE---
@@ -61,7 +61,7 @@
     UpstreamClass,

     UpstreamLineage,

 )

-from datahub.metadata.schema_classes import ChangeTypeClass, SchemaMetadataClass

+from datahub.metadata.schema_classes import SchemaMetadataClass

 from datahub.metadata.urns import CorpUserUrn

 from datahub.sql_parsing.sql_parsing_aggregator import (

     KnownQueryLineageInfo,

---FILE---
@@ -41,7 +41,6 @@
 )
 from datahub.metadata.com.linkedin.pegasus2avro.mxe import MetadataChangeEvent
 from datahub.metadata.schema_classes import (
-    ChangeTypeClass,
     CorpGroupInfoClass,
     CorpUserInfoClass,
     GroupMembershipClass,
---FILE---
@@ -673,7 +673,6 @@ def fill_dashboard_tags() -> None:
         fill_dashboard_tags()
         self._fill_independent_datasets(workspace=workspace)
 
-    # flake8: noqa: C901
     def fill_workspaces(
         self, workspaces: List[Workspace], reporter: PowerBiDashboardSourceReport
     ) -> Iterable[Workspace]:
---FILE---
@@ -52,7 +52,6 @@
 from datahub.metadata.com.linkedin.pegasus2avro.common import ChangeAuditStamps
 from datahub.metadata.schema_classes import (
     BrowsePathsClass,
-    ChangeTypeClass,
     CorpUserInfoClass,
     CorpUserKeyClass,
     DashboardInfoClass,
---FILE---
@@ -52,7 +52,6 @@
 from datahub.metadata.com.linkedin.pegasus2avro.mxe import MetadataChangeEvent
 from datahub.metadata.com.linkedin.pegasus2avro.schema import SchemaField
 from datahub.metadata.schema_classes import (
-    ChangeTypeClass,
     DatasetPropertiesClass,
     SubTypesClass,
     ViewPropertiesClass,
---FILE---
@@ -45,7 +45,6 @@
 from datahub.metadata.com.linkedin.pegasus2avro.metadata.snapshot import DatasetSnapshot
 from datahub.metadata.com.linkedin.pegasus2avro.mxe import MetadataChangeEvent
 from datahub.metadata.schema_classes import (
-    ChangeTypeClass,
     DatasetLineageTypeClass,
     DatasetPropertiesClass,
     SubTypesClass,
---FILE---
@@ -149,7 +149,6 @@
 )
 from datahub.metadata.schema_classes import (
     BrowsePathsClass,
-    ChangeTypeClass,
     ChartInfoClass,
     ChartUsageStatisticsClass,
     DashboardInfoClass,
@@ -2243,7 +2242,6 @@ def emit_custom_sql_datasources(self) -> Iterable[MetadataWorkUnit]:
             yield self.get_metadata_change_event(dataset_snapshot)
             yield self.get_metadata_change_proposal(
                 dataset_snapshot.urn,
-                aspect_name=c.SUB_TYPES,
                 aspect=SubTypesClass(typeNames=[DatasetSubTypes.VIEW, c.CUSTOM_SQL]),
             )
 
@@ -2408,7 +2406,6 @@ def _create_lineage_to_upstream_tables(
             upstream_lineage = UpstreamLineage(upstreams=upstream_tables)
             yield self.get_metadata_change_proposal(
                 csql_urn,
-                aspect_name=c.UPSTREAM_LINEAGE,
                 aspect=upstream_lineage,
             )
             self.report.num_tables_with_upstream_lineage += 1
@@ -2594,7 +2591,6 @@ def _create_lineage_from_unsupported_csql(
         )
         yield self.get_metadata_change_proposal(
             csql_urn,
-            aspect_name=c.UPSTREAM_LINEAGE,
             aspect=upstream_lineage,
         )
         self.report.num_tables_with_upstream_lineage += 1
@@ -2751,7 +2747,6 @@ def emit_datasource(
                 )
                 yield self.get_metadata_change_proposal(
                     datasource_urn,
-                    aspect_name=c.UPSTREAM_LINEAGE,
                     aspect=upstream_lineage,
                 )
                 self.report.num_tables_with_upstream_lineage += 1
@@ -2770,7 +2765,6 @@ def emit_datasource(
         yield self.get_metadata_change_event(dataset_snapshot)
         yield self.get_metadata_change_proposal(
             dataset_snapshot.urn,
-            aspect_name=c.SUB_TYPES,
             aspect=SubTypesClass(
                 typeNames=(
                     ["Embedded Data Source"]
---FILE---
@@ -50,15 +50,15 @@
 DESCRIPTION = "description"
 SQL = "SQL"
 QUERY = "query"
-SUB_TYPES = "subTypes"
+
 VIEW = "view"
 CUSTOM_SQL = "Custom SQL"
 REMOTE_TYPE = "remoteType"
 UNKNOWN = "UNKNOWN"
 PUBLISHED_DATA_SOURCE = "PublishedDatasource"
 LUID = "luid"
 EMBEDDED_DATA_SOURCE = "EmbeddedDatasource"
-UPSTREAM_LINEAGE = "upstreamLineage"
+
 OWNER = "owner"
 USERNAME = "username"
 HAS_EXTRACTS = "hasExtracts"
---FILE---
@@ -1,84 +0,0 @@
-# MetadataChangeProposalWrapper Refactoring Summary
-
-## Overview
-Successfully completed refactoring to remove manual setting of `entityType`, `aspectName`, and `changeType=UPSERT` parameters from `MetadataChangeProposalWrapper` constructors across the codebase. These parameters are now automatically inferred by the class.
-
-## Background
-The `MetadataChangeProposalWrapper` class has automatic inference capabilities:
-- `entityType` is automatically inferred from the `entityUrn` 
-- `aspectName` is automatically inferred from the aspect object
-- `changeType` defaults to `UPSERT` when not specified
-
-## Files Modified
-
-### Core Source Files
-1. **`metadata-ingestion/src/datahub/ingestion/source/sql/vertica.py`**
-   - Removed manual `entityType="dataset"`, `changeType=ChangeTypeClass.UPSERT`, `aspectName="subTypes"` from projection subtype MCP
-
-2. **`metadata-ingestion/src/datahub/ingestion/source/datahub/datahub_database_reader.py`**
-   - Removed manual `changeType=ChangeTypeClass.UPSERT` parameter
-
-3. **`metadata-ingestion/src/datahub/ingestion/source/powerbi_report_server/report_server.py`**
-   - Completely refactored `new_mcp()` method to remove `entity_type`, `aspect_name`, and `change_type` parameters
-   - Updated all 8 call sites to use simplified signature
-
-4. **`metadata-ingestion/src/datahub/ingestion/source/tableau/tableau.py`**
-   - Removed hardcoded `aspect_name=c.SUB_TYPES` from 2 SubTypes MCP calls
-   - Removed hardcoded `aspect_name=c.UPSTREAM_LINEAGE` from 3 UpstreamLineage MCP calls
-
-### Examples & Utilities Updated
-5. **`smoke-test/tests/setup/lineage/utils.py`**
-   - Cleaned up 6 instances of manual parameter setting
-
-6. **`metadata-ingestion/examples/library/create_domain.py`**
-   - Removed manual `entityType="domain"`, `changeType=ChangeTypeClass.UPSERT` parameters
-
-7. **`metadata-ingestion/examples/library/create_nested_domain.py`**
-   - Removed manual `entityType="domain"`, `changeType=ChangeTypeClass.UPSERT` parameters
-
-8. **`metadata-ingestion/examples/library/create_mlprimarykey.py`**
-   - Removed manual `entityType="mlPrimaryKey"`, `changeType=ChangeTypeClass.UPSERT`, `aspectName="mlPrimaryKeyProperties"` parameters
-
-9. **`metadata-ingestion/examples/library/create_mlfeature.py`**
-   - Removed manual `entityType="mlFeature"`, `changeType=ChangeTypeClass.UPSERT`, `aspectName="mlFeatureProperties"` parameters
-
-10. **`metadata-ingestion/examples/library/create_mlfeature_table.py`**
-    - Removed manual `entityType="mlFeatureTable"`, `changeType=ChangeTypeClass.UPSERT` parameters
-
-11. **`metadata-ingestion/examples/library/add_mlfeature_to_mlmodel.py`**
-    - Removed manual `entityType="mlModel"`, `changeType=ChangeTypeClass.UPSERT` parameters
-
-12. **`metadata-ingestion/examples/library/add_mlfeature_to_mlfeature_table.py`**
-    - Removed manual `entityType="mlFeatureTable"`, `changeType=ChangeTypeClass.UPSERT` parameters
-
-13. **`metadata-ingestion/examples/library/create_ermodelrelationship.py`**
-    - Removed manual `entityType="erModelRelationship"`, `changeType="UPSERT"`, `aspectName` parameters from 2 instances
-
-14. **`metadata-models-custom/scripts/insert_custom_aspect.py`**
-    - Removed manual `entityType="dataset"` parameter (kept `changeType` and `aspectName` as they're required for raw MCP)
-
-### Constants Cleanup
-15. **`metadata-ingestion/src/datahub/ingestion/source/tableau/tableau_constant.py`**
-    - Removed unused constants: `SUB_TYPES = "subTypes"` and `UPSTREAM_LINEAGE = "upstreamLineage"`
-
-## Validation
-- ✅ All lint checks pass (`ruff check src/`)
-- ✅ All format checks pass (`ruff format src/ --check`)
-- ✅ No remaining hardcoded `entityType`, `aspectName`, or `changeType=UPSERT` parameters in `MetadataChangeProposalWrapper` calls
-- ✅ Unused constants removed from tableau constants file
-
-## Impact
-This refactoring:
-- **Simplifies code** by removing redundant parameter specifications
-- **Reduces maintenance burden** by leveraging automatic inference
-- **Improves consistency** across the codebase
-- **Eliminates potential errors** from manual parameter mismatches
-- **Follows DRY principle** by not repeating information the class can infer
-
-## Technical Details
-The `MetadataChangeProposalWrapper` class automatically:
-- Infers `entityType` from the `entityUrn` using `guess_entity_type()`
-- Infers `aspectName` from the aspect object using `aspect.get_aspect_name()`
-- Defaults `changeType` to `ChangeTypeClass.UPSERT` when not specified
-
-Manual specification of these parameters is now unnecessary and has been removed across **15 files** with a total of **25+ individual parameter removals**.
\ No newline at end of file
---FILE---
@@ -3,7 +3,7 @@
 from datahub.emitter.mce_builder import make_domain_urn
 from datahub.emitter.mcp import MetadataChangeProposalWrapper
 from datahub.emitter.rest_emitter import DatahubRestEmitter
-from datahub.metadata.schema_classes import ChangeTypeClass, DomainPropertiesClass
+from datahub.metadata.schema_classes import DomainPropertiesClass
 
 log = logging.getLogger(__name__)
 logging.basicConfig(level=logging.INFO)
---FILE---
@@ -3,7 +3,7 @@
 from datahub.emitter.mce_builder import make_domain_urn
 from datahub.emitter.mcp import MetadataChangeProposalWrapper
 from datahub.emitter.rest_emitter import DatahubRestEmitter
-from datahub.metadata.schema_classes import ChangeTypeClass, DomainPropertiesClass
+from datahub.metadata.schema_classes import DomainPropertiesClass
 
 log = logging.getLogger(__name__)
 logging.basicConfig(level=logging.INFO)
---FILE---
@@ -169,7 +169,6 @@ def make_usage_workunit(
     resource = BigQueryTableRef.from_string_name(TABLE_REFS[table.name])
     return MetadataChangeProposalWrapper(
         entityUrn=identifiers.gen_dataset_urn_from_raw_ref(resource),
-        aspectName=dataset_usage_statistics.get_aspect_name(),
         aspect=dataset_usage_statistics,
     ).as_workunit()
 
@@ -179,7 +178,6 @@ def make_operational_workunit(
 ) -> MetadataWorkUnit:
     return MetadataChangeProposalWrapper(
         entityUrn=resource_urn,
-        aspectName=operation.get_aspect_name(),
         aspect=operation,
     ).as_workunit()
 
---FILE---
@@ -32,7 +32,6 @@
 def test_from_mcp_none_no_aspect():
     """Test that from_mcp returns None when aspect is missing"""
     mcp = MetadataChangeProposalWrapper(
-        entityType="chart",
         entityUrn="urn:li:chart:(test,test)",
         aspectName="chartInfo",
         changeType=ChangeTypeClass.UPSERT,
@@ -45,11 +44,8 @@ def test_from_mcp_none_no_aspect():
 def test_from_mcp_upsert():
     """Test creating an OpenApiRequest from an UPSERT MCP"""
     mcp = MetadataChangeProposalWrapper(
-        entityType="chart",
         entityUrn="urn:li:chart:(test,test)",
-        aspectName="chartInfo",
         aspect=CHART_INFO,
-        changeType=ChangeTypeClass.UPSERT,
     )
 
     request = OpenApiRequest.from_mcp(mcp, GMS_SERVER)
@@ -68,11 +64,8 @@ def test_from_mcp_upsert():
 def test_from_mcp_upsert_with_system_metadata():
     """Test creating an OpenApiRequest from an UPSERT MCP with system metadata"""
     mcp = MetadataChangeProposalWrapper(
-        entityType="chart",
         entityUrn="urn:li:chart:(test,test)",
-        aspectName="chartInfo",
         aspect=CHART_INFO,
-        changeType=ChangeTypeClass.UPSERT,
         systemMetadata=SystemMetadataClass(runId="test-run-id"),
     )
 
@@ -114,7 +107,6 @@ def test_from_mcp_upsert_without_wrapper():
 def test_from_mcp_delete():
     """Test creating an OpenApiRequest from a DELETE MCP"""
     mcp = MetadataChangeProposalWrapper(
-        entityType="chart",
         entityUrn="urn:li:chart:(test,test)",
         aspectName="chartInfo",
         changeType=ChangeTypeClass.DELETE,
@@ -193,11 +185,8 @@ def test_upsert_incompatible_content_type():
 def test_from_mcp_async_flag():
     """Test creating an OpenApiRequest with async/sync"""
     mcp = MetadataChangeProposalWrapper(
-        entityType="chart",
         entityUrn="urn:li:chart:(test,test)",
-        aspectName="chartInfo",
         aspect=CHART_INFO,
-        changeType=ChangeTypeClass.UPSERT,
     )
 
     request = OpenApiRequest.from_mcp(mcp, GMS_SERVER, async_flag=True)
@@ -214,11 +203,8 @@ def test_from_mcp_async_flag():
 def test_from_mcp_search_sync_flag():
     """Test that search_sync_flag adds the appropriate header to the request only when async_flag is False"""
     mcp = MetadataChangeProposalWrapper(
-        entityType="chart",
         entityUrn="urn:li:chart:(test,test)",
-        aspectName="chartInfo",
         aspect=CHART_INFO,
-        changeType=ChangeTypeClass.UPSERT,
     )
 
     # Test with default values (async_flag=False, search_sync_flag=False)
@@ -290,7 +276,6 @@ def test_from_mcp_search_sync_flag():
 
     # Test with delete operation (headers don't apply)
     delete_mcp = MetadataChangeProposalWrapper(
-        entityType="chart",
         entityUrn="urn:li:chart:(test,test)",
         aspectName="chartInfo",
         changeType=ChangeTypeClass.DELETE,
---FILE---
@@ -97,7 +97,6 @@
 )
 from datahub.testing import mce_helpers
 from datahub.utilities.urns.dataset_urn import DatasetUrn
-from datahub.utilities.urns.urn import Urn
 
 
 def make_generic_dataset(
@@ -134,9 +133,6 @@ def make_generic_container_mcp(
         aspect = models.StatusClass(removed=False)
     return MetadataChangeProposalWrapper(
         entityUrn=entity_urn,
-        entityType=Urn.from_string(entity_urn).entity_type,
-        aspectName=aspect_name,
-        changeType="UPSERT",
         aspect=aspect,
     )
 
---FILE---
@@ -12,7 +12,6 @@
 from datahub.metadata.com.linkedin.pegasus2avro.mxe import SystemMetadata
 from datahub.metadata.schema_classes import (
     AuditStampClass,
-    ChangeTypeClass,
     DataFlowInfoClass,
     DataJobInfoClass,
     DataJobInputOutputClass,
@@ -24,14 +23,6 @@
     SchemaMetadataClass,
     UpstreamClass,
 )
-from tests.setup.lineage.constants import (
-    DATA_FLOW_ENTITY_TYPE,
-    DATA_FLOW_INFO_ASPECT_NAME,
-    DATA_JOB_ENTITY_TYPE,
-    DATA_JOB_INFO_ASPECT_NAME,
-    DATA_JOB_INPUT_OUTPUT_ASPECT_NAME,
-    DATASET_ENTITY_TYPE,
-)
 from tests.setup.lineage.helper_classes import Dataset, Pipeline
 
 

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Diffs consistently remove redundant MetadataChangeProposalWrapper parameters and add a summary doc, matching the refactor description with no new logic.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Changes simplify wrappers and helper signatures across ingestion sources as described, without introducing behavior beyond cleanup.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both views find the PR’s explanation accurate for a purely structural simplification of MetadataChangeProposalWrapper usage.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
