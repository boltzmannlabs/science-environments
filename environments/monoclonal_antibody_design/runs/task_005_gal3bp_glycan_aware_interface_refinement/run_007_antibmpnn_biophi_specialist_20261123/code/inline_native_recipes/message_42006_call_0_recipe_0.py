import sys, json, traceback
sys.path.insert(0, "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime")
import ledger
L = ledger.Ledger("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
plan = json.load(open("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent/execution/plan.json"))
try:
    L.import_plan(plan)
except Exception:
    traceback.print_exc()