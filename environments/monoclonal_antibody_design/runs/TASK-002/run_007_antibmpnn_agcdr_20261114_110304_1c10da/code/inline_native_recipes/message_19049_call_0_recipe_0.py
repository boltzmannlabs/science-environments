import sys, json
sys.path.insert(0, '/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_002_pdl1_epitope_targeted_scfv_design/run1_epitope_abgen/code')
from prep_design_inputs import parse_protein, THREE2ONE
pred = parse_protein('eval_agcdr1_cand4_raw/full/boltz_outputs/boltz_results_1/predictions/1/1_model_0.pdb')
scfv = [r for k, r in pred.items() if k[0] == 'B']
seq = ''.join(THREE2ONE[r['resn']] for r in scfv)
want = json.load(open('agcdr1_eval_candidates.json'))[4]['scfv']
print('pred len', len(seq), 'want len', len(want))
diffs = [(i, seq[i], want[i]) for i in range(min(len(seq), len(want))) if seq[i] != want[i]]
print('n diffs:', len(diffs), diffs[:5])
