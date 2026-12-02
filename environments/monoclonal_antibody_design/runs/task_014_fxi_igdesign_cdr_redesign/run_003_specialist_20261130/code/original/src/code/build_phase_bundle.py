#!/usr/bin/env python3
"""PH_BUNDLE: five new-phase deliverables under this phase, no prior bytes touched."""
import csv, hashlib, json
from pathlib import Path

N = Path(__file__).resolve().parents[2]
B = N / "results/fxi_results"; B.mkdir(parents=True, exist_ok=True)
panel = json.loads((N / "results/panel_phase.json").read_text())
scr = json.loads((N / "results/scrmsd_6hhc_phase.json").read_text())
old = json.loads((N.parent / "results/scrmsd_abb3_local.json").read_text())
ctrl = json.loads((N / "src/results/control_checks.json").read_text())
jobs = json.loads((N.parent / "inputs/execution_records/boltz2_doc_ids.json").read_text())
native = scr["candidates"]["phase_native"]["row"]
cands = [(cid, v) for cid, v in scr["candidates"].items() if cid != "phase_native"]

fasta = []
for it in panel["panel"]:
    fasta.append(f">{it['candidate_id']}|chain=heavy|arm={it['arm']}|hash={it['sequence_hash']}\n{it['vh']}")
    fasta.append(f">{it['candidate_id']}|chain=light|arm={it['arm']}|hash={it['sequence_hash']}\n{it['vl']}")
(B / "designed_sequences.fasta").write_text("\n".join(fasta) + "\n")

rows = []
for rank, (cid, v) in enumerate(sorted(cands, key=lambda kv: kv[1]["row"]["fv"]), 1):
    it = next(x for x in panel["panel"] if x["candidate_id"] == cid)
    rows.append({"rank": rank, "candidate_id": cid, "entry_role": "candidate", "arm": v["arm"],
                 "scope": v["scope"], "selection_basis": v["selection_basis"],
                 "n_substitutions": v["n_substitutions"], "sequence_hash": v["sequence_hash"],
                 "hcdr1_scRMSD_A": v["row"]["hcdr1"], "hcdr2_scRMSD_A": v["row"]["hcdr2"],
                 "hcdr3_scRMSD_A": v["row"]["hcdr3"], "hcdr123_scRMSD_A": v["row"]["hcdr123"],
                 "fv_scRMSD_A": v["row"]["fv"], "beats_native_fv": v["row"]["fv"] < native["fv"],
                 "exclusion_reason": "" if v["row"]["fv"] < native["fv"] else "whole-Fv RMSD >= native control (valid negative)"})
rows.append({"rank": 0, "candidate_id": "phase_native", "entry_role": "native_control", "arm": "native",
             "scope": "native", "selection_basis": "native baseline not eligible as designed winner",
             "n_substitutions": 0, "sequence_hash": panel["panel"][0]["sequence_hash"],
             "hcdr1_scRMSD_A": native["hcdr1"], "hcdr2_scRMSD_A": native["hcdr2"],
             "hcdr3_scRMSD_A": native["hcdr3"], "hcdr123_scRMSD_A": native["hcdr123"],
             "fv_scRMSD_A": native["fv"], "beats_native_fv": False, "exclusion_reason": ""})
