from sci_tools import terminal
import subprocess
NR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/single_target_4g6j_20261126T072534Z"
LED="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
r=subprocess.run(["python3",LED,"--root",NR,"decide","--finding-id","pv_review.verdict","--decision","conflict_resolved","--reason","test","--stages","ST4_bundle_fix"],capture_output=True,text=True)
print(r.stdout,r.stderr)
