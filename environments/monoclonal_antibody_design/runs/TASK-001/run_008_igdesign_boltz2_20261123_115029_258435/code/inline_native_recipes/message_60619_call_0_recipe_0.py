import json, hashlib, shutil
from pathlib import Path
SRC = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task1_subagent/execution")
V2 = SRC/"execution_closure_v2"
# copy FRR record + prior dispositions into rebuilt root
for f in ("FRR_review_record.json","RR2_dispositions.md"):
    shutil.copy2(SRC/"result_review"/f, V2/"result_review"/f)
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
receipt = {
  "worker": "monoclonal-evidence-reviewer-v2",
  "run_id": "sa-0-a77d06e1", "native_run_id": "sa-0-a77d06e1",
  "phase": "result_review", "verdict": "accept_with_notes",
  "plan_sha256": "2d53c9e9554be4bc8e8fe2fe024cee6ed03354faf67bd397cafa4f758897289e",
  "results_sha256": "1dccf95458f5f7b17b2094a1e5ecd91911cec15775de177aaf5fbe83d8ed3ddb",
  "unresolved_required": [],
  "notes": "Fresh post-rebuild result review via antibody-specialist-v2 sa-0-4d2898ea -> coordinator sa-0-2e70fd24 -> reviewer sa-0-a77d06e1. FRR-001..007 + COORD-FRR-001/002, zero blocking; the two RR2 warnings (D-008 ipTM discordance in report prose; reference ipTM VH-only basis) already dispositioned as additive errata in result_review/RR2_dispositions.md; no artifact change needed. On-disk FRR record hash 6060015e... is authoritative (leaf self-reported the same; runtime write receipt carried a different serialization).",
  "artifacts": [
    {"path": "run_002_igdesign_codesign/her2_results/report.md", "sha256": sha(V2/"run_002_igdesign_codesign/her2_results/report.md")},
    {"path": "result_review/FRR_review_record.json", "sha256": sha(V2/"result_review/FRR_review_record.json")},
  ]
}
json.dump(receipt, open(V2/"frr_review_receipt.json","w"), indent=2)
print("report sha:",receipt['artifacts'][0]['sha256'])
print("FRR sha:",receipt['artifacts'][1]['sha256'])
