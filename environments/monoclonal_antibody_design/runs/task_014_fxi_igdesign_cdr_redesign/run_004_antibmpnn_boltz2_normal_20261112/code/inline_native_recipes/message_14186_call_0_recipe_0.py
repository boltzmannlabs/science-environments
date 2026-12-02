import json
DEST = "/home/boltzmann10/.sci/cache/scratch/boltz2_confidence"
cf = json.load(open(f"{DEST}/reference/confidence_1_model_0.json")) if __import__('os').path.exists(f"{DEST}/reference/confidence_1_model_0.json") else None
import os, glob
f = glob.glob(f"{DEST}/reference/*.json")
f = [x for x in f if "confidence" in x][0]
cf = json.load(open(f))
print(json.dumps(cf, indent=1))