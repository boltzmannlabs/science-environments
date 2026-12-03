import subprocess, os

def run(cmd, t=60):
    e = dict(os.environ); e.pop("PYTHONPATH", None); e.pop("PYTHONHOME", None)
    r = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=t, env=e)
    print(f"$ {cmd[:110]}\n{r.stdout.strip()[:700]}\n{r.stderr.strip()[-150:]}\n")

# AntiBMPNN runner CLI check
run("cd /home/boltzmann10/agent_sci_boltpro_errors_tools/antibmpnn && env -u PYTHONPATH -u PYTHONHOME /home/boltzmann10/anaconda3/envs/abmpnn_gpu/bin/python Running_AntiBMPNN_run.py --help 2>&1 | head -25")
# check antibmpnn_020 sha
run("sha256sum /home/boltzmann10/agent_sci_boltpro_errors_tools/antibmpnn/antibmpnn_model_weights/antibmpnn_020.pt | cut -c1-20")
run("sha256sum /home/boltzmann10/agent_sci_boltpro_errors_tools/thermompnn/vanilla_model_weights/v_48_020.pt | cut -c1-20")
