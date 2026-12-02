import sys,json
sys.path.insert(0,'/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/native_campaign')
import controller
c=json.load(open('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_13_18_20261128T051639Z/task16_subagent/controller.json'))
print('controller attrs',[x for x in dir(controller) if not x.startswith('_')][:20])
try:
 r=controller.closure(c)
 print('closure:',json.dumps(r)[:800])
except Exception as e: print('closure call note:',str(e)[:400])
try:
 r2=controller.tick(c,read_only=True)
 print('tick:',json.dumps(r2)[:600])
except Exception as e: print('tick note:',str(e)[:300])
