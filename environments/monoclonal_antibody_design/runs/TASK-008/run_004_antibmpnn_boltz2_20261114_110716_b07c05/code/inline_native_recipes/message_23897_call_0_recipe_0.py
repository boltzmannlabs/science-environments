import torch
W='/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_008_egfr_scfv_design/run_002/inputs/execution_records/raw/epitope_local_v1'
d=torch.load(f'{W}/input/features/t008_r002_epitope_local_v1_platform.pt', map_location='cpu', weights_only=True)
print('keys:', sorted(d.keys()))
rk=d['residue_keys']; dm=d['design_mask'].bool(); em=d['epitope_mask'].bool(); roles=d['role_ids']
print('tokens:', len(rk), '| design:', int(dm.sum()), '| epitope:', int(em.sum()), '| roles:', torch.unique(roles, return_counts=True))
# residue key format sample
print('rk sample:', [str(x) for x in rk[:3]], [str(x) for x in rk[120:123]], [str(x) for x in rk[-3:]])
# map design positions to chain:filepos
def parse(k):
    s=str(k); c,_,n=s.rpartition(':'); return c, int(n.strip(' 0')) if not ('.' in n) else None
des=[(parse(rk[i])) for i in range(len(rk)) if dm[i]]
from collections import defaultdict
by=defaultdict(list)
for c,n in des: by[c].append(n)
for c in sorted(by): print('DESIGNED', c, sorted(by[c]))
epi=[(parse(rk[i])) for i in range(len(rk)) if em[i]]
epis=sorted(set(n for c,n in epi if c=='A'))
print('EPITOPE A count:', len(epis), epis==[348,349,352,381,383,407,408,410,411,414,416,417,437,439,440,442,464,465,466,467,468,469,470,471,472])
print('epitope exact match original 25:', epis==[348,349,352,381,383,407,408,410,411,414,416,417,437,439,440,442,464,465,466,467,468,469,470,471,472])
# framework anchors must NOT be designed
anchors={('H',22),('H',95),('L',23),('L',88)}
print('anchor Cys designed (must be False):', sorted(a for a in anchors if a in set(des)))
# aatype -> sequence at designed windows (verify motif content)
AA='ACDEFGHIKLMNPQRSTVWY'
idx=d['aatype'].long()
def seq_of(chain):
    out=[]
    for i in range(len(rk)):
        c,n=parse(rk[i])
        if c==chain: out.append((n, AA[idx[i]] if 0<=idx[i]<20 else 'X'))
    return sorted(out)
H=seq_of('H'); L=seq_of('L')
hs=''.join(a for _,a in H); ls=''.join(a for _,a in L)
print('H len', len(hs), 'L len', len(ls))
def sub(s, chain_pairs, a, b):
    m=dict(chain_pairs); return ''.join(m[i] for i in range(a,b+1) if i in m)
Hp=dict(H); Lp=dict(L)
print('builder HCDR1 (26-33):', sub(hs,Hp,26,33), ' | my Chothia H1 26-32:', sub(hs,Hp,26,32))
print('builder HCDR2 (51-57):', sub(hs,Hp,51,57), ' | my Chothia H2 52-56:', sub(hs,Hp,52,56))
print('builder HCDR3 (96-108):', sub(hs,Hp,96,108), ' | my Chothia H3 98-108:', sub(hs,Hp,98,108))
print('builder LCDR1 (27-32):', sub(ls,Lp,27,32), ' | my Chothia L1 24-34:', sub(ls,Lp,24,34))
print('builder LCDR2 (50-52):', sub(ls,Lp,50,52), ' | my Chothia L2 50-56:', sub(ls,Lp,50,56))
print('builder LCDR3 (89-97):', sub(ls,Lp,89,97), ' | my Chothia L3 89-97:', sub(ls,Lp,89,97))
