"""Negative tests for scripts/verify_archived_run.py.

Each test corrupts one aspect of the archived run in a temporary copy and
asserts the verifier exits non-zero with a clear FAIL message. The pristine
repository tree is never modified.
"""

import csv
import json
import shutil
import subprocess
import sys
from pathlib import Path

ENVIRONMENT = Path(__file__).resolve().parents[1]
SCRIPT = ENVIRONMENT / "scripts/verify_archived_run.py"
RUN_JSON = ENVIRONMENT / "runs/TASK-001/RUN-20261214-001/run.json"
RESULTS = ENVIRONMENT / "results/TASK-001/RUN-20261214-001"


def _corrupted_tree(tmp_path, mutate):
    tree = tmp_path / "environment"
    shutil.copytree(ENVIRONMENT, tree)
    mutate(tree)
    return tree


def _artifact_path(tree, original_filename):
    provenance = json.loads((tree / "results/TASK-001/RUN-20261214-001/provenance.json").read_text())
    entry = next(a for a in provenance["artifacts"] if a["original_filename"] == original_filename)
    return tree / "results/TASK-001/RUN-20261214-001" / entry["path"]


def _run_verifier(tree):
    return subprocess.run(
        [sys.executable, str(tree / "scripts/verify_archived_run.py")],
        capture_output=True, text=True,
    )


def test_baseline_passes(tmp_path):
    tree = _corrupted_tree(tmp_path, lambda _: None)
    result = _run_verifier(tree)
    assert result.returncode == 0, result.stdout + result.stderr


def test_corrupted_artifact_hash_fails(tmp_path):
    def mutate(tree):
        artifact = _artifact_path(tree, "candidate_comparison.csv")
        artifact.write_bytes(artifact.read_bytes() + b"corruption")

    tree = _corrupted_tree(tmp_path, mutate)
    result = _run_verifier(tree)
    assert result.returncode != 0
    assert "FAIL" in (result.stdout + result.stderr)


def test_missing_artifact_file_fails(tmp_path):
    def mutate(tree):
        _artifact_path(tree, "candidate_comparison.csv").unlink()

    tree = _corrupted_tree(tmp_path, mutate)
    result = _run_verifier(tree)
    assert result.returncode != 0


def test_inconsistent_task_id_fails(tmp_path):
    def mutate(tree):
        run_path = tree / "runs/TASK-001/RUN-20261214-001/run.json"
        run = json.loads(run_path.read_text())
        run["task_id"] = "TASK-999"
        run_path.write_text(json.dumps(run))

    tree = _corrupted_tree(tmp_path, mutate)
    result = _run_verifier(tree)
    assert result.returncode != 0
    assert "task_id" in (result.stdout + result.stderr)


def test_inconsistent_run_id_fails(tmp_path):
    def mutate(tree):
        run_path = tree / "runs/TASK-001/RUN-20261214-001/run.json"
        run = json.loads(run_path.read_text())
        run["run_id"] = "RUN-99999999-999"
        run_path.write_text(json.dumps(run))

    tree = _corrupted_tree(tmp_path, mutate)
    result = _run_verifier(tree)
    assert result.returncode != 0
    assert "run_id" in (result.stdout + result.stderr)


def test_incorrect_artifact_mapping_fails(tmp_path):
    def mutate(tree):
        provenance_path = tree / "results/TASK-001/RUN-20261214-001/provenance.json"
        provenance = json.loads(provenance_path.read_text())
        provenance["artifacts"][0]["path"] = provenance["artifacts"][1]["path"]
        provenance_path.write_text(json.dumps(provenance, indent=2))

    tree = _corrupted_tree(tmp_path, mutate)
    result = _run_verifier(tree)
    assert result.returncode != 0


def test_invalid_evaluation_status_fails(tmp_path):
    def mutate(tree):
        eval_path = tree / "results/TASK-001/RUN-20261214-001/evaluation.json"
        evaluation = json.loads(eval_path.read_text())
        evaluation["evaluation_status"] = "invalid_status"
        eval_path.write_text(json.dumps(evaluation))

    tree = _corrupted_tree(tmp_path, mutate)
    result = _run_verifier(tree)
    assert result.returncode != 0
    assert "FAIL" in (result.stdout + result.stderr)


def test_invalid_evaluation_classification_fails(tmp_path):
    def mutate(tree):
        eval_path = tree / "results/TASK-001/RUN-20261214-001/evaluation.json"
        evaluation = json.loads(eval_path.read_text())
        evaluation["hypothesis_generation"]["classification"] = 5
        eval_path.write_text(json.dumps(evaluation))

    tree = _corrupted_tree(tmp_path, mutate)
    result = _run_verifier(tree)
    assert result.returncode != 0
    assert "FAIL" in (result.stdout + result.stderr)


def test_inconsistent_evaluation_task_id_fails(tmp_path):
    def mutate(tree):
        eval_path = tree / "results/TASK-001/RUN-20261214-001/evaluation.json"
        prov_path = tree / "results/TASK-001/RUN-20261214-001/provenance.json"
        evaluation = json.loads(eval_path.read_text())
        evaluation["task_id"] = "independent_alkali_metal_electrolyte_discovery"
        raw = json.dumps(evaluation, indent=2).encode()
        eval_path.write_bytes(raw)
        import hashlib
        prov = json.loads(prov_path.read_text())
        prov["evaluation_sha256"] = hashlib.sha256(raw).hexdigest()
        prov["evaluation_bytes"] = len(raw)
        prov_path.write_text(json.dumps(prov, indent=2))

    tree = _corrupted_tree(tmp_path, mutate)
    result = _run_verifier(tree)
    assert result.returncode != 0
    assert "task_id" in (result.stdout + result.stderr)


def test_inconsistent_evaluation_run_id_fails(tmp_path):
    def mutate(tree):
        eval_path = tree / "results/TASK-001/RUN-20261214-001/evaluation.json"
        prov_path = tree / "results/TASK-001/RUN-20261214-001/provenance.json"
        evaluation = json.loads(eval_path.read_text())
        evaluation["run_id"] = None
        raw = json.dumps(evaluation, indent=2).encode()
        eval_path.write_bytes(raw)
        import hashlib
        prov = json.loads(prov_path.read_text())
        prov["evaluation_sha256"] = hashlib.sha256(raw).hexdigest()
        prov["evaluation_bytes"] = len(raw)
        prov_path.write_text(json.dumps(prov, indent=2))

    tree = _corrupted_tree(tmp_path, mutate)
    result = _run_verifier(tree)
    assert result.returncode != 0
    assert "run_id" in (result.stdout + result.stderr)
