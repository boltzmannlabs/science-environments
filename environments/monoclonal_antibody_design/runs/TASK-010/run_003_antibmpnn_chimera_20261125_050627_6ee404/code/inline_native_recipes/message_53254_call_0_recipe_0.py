from sci_tools import read_file, terminal
import json

# Check what's in boltz2_predictions: .done markers vs total
r = terminal("cd /home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/runs_w2 && ls antibmpnn_design | wc -l && ls boltz2_predictions/*.done 2>/dev/null | wc -l && ls boltz2_predictions/*.boltz 2>/dev/null | wc -l && ls boltz2_predictions | wc -l && tail -40 boltz2_predictions/driver.log", timeout=60)
print(r["output"][:4000])
print("EXIT", r["exit_code"])
