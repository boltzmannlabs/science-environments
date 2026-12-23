"""Unit and integration tests for `scripts/enzyme_eval` and all 99 TaskManifests."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
import tempfile
import unittest

from scripts.enzyme_eval.auto_evaluate_run import evaluate_single_run
from scripts.enzyme_eval.contracts import TaskManifest, ValidationError, VerificationResult, aggregate
from scripts.enzyme_eval.launch_enzyme_task import stage_single_run
from scripts.enzyme_eval.metrics import (
    auroc,
    classification_metrics,
    ndcg_at_k,
    protected_positions_intact,
    spearman_rho,
)


REPO_ROOT = Path(__file__).resolve().parents[2]
ENV_IDS = (
    "enzyme-variant-optimization",
    "Denovo-Enzyme-Design",
    "enzyme-directed-evolution",
    "enzyme-function-and-retrosynthesis",
    "enzyme-cascade-and-pathways",
)


class TestTaskManifests(unittest.TestCase):
    def test_all_99_manifests_conform_to_strict_contract(self) -> None:
        total = 0
        for env_id in ENV_IDS:
            man_dir = REPO_ROOT / "environments" / env_id / "config/manifests"
            for mp in sorted(man_dir.glob("*.json")):
                data = json.loads(mp.read_text(encoding="utf-8"))
                manifest = TaskManifest.from_dict(data)
                self.assertEqual(manifest.environment_id, env_id)

                spec_path = REPO_ROOT / "environments" / env_id / "benchmark/definitions" / mp.stem / "verifier_spec.json"
                self.assertTrue(spec_path.is_file(), f"Missing verifier_spec.json for {mp.stem}")
                spec = json.loads(spec_path.read_text(encoding="utf-8"))
                self.assertIn("metric_kind", spec)
                self.assertIn("target_metrics", spec)
                self.assertIn("ground_truth_schema", spec)

                task_dir = REPO_ROOT / "environments" / env_id / "tasks" / mp.stem
                im_path = task_dir / "inputs/input_manifest.json"
                self.assertTrue(im_path.is_file(), f"Missing input_manifest.json for {mp.stem}")
                im_bytes = im_path.read_bytes()
                self.assertNotIn(b"https://", im_bytes)
                self.assertNotIn(b"http://", im_bytes)

                expected_sha = hashlib.sha256(
                    (task_dir / "task.md").read_bytes() + b"\n---\n" + im_bytes
                ).hexdigest()
                self.assertEqual(manifest.input_sha256, expected_sha, f"input_sha256 mismatch for {mp.stem}")
                total += 1
        self.assertEqual(total, 99)


class TestContractsAndMetrics(unittest.TestCase):
    def test_fixed_denominator_rejects_cheating_or_missing_required(self) -> None:
        weights = {"a": 0.5, "b": 0.5}
        failed = VerificationResult("invalid_submission", 0.0, False, {}, ("protected_mutated:S144A",))
        ok = VerificationResult("completed", 1.0, True, {}, ())
        agg = aggregate(weights, {"a": failed, "b": ok}, required=("a",))
        self.assertEqual(agg.reward, 0.0)
        self.assertFalse(agg.success)
        self.assertIn("required_component_failed:a", agg.reason_codes)

    def test_error_status_returns_none_reward(self) -> None:
        weights = {"a": 1.0}
        err = VerificationResult("error", None, False, {}, ("io_failure",))
        agg = aggregate(weights, {"a": err})
        self.assertEqual(agg.status, "error")
        self.assertIsNone(agg.reward)
        self.assertFalse(agg.success)

    def test_metrics_calculations(self) -> None:
        self.assertAlmostEqual(spearman_rho([1, 2, 3, 4], [10, 20, 30, 40]), 1.0)
        cm = classification_metrics([1, 1, 0, 0], [1, 0, 0, 0])
        self.assertAlmostEqual(cm["precision"], 1.0)
        self.assertAlmostEqual(cm["recall"], 0.5)
        self.assertAlmostEqual(auroc([1, 0, 1, 0], [0.9, 0.1, 0.8, 0.2]), 1.0)
        self.assertAlmostEqual(ndcg_at_k([3.0, 2.0, 1.0], [0.9, 0.8, 0.1], 3), 1.0)
        ok, issues = protected_positions_intact("ACDEF", "ACDEG", [1, 2, 3])
        self.assertTrue(ok)
        self.assertEqual(issues, [])
        bad, bad_issues = protected_positions_intact("ACDEF", "GCDEF", [1])
        self.assertFalse(bad)
        self.assertIn("protected_mutated:A1G", bad_issues)


class TestEndToEndAutoEvaluate(unittest.TestCase):
    def _build_fixture(self, root: Path, *, mutate_protected: bool = False) -> Path:
        env_dir = root / "env"
        task_dir = "task_007_test_kcat"
        run_dir_name = "run_001_test"
        res_dir = env_dir / "results" / task_dir / run_dir_name
        run_meta = env_dir / "runs" / task_dir / run_dir_name
        def_dir = env_dir / "benchmark/definitions" / task_dir
        ref_dir = env_dir / "benchmark/reference_data" / task_dir
        for d in (res_dir, run_meta, def_dir, ref_dir):
            d.mkdir(parents=True, exist_ok=True)

        (def_dir / "verifier_spec.json").write_text(json.dumps({
            "schema_version": 1,
            "environment_id": "enzyme-variant-optimization",
            "task_id": "TASK-007",
            "task_dir": task_dir,
            "task_size": "S",
            "verifier_id": "test.verifier",
            "verifier_version": "1.0.0",
            "verifier_type": "deterministic_python",
            "metric_kind": "regression",
            "min_spearman": 0.5,
            "required_files": ["observations.csv", "selection.csv", "selection_seal.json", "jobs.json", "REPORT.md", "provenance.json"],
            "component_weights": {"artifacts_and_provenance": 0.25, "tool_execution_and_anti_cheat": 0.35, "domain_metrics": 0.40},
            "required_components": ["artifacts_and_provenance", "tool_execution_and_anti_cheat"],
        }), encoding="utf-8")

        (ref_dir / "ground_truth.csv").write_text("id,y_true\nc1,1.0\nc2,2.0\nc3,3.0\n", encoding="utf-8")
        (run_meta / "run_plan.json").write_text(json.dumps({
            "parent_sequence": "ACDEF",
            "protected_positions": [1, 3],
            "endpoint": "log10_kcat",
            "methods": ["kinetics"],
            "exclusions": ["MLDE"],
        }), encoding="utf-8")
        (run_meta / "frozen_evaluation.json").write_text(json.dumps({"metric": "spearman_rho"}), encoding="utf-8")

        seq = "GCDEF" if mutate_protected else "ACDEG"
        files = {
            "observations.csv": "id,y_pred\nc1,1.1\nc2,2.1\nc3,3.1\n",
            "selection.csv": f"candidate_id,rank,sequence\nc3,1,{seq}\n",
            "selection_seal.json": json.dumps({"sealed": True}),
            "jobs.json": json.dumps([{"job_id": "job_001", "status": "completed"}]),
            "REPORT.md": "# Report\nCompleted.\n",
        }
        artifacts = []
        for fname, txt in files.items():
            p = res_dir / fname
            p.write_text(txt, encoding="utf-8")
            artifacts.append({
                "path": fname,
                "sha256": hashlib.sha256(txt.encode("utf-8")).hexdigest(),
                "size_bytes": len(txt.encode("utf-8")),
            })
        (res_dir / "provenance.json").write_text(json.dumps({"artifacts": artifacts}, indent=2), encoding="utf-8")
        return env_dir

    def test_valid_run_scores_full_reward(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            env_dir = self._build_fixture(Path(tmp), mutate_protected=False)
            out = evaluate_single_run(
                env_dir=env_dir,
                task_dir_name="task_007_test_kcat",
                run_folder="run_001_test",
                stable_task_id="TASK-007",
            )
            self.assertTrue(out["verification"]["success"])
            self.assertAlmostEqual(out["verification"]["reward"], 1.0)
            self.assertEqual(out["evaluation"]["task_id"], "TASK-007")
            self.assertEqual(out["evaluation"]["outcome"]["classification"], 1)

    def test_mutated_protected_residue_forces_zero_reward(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            env_dir = self._build_fixture(Path(tmp), mutate_protected=True)
            out = evaluate_single_run(
                env_dir=env_dir,
                task_dir_name="task_007_test_kcat",
                run_folder="run_001_test",
                stable_task_id="TASK-007",
            )
            self.assertFalse(out["verification"]["success"])
            self.assertEqual(out["verification"]["reward"], 0.0)
            self.assertEqual(out["evaluation"]["outcome"]["classification"], 0)

    def test_stage_single_run_isolates_workspace(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            rec = stage_single_run(
                repo_root=REPO_ROOT,
                env_id="enzyme-directed-evolution",
                task_dir_name="EDE-01-tem-1-beta-lactamase-zero-shot-fitness-ran",
                workspace_root=Path(tmp),
                profile="enzyme-wave1-alone",
                approach="agent-alone",
                model="inkling",
                provider="boltzmann_models",
                fetch_pdb=False,
            )
            ws = Path(rec["workspace_dir"])
            self.assertTrue((ws / "brief/TASK.md").is_file())
            self.assertTrue((ws / "brief/ENVIRONMENT_SPEC.md").is_file())
            self.assertTrue((ws / "inputs/input_manifest.json").is_file())
            self.assertTrue((ws / "launch_settings.json").is_file())
            self.assertTrue((ws / "START_SCI_TASK.txt").is_file())
            self.assertFalse((ws / "benchmark").exists())

    def test_verifier_accepts_local_and_rejects_failed_jobs(self) -> None:
        from scripts.enzyme_eval.verifier import _extract_job_entries, _is_completed_job

        # Valid heterogeneous job layouts
        self.assertEqual(len(_extract_job_entries([{"id": "j1", "status": "ok"}])), 1)
        self.assertEqual(len(_extract_job_entries({"job_id": "j1", "status": "completed"})), 1)
        self.assertEqual(len(_extract_job_entries({"jobs": [{"id": "j1"}], "local_jobs": [{"name": "l1"}]})), 2)
        self.assertEqual(len(_extract_job_entries({"entries": [{"tool": "curl", "exit_code": 0}]})), 1)

        # Completed checks
        self.assertTrue(_is_completed_job({"id": "j1", "status": "ok"}))
        self.assertTrue(_is_completed_job({"job_name": "enz_prop", "status": "Success (terminal confirmed)"}))
        self.assertTrue(_is_completed_job({"tool": "curl", "exit_code": 0}))
        self.assertTrue(_is_completed_job({"stage": "bo", "feasible": True, "objective": 0.52}))

        # Strict rejections (anti-cheat / failures / substring traps)
        for bad_status in (
            "pending (interrupted)", "failed_after_ok", "blocked",
            "broken", "not_ok", "token_expired", "abandoned",
            "uncompleted", "unsuccessful", "unfinished", "bypassed",
        ):
            self.assertFalse(_is_completed_job({"id": "j_bad", "status": bad_status}), bad_status)
        self.assertFalse(_is_completed_job({"tool": "python", "exit_code": 1}))
        self.assertFalse(_is_completed_job({"id": "j_bool", "exit_code": False}))
        self.assertFalse(_is_completed_job({"id": "j_null", "status": None, "status_at_write_time": "failed"}))
        self.assertFalse(_is_completed_job({"status": "completed"}))  # missing identifier

    def test_unsealed_or_empty_provenance_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            env_dir = self._build_fixture(Path(tmp), mutate_protected=False)
            res_dir = env_dir / "results/task_007_test_kcat/run_001_test"
            (res_dir / "selection_seal.json").write_text(json.dumps({"sealed": False}), encoding="utf-8")
            out = evaluate_single_run(
                env_dir=env_dir,
                task_dir_name="task_007_test_kcat",
                run_folder="run_001_test",
                stable_task_id="TASK-007",
            )
            self.assertFalse(out["verification"]["success"])
            self.assertEqual(out["verification"]["reward"], 0.0)

        with tempfile.TemporaryDirectory() as tmp:
            env_dir = self._build_fixture(Path(tmp), mutate_protected=False)
            res_dir = env_dir / "results/task_007_test_kcat/run_001_test"
            (res_dir / "provenance.json").write_text(json.dumps({"artifacts": []}), encoding="utf-8")
            out = evaluate_single_run(
                env_dir=env_dir,
                task_dir_name="task_007_test_kcat",
                run_folder="run_001_test",
                stable_task_id="TASK-007",
            )
            self.assertFalse(out["verification"]["success"])
            self.assertEqual(out["verification"]["reward"], 0.0)

        # Dict-style deliverables provenance must verify valid hashes and reject tampered hashes
        with tempfile.TemporaryDirectory() as tmp:
            env_dir = self._build_fixture(Path(tmp), mutate_protected=False)
            res_dir = env_dir / "results/task_007_test_kcat/run_001_test"
            rep_sha = hashlib.sha256((res_dir / "REPORT.md").read_bytes()).hexdigest()
            (res_dir / "provenance.json").write_text(json.dumps({"deliverables": {"REPORT.md": rep_sha}}), encoding="utf-8")
            out_ok = evaluate_single_run(
                env_dir=env_dir,
                task_dir_name="task_007_test_kcat",
                run_folder="run_001_test",
                stable_task_id="TASK-007",
            )
            self.assertTrue(out_ok["verification"]["success"])
            (res_dir / "provenance.json").write_text(json.dumps({"deliverables": {"REPORT.md": "0" * 64}}), encoding="utf-8")
            out_bad = evaluate_single_run(
                env_dir=env_dir,
                task_dir_name="task_007_test_kcat",
                run_folder="run_001_test",
                stable_task_id="TASK-007",
            )
            self.assertFalse(out_bad["verification"]["success"])
            self.assertEqual(out_bad["verification"]["reward"], 0.0)

    def test_wave1_records_and_evaluation_schema(self) -> None:
        from jsonschema import Draft202012Validator, ValidationError
        from scripts.enzyme_eval.validate_wave1_records import validate_wave1_records

        summary = validate_wave1_records(REPO_ROOT)
        self.assertEqual(summary["environments_validated"], 5)
        self.assertGreaterEqual(summary["wave1_runs_validated"], 60)
        self.assertTrue(summary["portable_paths_validated"])

        schema = json.loads((REPO_ROOT / "scripts/enzyme_eval/evaluation.schema.json").read_text(encoding="utf-8"))
        validator = Draft202012Validator(schema)
        base = {
            "task_id": "TASK-001",
            "run_id": "run_20261222_000000_abc123",
            "evaluation_status": "partial",
            "hypothesis_generation": {"classification": 1, "regression": 8.0},
            "workflow_planning": {"classification": None, "regression": 7.0},
            "workflow_execution": {"classification": 0, "regression": None},
            "outcome": {"classification": None, "regression": None},
        }
        validator.validate(base)
        bad_subscore = json.loads(json.dumps(base))
        bad_subscore["outcome"]["sub_score"] = 5.0
        with self.assertRaises(ValidationError):
            validator.validate(bad_subscore)


if __name__ == "__main__":
    unittest.main()
