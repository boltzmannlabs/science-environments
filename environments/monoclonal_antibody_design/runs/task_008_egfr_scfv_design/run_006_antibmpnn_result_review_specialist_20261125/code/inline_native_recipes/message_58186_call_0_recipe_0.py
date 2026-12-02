from pathlib import Path
import numpy as np, pandas as pd
from scipy.spatial.distance import cdist

ENV = Path('/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design')
R1 = ENV/'results/task_008_egfr_scfv_design/run_001_antibmpnn_matched'
R2 = ENV/'results/task_008_egfr_scfv_design/run_002_esmfold_proteinmpnn_evaluation'
OUT = Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_008_egfr_scfv_design/egfr_results')
# Read reference benchmark fully
print(open(ENV/'benchmark/monoclonal_antibody_design/task_008_egfr_scfv_design/reference.md').read()[:4000])
print('=== run1 report ===')
print(open(R1/'report.md').read()[:3000])
