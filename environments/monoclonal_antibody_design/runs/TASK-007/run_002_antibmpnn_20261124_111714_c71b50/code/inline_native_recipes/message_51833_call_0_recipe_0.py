import subprocess, os, hashlib

def run(cmd, t=120):
    e = dict(os.environ); e.pop("PYTHONPATH", None); e.pop("PYTHONHOME", None)
    r = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=t, env=e)
    print(f"$ {cmd[:100]}\n{r.stdout.strip()[:600]}\n{r.stderr.strip()[-200:]}\n")

run("ls /home/boltzmann10/agent_sci_boltpro_errors_tools/thermompnn/vanilla_model_weights/ 2>/dev/null")
run("ls /home/boltzmann10/feb_work/ProteinMPNN/model_weights/")
run("ls /home/boltzmann10/agent_sci_boltpro_errors_tools/antibmpnn/antibmpnn_model_weights/ 2>/dev/null | head -5")
run("head -50 /home/boltzmann10/agent_sci_boltpro_errors_tools/antibmpnn/main.py 2>/dev/null")
run("ls /home/boltzmann10/agent_sci_boltpro_errors_tools/antibmpnn/example/ 2>/dev/null")
