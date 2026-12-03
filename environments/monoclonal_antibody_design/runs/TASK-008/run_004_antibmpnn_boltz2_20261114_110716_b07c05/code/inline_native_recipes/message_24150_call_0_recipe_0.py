import torch
pt=torch.load('/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_008_egfr_scfv_design/run_002/inputs/execution_records/raw/epitope_local_v2/preflight/features/t008_r002_epitope_local_v2_platform.pt',map_location='cpu',weights_only=False)
f=pt['features'] if isinstance(pt,dict) and 'features' in pt else pt
print('top keys:',list(f.keys())[:20])
k=f['residue_keys']
if isinstance(k,torch.Tensor): k=k.tolist()
print('type',type(k),'len',len(k))
if k and isinstance(k[0],(list,tuple)): k=k[0]
print('first 5:',k[:5])
print('H-keys sample:',[x for x in k if 'H' in str(x)][:3])
print('A-keys sample:',[x for x in k if str(x).startswith('A')][:3])
print('last 5:',k[-5:])
