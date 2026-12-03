from sci_tools import read_file
print(read_file("/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/src/task_017_tnfrsf9_igdesign_cdr_redesign/code/run_igdesign_mmap.py")["content"][:8000])
print("=== boltz2 module contract ===")
from sci_tools import terminal
print(terminal("python3 -c \"import json; p='/home/boltzmann10/.sci/plugins/boltzmann/skills/boltzmann/references/modules/protein-structure-prediction.md'; print(open(p).read()[:9000])\" 2>&1")["output"])