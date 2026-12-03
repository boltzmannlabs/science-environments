import json,glob,math
files=['/home/boltzmann10/.sci/cache/scratch/tfold_task003/pd1_screen.jsonl']+sorted(glob.glob('/home/boltzmann10/.sci/cache/scratch/tfold_task003/pd1_screen_[0-9]*_[0-9]*.jsonl'))
by={}
for p in files:
 for l in open(p):
  r=json.loads(l)
  if r.get('label') is not None: by[r['id']]=r
rows=list(by.values())
for score in ['ipTM','pTM']:
 pos=[r[score] for r in rows if r['label']==1]; neg=[r[score] for r in rows if r['label']==0]
 auc=(sum(p>n for p in pos for n in neg)+.5*sum(p==n for p in pos for n in neg))/(len(pos)*len(neg))
 print(score,auc)
# combinations
for a in [0,.25,.5,.75,1]:
 pos=[a*r['ipTM']+(1-a)*r['pTM'] for r in rows if r['label']==1]; neg=[a*r['ipTM']+(1-a)*r['pTM'] for r in rows if r['label']==0]
 auc=(sum(p>n for p in pos for n in neg)+.5*sum(p==n for p in pos for n in neg))/(len(pos)*len(neg))
 print('mix ip',a,auc)