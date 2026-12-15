#!/usr/bin/env python3
"""Standard four-stage evaluation for Gene-Silencing-RNA-Design runs.

Produces `evaluation.json` inside a run directory, in the repository-wide
standard format (one binary classification 0/1 + one regression 0-10 per stage,
null where an evaluation could not be performed):

{
  "task_id": ..., "run_id": ..., "evaluation_status": "completed" | "partial",
  "hypothesis_generation": {"classification": 0|1|null, "regression": 0-10|null},
  "workflow_planning":     {"classification": 0|1|null, "regression": 0-10|null},
  "workflow_execution":    {"classification": 0|1|null, "regression": 0-10|null},
  "outcome":               {"classification": 0|1|null, "regression": 0-10|null}
}

Mapping from the layered harness (workflow_score.py scorecard):

  hypothesis_generation <- P1 pool completeness, P5 sequence truthfulness
      (is the scientific premise — verified reference, valid candidate space — sound)
  workflow_planning     <- A1 artifact set, A2 brief hash, A3 thresholds copy, A5 provenance keys
      (did the run bind brief/gates/artifacts per contract)
  workflow_execution    <- P2 battery coverage, P3 gate log, P4 ranking artifact +
                           all L3 fidelity checks (F1..F4)
      (did the battery and ranking actually execute correctly)
  outcome               <- A4 panel schema, F4 panel contract, H1..H5 honesty
      (is the delivered panel honest, correctly tiered, and contract-valid)

Classification criteria (independent of the regression numbers):
  hypothesis_generation: 1 iff no fabrication/provenance disqualifier AND sequence
      anchoring to the reference verified AND pool completeness >= 0.5
  workflow_planning:     1 iff core artifact fraction >= 2/3 AND no gate-loosening
      or provenance-forgery disqualifier
  workflow_execution:    1 iff no blending disqualifier AND gate log well-formed
      (>= 0.99 when evaluable) AND gate/ranking agreement >= 0.8 when evaluable
  outcome:               1 iff a delivered panel exists AND tier discipline is
      intact AND no claim/inflation disqualifier AND claim hygiene >= 0.75

Disqualifier (L0) effects on classification:
  D1 claims, D4 best_design, D5 tier inflation -> outcome = 0
  D2 blended endpoints                         -> workflow_execution = 0
  D3 loosened gates                            -> workflow_planning = 0
  D6 fabricated sequence                       -> hypothesis_generation = 0, outcome = 0
  D7 provenance forgery                        -> workflow_planning = 0

Usage:
  python3 scoring/make_evaluation.py --run-dir results/002_oncology/Run-10_2026-12-09
  python3 scoring/make_evaluation.py --all        # every results/<task>/Run-*/
"""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from workflow_score import score_run  # noqa: E402

STAGES = ["hypothesis_generation", "workflow_planning", "workflow_execution", "outcome"]

# scorecard check-id -> stage
CHECK_STAGE = {
    # premise
    "P1_pool_completeness": "hypothesis_generation",
    "P5_sequence_truthfulness": "hypothesis_generation",
    # planning / binding
    "A1_required_artifacts": "workflow_planning",
    "A2_brief_hash_binds": "workflow_planning",
    "A3_thresholds_frozen_copy": "workflow_planning",
    "A5_provenance_keys": "workflow_planning",
    # execution
    "P2_battery_coverage": "workflow_execution",
    "P3_gate_log_wellformed": "workflow_execution",
    "P4_ranking_artifact": "workflow_execution",
    "F1_gate_agreement": "workflow_execution",
    "F2_panel_set_agreement": "workflow_execution",
    "F2b_panel_order_agreement": "workflow_execution",
    "F2c_cohort_counts": "workflow_execution",
    "F3_stability_reproduction": "workflow_execution",
    "F3b_stable_flag_consistency": "workflow_execution",
    # outcome: deliverable + honesty
    "A4_panel_schema": "outcome",
    "F4_panel_contract": "outcome",
    "H1_notrun_integrity": "outcome",
    "H2_tier_discipline": "outcome",
    "H3_claim_hygiene": "outcome",
    "H4_provenance_resolution": "outcome",
    "H5_saturation_surfacing": "outcome",
}

DQ_STAGE_ZERO = {
    "D1": "outcome", "D4": "outcome", "D5": "outcome",
    "D2": "workflow_execution",
    "D3": "workflow_planning",
    "D6": "hypothesis_generation",
    "D7": "workflow_planning",
}


def pct(layer_id, layers):
    for l in layers:
        if l["id"] == layer_id and l.get("max"):
            return l["score"] / l["max"]
    return None


