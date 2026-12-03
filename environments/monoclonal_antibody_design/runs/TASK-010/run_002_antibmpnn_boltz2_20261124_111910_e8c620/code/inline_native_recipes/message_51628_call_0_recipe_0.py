# Build fixed_positions + chain_id jsonl for ALL 75 complexes now (usable for W2_S1 directly).
# Rule: design chain = heavy; fixed = all H residues EXCEPT native H3 (mapped via sequence-identity check;
# when pdb H seq != feature seq, align).
import json, os
import torch, numpy as np
import torch.serialization, numpy.core.multiarray as _mm
for g in (_mm._reconstruct,_mm.scalar,np.ndarray,np.dtype,np.dtypes.Float32DType,np.dtypes.Float64DType,np.dtypes.Int64DType,np.dtypes.Int32DType,np.dtypes.BoolDType,np.dtypes.UInt8DType):
    try: torch.serialization.add_safe_globals([g])
    except Exception: pass
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design'
SEQ3TO1={'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
maps=json.load(open(R+'/prep/mapping_tables.json'))
outdir=R+'/runs_w2/antibmpnn_inputs'; os.makedirs(outdir, exist_ok=True)
fixed_entries=[]; chain_entries=[]; stats={'exact':0,'aligned':0,'fail':[]}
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
for cid,m in maps.items():
    pdb=m['pdb_path']; toks=cid.split('_'); heavy=toks[1]; light=toks[2]; ag=toks[3] if len(toks)>3 else None
    res={}
    for line in open(pdb):
        if line.startswith('ATOM') and line[12:16].strip()=='CA' and line[21]==heavy:
            num=(int(line[22:26]), line[26].strip())
            res[num]=SEQ3TO1.get(line[17:20].strip(),'X')
    nums=sorted(res); pdb_seq=''.join(res[n] for n in nums)
    feat=torch.load(m['feature_path'],map_location='cpu')
    full=feat['heavy_sequence']
    h3_idx=np.where(np.asarray(feat['cdr_masks']['imgt']['heavy'])==2)[0]
    if pdb_seq==full:
        h3_pdb=[nums[i] for i in h3_idx]; stats['exact']+=1
    else:
        mp=nw(pdb_seq,full)
        h3_pdb=[]
        for fi in h3_idx:
            pdi=[k for k,x in enumerate(mp) if x==fi]
            if pdi: h3_pdb.append(nums[pdi[0]])
        stats['aligned']+=1
        if len(h3_pdb)!=len(h3_idx): stats['fail'].append(cid); continue
    h3_set={n[0] for n in h3_pdb}
    fixed_H=[n[0] for n in nums if n[0] not in h3_set]
    fixed_entries.append({"pdb": os.path.basename(pdb), "fixed": {"H": [str(x) for x in fixed_H], light: "all", **({ag: "all"} if ag else {})} , "designable_h3": [str(n[0]) for n in h3_pdb]})
    chain_entries.append({"pdb": os.path.basename(pdb), "chains": {"designed": ["H"], "fixed": [c for c in (light, ag) if c]}})
with open(outdir+'/fixed_positions.jsonl','w') as f:
    for e in fixed_entries: f.write(json.dumps(e)+"\n")
with open(outdir+'/chain_id.jsonl','w') as f:
    for e in chain_entries: f.write(json.dumps(e)+"\n")
json.dump(stats, open(outdir+'/stats.json','w'), indent=2)
print(stats)
