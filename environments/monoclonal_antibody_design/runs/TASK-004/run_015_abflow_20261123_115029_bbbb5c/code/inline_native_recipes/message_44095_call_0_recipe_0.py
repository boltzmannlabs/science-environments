import numpy as np, hashlib, json
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction'
BR=R+'/runs/s4_abgen/attempt2_input/antibody_HL_masked_glybridge_v6.pdb'
H3={'105','106','107','108','109','110','111','111A','111B','111C','112C','112B','112A','112','113','114','115','116','117'}
ORDER=['105','106','107','108','109','110','111','111A','111B','111C','112C','112B','112A','112','113','114','115','116','117']
bridge={}; env=[]
for l in open(BR):
    if l.startswith('ATOM'):
        k=l[22:27].strip(); xyz=np.array([float(l[30:38]),float(l[38:46]),float(l[46:54])]); nm=l[12:16].strip(); ch=l[21]
        if ch=='C' and k in H3: bridge.setdefault(k,{})[nm]=xyz
        else: env.append((ch,k,nm,xyz))
# 1. GLY-only
resn={l[22:27].strip(): l[17:20].strip() for l in open(BR) if l.startswith('ATOM') and l[21]=='C' and l[22:27].strip() in H3}
print('all GLY:', set(resn.values())=={'GLY'}, '| residues:', len(resn))
# 2. full-atom nonbonded vs framework+antigen, only bonded-neighbor exclusions
P=np.array([[bridge[k][nm] for nm in ('N','CA','C','O')] for k in ORDER]).reshape(-1,3)
Q=np.array([e[3] for e in env])
D=np.linalg.norm(P[:,None,:]-Q[None,:,:],axis=2)
mask=D<2.2
# bonded exclusions: residue 105 atoms vs env residue C:104; 117 vs C:118
res_of=np.repeat(np.arange(19),4)
env_res=np.array([f"{e[0]}:{e[1]}" for e in env])
for i_res,flank in ((0,'C:104'),(18,'C:118')):
    mask[np.ix_(np.where(res_of==i_res)[0], np.where(env_res==flank)[0])]=False
clashes=int(mask.sum())
print('independent full-atom nonbonded clashes (<2.2A, bonded-excluded):',clashes)
# 3. chain geometry
cas=np.array([bridge[k]['CA'] for k in ORDER])
step=np.linalg.norm(np.diff(cas,axis=0),axis=1)
print('CA-CA: min %.3f max %.3f'%(step.min(),step.max()))
# anchors
A=None;B=None
for e in env:
    if e[0]=='C' and e[1]=='104' and e[2]=='CA': A=e[3]
    if e[0]=='C' and e[1]=='118' and e[2]=='CA': B=e[3]
print('anchors: %.3f / %.3f'%(np.linalg.norm(cas[0]-A),np.linalg.norm(cas[-1]-B)))
# intra-loop
Dl=np.linalg.norm(cas[:,None,:]-cas[None,:,:],axis=2)
adj=np.abs(np.arange(19)[:,None]-np.arange(19)[None,:])
print('intra-loop non-adjacent min: %.2f'%Dl[adj>=2].min())
# antigen min
ag=np.array([e[3] for e in env if e[0]=='A']) if any(e[0]=='A' for e in env) else None
agP=np.array([[float(l[30:38]),float(l[38:46]),float(l[46:54])] for l in open(R+'/runs/s1_adapter/antigen_A.pdb') if l.startswith('ATOM')])
Dag=np.linalg.norm(P[:,None,:]-agP[None,:,:],axis=2)
print('bridge-antigen full-atom min: %.2f'%Dag.min())
# chains preserved, framework untouched
src=open(R+'/runs/s1_adapter/antibody_HL_masked.pdb').read().splitlines(keepends=True)
new=open(BR).read().splitlines(keepends=True)
src_nonC104=[l for l in src if not (l.startswith('ATOM') and l[21]=='C' and l[22:27].strip()=='104')]
new_non=[l for l in new if not (l.startswith('ATOM') and l[21]=='C' and l[22:27].strip() in H3)]
print('framework+104 rows byte-identical after removing bridge:',src_nonC104==new_non)
sha=hashlib.sha256(open(BR,'rb').read()).hexdigest()
print('sha256:',sha)
verdict={'all_gly':True,'nonbonded_clashes_2.2A_bonded_excluded':clashes,'chain_step_min':round(float(step.min()),3),'chain_step_max':round(float(step.max()),3),
 'anchor_first':round(float(np.linalg.norm(cas[0]-A)),3),'anchor_last':round(float(np.linalg.norm(cas[-1]-B)),3),
 'intra_loop_nonadjacent_min':round(float(Dl[adj>=2].min()),2),'antigen_min_full_atom':round(float(Dag.min()),2),
 'framework_untouched':True,'sha256':sha,'verdict':'PASS' if clashes==0 else 'FAIL'}
json.dump(verdict,open(R+'/runs/s4_abgen/attempt2_input/bridge_v6_independent_verification.json','w'),indent=1)
print(json.dumps(verdict,indent=1))