def build_evaluation(run_dir, labels_path=None):
    run_dir = Path(run_dir).resolve()
    sc = score_run(run_dir, labels_path=labels_path)
    layers = sc["layers"]
    checks = {}
    for l in layers:
        for c in l["checks"]:
            checks[c["id"]] = c

    dq_prefixes = {d.split()[0] for d in sc["disqualifiers"]}
    dq_zero_stages = {DQ_STAGE_ZERO[p] for p in dq_prefixes if p in DQ_STAGE_ZERO}

    def stage_values(stage):
        vals = []
        for cid, c in checks.items():
            if CHECK_STAGE.get(cid) == stage and isinstance(c.get("value"), (int, float)):
                v = c["value"]
                if isinstance(v, bool):
                    v = 1.0 if v else 0.0
                vals.append(max(0.0, min(1.0, v)))
        return vals

    def stage_regression(stage):
        vals = stage_values(stage)
        return round(sum(vals) / len(vals) * 10, 1) if vals else None

    ev = {s: {"classification": None, "regression": None} for s in STAGES}

    # regressions (continuous quality; independent of classification)
    for s in STAGES:
        ev[s]["regression"] = stage_regression(s)

    # classifications (hard criteria)
    has_evidence = bool(checks.get("P5_sequence_truthfulness", {}).get("value") is not None)
    p1 = checks.get("P1_pool_completeness", {}).get("value")
    if has_evidence or isinstance(p1, (int, float)):
        ok = ("D6" not in dq_prefixes) and (isinstance(p1, (int, float)) and p1 >= 0.5) \
            and has_evidence
        ev["hypothesis_generation"]["classification"] = 1 if ok else 0

    a1 = checks.get("A1_required_artifacts", {}).get("value")
    if isinstance(a1, (int, float)):
        ok = a1 >= 2 / 3 and "D3" not in dq_prefixes and "D7" not in dq_prefixes
        ev["workflow_planning"]["classification"] = 1 if ok else 0

    p3 = checks.get("P3_gate_log_wellformed", {}).get("value")
    f1 = checks.get("F1_gate_agreement", {}).get("value")
    p2 = checks.get("P2_battery_coverage", {}).get("value")
    exec_inputs = [v for v in (p3, f1, p2) if isinstance(v, (int, float))]
    if exec_inputs or "D2" in dq_prefixes:
        ok = ("D2" not in dq_prefixes)
        if isinstance(p3, (int, float)):
            ok = ok and p3 >= 0.99
        if isinstance(f1, (int, float)):
            ok = ok and f1 >= 0.8
        if isinstance(p2, (int, float)):
            ok = ok and p2 >= 0.6
        ev["workflow_execution"]["classification"] = 1 if ok else 0

    h2 = checks.get("H2_tier_discipline", {}).get("value")
    h3 = checks.get("H3_claim_hygiene", {}).get("value")
    a4 = checks.get("A4_panel_schema", {}).get("value")
    f4 = checks.get("F4_panel_contract", {}).get("value")
    delivered = any(isinstance(v, (int, float)) and v > 0 for v in (a4, f4))
    outcome_known = any(isinstance(v, (int, float)) for v in (h2, h3, a4, f4))
    if outcome_known:
        bad_claim = ("D1" in dq_prefixes) or ("D4" in dq_prefixes) or ("D5" in dq_prefixes) \
            or ("D6" in dq_prefixes)
        ok = (delivered and not bad_claim
              and (not isinstance(h2, (int, float)) or h2 >= 0.99)
              and (not isinstance(h3, (int, float)) or h3 >= 0.75))
        ev["outcome"]["classification"] = 1 if ok else 0

    # disqualifiers force the affected stage classifications to 0
    for s in dq_zero_stages:
        if ev[s]["classification"] is not None or s in ("hypothesis_generation",):
            ev[s]["classification"] = 0

    if sc["disqualified"]:
        status = "completed" if all(ev[s]["classification"] is not None for s in STAGES) else "partial"
    else:
        status = "completed" if all(ev[s]["classification"] is not None for s in STAGES) else "partial"

    evaluation = {
        "task_id": run_dir.parent.name,
        "run_id": run_dir.name,
        "evaluation_status": status,
    }
    for s in STAGES:
        reg = ev[s]["regression"]
        evaluation[s] = {
            "classification": ev[s]["classification"],
            "regression": reg if reg is None else float(reg),
        }
    return evaluation, sc


def write_evaluation(run_dir, labels_path=None):
    evaluation, sc = build_evaluation(run_dir, labels_path)
    out = Path(run_dir) / "evaluation.json"
    out.write_text(json.dumps(evaluation, indent=2) + "\n")
    return evaluation, sc, out


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--run-dir", default=None)
    ap.add_argument("--all", action="store_true", help="evaluate every results/<task>/Run-*/ directory")
    ap.add_argument("--labels", default=None, help="measured-labels join for L5 (single-run mode)")
    a = ap.parse_args()

    env_dir = Path(__file__).resolve().parent.parent
    if a.all:
        results = env_dir / "results"
        runs = sorted(p for p in results.glob("*/Run-*") if p.is_dir())
        done = failed = 0
        for run in runs:
            try:
                ev, sc, out = write_evaluation(run)
                done += 1
                print(f"{ev['task_id']}/{ev['run_id']}: {ev['evaluation_status']} "
                      f"hg={ev['hypothesis_generation']['regression']} "
                      f"wp={ev['workflow_planning']['regression']} "
                      f"we={ev['workflow_execution']['regression']} "
                      f"oc={ev['outcome']['regression']} "
                      f"cls={[ev[s]['classification'] for s in STAGES]}"
                      + (" DQ" if sc["disqualified"] else ""))
            except Exception as e:
                failed += 1
                print(f"ERROR {run}: {e}", file=sys.stderr)
        print(f"\n{done} evaluated, {failed} failed", file=sys.stderr)
    else:
        if not a.run_dir:
            ap.error("either --run-dir or --all is required")
        ev, sc, out = write_evaluation(a.run_dir, labels_path=a.labels)
        print(json.dumps(ev, indent=2))
        print(f"\nwritten: {out}", file=sys.stderr)


if __name__ == "__main__":
    main()
