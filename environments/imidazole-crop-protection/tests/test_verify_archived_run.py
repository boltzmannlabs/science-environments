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
RUN_JSON = ENVIRONMENT / "runs/TASK-001/RUN-20261126-001/run.json"
RESULTS = ENVIRONMENT / "results/TASK-001/RUN-20261126-001"


def _corrupted_tree(tmp_path, mutate):
    """Copy the environment into tmp_path, apply mutate(tree), return tree root."""
    tree = tmp_path / "environment"
    shutil.copytree(ENVIRONMENT, tree)
    mutate(tree)
    return tree


def _artifact_path(tree, original_filename):
    provenance = json.loads((tree / "results/TASK-001/RUN-20261126-001/provenance.json").read_text())
    entry = next(a for a in provenance["artifacts"] if a["original_filename"] == original_filename)
    return tree / "results/TASK-001/RUN-20261126-001" / entry["path"]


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
        artifact = _artifact_path(tree, "compound_screening.csv")
        artifact.write_bytes(artifact.read_bytes() + b"corruption")

    tree = _corrupted_tree(tmp_path, mutate)
    result = _run_verifier(tree)
    assert result.returncode != 0
    assert "FAIL" in (result.stdout + result.stderr)


def test_missing_artifact_file_fails(tmp_path):
    def mutate(tree):
        _artifact_path(tree, "compound_screening.csv").unlink()

    tree = _corrupted_tree(tmp_path, mutate)
    result = _run_verifier(tree)
    assert result.returncode != 0


def test_inconsistent_task_id_fails(tmp_path):
    def mutate(tree):
        run_path = tree / "runs/TASK-001/RUN-20261126-001/run.json"
        run = json.loads(run_path.read_text())
        run["task_id"] = "TASK-999"
        run_path.write_text(json.dumps(run))

    tree = _corrupted_tree(tmp_path, mutate)
    result = _run_verifier(tree)
    assert result.returncode != 0
    assert "task_id" in (result.stdout + result.stderr)


def test_inconsistent_run_id_fails(tmp_path):
    def mutate(tree):
        run_path = tree / "runs/TASK-001/RUN-20261126-001/run.json"
        run = json.loads(run_path.read_text())
        run["run_id"] = "RUN-99999999-999"
        run_path.write_text(json.dumps(run))

    tree = _corrupted_tree(tmp_path, mutate)
    result = _run_verifier(tree)
    assert result.returncode != 0
    assert "run_id" in (result.stdout + result.stderr)


def test_incorrect_artifact_mapping_fails(tmp_path):
    def mutate(tree):
        provenance_path = tree / "results/TASK-001/RUN-20261126-001/provenance.json"
        provenance = json.loads(provenance_path.read_text())
        # Point the first artifact's stored path at the second artifact's file:
        # filename/hash checks must then fail because contents no longer match.
        provenance["artifacts"][0]["path"] = provenance["artifacts"][1]["path"]
        provenance_path.write_text(json.dumps(provenance, indent=2))

    tree = _corrupted_tree(tmp_path, mutate)
    result = _run_verifier(tree)
    assert result.returncode != 0


def test_invalid_endpoint_status_fails(tmp_path):
    def mutate(tree):
        env_path = _artifact_path(tree, "environmental_assessment.csv")
        with env_path.open(newline="", encoding="utf-8") as stream:
            reader = csv.DictReader(stream)
            fieldnames = list(reader.fieldnames or [])
            rows = list(reader)
        # Corrupt: set an unexecuted endpoint's query_status to a bogus value
        for row in rows:
            if row["endpoint"] == "water_half_life" and row["query_status"] == "no_compatible_executed_model":
                row["query_status"] = "bogus_status"
                break
        with env_path.open("w", newline="", encoding="utf-8") as stream:
            writer = csv.DictWriter(stream, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(rows)

    tree = _corrupted_tree(tmp_path, mutate)
    result = _run_verifier(tree)
    assert result.returncode != 0
    assert "FAIL" in (result.stdout + result.stderr)
