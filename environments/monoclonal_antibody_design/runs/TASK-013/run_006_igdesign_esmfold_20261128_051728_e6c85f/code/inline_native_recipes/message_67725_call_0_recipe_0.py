import sqlite3, json
from pathlib import Path
p="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/.execution/ledger.sqlite3"
c=sqlite3.connect(p)
row=c.execute("select workflow,operation,required_endpoints from stages where id='S6_report'").fetchone()
print("registered:",row)
RUN=Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z")
s=json.loads((RUN/"execution/replacement_stage_s6_v2.json").read_text())
s["workflow"]=row[0]; s["operation"]=row[1]; s["required_endpoints"]=json.loads(row[2])
(RUN/"execution/replacement_stage_s6_v2.json").write_text(json.dumps(s,indent=2))
print("corrected spec:",s["workflow"],"|",s["operation"],"|",s["required_endpoints"])
