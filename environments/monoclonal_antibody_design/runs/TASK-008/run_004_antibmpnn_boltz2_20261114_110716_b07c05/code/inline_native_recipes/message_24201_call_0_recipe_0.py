import json
r=json.load(open('/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_008_egfr_scfv_design/run_002/inputs/execution_records/raw/epitope_local_v2/original_gates_validation_v2.json'))
print('G-A:',r['gates']['G-A_input_binding'])
print('G-B:',r['gates']['G-B_epitope_retention'])
for e in r['samples']:
    print(e['sample'].split('_v2_')[1][:11], '| fw H/L:', e.get('H_framework_ca_rmsd_A'), e.get('L_framework_ca_rmsd_A'),
          '| UNK-in-CDR:', e['UNK_only_in_CDR_windows'], '| clash:', e.get('min_cdr_antigen_dist_A'), '| pass:', e['sample_gate_pass'])
    for c,v in e['CA_connectivity'].items():
        print(f"   {c}: bonds={v['n_bonds']} bad={v['out_of_range']} min/max={v['min']}/{v['max']}")
print('ALL:', r['ALL_ORIGINAL_GATES_PASS'])
