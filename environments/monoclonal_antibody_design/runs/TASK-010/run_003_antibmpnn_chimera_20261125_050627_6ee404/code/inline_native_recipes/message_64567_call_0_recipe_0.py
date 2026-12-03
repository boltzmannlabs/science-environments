from sci_tools import terminal
import json
NR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/single_target_4g6j_20261126T072534Z"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {NR}"
# restore ST4_bundle_fix from blocked->validating via a fresh schedule of its own (it is superseded now? check)
r=terminal(f"{LED} status 2>&1 | /home/boltzmann10/anaconda3/bin/python -c \"import json,sys;d=json.load(sys.stdin);print([(s['id'],s['state'],s['superseded_by']) for s in d['stages'] if 'ST4' in s['id']])\"",timeout=30)
print(r["output"])
