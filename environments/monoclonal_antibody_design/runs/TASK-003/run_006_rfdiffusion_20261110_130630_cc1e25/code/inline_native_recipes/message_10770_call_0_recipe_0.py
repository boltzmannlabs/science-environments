import json
p='/home/boltzmann10/.sci/cache/scratch/tfold_task003/designab_cdrh3_aar.jsonl'
rows=[json.loads(l) for l in open(p)]
print(len(rows)); print(rows)