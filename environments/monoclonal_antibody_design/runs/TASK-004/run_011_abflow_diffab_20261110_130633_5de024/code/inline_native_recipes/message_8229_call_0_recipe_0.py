
import json
d = json.load(open('/home/boltzmann10/.sci/cache/scratch/lcat_task/antibmpnn_aar.json'))
print(type(d), len(d))
print(json.dumps(d[:3], indent=1))
aars = [x.get('aar') for x in d if isinstance(x, dict) and x.get('aar') is not None]
if aars:
    print(f"AAR mean: {sum(aars)/len(aars):.4f} best: {max(aars):.4f}")
    caars = [x.get('caar') for x in d if isinstance(x, dict) and x.get('caar') is not None]
    if caars: print(f"CAAR mean: {sum(caars)/len(caars):.4f} best: {max(caars):.4f}")
