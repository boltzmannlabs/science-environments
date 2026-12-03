#!/usr/bin/env python3
"""WF1: ThermoMPNN single-site scan of all 659 EGFR/cetuximab interface substitutions.

Label-free. Reads only scoring_panel.json + numbering_map_anarci.json.
Writes raw per-variant predicted ddG to results/.../raw/ with a sha256 receipt.
"""
import json
import os
import sys
import hashlib
from datetime import datetime, timezone

import torch

THERMO = '/home/boltzmann10/enzyme-candidate-tests-LZgZyQ/thermo'
sys.path.insert(0, THERMO)
from thermompnn.ssm_utils import get_config, get_model, load_pdb
from v2_ssm import run_single_ssm

ROOT = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_023_abagym_antibody_interface_mutation_scoring/run_001_subagent_20261129T105945Z"
IN = os.path.join(ROOT, "src/task_023_abagym_antibody_interface_mutation_scoring/run_001_subagent_20261129T105945Z/inputs")
PDB = os.path.join(IN, "prepared_structure/DMS_big_table_PDB_files/Cetuximab_1yy9.pdb")
RAW = os.path.join(ROOT, "results/task_023_abagym_antibody_interface_mutation_scoring/run_001_subagent_20261129T105945Z/raw")
AA = "ACDEFGHIKLMNPQRSTVWY"

def sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(65536), b''): h.update(b)
    return h.hexdigest()

def main():
    panel = json.load(open(os.path.join(IN, 'scoring_panel.json')))
    nmap = json.load(open(os.path.join(IN, 'numbering_map_anarci.json')))
    torch.manual_seed(20261129)
    cfg = get_config('single')
    model = get_model('single', cfg)
    pdb_data = load_pdb(PDB, ['H', 'L', 'A'])
    # chain order H, L, A; global index = offset + (resseq - first_resseq)
    offsets = {}
    pos = 0
    for ch in ['H','L','A']:
        offsets[ch] = pos
        pos += len(pdb_data[f'resn_list_{ch}'])
    ddg, S = run_single_ssm(pdb_data, cfg, model)
    ddg = ddg.detach().cpu().numpy()
    scores, failures = {}, []
    for r in panel['panel']:
        mut = nmap['per_mutant'].get(r['mut_name'])
        if not mut or mut['aa'] != r['wildtype']:
            failures.append({'mut_name':r['mut_name'],'reason':'parent mapping failed'}); continue
        ch, resseq = mut['pdb_chain'], mut['pdb_resseq']
        resn_list = pdb_data[f'resn_list_{ch}']
        try:
            local_idx = resn_list.index(str(resseq))
        except ValueError:
            failures.append({'mut_name':r['mut_name'],'reason':'residue missing in structure'}); continue
        gi = offsets[ch] + local_idx
        if r['mutation'] not in AA:
            failures.append({'mut_name':r['mut_name'],'reason':'nonstandard mutant AA'}); continue
        scores[r['mut_name']] = {
            'mut_name':r['mut_name'], 'chain':ch, 'pdb_resseq':resseq,
            'wildtype':r['wildtype'], 'mutation':r['mutation'],
            'predicted_ddg_kcal_per_mol': float(ddg[gi, AA.index(r['mutation'])]),
        }
    result = {
        'workflow_id':'WF1_thermompnn_stability',
        'tool':'ThermoMPNN single-site saturation (v2_ssm.py run_single_ssm)',
        'weights':os.path.join(THERMO,'model_weights/ThermoMPNN-ens1.ckpt'),
        'structure':os.path.relpath(PDB,ROOT),
        'structure_sha256':sha256(PDB),
        'panel_sha256':sha256(os.path.join(IN,'scoring_panel.json')),
        'numbering_map_sha256':sha256(os.path.join(IN,'numbering_map_anarci.json')),
        'device':'cuda' if torch.cuda.is_available() else 'cpu',
        'generated_at_utc':datetime.now(timezone.utc).isoformat(timespec='seconds'),
        'n_requested':len(panel['panel']), 'n_scored':len(scores), 'n_failed':len(failures),
        'score_direction':'lower ddG = more stabilizing/binding-retaining; higher = more disruptive',
        'scores':scores, 'failures':failures,
    }
    out = os.path.join(RAW, 'WF1_thermompnn_scores.json')
    json.dump(result, open(out,'w'), indent=2)
    print(json.dumps({'out':out,'sha256':sha256(out),'n_scored':len(scores),'n_failed':len(failures)}), flush=True)

if __name__=='__main__':
    main()
