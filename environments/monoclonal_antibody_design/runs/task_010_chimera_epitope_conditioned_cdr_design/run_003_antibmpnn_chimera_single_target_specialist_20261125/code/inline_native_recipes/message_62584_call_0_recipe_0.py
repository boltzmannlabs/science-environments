from sci_tools import terminal
r=terminal("""
echo '=== workflow scientist plan/findings ==='
/home/boltzmann10/anaconda3/bin/python - <<'PY'
import json
p='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/benchmark_recovery_20261126T050919Z/research_records/workflow_scientist_task10.json'
d=json.load(open(p))
print('next_action:',str(d.get('next_action'))[:2000])
PY
echo '=== freeze manifest original ==='
head -c 1500 /home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/prep/freeze_manifest.json
""", timeout=30)
print(r["output"][:4000])
