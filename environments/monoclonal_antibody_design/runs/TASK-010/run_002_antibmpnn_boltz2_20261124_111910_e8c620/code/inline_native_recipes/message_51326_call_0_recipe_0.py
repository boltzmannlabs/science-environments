# 3skj: designed len 176 > n_var 128: chain selection picked wrong chain (176 ~ light+something?). Check chains.
import sys, glob
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design'
src=open(R+'/code/W1_S2_convert.py').read()
exec(src.split('maps = json.load')[0])
d=glob.glob(R+'/runs_w1_v2/diffab_design/3skj_I_M_F/codesign_single_h3/*/H_CDR3/0000.pdb')[0]
chains=parse_chains(d)
for ch, rl in chains.items():
    print(ch, len(rl))
import torch, numpy as np
feat=torch.load(R+'/inputs_external/chimera_data/complex_features/3skj_I_M_F.pt',map_location='cpu')
print('native heavy len', len(feat['heavy_ca_coords']), 'n_var', len(feat['cdr_masks']['imgt']['heavy']), 'light len', len(feat['light_ca_coords']))
# 3se9: chain match: heavy full = 225? check
feat2=torch.load(R+'/inputs_external/chimera_data/complex_features/3se9_H_L_G.pt',map_location='cpu')
d2=glob.glob(R+'/runs_w1_v2/diffab_design/3se9_H_L_G/codesign_single_h3/*/H_CDR3/0000.pdb')[0]
ch2=parse_chains(d2)
print('3se9 chains:', {c:len(v) for c,v in ch2.items()}, 'native heavy', len(feat2['heavy_ca_coords']), 'nvar', len(feat2['cdr_masks']['imgt']['heavy']))
