from sci_tools import terminal
import json, hashlib
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {ROOT}"
r=terminal(f"""
echo '=== scientific ledger ==='; {LED} check-complete 2>&1 | /home/boltzmann10/anaconda3/bin/python -c "import json,sys;d=json.load(sys.stdin);print('complete',d['complete'],'reasons',d['reasons'],'sha',d['results_sha256'][:12])"
{LED} status 2>&1 | /home/boltzmann10/anaconda3/bin/python -c "import json,sys;d=json.load(sys.stdin);print('reviews:',[(x.get('run_id'),x.get('phase'),x.get('verdict')) for x in d['reviews']]);print('not-completed stages:',[(s['id'],s['state']) for s in d['stages'] if not s['superseded_by'] and s['state']!='completed'])"
echo '=== bundle drift ==='
/home/boltzmann10/anaconda3/bin/python - <<'PY'
import json,hashlib,os
root='{ROOT}'
man=json.load(open(root+'/work/post_validation_review_manifest.json'))
d=[a['path'].split('/')[-1] for a in man['artifacts'] if hashlib.sha256(open(a['path'],'rb').read()).hexdigest()!=a['sha256']]
print('drift:',d or 'NONE')
PY
echo '=== Boltz state ==='
OUT={ROOT}/runs_w2/boltz2_predictions
echo -n '.done='; ls -1 $OUT/*.done 2>/dev/null | wc -l
echo -n '.invalid_done='; ls -1 $OUT/*.invalid_done 2>/dev/null | wc -l
echo -n 'valid='; ls -1 $OUT/boltz2_validated/*.valid 2>/dev/null | wc -l
""", timeout=30)
print(r["output"][:2500])
