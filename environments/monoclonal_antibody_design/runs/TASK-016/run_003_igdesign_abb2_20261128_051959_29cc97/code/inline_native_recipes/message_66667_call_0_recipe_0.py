p='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
s=open(p).read()
for key in ['def artifact(', 'def output_path', 'def check_complete']:
    i=s.find(key)
    print('\n==========',key,'==========')
    print(s[i:i+1800])
