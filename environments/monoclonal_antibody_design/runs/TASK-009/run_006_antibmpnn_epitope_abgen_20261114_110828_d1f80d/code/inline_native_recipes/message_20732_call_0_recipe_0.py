import os, glob
d = "/home/boltzmann10/science-environments/environments/antibody_design/results/task_004_lcat_reference_fab_cdrh3_reconstruction/lcat_results"
for f in sorted(glob.glob(d + "/**/*", recursive=True)):
    if os.path.isfile(f):
        print(f.replace(d, ""), os.path.getsize(f))
print()
rj = glob.glob("/home/boltzmann10/science-environments/environments/antibody_design/results/task_004*/**/run.json", recursive=True)
print("run.json found:", rj)
