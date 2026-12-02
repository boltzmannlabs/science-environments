import json, glob
from pathlib import Path
D = json.load(open("/home/boltzmann10/.sci/cache/scratch/codex_chat_monitor_20261116/task9_local_epitope_mask_binding_diagnostic.json"))
print("=== ROOT DIAGNOSTIC ==="); print(json.dumps(D, indent=1)[:3000])
print("\n=== run_001 frozen full_config candidates ===")
for p in glob.glob("/home/boltzmann10/science-environments/environments/antibody_design/results/task_009_trem2_scfv_design/run_001_antibmpnn_matched/**/full_config.json", recursive=True) + glob.glob("/home/boltzmann10/science-environments/environments/antibody_design/configs/task_009_trem2_scfv_design/*.json"):
    print(p)
