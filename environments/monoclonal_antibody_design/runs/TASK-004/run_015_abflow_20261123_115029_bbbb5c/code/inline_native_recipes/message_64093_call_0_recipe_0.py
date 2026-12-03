import json
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124/benchmark_recovery_20261126T050919Z'
# look at a previously accepted import adapter's top-level shape
for fn in ['execution/result_review_import.json','research/ledger_imports/review_tr4.json']:
    d=json.load(open(R+'/'+fn))
    print(fn,'keys:',list(d.keys()))
    print('  task=',d.get('task'),'schema=',d.get('schema_version'))
