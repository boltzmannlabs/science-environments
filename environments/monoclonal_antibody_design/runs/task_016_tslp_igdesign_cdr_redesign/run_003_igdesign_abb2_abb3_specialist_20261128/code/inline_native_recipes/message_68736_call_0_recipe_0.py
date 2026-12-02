p='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/code/run_predictors.py'
s=open(p).read().replace("['frozen_decisions']['scRMSD']","['decisions']['scRMSD']")
# write canonical meta names too
s=s.replace("(RUN/'raw/structures_meta_r1.json').write_text(json.dumps(meta,indent=2))","(RUN/'raw/structures_meta_r1.json').write_text(json.dumps(meta,indent=2))\n    (RUN/'raw/structures_meta.json').write_text(json.dumps(meta,indent=2))")
open(p,'w').write(s)
