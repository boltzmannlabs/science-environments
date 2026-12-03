import json, numpy as np
base = "/home/boltzmann10/.sci/cache/scratch/boltz2_task002/pred_rf0_d7/boltz_results_rf0_d7/predictions/rf0_d7"
d = json.load(open(f"{base}/confidence_rf0_d7_model_0.json"))
print(json.dumps(d, indent=1)[:1200])
