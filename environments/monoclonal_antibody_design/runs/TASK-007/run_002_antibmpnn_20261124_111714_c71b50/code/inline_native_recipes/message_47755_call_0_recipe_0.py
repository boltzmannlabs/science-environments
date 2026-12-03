import subprocess, os

def run(cmd, t=180, env_clean=True):
    # clean inherited python vars to avoid ABI pollution
    e = dict(os.environ)
    if env_clean:
        e.pop("PYTHONPATH", None); e.pop("PYTHONHOME", None)
    r = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=t, env=e)
    print(f"$ {cmd}\n{r.stdout.strip()[:900]}\n{r.stderr.strip()[-500:]}\n")

run("env -u PYTHONPATH -u PYTHONHOME /home/boltzmann10/anaconda3/envs/proteinmpnn/bin/python -c 'import torch; print(\"torch\", torch.__version__, \"cuda:\", torch.cuda.is_available())'")
run("env -u PYTHONPATH -u PYTHONHOME /home/boltzmann10/anaconda3/envs/abmpnn_gpu/bin/python -c 'import torch; print(\"torch\", torch.__version__, \"cuda:\", torch.cuda.is_available())'")
run("ls /home/boltzmann10/feb_work/ProteinMPNN/ | head")
