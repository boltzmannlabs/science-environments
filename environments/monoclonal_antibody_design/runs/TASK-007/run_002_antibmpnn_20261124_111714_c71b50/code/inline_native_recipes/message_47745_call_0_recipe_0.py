import subprocess

def run(cmd, t=120):
    r = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=t)
    print(f"$ {cmd}\n{r.stdout.strip()[:1200]}\n{r.stderr.strip()[:400]}\n")

# task_005 AntiBMPNN execution mode
run("grep -rn -i 'antibmpnn' /home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_005_gal3bp_glycan_aware_interface_refinement/run_001_antibmpnn_interface_refinement/workflow.md | head -10")
# local antibmpnn repos?
run("ls /home/boltzmann10/agent_sci_boltpro_errors_tools/ 2>/dev/null | head -20")
run("find /home/boltzmann10 -maxdepth 2 -iname '*antibmpnn*' -o -maxdepth 2 -iname '*anti_bmpnn*' 2>/dev/null | head")
