from sci_tools import terminal, read_file
print("=== prior task14 result files ===")
print(terminal("find /home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_014_fxi_igdesign_cdr_redesign /home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/results/task_014_fxi_igdesign_cdr_redesign -type f -printf '%p %s\\n' | sort")["output"][:20000])
print("=== comparison.md ===")
p="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/benchmark/monoclonal_antibody_design/task_014_fxi_igdesign_cdr_redesign/comparison.md"
print(read_file(p)["content"][:14000])
print("=== resources ===")
print(terminal("nvidia-smi --query-gpu=name,memory.total,memory.used,utilization.gpu --format=csv; free -g; uptime")["output"])
print("=== locks ===")
print(terminal("ls -la /home/boltzmann10/MONOCLONAL_SUBAGENT/*.lock 2>/dev/null; pgrep -af 'igdesign|predict.py|run_igdesign' | head -20")["output"])