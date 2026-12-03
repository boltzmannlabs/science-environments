import json
REF = json.load(open('/home/boltzmann10/science-environments/environments/antibody_design/results/task_009_trem2_scfv_design/run_001_antibmpnn_matched/trem2_results/metrics.json'))
ref_c = REF.get('reference_control') or {}
print("reference_control boltz2:", json.dumps(ref_c.get('boltz2', {}), indent=1))
refr = REF.get('reference') or {}
print("reference boltz2:", json.dumps(refr.get('boltz2', {}), indent=1))
for k in REF:
    if k not in ('samples','candidates','units_and_definitions','reference_control','reference'):
        print("top-key:", k)
