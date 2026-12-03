import json, os
rows = json.load(open("rfantibody_candidates.json"))
# top5 per group by mpnn score
g0 = sorted([r for r in rows if r["id"].startswith("rf0")], key=lambda x:-float(x["mpnn_score"]))[:5]
g1 = sorted([r for r in rows if r["id"].startswith("rf1")], key=lambda x:-float(x["mpnn_score"]))[:5]
sel = g0+g1
print("selected:", [r["id"] for r in sel])
os.makedirs("boltz2_task002/inputs", exist_ok=True)
pdl1 = "AFTVTVPKDLYVVEYGSNMTIECKFPVEKQLDLAALIVYWEMEDKNIIQFVHGEEDLKVQHSSYRQRARLLKDQLSLGNAALQITDVKLQDAGVYRCMISYGGADYKRITVKVNA"
for r in sel:
    d = {"seqs":[{"name":"scfv","seq":r["scfv"]},{"name":"pdl1","seq":pdl1}],
         "use_template":True,"use_msas":True}
    json.dump(d, open(f"boltz2_task002/inputs/{r['id']}.json","w"))
print("wrote", len(sel), "inputs")
