from sci_tools import terminal
RR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/benchmark_recovery_20261126T050919Z"
r=terminal(f"""
echo '=== A3r fail log ==='; tail -30 {RR}/.execution/attempts/94fb803de7584d9e950e39254fc8d561/output.log
echo '=== work dir ==='; ls -la {RR}/work/
""", timeout=30)
print(r["output"][:3500])
