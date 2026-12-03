# small shim: select_candidates.py expects run_002 raw/boltz2_reference_doc.json; create it
import json, os
A="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
R2=os.path.join(A,"results/task_014_fxi_igdesign_cdr_redesign/run_002_igdesign_native_reconstruction")
d=json.load(open(os.path.join(A,"src/task_014_fxi_igdesign_cdr_redesign/run_002_igdesign_native_reconstruction/inputs/execution_records/boltz2_doc_ids.json")))
ref=d["records"]["C01"]
json.dump(ref,open(os.path.join(R2,"raw","boltz2_reference_doc.json"),"w"),indent=1)
print("shim ok:",ref)
