import subprocess
from pathlib import Path

# Find monitor code that emits the gap reasons, and ledger scripts
cmds = [
 "grep -rl 'ledger_return_not_verified_in_native_parent' /home/boltzmann10/MONOCLONAL_SUBAGENT 2>/dev/null | head -20",
 "grep -rl 'no_native_result_review_after_current_stage_validation' /home/boltzmann10/MONOCLONAL_SUBAGENT 2>/dev/null | head -20",
 "grep -rl 'fully_returned_review_ids' /home/boltzmann10/MONOCLONAL_SUBAGENT 2>/dev/null | head -20",
]
for c in cmds:
    r = subprocess.run(c, shell=True, capture_output=True, text=True)
    print("CMD:", c)
    print(r.stdout or "(none)")
    print("-"*60)

# ledger help
r = subprocess.run(["/home/boltzmann10/anaconda3/bin/python", "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py", "--help"], capture_output=True, text=True)
print("LEDGER HELP:\n", r.stdout[:4000])
print("ERR:", r.stderr[:1000])