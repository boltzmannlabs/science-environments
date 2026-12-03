from sci_tools import terminal
import json, hashlib
NR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/single_target_4g6j_20261126T072534Z"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {NR}"
# Run corrected ST4 directly (interface repair, no science repeated - reads the same frozen eval outputs)
r=terminal(f"TASK_ROOT={NR} /home/boltzmann10/anaconda3/bin/python {NR}/code/ST4_bundle.py 2>&1",timeout=60)
print(r["output"][:1500])
