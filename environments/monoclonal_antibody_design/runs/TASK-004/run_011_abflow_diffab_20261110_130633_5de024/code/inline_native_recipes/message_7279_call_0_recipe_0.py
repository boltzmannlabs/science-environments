
import json

entries = []
with open('/home/boltzmann10/.sci/cache/scratch/lcat_task/abflow/datasets/RAbD/test.json') as f:
    for line in f:
        line = line.strip()
        if line:
            entries.append(json.loads(line))

print("Total entries:", len(entries))
print("Keys of first entry:", list(entries[0].keys()) if entries else None)
# Find 5bv7
for i, e in enumerate(entries):
    if '5bv7' in json.dumps(e).lower():
        print(f"\nFound 5bv7 at index {i}")
        print(json.dumps(e, indent=2)[:4000])
        break
