import json
from pathlib import Path
R = Path("results/task_009_trem2_scfv_design/run_003_agcdr_backbone")
inv = [{"path": str(p.relative_to(R)), "bytes": p.stat().st_size} for p in sorted(R.rglob("*")) if p.is_file()]
json.dump({"run_id": "run_003_agcdr_backbone", "saved_artifacts": inv}, open(R / "saved_artifacts.json", "w"), indent=1)
print("saved_artifacts refreshed:", len(inv), "files")
rj = json.load(open(R / "run.json"))
print("run.json status:", rj["status"], "| outcome monitor_state retained")
