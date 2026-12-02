import subprocess, os
RUN="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
env={k:v for k,v in os.environ.items() if k not in ("PYTHONPATH","PYTHONHOME","VIRTUAL_ENV")}
env["PATH"]="/home/boltzmann10/anaconda3/bin:"+env.get("PATH","")
cmd=["/home/boltzmann10/anaconda3/bin/python",
 "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/skills/monoclonal-research-handoffs/scripts/verify_handoff.py",
 RUN+"/execution/reaffirmation_return_payload.json","--task-root",RUN,
 "--task-id","task_013_c5_igdesign_cdr_redesign","--run-id","run_001_subagent_20261128T051639Z",
 "--phase","research","--operational","--expected-workers","antigen-researcher-v2"]
r=subprocess.run(cmd,capture_output=True,text=True,env=env)
print("EXIT",r.returncode); print("STDOUT",r.stdout[-2500:]); print("STDERR",r.stderr[-1500:])
