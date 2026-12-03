p='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/code/canonicalize_outputs.py'
s=open(p).read()
s=s.replace("declared=[Path(o['path']).relative_to(RUN) for o in json.loads(spec)['outputs']]","declared=[(RUN/o['path']).relative_to(RUN) for o in json.loads(spec)['outputs']]")
open(p,'w').write(s)
