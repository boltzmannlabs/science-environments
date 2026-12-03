#!/usr/bin/env python3
"""ST0: verify pinned inputs and the IMGT HCDR3 mask for 4g6j_H_L_A.
Read-only plus work/verified_inputs.json."""
import os, sys, json, hashlib
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
NR=os.environ.get("TASK_ROOT",ROOT+"/single_target_4g6j_20261126T072534Z")
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
assign=json.load(open("/home/boltzmann10/MONOCLONAL_SUBAGENT/task10_single_target_launch_20261126T072534Z/single_target_assignment.json"))
pins=assign["verified_cached_inputs"]
verify={}
for k,v in pins.items():
    p=v["path"]; h=sha(p); verify[k]={"path":p,"expected":v["sha256"],"observed":h,"match":h==v["sha256"],"bytes":os.path.getsize(p)}
assert all(v["match"] for v in verify.values()), "pinned hash mismatch: "+str([k for k,v in verify.items() if not v["match"]])
import torch,numpy as np,torch.serialization,numpy.core.multiarray as _mm
for g in (_mm._reconstruct,_mm.scalar,np.ndarray,np.dtype,np.dtypes.Float32DType,np.dtypes.Float64DType,np.dtypes.Int64DType,np.dtypes.Int32DType,np.dtypes.BoolDType,np.dtypes.UInt8DType):
    try:torch.serialization.add_safe_globals([g])
    except:pass
feat=torch.load(pins["complex_features"]["path"],map_location="cpu")
h=feat["heavy_sequence"]
idx=np.where(np.asarray(feat["cdr_masks"]["imgt"]["heavy"])==2)[0].tolist()
native_h3="".join(h[i] for i in idx)
truth=json.load(open(f"{NR}/work/native_truth_evaluator_only.json"))
mask_ok=(idx==truth["imgt_indices_heavy"] and native_h3==truth["native_h3"])
assert mask_ok, f"HCDR3 mask mismatch: {idx} {native_h3}"
out={
 "stage":"ST0_inputs_verify","outcome":"pins_and_mask_verified",
 "pins":verify,
 "case":{"source_record":"4g6j_H_L_A","chains":{"heavy":"H","light":"L","antigen":"A"},"target":"human IL1B","reference":"canakinumab","split":"epitope_group/test"},
 "imgt_hcdr3":{"indices":idx,"sequence":native_h3,"length":len(idx),"custody":"evaluator_only"},
 "epitope_n":len(feat["epitope_residues"]),"paratope_n":len(feat["paratope_residues"]),
 "antigen_len":len(feat["antigen_sequence"]),"heavy_len":len(h),"light_len":len(feat["light_sequence"]),
 "prospective_freeze_sha256":sha(f"{NR}/work/prospective_freeze.json"),
}
p=f"{NR}/work/verified_inputs.json"
os.makedirs(os.path.dirname(p),exist_ok=True);json.dump(out,open(p,'w'),indent=2)
print(json.dumps({"artifact":p,"sha256":sha(p),"native_h3_len":len(idx),"case":"4g6j_H_L_A"},indent=2))
