from Bio.PDB import PDBParser
from Bio.SeqUtils import seq1
import json
RUN='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
st=PDBParser(QUIET=True).get_structure('x', f'{RUN}/inputs/5J13.pdb')
seqs={}
for c in st[0]:
    seq=''.join(seq1(r.get_resname()) for r in c)
    seqs[c.id]=seq
    print(c.id, len(seq), seq[:30])
h=seqs['C']; l=seqs['B']
nat=json.load(open(f'{RUN}/inputs/native_cdrs.json'))
print('VH full contains native:', nat['vh_122aa'] in h)
print('VL full contains native:', nat['vl_108aa'] in l)
for cd in ['GFTFRTYG','IWYDGSNK','ARAPQWELVHEAFDI']:
    print(cd, 'VH index', h.find(cd))
print('VH start context:', h[:40])
