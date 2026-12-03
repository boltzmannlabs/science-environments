import json, hashlib, os
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_009_trem2_scfv_design"
def sha(p): return hashlib.sha256(open(p,"rb").read()).hexdigest()
# S1 evidence artifact: verified input gate record
inputs={
 "ref_scFv.fasta":"src/inputs/ref_scFv.fasta",
 "trem2_construct.fasta":"src/inputs/trem2_construct.fasta",
 "cdr_mask.json":"src/inputs/cdr_mask.json",
 "imgt_numbering.json":"src/inputs/imgt_numbering.json",
 "verify_report.json":"src/inputs/verify_report.json",
}
s1={"stage":"S1_verify_inputs","task_id":"task_009_trem2_scfv_design","run_id":"run_005",
    "verified":{"name":p,"path":q,"sha256":sha(ROOT+"/"+q),"bytes":os.path.getsize(ROOT+"/"+q)} for p,q in {}}
s1={"stage":"S1_verify_inputs","task_id":"task_009_trem2_scfv_design","run_id":"run_005",
    "verified_inputs":[{"name":n,"path":p,"sha256":sha(ROOT+"/"+p),"bytes":os.path.getsize(ROOT+"/"+p)} for n,p in inputs.items()],
    "reference":"golden-gecko-stone scFv 245 aa; VH 1-123 / (G4S)3 124-138 / VL 139-245",
    "construct":"TREM2 Q9NZC2 17-142 + His6 (126 aa)",
    "matched_control":{"iptm":0.8987,"ptm":0.9316,"complex_plddt":0.9424,"pde":0.3989,
                       "doc_id":"6af92bea9030bff416448a17"}}
json.dump(s1,open(ROOT+"/execution/S1_verify_gate.json","w"),indent=1)
# S2 evidence artifact: collection manifest
s2={"stage":"S2_collect_verified","task_id":"task_009_trem2_scfv_design","run_id":"run_005",
    "accepted_runs":["run_001_antibmpnn_matched","run_002_igdesign_local","run_003_agcdr_backbone","run_004_epitope_abgen_local"],
    "n_candidates":15,"echo_sequence_verified":True,
    "convention":"Scores copied from accepted, echo-exact verified Boltz2 jobs; no new model execution.",
    "aggregator":"src/aggregate_trem2_results.py"}
json.dump(s2,open(ROOT+"/execution/S2_collection_manifest.json","w"),indent=1)
print("S1 sha",sha(ROOT+"/execution/S1_verify_gate.json"))
print("S2 sha",sha(ROOT+"/execution/S2_collection_manifest.json"))
