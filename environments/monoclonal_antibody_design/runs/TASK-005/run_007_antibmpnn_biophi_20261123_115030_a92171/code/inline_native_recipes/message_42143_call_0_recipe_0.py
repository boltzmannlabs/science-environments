src = open("/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py").read()
i = src.find("'replace-stage'")
j = src.rfind("def ", 0, i)
# find the handler function for replace-stage
k = src.find("def cmd_replace") 
print("cmd_replace found at", k)
import re
m = re.search(r"def \w+\(self, stage_id, replacement", src)
print(m)
if m: print(src[m.start():m.start()+2500])