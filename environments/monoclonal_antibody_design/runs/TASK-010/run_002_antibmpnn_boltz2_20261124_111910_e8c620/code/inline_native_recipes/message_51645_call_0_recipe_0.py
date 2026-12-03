# Diagnose 2 failing complexes: alignment H3 mapping incomplete
import json, torch, numpy as np
import torch.serialization, numpy.core.multiarray as _mm
for g in (_mm._reconstruct,_mm.scalar,np.ndarray,np.dtype,np.dtypes.Float32DType,np.dtypes.Float64DType,np.dtypes.Int64DType,np.dtypes.Int32DType,np.dtypes.BoolDType,np.dtypes.UInt8DType):
    try: torch.serialization.add_safe_globals([g])
    except Exception: pass
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design'
maps=json.load(open(R+'/prep/mapping_tables.json'))
SEQ3TO1={'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
def nw(a,b):
    n,m=len(a),len(b); GAP=-2
    S=np.zeros((n+1,m+1),dtype=np.int32); ptr=np.zeros((n+1,m+1),dtype=np.int8)
    S[:,0]=np.arange(n+1)*GAP; S[0,:]=np.arange(m+1)*GAP
    for i in range(1,n+1):
        for j in range(1,m+1):
            diag=S[i-1,j-1]+(1 if a[i-1]==b[j-1] else -1); up=S[i-1,j]+GAP; left=S[i,j-1]+GAP
            best=max(diag,up,left); S[i,j]=best; ptr[i,j]=1 if best==diag else (2 if best==up else 3)
    i,j=n,m; mp=[None]*n
    while i>0 and j>0:
        if ptr[i,j]==1: mp[i-1]=j-1; i-=1; j-=1
        elif ptr[i,j]==2: i-=1
        else: j-=1
    return mp
for cid in ['7n4j_H_L_A','7sd5_H_L_A']:
    m=maps[cid]; pdb=m['pdb_path']; toks=cid.split('_'); heavy=toks[1]
    res={}
    for line in open(pdb):
        if line.startswith('ATOM') and line[12:16].strip()=='CA' and line[21]==heavy:
            res[(int(line[22:26]), line[26].strip())]=SEQ3TO1.get(line[17:20].strip(),'X')
    nums=sorted(res); pdb_seq=''.join(res[n] for n in nums)
    feat=torch.load(m['feature_path'],map_location='cpu')
    full=feat['heavy_sequence']
    h3_idx=np.where(np.asarray(feat['cdr_masks']['imgt']['heavy'])==2)[0]
    print(cid,'pdb_len',len(pdb_seq),'feat_len',len(full),'h3len',len(h3_idx))
    mp=nw(pdb_seq,full)
    mapped={x:i for i,x in enumerate(mp) if x is not None}
    missing=[int(i) for i in h3_idx if i not in mapped.values()]
    print('  missing H3 feature idx:', missing)
    # are duplicate mappings? insertion codes?
    icodes=set(n[1] for n in nums)
    print('  insertion codes present:', icodes != {''}, list(icodes)[:5])
