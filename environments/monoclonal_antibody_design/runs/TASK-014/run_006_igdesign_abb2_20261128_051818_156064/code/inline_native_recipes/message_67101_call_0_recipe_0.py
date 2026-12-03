from sci_tools import terminal
import json
R="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
ids={
"t014sub_reference":"6b0a6ae2a107027e78aba317",
"t014sub_ig_hcdr3_1shot_s000":"6b0a6af71353028215fd9cc1",
"t014sub_ig_hcdr3_best100_s022":"6b0a6b0e1505444128c17393",
"t014sub_ig_hcdr3_best100_s084":"6b0a6b1b13ddcbfe62b4510a",
"t014sub_ig_hcdr3_best100_s035":"6b0a6b2a1505444128c173c6",
"t014sub_ig_hcdr123_1shot_s000":"6b0a6b3a1353028215fd9ccc",
"t014sub_ig_hcdr123_best100_s092":"6b0a6b48f6e78e99d59f78ee",
"t014sub_ig_hcdr123_best100_s090":"6b0a6b56a107027e78aba322",
"t014sub_ig_hcdr123_best100_s023":"6b0a6b64875caafbc1f0aa1a",
"t014sub_ab_hcdr3_s02":"6b0a6b72a107027e78aba32d",
"t014sub_ab_hcdr3_s11":"6b0a6b801353028215fd9cd7",
"t014sub_ab_hcdr3_s15":"6b0a6b8ef6e78e99d59f792b",
"t014sub_ab_hcdr123_s02":"6b0a6b9c1353028215fd9ce3",
"t014sub_ab_hcdr123_s01":"6b0a6baa875caafbc1f0aa90",
"t014sub_ab_hcdr123_s03":"6b0a6bb8875caafbc1f0aab0"}
json.dump({"job_name":"Boltz2","panel_size":len(ids),"doc_ids":ids},open(R+"/inputs/execution_records/boltz2_doc_ids.json","w"),indent=1)
print("persisted",len(ids),"IDs")