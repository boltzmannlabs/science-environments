from sci_tools import terminal
import json
RR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/benchmark_recovery_20261126T050919Z"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {RR}"
r=terminal(f"""
{LED} check-complete 2>&1 | /home/boltzmann10/anaconda3/bin/python -c \"import json,sys;d=json.load(sys.stdin);print('LEDGER_COMPLETE',d['complete'],d['reasons'])\"
{LED} status 2>&1 | /home/boltzmann10/anaconda3/bin/python -c \"import json,sys;d=json.load(sys.stdin);print('stages',[(s['id'],s['state']) for s in d['stages'] if not s['superseded_by']]);print('reviews',[(x.get('run_id'),x.get('verdict')) for x in d['reviews']]);print('undecided',[f['id'] for f in d['findings'] if not f.get('decision')]);print('n_findings',len(d['findings']))\"
{LED} ready 2>&1 | /home/boltzmann10/anaconda3/bin/python -c \"import json,sys;print('ready',[x['id'] for x in json.load(sys.stdin)])\"
echo '=== held arms blockers present ==='; grep -o 'WF-RECOVER-[BC][^\\.]*' {RR}/chimera_cdr_results/report.md | head -4
echo '=== monitor ==='; /home/boltzmann10/anaconda3/bin/python -c \"import json;d=json.load(open('{RR}/monitor/latest.json'));print('monitor',d.get('completion'))\"
""", timeout=30)
print(r["output"][:2500])
