from sci_tools import terminal
# Check GPU, locks, and ledger tool
r = terminal("nvidia-smi --query-gpu=memory.free,memory.total,utilization.gpu --format=csv,noheader && echo '--- locks ---' && ls -la /home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock /home/boltzmann10/MONOCLONAL_SUBAGENT/shared_ram_stage.lock 2>/dev/null; echo '--- lock holders ---'; fuser -v /home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock 2>&1 | head -5; echo '--- boltz ---'; which boltz || ls /home/boltzmann10/anaconda3/envs/struct-filter/bin/boltz && echo '--- ledger ---' && python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --help 2>&1 | head -30", timeout=60)
print(r["output"][:3500])
