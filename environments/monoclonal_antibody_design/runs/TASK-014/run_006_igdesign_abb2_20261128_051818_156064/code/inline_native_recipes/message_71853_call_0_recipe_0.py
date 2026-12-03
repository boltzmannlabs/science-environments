from sci_tools import terminal
import json,hashlib,os
L="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
R="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
print("meta at",os.path.exists(R+"/raw/abb3_prediction_meta.json"),os.path.exists(R+"/results/raw/abb3_prediction_meta.json"))
print("echo at",os.path.exists(R+"/results/raw/abb3_sequence_echo.json"))