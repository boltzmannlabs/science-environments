from sci_tools import terminal
import json
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
plan=json.load(open(f"{ROOT}/.execution/plan_v1.json"))
for s in plan['stages']:
    if s['id'] in ('W1_S4_package','W2_S2_boltz2_prediction','W2_S3_convert_evaluate','W2_S4_package','FINAL_package_and_benchmark_doc'):
        print("="*10, s['id'])
        print("  kind:", s.get('kind'), "outputs:", [o['path'] for o in s.get('outputs',[])])
        print("  required_endpoints:", s.get('required_endpoints',[]))
        print("  depends_on:", s.get('depends_on',[]))
