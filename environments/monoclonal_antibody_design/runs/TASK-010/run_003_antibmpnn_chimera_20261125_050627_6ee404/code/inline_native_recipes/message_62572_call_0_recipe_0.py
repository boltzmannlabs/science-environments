from sci_tools import terminal
import json
RR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/benchmark_recovery_20261126T050919Z"
r=terminal(f"""
/home/boltzmann10/anaconda3/bin/python - <<'PY'
import json,glob,os
RR='{RR}'
for f in sorted(glob.glob(RR+'/research_records/*.json')):
    d=json.load(open(f))
    print(os.path.basename(f),'|',d['worker'],'|',d['phase'],'|',d['native_run_id'])
    for a in d.get('artifacts',[])[:3]:
        print('   art:',a.get('path'))
PY
""", timeout=30)
print(r["output"][:4000])
