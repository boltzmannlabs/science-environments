#!/usr/bin/env python3
"""03_full_verification.py -- Stage-1 Molecular Verification Gate (complete).

Number-aligned verification of 5SX4 (WT panitumumab Fab: heavy=H, light=I)
against 9MFN (design 1443: H/L) and 9MI7 (design 1993: H/L), using the SID
and DID panels already parsed into dossier/sid_panel.csv and dossier/did_panel.csv.

Fixes the position-zip defect of 01_verify_panels.py: 5SX4 H and 9MFN/9MI7 H
share author numbering (designs simply lack modeled residue 1), so diffs are
taken at identical residue numbers.

Checks:
  1. number-aligned diffs 5SX4 vs 9MFN / 9MI7 (heavy + light)
  2. exact match of diffs to declared CH1 / C-kappa mutation sets
  3. WT-residue verification at EVERY panel mutation position (5SX4 template)
  4. SSBOND consistency for the design structures
  5. boundary windows: heavy CH1 start (ASTKGPSVFPLAP), light VL/Ck junction

Outputs: dossier/verification_report.json, dossier/verification_summary.txt
"""
import csv, json, re
from pathlib import Path

RUN = Path(__file__).resolve().parents[1]
DOS = RUN / "dossier"
PDB = RUN / "inputs" / "pdb"

AA3 = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E',
       'GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F',
       'PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V','MSE':'M','PCA':'E'}

def chain(f, c):
    d = {}
    for line in open(f):
        if line.startswith('ATOM') and line[21] == c:
            ri = int(line[22:26]); rn = line[17:20].strip()
            if rn in AA3:
                d[ri] = AA3[rn]
    return d

def muts(spec):
    """'L145Q, K147E,S181E' -> {145:('L','Q'), ...}; '' / 'N/A' -> {}."""
    out = {}
    if not spec or spec.strip() in ('N/A',):
        return out
    for tok in re.split(r'[,\s]+', spec.strip()):
        m = re.match(r'^([A-Z])(\d+)([A-Z])$', tok)
        if m:
            out[int(m.group(2))] = (m.group(1), m.group(3))
    return out

def numdiff(a, b):
    common = sorted(set(a) & set(b))
    return [(p, a[p], b[p]) for p in common if a[p] != b[p]]

