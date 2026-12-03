import json
base="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_009_trem2_scfv_design/"
for run in ["run_001_antibmpnn_matched","run_002_igdesign_local"]:
    p=base+run+"/inputs/execution_records/full_config.json"
    d=json.load(open(p))
    s=json.dumps(d,indent=1)
    print("="*20,run)
    print(s[:4500])
