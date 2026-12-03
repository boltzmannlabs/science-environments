from sci_tools import terminal
import json
D="/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_13_18_20261128T051639Z/repair_20261128T134526Z/task13"
RUN="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
for f in ["controller.before.json","routing.before.json","ledger.before.json","dispatch.json"]:
    d=json.load(open(f"{D}/{f}"))
    print("="*20,f,"="*20)
    print(json.dumps(d,indent=1)[:3500])
print("="*20,"LEDGER check-complete + reconcile","="*20)
LED="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
print(terminal(f"python3 {LED} --root {RUN} check-complete")["output"])
print(terminal(f"python3 {LED} --root {RUN} reconcile")["output"][:600])
