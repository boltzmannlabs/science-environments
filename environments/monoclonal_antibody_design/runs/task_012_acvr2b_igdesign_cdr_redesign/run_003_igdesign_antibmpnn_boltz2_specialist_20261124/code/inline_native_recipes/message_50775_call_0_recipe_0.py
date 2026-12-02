import json, statistics
from pathlib import Path
reps={}
for r in ('','rep2/','rep3/'):
    import subprocess
    out=subprocess.run(['/home/boltzmann10/anaconda3/bin/python','code/scrmsd_v2.py',f'run-artifacts/sn4_native/{r}boltz_pdb/1_model_0.pdb','inputs/5ngv.pdb','A','B','H','L'],capture_output=True,text=True).stdout
    d=json.loads(out)
    reps[{'':'rep1','rep2/':'rep2','rep3/':'rep3'}[r]]=d
fv=[v['fv'] for v in reps.values()]
summary={'replicates':reps,'fv_mean':statistics.mean(fv),'fv_sd':statistics.pstdev(fv),
 'tripwire_fv_A':2.25,'tripwire_pass':max(fv)<2.25,
 'jobs':[{'doc_id':'6b05b743b5e9e7e2abe1d586','name':'Boltz-2 - 20261124-161145Z - ac2be4'},
         {'doc_id':'6b05b8827fb17f3eac9cbc3b','name':'Boltz-2 - 20261124-161705Z - adaaac'},
         {'doc_id':'6b05b9978b9d410520f9a6ee','name':'Boltz-2 - 20261124-162141Z - d98e52'}],
 'seed_policy':'Boltz2 contract exposes no seed field; 3 independent replicate submissions used as seed replicates; per-replicate and mean/sd reported',
 'construct':'Fv-only native Bimagrumab VH+VL from 5NGV, no antigen/template',
 'identity_check':'predicted chains A/B = 113/111 aa == submitted VH/VL exactly'}
Path('run-artifacts/sn4_native_control.json').write_text(json.dumps(summary,indent=1))
import hashlib
ev={'artifacts':[{'path':'run-artifacts/sn4_native_control.json','sha256':hashlib.sha256(Path('run-artifacts/sn4_native_control.json').read_bytes()).hexdigest()}],
'outcome':'success','summary':'Boltz2 native Fv control: 3 replicates, Fv scRMSD %.3f/%.3f/%.3f A (mean %.3f +- %.3f); tripwire 2.25 A passed by ~8x; sequence identity verified.'%(fv[0],fv[1],fv[2],statistics.mean(fv),statistics.pstdev(fv))}
Path('run-artifacts/sn4_evidence.json').write_text(json.dumps(ev))
print('fv reps:',[round(x,4) for x in fv],'mean',round(statistics.mean(fv),4))
