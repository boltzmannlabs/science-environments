import json, os, hashlib
ENV='/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design'
T='task_008_egfr_scfv_design'
def sha(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        for b in iter(lambda:f.read(1<<20),b''): h.update(b)
    return h.hexdigest()
ok=True
# 1. configs: exactly 5 keys
for rid in ['run_001','run_002','run_003']:
    p=f'{ENV}/configs/{T}/{rid}.json'
    d=json.load(open(p))
    keys=sorted(d.keys())
    exp=['llm_model','llm_version','time_budget','tokens_used','use_subagent']
    good = keys==exp
    ok &= good
    print(f'config {rid}: 5 keys={good} {keys if not good else ""}')
    # run.yaml hash link
    y=open(f'{ENV}/src/{T}/{rid}/run.yaml').read()
    h=sha(p)
    good2 = h in y
    ok &= good2
    print(f'  run.yaml links config sha256: {good2}')
# 2. logs exactly 2 files
for rid in ['run_001','run_002','run_003']:
    d=f'{ENV}/src/{T}/{rid}/logs'
    fs=sorted(os.listdir(d))
    good = fs==['agent_scientist_log.md','execution_summary.md'] and all(os.path.isfile(f'{d}/{x}') for x in fs)
    ok &= good
    print(f'logs {rid}: exactly 2 files={good} {fs if not good else ""}')
# 3. execution_records set
need=['full_config.json','tool_details.json','run_files.csv','observable_events.jsonl']
for rid in ['run_001','run_002','run_003']:
    d=f'{ENV}/src/{T}/{rid}/inputs/execution_records'
    fs=sorted(os.listdir(d))
    good=all(n in fs for n in need)
    ok &= good
    print(f'execution_records {rid}: {good} {fs}')
    for n in need:
        p=f'{d}/{n}'
        if n.endswith('.json'):
            json.load(open(p))
    import json as j
    for line in open(f'{d}/observable_events.jsonl'):
        j.loads(line)
    print('  JSON/JSONL valid')
# 4. saved_artifacts.csv
for rid in ['run_001','run_002','run_003']:
    p=f'{ENV}/src/{T}/{rid}/inputs/saved_artifacts.csv'
    import csv
    rows=list(csv.reader(open(p)))
    print(f'saved_artifacts {rid}: {len(rows)-1} files inventoried (valid={os.path.exists(p)})')
    ok &= os.path.exists(p)
# 5. benchmark figures exactly two named PNGs
fig=f'{ENV}/benchmark/monoclonal_antibody_design/{T}/figures'
fs=sorted(os.listdir(fig))
good = fs==['results_comparison.png','workflow_results.png']
ok &= good
print(f'benchmark figures: exactly two mandated names={good} {fs}')
for n in ['reference.md','comparison.md']:
    ok &= os.path.exists(f'{ENV}/benchmark/monoclonal_antibody_design/{T}/{n}')
# comparison.md embeds both with captions
cm=open(f'{ENV}/benchmark/monoclonal_antibody_design/{T}/comparison.md').read()
good=all(s in cm for s in ['results_comparison.png','workflow_results.png','!['])
ok &= good
print(f'comparison.md embeds both figures: {good}')
# 6. results tree per run
for rid,needf in [('run_001',['run.json','report.md','candidates.csv','shortlist.csv','sequences.fasta','metrics.csv','benchmark_comparison.csv']),
                  ('run_002',['run.json','report.md']),
                  ('run_003',['run.json','report.md','metrics.csv','benchmark_comparison.csv','sequences.fasta'])]:
    d=f'{ENV}/results/{T}/{rid}'
    miss=[n for n in needf if not os.path.exists(f'{d}/{n}')]
    print(f'results {rid}: missing={miss}')
    ok &= not miss
    j=json.load(open(f'{d}/run.json'))
    print(f"  run.json status={j['status']}, portable links={'@results/' in json.dumps(j)}")
# 7. poller still alive + last poll
import subprocess
r=subprocess.run(['ps','-C','python3','-o','pid,args'],capture_output=True,text=True).stdout
alive='poll_boltzmann.py' in r
tail=open('/home/boltzmann10/.sci/cache/scratch/t008_poll/poller.log').read().strip().split('\n')[-1]
print(f'poller alive={alive}; last poll: {tail}')
print('=== ALL CHECKS PASS ===' if ok else '=== FAILURES ABOVE ===')
