import json, hashlib
from pathlib import Path
R = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task1_subagent/execution")
RUN = R/"run_002_igdesign_codesign"
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
m = json.load(open(RUN/"raw/metrics_confidence_energy.json"))
rg = json.load(open(RUN/"raw/metrics_retention_geometry.json"))

# Apply frozen gate and ranking
ref_dg = (m["prodigy"]["REFERENCE"]["dG_VH_HER2"] + m["prodigy"]["REFERENCE"]["dG_VL_HER2"]) / 2
ref_iptm = m["records"]["REFERENCE"]["confidence"]["pair_iptm_VH_HER2"]
rows = []
for cid, v in m["records"].items():
    if cid == "REFERENCE": continue
    dg = (m["prodigy"][cid]["dG_VH_HER2"] + m["prodigy"][cid]["dG_VL_HER2"]) / 2
    iptm = (v["confidence"]["pair_iptm_VH_HER2"] + v["confidence"]["pair_iptm_VL_HER2"]) / 2
    r = v["retention"]
    passed = r["recall_A"] >= 0.5 and r["metric_B_loops"] >= 2/3 and v["clashes_lt2p2A"] <= 3
    rows.append({"candidate_id": cid, "mean_dG": round(dg, 3), "mean_pair_iptm": round(iptm, 4),
                 "recall_A": round(r["recall_A"], 3), "B": r["metric_B_loops"], "C": round(r["metric_C_pairs"], 3),
                 "clashes": v["clashes_lt2p2A"], "gate_pass": passed,
                 "delta_dG_vs_ref": round(dg - ref_dg, 3), "delta_iptm_vs_ref": round(iptm - ref_iptm, 4)})
passed = sorted([x for x in rows if x["gate_pass"]], key=lambda z: (z["mean_dG"], -z["mean_pair_iptm"]))
failed = [x for x in rows if not x["gate_pass"]]
print("REFERENCE mean dG:", round(ref_dg, 3), "mean pair ipTM:", round(ref_iptm, 4))
for i, x in enumerate(passed, 1): print(f"rank {i}:", x)
print("gate-failed:", [x["candidate_id"] for x in failed])
json.dump({"reference": {"mean_dG": ref_dg, "mean_pair_iptm": ref_iptm},
           "ranking": passed, "gate_failed": failed,
           "rule": "PASS gate recall_A>=0.5 AND loops>=2/3 AND clashes<=3; rank by mean Prodigy dG (VH-HER2, VL-HER2) ascending, tie-break higher mean pair ipTM"},
          open(RUN/"inputs/ranking_gate_result.json", "w"), indent=2)
print("written ranking_gate_result.json")
