import json
P="/home/boltzmann10/.sci/cache/scratch/gal3bp_run"
batch=json.load(open(f"{P}/run002_submit_batch.json"))
g3i03=[x for x in batch if x["candidate"]=="G3I-03"][0]["seq"]
print(g3i03)