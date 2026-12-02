import sys,json,inspect
sys.path.insert(0,'/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/native_campaign')
import controller
print('closure sig',inspect.signature(controller.closure))
print('routing sig',inspect.signature(controller.routing) if hasattr(controller,'routing') else 'none')
print('tick sig',inspect.signature(controller.tick))
