import subprocess, os

def run(cmd, t=120):
    e = dict(os.environ); e.pop("PYTHONPATH", None); e.pop("PYTHONHOME", None)
    r = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=t, env=e)
    print(f"$ {cmd[:100]}\n{r.stdout.strip()[:900]}\n{r.stderr.strip()[-200:]}\n")

# find the actual runnable proteinmpnn/antibmpnn CLIs in envs
run("ls /home/boltzmann10/agent_sci_boltpro_errors_tools/antibmpnn/example/sample_test_huj3/")
run("cat /home/boltzmann10/agent_sci_boltpro_errors_tools/antibmpnn/example/sample_test_huj3/*.sh 2>/dev/null | head -40")
