src=open('/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py').read()
i=src.find('frozen specialist return')
print(src[max(0,i-3000):i+500])
