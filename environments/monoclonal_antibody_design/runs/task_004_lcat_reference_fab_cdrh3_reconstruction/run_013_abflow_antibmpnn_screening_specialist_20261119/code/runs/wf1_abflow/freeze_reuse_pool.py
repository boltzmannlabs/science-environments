#!/usr/bin/env python3
"""wf1 REUSE branch: import + freeze the reused AbFlow candidate pool.

Copies candidate PDBs from the three REUSED populations of the prior run
(/home/boltzmann10/lcat_task004/run_5bv7_abflow) into
runs/wf1_abflow/candidates/<population>/, verifying each copied file's sha256
against prior_run_reuse_decision.json. Extracts the DESIGNED CDR-H3 sequence
(chain C, IMGT 105-117 incl. insertion codes 111A-C/112A-C, file order verified
by CA-CA connectivity) from each candidate. Writes candidates_freeze.json with
global dedup by designed CDR-H3. gen_g30_prev EXCLUDED (never read).
No native CDR-H3 sequence/coordinates recorded. Prints counts only.
"""
import hashlib
import json
import shutil
from collections import OrderedDict
from datetime import datetime, timezone
from pathlib import Path

RUN_DIR = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/task_004_lcat_reference_fab_cdrh3_reconstruction/runs/wf1_abflow')
DECISION = RUN_DIR / 'prior_run_reuse_decision.json'
CAND_ROOT = RUN_DIR / 'candidates'
OUT = RUN_DIR / 'candidates_freeze.json'
PRIOR_ROOT = Path('/home/boltzmann10/lcat_task004/run_5bv7_abflow')

POP_SOURCE_DIR = {
    'one_shot': 'gen_1shot',
    'abflow_g30': 'gen_g30',
    'multi_cdr_1shot': 'gen_mcdr_1shot',
}
EXPECTED_TOTAL = 34

AA3TO1 = {
    'ALA': 'A', 'ARG': 'R', 'ASN': 'N', 'ASP': 'D', 'CYS': 'C',
    'GLN': 'Q', 'GLU': 'E', 'GLY': 'G', 'HIS': 'H', 'ILE': 'I',
    'LEU': 'L', 'LYS': 'K', 'MET': 'M', 'PHE': 'F', 'PRO': 'P',
    'SER': 'S', 'THR': 'T', 'TRP': 'W', 'TYR': 'Y', 'VAL': 'V',
}


def sha256(p):
    h = hashlib.sha256()
    with open(p, 'rb') as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def in_window(resseq, icode):
    return 105 <= resseq <= 117  # any icode within 105..117 belongs to the window


def parse_chain_c(path):
    """Return ordered (resseq, icode, resname, ca_xyz) for chain C residues.

    Order = first-appearance order of each residue key in the file; ca_xyz is
    the CA coordinate of that residue (captured when the CA row appears, not
    just on the residue's first atom row, which is typically N).
    """
    order = []
    by_key = {}
    with open(path) as f:
        for line in f:
            if not line.startswith('ATOM'):
                continue
            if line[21] != 'C':
                continue
            resseq = int(line[22:26])
            icode = line[26].strip()
            resname = line[17:20].strip()
            key = (resseq, icode)
            if key not in by_key:
                by_key[key] = {'resname': resname, 'ca': None}
                order.append(key)
            if line[12:16].strip() == 'CA':
                by_key[key]['ca'] = (float(line[30:38]), float(line[38:46]), float(line[46:54]))
    return [(k[0], k[1], by_key[k]['resname'], by_key[k]['ca']) for k in order]


def dist(a, b):
    return sum((x - y) ** 2 for x, y in zip(a, b)) ** 0.5


def extract_designed_cdrh3(path):
    """Extract designed CDR-H3 (chain C, 105-117 incl. icodes) in file order.

    Connectivity check: consecutive CA-CA distances within the window must be
    peptide-bond-like (<= 4.5 A) to confirm file order == chain order. Also
    verifies IMGT anchors Cys104 / Trp118 flank the window. Returns dict with
    sequence, token keys, and connectivity evidence. Designed data only.
    """
    ordered = parse_chain_c(path)
    win_idx = [i for i, r in enumerate(ordered) if in_window(r[0], r[1])]
    win = [ordered[i] for i in win_idx]

    seq = ''.join(AA3TO1.get(r[2], 'X') for r in win)
    tokens = [f"{r[0]}{r[1]}" for r in win]

    # anchors: nearest residues flanking the window in chain order
    anchors = {}
    if win_idx and win_idx[0] > 0:
        anchors['n_flank'] = ordered[win_idx[0] - 1][2]
    if win_idx and win_idx[-1] < len(ordered) - 1:
        anchors['c_flank'] = ordered[win_idx[-1] + 1][2]

    # connectivity: consecutive CA-CA within window (file order)
    cas = [r[3] for r in win if r[3] is not None]
    n_missing_ca = len(win) - len(cas)
    dmax = None
    if len(cas) >= 2:
        ds = [dist(cas[i], cas[i + 1]) for i in range(len(cas) - 1)]
        dmax = round(max(ds), 3)
    ok_connectivity = n_missing_ca == 0 and dmax is not None and dmax <= 4.5

    return {
        'designed_cdrh3': seq,
        'n_tokens': len(win),
        'window_tokens': tokens,
        'n_unknown_resnames': seq.count('X'),
        'anchors_observed': anchors,
        'max_consecutive_ca_ca_A': dmax,
        'file_order_is_chain_order': ok_connectivity,
    }


