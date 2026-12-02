from Bio.PDB import PDBParser
from Bio.SeqUtils import seq1
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
st=PDBParser(QUIET=True).get_structure('x',R+'/raw/structures/esmfold/reference.pdb')
for c in st[0]:
 s=''.join(seq1(r.get_resname()) for r in c)
 print(c.id,len(s),s[:25],'...',s[-15:])
