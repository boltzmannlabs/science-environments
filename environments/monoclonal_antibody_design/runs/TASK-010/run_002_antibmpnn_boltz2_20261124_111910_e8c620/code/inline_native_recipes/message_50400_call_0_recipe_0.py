import json
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design'
ev=json.load(open(R+'/work/p4_v2/p4_evidence.json'))
ep=ev['endpoints'][0]
ep['evidence_path']='work/p4_v2/converter_validation_report.json'
ep['value']={'aar_all_1p0':75,'rmsd_max':2.8e-07,'epitope_f1_all_1p0':75,'caar_fnat_1p0_on_69_contact_complexes':69}
json.dump(ev,open(R+'/work/p4_v2/p4_evidence.json','w'),indent=2); print('ok')
