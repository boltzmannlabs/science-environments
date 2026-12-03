# task_002 run_004 agcdr->antibmpnn SUCCEEDED with agcdr_sample1_design_input.pdb. Check its chain inventory.
# reconstruct from the task_002 inputs dir
import os
base = "/home/boltzmann10/science-environments/environments/antibody_design/src/task_002_pdl1_epitope_targeted_scfv_design/run_004_agcdr_antibmpnn/inputs"
for f in sorted(os.listdir(base)):
    if f.endswith(".pdb"):
        chains = {}
        for ln in open(os.path.join(base, f)):
            if ln.startswith("ATOM"):
                chains[ln[21]] = chains.get(ln[21], 0) + 1
        print(f, chains)
