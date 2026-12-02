import json
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design'
ev=json.load(open(R+'/work/p4_v2/p4_evidence.json'))
ev['endpoints']=[{"id":"EP_CTRL_NATIVE_RECON","status":"computed",
 "values":{"n":75,"aar_all_1p0":75,"rmsd_max":2.8e-07,"epitope_f1_all_1p0":75,
 "caar_fnat_1p0_on_contact_complexes":69,"zero_native_contact_complexes":6},
 "definition":"Positive control: harness run with native CDR-H3 sequence+structure as prediction",
 "note":"strict pass 75/75 (AAR, RMSD, epitope F1); CAAR/Fnat = 1.0 on all 69 complexes with >=1 native H3-antigen CA-CA 8A contact; 6 complexes have zero native H3 contacts (source denominator zero)"}]
json.dump(ev,open(R+'/work/p4_v2/p4_evidence.json','w'),indent=2); print('ok')
