import sqlite3, json

for db in ["/home/boltzmann10/.sci/state.db", "/home/boltzmann10/.sci/projects.db", "/home/boltzmann10/.sci/shared-state.db"]:
    try:
        con = sqlite3.connect(db)
        tabs = [r[0] for r in con.execute("SELECT name FROM sqlite_master WHERE type='table'")]
        print(db, tabs)
        # look for model config / saved specialists
        for t in tabs:
            cols = [c[1] for c in con.execute(f"PRAGMA table_info({t})")]
            if any("config" in c or "specialist" in c for c in cols):
                print("   ", t, cols)
        con.close()
    except Exception as e:
        print(db, "ERR", e)
