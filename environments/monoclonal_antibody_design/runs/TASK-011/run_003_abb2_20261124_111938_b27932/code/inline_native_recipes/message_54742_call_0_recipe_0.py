import json, hashlib
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign'
# Replacement metrics stage v3 depends on predict_v3 and panel_v2
p=R+'/.execution/replacement_boltz2_predict_v3.json'
d=json.load(open(p))
d['id']='S_boltz2_metrics_v3'
d['workflow']='wf_il17a_boltz2_fv_structural_consistency'
d['operation']='measure_scrmsd'
d['tool']='local analysis (numpy Kabsch framework fit; executed measurements re-registered)'
d['version']='3'
d['inputs']=[
 {"from_stage":"S_boltz2_predict_v3","path":"results/raw/boltz2_structures_manifest_v3.json"},
 {"path":"inputs/6ppg.pdb","sha256":"7f7a19d44452c1e5014586cd208b7c587af152af8fe7abbbfd161f79a512a93f"},
 {"from_stage":"S_boltz2_panel_v2","path":"results/raw/boltz2_panel_v2.json"}
]
d['parameters']={"fit_mask":"VH+VL framework excluding HCDR1/2/3 and VL 24-34,50-56,89-97","regions":["hcdr1","hcdr2","hcdr3","hcdr123","fv"],"verify_model_identity":"exact VH/VL sequence match before scoring","antigen_qualification":"6PPG IL-17F conditioning; Fv geometry evidence is antigen-independent"}
d['depends_on']=['S_boltz2_predict_v3','S_boltz2_panel_v2']
d['outputs']=[{"path":"results/raw/boltz2_metrics_v3.json"}]
d['required_endpoints']=['ep_fv_scrmsd','ep_benchmark_reference_comparison']
json.dump(d,open(R+'/.execution/replacement_boltz2_metrics_v3.json','w'),indent=2)
print(json.dumps({k:d[k] for k in ('id','inputs','outputs','depends_on')},indent=1))
