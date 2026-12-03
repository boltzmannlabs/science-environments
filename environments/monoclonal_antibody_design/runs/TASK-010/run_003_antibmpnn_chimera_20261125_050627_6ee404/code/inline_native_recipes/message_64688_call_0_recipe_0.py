from sci_tools import terminal
import json, hashlib, os
NR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/single_target_4g6j_20261126T072534Z"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {NR}"
def sha(p):return hashlib.sha256(open(p,'rb').read()).hexdigest()
r=terminal(f"""
{LED} check-complete 2>&1 | /home/boltzmann10/anaconda3/bin/python -c \"import json,sys;d=json.load(sys.stdin);print('LEDGER',d['complete'],d['reasons'])\"
{LED} status 2>&1 | /home/boltzmann10/anaconda3/bin/python -c \"import json,sys;d=json.load(sys.stdin);print('undecided',[f['id'] for f in d['findings'] if not f.get('decision')]);print('reviews',[(x.get('run_id'),x.get('verdict')) for x in d['reviews']]);print('not-completed',[(s['id'],s['state']) for s in d['stages'] if not s['superseded_by'] and s['state']!='completed'])\"
echo '=== bundle drift vs review manifest ==='
/home/boltzmann10/anaconda3/bin/python - <<'PY'
import json,hashlib
NR='{NR}'
man=json.load(open(NR+'/work/review_manifest.json'))
d=[a['path'].split('/')[-1] for a in man['artifacts'] if hashlib.sha256(open(a['path'],'rb').read()).hexdigest()!=a['sha256']]
print('drift:',d or 'NONE')
PY
echo '=== single case only ==='; grep -rl '4g6j_H_L_A' {NR}/chimera_cdr_results/*.csv | wc -l
echo '=== procs ==='; ps aux | grep -cE '[R]unning_AntiBMPNN|[b]oltz predict'
echo '=== deliverables ==='; ls -1 {NR}/chimera_cdr_results/
""", timeout=30)
print(r["output"][:2500])
