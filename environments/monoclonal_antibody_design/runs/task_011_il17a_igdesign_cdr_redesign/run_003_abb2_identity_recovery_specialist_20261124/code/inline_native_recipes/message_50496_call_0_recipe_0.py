# The scheduler admits stages in 'ready' order (deps complete). The analysis stages depend on
# the _gen stages -> they're not ready yet. Check readiness:
import subprocess, json
r=subprocess.run(['python3','/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py','--root','.','ready'],capture_output=True,text=True,cwd='.')
d=json.loads(r.stdout)
print("ready stages:", [s['id'] for s in d])
