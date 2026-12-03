#!/usr/bin/env python3
"""Freeze per-method rankings from native score shards BEFORE any label access."""
import csv, glob, hashlib, json, os
from datetime import datetime, timezone
RUN='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_020_flab_antibody_developability_ranking/run_001_subagent_20261129T105945Z'
RESULTS=RUN+'/results/task_020_flab_antibody_developability_ranking/run_001_subagent_20261129T105945Z'
SRC=RUN+'/src/task_020_flab_antibody_developability_ranking/run_001_subagent_20261129T105945Z'
freeze=json.load(open(SRC+'/code/method_freeze.json'))
methods=['G1_progen2_small','G2_esm2_150m']
def sha(p):
 h=hashlib.sha256()
 with open(p,'rb') as f:
  for b in iter(lambda:f.read(65536),b''): h.update(b)
 return h.hexdigest()
manifest={'frozen_utc':datetime.now(timezone.utc).isoformat(),'methods':{},'label_file_read':False}
for m in methods:
 files=sorted(glob.glob(RESULTS+'/raw/scores_'+m+'_*.csv'))
 # exclude 2-row readiness pilots; full-panel shards are 500-row ranges
 files=[p for p in files if '/failed_attempts/' not in p and not p.endswith('_0000_0002.csv')]
 rows=[]; failed=[]
 for p in files:
  with open(p) as f:
   for r in csv.DictReader(f):
    if r['status']=='scored' and r['mean_ppl']:
     rows.append((r['row_id'],int(r['source_row']),r['pair_hash'],float(r['mean_ppl']),float(r['heavy_ppl']),float(r['light_ppl'])))
    else: failed.append({'row_id':r['row_id'],'reason':r['status']})
 assert len(rows)+len(failed)==4275,(m,len(rows),len(failed))
 ids=[r[0] for r in rows]; assert len(set(ids))==len(ids),'duplicate row IDs'
 ordered=sorted(rows,key=lambda r:(r[3],r[1]))
 ranks={r[0]:i+1 for i,r in enumerate(ordered)}
 manifest['methods'][m]={'shards':[{'path':p,'sha256':sha(p)} for p in files],'scored':len(rows),'failed':len(failed),'failed_rows':failed,'pred_sha256':None}
 with open(RESULTS+'/raw/frozen_preds_'+m+'.csv','w',newline='') as f:
  w=csv.writer(f);w.writerow(['row_id','source_row','pair_hash','mean_ppl','rank','heavy_ppl','light_ppl'])
  for r in rows: w.writerow([r[0],r[1],r[2],repr(r[3]),ranks[r[0]],repr(r[4]),repr(r[5])])
 manifest['methods'][m]['pred_sha256']=sha(RESULTS+'/raw/frozen_preds_'+m+'.csv')
 with open(RESULTS+'/shortlist_'+m+'.csv','w',newline='') as f:
  w=csv.writer(f);w.writerow(['rank','row_id','source_row','pair_hash','mean_ppl','heavy','light','selection_rule'])
  panel={r['row_id']:r for r in csv.DictReader(open(SRC+'/inputs/scoring_panel/panel_unlabeled.csv'))}
  for i,r in enumerate(ordered[:20],1):
   p=panel[r[0]]
   w.writerow([i,r[0],r[1],r[2],repr(r[3]),p['heavy'],p['light'],'20 lowest mean_ppl; ties source_row asc; frozen before label join'])
 manifest['methods'][m]['top20_sha256']=sha(RESULTS+'/shortlist_'+m+'.csv')
 manifest['methods'][m]['top20_row_ids']=[r[0] for r in ordered[:20]]
manifest['top20_overlap']=sorted(set(manifest['methods']['G1_progen2_small']['top20_row_ids'])&set(manifest['methods']['G2_esm2_150m']['top20_row_ids']))
json.dump(manifest,open(RESULTS+'/raw/ranking_freeze_manifest.json','w'),indent=2)
print(json.dumps({'frozen_utc':manifest['frozen_utc'],'methods':{k:{kk:vv for kk,vv in v.items() if kk in ('scored','failed','pred_sha256','top20_sha256')} for k,v in manifest['methods'].items()},'top20_overlap':len(manifest['top20_overlap'])},indent=2))