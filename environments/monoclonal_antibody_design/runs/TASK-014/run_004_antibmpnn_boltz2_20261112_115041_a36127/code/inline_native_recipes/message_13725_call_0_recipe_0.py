import json
d = json.load(open("/home/boltzmann10/.sci/workspace/outputs/boltz2_jobs.json"))
print(type(d))
print(json.dumps(d, indent=1)[:3000])