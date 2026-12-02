#!/usr/bin/env python3
"""S03 integrity gate + liability scan (EV-003-pinned CDR map, hard gates).

Hard gates (E1):
- VH 120 aa, VL 107 aa, linker byte-exact AGGGGSGGGGSGGGS, VH-first order
- zero framework edits outside declared CDR windows
  H1 26-33, H2 51-58, H3 97-109 (VH); L1 27-32, L2 50-55, L3 89-97 (VL)
- CDR length vector preserved [8,8,13,6,6,9] (intrinsic: diffs must stay inside windows)
Liability scan (ET-07 frozen rules, reporting-only): unpaired Cys in CDRs;
N-glycosylation sequon N-X-S/T (X!=P) in CDRs; Asp isomerization motifs
(DD, DG, DS, DT adjacent) in CDRs; Met/Trp oxidation candidates reported.
"""
import json, hashlib, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WINDOW = {'H1': (26, 33), 'H2': (51, 58), 'H3': (97, 109),
          'L1': (27, 32), 'L2': (50, 55), 'L3': (89, 97)}
LINKER = 'AGGGGSGGGGSGGGS'

def load_fasta(path):
    recs, name, buf = {}, None, []
    for line in Path(path).read_text().splitlines():
        if line.startswith('>'):
            if name: recs[name] = ''.join(buf)
            name = line[1:].split()[0]; buf = []
        else:
            buf.append(line.strip())
    if name: recs[name] = ''.join(buf)
    return recs

def parent_seqs():
    aa3to1 = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G',
              'HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S',
              'THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
    seqs, seen = [], set()
    for l in open(ROOT / 'research/antigen_researcher/germinal_repo_main_pdbs_scfv.pdb'):
        if l.startswith('ATOM') and l[12:16].strip() == 'CA':
            key = l[22:27]
            if key in seen: continue
            seen.add(key)
            seqs.append(aa3to1.get(l[17:20].strip(), 'X'))
    full = ''.join(seqs)
    return full[:120], full[120:135], full[135:]

def liability_scan(cdr_seq):
    flags = []
    for i in range(len(cdr_seq) - 1):
        pair = cdr_seq[i:i+2]
        if pair in ('DD', 'DG', 'DS', 'DT'):
            flags.append(f'asp_isomerization_motif:{pair}@+{i}')
    for i in range(len(cdr_seq) - 2):
        tri = cdr_seq[i:i+3]
        if tri[0] == 'N' and tri[1] != 'P' and tri[2] in 'ST':
            flags.append(f'n_glyco_sequon:{tri}@+{i}')
    if 'C' in cdr_seq:
        flags.append(f'unpaired_cys:x{cdr_seq.count("C")}')
    flags += [f'oxidation_risk:{aa}' for aa in ('M', 'W') if aa in cdr_seq]
    return flags

def main():
    vh_p, linker_p, vl_p = parent_seqs()
    assert linker_p == LINKER
    recs = load_fasta(ROOT / 'execution/S02R2/out/designed_scfv.fasta')
    report = {'gate': 'S03-wf1-integrity', 'cdr_map': {k: list(v) for k, v in WINDOW.items()},
              'linker': LINKER, 'hard_gate_results': [], 'candidates': []}
    n_pass = 0
    for cid, full in recs.items():
        assert len(full) == 242, (cid, len(full))
        vh, linker, vl = full[:120], full[120:135], full[135:]
        errs = []
        if linker != LINKER: errs.append('linker_mismatch')
        if len(vh) != 120: errs.append('vh_len')
        if len(vl) != 107: errs.append('vl_len')
        # framework diffs
        fw_edits = []
        for dom, (parent, seq) in (('H', (vh_p, vh)), ('L', (vl_p, vl))):
            wins = [w for w in WINDOW if w.startswith(dom)]
            editable = set()
            for wname in wins:
                lo, hi = WINDOW[wname]
                editable.update(range(lo - 1, hi))
            for i, (a, b) in enumerate(zip(parent, seq)):
                if a != b and i not in editable:
                    fw_edits.append(f'{dom}{i+1}:{a}->{b}')
        if fw_edits: errs.append('framework_edits:' + ','.join(fw_edits))
        # CDR content + liabilities
        cdrs, lib = {}, {}
        for wname, (lo, hi) in WINDOW.items():
            dom = wname[0]
            seq = vh if dom == 'H' else vl
            cdr_seq = seq[lo-1:hi]
            cdrs[wname] = cdr_seq
            lib[wname] = liability_scan(cdr_seq)
        entry = {'candidate_id': cid, 'framework_edits': fw_edits,
                 'cdr_lengths': {k: len(v) for k, v in cdrs.items()},
                 'cdrs': cdrs, 'liability_flags': lib,
                 'pass': not errs}
        report['candidates'].append(entry)
        if not errs: n_pass += 1
        else: report['hard_gate_results'].append({'candidate_id': cid, 'errors': errs})
    report['n_pass'] = n_pass
    report['n_total'] = len(recs)
    out = ROOT / 'execution/S03/integrity_report.json'
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=1))
    print(f"integrity gate: {n_pass}/{len(recs)} pass")
    for r in report['hard_gate_results']:
        print(' FAIL', r['candidate_id'], r['errors'][:3])
    return 0 if n_pass == len(recs) else 1

if __name__ == '__main__':
    sys.exit(main())
