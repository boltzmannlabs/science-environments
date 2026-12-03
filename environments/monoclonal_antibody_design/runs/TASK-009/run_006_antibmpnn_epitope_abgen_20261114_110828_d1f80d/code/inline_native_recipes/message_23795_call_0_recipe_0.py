# Find the exact canonical submitted payload (raw tool call args) in session records if stored; else reconstruct from receipts
import json, subprocess
# check observable_events / any saved request body
base = "/home/boltzmann10/science-environments/environments/antibody_design/src/task_009_trem2_scfv_design/run_002_epitope_abgen"
for f in ("inputs/execution_records/observable_events.jsonl",):
    txt = open(f"{base}/{f}").read()
    print(f, "has payload?", "antigen_pdb_path" in txt)
# search scratch for saved submission body
r = subprocess.run(["grep", "-rl", "task009_trem2_epitope_abgen_run1_exact_epitope", "/home/boltzmann10/.sci/cache/scratch/"], capture_output=True, text=True)
print("scratch hits:", r.stdout.strip() or "none")
