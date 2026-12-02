from sci_tools import terminal
import json
RR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/benchmark_recovery_20261126T050919Z"
r=terminal(f"""
/home/boltzmann10/anaconda3/bin/python - <<'PY'
import json
d=json.load(open('{RR}/research_records/workflow_scientist_task10.json'))
print('keys:',list(d.keys()))
print('worker:',d.get('worker'),'run_id:',d.get('run_id'),'native_run_id:',d.get('native_run_id'))
print('findings:',len(d.get('findings',[])))
PY
echo '=== scratch urls exist? ==='
ls -la /home/boltzmann10/.sci/cache/scratch/cb_csv.txt /home/boltzmann10/.sci/cache/scratch/cb_paper.txt 2>&1
echo '=== leaderboard source in original research ==='
find /home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/research -name '*leaderboard*' -o -name '*.csv' | head -15
""", timeout=30)
print(r["output"][:2500])
