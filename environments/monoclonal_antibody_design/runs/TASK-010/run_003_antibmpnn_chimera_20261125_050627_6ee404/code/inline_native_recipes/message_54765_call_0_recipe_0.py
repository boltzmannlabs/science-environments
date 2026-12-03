from sci_tools import terminal
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
r = terminal(f"""
echo '=== W1_S4 package script exists? ==='; ls -la {ROOT}/code/W1_S4_package.py {ROOT}/code/W2_S4_package.py 2>&1
echo '=== GPU lock currently held? ==='; fuser -v /home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock 2>&1 | head -3
echo '=== free RAM ==='; free -m | head -2
""", timeout=30)
print(r["output"][:2000])
