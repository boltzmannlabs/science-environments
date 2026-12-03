# Root cause: earlier builder loop keyed 'fixed' dict by cid's OWN chains but I wrote light/ag from the WRONG iteration
# (dict entries were stored per pdb basename so shared pdb 3wkm collided, and the loop used first occurrence).
# Rebuild cleanly per complex from scratch.
import json, os
import torch, numpy as np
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
d=R+'/runs_w2/antibmpnn_inputs/per_complex'
for f in os.listdir(d): os.remove(os.path.join(d,f))
meta={}
for cid,m in maps.items():
    pdb=m['pdb_path']; base=os.path.basename(pdb); name=base[:-4]
    toks=cid.split('_'); heavy=toks[1]; light=toks[2]; ag=toks[3] if len(toks)>3 else None
    res={}
    for line in open(pdb):
        if line.startswith('ATOM') and line[12:16].strip()=='CA' and line[21]==heavy:
            res[(int(line[22:26]), line[26].strip())]=SEQ3TO1.get(line[17:20].strip(),'X')
    nums=sorted(res); pdb_seq=''.join(res[n] for n in nums)
    feat=torch.load(m['feature_path'],map_location='cpu')
    full=feat['heavy_sequence']
    h3_idx=np.where(np.asarray(feat['cdr_masks']['imgt']['heavy'])==2)[0]
    if pdb_seq==full:
        h3_pdb=[nums[i] for i in h3_idx]
    else:
        mp=nw(pdb_seq,full)
        h3_pdb=[]
        for fi in h3_idx:
            pdi=[k for k,x in enumerate(mp) if x==fi]
            if pdi: h3_pdb.append(nums[pdi[0]])
        if len(h3_pdb)!=len(h3_idx):
            known=[nums.index(n) for n in h3_pdb]
            span=set(range(min(known),max(known)+1))
            extras=[k for k in span if mp[k] is None]
            miss=[fi for fi in h3_idx if fi not in {x for x in mp if x is not None}]
            for k,fi in zip(sorted(extras), miss): h3_pdb.append(nums[k])
    assert len(h3_pdb)==len(h3_idx), cid
    h3_set={n[0] for n in h3_pdb}
    fixed_H=[n[0] for n in nums if n[0] not in h3_set]
    fixed={heavy:[str(x) for x in fixed_H], light:"all"}
    if ag: fixed[ag]="all"
    chains={name:{"designed":[heavy],"fixed":[c for c in (light,ag) if c]}}
    with open(f'{d}/{cid}.fixed.jsonl','w') as f: f.write(json.dumps({name: fixed})+"\n")
    with open(f'{d}/{cid}.chains.jsonl','w') as f: f.write(json.dumps(chains)+"\n")
    meta[cid]={'pdb':pdb,'name':name,'heavy':heavy,'light':light,'ag':ag,'designable_h3_resseqs':sorted(h3_set),'n_designable':len(h3_set)}
json.dump(meta, open(R+'/runs_w2/antibmpnn_inputs/meta.json','w'), indent=2)
print('rebuilt 75 per-complex jsonl pairs')
