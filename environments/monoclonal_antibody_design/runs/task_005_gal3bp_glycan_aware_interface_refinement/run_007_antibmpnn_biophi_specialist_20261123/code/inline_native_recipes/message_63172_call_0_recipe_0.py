import json, sqlite3
from pathlib import Path
ORIG=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
REC=ORIG/"benchmark_recovery_20261126T050919Z"
db=sqlite3.connect(f"file:{REC}/.execution/ledger.sqlite3?mode=ro",uri=True); db.row_factory=sqlite3.Row
for sid in ['sequence_quality','comparability_labels','evaluation','benchmark_comparison','benchmark_comparison_canonical']:
    r=db.execute("SELECT id,state,spec,evidence,superseded_by FROM stages WHERE id=?",(sid,)).fetchone()
    if not r: continue
    sp=json.loads(r['spec']); ev=json.loads(r['evidence'] or '{}')
    print("==",sid,r['state'],"superseded_by",r['superseded_by'])
    print("  outputs:",[a['path'] for a in sp['outputs']])
    print("  evidence arts:",[a['path'] for a in ev.get('artifacts',[])])
    print("  inputs:",[(a.get('path'),a.get('from_stage')) for a in sp['inputs']])
db.close()