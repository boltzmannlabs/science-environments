p='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
s=open(p).read()
i=s.find('def cmd_import_plan')
if i<0: i=s.find('import_plan')
print(s[i:i+4500])
