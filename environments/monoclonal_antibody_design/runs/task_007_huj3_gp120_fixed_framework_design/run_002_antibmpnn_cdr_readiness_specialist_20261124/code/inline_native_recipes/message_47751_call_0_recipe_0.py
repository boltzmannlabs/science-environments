import subprocess

def run(cmd, t=120):
    r = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=t)
    print(f"$ {cmd}\n{r.stdout.strip()[:1500]}\n{r.stderr.strip()[:300]}\n")

# local antibmpnn repo structure + weights
run("ls /home/boltzmann10/agent_sci_boltpro_errors_tools/antibmpnn/ | head -20")
run("ls /home/boltzmann10/agent_sci_boltpro_errors_tools/antibmpnn_model_weights/ | head")
# abmpnn_gpu conda env - what does it contain
run("/home/boltzmann10/anaconda3/envs/abmpnn_gpu/bin/python -c 'import torch; print(\"torch\", torch.__version__, torch.cuda.is_available())'")
# proteinmpnn env
run("/home/boltzmann10/anaconda3/envs/proteinmpnn/bin/python -c 'import torch; print(\"torch\", torch.__version__, torch.cuda.is_available())'")
# check for proteinmpnn executable location
run("ls /home/boltzmann10/anaconda3/envs/proteinmpnn/bin/ | grep -i -E 'protein|mpnn' | head")
run("find /home/boltzmann10 -maxdepth 3 -name 'protein_mpnn_run.py' 2>/dev/null | head -5")
