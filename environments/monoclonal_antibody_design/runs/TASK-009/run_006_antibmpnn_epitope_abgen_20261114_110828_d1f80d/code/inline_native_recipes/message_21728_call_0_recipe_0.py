import json
# preprocessing.json from task_002 agcdr run: what chains were detected
p = "/home/boltzmann10/science-environments/environments/antibody_design/results/task_002_pdl1_epitope_targeted_scfv_design/run_004_agcdr_antibmpnn/raw/recovered_native/agcdr_raw/extracted/reports/preprocessing.json"
print("task_002 agcdr preprocessing:", open(p).read())

# chain layout of the task_002 antibody input
def chains(path):
    ch = {}
    for ln in open(path):
        if ln.startswith("ATOM"):
            c = ln[21]
            ch.setdefault(c, 0)
            ch[c] += 1
    return ch
ab = "/home/boltzmann10/science-environments/environments/antibody_design/src/task_002_pdl1_epitope_targeted_scfv_design/run_004_agcdr_antibmpnn/inputs/antibody_framework_placed.pdb"
ag = "/home/boltzmann10/science-environments/environments/antibody_design/src/task_002_pdl1_epitope_targeted_scfv_design/run_004_agcdr_antibmpnn/inputs/antigen_pdl1_Vdomain.pdb"
print("task_002 antibody_pdb chains (CA counts):", chains(ab))
print("task_002 antigen_pdb chains:", chains(ag))
