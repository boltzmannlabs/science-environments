#!/usr/bin/env python3
"""Generate the four IgDesign YAML configs for task_012 (v2 outputs)."""
import json
from pathlib import Path
ROOT = Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_012_acvr2b_igdesign_cdr_redesign')
REPO = '/home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign'
CKPT_LM = f'{REPO}/ckpts/igdesign_acvr2b_holdout.ckpt'
CKPT_PM = f'{REPO}/ckpts/igmpnn_acvr2b_holdout.ckpt'
PDB = str(ROOT/'inputs/5ngv.pdb')

MASKS = {'hcdr1': list(range(24, 32)), 'hcdr2': list(range(49, 57)), 'hcdr3': list(range(95, 103))}
K100 = {'lmdesign_num_decoding_orders': 10, 'lmdesign_num_pmpnn_seqs': 10, 'lmdesign_num_lm_seqs': 1}
K1 = {'lmdesign_num_decoding_orders': 1, 'lmdesign_num_pmpnn_seqs': 1, 'lmdesign_num_lm_seqs': 1}

def cfg(region_order, knobs, save):
    c = {
        'structure_path': PDB,
        'lmdesign_checkpoint': CKPT_LM,
        'pmpnn_checkpoint': CKPT_PM,
        'save_path': save,
        'region_order': region_order,
        'independent_loss': True,
        'condition_on_light_chain': True,
        'condition_on_antigen': True,
        'predict_light_chain': False,
        'batch_size': 1,
        'num_batches': 1,
        'random_seed': 0,
        'epitope_idxs_or_all': 'all',
        'antigen_chain_id': 'A',
        'heavy_chain_id': 'H',
        'light_chain_id': 'L',
        'regions': {r: {'positions': MASKS[r], 'chain': 'heavy'} for r in region_order},
    }
    c.update(knobs)
    c['lmdesign_pmpnn_logit_temperature'] = 0.5
    c['lmdesign_output_logit_temperature'] = 0.5
    return c

RAW = ROOT/'acvr2b_results/raw'
RAW.mkdir(parents=True, exist_ok=True)
cfgs = {
    'hcdr3_1shot_v2.yaml': cfg(['hcdr3'], K1, str(RAW/'hcdr3_igdesign_1shot_v2.csv')),
    'hcdr3_100_v2.yaml': cfg(['hcdr3'], K100, str(RAW/'hcdr3_igdesign_100_v2.csv')),
    'hcdr123_1shot_v2.yaml': cfg(['hcdr1', 'hcdr2', 'hcdr3'], K1, str(RAW/'hcdr123_igdesign_1shot_v2.csv')),
    'hcdr123_100_v2.yaml': cfg(['hcdr1', 'hcdr2', 'hcdr3'], K100, str(RAW/'hcdr123_igdesign_100_v2.csv')),
}
import yaml
for name, c in cfgs.items():
    (ROOT/'code'/name).write_text(yaml.safe_dump(c, sort_keys=False))
    print('wrote', name)
