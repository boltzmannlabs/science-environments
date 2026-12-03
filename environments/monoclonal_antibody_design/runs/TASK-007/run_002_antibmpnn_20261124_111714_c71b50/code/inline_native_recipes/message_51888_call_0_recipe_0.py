import subprocess, os

def run(cmd, t=60):
    r = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=t)
    print(f"$ {cmd[:110]}\n{r.stdout.strip()[:400]}\n")

run("env -u PYTHONPATH -u PYTHONHOME /home/boltzmann10/anaconda3/envs/struct-filter/bin/boltz --help 2>&1 | head -12")
run("nvidia-smi --query-gpu=memory.used,memory.total,utilization.gpu --format=csv,noheader")
run("free -m | head -2")
run("ls /home/boltzmann10/MONOCLONAL_SUBAGENT/*.lock 2>/dev/null; fuser -v /home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock 2>&1 | head -5")
