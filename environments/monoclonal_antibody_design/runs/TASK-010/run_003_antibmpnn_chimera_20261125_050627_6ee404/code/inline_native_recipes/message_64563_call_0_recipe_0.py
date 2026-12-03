from sci_tools import terminal
import json, hashlib
NR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/single_target_4g6j_20261126T072534Z"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {NR}"
def sha(p):return hashlib.sha256(open(p,'rb').read()).hexdigest()
p=f"{NR}/plan_st4_canonical.json";d=json.load(open(p))
d["inputs"][0]["sha256"]=sha(f"{NR}/work/canonical_stage/report.md")
json.dump(d,open(p,'w'),indent=2)
r=terminal(f"{LED} replace-stage --stage ST4_bundle_fix --file {p} --reason 'Canonical deliverable paths as active evidence; prior versioned outputs archived; no science repeated.' --archive-overwritten-output 2>&1",timeout=30);print("replace:",r["output"][:600])
r=terminal(f"{LED} schedule --max-local 2 --cpu 4 --ram-mb 4096 --gpu-lock /home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock 2>&1",timeout=30);print("sched:",r["output"][:600])
