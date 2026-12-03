import json
p = "/home/boltzmann10/science-environments/environments/antibody_design/results/task_002_pdl1_epitope_targeted_scfv_design/run_004_agcdr_antibmpnn/raw/recovered_native/agcdr_raw"
import os
print(os.listdir(p) if os.path.isdir(p) else "not dir")
for f in (os.listdir(p) if os.path.isdir(p) else [])[:10]:
    fp = os.path.join(p, f)
    print(f, os.path.getsize(fp))
