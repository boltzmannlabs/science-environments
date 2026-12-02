import json
from difflib import SequenceMatcher
h5_vh="EVQLVESGGGLVQPGGSLRLSCAASSIDLEMYKIHWVRQAPGKGLEWVARINVGFDVTRYADSVKGRFTISADTSKNTAYLQMNSLRAEDTAVYYCWPYSIVMLPFHGYWGQGTLVTVSS"
h5_vl="DIQMTQSPSSLSASVGDRVTITCRASQDVGKDVAWYQQKPGKAPKLLIYYYKFLYSGVPSRFSGSRSGTDFTLTISSLQPEDFATYYCLNANTGGITFGQGTKVEIK"
# truncate my candidates' VH/VL to ~115/~105 (V domains only, as in H5)
cands={r["id"]:r for r in json.load(open("/home/boltzmann10/.sci/cache/scratch/rfantibody_candidates.json"))}
props={}
import csv
with open("/home/boltzmann10/.sci/cache/scratch/antibody_pred_output.csv") as f:
    for row in csv.DictReader(f): props[row["seq_id"]]=row
short=["rf1_d5","rf1_d2","rf1_d3","rf0_d5","rf0_d0"]
out={}
for cid in short:
    r=cands[cid]
    vh, vl = r["vh"], r["vl"]
    # V domain truncation: VH to ~118 aa before constant (H5 VH V-domain is 118 aa incl VSS)
    vh_v = vh[:118]
    vl_v = vl[:108]
    id_vh = SequenceMatcher(None,vh_v,h5_vh).ratio()
    id_vl = SequenceMatcher(None,vl_v,h5_vl).ratio()
    # CDR3-H: platform-annotated vs H5 CDR3-H region (WPYSIVMLPFHG)
    c3h = props[cid]["H_CDR3"]
    id_c3h = SequenceMatcher(None,c3h,"WPYSIVMLPFHG").ratio()
    out[cid]={"vh_identity":round(id_vh,3),"vl_identity":round(id_vl,3),"cdr3h_identity":round(id_c3h,3),"cdr3h":c3h}
    print(cid, "VHid=%.3f"%id_vh,"VLid=%.3f"%id_vl,"CDR3Hid=%.3f"%id_c3h, c3h)
json.dump({"h5_vh":h5_vh,"h5_vl":h5_vl,"novelty":out}, open("/home/boltzmann10/.sci/cache/scratch/task002_inputs/novelty.json","w"), indent=1)
print("saved novelty.json")
