# Check ABodyBuilder2 sequence input and output contract on a tiny pilot (native control), under GPU lock.
import json, re, os
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign'
csv=open(R+'/inputs/Afasevikumab-IL17A.csv').read().splitlines()[1].split(',')
print('CDRs', csv[4],csv[5],csv[6])
# extract VH/VL from 6ppg chain H/L
seqs={}; cur=None
for line in open(R+'/inputs/6ppg.pdb'):
    if line.startswith('SEQRES'):
        ch=line[11]; s=line[19:].strip()
        seqs.setdefault(ch,''); seqs[ch]+=''.join(x for x in s.split() if len(x)==3 and x.isalpha())
# convert 3letter to 1letter
from Bio.SeqUtils import seq1
for ch in ('H','L'):
    s=seq1(seqs[ch]); print('chain',ch,'len',len(s),s[:40])
