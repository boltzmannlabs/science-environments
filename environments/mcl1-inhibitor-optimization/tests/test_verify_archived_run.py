"""Negative tests for the archive verifier.

Each test copies the environment into a temporary directory, corrupts exactly one
aspect, and asserts the verifier exits non-zero with a clear FAIL message.
The verifier itself requires only the Python standard library; these tests
additionally require pytest.
"""

import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ENVIRONMENT = Path(__file__).resolve().parents[1]
VERIFIER = ENVIRONMENT / "scripts" / "verify_archived_run.py"


def run_verifier(root):
    return subprocess.run(
        [sys.executable, str(root / "scripts" / "verify_archived_run.py")],
        capture_output=True,
        text=True,
    )


def load_json(path):
    return json.loads(path.read_bytes())


def save_json(path, data):
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def copied_environment():
    tmp = tempfile.mkdtemp(prefix="mcl1-verify-test-")
    root = Path(tmp) / "mcl1-inhibitor-optimization"
    shutil.copytree(ENVIRONMENT, root, ignore=shutil.ignore_patterns("__pycache__", ".pytest_cache"))
    return root


def result_dir(root):
    return root / "results" / "TASK-001" / "RUN-001"


def assert_fails(output):
    combined = (output.stdout or "") + (output.stderr or "")
    assert output.returncode != 0, f"verifier unexpectedly succeeded:\n{combined}"
    assert "FAIL" in combined, f"verifier failed without a clear FAIL message:\n{combined}"


def test_verifier_passes_on_intact_archive():
    with tempfile.TemporaryDirectory(prefix="mcl1-verify-pass-") as tmp:
        root = Path(tmp) / "mcl1-inhibitor-optimization"
        shutil.copytree(ENVIRONMENT, root, ignore=shutil.ignore_patterns("__pycache__", ".pytest_cache"))
        output = run_verifier(root)
        combined = (output.stdout or "") + (output.stderr or "")
        assert output.returncode == 0, f"verifier failed on intact archive:\n{combined}"
        assert "PASS" in combined


def test_corrupted_artifact_hash_fails():
    with tempfile.TemporaryDirectory(prefix="mcl1-verify-hash-") as tmp:
        root = copied_environment_into(tmp)
        artifacts = sorted((result_dir(root) / "artifacts").iterdir())
        target = artifacts[0]
        target.write_bytes(target.read_bytes() + b"\n# corrupted\n")
        assert_fails(run_verifier(root))


def test_missing_artifact_file_fails():
    with tempfile.TemporaryDirectory(prefix="mcl1-verify-missing-") as tmp:
        root = copied_environment_into(tmp)
        artifacts = sorted((result_dir(root) / "artifacts").iterdir())
        artifacts[0].unlink()
        assert_fails(run_verifier(root))


def test_task_id_mismatch_fails():
    with tempfile.TemporaryDirectory(prefix="mcl1-verify-task-") as tmp:
        root = copied_environment_into(tmp)
        path = result_dir(root) / "evaluation.json"
        data = load_json(path)
        data["task_id"] = "TASK-999"
        save_json(path, data)
        assert_fails(run_verifier(root))


def test_run_id_mismatch_fails():
    with tempfile.TemporaryDirectory(prefix="mcl1-verify-run-") as tmp:
        root = copied_environment_into(tmp)
        path = result_dir(root) / "provenance.json"
        data = load_json(path)
        data["run_id"] = "RUN-999"
        save_json(path, data)
        assert_fails(run_verifier(root))


def test_incorrect_artifact_mapping_fails():
    with tempfile.TemporaryDirectory(prefix="mcl1-verify-map-") as tmp:
        root = copied_environment_into(tmp)
        path = result_dir(root) / "provenance.json"
        data = load_json(path)
        data["artifacts"][1]["original_filename"] = "wrong_name.md"
        save_json(path, data)
        assert_fails(run_verifier(root))


def test_artifact_path_swap_fails():
    with tempfile.TemporaryDirectory(prefix="mcl1-verify-swap-") as tmp:
        root = copied_environment_into(tmp)
        path = result_dir(root) / "provenance.json"
        data = load_json(path)
        data["artifacts"][1]["path"] = data["artifacts"][2]["path"]
        save_json(path, data)
        assert_fails(run_verifier(root))


