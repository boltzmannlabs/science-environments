import json
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design'
plan = json.load(open(R+'/.execution/plan_v1.json'))
# The ledger requires each declared output path to appear in evidence artifacts with sha256.
# Directories can't be hashed; change plan outputs to manifest files + repo marker instead of dirs.
# But plan is frozen! import_plan raised 'plan is frozen' only when different content; the plan hasn't been executed for those stages yet.
# Ledger stores plan in db; we cannot modify. Check whether we can replace-stage for unexecuted planned stages... replace-stage requires failed/blocked.
# Simplest sanctioned route: P0 stage outputs list dir paths. We must supply evidence for the dir path itself... artifact() likely rejects dirs.
# Alternative: block P0 and create replacement? replace-stage requires 'only failed/blocked stage may be replaced'.
# We can block P0 with precise reason then replace it with corrected outputs spec.
print('replace-stage help:')
import subprocess
print(subprocess.run(['python3','/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py','--root',R,'replace-stage','--help'],capture_output=True,text=True).stdout)