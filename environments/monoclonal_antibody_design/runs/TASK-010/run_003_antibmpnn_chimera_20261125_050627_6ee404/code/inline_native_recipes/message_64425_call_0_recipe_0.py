from sci_tools import read_file
import json
C="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/benchmark/monoclonal_antibody_design/task_010_chimera_epitope_conditioned_cdr_design/case.json"
print(read_file(C)["content"][:3000])
