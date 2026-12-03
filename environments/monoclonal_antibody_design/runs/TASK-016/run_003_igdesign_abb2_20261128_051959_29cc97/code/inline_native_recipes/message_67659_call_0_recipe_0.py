import json,sys,yaml
from pathlib import Path
RUN=Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z')
d=json.loads((RUN/'inputs/execution_records/stage_manifest.json').read_text())
print('decisions ok', list(d['decisions'].keys())[:3])
import importlib.util
spec=importlib.util.spec_from_file_location('sd',RUN/'code/stage_driver.py')
m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
print('driver imports OK')
