from sci_tools import terminal
NR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/single_target_4g6j_20261126T072534Z"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {NR}"
r=terminal(f"""
{LED} reconcile 2>&1 | /home/boltzmann10/anaconda3/bin/python -c \"import json,sys;d=json.load(sys.stdin);print([(x['stage'],x['state'],x['receipt'].get('returncode')) for x in d['changes']])\"
{LED} status 2>&1 | /home/boltzmann10/anaconda3/bin/python -c \"import json,sys;d=json.load(sys.stdin);print([(s['id'],s['state']) for s in d['stages']])\"
echo '=== ST5 fail ==='; tail -5 {NR}/.execution/attempts/fb5e774ade5440238a9517019e929b3d/output.log
""", timeout=30)
print(r["output"][:2000])
