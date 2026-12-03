src = open("/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py").read()
i = src.find("def resolved_stage")
print(src[i:i+700])