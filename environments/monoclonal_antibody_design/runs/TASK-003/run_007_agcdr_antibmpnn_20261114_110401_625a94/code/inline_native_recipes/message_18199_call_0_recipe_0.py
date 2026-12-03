import json, zipfile
raw = json.load(open('/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_003_pd1_framework_guided_cdr_design/runs/run_001/metrics_raw.json'))
b2 = raw['boltz2']
files = []
for tag in ['H965_control','cand_rank1','cand_rank2','cand_rank3','cand_rank4','cand_rank5']:
    for pair, m in b2[tag].items():
        if 'pdb' in m:
            safe = pair.replace(':','_').replace('[','').replace(']','').replace(', ','_').replace(' ','')
            files.append((m['pdb'], f'{tag}_{safe}.pdb'))
for i, chunk in enumerate([files[:6], files[6:]], start=1):
    with zipfile.ZipFile(f'prodigy_set{i}.zip', 'w', zipfile.ZIP_DEFLATED) as z:
        for src, arc in chunk:
            z.write(src, arc)
    print(f'prodigy_set{i}.zip', [a for _, a in chunk])
