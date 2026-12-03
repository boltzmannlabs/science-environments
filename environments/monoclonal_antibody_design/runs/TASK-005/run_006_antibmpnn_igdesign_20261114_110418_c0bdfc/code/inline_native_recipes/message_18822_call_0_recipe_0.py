# check whether protenix pred accepted msa_ref output: it wants MSA paths inside the task JSON
import json, os
d=json.load(open("msa_ref/ref.json"))
t=d[0]
seqs=t["sequences"]
for i,s in enumerate(seqs):
    pc=s["proteinChain"]
    print(i, pc["sequence"][:12], "keys:", [k for k in pc.keys()])
    if "pairedMsaPath" in pc: print("  paired:", pc["pairedMsaPath"])
    if "unpairedMsaPath" in pc: print("  unpaired:", pc["unpairedMsaPath"])
# protenix msa wrote msa_ref/ref/msa/{0,1,2}.a3m ; check row counts
for i in range(3):
    p=f"msa_ref/ref/msa/{i}.a3m"
    n=sum(1 for j,l in enumerate(open(p)) if j>0 and l.startswith(">"))
    print(p, "rows", n)
