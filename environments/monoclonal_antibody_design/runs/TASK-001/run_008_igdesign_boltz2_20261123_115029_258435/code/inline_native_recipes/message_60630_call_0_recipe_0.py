import json, hashlib, shutil
from pathlib import Path
cfgp = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/resume_20261124T043137Z/task1_subagent/controller.json")
orig = cfgp.read_bytes()
backup = cfgp.with_suffix('.json.before_versioned_ledger_20261125T1220Z')
if not backup.exists():
    shutil.copy2(cfgp, backup)
cfg = json.loads(orig)
cfg['task_root'] = "/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task1_subagent/execution/execution_closure_v2"
cfg['_closure_repair'] = {
  "at": "2026-11-25T12:20:00Z",
  "reason": "Versioned closure ledger: original research envelopes sa-0-13eeb670/sa-1-6f7568c3/sa-2-70f8dcf6 pruned from native spillover. Authentic fresh re-affirmation receipts obtained through saved hierarchy (sa-0-95a5888e/58f68669/20052eb1); frozen payloads/findings byte-identical. Fresh final review sa-0-a77d06e1 after rebuild. Original ledger byte-identical (sha256 8d6d1f3e...); backup of this config saved.",
  "original_task_root": "/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task1_subagent/execution",
  "backup_sha256": hashlib.sha256(backup.read_bytes()).hexdigest(),
}
cfgp.write_text(json.dumps(cfg,indent=2)+"\n")
print("config updated; backup sha:",cfg['_closure_repair']['backup_sha256'])
