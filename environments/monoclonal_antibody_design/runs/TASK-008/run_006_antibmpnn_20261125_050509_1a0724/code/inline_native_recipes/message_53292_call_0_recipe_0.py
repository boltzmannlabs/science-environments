from sci_tools import terminal

# Check specialist catalog availability in this session
out = terminal("ls /home/boltzmann10/.sci/subagents/ 2>/dev/null | grep -i antibody | head -20")
print(out["output"])
# Check ledger init
out2 = terminal("/home/boltzmann10/anaconda3/bin/python -c \"import sqlite3; c=sqlite3.connect('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_008_egfr_scfv_design/.execution/ledger.sqlite3'); print([r for r in c.execute('SELECT name FROM sqlite_master WHERE type=\\\"table\\\"')])\"")
print(out2["output"])
