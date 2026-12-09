"""Schema, parity, traceability, and negative tests for monoclonal antibody design evaluations."""

from __future__ import annotations

import importlib.util
import json
import shutil
import tempfile
import unittest
from pathlib import Path

ENV_ROOT = Path(__file__).resolve().parents[1]
VALIDATOR_PATH = ENV_ROOT / "scripts" / "validate_evaluations.py"
SCHEMA_PATH = ENV_ROOT / "config" / "schemas" / "evaluation.schema.json"

spec = importlib.util.spec_from_file_location("validate_evaluations", VALIDATOR_PATH)
assert spec is not None and spec.loader is not None
validate_evaluations = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validate_evaluations)


def _valid_eval_record(
    task_id: str = "TASK-001",
    run_id: str = "run_001_test",
    status: str = "completed",
    overrides: dict | None = None,
) -> dict:
    rec = {
        "task_id": task_id,
        "run_id": run_id,
        "evaluation_status": status,
        "hypothesis_generation": {"classification": 1, "regression": 8.0},
        "workflow_planning": {"classification": 1, "regression": 8.5},
        "workflow_execution": {"classification": 1, "regression": 7.5},
        "outcome": {"classification": 0, "regression": 5.0},
    }
    if overrides:
        rec.update(overrides)
    return rec


def _make_report_text(eval_rec: dict, include_justifications: bool = True, broken_link: bool = False) -> str:
    stages = [
        ("hypothesis_generation", "1. Hypothesis generation"),
        ("workflow_planning", "2. Workflow planning"),
        ("workflow_execution", "3. Workflow execution"),
        ("outcome", "4. Outcome"),
    ]
    lines = [
        f"# Evaluation report — {eval_rec['task_id']} / {eval_rec['run_id']}",
        "",
        "- **Evaluation method:** `AI`",
        "- **Evaluator:** `Nagajyothi12345`",
        f"- **Evaluation status:** `{eval_rec['evaluation_status']}`",
        "",
    ]
    for skey, title in stages:
        c = eval_rec[skey]["classification"]
        r = eval_rec[skey]["regression"]
        snippet = validate_evaluations.format_stage_score_snippet(c, r)
        lines.append(f"## {title} ({snippet})")
        lines.append("")
        if include_justifications:
            lines.append("**Score justification:** Grounded in archived run artifacts.")
        lines.append("**Evidence & limitations:** Cited: [result package report](REPORT.md). Limitations: None.")
        lines.append("")
    if broken_link:
        lines.append("- [Missing file](does_not_exist.md)")
    return "\n".join(lines) + "\n"


def _build_fixture_env(
    root: Path,
    eval_rec: dict,
    include_report: bool = True,
    include_justifications: bool = True,
    broken_link: bool = False,
    dir_task_id: str = "TASK-001",
    dir_run_id: str = "run_001_test",
) -> Path:
    (root / "config" / "schemas").mkdir(parents=True, exist_ok=True)
    shutil.copy2(SCHEMA_PATH, root / "config" / "schemas" / "evaluation.schema.json")

    cfg_dir = root / "config" / "tasks" / dir_task_id
    run_dir = root / "runs" / dir_task_id / dir_run_id
    res_dir = root / "results" / dir_task_id / dir_run_id
    cfg_dir.mkdir(parents=True, exist_ok=True)
    run_dir.mkdir(parents=True, exist_ok=True)
    res_dir.mkdir(parents=True, exist_ok=True)

    (cfg_dir / f"{dir_run_id}.json").write_text(
        json.dumps({"task_id": dir_task_id, "run_id": dir_run_id}) + "\n", encoding="utf-8"
    )
    (res_dir / "REPORT.md").write_text("# Report\n", encoding="utf-8")
    (res_dir / "provenance.json").write_text(
        json.dumps({"task_id": dir_task_id, "run_id": dir_run_id, "execution_status": "partial"}) + "\n",
        encoding="utf-8",
    )
    (res_dir / "evaluation.json").write_text(json.dumps(eval_rec, indent=2) + "\n", encoding="utf-8")
    if include_report:
        (res_dir / "evaluation_report.md").write_text(
            _make_report_text(eval_rec, include_justifications=include_justifications, broken_link=broken_link),
            encoding="utf-8",
        )
    return root


