from sci_tools import terminal
NR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/single_target_4g6j_20261126T072534Z"
r=terminal(f"""
sleep 6
echo '=== ST4 log ==='; cat {NR}/.execution/attempts/66d2c4edadb34ef5b99b43162b101bef/output.log
echo '=== bundle ==='; ls -la {NR}/chimera_cdr_results/ 2>&1
""", timeout=30)
print(r["output"][:2500])
