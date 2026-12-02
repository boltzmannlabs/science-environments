import torch
pt=torch.load('/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_008_egfr_scfv_design/run_002/inputs/execution_records/raw/epitope_local_v2/preflight/features/t008_r002_epitope_local_v2_platform.pt',map_location='cpu',weights_only=False)
f=pt['features']
dm=f['design_mask']
print('design_mask type/shape:',type(dm),getattr(dm,'shape',None),getattr(dm,'dtype',None))
flat=dm.flatten().tolist() if isinstance(dm,torch.Tensor) else dm
print('len flat:',len(flat),'Trues:',sum(1 for x in flat if x))
keys=[str(k) for k in f['residue_keys']]
if len(flat)!=len(keys):
    print('LEN MISMATCH flat vs keys:',len(flat),len(keys))
idx=[i for i,x in enumerate(flat) if x]
pos=[keys[i].rsplit(':',2)[-2]+':'+keys[i].rsplit(':',2)[-1] for i in idx if i<len(keys)]
print('designed positions:',pos)
