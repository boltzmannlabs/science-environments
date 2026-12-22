"""Negative tests for scripts/verify_archived_run.py.

Each test copies the environment into a temporary directory, shrinks the large
SDF artifact (with its provenance entry updated so the copy stays internally
consistent), corrupts exactly one aspect, and asserts the verifier exits
non-zero with a clear FAIL message. The pristine repository tree is never
modified.

Note: the repository review convention also asks for endpoint-status validation
tests; this run has no persistence-endpoint status fields, so the analogous
structured-record validation (evaluation.json classification/regression bounds)
is covered instead.
"""

import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path

ENVIRONMENT = Path(__file__).resolve().parents[1]
RESULTS = ENVIRONMENT / "results/TASK-001/RUN-001"


def _shrink_sdf(tree):
    """Replace the 24 MB SDF artifact with a small placeholder, keeping the
    provenance entry internally consistent so hash checks still pass."""
    result = tree / "results/TASK-001/RUN-001"
    provenance_path = result / "provenance.json"
    provenance = json.loads(provenance_path.read_text())
    for entry in provenance["artifacts"]:
        if entry["original_filename"] == "generated_molecules.sdf":
            data = b"placeholder\n"
            entry["sha256"] = hashlib.sha256(data).hexdigest()
            entry["bytes"] = len(data)
            entry["artifact_id"] = "sha256-" + entry["sha256"][:16]
            components = (entry["artifact_id"], entry["tool"], entry["timestamp_utc"],
                          entry["run_reference"], entry["model_identifier"],
                          entry["filename_parameters"])
            stored = "_".join(components) + ".sdf"
            (result / entry["path"]).unlink()
            new_path = result / "artifacts" / stored
            new_path.write_bytes(data)
            entry["path"] = f"artifacts/{stored}"
            entry["stored_filename"] = stored
    provenance_path.write_text(json.dumps(provenance, indent=2))


def _corrupted_tree(tmp_path, mutate):
    """Copy the environment into tmp_path, apply mutate(tree), return tree root."""
    tree = tmp_path / "environment"
    shutil.copytree(ENVIRONMENT, tree)
    _shrink_sdf(tree)
    mutate(tree)
    return tree


def _artifact_path(tree, original_filename):
    provenance = json.loads((tree / "results/TASK-001/RUN-001/provenance.json").read_text())
    entry = next(a for a in provenance["artifacts"] if a["original_filename"] == original_filename)
    return tree / "results/TASK-001/RUN-001" / entry["path"]


def _run_verifier(tree):
    return subprocess.run([sys.executable, str(tree / "scripts/verify_archived_run.py")],
                          capture_output=True, text=True)


def test_baseline_passes(tmp_path):
    tree = _corrupted_tree(tmp_path, lambda _: None)
    result = _run_verifier(tree)
    assert result.returncode == 0, result.stdout + result.stderr
    assert result.stdout.startswith("OK:"), result.stdout


def test_corrupted_artifact_hash_fails(tmp_path):
    def mutate(tree):
        artifact = _artifact_path(tree, "scaffold_split_validation.json")
        artifact.write_bytes(artifact.read_bytes() + b"corruption")

    tree = _corrupted_tree(tmp_path, mutate)
    result = _run_verifier(tree)
    assert result.returncode != 0
    assert "FAIL" in (result.stdout + result.stderr)


def test_missing_artifact_file_fails(tmp_path):
    def mutate(tree):
        _artifact_path(tree, "final_candidate_ranking.csv").unlink()

    tree = _corrupted_tree(tmp_path, mutate)
    result = _run_verifier(tree)
    assert result.returncode != 0
    assert "FAIL" in (result.stdout + result.stderr)


