import json
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/research/'
rv=json.load(open(R+'monoclonal_evidence_reviewer_v2.preflight_review.json'))
for f in rv['findings']:
    print('---', f['finding_id'])
    print((f.get('claim') or '')[:1500])
    print()
