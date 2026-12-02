import sys
sys.path.insert(0, '/home/boltzmann10/Agent-Scientist')
from dataclasses import asdict
from sci_state import SessionDB
from agent.specialist_store import inventory, Specialist
items, errors = inventory()
print("errors:", errors)
snap = {s.name: asdict(s) for s in items.values() if s.enabled and not s.needs_review}
print("snapshot names:", sorted(snap.keys()))
db = SessionDB('/home/boltzmann10/.sci/state.db')
db._write_model_config_patch('20261124_111938_b27932', {"saved_specialists": snap})
val = db.get_session_model_config_value('20261124_111938_b27932', 'saved_specialists')
print("readback keys:", sorted(val.keys()))
print("roundtrip OK:", all(Specialist.parse(v).name == k for k, v in val.items()))
db.close()
