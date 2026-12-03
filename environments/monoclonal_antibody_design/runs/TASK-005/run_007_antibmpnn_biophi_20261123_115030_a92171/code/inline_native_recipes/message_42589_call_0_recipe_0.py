src = open("/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py").read()
i = src.find("def reconcile")
print(src[i:i+3000])