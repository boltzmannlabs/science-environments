import json, os, subprocess
ENV='/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design'
T='task_008_egfr_scfv_design'
ok=True
# reader2 alive + polled same doc
r=subprocess.run(['ps','-p','2322585','-o','pid,args','--no-headers'],capture_output=True,text=True).stdout.strip()
print('reader2 alive:', bool(r) and 'epitope_abgen:6afb04eb9850a93adf684c8f' in r)
log=open('/home/boltzmann10/.sci/cache/scratch/t008_poll/poller.log').read().strip().split('\n')
print('reader2 last line:', log[-1])
# logs exactly 2 files all runs
for rid in ['run_001','run_002','run_003']:
    fs=sorted(os.listdir(f'{ENV}/src/{T}/{rid}/logs'))
    good=fs==['agent_scientist_log.md','execution_summary.md']
    ok&=good; print(f'logs {rid}: {fs} ok={good}')
# run_002 jsons still valid + records updated
td=json.load(open(f'{ENV}/src/{T}/run_002/inputs/execution_records/tool_details.json'))
print('C02 polling readers:', sorted(td['C02']['polling'].keys()))
ev=[json.loads(l) for l in open(f'{ENV}/src/{T}/run_002/inputs/execution_records/observable_events.jsonl')]
print('events:', len(ev), '| last:', ev[-1]['event'], ev[-1]['utc'])
# saved_artifacts includes polling evidence
rows=open(f'{ENV}/src/{T}/run_002/inputs/saved_artifacts.csv').read()
print('polling evidence inventoried:', 'polling/reader1' in rows and 'README.md' in rows)
# polling folder content
pd_=f'{ENV}/src/{T}/run_002/inputs/execution_records/polling'
print('polling dir:', sorted(os.listdir(pd_)), '| reader1 dir:', sorted(os.listdir(f'{pd_}/reader1_20261116T1329-1931')))
print('ALL OK' if ok else 'FAIL')
