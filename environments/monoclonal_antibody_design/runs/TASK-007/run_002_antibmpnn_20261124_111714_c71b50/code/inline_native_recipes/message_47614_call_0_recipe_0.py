p = "/home/boltzmann10/MONOCLONAL_SUBAGENT/MONITORING_ISSUES_AND_FIXES.md"
import os
print("size:", os.path.getsize(p))
txt = open(p).read()
print(txt[-8000:])
