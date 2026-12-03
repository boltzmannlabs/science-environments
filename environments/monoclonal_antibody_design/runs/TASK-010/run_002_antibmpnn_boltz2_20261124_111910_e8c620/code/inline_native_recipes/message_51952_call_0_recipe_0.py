import torch, numpy as np, json, glob
import torch.serialization, numpy.core.multiarray as _mm
for g in (_mm._reconstruct,_mm.scalar,np.ndarray,np.dtype,np.dtypes.Float32DType,np.dtypes.Float64DType,np.dtypes.Int64DType,np.dtypes.Int32DType,np.dtypes.BoolDType,np.dtypes.UInt8DType):
    try: torch.serialization.add_safe_globals([g])
    except Exception: pass
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design'
fa=glob.glob(R+'/runs_w2/qual_pilot/seqs/*.fa')[0]
lines=open(fa).read().split('\n')
sample=[l for l in lines if l.startswith('>T=') or (not l.startswith('>') and l and not l.startswith('>'))]
designed=[l for l in lines[1:] if l and not l.startswith('>')][0]
feat=torch.load(R+'/inputs_external/chimera_data/complex_features/2q8b_H_L_A.pt',map_location='cpu')
native=feat['heavy_sequence']
# map designed (gap-filled 215) -> native 199 by removing gaps: designed has X at gap positions
native_gapfilled=[]
SEQ3TO1={}
lo=None
# rebuild native with gaps from pdb numbering
seen=[]; keys=set()
for line in open(R+'/inputs_external/chimera_data/structures/2q8b.pdb'):
    if line.startswith('ATOM') and line[12:16].strip()=='CA' and line[21]=='H':
        key=(int(line[22:26]), line[26].strip())
        if key not in keys: keys.add(key); seen.append((key, line[17:20].strip()))
alpha={'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
present={}
for (r,ic),rn in seen: present.setdefault(r,{})[ic]=alpha.get(rn,'X')
lo=min(r for r,_ in keys); hi=max(r for r,_ in keys)
ngf=[]
for r in range(lo,hi+1):
    if r in present:
        for ic in sorted(present[r]): ngf.append(present[r][ic])
    else: ngf.append('X')
ngf=''.join(ngf)
print('native gap-filled len', len(ngf), 'designed len', len(designed))
h3=np.where(np.asarray(feat['cdr_masks']['imgt']['heavy'])==2)[0]
# find H3 positions in gap-filled: feature idx -> var seq (no gaps); var seq = compact 112 first of native.
# compact index -> gap-filled index map
compact=[c for c in ngf if c!='X']
cmap={}
ci=0
for gi,c in enumerate(ngf):
    if c!='X': cmap[ci]=gi; ci+=1
h3_gi=[cmap[i] for i in h3]
diff=[gi for gi in range(len(ngf)) if designed[gi]!=ngf[gi] and ngf[gi]!='X']
print('framework diffs (excluding gaps):', [gi for gi in diff if gi not in set(h3_gi)])
print('native H3:', ''.join(ngf[gi] for gi in h3_gi))
print('designed H3:', ''.join(designed[gi] for gi in h3_gi))
