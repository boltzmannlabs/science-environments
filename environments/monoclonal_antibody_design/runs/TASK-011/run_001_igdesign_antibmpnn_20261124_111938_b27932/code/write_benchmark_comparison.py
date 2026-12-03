#!/usr/bin/env python3
"""S_benchmark_comparison: executed results vs released CSV reference values."""
import csv
import json
import os

TASK = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign"
RAW = os.path.join(TASK, "results", "raw")

# Released positive-control scRMSD (benchmark reference.md, transcribed from hashed CSV)
RELEASED = {
    "ABB2": [0.4138, 0.4536, 0.5041, 0.4705, 0.4109],
    "ABB3": [0.4568, 0.3973, 1.5672, 1.1488, 0.7100],
    "ABB3-LM": [0.5392, 0.4715, 1.1320, 0.8769, 0.6760],
    "ESMFold": [1.0242, 2.6093, 3.6162, 2.9159, 1.5575],
}

aar3 = json.load(open(os.path.join(RAW, "igdesign_hcdr3_aar.json")))
aar123 = json.load(open(os.path.join(RAW, "igdesign_hcdr123_aar.json")))
met = json.load(open(os.path.join(RAW, "boltz2_metrics.json")))["results"]

rows = []
# AAR comparisons (no published per-case AAR for this CSV; published metric context from preprint)
rows.append({
    "metric": "HCDR3 AAR (IgDesign masked native reconstruction)", "scope": "executed, HCDR3-only, 1-shot",
    "executed_value": aar3["one_shot"]["hcdr3_aar"], "reference_value": "not published per-case in CSV",
    "reference_scope": "IgDesign preprint reconstruction benchmark (aggregate)", "direction": "higher"})
rows.append({
    "metric": "HCDR3 AAR (IgDesign masked native reconstruction)", "scope": "executed, HCDR3-only, max over 100",
    "executed_value": aar3["pool_summary"]["hcdr3"]["max"], "reference_value": "not published per-case in CSV",
    "reference_scope": "IgDesign preprint reconstruction benchmark (aggregate)", "direction": "higher"})
rows.append({
    "metric": "HCDR1 AAR", "scope": "executed, HCDR123, 1-shot",
    "executed_value": aar123["one_shot"]["hcdr1_aar"], "reference_value": "not published per-case in CSV",
    "reference_scope": "IgDesign preprint aggregate", "direction": "higher"})
rows.append({
    "metric": "HCDR1 AAR", "scope": "executed, HCDR123, max over 100",
    "executed_value": aar123["pool_summary"]["hcdr1"]["max"], "reference_value": "not published per-case in CSV",
    "reference_scope": "IgDesign preprint aggregate", "direction": "higher"})
rows.append({
    "metric": "HCDR2 AAR", "scope": "executed, HCDR123, 1-shot",
    "executed_value": aar123["one_shot"]["hcdr2_aar"], "reference_value": "not published per-case in CSV",
    "reference_scope": "IgDesign preprint aggregate", "direction": "higher"})
rows.append({
    "metric": "HCDR2 AAR", "scope": "executed, HCDR123, max over 100",
    "executed_value": aar123["pool_summary"]["hcdr2"]["max"], "reference_value": "not published per-case in CSV",
    "reference_scope": "IgDesign preprint aggregate", "direction": "higher"})
rows.append({
    "metric": "HCDR3 AAR", "scope": "executed, HCDR123, 1-shot",
    "executed_value": aar123["one_shot"]["hcdr3_aar"], "reference_value": "not published per-case in CSV",
    "reference_scope": "IgDesign preprint aggregate", "direction": "higher"})
rows.append({
    "metric": "HCDR3 AAR", "scope": "executed, HCDR123, max over 100",
    "executed_value": aar123["pool_summary"]["hcdr3"]["max"], "reference_value": "not published per-case in CSV",
    "reference_scope": "IgDesign preprint aggregate", "direction": "higher"})

# scRMSD comparisons: released predictor rows vs executed Boltz2 protocol (native control)
nat = met["native_reference"]
exec_regions = [nat["hcdr1_scrmsd"], nat["hcdr2_scrmsd"], nat["hcdr3_scrmsd"],
                nat["hcdr123_scrmsd"], nat["fv_scrmsd"]]
regnames = ["HCDR1", "HCDR2", "HCDR3", "HCDR123", "Fv"]
for pred, vals in RELEASED.items():
    for rn, ev, rv in zip(regnames, exec_regions, vals):
        rows.append({
            "metric": f"{rn} scRMSD (A)", "scope": f"executed Boltz2 native control vs released {pred} positive control",
            "executed_value": ev, "reference_value": rv,
            "reference_scope": f"released CSV {pred} row (different predictor/protocol; reference context only)",
            "direction": "lower"})

# candidate summary rows
for mid, r in sorted(met.items(), key=lambda kv: kv[1]["fv_scrmsd"]):
    rows.append({
        "metric": "candidate Fv scRMSD (A)", "scope": f"executed Boltz2, {mid}",
        "executed_value": r["fv_scrmsd"], "reference_value": nat["fv_scrmsd"],
        "reference_scope": "same-protocol native control", "direction": "lower"})

out = os.path.join(TASK, "results", "benchmark_comparison.csv")
with open(out, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["metric", "scope", "executed_value", "reference_value",
                                      "reference_scope", "direction"])
    w.writeheader()
    w.writerows(rows)
print("wrote", out, "rows:", len(rows))
