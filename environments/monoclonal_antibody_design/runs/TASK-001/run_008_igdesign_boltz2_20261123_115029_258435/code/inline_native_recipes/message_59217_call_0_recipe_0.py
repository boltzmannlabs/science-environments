import json, sqlite3, re
from pathlib import Path
HOME=Path('/home/boltzmann10/.sci')
db=sqlite3.connect(f'file:{HOME}/state.db?mode=ro',uri=True)
# inspect exact persisted-output message and search for exact envelope in live transcripts
rows=db.execute("SELECT id,content FROM messages WHERE session_id='20261123_115939_efe0a8' AND role='tool' AND tool_name='delegate_task'",()).fetchall()
for mid,c in rows:
    if c and c.startswith('<persisted-output>'):
        print('msg id',mid)
        print(c)
