import subprocess

def run(cmd):
    r = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=120)
    print(f"$ {cmd}\n{r.stdout.strip()}\n{r.stderr.strip()}\n")

# conda envs
run("ls /home/boltzmann10/anaconda3/envs")
# GPU state
run("nvidia-smi --query-gpu=memory.used,memory.total,utilization.gpu --format=csv")
# RAM
run("free -g | head -3")
# peptide descriptor lib availability
run("/home/boltzmann10/anaconda3/bin/python -c 'import peptides; print(\"peptides\", peptides.__version__)' 2>&1")
run("for e in /home/boltzmann10/anaconda3/envs/*/bin/python; do echo -n \"$e: \"; $e -c 'import peptides; print(\"peptides\", peptides.__version__)' 2>/dev/null || echo no; done")
