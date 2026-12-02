import json, hashlib
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
# inspect tc02_v2 outputs
out = ROOT/"raw/tc02_v2"
for f in sorted(out.glob("*")): print(f.name, f.stat().st_size)
summ = list((ROOT/"raw/tc02_v2/summary.csv").read_text().splitlines())
print("\n".join(summ[:9]))
# check s06/s07 references
for s in ["s06_sasa_glycan.py", "s07_prodigy.py"]:
    t = (ROOT/"code"/s).read_text()
    print("\n---", s, "refs:", [l for l in t.splitlines() if "build_manifest" in l or "glycan_convention" in l][:4])