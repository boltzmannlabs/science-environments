from sci_tools import terminal
import json, hashlib
RR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/benchmark_recovery_20261126T050919Z"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {RR}"
r=terminal(f"""
{LED} status 2>&1 | /home/boltzmann10/anaconda3/bin/python -c \"import json,sys;d=json.load(sys.stdin);print('stages:',[(s['id'],s['state']) for s in d['stages'] if not s['superseded_by']]);print('reviews:',[(x.get('run_id'),x.get('verdict')) for x in d['reviews']]);print('undecided:',[f['id'] for f in d['findings'] if not f.get('decision')]);print('n_findings:',len(d['findings']))\"
echo '=== bundle integrity ==='
/home/boltzmann10/anaconda3/bin/python - <<'PY'
import json,hashlib,os
RR='{RR}';B=RR+'/chimera_cdr_results'
man=json.load(open(RR+'/work/recovery_review_manifest.json'))
d=[a['path'].split('/')[-1] for a in man['artifacts'] if hashlib.sha256(open(a['path'],'rb').read()).hexdigest()!=a['sha256']]
print('bundle drift:',d or 'NONE')
PY
echo '=== original science untouched ==='
sha256sum /home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/chimera_cdr_results/metrics.json | cut -d' ' -f1
echo '=== locks/procs ==='; ps aux | grep -cE '[b]oltz predict'; nvidia-smi --query-gpu=memory.free,utilization.gpu --format=csv,noheader
""", timeout=30)
print(r["output"][:3000])
