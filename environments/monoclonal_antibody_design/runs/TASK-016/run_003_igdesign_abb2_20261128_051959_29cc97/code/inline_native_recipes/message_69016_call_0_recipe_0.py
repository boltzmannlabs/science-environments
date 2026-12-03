import sys,json
sys.path.insert(0,'/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture')
try:
 import controller
 c=json.load(open('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_13_18_20261128T051639Z/task16_subagent/controller.json'))
 routing=controller.routing(c, None) if hasattr(controller,'routing') else None
 print('controller module loaded; closure attr',hasattr(controller,'closure'))
except Exception as e: print('controller check note:',str(e)[:300])
