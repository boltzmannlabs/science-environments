from sci_tools import terminal
import json
from pathlib import Path
CTRL='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/native_campaign/controller.py'
txt=open(CTRL).read()
print('controller lines:',len(txt.splitlines()))
import re
for m in re.finditer(r'^def (\w+)',txt,re.M): print(m.group(1))
