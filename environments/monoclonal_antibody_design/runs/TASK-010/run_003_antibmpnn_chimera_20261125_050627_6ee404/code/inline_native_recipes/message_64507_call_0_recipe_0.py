from sci_tools import terminal
NR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/single_target_4g6j_20261126T072534Z"
r=terminal(f"""
echo '=== ST2 fail ==='; tail -20 {NR}/.execution/attempts/530bd58125184f779a649100e0a538fc/output.log
echo '=== ST5 result ==='; tail -5 {NR}/.execution/attempts/8863d5e2c7ba4d9c93bb680f85a97422/output.log
""", timeout=30)
print(r["output"][:3000])
