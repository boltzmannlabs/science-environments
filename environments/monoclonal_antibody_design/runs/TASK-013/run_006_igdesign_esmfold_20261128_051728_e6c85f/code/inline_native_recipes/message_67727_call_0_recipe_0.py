import sqlite3, json
from pathlib import Path
p="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/.execution/ledger.sqlite3"
c=sqlite3.connect(p)
cols=[r[1] for r in c.execute("pragma table_info(stages)")]
print("cols:",cols)
spec=json.loads(c.execute("select spec from stages where id='S6_report'").fetchone()[0])
print("workflow",spec.get("workflow"),"operation",spec.get("operation"),"endpoints",spec.get("required_endpoints"))
RUN=Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z")
s=json.loads((RUN/"execution/replacement_stage_s6_v2.json").read_text())
for k in ["workflow","operation","required_endpoints"]:
    s[k]=spec[k]
(RUN/"execution/replacement_stage_s6_v2.json").write_text(json.dumps(s,indent=2))
print("corrected:",s["workflow"],"|",s["operation"],"|",s["required_endpoints"])
