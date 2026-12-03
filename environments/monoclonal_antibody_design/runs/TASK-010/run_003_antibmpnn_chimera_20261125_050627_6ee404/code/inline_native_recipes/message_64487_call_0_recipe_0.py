from sci_tools import terminal
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
r=terminal(f"sed -n '55,115p' {ROOT}/code/W2_S3_convert_evaluate.py", timeout=30)
print(r["output"][:5000])
