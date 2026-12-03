from sci_tools import terminal
RR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/benchmark_recovery_20261126T050919Z"
r=terminal(f"""
echo '=== report.md ==='; cat {RR}/chimera_cdr_results/report.md
echo '=== blockers in metrics ==='; grep -o 'MEAN/RAAD repos[^\\\"]*' {RR}/chimera_cdr_results/metrics.json | head -2
""", timeout=30)
print(r["output"][:5000])
