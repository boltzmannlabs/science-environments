src = open("/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py").read()
import re
m = re.search(r"def block\(", src)
print(src[m.start():m.start()+1200])