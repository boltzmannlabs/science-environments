from sci_tools import read_file
import json
N="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/alternatives_20261128T170632Z"
p="/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_13_18_20261128T051639Z/alternatives_20261128T170632Z/task14/actual-plan-freeze-events.json"
print(read_file(p)["content"][:6000])
print("=== current resources ===")
from sci_tools import terminal
print(terminal("nvidia-smi --query-gpu=memory.used,utilization.gpu --format=csv,noheader; free -g | head -2; pgrep -af 'run_igdesign|predict_abb3' | head -5; flock -n /home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock echo GPU_FREE; flock -n /home/boltzmann10/MONOCLONAL_SUBAGENT/shared_ram_stage.lock echo RAM_FREE")["output"][:2000])