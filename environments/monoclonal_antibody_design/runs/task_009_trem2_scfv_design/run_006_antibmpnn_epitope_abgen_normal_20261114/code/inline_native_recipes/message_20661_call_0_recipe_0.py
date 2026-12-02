import glob, os, json
base = "/home/boltzmann10/science-environments/environments/antibody_design/results/task_009_trem2_scfv_design/run_001_antibmpnn_matched/raw/cand10_metrics"
for f in sorted(glob.glob(base + "/**/*", recursive=True)):
    if os.path.isfile(f):
        print(f.replace(base, ""), os.path.getsize(f))
