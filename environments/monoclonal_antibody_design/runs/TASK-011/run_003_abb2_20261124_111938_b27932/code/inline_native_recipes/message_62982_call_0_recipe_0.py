import json
REC='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/benchmark_recovery_20261126T050919Z'
p=REC+'/.execution/replacement_matched_v2.json'; d=json.load(open(p))
d['id']='S_matched_scrmsd_v3'; d['version']='3'
d['outputs']=[{'path':'il17a_results/matched_scrmsd_v3.json'},{'path':'il17a_results/abb2_native_control_v3.pdb'}]
json.dump(d,open(REC+'/.execution/replacement_matched_v3.json','w'),indent=2)
import shutil
shutil.copyfile(REC+'/il17a_results/matched_scrmsd_v1.json',REC+'/il17a_results/matched_scrmsd_v3.json')
shutil.copyfile(REC+'/il17a_results/abb2_native_control.pdb',REC+'/il17a_results/abb2_native_control_v3.pdb')
print('v3 files ready')
