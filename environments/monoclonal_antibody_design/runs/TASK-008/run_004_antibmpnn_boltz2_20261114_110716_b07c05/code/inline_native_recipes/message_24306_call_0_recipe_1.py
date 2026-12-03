import yaml
for r in ('run_001','run_002','run_003'):
    p=f'/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_008_egfr_scfv_design/{r}/run.yaml'
    d=yaml.safe_load(open(p))
    print(r,'OK | lane =',repr(d['lane']),'| sci sha present:',bool(d['scientific_record'].get('sha256')))
