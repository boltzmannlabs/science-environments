from sci_tools import terminal
RR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/benchmark_recovery_20261126T050919Z"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {RR}"
r=terminal(f"""
{LED} check-complete 2>&1 | /home/boltzmann10/anaconda3/bin/python -c \"import json,sys;d=json.load(sys.stdin);print('complete',d['complete']);print('reasons',d['reasons']);print('sha',d['results_sha256'][:12])\"
{LED} status 2>&1 | /home/boltzmann10/anaconda3/bin/python -c \"import json,sys;d=json.load(sys.stdin);print('undecided:',[f['id'] for f in d['findings'] if not f.get('decision')]);print('active not complete:',[(s['id'],s['state']) for s in d['stages'] if not s['superseded_by'] and s['state']!='completed']);print('reviews:',d['reviews'])\"
echo '=== recovery bundle ==='; ls -la {RR}/chimera_cdr_results/
""", timeout=30)
print(r["output"][:2500])
