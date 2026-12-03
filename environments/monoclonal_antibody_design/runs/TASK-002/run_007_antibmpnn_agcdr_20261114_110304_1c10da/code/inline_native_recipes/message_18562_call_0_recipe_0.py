import sys, json
sys.path.insert(0, '/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_002_pdl1_epitope_targeted_scfv_design/run1_epitope_abgen/code')
from prep_design_inputs import parse_protein, THREE2ONE
pred = parse_protein('eval_cand0_raw/full/boltz_outputs/boltz_results_1/predictions/1/1_model_0.pdb')
scfv = [r for k, r in pred.items() if k[0] == 'B']
seq = ''.join(THREE2ONE[r['resn']] for r in scfv)
want = json.load(open('eval_candidates.json'))[0]['scfv']
print('pred len', len(seq), 'want len', len(want))
for i in range(min(len(seq), len(want))):
    if seq[i] != want[i]:
        print('first diff at', i); print('pred:', seq[max(0,i-8):i+12]); print('want:', want[max(0,i-8):i+12]); break
