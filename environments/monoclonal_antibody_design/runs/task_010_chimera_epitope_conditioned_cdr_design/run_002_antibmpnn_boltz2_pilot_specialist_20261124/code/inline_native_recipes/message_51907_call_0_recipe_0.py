# Use the tool's own parser to see the H chain sequence it derives (dup residues by insertion/altloc?)
import sys
sys.path.insert(0,'/home/boltzmann10/agent_sci_boltpro_errors_tools/antibmpnn')
from protein_mpnn_utils import parse_PDB
d=parse_PDB('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/inputs_external/chimera_data/structures/2q8b.pdb', input_chain_list=['H','L','A'])
b=d[0]
print('name', b['name'], 'chains', b['num_of_chains'])
for c in 'HLA':
    s=b.get('seq_chain_'+c)
    print(c, len(s) if s else None)
