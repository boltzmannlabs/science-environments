from sci_tools import terminal
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {ROOT}"
r = terminal(f"""
echo '=== check-complete ==='; {LED} check-complete 2>&1 | /home/boltzmann10/anaconda3/bin/python -c "import json,sys;d=json.load(sys.stdin);print('complete',d['complete']);print('reasons',d['reasons']);print('results_sha',d['results_sha256'])"
echo '=== status summary ==='; {LED} status 2>&1 | /home/boltzmann10/anaconda3/bin/python -c "
import json,sys;d=json.load(sys.stdin)
print('active stages:')
for s in d['stages']:
    if not s['superseded_by']: print(' ',s['id'],s['state'])
print('reviews:',[(r.get('worker'),r.get('run_id'),r.get('verdict')) for r in d['reviews']])
print('worker coverage:',d['worker_coverage'])
"
echo '=== deliverables ==='; ls -la {ROOT}/chimera_cdr_results/
""", timeout=30)
print(r["output"][:4000])
