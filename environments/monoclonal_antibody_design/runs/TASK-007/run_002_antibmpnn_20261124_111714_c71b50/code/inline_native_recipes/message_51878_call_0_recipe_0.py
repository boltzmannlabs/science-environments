import subprocess, os

def run(cmd, t=60):
    e = dict(os.environ); e.pop("PYTHONPATH", None); e.pop("PYTHONHOME", None)
    r = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=t, env=e)
    print(f"$ {cmd[:110]}\n{r.stdout.strip()[:500]}\n")

# ProteinMPNN runner CLI check
run("cd /home/boltzmann10/feb_work/ProteinMPNN && env -u PYTHONPATH -u PYTHONHOME /home/boltzmann10/anaconda3/envs/proteinmpnn/bin/python protein_mpnn_run.py --help 2>&1 | head -12")
# Does it support --seed? 
run("cd /home/boltzmann10/feb_work/ProteinMPNN && env -u PYTHONPATH -u PYTHONHOME /home/boltzmann10/anaconda3/envs/proteinmpnn/bin/python protein_mpnn_run.py --help 2>&1 | grep -E 'seed|chain_id_jsonl|fixed_positions|num_seq|sampling_temp|batch'")
