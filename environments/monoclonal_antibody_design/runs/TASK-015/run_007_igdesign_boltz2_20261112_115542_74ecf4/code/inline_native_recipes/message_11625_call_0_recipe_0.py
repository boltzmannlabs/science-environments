import json
path = "/home/boltzmann10/.sci/installs/2f6cfbb8b5ec21d0/environments/b4d669922af44136b311cf4fe0e34aa7/workspace/plugins/boltzmann/skills/boltzmann-tools/references/tool-contracts.v1.json"
d = json.load(open(path))
# Explore structure
def summarize(x, depth=0, maxdepth=3):
    if depth > maxdepth: return
    if isinstance(x, dict):
        for k in list(x.keys())[:30]:
            print("  "*depth + str(k))
            summarize(x[k], depth+1, maxdepth)
    elif isinstance(x, list):
        print("  "*depth + f"[list len={len(x)}]")
        if x and depth < maxdepth:
            summarize(x[0], depth+1, maxdepth)
summarize(d)
