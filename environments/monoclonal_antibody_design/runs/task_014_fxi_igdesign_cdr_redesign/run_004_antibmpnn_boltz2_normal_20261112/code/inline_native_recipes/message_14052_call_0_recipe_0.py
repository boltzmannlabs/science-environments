import json, glob, os
DEST = "/home/boltzmann10/.sci/cache/scratch/boltz2_confidence"
dirs = [d for d in sorted(os.listdir(DEST)) if os.path.isdir(f"{DEST}/{d}")]
print("job dirs:", dirs)
d0 = dirs[0]
print(d0, "contents:", os.listdir(f"{DEST}/{d0}"))
files = glob.glob(f"{DEST}/{d0}/**/*confidence*.json", recursive=True)
print("confidence files:", files)
if files:
    cf = json.load(open(files[0]))
    print(json.dumps(cf, indent=1))