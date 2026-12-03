import json, hashlib, os
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction'
MASK=R+'/runs/s0_masked_input/masked_5bv7_cdrh3_masked.pdb'
D=R+'/runs/s1_adapter'
os.makedirs(D,exist_ok=True)
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
lines=open(MASK).read().splitlines(keepends=True)
ab=[]; ag=[]
for l in lines:
    ch=l[21] if len(l)>21 else ' '
    if l.startswith(('ATOM','HETATM','TER','END')) or l.startswith('HEADER') or l.startswith('REMARK'):
        pass
    if l.startswith(('ATOM','HETATM')):
        if ch in ('C','B'): ab.append(l)
        elif ch=='A': ag.append(l)
# add TER/END
ab_p=D+'/antibody_HL_masked.pdb'; ag_p=D+'/antigen_A.pdb'
open(ab_p,'w').write(''.join(ab)+'TER\nEND\n')
open(ag_p,'w').write(''.join(ag)+'TER\nEND\n')
print('antibody residues:',len({(l[21],l[23:27],l[27]) for l in ab}), 'atoms:',len(ab))
print('antigen residues:',len({(l[23:27],l[27]) for l in ag}), 'atoms:',len(ag))
man={'antibody_pdb':ab_p,'antibody_sha256':sha(ab_p),'antigen_pdb':ag_p,'antigen_sha256':sha(ag_p),
     'frame':'same coordinate frame as source (split only, no transform)','source_masked':MASK,'source_masked_sha256':sha(MASK)}
json.dump(man,open(D+'/s1_manifest.json','w'),indent=1)
print(json.dumps(man,indent=1)[:600])
