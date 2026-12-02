import sys, glob
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design'
src=open(R+'/code/W1_S2_convert.py').read()
exec(src.split('maps = json.load')[0])
import numpy as np, torch
FEAT_DIR=R+'/inputs_external/chimera_data/complex_features'
cid='3se9_H_L_G'
feat=torch.load(FEAT_DIR+f'/{cid}.pt',map_location='cpu')
n_var=len(feat['cdr_masks']['imgt']['heavy'])
h3=np.where(np.asarray(feat['cdr_masks']['imgt']['heavy'])==2)[0]
nv=feat['heavy_sequence'][:n_var]
d=glob.glob(R+f'/runs_w1_v2/diffab_design/{cid}/codesign_single_h3/*/H_CDR3/0000.pdb')[0]
chains=parse_chains(d)
for ch,rl in chains.items():
    sq=''.join(SEQ3TO1.get(r[1],'X') for r in rl)
    mp=align_designed_to_native(sq,nv)
    ident=sum(1 for di,nj in enumerate(mp) if nj is not None and sq[di]==nv[nj])
    h3m=[i for i in h3 if i in {x for x in mp if x is not None}]
    print(ch, len(sq), 'ident', ident, 'h3 mapped', len(h3m),'/',len(h3))
print('native H3:', ''.join(feat['heavy_sequence'][i] for i in h3))
print('designed H chain seq:', ''.join(SEQ3TO1.get(r[1],'X') for r in chains['H']))
