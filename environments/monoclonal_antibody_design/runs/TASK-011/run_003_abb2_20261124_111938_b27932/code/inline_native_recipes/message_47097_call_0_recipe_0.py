import sys, json
sys.path.insert(0, '/home/boltzmann10/Agent-Scientist')
from dataclasses import asdict
from sci_state_sessions import SessionDB
from agent.specialist_store import inventory
from agent.specialist_runtime import capture  # noqa - just to confirm import path
# Build snapshot exactly like capture() does at construction: all enabled, reviewed defs
items = inventory()
snap = {s.name: asdict(s) for s in items.values() if s.enabled and not s.needs_review}
print("snapshot names:", sorted(snap.keys()))
db = SessionDB('/home/boltzmann10/.sci/state.db')
db._write_model_config_patch('20261124_111938_b27932', {"saved_specialists": snap},
    None if db._write_model_config_patch.__code__.co_argcount < 4 else None)
# read back
val = db.get_session_model_config_value('20261124_111938_b27932', 'saved_specialists')
print("readback keys:", sorted(val.keys()) if isinstance(val, dict) else val)
from agent.specialist_store import Specialist
ok = all(Specialist.parse(v).name == k for k, v in val.items())
print("parse roundtrip OK:", ok)
