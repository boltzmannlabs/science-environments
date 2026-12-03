import os, glob
S = "/home/boltzmann10/science-environments/environments/antibody_design/results/task_009_trem2_scfv_design/run_001_antibmpnn_matched/structures"
for f in sorted(glob.glob(S + "/boltz_pdb/*")):
    print(os.path.basename(f), os.path.getsize(f))