def test_inconsistent_task_id_fails(tmp_path):
    def mutate(tree):
        path = tree / "results/TASK-001/RUN-001/provenance.json"
        provenance = json.loads(path.read_text())
        provenance["task_id"] = "TASK-999"
        path.write_text(json.dumps(provenance, indent=2))

    tree = _corrupted_tree(tmp_path, mutate)
    result = _run_verifier(tree)
    assert result.returncode != 0
    assert "FAIL" in (result.stdout + result.stderr)


def test_inconsistent_run_id_fails(tmp_path):
    def mutate(tree):
        path = tree / "runs/TASK-001/RUN-001/run.json"
        run = json.loads(path.read_text())
        run["run_id"] = "RUN-999"
        path.write_text(json.dumps(run, indent=2))

    tree = _corrupted_tree(tmp_path, mutate)
    result = _run_verifier(tree)
    assert result.returncode != 0
    assert "FAIL" in (result.stdout + result.stderr)


def test_incorrect_artifact_mapping_fails(tmp_path):
    def mutate(tree):
        path = tree / "results/TASK-001/RUN-001/provenance.json"
        provenance = json.loads(path.read_text())
        ranking = next(a for a in provenance["artifacts"]
                       if a["original_filename"] == "final_candidate_ranking.csv")
        other = next(a for a in provenance["artifacts"]
                     if a["original_filename"] == "novelty_expanded.json")
        ranking["path"] = other["path"]  # mapping now points at the wrong file
        path.write_text(json.dumps(provenance, indent=2))

    tree = _corrupted_tree(tmp_path, mutate)
    result = _run_verifier(tree)
    assert result.returncode != 0
    assert "FAIL" in (result.stdout + result.stderr)


def test_invalid_evaluation_classification_fails(tmp_path):
    def mutate(tree):
        path = tree / "results/TASK-001/RUN-001/evaluation.json"
        evaluation = json.loads(path.read_text())
        evaluation["workflow_execution"]["classification"] = 2
        path.write_text(json.dumps(evaluation, indent=2))

    tree = _corrupted_tree(tmp_path, mutate)
    result = _run_verifier(tree)
    assert result.returncode != 0
    assert "FAIL" in (result.stdout + result.stderr)


def test_invalid_evaluation_regression_fails(tmp_path):
    def mutate(tree):
        path = tree / "results/TASK-001/RUN-001/evaluation.json"
        evaluation = json.loads(path.read_text())
        evaluation["outcome"]["regression"] = 11.0
        path.write_text(json.dumps(evaluation, indent=2))

    tree = _corrupted_tree(tmp_path, mutate)
    result = _run_verifier(tree)
    assert result.returncode != 0
    assert "FAIL" in (result.stdout + result.stderr)


def test_config_hash_mismatch_fails(tmp_path):
    def mutate(tree):
        config = tree / "config/tasks/TASK-001.json"
        config.write_text(config.read_text() + "\n")

    tree = _corrupted_tree(tmp_path, mutate)
    result = _run_verifier(tree)
    assert result.returncode != 0
    assert "FAIL" in (result.stdout + result.stderr)


def test_require_external_datasets_fails_when_unavailable(tmp_path):
    tree = _corrupted_tree(tmp_path, lambda _: None)
    result = subprocess.run(
        [sys.executable, str(tree / "scripts/verify_archived_run.py"), "--require-external-datasets"],
        capture_output=True, text=True,
    )
    assert result.returncode != 0
    assert "FAIL" in (result.stdout + result.stderr)
    assert "unavailable" in (result.stdout + result.stderr)


def test_underscore_in_parameters_fails(tmp_path):
    def mutate(tree):
        path = tree / "results/TASK-001/RUN-001/provenance.json"
        provenance = json.loads(path.read_text())
        provenance["artifacts"][0]["filename_parameters"] = "bad_underscore_param"
        path.write_text(json.dumps(provenance, indent=2))

    tree = _corrupted_tree(tmp_path, mutate)
    result = _run_verifier(tree)
    assert result.returncode != 0
    assert "FAIL" in (result.stdout + result.stderr)
