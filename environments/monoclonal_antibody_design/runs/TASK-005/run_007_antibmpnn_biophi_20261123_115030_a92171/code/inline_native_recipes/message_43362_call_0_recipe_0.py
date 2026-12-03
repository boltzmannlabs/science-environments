src = open("/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py").read()
i = src.find("negative endpoint needs scientifically checked reason")
print(src[max(0,i-900):i+100])