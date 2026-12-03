import sqlite3, json, os
for t in ["task_006_vhh_ha_fixed_framework_design","task_008_egfr_scfv_design"]:
    base="/home/boltzmann10/new_agent_scienece_env/antibody_design/"+t
    dbp=base+"/.execution/ledger.sqlite3"
    if not os.path.exists(dbp):
        print(t,"NO LEDGER"); continue
    db=sqlite3.connect(dbp)
    print("="*20,t)
    print(" returns:")
    for r in db.execute("SELECT run_id,worker,phase FROM returns ORDER BY worker"):
        print("   ",r)
    row=db.execute("SELECT value FROM meta WHERE key='review'").fetchone()
    if row:
        d=json.loads(row[0]);print(" review:",d.get("worker"),d.get("phase"),d.get("run_id"),d.get("verdict"))
    c=db.execute("SELECT value FROM meta WHERE key='completion'").fetchone()
    if c: print(" completion:",json.loads(c[0]).get("complete"))
    db.close()
