import sys, json
sys.path.insert(0, '/home/boltzmann10/lcat_task004/AbFlow')
from cal_metrics import cal_metrics
ref = '/home/boltzmann10/lcat_task004/run_5bv7_abflow/reference/native_5bv7.pdb'
# control 1: native vs native
m = cal_metrics([ref, ref, 'C', 'B', ['A'], ['H3']])
print('native-vs-native:', {k: round(v,4) for k,v in m.items() if isinstance(v,(int,float))})
# control 2: diffab grafted rank-1
m2 = cal_metrics(['/home/boltzmann10/lcat_task004/run_5bv7_diffab/gen_diffab_grafted/5bv7_diffab_g000.pdb', ref, 'C', 'B', ['A'], ['H3']])
print('diffab g000:', {k: round(v,4) for k,v in m2.items() if isinstance(v,(int,float))})
