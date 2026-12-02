from sci_tools import terminal
RR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/benchmark_recovery_20261126T050919Z"
r=terminal(f"""
echo '=== A3 failure log ==='; tail -25 {RR}/.execution/attempts/0c7ea684532d45139294232aad7629d3/output.log
echo '=== A2 outputs ==='; ls -la {RR}/chimera_cdr_results/ 2>&1
""", timeout=30)
print(r["output"][:3000])
