import json,glob,statistics
ps=glob.glob('/home/boltzmann10/.sci/cache/scratch/tfold_task003/designab_cdrh3_aar_single_*.jsonl')
rows=[]
for p in sorted(ps): rows += [json.loads(l) for l in open(p)]
print('rows',len(rows),'completed',sum(r['status']=='completed' for r in rows),'failed',sum(r['status']!='completed' for r in rows))
print('micro',sum(r['correct'] for r in rows)/sum(r['masked_length'] for r in rows),'macro',sum(r['AAR'] for r in rows)/len(rows),'correct',sum(r['correct'] for r in rows),'masked',sum(r['masked_length'] for r in rows))
print('minmax',min(r['AAR'] for r in rows),max(r['AAR'] for r in rows))
# partial stepwise
p='/home/boltzmann10/.sci/cache/scratch/tfold_task003/designab_cdrh3_aar.jsonl'
if __import__('os').path.exists(p):
 s=[json.loads(l) for l in open(p)]
 print('stepwise_partial',len(s),sum(r['correct'] for r in s)/sum(r['masked_length'] for r in s),sum(r['AAR'] for r in s)/len(s))