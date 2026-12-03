import json, subprocess
from pathlib import Path
res=json.loads(Path('run-artifacts/struct_seed1_scrmsd.json').read_text())
out={}
for d in sorted(Path('acvr2b_results/raw/boltz2').iterdir()):
    p=d/'seed2/boltz_pdb/1_model_0.pdb'
    if not p.exists(): continue
    o=json.loads(subprocess.run(['/home/boltzmann10/anaconda3/bin/python','code/scrmsd_v2.py',str(p),'inputs/5ngv.pdb','A','B','H','L'],capture_output=True,text=True).stdout)
    out[d.name]=o
    r1,r2=res[d.name],o
    print('%-28s fv %.3f -> %.3f | h3 %.3f -> %.3f'%(d.name,r1['fv'],r2['fv'],r1['hcdr3'],r2['hcdr3']))
Path('run-artifacts/struct_seed2_scrmsd.json').write_text(json.dumps(out,indent=1))
