import subprocess, os

def run(cmd, t=120):
    e = dict(os.environ); e.pop("PYTHONPATH", None); e.pop("PYTHONHOME", None)
    r = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=t, env=e)
    print(f"$ {cmd[:100]}\n{r.stdout.strip()[:600]}\n{r.stderr.strip()[-200:]}\n")

# ESMFold availability
run("for env in mlfold rl_structure rfantibody protenix_fresh; do echo -n \"$env: \"; env -u PYTHONPATH -u PYTHONHOME /home/boltzmann10/anaconda3/envs/$env/bin/python -c 'import esm; print(\"esm\", esm.__version__)' 2>&1 | tail -1; done")
# esmfold weights cached?
run("ls ~/.cache/torch/hub/checkpoints/ 2>/dev/null | head")
# igfold?
run("for env in rl_igfold mlfold; do echo -n \"$env: \"; env -u PYTHONPATH -u PYTHONHOME /home/boltzmann10/anaconda3/envs/$env/bin/python -c 'import igfold; print(\"igfold ok\")' 2>&1 | tail -1; done")
