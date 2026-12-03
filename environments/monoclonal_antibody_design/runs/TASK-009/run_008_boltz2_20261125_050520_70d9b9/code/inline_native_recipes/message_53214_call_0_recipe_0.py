from sci_tools import terminal
p = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_009_trem2_scfv_design/.execution/ledger.sqlite3"
for tbl in ["events","findings","jobs","meta","returns","stages"]:
    r = terminal(f"sqlite3 {p} 'select count(*) from {tbl};'")
    print(tbl, r["output"].strip())
r = terminal(f"sqlite3 {p} 'select * from meta;'")
print("META:", r["output"][:3000])
