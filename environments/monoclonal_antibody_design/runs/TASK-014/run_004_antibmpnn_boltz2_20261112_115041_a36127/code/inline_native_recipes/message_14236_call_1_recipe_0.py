import json, glob, os
DEST = "/home/boltzmann10/.sci/cache/scratch/boltz2_confidence"
f = glob.glob(f"{DEST}/reference/*.json") + glob.glob(f"{DEST}/reference/**/*.json", recursive=True)
print("files under reference/:", f[:5])
conf_file = [x for x in f if "confidence" in x]
if conf_file:
    cf = json.load(open(conf_file[0]))
    print("top-level keys:", list(cf.keys()) if isinstance(cf, dict) else type(cf))
    if isinstance(cf, dict):
        for k, v in cf.items():
            if not isinstance(v, (list, dict)):
                print(f"  {k} = {v}")
            else:
                print(f"  {k}: {type(v).__name__} len={len(v) if hasattr(v,'__len__') else '?'}")