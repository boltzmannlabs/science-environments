from sci_tools import terminal
import json, hashlib, os
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
def sha(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        for c in iter(lambda:f.read(65536),b''): h.update(c)
    return h.hexdigest()
manifest=f"{ROOT}/runs_w2/boltz2_predictions/boltz2_validated_manifest.json"
val=f"{ROOT}/runs_w2/boltz2_predictions/boltz2_validated"
arts=[]
for cid in ["2q8b_H_L_A","2r0l_H_L_A","2xwt_A_B_C"]:
    for f in sorted(os.listdir(f"{val}/{cid}")):
        p=f"{val}/{cid}/{f}"
        if os.path.isfile(p): arts.append({"path":p,"sha256":sha(p),"role":f"{cid}/{f}"})
doc={"stage":"W2_S2_boltz2_prediction_v2","outcome":"success",
     "summary":"Corrected Boltz-2 2.2.1 independent-structure pilot (3 complexes) using explicit msa:empty YAML; each validated complex has real .cif + confidence JSON. Earlier auto-MSA driver's 75 rc0/.done markers were retired as invalid (zero structures).",
     "artifacts":arts,"endpoints":[],
     "reconciliation":f"{ROOT}/runs_w2/boltz2_predictions/reconciliation.log"}
with open(manifest,'w') as f: json.dump(doc,f,indent=2)
print("manifest artifacts:",len(arts))
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {ROOT}"
r=terminal(f"{LED} validate --stage W2_S2_boltz2_prediction_v2 --evidence {manifest} 2>&1",timeout=30)
print(r["output"][:1000])
