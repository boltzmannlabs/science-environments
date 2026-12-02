# verify each submitted VH/VL digest against panel.json (audit of what went out)
import json, hashlib
panel = json.load(open('/home/boltzmann10/.sci/cache/scratch/boltz2_panel/panel.json'))
jobs = json.load(open('/home/boltzmann10/.sci/cache/scratch/boltz2_panel/job_map.json'))
print(f"{'candidate':38s} sha256(VH+VL)[:16]")
print(f"{'reference':38s} {hashlib.sha256((panel['reference_VH']+panel['reference_VL']).encode()).hexdigest()[:16]}")
for cid in list(jobs['jobs'])[1:]:
    print(f"{cid:38s} {hashlib.sha256((panel[cid]+panel['reference_VL']).encode()).hexdigest()[:16]}")
