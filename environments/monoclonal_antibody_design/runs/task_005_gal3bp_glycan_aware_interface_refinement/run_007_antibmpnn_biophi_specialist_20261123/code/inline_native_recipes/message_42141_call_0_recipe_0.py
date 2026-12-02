src = open("/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py").read()
for kw in ["def replace_stage", "def invalidate"]:
    i = src.find(kw); print("=====", kw); print(src[i:i+1800])