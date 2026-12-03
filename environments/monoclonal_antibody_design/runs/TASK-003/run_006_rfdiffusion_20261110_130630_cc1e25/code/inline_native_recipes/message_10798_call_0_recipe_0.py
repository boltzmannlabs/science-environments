import json,glob,os
rows=[]
for p in sorted(glob.glob('/home/boltzmann10/.sci/cache/scratch/tfold_task003/designab_cdrh3_aar_single_*.jsonl')): rows += [json.loads(l) for l in open(p)]
for p in sorted(glob.glob('/home/boltzmann10/.sci/cache/scratch/tfold_task003/retry_*.jsonl')): rows += [json.loads(l) for l in open(p)]
by={r['id']:r for r in rows}; rows=list(by.values())
print('unique',len(rows),'completed',sum(r['status']=='completed' for r in rows),'failed',sum(r['status']!='completed' for r in rows))
print('micro',sum(r['correct'] for r in rows if r['status']=='completed')/sum(r['masked_length'] for r in rows if r['status']=='completed'))
print('macro',sum(r['AAR'] for r in rows if r['status']=='completed')/sum(r['status']=='completed' for r in rows))
print('correct',sum(r['correct'] for r in rows if r['status']=='completed'),'masked',sum(r['masked_length'] for r in rows if r['status']=='completed'))
print('failed', [r for r in rows if r['status']!='completed'])