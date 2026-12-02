from sci_tools import terminal
LEDGER='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
out=terminal(f'/home/boltzmann10/anaconda3/bin/python {LEDGER} --help')
print(out['output'][:5000])
