import json, os, zipfile
raw = json.load(open('/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_003_pd1_framework_guided_cdr_design/runs/run_001/metrics_raw.json'))
b2 = raw['boltz2']
os.makedirs('run004_pkg', exist_ok=True)
with zipfile.ZipFile('run004_pkg/boltz2_models.zip', 'w', zipfile.ZIP_DEFLATED) as z:
    for tag in ['H965_control','cand_rank1','cand_rank2','cand_rank3','cand_rank4','cand_rank5']:
        for pair, m in b2[tag].items():
            if 'pdb' not in m: continue
            safe = pair.replace(':','_').replace('[','').replace(']','').replace(', ','_').replace(' ','')
            z.write(m['pdb'], f'{tag}_{safe}.pdb')
with zipfile.ZipFile('run004_pkg/boltz2_models_conf.zip', 'w', zipfile.ZIP_DEFLATED) as z:
    n=0
    for tag in ['H965_control','cand_rank1','cand_rank2','cand_rank3','cand_rank4','cand_rank5']:
        for pair, m in b2[tag].items():
            if 'pdb' not in m: continue
            d = os.path.dirname(m['pdb'])
            safe = pair.replace(':','_').replace('[','').replace(']','').replace(', ','_').replace(' ','')
            for f in os.listdir(d):
                if f.endswith(('.pdb','.npz','.json')):
                    z.write(os.path.join(d, f), f'{tag}_{safe}/{f}'); n+=1
print('models zip:', [i.filename for i in zipfile.ZipFile('run004_pkg/boltz2_models.zip').infolist()][:3], '...')
print('conf zip files:', n)
