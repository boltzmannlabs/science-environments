import subprocess, os

def run(cmd, t=120):
    r = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=t)
    print(f"$ {cmd[:110]}\n{r.stdout.strip()[:500]}\n")

# IgFold weight cache location
run("find /home/boltzmann10/.cache -maxdepth 3 -iname '*igfold*' 2>/dev/null | head -3")
run("ls /home/boltzmann10/.cache/huggingface 2>/dev/null | head")
# check torch hub cache under other homes
run("find /home/boltzmann10 -maxdepth 5 -path '*torch/hub/checkpoints*' -name '*.pt' 2>/dev/null | head -8")
