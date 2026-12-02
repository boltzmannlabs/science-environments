from Bio.PDB import PDBParser
from Bio.SeqUtils import seq1
import json
REC='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign'
p=PDBParser(QUIET=True).get_structure('r',REC+'/inputs/6ppg.pdb')
native=json.load(open(REC+'/inputs/native_cdrs.json'))
for cid,cdr in [('H','hcdr3'),('H','hcdr1'),('H','hcdr2')]:
    ch=p[0][cid]; res=[r for r in ch if r.id[0]==' ']
    s=''.join(seq1(r.get_resname()) for r in res)
    nat=native[cdr]
    idx=s.find(nat)
    print(cdr,'native',nat,'sequential index (0-based)',idx,'1-based',idx+1,'to',idx+len(nat))
    # residue ids of those positions
    print('   residue ids:',[(res[j].id[1],res[j].id[2]) for j in range(idx,idx+len(nat))])
