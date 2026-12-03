import json, os
os.makedirs("/home/boltzmann10/.sci/cache/scratch/boltz2_task002/inputs", exist_ok=True)
rows = json.load(open("/home/boltzmann10/.sci/cache/scratch/rfantibody_candidates.json"))
g0 = sorted([r for r in rows if r["id"].startswith("rf0")], key=lambda x:-float(x["mpnn_score"]))[:5]
g1 = sorted([r for r in rows if r["id"].startswith("rf1")], key=lambda x:-float(x["mpnn_score"]))[:5]
pdl1 = "AFTVTVPKDLYVVEYGSNMTIECKFPVEKQLDLAALIVYWEMEDKNIIQFVHGEEDLKVQHSSYRQRARLLKDQLSLGNAALQITDVKLQDAGVYRCMISYGGADYKRITVKVNA"
for r in g0+g1:
    y = f"""seqs:
  - name: scfv
    seq: {r['scfv']}
  - name: pdl1
    seq: {pdl1}
use_template: true
use_msas: true
"""
    open(f"/home/boltzmann10/.sci/cache/scratch/boltz2_task002/inputs/{r['id']}.yaml","w").write(y)
print("wrote", len(g0+g1), "yaml inputs")
