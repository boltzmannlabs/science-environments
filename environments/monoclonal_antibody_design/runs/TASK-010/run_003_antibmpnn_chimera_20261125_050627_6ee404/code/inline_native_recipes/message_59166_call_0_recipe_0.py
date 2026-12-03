from sci_tools import terminal
r = terminal("""
ls -la /home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/monitor/ 2>/dev/null
echo '=== controller cli tail ==='
tail -60 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/native_campaign/controller.py
""", timeout=30)
print(r["output"][:5000])
