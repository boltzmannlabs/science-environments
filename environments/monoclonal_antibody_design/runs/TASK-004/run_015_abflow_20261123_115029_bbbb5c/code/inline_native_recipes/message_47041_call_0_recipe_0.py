src=open('/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py').read()
i=src.find('replacement cannot silently change scientific dependencies')
print(src[max(0,i-1400):i+100])
