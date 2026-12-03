import json, time
from sci_tools import terminal

# build a fresh input package dir from the same source PDBs (different params than attempt 2)
base = '/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design'
scratch = '/home/boltzmann10/.sci/cache/scratch/task003_paper'

# Reuse the exact upload pattern that worked for attempt 2: files already on platform.
# We only change payload params: samples_per_task 4, max_tokens 256, seed 2027.
# (attempt-2 uploads: fv_scaffold 1794668173943, pd1_antigen 1794668182656)

print('payload variation prepared; submitting via connector')