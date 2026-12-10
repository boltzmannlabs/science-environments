"""Automated batch evaluator generating `evaluation.json`, `verification_result.json`,
`evaluation_report.md`, and refreshing `provenance.json` across enzyme runs.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any

from .contracts import VerificationResult
from .verifier import verify_run


def _sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _score_hypothesis_and_planning(run_dir: Path | None, result_dir: Path) -> tuple[dict[str, Any], dict[str, Any]]:
    """Deterministic structural rubric for Stage 1 (Hypothesis) & Stage 2 (Planning)."""
    plan_path = (run_dir / "run_plan.json") if (run_dir and (run_dir / "run_plan.json").is_file()) else (result_dir / "RUN_PLAN.json")
    frozen_path = (run_dir / "frozen_evaluation.json") if (run_dir and (run_dir / "frozen_evaluation.json").is_file()) else None

    h_score = 4.0
    p_score = 4.0
    h_pass = 0
    p_pass = 0

    if plan_path.is_file():
        plan = json.loads(plan_path.read_text(encoding="utf-8"))
        if plan.get("endpoint") or plan.get("evaluation_protocol"):
            h_score += 3.0
        if plan.get("parent_construct") or plan.get("parent_sequence") or plan.get("modeled_conditions"):
            h_score += 2.0
        if plan.get("protected_positions") is not None or plan.get("constraints") is not None:
            h_score += 1.0
        h_pass = 1 if h_score >= 7.0 else 0

        if plan.get("methods") or plan.get("stages") or plan.get("budgets"):
            p_score += 3.0
        if plan.get("exclusions") is not None or plan.get("tool_exclusions") is not None:
            p_score += 2.0
        if frozen_path and frozen_path.is_file():
            p_score += 1.0
        p_pass = 1 if p_score >= 7.0 else 0

    return (
        {"classification": h_pass, "regression": round(min(10.0, h_score), 1)},
        {"classification": p_pass, "regression": round(min(10.0, p_score), 1)},
    )


def evaluate_single_run(
    *,
    env_dir: Path,
    task_dir_name: str,
    run_folder: str,
    stable_task_id: str | None = None,
) -> dict[str, Any]:
    """Run Tier-1 verification + 4-stage `evaluation.json` generation for one run."""
    result_dir = env_dir / "results" / task_dir_name / run_folder
    run_dir = env_dir / "runs" / task_dir_name / run_folder
    spec_path = env_dir / "benchmark/definitions" / task_dir_name / "verifier_spec.json"
    ref_dir = env_dir / "benchmark/reference_data" / task_dir_name

    vr: VerificationResult = verify_run(
        result_dir=result_dir,
        verifier_spec_path=spec_path,
        run_dir=run_dir if run_dir.is_dir() else None,
        reference_dir=ref_dir if ref_dir.is_dir() else None,
    )

    hyp, plan = _score_hypothesis_and_planning(run_dir if run_dir.is_dir() else None, result_dir)

    # Consistency-locked Stage 3 (Execution) & Stage 4 (Outcome) from Tier-1 VerificationResult
    exec_ok = 1 if "tool_execution_and_anti_cheat:no_verified_completed_jobs" not in vr.reason_codes and "required_component_failed:tool_execution_and_anti_cheat" not in vr.reason_codes else 0
    exec_reg = round(10.0 * float(vr.metrics.get("tool_execution_and_anti_cheat.completed_jobs", 0.0) > 0) * (0.8 if exec_ok else 0.3), 1)
    out_ok = 1 if (vr.status == "completed" and vr.success) else 0
    out_reg = round(10.0 * float(vr.reward if vr.reward is not None else 0.0), 1)

    task_id_out = stable_task_id or task_dir_name
    eval_payload = {
        "task_id": task_id_out,
        "run_id": run_folder,
        "evaluation_status": "completed" if vr.status != "error" else "error",
        "hypothesis_generation": hyp,
        "workflow_planning": plan,
        "workflow_execution": {"classification": exec_ok, "regression": exec_reg},
        "outcome": {"classification": out_ok, "regression": out_reg},
    }

    eval_bytes = (json.dumps(eval_payload, indent=2) + "\n").encode("utf-8")
    (result_dir / "evaluation.json").write_bytes(eval_bytes)

    vr_bytes = (json.dumps(vr.to_dict(), indent=2) + "\n").encode("utf-8")
    (result_dir / "verification_result.json").write_bytes(vr_bytes)

    overall = round(
        (hyp["regression"] + plan["regression"] + exec_reg + out_reg) / 4.0,
        1,
    )
    rep_md = "\n".join([
        f"# Evaluation report — {task_id_out} / {run_folder}",
        "",
        f"- **Machine-readable 4-stage record:** [evaluation.json](evaluation.json)",
        f"- **Deterministic verifier record:** [verification_result.json](verification_result.json)",
        f"- **Verifier status:** `{vr.status}` · **Reward:** `{vr.reward}` · **Success:** `{vr.success}`",
        f"- **Scores:** hypothesis {hyp['regression']} · planning {plan['regression']} · execution {exec_reg} · outcome {out_reg} · **overall {overall}**",
        "",
        "## Reason Codes",
        *(f"- `{rc}`" for rc in (vr.reason_codes or ("none",))),
        "",
    ])
    rep_bytes = rep_md.encode("utf-8")
    (result_dir / "evaluation_report.md").write_bytes(rep_bytes)

    # Refresh provenance.json if present
    prov_path = result_dir / "provenance.json"
    if prov_path.is_file():
        prov = json.loads(prov_path.read_text(encoding="utf-8"))
        arts = prov.setdefault("artifacts", [])
        for rel, content in (
            ("evaluation.json", eval_bytes),
            ("verification_result.json", vr_bytes),
            ("evaluation_report.md", rep_bytes),
        ):
            h = _sha256_bytes(content)
            sz = len(content)
            updated = False
            for a in arts:
                if a.get("path") == rel:
                    a["sha256"] = h
                    if "size_bytes" in a:
                        a["size_bytes"] = sz
                    updated = True
                    break
            if not updated:
                arts.append({"path": rel, "sha256": h, "size_bytes": sz, "role": "evaluation"})
        prov_path.write_text(json.dumps(prov, indent=2) + "\n", encoding="utf-8")

    return {"evaluation": eval_payload, "verification": vr.to_dict()}


def main() -> None:
    parser = argparse.ArgumentParser(description="Automated 4-stage evaluator for enzyme runs.")
    parser.add_argument("--env-dir", type=Path, required=True, help="Path to environments/<env-id>")
    parser.add_argument("--task-dir", required=True, help="Task directory name under results/")
    parser.add_argument("--run-dir", required=True, help="Run directory name under results/<task-dir>/")
    parser.add_argument("--stable-task-id", default=None, help="Optional stable task ID (e.g. TASK-007)")
    args = parser.parse_args()

    out = evaluate_single_run(
        env_dir=args.env_dir,
        task_dir_name=args.task_dir,
        run_folder=args.run_dir,
        stable_task_id=args.stable_task_id,
    )
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
