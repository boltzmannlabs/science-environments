import json, glob, os
DEST = "/home/boltzmann10/.sci/cache/scratch/boltz2_confidence"
for d in sorted(os.listdir(DEST))[:2]:
    print(d, "->", os.listdir(f"{DEST}/{d}"))
f = sorted(glob.glob(f"{DEST}/reference/**/*confidence*.json", recursive=True))
print(f)
cf = json.load(open(f[0]))
print(json.dumps(cf, indent=1))