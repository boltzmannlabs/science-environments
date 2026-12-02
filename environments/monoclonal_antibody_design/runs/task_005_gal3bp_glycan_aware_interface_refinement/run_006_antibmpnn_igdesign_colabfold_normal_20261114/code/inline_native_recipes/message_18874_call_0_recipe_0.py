import json
ag=[s["proteinChain"]["sequence"] for s in json.load(open("ref.json"))[0]["sequences"]][2]
cand={c["candidate"]:c for c in json.load(open("/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_005_gal3bp_glycan_aware_interface_refinement/gal3bp_w2_cdr_design/outputs/extracted/candidate_designs.json"))}
for name in ("G3BPD-14","G3BPD-04"):
    x=cand[name]
    p=f"{x['vh']}:{x['vl']}:{ag}"
    assert [len(s) for s in p.split(":")]==[122,106,567]
    print(f"=== {name} ===")
    print(p)
