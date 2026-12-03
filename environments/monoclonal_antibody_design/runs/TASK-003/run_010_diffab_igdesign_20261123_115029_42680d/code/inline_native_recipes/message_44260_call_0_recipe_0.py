import hashlib, datetime
from pathlib import Path
p = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison/COMPLETION_BLOCKER.md')
orig = p.read_text()
now = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
proof = '/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/resume_20261124T043137Z/task3-folder-validation-fix-proof.json'
header = f"""# [SUPERSEDED {now} — RESOLVED BY TESTED RUNTIME REPAIR]

This blocker is CLOSED. The task-owned execution runtime was repaired (ledger.py: required directories ending in `/` now require nonempty declared descendant files backed by active hash-verified stage evidence; four new regression checks; all 34 runtime tests pass). Frozen task metadata, plan SHA and scientific results SHA were unchanged.

Proof: `{proof}`
- ledger_completion: complete=true, reasons=[] (plan_sha256 c3066caa4f9d758bc7e71133b8f17914e1d87a3605fa2d21401fc7a653de787b; results_sha256 0d8eb9519215e110c7620b01fc5738bfd413fce0a7ae595e1a27d3c4f3b0ca5b)
- native_closure: complete=true, reasons=[] (review native IDs sa-0-0a38959b / sa-0-5e12ef74 / sa-0-9ad1576d)
- MAIN re-ran `check-complete` once on the live ledger after the repair: complete=true, reasons=[], hashes identical to the recorded review.

The original record below is retained verbatim for provenance.

---

"""
p.write_text(header + orig)
print('superseded header written; new sha256:', hashlib.sha256(p.read_bytes()).hexdigest()[:16])
print('original content preserved:', orig[:60] in p.read_text())