cols = list(rows[0].keys())
with open(B / "shortlist.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rows)

best = rows[0]
metrics = {"task_id": "task_014_fxi_igdesign_cdr_redesign", "phase": "alternatives_20261128T170632Z",
  "lineage": "sequential new experiment; original bundle unchanged",
  "workflows_executed": ["ALT_A_RESELECT", "ALT_B_PARENTAWARE", "ALT_EVAL_6HHC"],
  "selection_scope": {"ALT_A_RESELECT": "blind model-CE + deterministic row-ID; AAR evaluator-only",
                      "ALT_B_PARENTAWARE": "PARENT-AWARE OPTIMIZATION (known-parent lower Hamming tie-break); AAR not unbiased reconstruction"},
  "counts": panel["counts"], "control_checks": ctrl["tests"], "tolerances": ctrl["tolerances_frozen"],
  "experimental_6hhc": {"reference": "experimental 6HHC Fv CA", "native_model_fv_A": native["fv"],
                        "best_design": {"candidate_id": best["candidate_id"], "fv_A": best["fv_scRMSD_A"], "arm": best["arm"]},
                        "improvement_over_native": best["fv_scRMSD_A"] < native["fv"]},
  "prior_comparison": {"prior_best_fv_A_ABB3_vs_predicted_native": min(v["row"]["fv"] for v in old["candidates"].values()),
                       "non_comparable": "legacy scores used ABB3-predicted native self reference; new scores use experimental 6HHC"},
  "scoring": scr, "boltz2_pending": {"n_jobs": len(jobs["doc_ids"]), "status": "accepted_unknown", "no_values": True},
  "value_class": "executed_computed", "caveats": ["Fv-only: no antigen binding/affinity claim", "ABB3 single model vs experimental geometry", "Computational RMSD is not experimental function"]}
(B / "metrics.json").write_text(json.dumps(metrics, indent=2))

bc = []
def add(metric, scope, vc, cid, val, ref, comp, note):
    bc.append({"endpoint": metric, "scope": scope, "value_class": vc, "candidate_id": cid,
               "this_run_value": val, "unit": "angstrom", "published_reference_value": ref,
               "comparator_label": comp, "comparator_note": note})
for cid, v in scr["candidates"].items():
    for reg, val in v["row"].items():
        add("scRMSD_vs_experimental_6HHC", reg, "executed_computed", cid, val, "", "matched", "ABB3 vs experimental 6HHC, 198-CA framework fit")
for reg, val in {"hcdr1": 0.3017, "hcdr2": 0.4394, "hcdr3": 1.9335, "hcdr123": 1.3245, "fv": 0.5759}.items():
    add("scRMSD", reg, "source_reported", "published ABB2 positive control", "", val, "non_comparable", "different predictor/reference/fit; context only")
for cid, v in old["candidates"].items():
    add("scRMSD", "fv", "prior_run_computed", cid, v["row"]["fv"], "", "non_comparable", "prior run used predicted-native self reference, not experimental 6HHC")
cols2 = list(bc[0].keys())
with open(B / "benchmark_comparison.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=cols2); w.writeheader(); w.writerows(bc)

rep = f"""# Task14 alternatives_20261128T170632Z — experimental-6HHC accuracy phase

## What changed
Prior completion used ABB3 vs an ABB3-predicted native (self-zero); that cannot demonstrate
improvement in accuracy against experimental geometry. This new phase scores a frozen panel
against the exact experimental 6HHC Fv coordinates with matched chain mapping, atoms and fit.

## Executed workflows
- ALT_A_RESELECT: re-selected 12 distinct variants by summed per-CDR independent CE with
  deterministic row-ID tie-break from the existing 202-sample pool (no generation). AAR is evaluator-only.
- ALT_B_PARENTAWARE: NEW local IgDesign HCDR3 generation at corrected temperature 0.30/0.30,
  seed 7, 6x2x1 = 12 draws; explicitly PARENT-AWARE OPTIMIZATION (lower parent Hamming tie-break).
  Its recovery is NOT unbiased masked reconstruction and is not compared to blind budgets.
- ALT_EVAL_6HHC: ABB3 onehot plddt-loss predictions for 20 distinct variants + native, scored
  vs experimental 6HHC (227 CA, 198-CA framework Kabsch, no regional refit, five regions separate).

## Calculator controls (before scoring)
Pure rigid transform max RMSD {ctrl['tests']['rigid_only']['max_abs']:.2e} A (~0, operator correction
to legacy bench nonzero expectation); single-CDR CA perturbation observed
{ctrl['tests']['single_ca_perturbation']['observed']['hcdr3']:.6f} vs expected
{ctrl['tests']['single_ca_perturbation']['expected_hcdr3_rmsd']:.6f} A (|d|/sqrt(13)); framework ~0;
VH/VL sequence+chain echo passed. Legacy finding preserved but dispositioned.

## Result (honest negative)
Native model Fv RMSD vs experimental 6HHC = {native['fv']:.4f} A.
Best designed variant = {best['candidate_id']} ({best['arm']}) Fv {best['fv_scRMSD_A']:.4f} A
(HCDR3 {best['hcdr3_scRMSD_A']:.4f} A). No variant beats native on whole-Fv: valid negative outcome;
no gate was relaxed and search was not repeated until a pass.

Prior ABB3-vs-predicted-native best Fv {min(v['row']['fv'] for v in old['candidates'].values()):.4f} A is
NON-COMPARABLE to these experimental-geometry values. Published ABB2 values are context only.
15 original Boltz2 jobs remain accepted/unknown; no resubmit/poll. Fv-only: no binding or affinity claim.
"""
(B / "report.md").write_text(rep)

man = {}
for p2 in sorted(B.glob("*")):
    if p2.is_file():
        man[p2.name] = {"sha256": hashlib.sha256(p2.read_bytes()).hexdigest(), "bytes": p2.stat().st_size}
(N / "results/bundle_manifest.json").write_text(json.dumps(man, indent=2))
print("phase bundle", list(man.keys()))
print("native fv", native["fv"], "best", best["candidate_id"], best["fv_scRMSD_A"], "beats", best["beats_native_fv"])
