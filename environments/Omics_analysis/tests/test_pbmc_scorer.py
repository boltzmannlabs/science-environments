"""Contract checks for the repaired historical PBMC scorer.

These tests exercise the scorer's module wiring, path handling and failure
behaviour on tiny synthetic fixtures. They are archive plumbing checks, not a
scientific re-evaluation: no historical analysis output is rescored here.

Requires numpy and pandas, which the scorer imports; the class is skipped when
either is missing. The module has no other third-party dependency.
"""
from __future__ import annotations

import contextlib
import importlib.util
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
from types import ModuleType
from typing import Any
import unittest
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
# Loading the scorer must not leave compiled bytecode in the archive.
sys.dont_write_bytecode = True
SCRIPT = ROOT / "benchmark/evaluation/pbmc3k_benchmark/score.py"
SCORER_DEPENDENCIES = ("numpy", "pandas")
MISSING_DEPENDENCIES = tuple(
    name for name in SCORER_DEPENDENCIES if importlib.util.find_spec(name) is None
)


def load_scorer() -> ModuleType:
    spec = importlib.util.spec_from_file_location("omics_pbmc_score", SCRIPT)
    assert spec is not None and spec.loader is not None, f"cannot load {SCRIPT}"
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def fixture(root: Path, modern: bool = True) -> tuple[str, Path, Path]:
    task = "01_pbmc3k_qc_filtering"
    definition = root / "benchmark/definitions" / task if modern else root / "benchmark" / task
    reference = root / "benchmark/reference_data" / task if modern else definition
    output = root / "results" / task / "run_1"
    for directory in (definition, reference, output):
        directory.mkdir(parents=True, exist_ok=True)
    counts = {"input_cells": 2, "qc_passing_cells": 1, "retained_cells": 1,
              "doublets_removed": 0, "genes_after_filter": 10}
    params = {key: {"mode": "exact", "value": value} for key, value in counts.items()}
    params.update(required_file="cell_qc.csv", excluded_f1_full_credit=1)
    spec = {"graders": [{"name": "qc", "params": params, "weight": 1}]}
    (definition / "task_spec.json").write_text(json.dumps(spec))
    (reference / "qc_reference.csv").write_text("cell_id,cell_status\na,retained\nb,excluded\n")
    (output / "cell_qc.csv").write_text(
        "cell_id,status,exclusion_reason\na,retained,\nb,excluded,low_quality\n")
    (output / "run_manifest.json").write_text(json.dumps({
        "input_cells": 2, "qc_passing_cells": 1, "retained_cells": 1,
        "doublets_removed": 0, "retained_genes": 10}))
    return task, definition, output


@unittest.skipUnless(
    not MISSING_DEPENDENCIES,
    f"scorer requires {', '.join(MISSING_DEPENDENCIES or SCORER_DEPENDENCIES)}",
)
class ScorerContractTests(unittest.TestCase):
    def test_grader_modules_have_correct_responsibilities(self):
        scorer = load_scorer()
        expected = {"qc": "QC / filtering", "normalization": "Normalization / HVG",
                    "clustering": "Clustering grader", "annotation": "Annotation grader",
                    "markers": "Marker-gene grader"}
        for name, description in expected.items():
            self.assertIn(description, sys.modules[scorer.GRADERS[name].__module__].__doc__)

    def test_new_layout_scores_fixture_using_separate_references(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            task, _, output = fixture(root)
            result = load_scorer().score_task(task, output, root / "benchmark")
            self.assertEqual(result["overall"], 1)
            self.assertEqual(result["weight_scored"], 1)

    def test_legacy_flat_reference_layout_still_works(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            task, _, output = fixture(root, modern=False)
            self.assertEqual(load_scorer().score_task(task, output, root / "benchmark")["overall"], 1)

    def test_legacy_uppercase_slug_resolves_lowercase_directory(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            task, definition, output = fixture(root)
            legacy = "04_3KPBMC_celltype_annotation"
            definition.rename(definition.with_name(legacy.lower()))
            reference = root / "benchmark/reference_data" / task
            reference.rename(reference.with_name(legacy.lower()))
            result = load_scorer().score_task(legacy, output, root / "benchmark")
            self.assertEqual(result["task_id"], legacy)

    def test_missing_historical_report_grader_fails_explicitly(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            task, definition, output = fixture(root)
            spec = {"graders": [{"name": "report", "params": {}, "weight": 1}]}
            (definition / "task_spec.json").write_text(json.dumps(spec))
            with self.assertRaisesRegex(RuntimeError, "historical report grader.*unavailable"):
                load_scorer().score_task(task, output, root / "benchmark")

    def test_unknown_task_is_actionable(self):
        with tempfile.TemporaryDirectory() as directory:
            with self.assertRaisesRegex(SystemExit, "Reference files"):
                load_scorer().score_task("missing", directory, directory)

    def test_task_id_cannot_escape_benchmark_directory(self):
        for task in ("../escape", "/absolute", "", "has space", "task\\escape"):
            with self.subTest(task=task), self.assertRaises(ValueError):
                load_scorer().score_task(task, ROOT, ROOT)

    def test_cli_help_imports_and_documents_benchmark_root(self):
        process = subprocess.run([sys.executable, str(SCRIPT), "--help"],
                                 env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"},
                                 capture_output=True, text=True)
        self.assertEqual(process.returncode, 0, process.stderr)
        self.assertIn("benchmark root", process.stdout)

    def test_cli_writes_a_new_fixture_evaluation(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            task, _, output = fixture(root)
            destination = root / "new_evaluation.json"
            argv = [str(SCRIPT), task, str(output), "--bench-dir", str(root / "benchmark"),
                    "--out", str(destination)]
            with patch.object(sys, "argv", argv), contextlib.redirect_stdout(io.StringIO()) as printed:
                load_scorer().main()
            self.assertEqual(json.loads(destination.read_text())["overall"], 1)
            self.assertIn("OVERALL", printed.getvalue())

    def test_unavailable_optional_artifacts_report_unscored_weight(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            task, definition, output = fixture(root)
            (output / "cell_qc.csv").unlink()
            (output / "run_manifest.json").unlink()
            spec = {"graders": [{"name": "normalization", "weight": 1,
                                  "params": {"h5ad_names": [], "required_file": None}}]}
            (definition / "task_spec.json").write_text(json.dumps(spec))
            scorer = load_scorer()
            result = scorer.score_task(task, output, root / "benchmark")
            self.assertEqual(result["weight_scored"], 0)
            self.assertIsNone(result["sections"]["normalization"])
            argv = [str(SCRIPT), task, str(output), "--bench-dir", str(root / "benchmark")]
            with patch.object(sys, "argv", argv), contextlib.redirect_stdout(io.StringIO()) as printed:
                scorer.main()
            self.assertIn("not scored", printed.getvalue())


if __name__ == "__main__":
    unittest.main()
