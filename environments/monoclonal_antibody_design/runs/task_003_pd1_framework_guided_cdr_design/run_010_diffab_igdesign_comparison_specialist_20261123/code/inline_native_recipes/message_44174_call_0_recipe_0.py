import csv, os, hashlib
from pathlib import Path
root = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison')
rows = [r for r in csv.DictReader(open(root/'pd1_results/benchmark_comparison.csv')) if r['record_class']=='historical_context']
for r in rows:
    loc = r['source_locator']
    path = loc.split(' sha256=')[0]
    exists = os.path.isfile(path)
    h = hashlib.sha256(open(path,'rb').read()).hexdigest()[:16] if exists else 'N/A'
    print(r['record_id'], '| exists:', exists, '| file sha:', h)
    print('  locator path:', path)
# compare against the env-repo comparison.md actually used in packaging
env_md = '/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/benchmark/monoclonal_antibody_design/task_003_pd1_framework_guided_cdr_design/comparison.md'
print('env comparison.md sha:', hashlib.sha256(open(env_md,'rb').read()).hexdigest()[:16])