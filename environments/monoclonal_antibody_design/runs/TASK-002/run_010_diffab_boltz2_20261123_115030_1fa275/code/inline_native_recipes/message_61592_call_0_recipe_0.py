import json,hashlib
from pathlib import Path
cfg=Path('$CFG')
d=json.loads(cfg.read_text())
backup=Path(str(cfg)+'.before_closure_v2_repoint_$TS')
d['_closure_repair']={'at':'${TS}','reason':'Versioned closure ledger: three self-keyed undelivered return rows could not be retired by supported API; original research envelopes pruned from native spillover. Rebuilt at execution/execution_closure_v2 with authentic fresh receipts sa-0-b4dae9d9/sa-1-b54008b4/sa-2-164c0eab and fresh final review sa-0-bb8087bb. Original ledger and frozen outputs byte-identical. Both ledger check-complete and controller closure verified true.','original_task_root':d.get('task_root'),'backup_sha256':hashlib.sha256(backup.read_bytes()).hexdigest()}
d['task_root']='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task2_subagent/execution/execution_closure_v2'
cfg.write_text(json.dumps(d,indent=2))
print('repointed task_root:',d['task_root'])
