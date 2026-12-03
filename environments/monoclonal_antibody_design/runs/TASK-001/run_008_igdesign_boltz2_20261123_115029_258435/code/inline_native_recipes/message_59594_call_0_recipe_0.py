import json, sqlite3, subprocess, sys
from pathlib import Path
import controller, native_helpers as native
HOME=Path('/home/boltzmann10/.sci')
cfg=json.load(open('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/resume_20261124T043137Z/task1_subagent/controller.json'))
# Test adding ALL real proven family sessions as known (not arbitrary): the two research-dispatch sessions
# and the two review-dispatch sessions. These are all genuine sessions in this family.
for extra in [
  ['20261123_115939_efe0a8'],
  ['20261123_115939_efe0a8','20261123_115517_dc3607'],
  ['20261123_115939_efe0a8','20261123_115517_dc3607','20261124_070539_e1c6a2','20261124_070714_e31aa7'],
]:
    t=dict(cfg['target']); t['known_session_ids']=sorted(set(t['known_session_ids']+extra))
    with sqlite3.connect(f'file:{HOME}/state.db?mode=ro',uri=True) as db:
        r=controller.routing(db,HOME,t)
    print('extras',extra,'-> delivered',len(r['delivered_run_ids']),'missing',r['missing_return_roles'])
