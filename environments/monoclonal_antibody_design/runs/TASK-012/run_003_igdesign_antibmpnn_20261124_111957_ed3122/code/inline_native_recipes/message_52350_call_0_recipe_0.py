import json, subprocess, statistics
from pathlib import Path
s1=json.loads(Path('run-artifacts/struct_seed1_scrmsd.json').read_text())
s2=json.loads(Path('run-artifacts/struct_seed2_scrmsd.json').read_text())
s3={}
final={}
for d in sorted(Path('acvr2b_results/raw/boltz2').iterdir()):
    p=d/'seed3/boltz_pdb/1_model_0.pdb'
    if not p.exists(): continue
    s3[d.name]=json.loads(subprocess.run(['/home/boltzmann10/anaconda3/bin/python','code/scrmsd_v2.py',str(p),'inputs/5ngv.pdb','A','B','H','L'],capture_output=True,text=True).stdout)
for name in s1:
    reps={r:s1[name][k] for r,s in (('s1',s1),('s2',s2),('s3',s3)) for k in ('hcdr1','hcdr2','hcdr3','hcdr123','fv') if True for r2 in [None]}
    # build per-region rep lists
    per={}
    for k in ('hcdr1','hcdr2','hcdr3','hcdr123','fv'):
        vals=[s1[name][k],s2[name][k],s3[name][k]]
        per[k]={'reps':vals,'mean':round(statistics.mean(vals),4),'sd':round(statistics.pstdev(vals),4)}
    final[name]=per
    print('%-28s fv %.3f+-%.3f | h3 %.3f+-%.3f | h123 %.3f+-%.3f'%(name,per['fv']['mean'],per['fv']['sd'],per['hcdr3']['mean'],per['hcdr3']['sd'],per['hcdr123']['mean'],per['hcdr123']['sd']))
Path('run-artifacts/struct_scrmsd_final.json').write_text(json.dumps(final,indent=1))
# native control comparison
sn4=json.loads(Path('run-artifacts/sn4_native_control.json').read_text())
print('native control fv mean %.4f'%sn4['fv_mean'])
