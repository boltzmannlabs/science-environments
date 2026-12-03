from sci_tools import terminal
RR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/benchmark_recovery_20261126T050919Z"
r=terminal(f"""
echo '=== recovery root tree ==='; find {RR} -maxdepth 3 | sort
echo '=== state dir logic ==='; grep -n 'self.state\|def __init__' /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py | head -20
""", timeout=30)
print(r["output"][:3000])
