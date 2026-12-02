import json, glob, os, csv, subprocess
from pathlib import Path
root = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison')
OUT = root/'runs/EVAL'
def find_key(o, key):
    if isinstance(o, dict):
        for k, v in o.items():
            if k.lower() == key: return float(v)
            r = find_key(v, key)
            if r is not None: return r
    elif isinstance(o, list):
        for v in o:
            r = find_key(v, key)
            if r is not None: return r
    return None
ids = [r['candidate_id'] for r in csv.DictReader(open(root/'pd1_results/shortlist.csv'))] + ['comparator_H965','comparator_D12']
rows = []
for cid in ids:
    d = OUT/'protenix'/cid/'prot_out'
    poses = []
    for cj in sorted(glob.glob(str(d/'**'/'*summary_confidence*sample_*.json'), recursive=True)):
        try: j = json.load(open(cj))
        except Exception: continue
        iptm, plddt = find_key(j,'iptm'), find_key(j,'plddt')
        rel = os.path.relpath(cj, OUT)
        seed = 'unknown'
        for part in rel.split(os.sep):
            if part.startswith('seed_'): seed = part.replace('seed_','')
        sample = cj.split('sample_')[-1].split('.json')[0]
        poses.append({'seed':seed,'sample':int(sample),'iptm':iptm,'plddt':plddt,'cif':cj.rsplit('summary_confidence',1)[0]})
    good = [p for p in poses if p['iptm'] is not None]
    best = max(good, key=lambda p: p['iptm'])
    seed_best = {}
    for p in good:
        s = p['seed']
        if s not in seed_best or p['iptm'] > seed_best[s]: seed_best[s] = p['iptm']
    rows.append({'candidate_id':cid,'status':'ok','n_poses':len(good),
        'best_iptm_15':round(best['iptm'],4),'best_plddt_15':round(best['plddt'],2) if best['plddt'] is not None else None,
        'best_seed':best['seed'],'best_sample':best['best_sample'] if 'best_sample' in best else best['sample'],
        'iptm_seed101':round(seed_best['101'],4) if '101' in seed_best else '',
        'iptm_seed102':round(seed_best['102'],4) if '102' in seed_best else '',
        'iptm_seed103':round(seed_best['103'],4) if '103' in seed_best else '',
        'screen_best_iptm_5pose':'',})
# join screening-tier values for context
scr = {r['candidate_id']: r for r in csv.DictReader(open(OUT/'ev_protenix_scores.csv'))}
for r in rows:
    if r['candidate_id'] in scr: r['screen_best_iptm_5pose'] = scr[r['candidate_id']].get('best_iptm','')
with open(OUT/'ev_refine_scores.csv','w',newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
for r in rows: print(r['candidate_id'], 'n=',r['n_poses'], 'refine_best=',r['best_iptm_15'], 'screen_best=',r['screen_best_iptm_5pose'])