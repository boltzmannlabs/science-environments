from sci_tools import terminal
BASE="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
print(terminal(f"grep -rn 'esmfold\\|ESMFold\\|esm.pretrained' {BASE}/src/task_013_c5_igdesign_cdr_redesign/run_001_antibmpnn_matched/code/ | head -30; echo '---'; python3 -c \"import json; d=json.load(open('{BASE}/results/task_013_c5_igdesign_cdr_redesign/run_001_antibmpnn_matched/run.json')); print(list(d.keys())); print(json.dumps(d.get('tool_details',{}),indent=1)[:2000])\"")["output"])
