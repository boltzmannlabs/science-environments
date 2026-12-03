from sci_tools import read_file, terminal
import json
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
p=f"{ROOT}/work/result_review/evidence_reviewer_record.json"
r=read_file(p, limit=120)
print(r["content"][:6000])
