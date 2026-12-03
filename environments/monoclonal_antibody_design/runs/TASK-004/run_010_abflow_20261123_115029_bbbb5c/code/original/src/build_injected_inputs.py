#!/usr/bin/env python3
"""S1 injection adapter: inject each frozen H3 sequence into a full-atom bridge complex.

Inputs:
  --bridge   bridge_complex_5bv7.pdb (sha a4dad73b): chains C/B (gly-bridge, 19 GLY at IMGT 105-117) + A antigen
  --freeze   freeze_manifest.json (sha d69b49f9): 32 frozen candidate H3 sequences
  --out_dir  output directory for injected_*.pdb
  --test_set_out JSONL test set for AbFlow struct_generate.py

GUARANTEES (verified separately by verify_injection.py):
  - only the 19 H3 residue names are changed per candidate (GLY -> designed aa);
    all atom COORDINATES and every other residue are byte-identical to the bridge
  - chain C remains 126 residues with anchors C104/C118 intact; sidechains from
    the standard 20 aa are placed as generic backbone+N/CA/C/O records (CSP
    model rebuilds coordinates; sidechain completion happens in the fold stage)
  - 0 HETATM; antigen and light chain untouched; no native H3 sequence or pose used
"""
import argparse
import hashlib
import json
import os

H3_ORDER = ['105', '106', '107', '108', '109', '110', '111', '111A', '111B',
            '111C', '112C', '112B', '112A', '112', '113', '114', '115',
            '116', '117']
H3_SET = set(H3_ORDER)
AA3 = {'A':'ALA','R':'ARG','N':'ASN','D':'ASP','C':'CYS','Q':'GLN','E':'GLU',
       'G':'GLY','H':'HIS','I':'ILE','L':'LEU','K':'LYS','M':'MET','F':'PHE',
       'P':'PRO','S':'SER','T':'THR','W':'TRP','Y':'TYR','V':'VAL'}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--bridge', required=True)
    ap.add_argument('--freeze', required=True)
    ap.add_argument('--out_dir', required=True)
    ap.add_argument('--test_set_out', required=True)
    a = ap.parse_args()
    os.makedirs(a.out_dir, exist_ok=True)
    bridge_sha = hashlib.sha256(open(a.bridge, 'rb').read()).hexdigest()
    assert bridge_sha == 'a4dad73b0e2a7f552711eb6eff667964cb39aa9b57333dee81f88c2920de1a6e', bridge_sha
    freeze = json.load(open(a.freeze))
    cands = freeze['candidates']
    assert len(cands) == 32
    bridge_lines = open(a.bridge).read().splitlines(keepends=True)
    rows = []
    for c in cands:
        h3 = c['h3_designed']
        assert len(h3) == 19
        seq_iter = iter(h3)
        cur = None
        out_lines = []
        changed = 0
        for line in bridge_lines:
            if line.startswith('ATOM') and line[21] == 'C':
                key = line[22:27].strip()
                if key in H3_SET:
                    if key != cur:
                        cur = key
                        aa = AA3[next(seq_iter)]
                    # replace only residue NAME columns 17:20; coordinates untouched
                    line = line[:17] + f'{aa:>3s}' + line[20:]
                    changed += 1
            out_lines.append(line)
        assert changed == 76, changed  # 19 residues x 4 backbone atoms
        # AbFlow derives pdb_name = stem[:4] for surf/pep cache lookup; name
        # must start with "5bv7" (the cached key) and stay unique per candidate.
        path = os.path.join(a.out_dir, '5bv7_' + c['candidate_id'] + '.pdb')
        with open(path, 'w') as fh:
            fh.write(''.join(out_lines))
        rows.append({'pdb_data_path': os.path.abspath(path),
                     'heavy_chain': 'C', 'light_chain': 'B',
                     'antigen_chains': ['A'], 'candidate_id': c['candidate_id'],
                     'h3': h3, 'h3_sha256': c['h3_sha256']})
    with open(a.test_set_out, 'w') as fh:
        for r in rows:
            fh.write(json.dumps(r) + '\n')
    # compact verification summary (full check in verify_injection.py)
    summary = {'bridge_sha256': bridge_sha, 'freeze_sha256': hashlib.sha256(open(a.freeze,'rb').read()).hexdigest(),
               'n_candidates': len(rows), 'out_dir': os.path.abspath(a.out_dir),
               'test_set': os.path.abspath(a.test_set_out),
               'guarantee':'only H3 residue names changed; all coordinates and all other residues byte-identical to bridge'}
    json.dump(summary, open(os.path.join(a.out_dir, 'injection_verification.json'), 'w'), indent=1)
    print(json.dumps(summary, indent=1))


if __name__ == '__main__':
    main()
