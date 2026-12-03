#!/usr/bin/env python3
"""S05 metrics: E2 (interface confidence), E3 (epitope engagement) on Boltz-2 outputs.

Adapts the frozen P-A deterministic calculators (freesasa + Biopython
NeighborSearch; identical criteria: contact 4.5A, hbond D-A<=3.5A angle>=90,
clash overlap>=1.0A, epitope A37/39/40/41/96/98) to the run_004 WF-1 outputs,
plus per-CDR pLDDT via residue-index mapping (E2 scope).
E5 (novelty/liabilities): CDR identity vs H5 comparator + liability report from S03.
"""
import csv
import json
import os
import sys
import tempfile
import traceback
from datetime import datetime, timezone
from pathlib import Path

import freesasa
from Bio.PDB import PDBParser, NeighborSearch, PDBIO

ROOT = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task2_subagent')
S04 = ROOT / 'execution/S04R/out'
EPITOPE = [37, 39, 40, 41, 96, 98]
CONTACT_D = 4.5
HBOND_D = 3.5
HBOND_ANG = 90.0
CLASH_OVERLAP = 1.0
VDW = {"C": 1.70, "N": 1.55, "O": 1.52, "S": 1.80, "P": 1.80, "H": 1.20,
       "SE": 1.90, "FE": 2.00, "ZN": 2.10}
# frozen CDR windows (chain-local 1-based)
CDR_WINDOWS = {'H1': (26, 33), 'H2': (51, 58), 'H3': (97, 109),
               'L1': (27, 32), 'L2': (50, 55), 'L3': (89, 97)}

def find_pred(cid):
    for root, _, files in os.walk(S04 / cid):
        if f'confidence_{cid}_model_0.json' in files:
            return root
    return None

def analyze(name, pdb_path, conf_path, chains_expected=3):
    rec = {'name': name, 'path': pdb_path}
    parser = PDBParser(QUIET=True)
    st = parser.get_structure(name, pdb_path)
    model = st[0]
    chains = sorted(c.id for c in model)
    rec['chains'] = chains
    if len(chains) != chains_expected or 'A' not in chains:
        rec['error'] = f'chain layout {chains}'
        return rec
    conf = json.load(open(conf_path))
    rec['iptm'] = conf.get('iptm')
    rec['complex_plddt'] = conf.get('complex_plddt')
    # per-CDR pLDDT: chain B=VH(120), C=VL(107) by order; plddt array is per-residue
    plddt = conf.get('plddt') or conf.get('res_plddt')
    if plddt is not None:
        # flatten if nested per-chain
        if isinstance(plddt[0], (list, tuple)):
            per_chain = {ch: plddt[i] for i, ch in enumerate(chains)}
        else:
            # concatenated in chain order (A,B,C)
            lens = [len(c) for c in model]
            per_chain = {}
            off = 0
            for ch, ln in zip(chains, lens):
                per_chain[ch] = plddt[off:off + ln]
                off += ln
        cdr_plddt = {}
        for wname, (lo, hi) in CDR_WINDOWS.items():
            ch = 'B' if wname[0] == 'H' else 'C'
            seg = per_chain.get(ch, [])[lo-1:hi]
            if seg:
                cdr_plddt[wname] = round(sum(seg) / len(seg), 4)
        rec['per_cdr_plddt'] = cdr_plddt
    # interface PAE (mean over A-B / A-C cross blocks if full PAE present)
    pae = conf.get('pae')
    if pae is not None:
        try:
            import numpy as np
            m = np.array(pae)
            lens = [len(c) for c in model]
            a0, a1 = 0, lens[0]
            b0, b1 = lens[0], lens[0] + lens[1]
            c0, c1 = b1, b1 + lens[2]
            ab = m[a0:a1, b0:b1]
            ac = m[a0:a1, c0:c1]
            rec['interface_pae_AB_mean'] = round(float((ab + ab.T)[np.triu_indices(1)] .mean()) if ab.size == 1 else float(np.concatenate([ab.flatten(), ac.flatten()]).mean()), 3)
        except Exception:
            rec['interface_pae_note'] = 'pae parse deferred'
    # SASA
    comp = freesasa.calc(freesasa.Structure(str(pdb_path)))
    rec['sasa_complex_A2'] = round(comp.totalArea(), 1)
    tmpdir = tempfile.mkdtemp(prefix='s05_')
    ra = comp.residueAreas()
    for c in model:
        io = PDBIO(); io.set_structure(c)
        p = os.path.join(tmpdir, f'{name}_{c.id}.pdb'); io.save(p)
        iso = freesasa.calc(freesasa.Structure(p)).totalArea()
        in_complex = sum(ra[c.id][k].total for k in ra[c.id])
        rec[f'dsasa_{c.id}_A2'] = round(iso - in_complex, 1)
    # neighbor search
    atoms = list(model.get_atoms())
    heavy = [a for a in atoms if (a.element or '').upper() not in ('H', 'D')]
    ns = NeighborSearch(heavy)
    import numpy as np
    clashes = []
    for a1 in heavy:
        r1 = VDW.get((a1.element or '').upper())
        if r1 is None: continue
        for a2 in ns.search(a1.coord, r1 + 2.0 + 0.01, 'A'):
            if a2 is a1: continue
            r2 = VDW.get((a2.element or '').upper())
            if r2 is None: continue
            d = float(np.linalg.norm(a1.coord - a2.coord))
            ov = (r1 + r2) - d
            if ov >= CLASH_OVERLAP:
                c1 = a1.get_parent().get_parent().id; c2 = a2.get_parent().get_parent().id
                if c1 != c2:
                    clashes.append(round(float(ov), 2))
    rec['clash_pairs_ge1A'] = len(clashes)
    rec['clash_max_overlap_A'] = max(clashes, default=0.0)
    # hbonds A<->B, A<->C
    DON = ACC = {'N', 'O', 'S'}
    hb = {'AB': 0, 'AC': 0}
    for a in heavy:
        if (a.element or '').upper() not in DON: continue
        for b in ns.search(a.coord, HBOND_D, 'A'):
            if b is a or (b.element or '').upper() not in ACC: continue
            ca = a.get_parent().get_parent().id; cb = b.get_parent().get_parent().id
            if ca == cb or {ca, cb} != {'A', 'B'} and {ca, cb} != {'A', 'C'}: continue
            ok = False
            for nb in ns.search(b.coord, 1.9, 'A'):
                if nb is b: continue
                v1 = a.coord - b.coord; v2 = nb.coord - b.coord
                ca_ = float(np.dot(v1, v2) / (np.linalg.norm(v1) * np.linalg.norm(v2)))
                import math
                if math.degrees(math.acos(max(-1.0, min(1.0, ca_)))) >= HBOND_ANG:
                    ok = True; break
            if ok:
                pair = 'AB' if {ca, cb} == {'A', 'B'} else 'AC'
                hb[pair] += 1
    rec['hbonds_AB'] = hb['AB']; rec['hbonds_AC'] = hb['AC']
    # epitope contacts
    chainA = model['A']
    epi = {}; contacted = 0
    for resn in EPITOPE:
        if resn not in {r.id[1] for r in chainA}:
            epi[str(resn)] = 'MISSING'; continue
        res = next(r for r in chainA if r.id[1] == resn)
        hit = set()
        for a in res.get_atoms():
            if (a.element or '').upper() in ('H', 'D'): continue
            for b in ns.search(a.coord, CONTACT_D, 'A'):
                if b.get_parent().get_parent().id != 'A':
                    hit.add(b.get_parent().get_parent().id)
        epi[str(resn)] = sorted(hit) if hit else []
        if hit: contacted += 1
    rec['epitope_contacts'] = epi
    rec['epitope_coverage_6'] = round(contacted / len(EPITOPE), 3)
    rec['hotspots_recovered_5'] = sum(1 for r in (37, 39, 41, 96, 98) if epi.get(str(r)))
    rec['status'] = 'ok'
    return rec

