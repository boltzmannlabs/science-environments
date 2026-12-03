
import json, glob
paths = glob.glob('/home/boltzmann10/.sci/installs/*/environments/*/workspace/plugins/boltzmann/skills/boltzmann-tools/references/tool-contracts.v1.json')
# pick the newest
import os
paths.sort(key=lambda p: os.path.getmtime(p))
R = paths[-1]
print("using", R)
cat = json.load(open(R))
tools = cat['tools']
print("total tools:", len(tools))
# find antibody / structure related
for name in sorted(tools):
    nl = name.lower()
    if any(k in nl for k in ['antib', 'boltz-structure', 'fold']):
        d = tools[name].get('description','')[:150]
        print(f"{name:55s} {d}")
