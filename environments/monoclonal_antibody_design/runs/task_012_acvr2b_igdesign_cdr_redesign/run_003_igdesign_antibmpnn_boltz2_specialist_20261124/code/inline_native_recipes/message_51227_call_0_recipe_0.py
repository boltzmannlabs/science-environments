import json, subprocess
from pathlib import Path
res={}
for d in sorted(Path('acvr2b_results/raw/boltz2').iterdir()):
    p=d/'seed1/boltz_pdb/1_model_0.pdb'
    if not p.exists(): continue
    out=subprocess.run(['/home/boltzmann10/anaconda3/bin/python','code/scrmsd_v2.py',str(p),'inputs/5ngv.pdb','A','B','H','L'],capture_output=True,text=True).stdout
    res[d.name]=json.loads(out)
    r=res[d.name]
    print('%-28s h1=%.3f h2=%.3f h3=%.3f h123=%.3f fv=%.3f'%(d.name,r['hcdr1'],r['hcdr2'],r['hcdr3'],r['hcdr123'],r['fv']))
Path('run-artifacts/struct_seed1_scrmsd.json').write_text(json.dumps(res,indent=1))
