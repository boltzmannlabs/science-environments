from sci_tools import terminal
cmd = """/home/boltzmann10/anaconda3/bin/python - <<'PY'
from Bio.SVDSuperimposer import SVDSuperimposer
s=SVDSuperimposer()
print([x for x in dir(s) if not x.startswith('_')])
PY
"""
out = terminal(cmd, timeout=60)
print(out["output"])
