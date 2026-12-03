from sci_tools import terminal
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
r = terminal(f"grep -n -A8 'boltz2_independent' {ROOT}/chimera_cdr_results/metrics.json | head -20", timeout=20)
print(r["output"])
