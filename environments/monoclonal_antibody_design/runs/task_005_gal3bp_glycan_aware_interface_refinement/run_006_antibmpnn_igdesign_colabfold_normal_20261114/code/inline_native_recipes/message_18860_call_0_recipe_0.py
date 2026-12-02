import json
ag=[s["proteinChain"]["sequence"] for s in json.load(open("ref.json"))[0]["sequences"]][2]
# G3BPD-17 seqs from candidate file
d={x["candidate"]:x for x in json.load(open("/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_005_gal3bp_glycan_aware_interface_refinement/gal3bp_w2_cdr_design/outputs/extracted/candidate_designs.json"))}
x=d["G3BPD-17"]
payload=f"{x['vh']}:{x['vl']}:{ag}"
print("LEN", len(payload.split(":")), [len(s) for s in payload.split(":")])
open("payload_G3BPD-17.txt","w").write(payload)
print(payload)
