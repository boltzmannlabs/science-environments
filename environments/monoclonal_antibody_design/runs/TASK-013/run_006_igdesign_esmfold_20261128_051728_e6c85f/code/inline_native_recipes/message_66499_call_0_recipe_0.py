from sci_tools import terminal
import json, hashlib, os
RUN="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
print(terminal(f"ls -la {RUN}/research/ | sed -n '1,40p'; echo '--- hashes ---'; sha256sum {RUN}/research/*.json")["output"])
