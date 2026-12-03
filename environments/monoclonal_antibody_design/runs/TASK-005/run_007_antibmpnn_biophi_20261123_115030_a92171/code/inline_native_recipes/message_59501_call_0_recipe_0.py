from sci_tools import read_file
import subprocess, json
p="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/test_runtime.py"
print(read_file(p, offset=1, limit=240)["content"][:18000])
print("=== pytest availability ===")
r=subprocess.run(["/home/boltzmann10/anaconda3/bin/python","-m","pytest","--version"],capture_output=True,text=True)
print(r.stdout, r.stderr)