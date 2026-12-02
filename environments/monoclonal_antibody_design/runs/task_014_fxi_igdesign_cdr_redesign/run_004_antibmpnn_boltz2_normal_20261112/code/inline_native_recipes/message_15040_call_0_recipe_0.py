import subprocess, tempfile, json
p = "/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_014_fxi_igdesign_cdr_redesign/bench_run/complexes/reference/boltz_outputs/boltz_results_2/predictions/2/2_model_0.pdb"
r = subprocess.run(["prodigy", p, "--selection", "A", "B"], capture_output=True, text=True, timeout=120)
print("STDOUT:", repr(r.stdout[:500]))
print("STDERR:", repr(r.stderr[:300]))
