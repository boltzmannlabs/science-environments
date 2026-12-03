# Simulate: if a fresh fresh-root dispatch from THIS session produced a fresh entry + coordinator + 5 leaves,
# would controller.routing() mark them delivered (since envelope lives in this session, which is known),
# and would closure still fail on the 3 stale ledger IDs?
import json, sqlite3, subprocess, sys
from pathlib import Path
import controller, native_helpers as native
HOME=Path('/home/boltzmann10/.sci')
cfg=json.load(open('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/resume_20261124T043137Z/task1_subagent/controller.json'))
with sqlite3.connect(f'file:{HOME}/state.db?mode=ro',uri=True) as db:
    routes=controller.routing(db,HOME,cfg['target'])
print('current missing:', routes['missing_return_roles'])
print('current delivered:', routes['delivered_run_ids'])
# hypothetical: 3 fresh leaves delivered, but ledger still holds OLD native ids
# closure iterates ledger returns -> old ids still not delivered -> reasons remain
print('Conclusion: adding fresh returns to ledger without removing stale IDs leaves ledger_return_not_verified flags')
