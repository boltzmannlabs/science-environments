from sci_tools import terminal
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {ROOT}"
r = terminal(f"""
{LED} validate --stage W1_S4_package --evidence {ROOT}/work/w1s4_evidence.json 2>&1
echo '=== new ready ==='; {LED} ready 2>&1 | /home/boltzmann10/anaconda3/bin/python -c "import json,sys;d=json.load(sys.stdin);print([x['id'] for x in d])"
""", timeout=30)
print(r["output"][:3000])
