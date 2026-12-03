import subprocess, json
cmd=["python3","/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/native_campaign/controller.py",
     "--config","/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_6_12_20261124T111609Z/task9_subagent/controller.json","--read-only"]
r=subprocess.run(cmd,capture_output=True,text=True,timeout=120)
print("rc",r.returncode)
print(r.stdout[:6000])
print("STDERR",r.stderr[:2000])
