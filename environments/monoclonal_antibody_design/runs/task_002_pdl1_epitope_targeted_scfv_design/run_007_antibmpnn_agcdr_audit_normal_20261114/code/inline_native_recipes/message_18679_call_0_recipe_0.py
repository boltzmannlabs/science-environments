import sys, json, csv
sys.path.insert(0, '/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_002_pdl1_epitope_targeted_scfv_design/run1_epitope_abgen/code')
from prep_design_inputs import parse_protein, THREE2ONE
pred = parse_protein('eval_agcdr1_cand4_raw/full/boltz_outputs/boltz_results_1/predictions/1/1_model_0.pdb')
scfv = [r for k, r in pred.items() if k[0] == 'B']
seq = ''.join(THREE2ONE[r['resn']] for r in scfv)
rows = list(csv.DictReader(open('agcdr1_bmpnn_raw/extracted/antibmpnn_results.csv')))
LINK='AGGGGSGGGGSGGGS'
# cand4 as I typed it in the submission: reconstruct from experiment_name in result.json
res = json.load(open('eval_agcdr1_cand4_raw/result.json'))
print('experiment:', res.get('experiment_name') or res.get('OutputData',{}).get('datainfo',{}))
# The submitted sequence for job 6af88fa49850a93adf67da68 (cand4) was what I typed. Compare pred vs each CSV row by identity fraction
for i, r in enumerate(rows):
    full = r['heavy_chain']+LINK+r['light_chain']
    same = sum(a==b for a,b in zip(seq, full)) / max(len(seq), len(full))
    print(f'row {i}: identity {same:.3f}')
print('cand4 pred H1:', seq[25:33], ' H2:', seq[50:58], ' H3:', seq[96:109])
print('CSV row4 H1:', rows[4]['heavy_chain'][25:33], ' H2:', rows[4]['heavy_chain'][50:58], ' H3:', rows[4]['heavy_chain'][96:109])
