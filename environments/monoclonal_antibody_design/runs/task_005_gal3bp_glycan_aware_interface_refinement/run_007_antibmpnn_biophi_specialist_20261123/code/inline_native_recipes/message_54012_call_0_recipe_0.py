import subprocess
from pathlib import Path

# Find controller latest.json, monitor files, state.db, and resume prompts
base = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT")
cmd = f"""find {base} -maxdepth 4 -type f \\( -name 'latest.json' -o -name 'state.db' -o -iname '*closure*' -o -iname '*gap*' -o -name 'resume_prompt.txt' \\) -printf '%TY-%Tm-%Td %TH:%TM %p\\n' 2>/dev/null | sort | tail -80"""
r = subprocess.run(cmd, shell=True, capture_output=True, text=True)
print(r.stdout)
print("STDERR:", r.stderr[:500])