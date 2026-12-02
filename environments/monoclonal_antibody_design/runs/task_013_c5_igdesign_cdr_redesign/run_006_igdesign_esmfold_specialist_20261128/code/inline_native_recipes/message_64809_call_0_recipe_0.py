from sci_tools import terminal
print(terminal("python3 -c \"import sqlite3; c=sqlite3.connect('file:/home/boltzmann10/.sci/state.db?mode=ro',uri=True); rows=c.execute(\\\"select id,length(tool_names) from sessions order by rowid desc limit 8\\\").fetchall(); print(rows)\"")["output"])
