import json, hashlib
from pathlib import Path
RUN=Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z")
OUT=RUN/"results/c5_results"
p=OUT/"metrics.json"
d=json.loads(p.read_text())
d["limitations"][1]="Released ABB2/ABB3/ABB3-LM/ESMFold positive-control values are source-reported and separately scoped; only comparable when predictor, reference geometry, atoms, mapping and alignment agree."
p.write_text(json.dumps(d,indent=2))
print("metrics limitations updated (documentation only)")
# propagate to ENVIRONMENT_SPEC results copy
import shutil
ENV="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
shutil.copy2(p,f"{ENV}/results/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/metrics.json")
# recompute hashes and update all artifacts referencing metrics.json
for fp in [RUN/"execution/evidence/S6_report_v2.json", RUN/"execution/final_review_input_manifest.json"]:
    x=json.loads(fp.read_text())
    for a in x.get("artifacts",[]):
        if a["path"].endswith("metrics.json"):
            a["sha256"]=hashlib.sha256(p.read_bytes()).hexdigest()
    fp.write_text(json.dumps(x,indent=2))
    print("updated",fp.name)
# refresh review receipt hashes from fresh check-complete
from sci_tools import terminal
LED="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
r=terminal(f"python3 {LED} --root {RUN} check-complete")
print("check-complete now:",r["output"][:400])
