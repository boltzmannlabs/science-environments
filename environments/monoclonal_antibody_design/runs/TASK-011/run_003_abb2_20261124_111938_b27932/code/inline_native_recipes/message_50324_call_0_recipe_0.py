import subprocess, json, os
TASK='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign'
L=['python3','/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py','--root','.']
# First: what does the runtime say about re-importing a plan over existing stages?
# Check import-plan behavior on existing db
r=subprocess.run(L+['import-plan','--file','.execution/plan.json'],capture_output=True,text=True,cwd=TASK)
print("reimport same plan:", r.stdout.strip())
# Now try the direct approach: amend the DB kinds to manual is NOT allowed (journals).
# Instead test: can we schedule the remaining cheap stages through the scheduler with gpu_mb added?
plan=json.load(open(os.path.join(TASK,'.execution/plan.json')))
print("kinds:", {s['id']:s['kind'] for s in plan['stages']})