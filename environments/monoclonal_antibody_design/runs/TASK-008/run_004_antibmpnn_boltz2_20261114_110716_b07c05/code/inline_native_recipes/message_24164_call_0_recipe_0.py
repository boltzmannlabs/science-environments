import torch
f=torch.load('/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_008_egfr_scfv_design/run_002/inputs/execution_records/raw/epitope_local_v2/preflight/features/t008_r002_epitope_local_v2_platform.pt',map_location='cpu',weights_only=False)
dm=f['design_mask']
flat=dm.flatten().tolist() if isinstance(dm,torch.Tensor) else dm
keys=[str(k) for k in f['residue_keys']]
print('len flat:',len(flat),'Trues:',sum(1 for x in flat if x),'len keys:',len(keys))
idx=[i for i,x in enumerate(flat) if x]
pos=[keys[i].rsplit(':',2)[-2]+':'+keys[i].rsplit(':',2)[-1] for i in idx if i<len(keys)]
print('designed positions:',pos)
# expected 43: H 8+7+13=28, L 6+3+9=18? wait: H CDR1 26-33=8, CDR2 51-57=7, CDR3 96-108=13 -> 28; L 27-32=6, 50-52=3, 89-97=9 -> 18; total 46
print('expected from windows: H', (33-26+1)+(57-51+1)+(108-96+1), 'L', (32-27+1)+(52-50+1)+(97-89+1))
