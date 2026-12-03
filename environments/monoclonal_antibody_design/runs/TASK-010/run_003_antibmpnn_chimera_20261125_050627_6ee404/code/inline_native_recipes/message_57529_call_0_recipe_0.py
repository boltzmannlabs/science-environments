from sci_tools import terminal
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {ROOT}"
r = terminal(f"""
{LED} check-complete 2>&1 | /home/boltzmann10/anaconda3/bin/python -c "import json,sys;d=json.load(sys.stdin);print('complete',d['complete'],'reasons',d['reasons'],'sha',d['results_sha256'][:12])"
{LED} status 2>&1 | /home/boltzmann10/anaconda3/bin/python -c "
import json,sys;d=json.load(sys.stdin)
print('active not completed:',[(s['id'],s['state']) for s in d['stages'] if not s['superseded_by'] and s['state']!='completed'])
print('reviews:',[(x.get('run_id'),x.get('verdict')) for x in d['reviews']])"
echo -n 'live science procs: '; ps aux | grep -cE '[b]oltz predict|[W]2_S2_boltz2'
echo -n 'deliverables: '; ls -1 {ROOT}/chimera_cdr_results/ | wc -l
""", timeout=30)
print(r["output"][:1500])
