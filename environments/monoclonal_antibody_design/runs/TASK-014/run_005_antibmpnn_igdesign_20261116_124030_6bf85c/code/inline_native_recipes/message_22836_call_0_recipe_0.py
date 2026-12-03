import json, os, csv
A="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
R1=os.path.join(A,"results/task_014_fxi_igdesign_cdr_redesign/run_001_antibmpnn_fixed_backbone")
# 1) update boltz2_doc_ids registry: D08 -> v3 doc; record v1/v2 as wrong-input evidence
ER=os.path.join(A,"src/task_014_fxi_igdesign_cdr_redesign/run_001_antibmpnn_fixed_backbone/inputs/execution_records")
docs=json.load(open(os.path.join(ER,"boltz2_doc_ids.json")))
docs["records"]["D08"]={"label":"hcdr123_s13","candidate_id":"t014r001_hcdr123_scope_s13","doc_id":"6afb44b47426d09ad749d5fe","version":"v3_corrected"}
docs["wrong_input_evidence"]={
 "v1":{"experiment_name":"task014_run001_boltz2_hcdr123_s13","doc_id":"6afb3433dc1d60e5b460109a",
       "error":"agent transcription error at 0-based pos105 (intended G, typed A); returned model faithfully echoed wrong input",
       "raw_preserved":"results/raw/boltz2/hcdr123_s13_v1_wronginput/"},
 "v2":{"experiment_name":"task014_run001_boltz2_hcdr123_s13_v2","doc_id":"6afb43617fc9c7f56da829a3",
       "error":"second manual transcription error at 0-based pos32 (intended A, typed G); model echoes wrong input",
       "raw_preserved":None,
       "note":"output zip downloaded to workspace outputs-2.zip; structure not adopted into the bundle"},
 "v3":{"experiment_name":"task014_run001_boltz2_hcdr123_s13_v3","doc_id":"6afb44b47426d09ad749d5fe",
       "method":"programmatic submission from saved payload JSON with pre-submit equality assertions (payload==CSV row13; VL==reference; pos32=A; pos105=G)",
       "verification":"returned model VH/VL byte-identical to intended candidate (227/227 residues)",
       "record":"results/raw/submission_record_s13_corrected.json"}}
json.dump(docs,open(os.path.join(ER,"boltz2_doc_ids.json"),"w"),indent=1)
print("registry updated")
# 2) v2 raw evidence: archive the downloaded zip path reference
print("v2 zip in workspace:", os.path.exists("/home/boltzmann10/.sci/workspace/outputs/outputs-2.zip"))
