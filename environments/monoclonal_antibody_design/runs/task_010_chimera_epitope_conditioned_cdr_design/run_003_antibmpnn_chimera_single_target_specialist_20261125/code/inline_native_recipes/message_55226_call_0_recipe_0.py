from sci_tools import terminal
import json
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {ROOT}"
p=f"{ROOT}/work/ledger_review_record.json"
d=json.load(open(p))
d["results_sha256"]="32c8ecb3a84e807a574b5bfe05b74ad82ba02cb1f3c42339dbcfd4da338571f0"
with open(p,'w') as f: json.dump(d,f,indent=2)
r = terminal(f"{LED} record-review --file {p} 2>&1", timeout=30)
print(r["output"][:2000])
