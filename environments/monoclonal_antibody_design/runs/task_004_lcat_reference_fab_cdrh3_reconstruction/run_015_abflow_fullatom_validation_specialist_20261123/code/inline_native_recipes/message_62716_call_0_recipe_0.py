import json
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124/benchmark_recovery_20261126T050919Z'
d=json.load(open(R+'/research/ledger_imports/benchmark_tr4.json'))
for k in ('schema_version','task_id','run_id','phase','worker','status','scientific_execution_performed','native_run_id'):
    print(k,repr(d.get(k)))
print('keys:',list(d.keys()))
