import json, hashlib
from pathlib import Path
R = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task1_subagent/execution")
ev = json.load(open(R/"S3_evidence.json"))
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
base = R/"run_002_igdesign_codesign/raw/ev0_reference_records"
extra = [
  base/"ev0_boltz_attempt3.log",
  base/"attempt_1_invalid_fasta/ev0_boltz.log",
  base/"attempt_2_missing_msa/ev0_boltz_attempt2.log",
  base/"attempt_2_missing_msa/boltz_run_attempt2/boltz_results_reference_trimer/processed/manifest.json",
]
have = {a["path"] for a in ev["artifacts"]}
for p in extra:
    rel = str(p.relative_to(R))
    if rel not in have:
        ev["artifacts"].append({"path": rel, "sha256": sha(p)})
json.dump(ev, open(R/"S3_evidence.json","w"), indent=2)
print("artifacts now:", len(ev["artifacts"]))
