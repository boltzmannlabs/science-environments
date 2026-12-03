import subprocess, os

def run(cmd, t=120):
    e = dict(os.environ); e.pop("PYTHONPATH", None); e.pop("PYTHONHOME", None)
    r = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=t, env=e)
    print(f"$ {cmd[:110]}\n{r.stdout.strip()[:800]}\n")

run("ls /home/boltzmann10/agent_sci_boltpro_errors_tools/antibmpnn/inputs/HuJ3/")
# Running_AntiBMPNN_run.py = the direct runner?
run("head -60 /home/boltzmann10/agent_sci_boltpro_errors_tools/antibmpnn/Running_AntiBMPNN_run.py")
