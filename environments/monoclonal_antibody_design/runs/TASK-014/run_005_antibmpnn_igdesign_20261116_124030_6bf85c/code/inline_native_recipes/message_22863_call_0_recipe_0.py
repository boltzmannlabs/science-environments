import json, os
A="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
rp=os.path.join(A,"results/task_014_fxi_igdesign_cdr_redesign/run_001_antibmpnn_fixed_backbone/run.json")
d=json.load(open(rp))
s4=[s for s in d["stages"] if s["stage_id"]=="S4_matched_structure_evaluation"][0]
s4["result"]["echo"]="10/10 exact (VH and VL) after corrected v3 resubmission of hcdr123_s13 (v1 doc 6afb3433dc1d60e5b460109a and v2 doc 6afb43617fc9c7f56da829a3 = excluded wrong-input evidence; v3 doc 6afb44b47426d09ad749d5fe verified 227/227 residues identical to intended candidate)"
s4["result"]["best_scrmsd_A"]={"candidate":"t014r001_hcdr123_scope_s05","hcdr3":1.337,"hcdr123":0.953,"fv":0.398}
s4["tools"][0]["jobs"]="10 candidate jobs (D01-D10 in @src/inputs/execution_records/boltz2_doc_ids.json; D08 = v3 corrected doc 6afb44b47426d09ad749d5fe; v1/v2 wrong-input evidence preserved); reference prediction reused from run_002 doc 6afb0ef99850a93adf684d5e (identical sequences, no duplicate charge)"
s4["saved_artifacts"].append("@results/raw/submission_record_s13_corrected.json")
d["outcome"]["scope"]="Boltzmann-first lane executed end-to-end after user approval: 2 AntiBMPNN jobs (Success), 40/40 mask gate, 10 Boltz2 structural evaluations with shared-protocol scRMSD (best HCDR3 1.337 A / HCDR123 0.953 A / Fv 0.398 A; echo 10/10 exact after corrected s13 v3), full results bundle and provenance. One ambiguous Boltz2 submission (s17) documented, not resubmitted; s13 v1/v2 wrong-input outputs preserved as excluded evidence."
json.dump(d,open(rp,"w"),indent=1)
print("run.json updated")
