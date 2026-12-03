from sci_tools import terminal
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {ROOT}"
r = terminal(f"""
{LED} check-complete 2>&1 | /home/boltzmann10/anaconda3/bin/python -c "import json,sys;d=json.load(sys.stdin);print('complete',d['complete'],'reasons',d['reasons'],'results_sha',d['results_sha256'][:12])"
echo '=== review leaf hash unchanged? ==='
/home/boltzmann10/anaconda3/bin/python -c "import hashlib;print(hashlib.sha256(open('{ROOT}/work/result_review/evidence_reviewer_record.json','rb').read()).hexdigest())"
""", timeout=30)
print(r["output"][:1000])
