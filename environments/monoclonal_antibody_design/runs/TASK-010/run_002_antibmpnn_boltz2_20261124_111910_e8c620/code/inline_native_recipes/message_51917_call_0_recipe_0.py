import sys
sys.path.insert(0,'/home/boltzmann10/agent_sci_boltpro_errors_tools/antibmpnn')
import protein_mpnn_utils as pu
import inspect
src=inspect.getsource(pu.parse_PDB_biounits)
print(src[:1200])
