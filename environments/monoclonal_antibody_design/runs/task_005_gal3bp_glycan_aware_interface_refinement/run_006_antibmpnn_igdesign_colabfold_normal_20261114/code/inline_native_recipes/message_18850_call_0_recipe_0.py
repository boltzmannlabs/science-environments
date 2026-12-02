import json
d=json.load(open("candidate_designs.json"))
top=[x for x in d if x["candidate"] in ("G3BPD-14","G3BPD-04","G3BPD-17")]
seen=set()
sel=[]
for x in top:
    k=(x["vh"],x["vl"])
    if k in seen: continue
    seen.add(k); sel.append(x)
print("selected:", [x["candidate"] for x in sel])
for x in sel:
    print(x["candidate"], "VHmut", [(p,a,b) for p,a,b in x["vh_mutations"]])
    print(x["candidate"], "VLmut", [(p,a,b) for p,a,b in x["vl_mutations"]])
# persist selection + write ANARCI input fastas
ag=[s for s in json.load(open("/home/boltzmann10/.sci/cache/scratch/gal3bp_run/ref.json"))[0]["sequences"] if True]
agseq=ag[2]["proteinChain"]["sequence"]
for x in sel:
    with open(f"/home/boltzmann10/.sci/cache/scratch/gal3bp_run/{x['candidate']}.fasta","w") as f:
        f.write(f">{x['candidate']}_VH\n{x['vh']}\n>{x['candidate']}_VL\n{x['vl']}\n")
json.dump(sel, open("selected_candidates.json","w"), indent=2)
open("/home/boltzmann10/.sci/cache/scratch/gal3bp_run/selected_names.txt","w").write(",".join(x["candidate"] for x in sel))
print("ag len", len(agseq))
