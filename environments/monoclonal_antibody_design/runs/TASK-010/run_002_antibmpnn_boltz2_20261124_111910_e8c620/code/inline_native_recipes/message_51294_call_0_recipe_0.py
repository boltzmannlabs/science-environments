# Diagnose 2q8b alignment quality: compare designed var seq vs native var seq identity
import sys
sys.argv=['x']
exec(open('code/W1_S2_convert.py').read().split('maps = json.load')[0])
import numpy as np, torch, json, os
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design'
FEAT_DIR=R+'/inputs_external/chimera_data/complex_features'
feat=torch.load(FEAT_DIR+'/2q8b_H_L_A.pt',map_location='cpu')
native_var=feat['heavy_sequence'][:112]
import glob
d=glob.glob(R+'/runs_w1_v2/diffab_design/2q8b_H_L_A/codesign_single_h3/*/H_CDR3/0000.pdb')[0]
chains=parse_chains(d)
best=min(chains, key=lambda ch: abs(len(chains[ch])-199))
dseq=''.join(SEQ3TO1.get(r[1],'X') for r in chains[best])
print('designed len', len(dseq), 'native var len', len(native_var))
print('designed:', dseq)
print('native :', native_var)
mapping=align_designed_to_native(dseq, native_var)
ident=sum(1 for di,nj in enumerate(mapping) if nj is not None and dseq[di]==native_var[nj])
print('identity:', ident, '/', len(dseq))
