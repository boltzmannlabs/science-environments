import json, os
A="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
ER=os.path.join(A,"src/task_014_fxi_igdesign_cdr_redesign/run_001_antibmpnn_fixed_backbone/inputs/execution_records")
sub=json.load(open(os.path.join(ER,"antibmpnn_submissions.json")))
docs=json.load(open(os.path.join(ER,"boltz2_doc_ids.json")))
fc={"executed_jobs":[
 {"job_name":"AntiBMPNN","scope":"hcdr3","doc_id":sub["jobs"][0]["doc_id"],"experiment_name":sub["jobs"][0]["experiment_name"],"experiment_data":sub["jobs"][0]["payload"]|{"input_path":sub["upload"]["s3_path"]}},
 {"job_name":"AntiBMPNN","scope":"hcdr123","doc_id":sub["jobs"][1]["doc_id"],"experiment_name":sub["jobs"][1]["experiment_name"],"experiment_data":sub["jobs"][1]["payload"]|{"input_path":sub["upload"]["s3_path"]}}],
 "boltz2_jobs":{k:v["doc_id"] for k,v in docs["records"].items()},
 "boltz2_reference_reused":"6afb0ef99850a93adf684d5e (run_002, identical sequences)",
 "ambiguous_submission":"task014_run001_boltz2_hcdr123_s17 (no doc_id; not resubmitted)"}
json.dump(fc,open(os.path.join(ER,"full_config.json"),"w"),indent=1)
print("full_config frozen with executed payloads")
