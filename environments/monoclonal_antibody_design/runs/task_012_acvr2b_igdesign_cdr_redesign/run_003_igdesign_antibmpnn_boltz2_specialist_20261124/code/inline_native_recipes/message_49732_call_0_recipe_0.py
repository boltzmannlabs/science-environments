# Runner passes command verbatim to Popen with cwd=root; {root} would be literal. Check what shell does: bash -lc 'cd {root} && ...' -> cd fails.
# Plan is frozen. Options: (a) runner contract expects no placeholders -> my spec bug -> plan not yet executed; ledger allows replace? No: replace only failed/blocked.
# Inspect: is there an env var provided? grep runner for root substitution
import subprocess
out=subprocess.run(['grep','-rn','{root}','/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/'],capture_output=True,text=True)
print(out.stdout[:500] or 'no {root} handling in runtime')
