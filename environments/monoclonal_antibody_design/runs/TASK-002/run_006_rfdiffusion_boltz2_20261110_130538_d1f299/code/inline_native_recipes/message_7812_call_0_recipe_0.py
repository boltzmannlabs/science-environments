import json
rows = json.load(open("/home/boltzmann10/.sci/cache/scratch/rfantibody_candidates.json"))
g0 = sorted([r for r in rows if r["id"].startswith("rf0")], key=lambda x:-float(x["mpnn_score"]))[:5]
g1 = sorted([r for r in rows if r["id"].startswith("rf1")], key=lambda x:-float(x["mpnn_score"]))[:5]
pdl1 = "AFTVTVPKDLYVVEYGSNMTIECKFPVEKQLDLAALIVYWEMEDKNIIQFVHGEEDLKVQHSSYRQRARLLKDQLSLGNAALQITDVKLQDAGVYRCMISYGGADYKRITVKVNA"
for r in g0+g1:
    y = f"""version: 1
sequences:
  - protein:
      id: scfv
      sequence: {r['scfv']}
  - protein:
      id: pdl1
      sequence: {pdl1}
use_template: true
use_msas: true
"""
    open(f"/home/boltzmann10/.sci/cache/scratch/boltz2_task002/inputs/{r['id']}.yaml","w").write(y)
print("fixed", len(g0+g1))
