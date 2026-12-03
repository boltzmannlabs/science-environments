import sys, os, json
sys.path.insert(0, '/home/boltzmann10/lcat_task004/AbFlow')
os.chdir('/home/boltzmann10/lcat_task004/AbFlow')
from cal_metrics import cal_metrics
ref = '/home/boltzmann10/lcat_task004/run_5bv7_abflow/reference/native_5bv7.pdb'
mod = '/home/boltzmann10/lcat_task004/run_5bv7_abflow/gen_mcdr_1shot/5bv7_h3_000.pdb'
m = cal_metrics([mod, ref, 'C', 'B', ['A'], ['H1','H2','H3','L1','L2','L3']])
out = {k: (round(v,4) if isinstance(v,float) else v) for k,v in m.items() if isinstance(v,(int,float))}
print(json.dumps(out, indent=1))
json.dump(out, open('/home/boltzmann10/lcat_task004/run_5bv7_abflow/gen_mcdr_1shot/metrics_allcdrs.json','w'), indent=2)
