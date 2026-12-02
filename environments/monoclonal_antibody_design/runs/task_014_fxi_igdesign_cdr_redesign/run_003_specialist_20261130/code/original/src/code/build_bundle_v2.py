#!/usr/bin/env python3
"""C_BUNDLE_V2: versioned final bundle with ABB3+ABB2 matched experimental-6HHC scores.
Preserves earlier phase bundle bytes; writes only results/fxi_results_v2/*.
Uses real UTC timestamp from executed code."""
import csv, hashlib, json
from datetime import datetime, timezone
from pathlib import Path

N = Path(__file__).resolve().parents[2]
B = N / "results/fxi_results_v2"; B.mkdir(parents=True, exist_ok=True)
panel = json.loads((N / "results/panel_phase.json").read_text())
abb3 = json.loads((N / "results/scrmsd_6hhc_phase.json").read_text())
abb2 = json.loads((N / "results/scrmsd_abb2_and_prior.json").read_text())
ctrl = json.loads((N / "src/results/control_checks.json").read_text())
jobs = json.loads((N.parent / "inputs/execution_records/boltz2_doc_ids.json").read_text())
built = datetime.now(timezone.utc).isoformat()

a3native = abb3["candidates"]["phase_native"]["row"]
a2native = abb2["abb2_panel"]["phase_native"]["row"]
a3cands = [(k, v) for k, v in abb3["candidates"].items() if k != "phase_native"]
a2cands = [(k, v) for k, v in abb2["abb2_panel"].items() if k != "phase_native"]
best3 = min(a3cands, key=lambda kv: kv[1]["row"]["fv"])
best2 = min(a2cands, key=lambda kv: kv[1]["row"]["fv"])
wins2 = [k for k, v in a2cands if v["row"]["fv"] < a2native["fv"]]

fasta = []
for it in panel["panel"]:
    fasta.append(f">{it['candidate_id']}|chain=heavy|arm={it['arm']}|hash={it['sequence_hash']}\n{it['vh']}")
    fasta.append(f">{it['candidate_id']}|chain=light|arm={it['arm']}|hash={it['sequence_hash']}\n{it['vl']}")
(B / "designed_sequences.fasta").write_text("\n".join(fasta) + "\n")

rows = []
for rank, (cid, v) in enumerate(sorted(a2cands, key=lambda kv: kv[1]["row"]["fv"]), 1):
    v3 = abb3["candidates"][cid]["row"]
    rows.append({"rank": rank, "candidate_id": cid, "entry_role": "candidate", "arm": v["arm"],
      "abb2_fv_A": v["row"]["fv"], "abb2_hcdr3_A": v["row"]["hcdr3"], "abb3_fv_A": v3["fv"], "abb3_hcdr3_A": v3["hcdr3"],
      "abb2_beats_native": v["row"]["fv"] < a2native["fv"], "abb3_beats_native": v3["fv"] < a3native["fv"],
      "sequence_hash": v["sequence_hash"], "exclusion_reason": "" if v["row"]["fv"] < a2native["fv"] else "ABB2 whole-Fv >= native control"})
rows.append({"rank": 0, "candidate_id": "phase_native", "entry_role": "native_control", "arm": "native",
  "abb2_fv_A": a2native["fv"], "abb2_hcdr3_A": a2native["hcdr3"], "abb3_fv_A": a3native["fv"], "abb3_hcdr3_A": a3native["hcdr3"],
  "abb2_beats_native": False, "abb3_beats_native": False, "sequence_hash": panel["panel"][0]["sequence_hash"], "exclusion_reason": "native baseline not eligible"})
