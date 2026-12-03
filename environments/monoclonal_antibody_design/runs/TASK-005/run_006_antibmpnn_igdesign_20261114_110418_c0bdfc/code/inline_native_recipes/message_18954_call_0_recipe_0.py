import json, hashlib
B="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_005_gal3bp_glycan_aware_interface_refinement"
p=open("payload_G3BPD-17.txt").read().strip()
cand={c["candidate"]:c for c in json.load(open(f"{B}/gal3bp_w2_cdr_design/outputs/candidate_designs.json"))}
segs=p.split(":")
print("exact match G3BPD-17:", segs[0]==cand["G3BPD-17"]["vh"] and segs[1]==cand["G3BPD-17"]["vl"])
print("VL sha:", hashlib.sha256(segs[1].encode()).hexdigest()[:12])
print("VL[24:40]:", segs[1][24:40])
