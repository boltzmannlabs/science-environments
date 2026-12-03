src=open('/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py').read()
i=src.find('def record_review'); print(src[i:i+1200]); print('...')
i2=src.find("def status"); print(src[i2:i2+900])
