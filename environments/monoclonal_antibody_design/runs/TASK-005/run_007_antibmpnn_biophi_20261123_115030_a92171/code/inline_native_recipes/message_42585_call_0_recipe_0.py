src = open("/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py").read()
import re
for m in re.finditer(r"job already belongs|def record_job", src):
    print(src[m.start()-200:m.start()+900]); print("-----")