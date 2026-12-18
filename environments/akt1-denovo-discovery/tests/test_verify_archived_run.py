"""pytest wrapper for scripts/verify_archived_run.py."""

import importlib.util
import subprocess
import sys
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "verify_archived_run.py"


def _load_module():
    spec = importlib.util.spec_from_file_location("verify_archived_run", SCRIPT)
    assert spec is not None and spec.loader is not None, "cannot load verify_archived_run.py"
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_check_raises_on_false():
    module = _load_module()
    try:
        module.check(False, "expected failure")
    except SystemExit as exc:
        assert "FAIL: expected failure" in str(exc)
    else:
        raise AssertionError("check(False, ...) must raise SystemExit")


def test_check_passes_on_true():
    module = _load_module()
    module.check(True, "must not raise")


def test_verify_archived_run_passes():
    result = subprocess.run([sys.executable, str(SCRIPT)], capture_output=True, text=True)
    assert result.returncode == 0, f"stdout:\n{result.stdout}\nstderr:\n{result.stderr}"
    assert result.stdout.startswith("OK:"), result.stdout
