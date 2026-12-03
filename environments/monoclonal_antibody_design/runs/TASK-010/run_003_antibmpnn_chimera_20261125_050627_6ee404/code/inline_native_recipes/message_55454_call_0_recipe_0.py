from sci_tools import terminal
import json
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {ROOT}"
# Re-record the same leaf review against the current results snapshot (bundle bytes unchanged; only ledger evidence evolved).
p=f"{ROOT}/work/ledger_review_record.json"
d=json.load(open(p))
d["results_sha256"]="c5a37cb23106fbf293a63c4c754897501220f06eaa733de16bffc81ba6cfea57"
json.dump(d,open(p,'w'),indent=2)
r=terminal(f"""
{LED} record-review --file {p} 2>&1
echo '=== check-complete ==='; {LED} check-complete 2>&1 | /home/boltzmann10/anaconda3/bin/python -c "import json,sys;d=json.load(sys.stdin);print('complete',d['complete']);print('reasons',d['reasons'])"
""", timeout=30)
print(r["output"][:2000])
