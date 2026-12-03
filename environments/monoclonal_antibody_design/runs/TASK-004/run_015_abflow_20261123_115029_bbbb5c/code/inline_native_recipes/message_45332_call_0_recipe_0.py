src=open('/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py').read()
i=src.find('def invalidate')
seg=src[i:i+4000]
j=seg.find('def replace')
print(seg[1800:3600])
