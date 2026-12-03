import json
NEW='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124'
rv=json.load(open(NEW+'/research/monoclonal_evidence_reviewer_v2.preflight_review_20261124.json'))
for f in rv['findings']:
    print('####',f['finding_id'])
    print((f.get('claim') or '')[:900]); print()
