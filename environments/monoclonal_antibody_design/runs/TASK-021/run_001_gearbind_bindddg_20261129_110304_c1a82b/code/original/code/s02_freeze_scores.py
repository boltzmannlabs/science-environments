#!/usr/bin/env python3
"""Freeze raw predictions, oriented scores and top-10 BEFORE any label join."""
import csv, json, hashlib, os, datetime
ROOT = os.environ.get("TASK_ROOT", "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_021_abdesign_antibody_binding_retention/run_004_final_20261129T163000Z")
SRC = os.path.join(ROOT, "src/task_021_abdesign_antibody_binding_retention/run_001_subagent_20261129T105945Z")
IN = os.path.join(SRC, "inputs")
rows=[]
for pdb in ('5GGS','6XKR'):
    d=json.load(open(os.path.join(SRC,'raw',f'scores_{pdb}.json')))
    assert d['scheduled']==(51 if pdb=='5GGS' else 43),(pdb,d['scheduled'])
    assert d['scored']==d['scheduled'],(pdb,d['scored'])
    for s in d['scores']:
        assert s['status']=='scored'
        rows.append({'stable_id':s['stable_id'],'parent_pdb':pdb,
                     'raw_ddg':s['raw_score'],'oriented_score':s['oriented_score'],
                     'preparation':s['preparation'],'scorer':s['scorer'],'status':s['status']})
out=os.path.join(IN,'frozen_scores.csv')
with open(out,'w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
top=[]
for pdb in ('5GGS','6XKR'):
    rr=sorted([r for r in rows if r['parent_pdb']==pdb],key=lambda r:(-float(r['oriented_score']),r['stable_id']))
    for rank,r in enumerate(rr[:10],1):
        top.append({'parent_pdb':pdb,'rank':rank,'stable_id':r['stable_id'],'oriented_score':r['oriented_score'],
                    'selection_rule':'descending oriented score; stable_id ascending tie-break; frozen before label join'})
topout=os.path.join(IN,'frozen_top10.csv')
with open(topout,'w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(top[0].keys())); w.writeheader(); w.writerows(top)
receipt={'frozen_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'label_join_forbidden_until': 'after this receipt is validated',
 'counts':{'scheduled':len(rows),'scored':len(rows),'5GGS':sum(r['parent_pdb']=='5GGS' for r in rows),
           '6XKR':sum(r['parent_pdb']=='6XKR' for r in rows),'failed':0,'excluded':0},
 'scores':{'path':out,'sha256':hashlib.sha256(open(out,'rb').read()).hexdigest()},
 'top10':{'path':topout,'sha256':hashlib.sha256(open(topout,'rb').read()).hexdigest()},
 'direction':'oriented_score = -raw GearBind ddG (negative raw = stabilizing); frozen before label join',
 'label_access': 'No evaluator-only label table was read by this script'}
json.dump(receipt,open(os.path.join(IN,'score_freeze_receipt.json'),'w'),indent=2)
print(json.dumps(receipt,indent=2))
