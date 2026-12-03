src = open('/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py').read()
# show ready() and schedule-related and replace-stage and inspect
i = src.find('def ready'); print(src[i:i+1800])
print('=====')
i = src.find('def replace_stage'); print(src[i:i+2500])