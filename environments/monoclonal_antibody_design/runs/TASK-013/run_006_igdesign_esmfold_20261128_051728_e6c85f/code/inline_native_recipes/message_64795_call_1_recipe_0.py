from sci_tools import terminal
print(terminal("find /home/boltzmann10/.sci/sessions -maxdepth 3 -type f 2>/dev/null | sed -n '1,40p'; echo '--- state.db tables ---'; python3 -c \"import sqlite3; c=sqlite3.connect('file:/home/boltzmann10/.sci/state.db?mode=ro',uri=True); print([r[0] for r in c.execute(\\\"select name from sqlite_master where type='table'\\\")])\" 2>&1 | sed -n '1,20p'")["output"])
