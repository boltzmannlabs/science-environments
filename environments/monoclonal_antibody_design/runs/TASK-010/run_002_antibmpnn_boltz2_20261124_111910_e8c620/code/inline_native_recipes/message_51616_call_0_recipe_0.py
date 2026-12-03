import json, os
import torch, numpy as np
import torch.serialization, numpy.core.multiarray as _mm
for g in (_mm._reconstruct,_mm.scalar,np.ndarray,np.dtype,np.dtypes.Float32DType,np.dtypes.Float64DType,np.dtypes.Int64DType,np.dtypes.Int32DType,np.dtypes.BoolDType,np.dtypes.UInt8DType):
    try: torch.serialization.add_safe_globals([g])
    except Exception: pass
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design'
pdb=R+'/inputs_external/chimera_data/structures/2q8b.pdb'
SEQ3TO1={'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
res={}
for line in open(pdb):
    if line.startswith('ATOM') and line[12:16].strip()=='CA' and line[21]=='H':
        num=(int(line[22:26]), line[26].strip())
        res[num]=SEQ3TO1.get(line[17:20].strip(),'X')
nums=sorted(res)
pdb_h_seq=''.join(res[n] for n in nums)
feat=torch.load(R+'/inputs_external/chimera_data/complex_features/2q8b_H_L_A.pt',map_location='cpu')
full=feat['heavy_sequence']
h3_idx=np.where(np.asarray(feat['cdr_masks']['imgt']['heavy'])==2)[0]
print('pdb H len', len(pdb_h_seq), 'feature full', len(full), 'identical:', pdb_h_seq==full)
# feature numbering imgt resseqs for H3:
nb=feat['numbering']['imgt']['heavy']
h3_resseqs=[nb[i][0] for i in h3_idx]
print('H3 IMGT resseqs:', h3_resseqs)
# PDB numbers of H3: if pdb_h_seq==full then residue i in feature == nums[i] in pdb
if pdb_h_seq==full:
    h3_pdb_nums=[nums[i] for i in h3_idx]
    print('H3 PDB residue numbers:', h3_pdb_nums)
