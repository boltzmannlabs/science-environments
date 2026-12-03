import subprocess
from pathlib import Path
base="/home/boltzmann10/MONOCLONAL_SUBAGENT"
# 1) completion push dir contents
push=Path(base+"/completion_push_20261125T112101Z")
print("=== push dir tree ===")
for p in sorted(push.rglob("*")):
    if p.is_file(): print(" ", p, p.stat().st_size)

# 2) search for ledger repair/migration helpers across campaign
cmds = [
 f"grep -rln -E 'rekey|re-key|DELETE FROM returns|migrate.*return|alias.*return|return.*alias|known_session_ids' {base} --include=*.py 2>/dev/null | head -40",
 f"find {base} -maxdepth 3 -type d -iname '*migrat*' -o -iname '*repair*' 2>/dev/null | head -30",
]
for c in cmds:
    r=subprocess.run(c,shell=True,capture_output=True,text=True)
    print("\nCMD:",c[:90]); print(r.stdout or "(none)")

# 3) is there more than one ledger.py?
r=subprocess.run(f"find /home/boltzmann10 -name 'ledger.py' -path '*execution_runtime*' 2>/dev/null",shell=True,capture_output=True,text=True)
print("\nledger.py copies:", r.stdout)