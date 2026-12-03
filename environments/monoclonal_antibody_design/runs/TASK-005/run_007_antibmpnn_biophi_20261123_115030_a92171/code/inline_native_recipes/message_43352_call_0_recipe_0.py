src = open("/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py").read()
i = src.find("def check_endpoints") if "def check_endpoints" in src else src.find("missing/unavailable")
print(src[max(0,i-1500):i+500])