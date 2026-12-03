import subprocess, os

def run(cmd, t=120):
    e = dict(os.environ); e.pop("PYTHONPATH", None); e.pop("PYTHONHOME", None)
    r = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=t, env=e)
    print(f"$ {cmd[:110]}\n{r.stdout.strip()[:700]}\n{r.stderr.strip()[-150:]}\n")

# esmfold weights locations
run("find /home/boltzmann10 -maxdepth 4 -name 'esmfold*' 2>/dev/null | head -5")
run("ls ~/.cache/ 2>/dev/null")
# IgFold weights (used in earlier tasks? sibling task_006 might have a parent model already)
run("find /home/boltzmann10/new_agent_scienece_env/antibody_design -iname '*huj3*' -o -iname '*j3*' 2>/dev/null | grep -v task_007 | head")
