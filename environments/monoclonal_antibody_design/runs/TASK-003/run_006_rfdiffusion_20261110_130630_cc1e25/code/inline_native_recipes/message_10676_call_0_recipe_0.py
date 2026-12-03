import json
p='/home/boltzmann10/.sci/cache/scratch/tfold_task003/pd1_screen.jsonl'
rows=[json.loads(x) for x in open(p)]
print(len(rows), rows[0]['id'], rows[-1]['id'])
print([r['id'] for r in rows[-10:]])
print(sum(r['status']=='completed' for r in rows), sum(r['status']=='failed' for r in rows))