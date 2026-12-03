import json, sqlite3
from pathlib import Path
home=Path("/home/boltzmann10/.sci")
db=sqlite3.connect(f"file:{home}/state.db?mode=ro",uri=True); db.row_factory=sqlite3.Row
c=db.execute("SELECT content FROM messages WHERE id=62552").fetchone()['content']
# print rest (benchmark analyst + workflow scientist findings + artifact list)
print(c[9000:19249])
db.close()