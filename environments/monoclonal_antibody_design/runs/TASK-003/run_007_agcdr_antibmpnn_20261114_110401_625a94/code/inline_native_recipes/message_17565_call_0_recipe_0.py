import json
c = json.load(open('/home/boltzmann10/.sci/cache/scratch/task003_paper/boltz2_cands.json'))
for rank in ['1','2','3','4','5']:
    print(rank)
    for s in c[rank]:
        print(' ', s)
