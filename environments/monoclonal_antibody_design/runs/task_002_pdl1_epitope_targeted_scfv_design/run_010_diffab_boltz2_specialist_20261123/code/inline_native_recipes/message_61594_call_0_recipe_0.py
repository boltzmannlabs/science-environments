import sys,json
from pathlib import Path
sys.path.insert(0,'/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/native_campaign')
import controller as C
cp='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/resume_20261124T043137Z/task2_subagent/controller.json'
r=C.tick(Path(cp),read_only=True)
print('action:',r.get('action'),'| completion:',r.get('completion'))
