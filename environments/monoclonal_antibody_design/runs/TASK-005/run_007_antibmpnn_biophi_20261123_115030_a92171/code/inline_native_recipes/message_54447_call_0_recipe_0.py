import json
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
d = json.loads((ROOT/"research/monoclonal-evidence-reviewer-v2/result_review_run004_fresh.json").read_text())
print("top keys:", list(d.keys()))
for k in ("findings","evidence_artifacts_audited","disclosed_gaps_verification","next_actions_for_main","verdict","unresolved_required"):
    v=d.get(k)
    print(f"\n=== {k} ===")
    print(json.dumps(v, indent=1)[:6000] if v is not None else "(absent)")