from sci_tools import read_file
ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
import subprocess
r = subprocess.run(["grep","-n","-E","def transaction|contextmanager|def artifact|def put|def event|def get\\(",ledger], capture_output=True, text=True)
print(r.stdout)
# show transaction body
d = read_file(ledger, offset=60, limit=40)
print(d["content"])