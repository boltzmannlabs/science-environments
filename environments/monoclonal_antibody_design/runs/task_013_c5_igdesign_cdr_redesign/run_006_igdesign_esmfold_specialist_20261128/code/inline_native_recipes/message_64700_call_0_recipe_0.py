from sci_tools import terminal
r=terminal("find /home/boltzmann10 -name 'ledger.py' 2>/dev/null | sed -n '1,40p'; echo '--- task dirs ---'; find /home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign -maxdepth 3 -type d 2>/dev/null | sort; echo '--- ledger size/tables ---'; python3 - <<'PY'
import sqlite3
p="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/.execution/ledger.sqlite3"
c=sqlite3.connect(p)
for (n,) in c.execute("select name from sqlite_master where type='table' order by name"):
    try:
        cnt=c.execute(f"select count(*) from {n}").fetchone()[0]
        print(n, cnt)
    except Exception as e:
        print(n, e)
PY")
print(r["output"])
