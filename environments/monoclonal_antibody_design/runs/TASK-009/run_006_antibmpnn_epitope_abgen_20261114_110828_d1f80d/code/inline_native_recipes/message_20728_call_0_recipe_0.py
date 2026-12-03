import os, glob
base = "/home/boltzmann10/science-environments/environments/antibody_design"
# completed task results dirs
for d in sorted(glob.glob(base + "/results/*/*")):
    print(d.replace(base, ""))
