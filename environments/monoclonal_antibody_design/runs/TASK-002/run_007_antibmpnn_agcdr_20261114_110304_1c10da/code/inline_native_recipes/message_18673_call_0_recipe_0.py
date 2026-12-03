import sys, json
sys.path.insert(0, '/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_002_pdl1_epitope_targeted_scfv_design/run1_epitope_abgen/code')
from prep_design_inputs import parse_protein, THREE2ONE
pred = parse_protein('eval_agcdr1_cand4_raw/full/boltz_outputs/boltz_results_1/predictions/1/1_model_0.pdb')
scfv = [r for k, r in pred.items() if k[0] == 'B']
seq = ''.join(THREE2ONE[r['resn']] for r in scfv)
want = json.load(open('agcdr1_eval_candidates.json'))[4]['scfv']
# check for a single deletion: pred = want with one residue missing?
for dpos in range(len(want)):
    if want[:dpos] + want[dpos+1:] == seq:
        print('pred = want minus residue at', dpos, '(', want[dpos], ')')
        break
else:
    print('not a single deletion')
# where do they first realign?
print('pred[0:25] == want[0:25]:', seq[:25] == want[:25])
print('pred ends:', seq[-20:])
print('want ends:', want[-20:])
