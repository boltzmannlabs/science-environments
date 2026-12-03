import json
NEW='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124'
ws=json.load(open(NEW+'/research/antibody_workflow_scientist_v2.research_update_20261124.json'))
f=[x for x in ws['findings'] if x['finding_id']=='workflow/update-wfc-pool-resolution-and-rescope'][0]
print(f['claim'])
print()
print('NEXT:',f.get('next_action'))
