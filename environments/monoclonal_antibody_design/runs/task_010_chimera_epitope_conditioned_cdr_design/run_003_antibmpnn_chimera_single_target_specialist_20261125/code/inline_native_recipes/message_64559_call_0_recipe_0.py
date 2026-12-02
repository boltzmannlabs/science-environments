from sci_tools import terminal
import json, hashlib
NR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/single_target_4g6j_20261126T072534Z"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {NR}"
def sha(p):return hashlib.sha256(open(p,'rb').read()).hexdigest()
# Add a NEW canonical stage to the ledger directly via import? plan is frozen. Use replace-stage on ST4_bundle_fix with canonical outputs now that it's completed -> requires invalidate first.
r=terminal(f"{LED} invalidate --stage ST4_bundle_fix --reason 'Canonical deliverables must be the active evidence paths; versioned copies preserved in work/canonical_stage; add final canonical packaging stage.' 2>&1",timeout=30)
print("invalidate:",r["output"][:500])
r=terminal(f"{LED} status 2>&1 | /home/boltzmann10/anaconda3/bin/python -c \"import json,sys;d=json.load(sys.stdin);print([(s['id'],s['state']) for s in d['stages']])\"",timeout=30)
print(r["output"][:800])
