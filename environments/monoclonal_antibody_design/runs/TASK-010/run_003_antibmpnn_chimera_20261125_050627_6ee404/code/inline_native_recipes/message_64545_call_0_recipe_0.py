from sci_tools import terminal
NR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/single_target_4g6j_20261126T072534Z"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {NR}"
# First run ST4 directly (outside ledger) to fix bundle files, then validate the failed stage via a new spec path approach.
# Simplest: run corrected script directly, then add a NEW canonical packaging stage with versioned out paths is not allowed (required deliverables canonical).
# Try replace-stage with archive flag (failed stage has no validated evidence -> archive list empty, collision with own outputs allowed if resolved stage == stage_id)
r=terminal(f"{LED} replace-stage --stage ST4_bundle --file {NR}/plan_st4_v2.json --reason 'Interface fix; reuse own canonical outputs.' --archive-overwritten-output 2>&1",timeout=30)
print(r["output"][:600])
