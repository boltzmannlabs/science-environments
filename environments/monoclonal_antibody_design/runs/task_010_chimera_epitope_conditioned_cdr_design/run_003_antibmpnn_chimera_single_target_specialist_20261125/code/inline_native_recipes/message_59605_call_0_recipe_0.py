from sci_tools import read_file
import json, hashlib
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
p=f"{ROOT}/work/result_review/evidence_reviewer_record_post_validation.json"
h=hashlib.sha256(open(p,'rb').read()).hexdigest()
print("actual sha256:", h)
print("reported sha :", "ee20be8f46e3b9123e316aa9df1b4744df84bb641560dcfdd66b3f47c6376594")
print("MATCH:", h=="ee20be8f46e3b9123e316aa9df1b4744df84bb641560dcfdd66b3f47c6376594")
r=read_file(p, limit=50)
print("--- record head ---")
print(r["content"][:3500])