def test_invalid_evaluation_classification_fails():
    with tempfile.TemporaryDirectory(prefix="mcl1-verify-class-") as tmp:
        root = copied_environment_into(tmp)
        path = result_dir(root) / "evaluation.json"
        data = load_json(path)
        data["outcome"]["classification"] = 2
        save_json(path, data)
        assert_fails(run_verifier(root))


def test_invalid_evaluation_regression_fails():
    with tempfile.TemporaryDirectory(prefix="mcl1-verify-reg-") as tmp:
        root = copied_environment_into(tmp)
        path = result_dir(root) / "evaluation.json"
        data = load_json(path)
        data["hypothesis_generation"]["regression"] = 11.0
        save_json(path, data)
        assert_fails(run_verifier(root))


def test_incomplete_evaluation_record_fails():
    with tempfile.TemporaryDirectory(prefix="mcl1-verify-stage-") as tmp:
        root = copied_environment_into(tmp)
        path = result_dir(root) / "evaluation.json"
        data = load_json(path)
        del data["workflow_execution"]
        save_json(path, data)
        assert_fails(run_verifier(root))


def test_invalid_historical_metadata_status_fails():
    with tempfile.TemporaryDirectory(prefix="mcl1-verify-hist-") as tmp:
        root = copied_environment_into(tmp)
        path = root / "runs" / "TASK-001" / "RUN-001" / "run.json"
        data = load_json(path)
        data["historical_execution_metadata"]["started_at"]["status"] = "reconstructed"
        save_json(path, data)
        assert_fails(run_verifier(root))


def test_missing_historical_metadata_reason_fails():
    with tempfile.TemporaryDirectory(prefix="mcl1-verify-reason-") as tmp:
        root = copied_environment_into(tmp)
        path = root / "runs" / "TASK-001" / "RUN-001" / "run.json"
        data = load_json(path)
        data["historical_execution_metadata"]["completed_at"]["reason"] = ""
        save_json(path, data)
        assert_fails(run_verifier(root))


def test_blank_unavailable_metadata_fails():
    with tempfile.TemporaryDirectory(prefix="mcl1-verify-blank-") as tmp:
        root = copied_environment_into(tmp)
        path = root / "runs" / "TASK-001" / "RUN-001" / "run.json"
        data = load_json(path)
        data["code_commit"] = "deadbeef"
        save_json(path, data)
        assert_fails(run_verifier(root))


def test_configuration_hash_mismatch_fails():
    with tempfile.TemporaryDirectory(prefix="mcl1-verify-cfg-") as tmp:
        root = copied_environment_into(tmp)
        path = root / "config" / "tasks" / "TASK-001.json"
        data = load_json(path)
        data["config_version"] = 2
        save_json(path, data)
        assert_fails(run_verifier(root))


def test_configuration_not_labeled_reconstructed_fails():
    with tempfile.TemporaryDirectory(prefix="mcl1-verify-kind-") as tmp:
        root = copied_environment_into(tmp)
        config_path = root / "config" / "tasks" / "TASK-001.json"
        data = load_json(config_path)
        data["configuration_kind"] = "original_runtime_configuration"
        save_json(config_path, data)
        # Keep the stored hash consistent so only the labeling check fires.
        import hashlib
        run_path = root / "runs" / "TASK-001" / "RUN-001" / "run.json"
        run_data = load_json(run_path)
        run_data["reconstructed_task_config_sha256"] = hashlib.sha256(config_path.read_bytes()).hexdigest()
        save_json(run_path, run_data)
        assert_fails(run_verifier(root))


def test_evaluation_record_reference_fails():
    with tempfile.TemporaryDirectory(prefix="mcl1-verify-evalref-") as tmp:
        root = copied_environment_into(tmp)
        path = result_dir(root) / "provenance.json"
        data = load_json(path)
        data["evaluation_record"] = "benchmark-review.md"
        save_json(path, data)
        assert_fails(run_verifier(root))


def copied_environment_into(tmp):
    root = Path(tmp) / "mcl1-inhibitor-optimization"
    shutil.copytree(ENVIRONMENT, root, ignore=shutil.ignore_patterns("__pycache__", ".pytest_cache"))
    return root
