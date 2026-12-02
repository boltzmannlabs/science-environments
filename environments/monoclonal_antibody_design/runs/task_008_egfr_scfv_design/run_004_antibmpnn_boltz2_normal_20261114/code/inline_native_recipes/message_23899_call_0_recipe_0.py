import torch
W='/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_008_egfr_scfv_design/run_002/inputs/execution_records/raw/epitope_local_v1'
d=torch.load(f'{W}/input/features/t008_r002_epitope_local_v1_platform.pt', map_location='cpu', weights_only=True)
rk=[str(x).split(':',2)[1:] for x in d['residue_keys']]  # [chain, pos] (strip complex prefix)
pos={(c,int(n)):i for i,(c,n) in enumerate(rk)}
dm=d['design_mask'].bool(); em=d['epitope_mask'].bool()
AA='ACDEFGHIKLMNPQRSTVWY'; aa=d['aatype'].long()
seq={k:(AA[aa[i]] if 0<=aa[i]<20 else '?') for k,i in pos.items()}

# 1) token inventory vs input PDB
H_in=[i for i in range(1,120)]; L_in=[i for i in range(1,108)]
H_miss=[i for i in H_in if ('H',i) not in pos]; L_miss=[i for i in L_in if ('L',i) not in pos]
A_present=sorted(n for c,n in pos if c=='A')
print('H missing from tokens:', H_miss)
print('L missing from tokens:', L_miss)
print('A tokens:', len(A_present), 'range', A_present[0], '-', A_present[-1])
EPI=[348,349,352,381,383,407,408,410,411,414,416,417,437,439,440,442,464,465,466,467,468,469,470,471,472]
in_tokens=[e for e in EPI if ('A',e) in pos]; flagged=[e for e in EPI if em[pos[('A',e)]]]
print('epitope in tokens:', len(in_tokens), '/25; epitope_mask flagged:', len(flagged), '/25')
print('epitope exact retention:', in_tokens==EPI and flagged==EPI)

# 2) design classification
desH=sorted(n for c,n in pos if c=='H' and dm[pos[(c,n)]])
desL=sorted(n for c,n in pos if c=='L' and dm[pos[(c,n)]])
print('DESIGNED H:', desH)
print('DESIGNED L:', desL)
builderH=list(range(26,34))+list(range(51,58))+list(range(96,109))
builderL=list(range(27,33))+list(range(50,53))+list(range(89,98))
extraH=[n for n in desH if n not in builderH]; extraL=[n for n in desL if n not in builderL]
print('framework (non-CDR-window) designed H:', extraH, ' L:', extraL)
print('their residues:', [(n,seq[('H',n)]) for n in extraH], [(n,seq[('L',n)]) for n in extraL])
print('missing-in-window H:', [n for n in builderH if ('H',n) in pos and not dm[pos[('H',n)]]], 'absent:', [n for n in builderH if ('H',n) not in pos])
print('missing-in-window L:', [n for n in builderL if ('L',n) in pos and not dm[pos[('L',n)]]], 'absent:', [n for n in builderL if ('L',n) not in pos])

# 3) my Chothia CDR motifs at designed windows (provenance proof)
def s(c,a,b): return ''.join(seq.get((c,i),'-') for i in range(a,b+1))
print('H26-33:', s('H',26,33), '| H51-57:', s('H',51,57), '| H96-108:', s('H',96,108))
print('L27-32:', s('L',27,32), '| L50-52:', s('L',50,52), '| L89-97:', s('L',89,97))
print('N-term H1-10:', s('H',1,10), '| L1-10:', s('L',1,10))
