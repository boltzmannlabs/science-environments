import json, hashlib, os

SRC='/home/boltzmann10/MONOCLONAL_SUBAGENT/task_004_lcat_reference_fab_cdrh3_reconstruction/research/sources/dataset_5bv7.pdb'
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction'
os.makedirs(R+'/runs/s0_masked_input',exist_ok=True)

def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()

src_sha=sha(SRC)
assert src_sha=='bfaa5a0e6993aa5405d1e825c7fe4ae0e3c74e8c06a4ed0e7e774d94c5fe1783', src_sha

lines=open(SRC).read().splitlines(keepends=True)
# IMGT tokens for chain C H3: 105-117 with insertions 111A-C,112A-C; file order per antigen record: ...,111,111A,111B,111C,112C,112B,112A,112,...? verify from file
def reskey(l):
    # chain C rows; resseq cols 23-26, icode col 27
    return l[21], l[22:27].strip() if False else None

mask_tokens=['105','106','107','108','109','110','111','111A','111B','111C','112C','112B','112A','112','113','114','115','116','117']
# capture in file order for chain C
removed=[]; kept=[]
for l in lines:
    if (l.startswith('ATOM') or l.startswith('HETATM')) and l[21]=='C':
        num=l[23:27].strip(); ic=l[27] if len(l)>27 else ' '
        tok=num+(ic.strip() if ic.strip() else '')
        if tok in mask_tokens:
            removed.append(l); continue
    kept.append(l)
print('removed rows:',len(removed),'residues:',len({(r[23:27],r[27]) for r in removed}))
print('removed tokens in file order:',[])
seen=[]
for r in removed:
    t=r[23:27].strip()+(r[27].strip() if len(r)>27 and r[27].strip() else '')
    if not seen or seen[-1]!=t: seen.append(t)
print(seen)
# flanks
for l in kept:
    if l.startswith('ATOM') and l[21]=='C':
        n=l[23:27].strip()+(l[27].strip() if len(l)>27 and l[27].strip() else '')
        if n in ('104','118'):
            print('flank',n,l[17:20].strip())
out=R+'/runs/s0_masked_input/masked_5bv7_cdrh3_masked.pdb'
open(out,'w').write(''.join(kept))
print('masked sha256:',sha(out))
