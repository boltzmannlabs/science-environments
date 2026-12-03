import json
EPI=['A:348','A:349','A:352','A:381','A:383','A:407','A:408','A:410','A:411','A:414','A:416','A:417','A:437','A:439','A:440','A:442','A:464','A:465','A:466','A:467','A:468','A:469','A:470','A:471','A:472']
req={'complex_id':'t008_r002_epitope_local_v1',
     'heavy_chain_id':'H','light_chain_id':'L','antigen_chain_ids':['A'],
     'mask_cdrs':sorted(['HCDR1','HCDR2','HCDR3','LCDR1','LCDR2','LCDR3']),
     'epitope_residues':EPI,
     'max_feature_tokens':512,'max_tokens':416}
open('$W/input/raw_preprocessing_request.json'.replace('$W','/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_008_egfr_scfv_design/run_002/inputs/execution_records/raw/epitope_local_v1'),'w').write(json.dumps(req,indent=2)+'\n')
print('request written')
