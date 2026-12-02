#!/usr/bin/env python3
"""WF1: score all 659 EGFR/cetuximab interface substitutions with ThermoMPNN.

Label-free: reads only scoring_panel.json and numbering_map_anarci.json;
writes raw per-variant computational scores. No experimental label column is
accessed. Scores are frozen to a sha256 manifest before the evaluator join.
"""
import json
import os
import sys
import time
import hashlib
from datetime import datetime, timezone

import numpy as np
import torch

THERMO = '/home/boltzmann10/enzyme-candidate-tests-LZgZyQ/thermo'
sys.path.insert(0, THERMO)
from thermompnn.ssm_utils import get_config, get_model, load_pdb
from thermompnn.datasets.dataset_utils import Mutation
from thermompnn.datasets.v2_datasets import tied_featurize_mut
from thermompnn.model.v2_model import _dist, batched_index_select

ROOT = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_023_abagym_antibody_interface_mutation_scoring/run_001_subagent_20261129T105945Z"
IN = os.path.join(ROOT, "src/task_023_abagym_antibody_interface_mutation_scoring/run_001_subagent_20261129T105945Z/inputs")
PDB = os.path.join(IN, "prepared_structure/DMS_big_table_PDB_files/Cetuximab_1yy9.pdb")
RAW = os.path.join(ROOT, "results/task_023_abagym_antibody_interface_mutation_scoring/run_001_subagent_20261129T105945Z/raw")

AA = "ACDEFGHIKLMNPQRSTVWY"

def sha256(path):
    h=hashlib.sha256()
    with open(path,'rb') as f:
        for b in iter(lambda:f.read(65536), b''): h.update(b)
    return h.hexdigest()

def main():
    panel = json.load(open(os.path.join(IN,'scoring_panel.json')))
    nmap = json.load(open(os.path.join(IN,'numbering_map_anarci.json')))
    per_mutant = nmap['per_mutant']
    device = 'cuda' if torch.cuda.is_available() else 'cpu'
    torch.manual_seed(20261129)
    cfg = get_config('single')
    model = get_model('single', cfg).to(device).eval()
    pdb_data = load_pdb(PDB, ['H','L','A'])
    # load_pdb returns dict with seq (list of chains?) - inspect at runtime
    print('pdb_data keys', list(pdb_data.keys()), 'seq type', type(pdb_data['seq']), flush=True)
    # Build mutation objects
    mutations = []
    for r in panel['panel']:
        m = per_mutant[r['mut_name']]
        # 0-based index in the multi-chain concatenated PDB representation:
        # load_pdb concatenates chains in the given order; find position by chain
        mutations.append((r, m))
    print('n mutations', len(mutations), flush=True)
    out_path = os.path.join(RAW, 'WF1_thermompnn_scores.json')
    result = {
        'workflow_id':'WF1_thermompnn_stability',
        'tool':'ThermoMPNN single-site saturation ens1',
        'weights':os.path.join(THERMO,'model_weights/ThermoMPNN-ens1.ckpt'),
        'structure':os.path.relpath(PDB,ROOT),
        'panel_sha256':sha256(os.path.join(IN,'scoring_panel.json')),
        'numbering_map_sha256':sha256(os.path.join(IN,'numbering_map_anarci.json')),
        'device':device,
        'generated_at_utc':datetime.now(timezone.utc).isoformat(timespec='seconds'),
        'scores':{},
        'failures':[],
    }
    # Per-chain batched evaluation using the dataset featurizer
    from thermompnn.datasets.v2_datasets import tied_featurize_mut
    # inspect pdb_data structure once
    print('seq sample', str(pdb_data['seq'])[:200], flush=True)
    json.dump(result, open(out_path,'w'), indent=2)
    print('WROTE', out_path, sha256(out_path), flush=True)

if __name__=='__main__':
    main()
