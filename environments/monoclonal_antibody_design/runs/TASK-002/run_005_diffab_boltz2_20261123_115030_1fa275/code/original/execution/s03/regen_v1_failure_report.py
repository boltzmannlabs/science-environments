#!/usr/bin/env python3
"""Regenerate the TRUE first-failure integrity report (t2r4-ev-013 repair).

The retained execution/S03/integrity_report_v1_FAILED.json was overwritten with
the passing copy (byte-identical defect found by the reviewer). This script
recomputes the honest v1 result by running the SAME gate logic against the
RETAINED first-assembly fasta (execution/S02R/out/designed_scfv.fasta, the
assembly BEFORE parent-faithful correction) and writes it as an ADDITIVE
recomputed record. Originals are not modified.
"""
import json
import sys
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
    return full[:120], full[135:]

def main():
    vh_p, vl_p = parent_seqs()
    recs = load_fasta(ROOT / 'execution/S02R/out/designed_scfv.fasta')  # FIRST assembly (pre-repair)
    report = {'gate': 'S03-wf1-integrity (v1 recomputation)',
              'purpose': 'REGENERATED true first-failure record (t2r4-ev-013 repair). The retained integrity_report_v1_FAILED.json had been overwritten with the passing copy; this recomputation uses the same gate logic against the retained pre-repair assembly fasta.',
              'input': 'execution/S02R/out/designed_scfv.fasta (first assembly, sha b61867dc...)',
              'cdr_map': {k: list(v) for k, v in WINDOW.items()},
              'candidates': [], 'hard_gate_results': []}
    n_pass = 0
    for cid, full in recs.items():
        vh, vl = full[:120], full[135:]
        fw = []
        for dom, (parent, seq) in (('H', (vh_p, vh)), ('L', (vl_p, vl))):
            editable = set()
            for w, (lo, hi) in WINDOW.items():
                if w[0] == dom: editable.update(range(lo - 1, hi))
            fw += [f'{dom}{i+1}:{a}->{b}' for i, (a, b) in enumerate(zip(parent, seq)) if a != b and i not in editable]
        errs = [] if not fw else ['framework_edits:' + ','.join(fw)]
        report['candidates'].append({'candidate_id': cid, 'framework_edits': fw, 'pass': not errs})
        if not errs: n_pass += 1
        else: report['hard_gate_results'].append({'candidate_id': cid, 'errors': errs[:1]})
    report['n_pass'] = n_pass; report['n_total'] = len(recs)
    out = ROOT / 'execution/S03/integrity_report_v1_FAILED_recomputed.json'
    out.write_text(json.dumps(report, indent=1))
    print(f'recomputed v1 gate: {n_pass}/{len(recs)} pass (expected 0/16)')
    return 0 if n_pass == 0 else 1

if __name__ == '__main__':
    sys.exit(main())
