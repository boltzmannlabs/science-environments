import subprocess
from pathlib import Path

# 1) ledger.py source: locate import-return, reconcile, and any return amendment logic
ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
r = subprocess.run(["grep","-n","-E","def .*return|def .*review|def .*reconcile|import_return|record_review|native_run_id|def cmd_|add_parser",ledger], capture_output=True, text=True)
print("=== ledger.py symbols ===")
print(r.stdout[:6000])

# 2) task2 reconciliation doc (analogous defect class)
p2 = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task2_subagent/research/antigen_researcher/RETURN_KEY_RECONCILIATION.md")
if p2.exists():
    print("\n=== task2 RETURN_KEY_RECONCILIATION.md ===")
    print(p2.read_text()[:6000])