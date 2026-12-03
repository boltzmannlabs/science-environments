import sys, json, csv
sys.path.insert(0, '/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_002_pdlv_design/code' if False else '/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_002_pdl1_epitope_targeted_scfv_design/run1_epitope_abgen/code')
from prep_design_inputs import parse_protein, THREE2ONE
pred = parse_protein('eval_agcdr1_cand4_raw/full/boltz_outputs/boltz_results_1/predictions/1/1_model_0.pdb')
scfv = [r for k, r in pred.items() if k[0] == 'B']
seq = ''.join(THREE2ONE[r['resn']] for r in scfv)
rows = list(csv.DictReader(open('agcdr1_bmpnn_raw/extracted/antibmpnn_results.csv')))
LINK='AGGGGSGGGGSGGGS'
for i, r in enumerate(rows):
    if r['heavy_chain']+LINK+r['light_chain'] == seq:
        print('prediction cand4 == CSV row', i, '| H3:', r['heavy_chain'][96:109], '| L3:', r['light_chain'][88:97])
        break
else:
    print('matches no CSV row exactly; closest is partial — needs care')
