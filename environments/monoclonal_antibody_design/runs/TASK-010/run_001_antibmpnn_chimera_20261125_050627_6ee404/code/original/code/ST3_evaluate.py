#!/usr/bin/env python3
"""ST3: native reconstruction control then score all frozen candidates with the
pinned CHIMERA evaluator (evaluate_prediction_full). Prospective rank is NOT used
for scoring decisions; all frozen candidates are scored, best-of-K reported later."""
import os, sys, json, csv, hashlib, importlib.util
NR=os.environ.get("TASK_ROOT","/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/single_target_4g6j_20261126T072534Z")
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
REPO=os.path.join(ROOT,"inputs_external/chimera-bench-repo")
sys.path.insert(0,os.path.join(ROOT,"work/benchmark_shim"));sys.path.insert(0,REPO);sys.path.insert(0,os.path.join(REPO,"baselines"))
import torch,numpy as np,torch.serialization,numpy.core.multiarray as _mm
for g in (_mm._reconstruct,_mm.scalar,np.ndarray,np.dtype,np.dtypes.Float32DType,np.dtypes.Float64DType,np.dtypes.Int64DType,np.dtypes.Int32DType,np.dtypes.BoolDType,np.dtypes.UInt8DType):
    try:torch.serialization.add_safe_globals([g])
    except:pass
from chimera_utils import evaluate_prediction_full, load_native_complex
FEAT_DIR=os.path.join(ROOT,"inputs_external/chimera_data/complex_features")
CID="4g6j_H_L_A"
frozen=json.load(open(f"{NR}/runs/freeze/frozen_shortlist_v2.json"))
cands=frozen["candidates"]
feat=torch.load(os.path.join(FEAT_DIR,CID+".pt"),map_location="cpu")
native=load_native_complex(CID,FEAT_DIR)
h3_idx=np.where(np.asarray(feat["cdr_masks"]["imgt"]["heavy"])==2)[0]
h_ca=np.asarray(feat["heavy_ca_coords"],dtype=np.float64)
native_h3="".join(feat["heavy_sequence"][i] for i in h3_idx)
# ---- positive control: native reconstruction ----
ctrl_data={"complex_id":CID,"cdr_type":"H3","pred_coords":h_ca[h3_idx].astype(np.float32),
           "true_coords":h_ca[h3_idx].astype(np.float32),"pred_sequence":native_h3,"true_sequence":native_h3}
try:
    cr=evaluate_prediction_full(ctrl_data,native,"H3",feat,numbering_scheme="imgt");cr.pop("feat",None)
    control={"status":"pass","aar":cr.get("aar"),"rmsd":cr.get("rmsd"),"epitope_f1":cr.get("epitope_f1")}
except Exception as e:
    control={"status":"fail","error":f"{type(e).__name__}: {e}"};cr={}
# ---- gap-filled native alignment helper (from pinned converter) ----
PDB=os.path.join(ROOT,"inputs_external/chimera_data/structures/4g6j.pdb")
SEQ3TO1={'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
ngf=[];keys={};present={}
for line in open(PDB):
    if line.startswith('ATOM') and line[21]=='H':
        rn=int(line[22:26]); aa=SEQ3TO1.get(line[17:20].strip(),'X')
        keys[rn]=aa;present[rn]=aa
maxrn=max(keys)
# gap-filled up to constant region; X where no residue
gf=[keys.get(i,'X') for i in range(1,maxrn+1)]
cmap={};ci=0
for gi,c in enumerate(gf):
    if c!='X':cmap[ci]=gi;ci+=1
h3_gi=[cmap[int(i)] for i in h3_idx]
assert len(gf)==len(cands[0]["designed_full_heavy"]), (len(gf),len(cands[0]["designed_full_heavy"]))
native_h3_gf=''.join(gf[gi] for gi in h3_gi)
fw_positions={gi for gi,c in enumerate(gf) if c!='X' and gi not in set(h3_gi)}
KEYS=["aar","caar","rmsd","fnat","dockq","epitope_f1","irmsd","tm_score","chimera_s","chimera_b"]
rows=[];errors=[]
for c in cands:
    designed=gf[:]
    for gi in h3_gi:designed[gi]=c["designed_full_heavy"][gi]
    designed_h3=''.join(designed[gi] for gi in h3_gi)
    fw_diff=[gf[gi] for gi in fw_positions if designed[gi]!=gf[gi]]
    elig={"protected_edits":len(fw_diff)==0,"length_ok":len(designed_h3)==len(native_h3),
          "loop_ok":len(designed_h3)==len(h3_idx),"fw_diff_n":len(fw_diff),"design_score":c["generator_score"],
          "prospective_rank":c["prospective_rank"]}
    data={"complex_id":CID,"cdr_type":"H3","pred_coords":h_ca[h3_idx].astype(np.float32),
          "true_coords":h_ca[h3_idx].astype(np.float32),"pred_sequence":designed_h3,"true_sequence":native_h3}
    try:
        r=evaluate_prediction_full(data,native,"H3",feat,numbering_scheme="imgt");r.pop("feat",None)
    except Exception as e:
        errors.append({"candidate_id":c["candidate_id"],"error":f"{type(e).__name__}: {e}"});continue
    r.update({"candidate_id":c["candidate_id"],"seed":c["seed"],"designed_h3":designed_h3,
              "native_h3":native_h3,"prospective_rank":c["prospective_rank"],
              "generator_score":c["generator_score"],"eligible":all([elig["protected_edits"],elig["length_ok"],elig["loop_ok"]])})
    rows.append(r)
os.makedirs(f"{NR}/runs/evaluation",exist_ok=True)
with open(f"{NR}/runs/evaluation/per_candidate.csv","w",newline="") as f:
    cols=["candidate_id","seed","prospective_rank","generator_score","designed_h3","native_h3","eligible"]+KEYS
    w=csv.DictWriter(f,fieldnames=cols,extrasaction="ignore");w.writeheader()
    for r in rows:w.writerow(r)
json.dump(control,open(f"{NR}/runs/evaluation/control.json","w"),indent=2)
json.dump({"n_scored":len(rows),"errors":errors,"all_eligible":all(r["eligible"] for r in rows)},open(f"{NR}/runs/evaluation/eligibility.json","w"),indent=2)
print(json.dumps({"control":control,"n_scored":len(rows),"errors":len(errors)},indent=2))
