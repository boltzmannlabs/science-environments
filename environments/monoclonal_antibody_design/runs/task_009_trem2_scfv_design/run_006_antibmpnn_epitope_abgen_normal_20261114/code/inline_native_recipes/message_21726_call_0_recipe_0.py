import json
base = "/home/boltzmann10/science-environments/environments/antibody_design/results/task_002_pdl1_epitope_targeted_scfv_design/run_004_agcdr_antibmpnn/raw/recovered_native/agcdr_raw/extracted"
print("== README.txt ==")
print(open(base + "/README.txt").read())
print("== reports/run_information.json ==")
print(open(base + "/reports/run_information.json").read()[:800])
print("== reports/metrics.json ==")
print(open(base + "/reports/metrics.json").read())