class TestMonoclonalAntibodyEvaluations(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.js_validator = validate_evaluations.load_schema_validator(SCHEMA_PATH)

    def test_all_evaluations_schema_parity_and_traceability(self) -> None:
        summary = validate_evaluations.validate_environment(ENV_ROOT)
        self.assertEqual(summary["errors"], [], msg="\n".join(summary["errors"][:20]))
        self.assertTrue(summary["jsonschema_mandatory"])
        self.assertEqual(summary["runs"], 118)
        self.assertEqual(summary["configs"], 118)
        self.assertEqual(summary["results"], 118)
        self.assertEqual(summary["evaluations_validated"], 118)
        self.assertEqual(summary["reports_validated"], 118)
        self.assertGreater(summary["evidence_links_verified"], 0)

    def test_null_regression_and_classification_in_partial_and_not_evaluated(self) -> None:
        partial_rec = _valid_eval_record(
            status="partial",
            overrides={"outcome": {"classification": None, "regression": None}},
        )
        with tempfile.TemporaryDirectory() as tmp:
            env_dir = _build_fixture_env(Path(tmp), partial_rec)
            summary = validate_evaluations.validate_environment(env_dir)
            self.assertEqual(summary["errors"], [], msg=summary["errors"])

        not_eval_rec = _valid_eval_record(
            status="not_evaluated",
            overrides={
                "hypothesis_generation": {"classification": None, "regression": None},
                "workflow_planning": {"classification": None, "regression": None},
                "workflow_execution": {"classification": None, "regression": None},
                "outcome": {"classification": None, "regression": None},
            },
        )
        with tempfile.TemporaryDirectory() as tmp:
            env_dir = _build_fixture_env(Path(tmp), not_eval_rec)
            summary = validate_evaluations.validate_environment(env_dir)
            self.assertEqual(summary["errors"], [], msg=summary["errors"])

    def test_negative_invalid_classification_values(self) -> None:
        for bad_val in (2, -1, "1", True, 0.5):
            rec = _valid_eval_record(
                overrides={"hypothesis_generation": {"classification": bad_val, "regression": 7.0}}
            )
            errs = validate_evaluations.validate_record_schema(
                rec, "TASK-001", "run_001_test", "evaluation.json", self.js_validator
            )
            self.assertTrue(errs, msg=f"Expected error for classification={bad_val!r}")

    def test_negative_regression_outside_range(self) -> None:
        for bad_val in (-0.1, 10.5, "8.0", True):
            rec = _valid_eval_record(
                overrides={"workflow_planning": {"classification": 1, "regression": bad_val}}
            )
            errs = validate_evaluations.validate_record_schema(
                rec, "TASK-001", "run_001_test", "evaluation.json", self.js_validator
            )
            self.assertTrue(errs, msg=f"Expected error for regression={bad_val!r}")

    def test_negative_missing_stage_and_extra_subscore(self) -> None:
        missing_stage = _valid_eval_record()
        del missing_stage["outcome"]
        errs = validate_evaluations.validate_record_schema(
            missing_stage, "TASK-001", "run_001_test", "evaluation.json", self.js_validator
        )
        self.assertTrue(errs, msg="Expected error for missing outcome stage")

        extra_subscore = _valid_eval_record(
            overrides={"outcome": {"classification": 1, "regression": 8.0, "subscore": 9.0}}
        )
        errs2 = validate_evaluations.validate_record_schema(
            extra_subscore, "TASK-001", "run_001_test", "evaluation.json", self.js_validator
        )
        self.assertTrue(errs2, msg="Expected error for extra stage-level subscore")

    def test_negative_incorrect_task_and_run_ids(self) -> None:
        wrong_task = _valid_eval_record(task_id="TASK-999")
        errs_t = validate_evaluations.validate_record_schema(
            wrong_task, "TASK-001", "run_001_test", "evaluation.json", self.js_validator
        )
        self.assertTrue(any("task_id" in e for e in errs_t), msg=errs_t)

        wrong_run = _valid_eval_record(run_id="run_999_wrong")
        errs_r = validate_evaluations.validate_record_schema(
            wrong_run, "TASK-001", "run_001_test", "evaluation.json", self.js_validator
        )
        self.assertTrue(any("run_id" in e for e in errs_r), msg=errs_r)

    def test_negative_null_with_completed_status(self) -> None:
        bad_status = _valid_eval_record(
            status="completed",
            overrides={"outcome": {"classification": None, "regression": None}},
        )
        errs = validate_evaluations.validate_record_schema(
            bad_status, "TASK-001", "run_001_test", "evaluation.json", self.js_validator
        )
        self.assertTrue(any("evaluation_status" in e for e in errs), msg=errs)

    def test_negative_missing_justifications_missing_report_and_broken_link(self) -> None:
        rec = _valid_eval_record()

        with tempfile.TemporaryDirectory() as tmp:
            env_dir = _build_fixture_env(Path(tmp), rec, include_report=False)
            summary = validate_evaluations.validate_environment(env_dir)
            self.assertTrue(
                any("missing required file evaluation_report.md" in e for e in summary["errors"]),
                msg=summary["errors"],
            )

        with tempfile.TemporaryDirectory() as tmp:
            env_dir = _build_fixture_env(Path(tmp), rec, include_justifications=False)
            summary = validate_evaluations.validate_environment(env_dir)
            self.assertTrue(
                any("missing score justification" in e for e in summary["errors"]),
                msg=summary["errors"],
            )

        with tempfile.TemporaryDirectory() as tmp:
            env_dir = _build_fixture_env(Path(tmp), rec, broken_link=True)
            summary = validate_evaluations.validate_environment(env_dir)
            self.assertTrue(
                any("broken evidence link" in e for e in summary["errors"]),
                msg=summary["errors"],
            )


if __name__ == "__main__":
    unittest.main()
