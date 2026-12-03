src=open('/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py').read()
i=src.find('def validate')
seg=src[i:i+700]
print(seg)
