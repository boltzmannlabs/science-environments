from sci_tools import terminal
import json, hashlib, os
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
def sha(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        for c in iter(lambda:f.read(65536),b''): h.update(c)
    return h.hexdigest()
val=f"{ROOT}/runs_w2/boltz2_predictions/boltz2_validated"
complexes=[]
for cid in ["2q8b_H_L_A","2r0l_H_L_A","2xwt_A_B_C"]:
    d=f"{val}/{cid}"
    files=[]
    for root,_,fs in os.walk(d):
        for fn in fs:
            if fn.endswith(('.cif','.json')):
                p=os.path.join(root,fn)
                files.append({"path":os.path.relpath(p,ROOT),"sha256":sha(p)})
    complexes.append({"complex_id":cid,"valid":os.path.exists(f"{val}/{cid}.valid"),"artifacts":files})
manifest={
 "workflow":"W2_antibmpnn_fixbb_boltz2_h3",
 "stage":"W2_S2_boltz2_prediction_v2",
 "predictor":"boltz 2.2.1 (struct-filter env)",
 "model":"boltz2",
 "seed":42,
 "msa_mode":"explicit empty (single-sequence)",
 "rationale":"auto-MSA driver produced rc0/.done with zero structures (Missing MSA). Corrected with msa:empty YAML; marker written only after real .cif + confidence JSON confirmed.",
 "reconciliation_log":"runs_w2/boltz2_predictions/reconciliation.log",
 "invalid_markers_retired":75,
 "validated_complexes":complexes,
}
p=f"{ROOT}/runs_w2/boltz2_predictions_manifest.json"
with open(p,'w') as f: json.dump(manifest,f,indent=2)
print("manifest written, sha:",sha(p)[:12],"complexes:",len(complexes))
