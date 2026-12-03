import json
P="/home/boltzmann10/.sci/cache/scratch/gal3bp_run"
batch=json.load(open(f"{P}/run002_submit_batch.json"))
# print each payload sequence separately, verbatim, for the submit calls
for x in batch:
    print(f"### {x['candidate']}")
    print(x["seq"])