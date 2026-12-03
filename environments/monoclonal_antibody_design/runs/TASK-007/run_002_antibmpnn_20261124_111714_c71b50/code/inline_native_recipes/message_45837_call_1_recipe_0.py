import subprocess

def run(cmd, t=120):
    r = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=t)
    print(f"$ {cmd}\n{r.stdout.strip()}\n{r.stderr.strip()}\n")

run("ls /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/")
run("/home/boltzmann10/anaconda3/bin/python /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --help")
run("nvidia-smi --query-compute-apps=pid,process_name,used_memory --format=csv")
run("ps -eo pid,etime,cmd --sort=-etime | grep -Ei 'proteinmpnn|antibmpnn|boltz|diffab|igdesign|task_00[6-9]|task_01[0-2]' | grep -v grep | head -30")
