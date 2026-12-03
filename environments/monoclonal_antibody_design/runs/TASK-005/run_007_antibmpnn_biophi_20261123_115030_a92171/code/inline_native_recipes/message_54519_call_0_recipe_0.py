from sci_tools import read_file
ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
# find all places findings are queried by run_id vs global id
import subprocess
r = subprocess.run(["grep","-n","-E","findings|finding_id|decide\\(",ledger], capture_output=True, text=True)
print(r.stdout[:7000])