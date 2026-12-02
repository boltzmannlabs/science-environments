import json, csv, os
from datetime import datetime, timezone

ROOT = "/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_014_fxi_igdesign_cdr_redesign"
DEST = f"{ROOT}/boltz2_structures"
fxi = f"{ROOT}/fxi_results"

sc = json.load(open(f"{DEST}/scrmsd_results.json"))
sc.pop("reference", None)  # sanity row, not a candidate
ref_vals = {"hcdr1": 0.4986, "hcdr2": 0.6074, "hcdr3": 2.3801, "hcdr123": 1.6476, "fv": 0.7496}

# aggregate stats
import statistics
agg = {}
for r in ["hcdr1", "hcdr2", "hcdr3", "hcdr123", "fv"]:
    vals = [v[r] for v in sc.values()]
    agg[r] = {"mean": round(statistics.mean(vals), 4), "min": round(min(vals), 4), "max": round(max(vals), 4)}
best = min(sc, key=lambda k: sc[k]["hcdr3"])

print("scRMSD aggregates:", json.dumps(agg))
print("best HCDR3 candidate:", best, sc[best])

# 1) metrics.json update
m = json.load(open(f"{fxi}/metrics.json"))
m["scrmisd"] = {
    "definition": "CA-atom RMSD after Kabsch superposition of candidate Fv onto Boltz2-predicted reference Fv, fitted on framework residues only (VH non-CDR + all VL); measured without refit on HCDR1/HCDR2/HCDR3/HCDR123/Fv.",
    "structure_predictor": "Boltz-2 (boltz-structure-prediction), single model per sequence, doc IDs in boltz2_doc_ids.json",
    "reference": "Boltz2 prediction of native Osocimab VH/VL (doc 6af6b5d48899a3fb40e077b2)",
    "regions_zero_based": {"hcdr1": [25, 32], "hcdr2": [50, 57], "hcdr3": [96, 108]},
    "n_candidates": len(sc),
    "per_candidate": sc,
    "aggregate": agg,
    "best_hcdr3_candidate": {"id": best, "values": sc[best]},
}
m["provenance"]["boltz2_doc_ids"] = f"{ROOT}/boltz2_doc_ids.json"
json.dump(m, open(f"{fxi}/metrics.json", "w"), indent=1)

# 2) benchmark_comparison.csv update — replace not_computed rows with computed values
rows = list(csv.DictReader(open(f"{fxi}/benchmark_comparison.csv")))
fields = ["task_id", "candidate_or_aggregate", "metric", "unit_direction", "our_value", "benchmark_value",
          "delta", "status", "comparability", "outcome", "reference", "tool", "evidence", "limitation"]
label = {"hcdr1": "HCDR1", "hcdr2": "HCDR2", "hcdr3": "HCDR3", "hcdr123": "HCDR123", "fv": "Fv"}
new_rows = []
for row in rows:
    if row["metric"].startswith("scRMSD") and row["status"] == "not_computed":
        r = row["metric"].split()[1].lower()
        ours = agg[r]["mean"]
        bench = float(row["benchmark_value"])
        row.update({
            "candidate_or_aggregate": "aggregate (n=11)",
            "our_value": ours,
            "delta": round(ours - bench, 4),
            "status": "computed",
            "comparability": "directionally_comparable (our: Boltz2 single-model vs published ABB Mean Ensemble; predictor differs)",
            "outcome": "at_benchmark_level" if abs(ours - bench) <= 0.5 else ("above" if ours > bench else "below"),
            "tool": "Boltz-2 structure prediction + framework-fit scRMSD (this work)",
            "evidence": "boltz2_structures/scrmsd_results.json",
            "limitation": "Predictor differs from published ABB ensemble; single model per candidate, no MSA/ensemble; CA atoms only.",
        })
    new_rows.append(row)
# add per-candidate rows for completeness
for cid, vals in sorted(sc.items()):
    for r, v in vals.items():
        new_rows.append({
            "task_id": "task_014_fxi_igdesign_cdr_redesign", "candidate_or_aggregate": cid,
            "metric": f"scRMSD {label[r]}", "unit_direction": "Angstrom (lower better)",
            "our_value": v, "benchmark_value": ref_vals[r], "delta": round(v - ref_vals[r], 4),
            "status": "computed", "comparability": "directionally_comparable",
            "outcome": "at_benchmark_level" if abs(v - ref_vals[r]) <= 0.5 else ("above" if v > ref_vals[r] else "below"),
            "reference": "Osocimab-FXI.csv Positive Control (Mean Ensemble)",
            "tool": "Boltz-2 + framework-fit scRMSD (this work)",
            "evidence": f"boltz2_structures/{cid}/boltz_pdb/1_model_0.pdb",
            "limitation": "Single-model Boltz2 vs published ABB ensemble; CA only.",
        })
with open(f"{fxi}/benchmark_comparison.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=fields)
    w.writeheader()
    w.writerows(new_rows)
print(f"benchmark_comparison.csv: {len(new_rows)} rows")