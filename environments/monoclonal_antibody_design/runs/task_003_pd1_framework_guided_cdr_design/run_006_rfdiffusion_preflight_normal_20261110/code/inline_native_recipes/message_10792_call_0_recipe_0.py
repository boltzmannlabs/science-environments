import json,glob,os
rows=[]
for p in sorted(glob.glob('/home/boltzmann10/.sci/cache/scratch/tfold_task003/designab_cdrh3_aar_single_*.jsonl')): rows += [json.loads(l) for l in open(p)]
print('failed', [r for r in rows if r['status']!='completed'])
completed=[r for r in rows if r['status']=='completed']
print('completed',len(completed),'micro',sum(r['correct'] for r in completed)/sum(r['masked_length'] for r in completed),'macro',sum(r['AAR'] for r in completed)/len(completed),'correct',sum(r['correct'] for r in completed),'masked',sum(r['masked_length'] for r in completed))
p='/home/boltzmann10/.sci/cache/scratch/tfold_task003/designab_cdrh3_aar.jsonl'
if os.path.exists(p):
 s=[json.loads(l) for l in open(p)]
 print('stepwise_partial',len(s),'micro',sum(r['correct'] for r in s)/sum(r['masked_length'] for r in s),'macro',sum(r['AAR'] for r in s)/len(s))