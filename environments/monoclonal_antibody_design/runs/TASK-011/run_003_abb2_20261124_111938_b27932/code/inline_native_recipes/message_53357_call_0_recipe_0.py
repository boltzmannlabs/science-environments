import sys, json
sys.path.insert(0,'/home/boltzmann10/Agent-Scientist')
from agent.specialist_runtime import inventory
from agent.specialist_policy import current_policy
items, errors = ({s.name: s for s in current_policy().specialists}, []) if False else inventory()
print("inventory:", sorted(items), "errors:", errors)
sid='20261124_111938_b27932'
from agent.specialist_runtime import capture
class A: pass
a=A()
# minimal: just write the snapshot to session model_config
import dataclasses
from agent.specialist_policy import Specialist
snapshot={n:s for n,s in items.items() if s.enabled and not s.needs_review}
print("snapshot enabled:", sorted(snapshot))
from sci_state import StateDB
db=StateDB()
db.patch_session_model_config(sid, {"saved_specialists": {n:dataclasses.asdict(s) for n,s in snapshot.items()}})
# verify round-trip
raw=db.get_session_model_config_value(sid,'saved_specialists')
print("persisted keys:", sorted(raw) if isinstance(raw,dict) else type(raw))
# verify parse works
restored={n:Specialist.parse(s) for n,s in raw.items()}
print("roundtrip names:", sorted(restored))
