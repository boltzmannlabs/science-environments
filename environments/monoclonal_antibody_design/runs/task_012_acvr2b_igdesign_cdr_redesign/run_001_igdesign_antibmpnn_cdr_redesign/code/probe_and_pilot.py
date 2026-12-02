#!/usr/bin/env python
"""SN1: IgDesign qualification for task_012.

1. Verify conda env + igdesign import path.
2. Derive the n=100 sample-knob mapping from inference_utils.lmdesign_sample source
   (num_decoding_orders x num_pmpnn_seqs x num_lm_seqs) and record it.
3. Compute sha256 of both checkpoints.
4. Verify mask placement on the dataset-visible chain H sequence.
Output: run-artifacts/sn1_qualification_v2.json
"""
import hashlib, importlib.util, json, subprocess, sys
from pathlib import Path

ROOT = Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_012_acvr2b_igdesign_cdr_redesign')
REPO = '/home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign'
OUT = ROOT / 'run-artifacts/sn1_qualification_v2.json'
sys.path.insert(0, REPO + '/src'); sys.path.insert(0, REPO)

report = {'stage': 'SN1_igdesign_qualification_v2'}

# 1) env + import
import igdesign  # noqa
import igdesign.inference_utils as iu
spec = importlib.util.find_spec('igdesign')
report['igdesign_module'] = spec.origin
report['torch'] = subprocess.run([sys.executable, '-c', 'import torch;print(torch.__version__, torch.cuda.is_available())'],
                                 capture_output=True, text=True).stdout.strip()

# 2) knob mapping from source (verified above in session; re-derive programmatically)
src = Path(iu.__file__).read_text()
assert 'NUM_DECODING_ORDERS = cfg["lmdesign_num_decoding_orders"]' in src
assert 'NUM_PMPNN_SEQS = cfg["lmdesign_num_pmpnn_seqs"]' in src
assert 'NUM_LM_SEQS = cfg["lmdesign_num_lm_seqs"]' in src
assert 'for decoding_order_idx in range(NUM_DECODING_ORDERS)' in src
assert '.sample((NUM_PMPNN_SEQS,))' in src
assert '.sample((NUM_LM_SEQS,))' in src
assert 'all_seqs = torch.stack(all_seqs)' in src
report['knob_mapping'] = {
    'formula': 'n_samples = lmdesign_num_decoding_orders * lmdesign_num_pmpnn_seqs * lmdesign_num_lm_seqs',
    'for_100': {'lmdesign_num_decoding_orders': 10, 'lmdesign_num_pmpnn_seqs': 10, 'lmdesign_num_lm_seqs': 1},
    'for_1shot': {'lmdesign_num_decoding_orders': 1, 'lmdesign_num_pmpnn_seqs': 1, 'lmdesign_num_lm_seqs': 1},
    'derivation': 'lmdesign_sample(): outer loop over NUM_DECODING_ORDERS; per order NUM_PMPNN_SEQS pmpnn draws; per pmpnn seq NUM_LM_SEQS lm draws; all stacked. Source-pattern assertions passed.',
    'sibling_convention_match': 'task_015 hcdr3_100.yaml used 10/10/1 == 100 rows; task_013 workflow recorded 101 samples for 1shot+100.',
}

# 3) ckpt hashes
def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 24), b''):
            h.update(chunk)
    return h.hexdigest()
report['ckpt_sha256'] = {
    'igdesign_acvr2b_holdout.ckpt': sha(f'{REPO}/ckpts/igdesign_acvr2b_holdout.ckpt'),
    'igmpnn_acvr2b_holdout.ckpt': sha(f'{REPO}/ckpts/igmpnn_acvr2b_holdout.ckpt'),
}

# 4) mask verification on dataset-visible chain H
T2O = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I',
       'LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
res = {}
for line in open(ROOT/'inputs/5ngv.pdb'):
    if line.startswith('ATOM') and line[21] == 'H':
        rn = line[17:20].strip()
        if rn in T2O:
            res[line[22:27]] = T2O[rn]
keys = sorted(res, key=lambda k: (int(k[:4]), k[4]))
vh = ''.join(res[k] for k in keys)
masks = {'hcdr1': (24, 31, 'GYTFTSSY'), 'hcdr2': (49, 56, 'INPVSGST'), 'hcdr3': (95, 102, 'ARGGWFDY')}
ok = {m: (vh[a:b+1] == exp) for m, (a, b, exp) in masks.items()}
report['mask_verification'] = {'chain_H_len': len(vh), 'masks_ok': ok,
                               'vh_atom_seq': vh}
assert all(ok.values()), ok

# 5) GPU present
import torch
report['cuda_device'] = torch.cuda.get_device_name(0) if torch.cuda.is_available() else None
OUT.write_text(json.dumps(report, indent=1))
print(json.dumps({'knob_mapping_ok': True, 'masks_ok': ok,
                  'ckpt_hashes': {k: v[:12] for k, v in report['ckpt_sha256'].items()},
                  'cuda': report['cuda_device']}))
