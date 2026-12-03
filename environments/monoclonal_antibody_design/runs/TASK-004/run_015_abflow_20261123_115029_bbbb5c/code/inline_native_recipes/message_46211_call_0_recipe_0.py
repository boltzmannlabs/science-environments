# Verify prior frozen pools (steer pointers) for route-a eligibility: hashes, provenance, native-H3 exposure.
import json, hashlib, os
ROOT='/home/boltzmann10/MONOCLONAL_SUBAGENT/task_004_lcat_reference_fab_cdrh3_reconstruction/runs'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
for wf in ('wf1_abflow','wf2_diffab'):
    d=json.load(open(f'{ROOT}/{wf}/candidates_freeze.json'))
    print(f'=== {wf} ===')
    for k,v in d.items():
        if isinstance(v,(str,int,float)): print(' ',k,':',str(v)[:140])
    # find candidate list location
    for key in ('candidates','pool','frozen_candidates'):
        if key in d and isinstance(d[key],list):
            print('  candidate list key:',key,'n=',len(d[key]))
            c=d[key][0]
            print('  first candidate:',json.dumps(c)[:400])
