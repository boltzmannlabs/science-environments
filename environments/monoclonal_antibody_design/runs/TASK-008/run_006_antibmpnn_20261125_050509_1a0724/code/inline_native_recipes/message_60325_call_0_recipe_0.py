from sci_tools import terminal
import hashlib, json
from pathlib import Path
TASK=Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_008_egfr_scfv_design')
OUT=TASK/'egfr_results'
# Verify reviewer hash
p=TASK/'research/final_result_review.json'
print('review exists:',p.exists(),'sha256:',hashlib.sha256(p.read_bytes()).hexdigest())
print('=== final_result_review.json ===')
print(p.read_text())
