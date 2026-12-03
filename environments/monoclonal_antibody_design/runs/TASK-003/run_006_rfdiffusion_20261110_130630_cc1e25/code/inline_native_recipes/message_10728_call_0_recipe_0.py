import json,glob,os,math
from pathlib import Path
files=['/home/boltzmann10/.sci/cache/scratch/tfold_task003/pd1_screen.jsonl']+sorted(glob.glob('/home/boltzmann10/.sci/cache/scratch/tfold_task003/pd1_screen_[0-9]*_[0-9]*.jsonl'))
rows=[]
for p in files:
 for line in open(p):
  r=json.loads(line)
  if r.get('label') is not None: rows.append(r)
# dedupe id, retain latest
by={r['id']:r for r in rows}
rows=list(by.values())
print('files',len(files),'rows',len(rows),'completed',sum(r['status']=='completed' for r in rows),'failed',sum(r['status']!='completed' for r in rows))
ids=set(open('/home/boltzmann10/.sci/cache/scratch/tfold_task003/data/test_set/PD-1/prot_ids.txt').read().split())
print('expected',len(ids),'missing',len(ids-set(by)), 'extra_in_label',len(set(by)-ids))
for r in rows:
 if r['id'] not in ids: print('extra',r)
valid=[r for r in rows if r['id'] in ids and r['status']=='completed']
# manual rank AUROC using positive-vs-negative pair probability, ties half
pos=[r['ipTM'] for r in valid if r['label']==1]; neg=[r['ipTM'] for r in valid if r['label']==0]
auc=(sum(1 for p in pos for n in neg if p>n)+0.5*sum(1 for p in pos for n in neg if p==n))/(len(pos)*len(neg))
ranked=sorted(valid,key=lambda r:r['ipTM'],reverse=True)
k=math.ceil(len(valid)*0.01)
hits=sum(r['label']==1 for r in ranked[:k])
ef_fractional=hits/(len(valid)*0.01)/(sum(r['label']==1 for r in valid)/len(valid))
ef_discrete=(hits/k)/(sum(r['label']==1 for r in valid)/len(valid))
print('n',len(valid),'pos',len(pos),'neg',len(neg),'auc',auc,'topk',k,'hits',hits,'ef_fractional',ef_fractional,'ef_discrete',ef_discrete)
print('top',[(r['id'],r['label'],r['ipTM']) for r in ranked[:12]])