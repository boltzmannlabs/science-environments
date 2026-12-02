import json, sqlite3
from pathlib import Path
home=Path("/home/boltzmann10/.sci")
db=sqlite3.connect(f"file:{home}/state.db?mode=ro",uri=True); db.row_factory=sqlite3.Row
# coordinator's final consolidated message (id 62552)
row=db.execute("SELECT content FROM messages WHERE id=62552").fetchone()
c=row['content'] or ''
print("len:",len(c))
print(c[:9000])
db.close()