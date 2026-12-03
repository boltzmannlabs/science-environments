import json, hashlib, os, datetime
RUN = "/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_001_her2_trastuzumab_interaction_optimization/run_001_antibmpnn_matched"
INP = RUN + "/inputs"
jm = json.load(open(INP + "/job_map.json"))

sub2 = json.load(open(INP + "/boltz2_submissions.json"))
prod = json.load(open(INP + "/prodigy_state_v2.json"))
prod_v1 = json.load(open(INP + "/prodigy_state.json"))

def add(stage, tool, exp, doc, note):
    jm["jobs"].append({"stage": stage, "tool": tool, "experiment_name": exp, "doc_id": doc, "note": note})

add("S1_design", "AntiBMPNN", "attempt2 complex_vhvl_her2.pdb", "6af844589030bff41644751b", "failed: heavy-domain detection")
add("S1_design", "AntiBMPNN", "attempt3 complex_vhvl_her2_ter.pdb", "6af844ca9850a93adf67cad5", "failed: heavy-domain detection")
add("S1_design", "AntiBMPNN", "attempt4 fv_vhvl_only.pdb", "6af8453c239a6b9f38beb6dd", "failed: heavy-domain detection")
add("S1_control", "AntiBMPNN", "1MCP control gen2", "6af84579239a6b9f38beb714", "service health control: SUCCEEDED")
add("S1_design", "AntiBMPNN", "AntiBMPNN - 20261114-112354Z - fb6923 (attempt5, complex_hl_a_seqres.pdb)", "6af8461a9850a93adf67cb88", "WINNING design job; 40 generations; account users/68d12a5de5b6a2fdc0e3c443")
add("S2_pred", "Boltz2", "Boltz-2 - 20261114-113431Z - e8bc4f (REFERENCE)", "6af84747445ae94313c3a9ae", "reference complex prediction; account users/68d12a5de5b6a2fdc0e3c443 (old key)")
for cid, s in sorted(sub2.items()):
    add("S2_pred", "Boltz2", "Boltz-2 task001 cand %s" % cid, s.get("docId"), "candidate complex prediction; account users/680f678c1b1d883c92aa706c (new key)")
add("S3_affinity", "Prodigy", "v1 nested zip attempts", ",".join(sorted(v["doc"] for v in prod_v1.values())), "failed: Signed URL download 404 / nested-zip level")
for cid, s in sorted(prod.items()):
    add("S3_affinity", "Prodigy", "Prodigy task001 %s flat" % cid, s["doc"], "flat zip; Success")

json.dump(jm, open(INP + "/job_map.json", "w"), indent=2)
print("job_map.json updated:", len(jm["jobs"]), "entries")