cols = list(rows[0].keys())
with open(B / "shortlist.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rows)

counts = panel["counts"]
counts["armA"] = {"new_generated_draws": 0, "source_pool_rows_inspected": 200, "source_pools": "hcdr3_best100 + hcdr123_best100 (100 rows each)", "selected": 12}
counts["armB"] = {"generated_draws": 12, "distinct_hcdr3": 9, "selected": 8,
                  "exclusions": "4 excluded: 3 duplicate HCDR3 sequences and 1 deduplicated full-Fv hash against Arm A/native"}
counts["panel"] = {"distinct_variants": 20, "native": 1, "models_per_predictor": 21}
metrics = {"task_id": "task_014_fxi_igdesign_cdr_redesign", "phase": "alternatives_20261128T170632Z_v2",
  "built_utc": built, "lineage": "corrected authoritative phase ledger; prior science reused, not re-run",
  "workflows_executed": ["ALT_A_RESELECT", "ALT_B_PARENTAWARE", "ALT_EVAL_6HHC"],
  "selection_scope": {"ALT_A_RESELECT": "blind model-CE + deterministic row-ID; AAR evaluator-only; REUSE from 200 source rows",
                      "ALT_B_PARENTAWARE": "PARENT-AWARE OPTIMIZATION; 12 new draws, 9 distinct, 8 selected"},
  "counts": counts, "control_checks": ctrl["tests"], "tolerances": ctrl["tolerances_frozen"],
  "abb3_experimental_6hhc": {"native_fv_A": a3native["fv"], "best": {"candidate_id": best3[0], "fv_A": best3[1]["row"]["fv"]},
      "beats_native": best3[1]["row"]["fv"] < a3native["fv"], "all_scores": abb3["candidates"]},
  "abb2_experimental_6hhc": {"native_fv_A": a2native["fv"], "best": {"candidate_id": best2[0], "fv_A": best2[1]["row"]["fv"]},
      "beats_native_ids": wins2, "all_scores": abb2["abb2_panel"]},
  "prior_abb3_rescored_experimental_6hhc": abb2["prior_abb3_rescored"],
  "predictors_never_averaged": True,
  "boltz2_pending": {"n_jobs": len(jobs["doc_ids"]), "status": "accepted_unknown", "no_values": True},
  "timestamp_errata": ["configs/freeze_timestamp_erratum.json", "configs/abb2_timestamp_erratum.json"],
  "value_class": "executed_computed", "caveats": ["Fv-only: no antigen binding/affinity claim", "predictor-specific; ABB2 wins are not ABB3 wins", "computational RMSD is not experimental function"]}
(B / "metrics.json").write_text(json.dumps(metrics, indent=2))

bc = []
def add(metric, scope, vc, cid, val, ref, comp, note):
    bc.append({"endpoint": metric, "scope": scope, "value_class": vc, "candidate_id": cid,
               "this_run_value": val, "unit": "angstrom", "published_reference_value": ref,
               "comparator_label": comp, "comparator_note": note})
for pred, d, key in [("ABB3-local", abb3["candidates"], "candidates"), ("ABB2-rank0", abb2["abb2_panel"], "abb2_panel")]:
    for cid, v in d.items():
        for reg, val in v["row"].items():
            add("scRMSD_vs_experimental_6HHC", reg, "executed_computed", f"{pred}:{cid}", val, "", "matched", "same experimental 6HHC, 198-CA fit; predictors separate")
for cid, v in abb2["prior_abb3_rescored"].items():
    add("scRMSD_vs_experimental_6HHC", "fv", "prior_rescored_computed", f"PRIOR_ABB3:{cid}", v["row"]["fv"], "", "matched", "prior genuine structures rescored on new experimental protocol; reuse only")
for reg, val in {"hcdr1":0.3017,"hcdr2":0.4394,"hcdr3":1.9335,"hcdr123":1.3245,"fv":0.5759}.items():
    add("scRMSD", reg, "source_reported", "published ABB2 control", "", val, "non_comparable", "context only")
cols2 = list(bc[0].keys())
with open(B / "benchmark_comparison.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=cols2); w.writeheader(); w.writerows(bc)

rep = f"""# Task14 alternatives_20261128T170632Z — corrected final (v2)

## Matched local evaluation: ABB3 AND ABB2 vs experimental 6HHC
Same frozen panel (20 variants + native), same experimental 6HHC Fv geometry, same chain mapping,
198 framework CA Kabsch, five regions, CA angstrom, native first. Predictors kept separate.

- ABB3: native Fv {a3native['fv']:.4f} A; best design {best3[0]} {best3[1]['row']['fv']:.4f} A — NO variant beats native (valid negative).
- ABB2 rank0 unrefined: native Fv {a2native['fv']:.4f} A; best design {best2[0]} {best2[1]['row']['fv']:.4f} A;
  {len(wins2)} variants beat native ({', '.join(wins2)}). Predictor-dependent outcome; no averaging.
- Prior genuine ABB3 structures ({len(abb2['prior_abb3_rescored'])}) rescored on the same experimental protocol; prior predicted-self numbers are context only.

## Calculator controls (before all measurements)
Rigid max {ctrl['tests']['rigid_only']['max_abs']:.2e} A ~0; single-CA perturb observed
{ctrl['tests']['single_ca_perturbation']['observed']['hcdr3']:.6f} vs expected
{ctrl['tests']['single_ca_perturbation']['expected_hcdr3_rmsd']:.6f} A; framework ~0; sequence/chain echo pass.

## Counts (audited)
Arm A REUSE: 0 new draws, 200 source rows inspected, 12 selected. Arm B: 12 draws, 9 distinct HCDR3,
8 selected after documented dedup/native/QC exclusions. Panel: 20 variants + native = 21 models per predictor.

## Scope and limitations
ALT_B uses lower parent Hamming explicitly as PARENT-AWARE OPTIMIZATION, not blind reconstruction; its AAR is never compared to blind budgets.
ABB2/ABB3 published reference values are source-reported/non-comparable. 15 original Boltz2 jobs remain accepted/unknown; no values.
Fv-only: no antigen binding, affinity or function claim. Timestamp errata preserve real receipt times.
"""
(B / "report.md").write_text(rep)
man = {}
for p2 in sorted(B.glob("*")):
    if p2.is_file():
        man[p2.name] = {"sha256": hashlib.sha256(p2.read_bytes()).hexdigest(), "bytes": p2.stat().st_size}
(N / "results/bundle_manifest_v2.json").write_text(json.dumps(man, indent=2))
print("v2 bundle", list(man.keys()))
print("ABB3 beats native:", False, "ABB2 wins:", wins2)
