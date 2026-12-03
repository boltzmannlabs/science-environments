from pathlib import Path
import json
TASK=Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_008_egfr_scfv_design')
print("=== research dir ===")
for p in sorted((TASK/'research').iterdir()):
    print(' ',p.name, p.stat().st_size)
d=Path('/home/boltzmann10/.sci/subagent-runs')
# benchmark analyst native result
j=json.loads((d/'sa-2-936788c5.json').read_text())
res=j.get('result')
print("\n=== benchmark analyst result keys ===")
print(type(res), list(res.keys()) if isinstance(res,dict) else str(res)[:500])
if isinstance(res,dict):
    for k,v in res.items():
        print(' ',k,type(v).__name__, (len(v) if isinstance(v,(list,dict,str)) else v))
