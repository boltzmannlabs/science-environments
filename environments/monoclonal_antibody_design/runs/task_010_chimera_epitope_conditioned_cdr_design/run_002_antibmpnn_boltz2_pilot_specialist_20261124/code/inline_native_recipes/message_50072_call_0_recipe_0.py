import json
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design'
ev=json.load(open(R+'/prep/p0_evidence_v3.json'))
ev['outcome']='success'
ev['summary']='Zenodo chimera-bench-v1.0.zip (878,617,649 B) downloaded once, md5 f9c8d890f1a219ac60dec7b2184ed799 verified; repo pinned at c0ada2ff045e1622ef39e4a25db34724813f378a; 2,921 feature .pt + 2,721 structures extracted and manifest-frozen (v3 manual record of attempt 2396d83a rc=0)'
json.dump(ev,open(R+'/prep/p0_evidence_v3.json','w'),indent=2); print('ok')
