import json, dataclasses, types, sys
from pathlib import Path
sys.path.insert(0,'/home/boltzmann10/Agent-Scientist')
utils=types.ModuleType('utils')
utils.atomic_json_write=lambda *a,**k: None
sys.modules['utils']=utils
import agent.specialist_store as store
items, errors = store.inventory()
snapshot={n:s for n,s in items.items() if s.enabled and not s.needs_review}
# Direct sqlite write into sessions.model_config (the _write_model_config_patch path)
import sqlite3
sid='20261124_111938_b27932'
conn=sqlite3.connect('/home/boltzmann10/.sci/state.db')
row=conn.execute("SELECT model_config FROM sessions WHERE id=?",(sid,)).fetchone()
config=json.loads(row[0]) if row and row[0] else {}
config['saved_specialists']={n:dataclasses.asdict(s) for n,s in snapshot.items()}
conn.execute("UPDATE sessions SET model_config=? WHERE id=?",(json.dumps(config),sid))
conn.commit()
# verify
row=conn.execute("SELECT model_config FROM sessions WHERE id=?",(sid,)).fetchone()
parsed=json.loads(row[0]); print("persisted keys:", sorted(parsed['saved_specialists']))
# round-trip parse check
restored={n:store.Specialist.parse(s) for n,s in parsed['saved_specialists'].items()}
print("roundtrip ok:", sorted(restored)==sorted(snapshot))
