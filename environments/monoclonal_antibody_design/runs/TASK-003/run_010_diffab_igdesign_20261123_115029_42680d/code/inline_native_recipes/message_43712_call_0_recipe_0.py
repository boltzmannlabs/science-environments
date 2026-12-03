import json, os
from pathlib import Path
ENV = Path('/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design')
SRC = ENV/'src/task_003_pd1_framework_guided_cdr_design/run_002_agcdr_antibmpnn'
print('=== existing src run_002 tree ===')
for p in sorted(SRC.rglob('*')):
    if p.is_file() and p.stat().st_size < 30000:
        print(p.relative_to(SRC), p.stat().st_size)
print('=== existing results run_002 tree ===')
RES = ENV/'results/task_003_pd1_framework_guided_cdr_design/run_002_agcdr_antibmpnn'
for p in sorted(RES.rglob('*')):
    if p.is_file() and p.stat().st_size < 200000:
        print(p.relative_to(RES), p.stat().st_size)