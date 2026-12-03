import zipfile, json
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
man = json.load(open(ROOT/"raw/arms/build_manifest_v2.json"))
zp = ROOT/"raw/tc10/arms.zip"; zp.parent.mkdir(parents=True, exist_ok=True)
with zipfile.ZipFile(zp, "w") as zf:
    for arm, m in man["arms"].items():
        zf.write(ROOT/f"raw/arms/{m['file']}", arcname=f"{arm}_complex.pdb")
print("zip:", zp, zp.stat().st_size, "bytes;", len(man["arms"]), "structures")