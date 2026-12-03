import subprocess, os

def run(cmd, t=120):
    e = dict(os.environ); e.pop("PYTHONPATH", None); e.pop("PYTHONHOME", None)
    r = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=t, env=e)
    print(f"$ {cmd[:110]}\n{r.stdout.strip()[:1000]}\n")

# How does the benchmark comparison.md say the prior run executed? find prior run docs for task_007
run("grep -rn -i 'proteinmpnn\\|antibmpnn' /home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/benchmark/monoclonal_antibody_design/task_007_huj3_gp120_fixed_framework_design/*.md 2>/dev/null | head")
# what environments hold runnable protein_mpnn_run.py
run("find /home/boltzmann10 -maxdepth 4 -name 'protein_mpnn_run.py' 2>/dev/null")
run("ls /home/boltzmann10/feb_work/ProteinMPNN/model_weights/ /home/boltzmann10/agent_sci_boltpro_errors_tools/antibmpnn/inputs/ 2>/dev/null | head -20")
