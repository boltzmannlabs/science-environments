from sci_tools import terminal
import json, hashlib
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
def sha(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        for c in iter(lambda:f.read(65536),b''): h.update(c)
    return h.hexdigest()
for rel in ["runs_w2/eval_v2/predictions_manifest.json","runs_w2/eval_v2/evaluation_metrics.json","runs_w2/eval_v2/evaluation_per_complex.csv"]:
    p=f"{ROOT}/{rel}"
    print(rel, sha(p))
