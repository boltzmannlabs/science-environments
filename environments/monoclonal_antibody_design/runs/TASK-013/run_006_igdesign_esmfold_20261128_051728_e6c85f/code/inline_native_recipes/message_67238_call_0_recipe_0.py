from sci_tools import terminal
BASE="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
print(terminal(f"""
echo '=== prior esmfold inputs/commands ==='
find {BASE}/src/task_013_c5_igdesign_cdr_redesign/run_001_antibmpnn_matched/inputs/submitted_requests -maxdepth 2 -type f | grep -i esm | sed -n '1,20p'
grep -rl 'esmfold' {BASE}/src/task_013_c5_igdesign_cdr_redesign/run_001_antibmpnn_matched/code {BASE}/results/task_013_c5_igdesign_cdr_redesign/run_001_antibmpnn_matched 2>/dev/null | head -10
echo '=== run.json esmfold details ==='
python3 -c "import json; d=json.load(open('{BASE}/results/task_013_c5_igdesign_cdr_redesign/run_001_antibmpnn_matched/run.json')); print(json.dumps([r for r in d.get('records',[]) if 'esm' in str(r).lower()][:3],indent=1)[:3000])"
""")["output"])
