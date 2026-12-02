from sci_tools import write_file
script = '''import json, hashlib, shutil
from pathlib import Path
cfgp=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_6_12_20261124T111609Z/task6_subagent/controller.json")
cfg=json.loads(cfgp.read_text())
bak=cfgp.with_suffix(".json.before-known-session-repair")
if not bak.exists():
    shutil.copyfile(cfgp,bak)
    print("backup",bak,hashlib.sha256(bak.read_bytes()).hexdigest()[:16])
# real native research/review sessions verified from consumed subagent-runs receipts
real=[
 "20261124_143127_73ae5c","20261124_143321_90e264","20261124_144231_d8be23",
 "20261124_150655_1a487e","20261124_150655_8d172e","20261124_150656_18e4ee",
 "20261124_155230_269c01","20261124_161644_b8c4f8",
 "20261125_072501_4fc1db","20261125_072622_2e6097","20261125_072715_db6462",
]
t=cfg["target"]
t["known_session_ids"]=sorted(set(t.get("known_session_ids",[]))|set(real))
cfg["_repair"]={
 "at":"2026-11-25",
 "reason":"Controller closure falsely reported 4 missing research roles and 5 unverified ledger returns because known_session_ids omitted the real native research dispatch/leaf sessions. Verified consumed receipts in ~/.sci/subagent-runs/ (sa-0-cecec58c root, sa-0-c78386d9 coordinator, sa-2-77779270 benchmark analyst, sa-1-d9983214 tool scout, sa-0-d0434145 antigen, sa-0-69012e35 workflow, sa-0-c8dae6c1 review, plus 2026-11-25 review chain). Read-only routing with these real session IDs delivered all research/review leaves; no native state.db or ledger forced; no science rerun.",
 "backup_sha256":hashlib.sha256(bak.read_bytes()).hexdigest(),
}
cfgp.write_text(json.dumps(cfg,indent=2)+"\n")
print("updated known_session_ids:",len(t["known_session_ids"]))
'''
write_file("/home/boltzmann10/.sci/cache/scratch/repair_controller_t6.py",script)
