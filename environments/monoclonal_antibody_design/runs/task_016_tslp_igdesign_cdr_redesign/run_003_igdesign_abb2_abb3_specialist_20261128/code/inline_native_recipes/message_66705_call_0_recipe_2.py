from Bio.PDB import PDBParser
from Bio.SeqUtils import seq1
RUN='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
st=PDBParser(QUIET=True).get_structure('x', f'{RUN}/inputs/5J13.pdb')
for c in st[0]:
    seq=''.join(seq1(r.get_resname()) for r in c)
    print(c.id, len(seq), seq[:40], '...')
h=''.join(seq1(r.get_resname()) for r in st[0]['C'])
for cd in ['GFTFRTYG','IWYDGSNK','ARAPQWELVHEAFDI']:
    i=h.find(cd); print(cd,'at',i)
