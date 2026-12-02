from sci_tools import terminal
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
PY="/home/boltzmann10/anaconda3/envs/struct-filter/bin/python"
r = terminal(f"""
{PY} - <<'PY'
import json
m=json.load(open("{ROOT}/prep/mapping_tables.json"))
k='2q8b_H_L_A'
print('keys:', list(m[k].keys()))
for kk,v in m[k].items():
    print(' ',kk, type(v).__name__, str(v)[:160])
PY
""", timeout=30)
print(r["output"][:3000])
