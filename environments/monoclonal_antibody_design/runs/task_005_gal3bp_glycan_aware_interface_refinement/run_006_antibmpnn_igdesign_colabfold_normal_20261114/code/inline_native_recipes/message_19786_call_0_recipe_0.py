import json
out=[]
for C in ("G3I-01","G3I-02","G3I-03"):
    seq=open(f"{P}/payload_{C}.txt").read().strip()
    out.append({"candidate":C,"seq":seq})
print(json.dumps(out))
