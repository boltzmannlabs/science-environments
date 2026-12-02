import sys, json, dataclasses
sys.path.insert(0,'/home/boltzmann10/Agent-Scientist')
from agent.specialist_store import Specialist, inventory
items, errors = inventory()
snapshot={n:s for n,s in items.items() if s.enabled and not s.needs_review}
print("snapshot:", sorted(snapshot), "| errors:", errors)
from sci_state import SessionDB
db=SessionDB(db_path=None, read_only=False)
sid='20261124_111938_b27932'
db.patch_session_model_config(sid, {"saved_specialists": {n:dataclasses.asdict(s) for n,s in snapshot.items()}})
raw=db.get_session_model_config_value(sid,'saved_specialists')
print("persisted:", sorted(raw) if isinstance(raw,dict) else raw)
restored={n:Specialist.parse(s) for n,s in raw.items()}
print("roundtrip ok:", sorted(restored)==sorted(snapshot))
