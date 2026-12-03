from sci_tools import read_file
ledger="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
import subprocess
r=subprocess.run(["/home/boltzmann10/anaconda3/bin/python","-c",f"""
import sys;sys.path.insert(0,'/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime')
import inspect,ledger
print(inspect.getsource(ledger.Ledger.validate))
print('----INVALIDATE----')
print(inspect.getsource(ledger.Ledger.invalidate))
print('----REPLACE----')
print(inspect.getsource(ledger.Ledger.replace)[:2500])
"""],capture_output=True,text=True)
print(r.stdout[:7000],r.stderr[:300])