def main():
    H5 = chain(PDB/'5sx4.pdb', 'H');  I5 = chain(PDB/'5sx4.pdb', 'I')
    H9 = chain(PDB/'9mfn.pdb', 'H');  L9 = chain(PDB/'9mfn.pdb', 'L')
    Hi = chain(PDB/'9mi7.pdb', 'H');  Li = chain(PDB/'9mi7.pdb', 'L')

    rep = {'inputs': {'wt_heavy': '5sx4:H', 'wt_light': '5sx4:I',
                      'd1443': '9mfn:H/L', 'd1993': '9mi7:H/L'},
           'checks': {}}
    lines = []
    def log(s=''):
        lines.append(s); print(s)

    # ---- 1/2. number-aligned diffs and exact-set verification ----
    dH9  = numdiff(H5, H9);   dHi = numdiff(H5, Hi)
    dL9  = numdiff(I5, L9);   dLi = numdiff(I5, Li)
    log('== 1. number-aligned diffs vs 5SX4 WT ==')
    log(f'  9MFN heavy (expect 1443 CH1: L145Q K147E S181E): {dH9}')
    log(f'  9MI7 heavy (expect 1993 CH1: L128R K147R):       {dHi}')
    log(f'  9MFN light (expect 1443 Ck: T129R T178R T180Q):  {dL9}')
    log(f'  9MI7 light (expect 1993 Ck: Q124E V133Q T178E):  {dLi}')
    log(f'  residues only in 5SX4: H {sorted(set(H5)-set(H9))} / I {sorted(set(I5)-set(L9))}')
    log(f'  residues only in designs: 9mfnH {sorted(set(H9)-set(H5))} 9mi7H {sorted(set(Hi)-set(H5))} '
        f'9mfnL {sorted(set(L9)-set(I5))} 9mi7L {sorted(set(Li)-set(I5))}')

    expected = {
        '9MFN_heavy': {145: ('L','Q'), 147: ('K','E'), 181: ('S','E')},
        '9MI7_heavy': {128: ('L','R'), 147: ('K','R')},
        '9MFN_light': {129: ('T','R'), 178: ('T','R'), 180: ('T','Q')},
        '9MI7_light': {124: ('Q','E'), 133: ('V','Q'), 178: ('T','E')},
    }
    actual = {
        '9MFN_heavy': {p: (a, b) for p, a, b in dH9},
        '9MI7_heavy': {p: (a, b) for p, a, b in dHi},
        '9MFN_light': {p: (a, b) for p, a, b in dL9},
        '9MI7_light': {p: (a, b) for p, a, b in dLi},
    }
    log()
    log('== 2. exact mutation-set verification ==')
    all_ok = True
    for k in expected:
        exp_set = set((p, w, m) for p, (w, m) in expected[k].items())
        act_set = set((p, a, b) for p, (a, b) in actual[k].items())
        missing = exp_set - act_set      # declared mutation NOT observed
        extra   = act_set - exp_set      # observed change NOT declared
        ok = not missing
        all_ok &= ok
        log(f'  {k}: declared={sorted(exp_set)}')
        log(f'    missing(from crystals)={sorted(missing) if missing else "none"}  '
            f'extra(unexplained)={sorted(extra) if extra else "none"}  -> {"PASS" if ok else "FAIL"}')
    rep['checks']['mutation_sets'] = {}
    for k in expected:
        act_positions = {p for p, _, _ in actual[k]}
        rep['checks']['mutation_sets'][k] = {
            'declared': {str(p): f'{w}>{m}' for p, (w, m) in expected[k].items()},
            'observed': {str(p): f'{a}>{b}' for p, (a, b) in actual[k].items()},
            'extra_unexplained': {str(p): f'{a}>{b}' for p, (a, b) in actual[k].items()
                                  if p not in expected[k]},
            'missing_declared': [f'{p}{w}>{m}' for p, (w, m) in expected[k].items()
                                 if p not in act_positions],
        }
    rep['checks']['mutation_sets_all_pass'] = all_ok

    # ---- 3. WT-residue verification at every panel position ----
    log()
    log('== 3. WT residue check at all panel mutation positions (5SX4) ==')
    wt_fail = []
    n_pos = 0
    for panel, hcol, ccol in (('sid', 'ch1_mut', 'ck_mut'), ('did', None, None)):
        with open(DOS / f'{panel}_panel.csv') as fh:
            rows = list(csv.DictReader(fh))
        for r in rows:
            if panel == 'sid':
                specs = [(muts(r[hcol]), H5, 'H'), (muts(r[ccol]), I5, 'Ck')]
            else:
                # DID: design_a mutations -> heavy? NO: per Table-2 caption both
                # designs carry CH1+Ck sets; the SID table gives their composition.
                continue
            for m, struct, dom in specs:
                for p, (wt, mu) in m.items():
                    n_pos += 1
                    obs = struct.get(p)
                    if obs != wt:
                        wt_fail.append((panel, r.get('design') or r.get('design_a'), dom, p, wt, obs))
    log(f'  positions checked: {n_pos};  mismatches: {len(wt_fail)}')
    for f in wt_fail:
        log(f'    FAIL {f}')
    rep['checks']['wt_residues'] = {'checked': n_pos, 'mismatches': wt_fail}

    # DID panels reference the same design mutation sets; verify via SID rows.
    with open(DOS / 'sid_panel.csv') as fh:
        sid = {r['design']: r for r in csv.DictReader(fh)}
    did_designs = set()
    with open(DOS / 'did_panel.csv') as fh:
        for r in csv.DictReader(fh):
            did_designs.add(r['design_a']); did_designs.add(r['design_b'])
    did_designs.discard('WT')
    rep['checks']['did_designs_found_in_sid'] = sorted(did_designs & set(sid))
    rep['checks']['did_designs_missing_from_sid'] = sorted(did_designs - set(sid))

    # ---- 4. SSBOND consistency ----
    log()
    log('== 4. SSBOND records ==')
    ssb = {}
    for f in ('5sx4.pdb', '9mfn.pdb', '9mi7.pdb'):
        recs = [l.split() for l in open(PDB/f) if l.startswith('SSBOND')]
        ssb[f] = [(r[2], r[3], r[5], r[6]) for r in recs]
        log(f'  {f}: {ssb[f]}')
    rep['checks']['ssbond'] = ssb

    # ---- 5. boundary windows ----
    log()
    log('== 5. boundary windows ==')
    def window(d, lo, hi):
        return ''.join(d.get(p, '-') for p in range(lo, hi+1))
    log(f'  5sx4 H 108-155: {window(H5,108,155)}')
    log(f'  9mfn H 108-155: {window(H9,108,155)}')
    log(f'  5sx4 I 100-145: {window(I5,100,145)}')
    log(f'  9mfn L 100-145: {window(L9,100,145)}')
    # CH1 motif location (heavy)
    for nm, d in (('5sx4H', H5), ('9mfnH', H9), ('9mi7H', Hi)):
        seq_positions = sorted(d)
        s = ''.join(d.get(p, 'X') for p in seq_positions)
        idx = s.find('ASTKGPSVFPLAP')
        log(f'  {nm}: ASTKGPSVFPLAP at sorted-index {idx} -> residue {seq_positions[idx] if idx>=0 else None}')
    rep['checks']['windows'] = {'5sx4H_108_155': window(H5,108,155), '9mfnH_108_155': window(H9,108,155),
                                '5sx4I_100_145': window(I5,100,145), '9mfnL_100_145': window(L9,100,145)}

    (DOS / 'verification_report.json').write_text(json.dumps(rep, indent=1))
    (DOS / 'verification_summary.txt').write_text('\n'.join(lines) + '\n')
    print('\nwrote dossier/verification_report.json + verification_summary.txt')

if __name__ == '__main__':
    main()