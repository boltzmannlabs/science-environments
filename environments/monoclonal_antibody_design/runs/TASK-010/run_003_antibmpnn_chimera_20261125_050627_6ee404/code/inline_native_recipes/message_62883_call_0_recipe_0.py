from sci_tools import terminal
RR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/benchmark_recovery_20261126T050919Z"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {RR}"
r=terminal(f"{LED} check-complete 2>&1",timeout=30)
print(r["output"][:1200])
