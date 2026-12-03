import json
P="/home/boltzmann10/.sci/cache/scratch/gal3bp_run"
out=[]
for C in ("G3I-01","G3I-02","G3I-03"):
    seq=open(f"{P}/payload_{C}.txt").read().strip()
    parts=seq.split(":")
    assert [len(p) for p in parts]==[122,106,567], (C,[len(p) for p in parts])
    out.append({"candidate":C,"seq":seq})
json.dump(out,open(f"{P}/run002_submit_batch.json","w"))
for x in out: print(x["candidate"],"ok",[len(s) for s in x["seq"].split(":")])
print("batch file written")