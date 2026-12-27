# PR Annotation: 3217407679

## 📊 PR Metadata

- **PR ID:** 3217407679
- **PR Number:** #315
- **Agent:** OpenAI Codex
- **Task Type:** Bug Fix
- **GitHub URL:** https://github.com/APPFL/APPFL/pull/315

## 📈 Code Change Statistics

- **Files Changed:** 6
  - Source files: 3
  - Test files: 1
  - Doc files: 2
  - Config files: 0
- **Lines:** +7 / -7 (total churn: 14)
- **File types:** .py:6

---

## 📝 PR Title

```
Fix dataset path and noniid typo
```

## 📄 PR Description (Body)

```
## Summary
- fix dataset path for test MNIST dataset
- fix `dirichlet_noniid` typo across dataset helpers

## Testing
- `pytest -k serial tests/test_mnist.py -q` *(fails: ModuleNotFoundError: No module named 'torchvision')*

------
https://chatgpt.com/codex/tasks/task_e_686ef9cba57c832e8084a503b0c3ecf4
```

---

## 📁 Files Changed

docs/tutorials/examples/dr_metric/appfl_dr_metric_grpc/client/resources/mnist_dataset.py|docs/tutorials/examples/dr_metric/appfl_dr_metric_mpi/resources/mnist_dataset.py|examples/resources/dataset/cifar10_dataset.py|examples/resources/dataset/mnist_dataset.py|examples/resources/dataset/mnist_dataset_dr.py|tests/resources/dataset/mnist_dataset.py

---

## 🔧 Code Patches (Full Diffs)

@@ -46,7 +46,7 @@ def get_mnist(
         train_datasets = iid_partition(train_data_raw, num_clients)
     elif partition_strategy == "class_noniid":
         train_datasets = class_noniid_partition(train_data_raw, num_clients, **kwargs)
-    elif partition_strategy == "dirichlet_nomiid":
+    elif partition_strategy == "dirichlet_noniid":
         train_datasets = dirichlet_noniid_partition(
             train_data_raw, num_clients, **kwargs
         )
---FILE---
@@ -46,7 +46,7 @@ def get_mnist(
         train_datasets = iid_partition(train_data_raw, num_clients)
     elif partition_strategy == "class_noniid":
         train_datasets = class_noniid_partition(train_data_raw, num_clients, **kwargs)
-    elif partition_strategy == "dirichlet_nomiid":
+    elif partition_strategy == "dirichlet_noniid":
         train_datasets = dirichlet_noniid_partition(
             train_data_raw, num_clients, **kwargs
         )
---FILE---
@@ -46,7 +46,7 @@ def get_cifar10(
         train_datasets = iid_partition(train_data_raw, num_clients)
     elif partition_strategy == "class_noniid":
         train_datasets = class_noniid_partition(train_data_raw, num_clients, **kwargs)
-    elif partition_strategy == "dirichlet_nomiid":
+    elif partition_strategy == "dirichlet_noniid":
         train_datasets = dirichlet_noniid_partition(
             train_data_raw, num_clients, **kwargs
         )
---FILE---
@@ -46,7 +46,7 @@ def get_mnist(
         train_datasets = iid_partition(train_data_raw, num_clients)
     elif partition_strategy == "class_noniid":
         train_datasets = class_noniid_partition(train_data_raw, num_clients, **kwargs)
-    elif partition_strategy == "dirichlet_nomiid":
+    elif partition_strategy == "dirichlet_noniid":
         train_datasets = dirichlet_noniid_partition(
             train_data_raw, num_clients, **kwargs
         )
---FILE---
@@ -69,7 +69,7 @@ def get_mnist(
         train_datasets = class_noniid_partition_binary(
             train_data_raw, num_clients, **kwargs
         )
-    elif partition_strategy == "dirichlet_nomiid":
+    elif partition_strategy == "dirichlet_noniid":
         train_datasets = dirichlet_noniid_partition(
             train_data_raw, num_clients, **kwargs
         )
---FILE---
@@ -19,7 +19,7 @@ def get_mnist(
     :param client_id: the client id
     """
     # Get the download directory for dataset
-    dir = os.getcwd() + "_data"
+    dir = os.path.join(os.getcwd(), "_data")
 
     # Root download the data if not already available.
     test_data_raw = torchvision.datasets.MNIST(
@@ -46,7 +46,7 @@ def get_mnist(
         train_datasets = iid_partition(train_data_raw, num_clients)
     elif partition_strategy == "class_noniid":
         train_datasets = class_noniid_partition(train_data_raw, num_clients, **kwargs)
-    elif partition_strategy == "dirichlet_nomiid":
+    elif partition_strategy == "dirichlet_noniid":
         train_datasets = dirichlet_noniid_partition(
             train_data_raw, num_clients, **kwargs
         )

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Both described fixes are present in the code: the typo correction from `dirichlet_nomiid` to `dirichlet_noniid` appears in 6 files, and the dataset path fix using `os.path.join` is correctly implemented.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The code changes exactly match the PR description - fixing the typo across multiple dataset helper files and correcting the path concatenation to use proper path joining.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR description accurately reflects the code changes, with both the typo fix and path fix implemented as described.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
