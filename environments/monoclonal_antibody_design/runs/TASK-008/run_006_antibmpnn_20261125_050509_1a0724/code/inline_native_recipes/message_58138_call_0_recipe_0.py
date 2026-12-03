from sci_tools import terminal
import json

R1 = "/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/results/task_008_egfr_scfv_design/run_001_antibmpnn_matched"
R2 = "/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/results/task_008_egfr_scfv_design/run_002_esmfold_proteinmpnn_evaluation"
BENCH = "/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/benchmark/monoclonal_antibody_design/task_008_egfr_scfv_design"

for base, name in [(R1, "run1"), (R2, "run2")]:
    out = terminal(f"find {base} -maxdepth 3 -type f | sort")
    print(f"=== {name} ===")
    print(out["output"][:6000])
    out2 = terminal(f"find {base}/raw -maxdepth 2 | sort | head -60")
    print(out2["output"][:4000])
print("=== BENCH ===")
out3 = terminal(f"find {BENCH} -maxdepth 3 -type f | sort")
print(out3["output"])
