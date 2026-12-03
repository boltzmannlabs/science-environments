import json,sqlite3
from pathlib import Path
import controller
cfg=json.load(open('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/resume_20261124T043137Z/task2_subagent/controller.json'))
with sqlite3.connect('file:/home/boltzmann10/.sci/state.db?mode=ro',uri=True) as db:
    r=controller.routing(db,Path('/home/boltzmann10/.sci'),cfg['target'])
print('delivered:',r['delivered_run_ids'])
