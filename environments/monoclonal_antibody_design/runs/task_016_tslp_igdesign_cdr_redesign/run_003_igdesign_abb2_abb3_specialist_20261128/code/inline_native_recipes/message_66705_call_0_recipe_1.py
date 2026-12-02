from Bio.PDB import MMCIFParser, PDBIO
import os
RUN='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
st=MMCIFParser(QUIET=True).get_structure('5J13', f'{RUN}/inputs/5J13.cif')
m=st[0]
print('chains:', [c.id for c in m])
io=PDBIO(); io.save(f'{RUN}/inputs/5J13.pdb', select=lambda a,l: a.id in ('A','B','C') and not a.is_hetatm())
