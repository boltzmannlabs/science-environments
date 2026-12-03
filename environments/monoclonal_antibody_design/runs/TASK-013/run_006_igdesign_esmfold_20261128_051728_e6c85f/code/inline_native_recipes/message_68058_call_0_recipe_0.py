import sqlite3, json, hashlib, shutil, os
from pathlib import Path
RUN=Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z")
EX=RUN/".execution"
bak=RUN/"execution/ledger_backups/20261128T061500Z"
bak.mkdir(parents=True,exist_ok=True)
for f in ["ledger.sqlite3","ledger.sqlite3-shm","ledger.sqlite3-wal"]:
    p=EX/f
    if p.exists(): shutil.copy2(p,bak/f); print("backed up",f)
# capture frozen task meta and review payload for rebuild
c=sqlite3.connect(str(EX/"ledger.sqlite3"))
meta={k:json.loads(v) for k,v in c.execute("select key,value from meta")}
print("meta keys:",list(meta))
print("review verdict:",meta.get("review",{}).get("verdict"),"native id:",meta.get("review",{}).get("native_run_id"))
print("returns:",c.execute("select count(*) from returns").fetchone()[0],"findings:",c.execute("select count(*) from findings").fetchone()[0])
json.dump({"meta":meta,"backup_dir":str(bak)},open(RUN/"execution/ledger_rebuild_source.json","w"),indent=2,default=str)
