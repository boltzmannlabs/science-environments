from sci_tools import search_files, read_file
p="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/test_runtime.py"
r=search_files(pattern="test_19_operational_shared_technical_run",path=p)
print(r)
# find line number
import subprocess
g=subprocess.run(["grep","-n","test_19_operational",p],capture_output=True,text=True); print(g.stdout)
