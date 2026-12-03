import json
panel = json.load(open('/home/boltzmann10/.sci/cache/scratch/boltz2_panel/panel.json'))
for k in sorted(panel):
    if k != "reference_VL":
        print(f">{k}")
        print(panel[k])
print(">reference_VL")
print(panel["reference_VL"])
