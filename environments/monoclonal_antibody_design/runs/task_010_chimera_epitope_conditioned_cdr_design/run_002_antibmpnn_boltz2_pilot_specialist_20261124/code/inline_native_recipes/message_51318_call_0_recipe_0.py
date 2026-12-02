import sys, glob, json
src=open('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/code/W1_S2_convert.py').read()
exec(src.split('maps = json.load')[0])
import numpy as np, torch
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design'
FEAT_DIR=R+'/inputs_external/chimera_data/complex_features'
for cid in ['3se9_H_L_G','3skj_I_M_F']:
    feat=torch.load(FEAT_DIR+f'/{cid}.pt',map_location='cpu')
    n_var=len(feat['cdr_masks']['imgt']['heavy'])
    h3=np.where(np.asarray(feat['cdr_masks']['imgt']['heavy'])==2)[0]
    native_h3=''.join(feat['heavy_sequence'][i] for i in h3)
    d=glob.glob(R+f'/runs_w1_v2/diffab_design/{cid}/codesign_single_h3/*/H_CDR3/0000.pdb')[0]
    chains=parse_chains(d)
    best=min(chains, key=lambda ch: abs(len(chains[ch])-len(feat['heavy_ca_coords'])))
    res=chains[best]
    dseq=''.join(SEQ3TO1.get(r[1],'X') for r in res)
    print(cid,'designed len',len(dseq),'n_var',n_var,'H3 len',len(h3))
    print('  native H3:',native_h3)
    m=align_designed_to_native(dseq, feat['heavy_sequence'][:n_var])
    unmapped_h3=[i for i in h3 if i not in [x for x in m if x is not None]]
    print('  H3 positions unmapped:', unmapped_h3)
