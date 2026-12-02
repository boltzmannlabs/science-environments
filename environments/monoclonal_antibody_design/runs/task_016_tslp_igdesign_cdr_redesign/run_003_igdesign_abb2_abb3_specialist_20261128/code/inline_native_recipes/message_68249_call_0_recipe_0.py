p='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/code/build_shortlist.py'
s=open(p).read()
s=s.replace("outprefix=f'{scope_name}_{ver}'","outprefix=f'{scope_name}_samples_{ver}'")
s=s.replace("sp=f'{RUN}/raw/{outprefix}_samples.csv'","sp=f'{RUN}/raw/{outprefix}.csv'")
s=s.replace("aar=json.loads((RUN/f'raw/{outprefix}_aar.json').read_text())","aar=json.loads((RUN/f'raw/{scope_name}_aar_{ver}.json').read_text())")
open(p,'w').write(s)
