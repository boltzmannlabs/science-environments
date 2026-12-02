
import json

with open('/home/boltzmann10/.sci/cache/scratch/lcat_task/abflow/datasets/RAbD/test.json') as f:
    test = json.load(f)

print(type(test), len(test) if hasattr(test, '__len__') else '')
# Find 5bv7
if isinstance(test, list):
    for i, entry in enumerate(test):
        if isinstance(entry, dict):
            s = json.dumps(entry)
            if '5bv7' in s.lower() or '5BV7' in s:
                print(f"Found at index {i}")
                print(json.dumps(entry, indent=2)[:3000])
                break
elif isinstance(test, dict):
    print(list(test.keys())[:20])
    for k in test:
        if '5bv7' in str(k).lower():
            print("KEY:", k)
            print(json.dumps(test[k], indent=2)[:3000])
