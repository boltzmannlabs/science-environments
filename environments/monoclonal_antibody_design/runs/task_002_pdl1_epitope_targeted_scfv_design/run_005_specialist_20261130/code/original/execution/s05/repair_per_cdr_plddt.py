#!/usr/bin/env python3
"""Repair t2r4-ev-010: compute per-CDR pLDDT from the retained Boltz-2 plddt npz arrays.

Residue layout: concatenated chains in order A(115)+B(120)+C(107) = 342.
CDR windows (chain-local 1-based): H1 26-33, H2 51-58, H3 97-109 (chain B);
L1 27-32, L2 50-55, L3 89-97 (chain C).
Writes execution/S05/per_cdr_plddt.json (additive erratum; originals retained).
"""
import json
import numpy as np
from pathlib import Path

ROOT = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task2_subagent')
WINS = {'H1': ('B', 26, 33), 'H2': ('B', 51, 58), 'H3': ('B', 97, 109),
        'L1': ('C', 27, 32), 'L2': ('C', 50, 55), 'L3': ('C', 89, 97)}
OFF = {'A': 0, 'B': 115, 'C': 235}

def main():
    man = json.load(open(ROOT / 'execution/S04R/input_manifest.json'))
    out = {}
    for c in man['candidates']:
        cid = c['name']
        p = (ROOT / f'execution/S04R/out/{cid}/boltz_results_{cid}/predictions/{cid}/plddt_{cid}_model_0.npz')
        arr = np.load(p)['plddt']
        assert arr.shape == (342,), (cid, arr.shape)
        per = {}
        for w, (ch, lo, hi) in WINS.items():
            seg = arr[OFF[ch] + lo - 1: OFF[ch] + hi]
            per[w] = round(float(seg.mean()), 4)
        out[cid] = per
    payload = {
        'purpose': 'per-CDR pLDDT reduction from retained Boltz-2 plddt arrays (repair of t2r4-ev-010; additive erratum)',
        'layout': 'concatenated A(115)+B(120)+C(107)=342; chain-local 1-based windows',
        'cdR_windows': {w: f'{ch} {lo}-{hi}' for w, (ch, lo, hi) in WINS.items()},
        'per_cdr_plddt': out,
    }
    json.dump(payload, open(ROOT / 'execution/S05/per_cdr_plddt.json', 'w'), indent=1)
    for cid in ['t002r4_diffab_11', 't002r4_diffab_00']:
        print(cid, out[cid])

if __name__ == '__main__':
    main()
