src = open("/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py").read()
i = src.find("def reconcile(self")
print(i)
j = src.find("reconcile")
import re
for m in re.finditer(r"reconcile", src):
    pass
# find the function def with 'reconcile' in name
for m in re.finditer(r"def (\w*reconcile\w*)\(", src):
    print(m.group(1), m.start())
k = src.find("def reconcile_states") 
print(src[k:k+2500] if k>0 else "no reconcile_states")