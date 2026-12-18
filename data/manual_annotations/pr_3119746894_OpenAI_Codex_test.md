# PR Annotation: 3119746894

## 📊 PR Metadata

- **PR ID:** 3119746894
- **PR Number:** #1571
- **Agent:** OpenAI Codex
- **Task Type:** Test
- **GitHub URL:** https://github.com/MontrealAI/AGI-Alpha-Agent-v0/pull/1571

## 📈 Code Change Statistics

- **Files Changed:** 1
  - Source files: 0
  - Test files: 1
  - Doc files: 0
  - Config files: 0
- **Lines:** +41 / -0 (total churn: 41)
- **File types:** .py:1

---

## 📝 PR Title

```
[alpha_factory] stub MuZero demo test
```

## 📄 PR Description (Body)

```
## Summary
- add a test verifying `run_muzero_demo.sh` calls Docker Compose

## Testing
- `python check_env.py --auto-install`
- `pytest -q tests/test_run_muzero_demo.py`
- `pre-commit run --files tests/test_run_muzero_demo.py` *(fails: KeyboardInterrupt)*

------
https://chatgpt.com/codex/tasks/task_e_68410fb72ebc8333b14eac89a46a5a18
```

---

## 📁 Files Changed

tests/test_run_muzero_demo.py

---

## 🔧 Code Patches (Full Diffs)

@@ -0,0 +1,41 @@
+# SPDX-License-Identifier: Apache-2.0
+"""Test that the MuZero demo script invokes Docker Compose."""
+
+from __future__ import annotations
+
+import os
+import shutil
+import socket
+import subprocess
+from pathlib import Path
+
+import pytest
+
+
+def test_run_muzero_demo_invokes_docker(tmp_path: Path) -> None:
+    repo_root = Path(__file__).resolve().parents[1]
+    src = repo_root / "alpha_factory_v1"
+    dst = tmp_path / "alpha_factory_v1"
+    shutil.copytree(src, dst)
+
+    script = dst / "demos" / "muzero_planning" / "run_muzero_demo.sh"
+    log_file = tmp_path / "docker.log"
+    bin_dir = tmp_path / "bin"
+    bin_dir.mkdir()
+    docker_stub = bin_dir / "docker"
+    docker_stub.write_text(
+        f"#!/usr/bin/env bash\necho \"$@\" >> '{log_file}'\nexit 0\n"
+    )
+    docker_stub.chmod(0o755)
+
+    with socket.socket() as s:
+        s.bind(("localhost", 0))
+        port = s.getsockname()[1]
+
+    env = os.environ.copy()
+    env.update({"PATH": f"{bin_dir}:{env.get('PATH', '')}", "HOST_PORT": str(port)})
+
+    subprocess.run(["bash", str(script)], check=True, env=env)
+
+    assert log_file.read_text(), "Docker stub was not invoked"
+    assert "compose" in log_file.read_text()

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR message accurately describes adding a test that verifies the MuZero demo script invokes Docker Compose, which matches the test implementation.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Code implements exactly what's described: a test that stubs docker, runs the script, and verifies compose is called, matching the PR description.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR message accurately describes the test that verifies Docker Compose invocation.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
