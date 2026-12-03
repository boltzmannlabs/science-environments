from sci_tools import terminal
import json, os, hashlib
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
def sha(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        for c in iter(lambda:f.read(65536),b''): h.update(c)
    return h.hexdigest()
# Check declared outputs that should feed ledger validation
checks=[
 "runs_w2/eval_v2/predictions_manifest.json",
 "runs_w2/eval_v2/evaluation_metrics.json",
 "runs_w2/eval_v2/evaluation_per_complex.csv",
 "runs_w2/boltz2_predictions_manifest.json",
]
for rel in checks:
    p=os.path.join(ROOT,rel)
    print(rel, "EXISTS" if os.path.exists(p) else "MISSING", sha(p)[:12] if os.path.exists(p) else "")
# validated dir contents
val=f"{ROOT}/runs_w2/boltz2_predictions/boltz2_validated"
for cid in ["2q8b_H_L_A","2r0l_H_L_A","2xwt_A_B_C"]:
    print(cid, sorted(os.listdir(f"{val}/{cid}")))
