import os, json, glob
RUN = "/home/boltzmann10/science-environments/environments/antibody_design/src/task_009_trem2_scfv_design/run_001_antibmpnn_matched"
h = RUN + "/inputs/execution_records/history"
print(os.listdir(h) if os.path.isdir(h) else "not a dir")
for f in glob.glob(h + "/*"):
    txt = open(f, errors="replace").read()
    if any(t in txt for t in ("Boltz2", "Protein_Sequences", "6af92bea")):
        print("===", f, len(txt))
        # find payload-ish segments
        import re
        i = txt.find("Protein_Sequences")
        if i >= 0:
            print(txt[max(0,i-800):i+900])
        else:
            print(txt[:1500])
