from sci_tools import terminal
print(terminal("""
echo '=== GPU ==='
nvidia-smi --query-gpu=index,name,memory.total,memory.used,utilization.gpu --format=csv 2>/dev/null || echo NO_NVIDIA_SMI
echo '=== RAM ==='
free -m 2>/dev/null | sed -n '1,4p'
echo '=== igdesign conda env ==='
ls /home/boltzmann10/anaconda3/envs/igdesign/bin/python 2>/dev/null || echo NO_ENV
echo '=== ckpts ==='
find /home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign/ckpts -maxdepth 3 -type f 2>/dev/null | sed -n '1,30p'
echo '=== igdesign source repo ==='
find /home/boltzmann10 -maxdepth 4 -type d -iname '*igdesign*' 2>/dev/null | sed -n '1,30p'
echo '=== locks ==='
ls -l /home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock /home/boltzmann10/MONOCLONAL_SUBAGENT/shared_ram_stage.lock 2>/dev/null
echo '=== ledger help ==='
python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --help 2>&1 | sed -n '1,80p'
""")["output"])
