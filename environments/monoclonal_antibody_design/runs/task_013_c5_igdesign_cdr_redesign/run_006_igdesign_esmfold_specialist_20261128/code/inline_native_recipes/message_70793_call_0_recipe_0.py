import json, hashlib
from pathlib import Path
D=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_13_18_20261128T051639Z/repair_20261128T134526Z/task13")
RUN=Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z")
leaf=json.loads((RUN/"research/antigen_researcher_reaffirmation_leaf.json").read_text())
# Build strict ledger import payload from verified leaf + canonical source details
canon=json.loads(json.load(open(D/"actual-native-return.json"))["summary"])
payload={
 "schema_version":"2.0",
 "task_id":"task_013_c5_igdesign_cdr_redesign",
 "run_id":"run_001_subagent_20261128T051639Z",
 "native_run_id":"sa-0-41d1507e",
 "phase":"research",
 "worker":"antigen-researcher-v2",
 "status":"completed",
 "scientific_execution_performed":False,
 "findings":leaf["findings"],
 "artifacts":[{"path":"research/antigen_researcher_reaffirmation_leaf.json",
               "sha256":hashlib.sha256((RUN/"research/antigen_researcher_reaffirmation_leaf.json").read_bytes()).hexdigest()}],
 "blockers":canon.get("blockers",[]),
 "next_action":canon.get("next_action",""),
}
p=RUN/"execution/reaffirmation_return_payload.json"
p.write_text(json.dumps(payload,indent=2))
print("payload written; findings:",len(payload["findings"]))
# verify handoff (strict schema)
import subprocess
r=subprocess.run(["/home/boltzmann10/anaconda3/bin/python",
 "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/skills/monoclonal-research-handoffs/scripts/verify_handoff.py",
 str(p),"--task-root",str(RUN),"--task-id","task_013_c5_igdesign_cdr_redesign",
 "--run-id","run_001_subagent_20261128T051639Z","--phase","research","--operational",
 "--expected-workers","antigen-researcher-v2"],capture_output=True,text=True)
print("EXIT",r.returncode); print(r.stdout[-2000:]); print(r.stderr[-2000:])
