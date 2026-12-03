import json, os
base = "/home/boltzmann10/science-environments/environments/antibody_design/results/task_002_pdl1_epitope_targeted_scfv_design/run_004_agcdr_antibmpnn/raw/recovered_native/agcdr_raw"
print(open(base + "/result.json").read()[:1200])
ex = base + "/extracted"
for root, dirs, files in os.walk(ex):
    for f in files[:40]:
        print(os.path.relpath(os.path.join(root, f), ex), os.path.getsize(os.path.join(root, f)))
