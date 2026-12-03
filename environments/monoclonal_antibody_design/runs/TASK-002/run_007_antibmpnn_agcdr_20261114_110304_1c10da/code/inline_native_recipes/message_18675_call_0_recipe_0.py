import sys, json
sys.path.insert(0, '/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_002_pdl1_epitope_targeted_scfv_design/run1_epitope_abgen/code')
from prep_design_inputs import parse_protein, THREE2ONE
pred = parse_protein('eval_agcdr1_cand4_raw/full/boltz_outputs/boltz_results_1/predictions/1/1_model_0.pdb')
scfv = [r for k, r in pred.items() if k[0] == 'B']
seq = ''.join(THREE2ONE[r['resn']] for r in scfv)
want = json.load(open('agcdr1_eval_candidates.json'))[4]['scfv']
# align: find diff start, then check if pred has insertion/deletion
i = 0
while i < min(len(seq), len(want)) and seq[i] == want[i]:
    i += 1
print('first diff at', i, 'pred', seq[i-5:i+8], 'want', want[i-5:i+8])
# try: want with one deletion at various positions after i
for d in range(max(0,i-5), len(want)):
    if want[:d] + want[d+1:] == seq:
        print('MATCH: pred = want minus', want[d], 'at pos', d); break
else:
    # try insertion
    for ins in range(max(0,i-5), len(seq)):
        for aa in 'ACDEFGHIKLMNPQRSTVWY':
            if want[:ins] + aa + want[ins:] == seq:
                print('MATCH: pred = want plus', aa, 'inserted at', ins); break
        else:
            continue
        break
    else:
        print('complex diff; lengths', len(seq), len(want))
        # region diff
        j = len(seq)-1; k = len(want)-1
        while seq[j] == want[k]: j -= 1; k -= 1
        print('diff region pred', seq[max(0,i-3):j+4])
        print('diff region want', want[max(0,i-3):k+4])