def main():
    decision = json.loads(DECISION.read_text())
    pops_out = OrderedDict()
    all_records = []

    for pop, src_name in POP_SOURCE_DIR.items():
        src_dir = PRIOR_ROOT / src_name
        dst_dir = CAND_ROOT / pop
        dst_dir.mkdir(parents=True, exist_ok=True)
        expected = decision['populations'][pop]['per_file_sha256']

        files = []
        mismatches = []
        for pdb in sorted(src_dir.glob('5bv7_h3_*.pdb')):
            dst = dst_dir / pdb.name
            shutil.copy2(pdb, dst)
            h = sha256(dst)  # hash of the copied bytes
            exp = expected.get(pdb.stem)
            match = (h == exp)
            if not match:
                # distinguish copy corruption from decision-map drift
                mismatches.append({
                    'candidate_id': pdb.stem,
                    'copied_sha256': h,
                    'source_sha256': sha256(pdb),
                    'decision_map_sha256': exp,
                })
            ext = extract_designed_cdrh3(dst)
            files.append({
                'candidate_id': pdb.stem,
                'path': str(dst),
                'sha256': h,
                'sha256_matches_reuse_decision': match,
                'designed_cdrh3': ext['designed_cdrh3'],
                'cdrh3_window_tokens': ext['window_tokens'],
                'cdrh3_length': ext['n_tokens'],
                'unknown_resnames': ext['n_unknown_resnames'],
                'anchors_observed': ext['anchors_observed'],
                'max_consecutive_ca_ca_A': ext['max_consecutive_ca_ca_A'],
                'file_order_is_chain_order': ext['file_order_is_chain_order'],
            })
            all_records.append((pop, pdb.stem, ext['designed_cdrh3']))

        gen = decision['populations'][pop]['generation_record']
        if pop == 'one_shot':
            cond = {
                'ckpt': gen['ckpt'],
                'input': "prior run's own masked entry input/test_5bv7.json (single entry, no cdrh3_seq key)",
                'masking_format': ("sampler-level cmask (ALL antibody residues; native pose withheld via "
                                   "init_interface noise init) + smask = CDR-H3 positions only (cdr='H3', "
                                   "cdrh3_pos 95-113); paratope sequence torch.randint noise init with per-step "
                                   "overwrite — pose-blind by construction"),
                'antigen_conditioning': 'antigen chain A coordinates + released surface features (test_surf.pkl)',
                'seed': 2023,
                'conditioning_distinction': 'H3-only design window (single CDR); framework regenerated under cmask',
            }
        elif pop == 'abflow_g30':
            cond = {
                'ckpt': gen['ckpt'],
                'input': ("prior run's own masked entries input/test_5bv7_xN.json (JSON-lines, 32 identical "
                          'replicate lines, no cdrh3_seq key)'),
                'masking_format': ("sampler-level cmask (ALL antibody residues; native pose withheld via "
                                   "init_interface noise init) + smask = CDR-H3 positions only (cdr='H3', "
                                   "cdrh3_pos 95-113); pose-blind by construction; pmets ranking frozen "
                                   'BEFORE native scoring'),
                'antigen_conditioning': 'antigen chain A coordinates + released surface features (test_surf.pkl)',
                'seed': 20261114,
                'conditioning_distinction': ('AbFlow-G pool (32 draws); H3-only design window; framework '
                                             'regenerated under cmask; different artifact from campaign '
                                             'masked-input node (different sha256, recorded in reuse decision)'),
            }
        else:  # multi_cdr_1shot
            cond = {
                'ckpt': gen['ckpt'],
                'input': "prior run's own masked entry (same masked-entry mechanism; no native CDR seq keys consumed)",
                'masking_format': ("sampler-level cmask + smask over ALL SIX CDRs (H1-H3, L1-L3) via "
                                   'multi_cdr_design.ckpt (model.cdr_type drives smask); native CDR sequences '
                                   'not conditioned on'),
                'antigen_conditioning': 'antigen chain A coordinates + released surface features (test_surf.pkl)',
                'seed_record': 2023,
                'seed_note': 'assignment declares no seed for this track; recorded value retained',
                'conditioning_distinction': ('CONDITIONS SIX CDRs, NOT H3-ONLY — separate declared track; the H3 '
                                             'window extracted here serves cross-population dedup only, and this '
                                             'population must not be merged into H3-only metrics'),
            }

        pops_out[pop] = {
            'source_directory': str(src_dir),
            'candidate_count': len(files),
            'expected_count': decision['populations'][pop]['declared']['n'],
            'hash_verification': {
                'checked': len(files),
                'matched': sum(1 for f_ in files if f_['sha256_matches_reuse_decision']),
                'mismatched': [m['candidate_id'] for m in mismatches],
                'mismatch_details': mismatches,
            },
            'conditioning_format_consumed': cond,
            'files': files,
        }

    # GLOBAL dedup by designed CDR-H3 sequence
    seq_map = OrderedDict()
    for pop, cid, seq in all_records:
        seq_map.setdefault(seq, []).append(f'{pop}/{cid}')
    dup_groups = [
        {'designed_cdrh3': s, 'size': len(m), 'members': m}
        for s, m in seq_map.items() if len(m) > 1
    ]

    n_raw = len(all_records)
    n_uniq = len(seq_map)
    all_ok_order = all(f['file_order_is_chain_order'] for p in pops_out.values() for f in p['files'])
    all_ok_anchor = all(f['anchors_observed'].get('n_flank') == 'CYS' and
                        f['anchors_observed'].get('c_flank') == 'TRP'
                        for p in pops_out.values() for f in p['files'])
    all_ok_alpha = all(f['unknown_resnames'] == 0 for p in pops_out.values() for f in p['files'])
    lengths = sorted({f['cdrh3_length'] for p in pops_out.values() for f in p['files']})
    tokens_union = sorted({t for p in pops_out.values() for f in p['files'] for t in f['cdrh3_window_tokens']})

    manifest = {
        'node': 'wf1_reuse_freeze',
        'assignment_id': '27e9e66384d7418fa9826bb5fd53dc21',
        'task': 'task_004_lcat_reference_fab_cdrh3_reconstruction',
        'phase': '2 GENERATION ONLY (REUSE branch: import + freeze, no fresh sampling)',
        'freeze_timestamp_utc': datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
        'source_prior_run': str(PRIOR_ROOT),
        'source_decision_record': str(DECISION),
        'excluded': {'gen_g30_prev': 'EXCLUDED by assignment; never read or imported'},
        'no_fresh_sampling': True,
        'cdrh3_extraction_protocol': {
            'chain': 'C (antibody heavy chain; native 5BV7 heavy=C, light=B, antigen=A)',
            'window': 'IMGT 105-117 inclusive, all insertion codes (observed 111A-C and 112A-C; 19 tokens per candidate)',
            'order': 'file order (chain order), verified by consecutive CA-CA peptide-bond distances (<=4.5 A)',
            'translation': 'PDB three-letter to one-letter; unknown residue names flagged',
            'content_scope': 'DESIGNED sequences only; native CDR-H3 sequence/coordinates never recorded or compared',
            'observed_window_token_set': tokens_union,
            'observed_cdrh3_lengths': lengths,
            'all_file_order_is_chain_order': all_ok_order,
            'all_imgt_anchors_cys104_trp118': all_ok_anchor,
            'all_resnames_translatable': all_ok_alpha,
        },
        'populations': pops_out,
        'global_dedup': {
            'dedup_key': 'designed CDR-H3 sequence (chain C, IMGT 105-117 incl. icodes)',
            'raw_candidates': n_raw,
            'expected_raw': EXPECTED_TOTAL,
            'raw_matches_expected': n_raw == EXPECTED_TOTAL,
            'unique_candidates': n_uniq,
            'duplicate_group_count': len(dup_groups),
            'duplicate_groups': dup_groups,
        },
    }

    OUT.write_text(json.dumps(manifest, indent=2))
    print(f'wrote {OUT}')
    for pop, p in pops_out.items():
        hv = p['hash_verification']
        print(f"{pop}: copied={p['candidate_count']} hash_match={hv['matched']}/{hv['checked']} "
              f"mismatch={hv['mismatched'] or 'none'}")
    g = manifest['global_dedup']
    print(f"raw={g['raw_candidates']} expected={g['expected_raw']} unique={g['unique_candidates']} "
          f"dup_groups={g['duplicate_group_count']}")
    print(f"extraction_ok: order={all_ok_order} anchors={all_ok_anchor} alpha={all_ok_alpha} lengths={lengths}")


if __name__ == '__main__':
    main()
