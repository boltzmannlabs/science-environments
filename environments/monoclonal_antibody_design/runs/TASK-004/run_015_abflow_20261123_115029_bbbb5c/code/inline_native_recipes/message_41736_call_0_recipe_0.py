import json
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/research/'
ws=json.load(open(R+'antibody_workflow_scientist_v2.research.json'))
f=[x for x in ws['findings'] if x['finding_id']=='workflow/run-005-epitope-abgen-antibmpnn'][0]
print(json.dumps(f, indent=1)[:6000])
