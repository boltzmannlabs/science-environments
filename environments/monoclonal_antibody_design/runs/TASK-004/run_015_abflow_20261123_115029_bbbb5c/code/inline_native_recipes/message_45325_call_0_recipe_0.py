src=open('/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py').read()
i=src.find('only failed/blocked stage may be replaced')
print(src[max(0,i-2200):i+300])
