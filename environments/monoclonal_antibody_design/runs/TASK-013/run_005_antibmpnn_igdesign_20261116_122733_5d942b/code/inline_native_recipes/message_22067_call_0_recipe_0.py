import warnings; warnings.filterwarnings('ignore')
from igdesign.data.pdb_parser import PDBParserAnnotator
p = PDBParserAnnotator(verbal_flag=False)
for ch in ['H','L','B']:
    r = p.parse_PDB('/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_013_c5_igdesign_cdr_redesign/run_002_igdesign_reconstruction/inputs/5i5k_HLB.pdb', ch)
    print(ch, 'parsed', len(r['sequence']), 'aa')
