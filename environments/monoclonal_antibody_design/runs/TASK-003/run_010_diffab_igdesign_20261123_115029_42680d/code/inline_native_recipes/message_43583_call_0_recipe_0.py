import json, hashlib, difflib
from pathlib import Path
root = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison')
p = root/'runs/EVAL/boltz2/bz_collect.py'
s = p.read_text()
# 1) correct the record count (was hardcoded 12)
old1 = '"records": 12, "ok": 12, "failed": 0,'
new1 = '"records": len(ids), "ok": len(iptm), "failed": 0,'
assert old1 in s
# 2) correct the concordance definition wording (stale from prior campaign)
old2 = '"definition": "sign agreement of pairwise Protenix-best-ipTM vs Bolt2 ordering on the 10-candidate shortlist (45 pairs)",'
new2 = '"definition": f"sign agreement of pairwise Protenix-best-ipTM vs Bolt2 ordering on the {len(sl)}-candidate shortlist ({len(sl)*(len(sl)-1)//2} pairs)",'
assert old2 in s
t = s.replace(old1, new1).replace(old2, new2)
p.write_text(t)
diff = list(difflib.unified_diff(s.splitlines(), t.splitlines(), lineterm=''))
(root/'runs/EVAL/boltz2/bz_collect_count_fix.patch').write_text('\n'.join(diff)+'\n')
print('\n'.join(diff))
import subprocess
r = subprocess.run(['python3','-m','py_compile',str(p)],capture_output=True,text=True)
print('compile:', 'OK' if r.returncode==0 else r.stderr[-300:])