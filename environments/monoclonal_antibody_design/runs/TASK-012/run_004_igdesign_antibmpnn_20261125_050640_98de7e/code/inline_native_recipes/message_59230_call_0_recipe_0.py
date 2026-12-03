import json, hashlib, shutil
from pathlib import Path
CFG=Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_6_12_20261124T111609Z/task12_subagent/controller.json')
cfg_text=CFG.read_text()
print("original sha256:",hashlib.sha256(cfg_text.encode()).hexdigest())
bak=CFG.with_suffix('.json.before-known-session-repair-20261125T112101Z')
if not bak.exists():
    shutil.copy2(CFG,bak)
    print("backup created:",bak)
else:
    print("backup already exists:",bak)
cfg=json.loads(cfg_text)
ADD=['20261124_143135_dc7ad9','20261124_143524_81d057']
before=list(cfg['target'].get('known_session_ids',[]))
cfg['target']['known_session_ids']=sorted(set(before)|set(ADD))
cfg['_repair']={
  'at':'2026-11-25T11:22:00+00:00',
  'reason':'Native controller closure flagged missing research leaves; root dispatch session 20261124_143135_dc7ad9 (entry receipt, intermediate delivery) and coordinator dispatch session 20261124_143524_81d057 (five leaf receipts) were real consumed native sessions omitted from known_session_ids. Read-only simulation of controller.routing()+closure() with these two IDs gave complete=true, reasons=[]. No state.db or ledger edits; no science rerun.',
  'backup_sha256':hashlib.sha256(cfg_text.encode()).hexdigest(),
  'added_session_ids':ADD,
  'known_session_ids_before':before,
}
CFG.write_text(json.dumps(cfg,indent=2)+"\n")
print("new sha256:",hashlib.sha256(CFG.read_bytes()).hexdigest())
print("known_session_ids:",cfg['target']['known_session_ids'])
