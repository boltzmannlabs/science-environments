import json, hashlib, shutil
from pathlib import Path
live=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_6_12_20261124T111609Z/task7_subagent/controller.json")
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
orig=json.load(open(live))
pairs=[("controller.json","controller.json.before-known-session-repair")]
# backup
bak=live.with_name(pairs[0][1])
if not bak.exists():
    shutil.copy2(live,bak)
print("backup:",bak,"sha:",sha(bak))
# apply minimal, evidence-backed config repair
before=list(orig["target"].get("known_session_ids",[]))
add=["20261124_144438_45a10c","20261124_144106_4b9a2f"]
orig["target"]["known_session_ids"]=sorted(set(before)|set(add))
orig["_repair"]={
 "at":"2026-11-25",
 "reason":"Controller closure falsely reported 4 missing research roles because known_session_ids omitted the real native research sessions; the five completed leaf returns and their parent delegate_task envelopes already exist in the native DB with these exact session IDs. Read-only simulation with both IDs added makes controller.closure() return complete=true using only real, already-consumed receipts. No native state.db or ledger was edited; no stage flag forced; no science re-run.",
 "backup_sha256":sha(bak),
 "added_session_ids":add,
 "previously_known":before
}
live.write_text(json.dumps(orig,indent=1)+"\n")
print("applied. new known_session_ids:",orig["target"]["known_session_ids"])
print("live sha:",sha(live))
