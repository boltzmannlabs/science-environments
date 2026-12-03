p='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
s=open(p).read()
for k in ['def completion_check','def checkcomplete']:
 i=s.find(k)
 print(k, i)
 if i>=0: print(s[i:i+4000])
