src = open("/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py").read()
i = src.find("required deliverable absent")
print(src[max(0,i-1800):i+100])