from pathlib import Path
import json
ENV=Path('/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design')
R1=ENV/'results/task_008_egfr_scfv_design/run_001_antibmpnn_matched'
SRC=ENV/'src/task_008_egfr_scfv_design/run_001_antibmpnn_matched'
# parse_screen.py
print(open(SRC/'code/parse_screen.py').read()[:2500])
