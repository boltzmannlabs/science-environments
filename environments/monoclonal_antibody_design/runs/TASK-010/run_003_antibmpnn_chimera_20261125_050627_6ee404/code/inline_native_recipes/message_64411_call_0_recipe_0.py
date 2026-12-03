from sci_tools import terminal
import json
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
NR=f"{ROOT}/single_target_4g6j_20261126T072534Z"
H=f"{NR}/research_handoffs"
r=terminal(f"ls -la {H}/",timeout=30)
print(r["output"][:1500])
# Extract key execution params from each handoff
for fn in ["antigen_research.json","scout_generation_tools.json","benchmark_protocol.json","workflow_options.json"]:
    d=json.load(open(f"{H}/{fn}"))
    print("="*25,fn,"keys:",list(d.keys()))
