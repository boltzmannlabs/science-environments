#!/usr/bin/env python3
"""S1 verifier: independently recheck every injected candidate PDB."""
import argparse
import hashlib
import json
import os

H3_ORDER = ['105', '106', '107', '108', '109', '110', '111', '111A', '111B',
            '111C', '112C', '112B', '112A', '112', '113', '114', '115',
            '116', '117']
H3_SET = set(H3_ORDER)
AA1 = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E',
       'GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F',
       'PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--in_dir', required=True)
    ap.add_argument('--bridge', required=True)
    ap.add_argument('--freeze', required=True)
    a = ap.parse_args()
    freeze = json.load(open(a.freeze))
    cands = {c['candidate_id']: c for c in freeze['candidates']}
    bridge = open(a.bridge).read().splitlines(keepends=True)
    failures = []
    checked = 0
    for cid, c in cands.items():
        p = os.path.join(a.in_dir, '5bv7_' + cid + '.pdb')
        if not os.path.exists(p):
            failures.append((cid, 'missing file'))
            continue
        lines = open(p).read().splitlines(keepends=True)
        if len(lines) != len(bridge):
            failures.append((cid, f'line count {len(lines)} != {len(bridge)}'))
            continue
        # reconstruct expected H3 sequence in file order
        seen = {}
        for l in lines:
            if l.startswith('ATOM') and l[21] == 'C' and l[22:27].strip() in H3_SET:
                k = l[22:27].strip()
                seen.setdefault(k, l[17:20].strip())
        seq = ''.join(AA1.get(seen.get(k, 'XXX'), 'X') for k in H3_ORDER)
        if seq != c['h3_designed']:
            failures.append((cid, f'H3 mismatch {seq} != {c["h3_designed"]}'))
        # byte-identity of all non-H3 lines and coordinates of H3 rows
        for i, (bl, nl) in enumerate(zip(bridge, lines)):
            is_h3 = bl.startswith('ATOM') and bl[21] == 'C' and bl[22:27].strip() in H3_SET
            if is_h3:
                if bl[:17] + bl[20:] != nl[:17] + nl[20:]:
                    failures.append((cid, f'coordinate/non-name change at line {i}'))
                    break
            elif bl != nl:
                failures.append((cid, f'non-H3 line changed at {i}'))
                break
        # chain completeness / HETATM
        chains = {l[21] for l in lines if l.startswith('ATOM')}
        if chains != {'A', 'B', 'C'} or any(l.startswith('HETATM') for l in lines):
            failures.append((cid, f'chain/hetatm problem {chains}'))
        checked += 1
    out = {'n_checked': checked, 'n_failures': len(failures),
           'failures': failures[:20],
           'verdict': 'PASS' if checked == 32 and not failures else 'FAIL'}
    print(json.dumps(out, indent=1))
    json.dump(out, open(os.path.join(a.in_dir, 'injection_gate.json'), 'w'), indent=1)
    raise SystemExit(0 if out['verdict'] == 'PASS' else 1)


if __name__ == '__main__':
    main()
