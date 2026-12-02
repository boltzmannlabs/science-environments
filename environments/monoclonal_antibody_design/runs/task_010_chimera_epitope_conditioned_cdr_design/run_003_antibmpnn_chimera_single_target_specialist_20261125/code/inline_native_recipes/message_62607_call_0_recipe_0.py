from sci_tools import terminal
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
r=terminal(f"""
echo '=== design log full ==='; cat {ROOT}/runs_w1_v2/diffab_design/2q8b_H_L_A/design.log | tail -30
echo '=== completed.json ==='; cat {ROOT}/runs_w1_v2/diffab_design/2q8b_H_L_A/completed.json
echo '=== convert_report keys ==='; /home/boltzmann10/anaconda3/bin/python -c "
import json;d=json.load(open('{ROOT}/runs_w1_v2/convert_report.json'));print('keys',list(d.keys()));print(str(d)[:1000])"
""", timeout=30)
print(r["output"][:3000])