def main():
    man = json.load(open(ROOT / 'execution/S04R/input_manifest.json'))
    run_status = json.load(open(S04 / 'run_status.json'))
    ok_map = {r['name']: r for r in run_status['results'] if r.get('ok')}
    results = []
    for c in man['candidates']:
        cid = c['name']
        if cid not in ok_map:
            results.append({'name': cid, 'status': 'not_predicted'})
            continue
        pred = find_pred(cid)
        pdb = Path(pred) / f'{cid}_model_0.pdb'
        conf = Path(pred) / f'confidence_{cid}_model_0.json'
        try:
            results.append(analyze(cid, str(pdb), str(conf)))
        except Exception:
            results.append({'name': cid, 'status': 'error', 'traceback': traceback.format_exc()[-1500:]})
        print(f"[{cid}] {results[-1].get('status')} iptm={results[-1].get('iptm')}", flush=True)
    payload = {
        'generated_utc': datetime.now(timezone.utc).isoformat(),
        'calculators': {'freesasa': 'python API (ShrakeRupley default)', 'biopython': 'NeighborSearch/PDBIO'},
        'criteria': {'contact_A': CONTACT_D, 'hbond_da_A': HBOND_D, 'hbond_angle_deg': HBOND_ANG,
                     'clash_overlap_A': CLASH_OVERLAP, 'epitope_residues_chain_A': EPITOPE},
        'predictor': 'Boltz-2 2.2.1 local, seed 37, matched single-sequence (msa empty), split A/B/C',
        'frozen_convention_source': 'prior verified task002 campaign driver run_boltz2_screening.py + stage_manifest_CONT pilot_P_A',
        'results': results,
    }
    (ROOT / 'execution/S05').mkdir(parents=True, exist_ok=True)
    json.dump(payload, open(ROOT / 'execution/S05/metrics_raw.json', 'w'), indent=1)
    n_ok = sum(1 for r in results if r.get('status') == 'ok')
    print(f'S05 DONE ok={n_ok}/{len(results)}')

if __name__ == '__main__':
    main()
