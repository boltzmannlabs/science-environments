import sys, json, dataclasses
sys.path.insert(0,'/home/boltzmann10/Agent-Scientist')
# load specialist definitions directly from JSON (store uses ruamel-free fields)
from agent.specialist_policy import Specialist
import glob
items={}
for f in glob.glob('/home/boltzmann10/.sci/subagents/*.json'):
    try:
        d=json.load(open(f))
        s=Specialist.parse(d)
        if s.enabled and not s.needs_review: items[s.name]=s
    except Exception as e:
        print(f, "ERR", e)
print("snapshot:", sorted(items))
from sci_state import SessionDB
db=SessionDB(db_path=None, read_only=False)
sid='20261124_111938_b27932'
db.patch_session_model_config(sid, {"saved_specialists": {n:dataclasses.asdict(s) for n,s in items.items()}})
raw=db.get_session_model_config_value(sid,'saved_specialists')
print("persisted:", sorted(raw) if isinstance(raw,dict) else raw)
restored={n:Specialist.parse(s) for n,s in raw.items()}
print("roundtrip ok:", sorted(restored)==sorted(items))
db.close() if hasattr(db,'close') else None
