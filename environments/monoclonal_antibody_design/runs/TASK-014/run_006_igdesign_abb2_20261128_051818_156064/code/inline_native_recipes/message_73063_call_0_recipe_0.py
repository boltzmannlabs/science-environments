from sci_tools import patch
N="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/alternatives_20261128T170632Z"
p=N+"/src/code/predict_abb2_phase.py"
print(patch(p,'assert hashlib_sha := __import__("hashlib").sha256(WRAPPER.read_bytes()).hexdigest()\nassert hashlib_sha == "969ccde79e425170f91555d5b1c6e9df8b1f6d926682e0ffdcce8ff25a45d5e9"',
'import hashlib\nhashlib_sha = hashlib.sha256(WRAPPER.read_bytes()).hexdigest()\nassert hashlib_sha == "969ccde79e425170f91555d5b1c6e9df8b1f6d926682e0ffdcce8ff25a45d5e9"')["diff"])
from sci_tools import terminal
print(terminal("python3 -m py_compile %s/src/code/predict_abb2_phase.py && echo COMPILE_OK"%N)["output"])