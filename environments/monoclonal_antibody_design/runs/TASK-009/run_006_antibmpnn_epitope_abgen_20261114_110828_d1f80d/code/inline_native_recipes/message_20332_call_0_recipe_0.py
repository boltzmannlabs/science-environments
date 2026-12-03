import os, json, glob
RUN = "/home/boltzmann10/science-environments/environments/antibody_design/src/task_009_trem2_scfv_design/run_001_antibmpnn_matched"
for f in sorted(glob.glob(RUN + "/inputs/execution_records/*")):
    print(os.path.basename(f), os.path.getsize(f))
print()
# look for boltz2 control submission record
for f in glob.glob(RUN + "/inputs/execution_records/*"):
    txt = open(f, errors="replace").read()
    if "Boltz2" in txt or "boltz" in txt.lower():
        print("=== ", os.path.basename(f), "===")
        print(txt[:2500])
        print("---")
