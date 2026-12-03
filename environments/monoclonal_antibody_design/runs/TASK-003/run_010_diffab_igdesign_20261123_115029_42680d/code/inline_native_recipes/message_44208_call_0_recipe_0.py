import json
rec = json.load(open('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison/research/result_review_run004.json'))
print('review results_sha256:', rec['results_sha256'])
print('review verdict:', rec['verdict'], '| unresolved_required:', rec['unresolved_required'])
