#!/usr/bin/env python
"""Part 3: origin of the universal 356E/358M substitutions, SEQADV annotations,
5DVO/5DVN residue checks, corrected ledger with base/ablation classes,
sidechain completeness + chi computability for the 23 round-1 design mutations."""
import os, json, re
import pandas as pd

RUN = '/home/boltzmann10/new_agent_scienece_env/new_new_sci_env/environments/bispecific_antibody_design/runs/task_005_fc_heterodimer_design/RUN-20261208-001'
OUT = os.path.join(RUN, 'analysis')
inv = json.load(open(os.path.join(OUT, 'inventory.json')))

THREE2ONE = {'ALA': 'A', 'ARG': 'R', 'ASN': 'N', 'ASP': 'D', 'CYS': 'C', 'GLN': 'Q', 'GLU': 'E',
             'GLY': 'G', 'HIS': 'H', 'ILE': 'I', 'LEU': 'L', 'LYS': 'K', 'MET': 'M', 'PHE': 'F',
             'PRO': 'P', 'SER': 'S', 'THR': 'T', 'TRP': 'W', 'TYR': 'Y', 'VAL': 'V'}

# ---------- 1. P01857 germline alignment ----------
fa = os.path.join(RUN, 'inputs', 'source_structures', 'P01857.fasta')
hdr = open(fa).readline().strip()
germ = ''.join(l.strip() for l in open(fa) if not l.startswith('>'))
print('P01857 header:', hdr)
print('P01857 length:', len(germ))

tmpl_seq = inv['1L6X']['chains']['A']['seq']  # contiguous 237-443 (207 aa)
tmpl_pos = list(range(237, 444))
assert len(tmpl_seq) == len(tmpl_pos), (len(tmpl_seq), len(tmpl_pos))

# align 1L6X CH2-CH3 seq into germline via pairwise alignment (global-ish, local on template)
from Bio import Align
aligner = Align.PairwiseAligner()
aligner.mode = 'local'
aligner.open_gap_score = -10
aligner.extend_gap_score = -0.5
aln = aligner.align(germ, tmpl_seq)[0]
print('\nalignment score:', aln.score)
print('germline first 80aa:', germ[:80])
# walk alignment to map template EU pos -> germline residue
g_line, t_line = aln[0], aln[1]
gpos_map = {}   # eu_pos -> germline 1-letter residue
for (g0, g1), (t0, t1) in zip(aln.aligned[0], aln.aligned[1]):
    for k in range(g1 - g0):
        gpos_map[237 + t0 + k] = germ[g0 + k]
print('mapped template positions:', min(gpos_map), '-', max(gpos_map), f'({len(gpos_map)} residues)')

KEY_POS = [252, 253, 349, 356, 357, 358, 364, 366, 368, 370, 392, 399, 405, 407, 409, 435]
print('\npos | 1L6X | germline(P01857) | note')
for p in KEY_POS:
    t1 = THREE2ONE.get(inv['1L6X']['chains']['A']['pos_map'].get(str(p), ''), '-')
    g = gpos_map.get(p, '?')
    note = 'SAME' if g == t1 else '1L6X VARIANT'
    print(f'{p:4d} | {t1} | {g} | {note}')

# all 1L6X-vs-germline differences in CH3 (341-447)
diffs = [(p, THREE2ONE.get(r, '?'), gpos_map[p]) for p, r in
         ((int(k), v) for k, v in inv['1L6X']['chains']['A']['pos_map'].items())
         if p in gpos_map and THREE2ONE.get(r) and THREE2ONE[r] != gpos_map[p]]
print('\n1L6X chain A vs germline differences (all):', [f'{a}{p}{b}' for p, a, b in sorted(diffs)])

# ---------- 2. SEQADV annotations ----------
print('\n\n========== SEQADV (depositor annotations) ==========')
for pid in ['5DJZ', '5DJ0', '5DJY', '5DK0', '5DK2', '5DI8', '5DVO', '5DVN', '5DVK']:
    recs = inv[pid]['seqadv']
    print(f'\n--- {pid} ({len(recs)} SEQADV records) ---')
    for r in recs:
        # SEQADV cols:  7-11 seqNum? print compact: chain, seqRes, seqNum, dbRes, dbNum, comment
        m = re.match(r'SEQADV\s+(\S+)\s+(\S+)\s+(\S+)\s+(\S+)\s+(\d+)(\S?)\s+(\S+)\s+(\d+)(\S?)\s+(.*)', r)
        if m:
            print('  chain %s %s%s -> db %s%s | %s' % (m.group(4), m.group(5), m.group(6),
                  m.group(8), m.group(9), m.group(10).strip()))
        else:
            print('  RAW:', r[:110])

# ---------- 3. 5DVO / 5DVN residues at 356/358 ----------
print('\n========== 5DVO/5DVN/5DVN checks ==========')
for pid in ['5DVO', '5DVN', '5DVK']:
    for cid, c in inv[pid]['chains'].items():
        if c['n_std'] < 50:
            continue
        r356 = c['pos_map'].get('356', 'MISSING')
        r358 = c['pos_map'].get('358', 'MISSING')
        r252 = c['pos_map'].get('252', 'MISSING')
        r435 = c['pos_map'].get('435', 'MISSING')
        print(f'{pid} chain {cid}: 356={r356} 358={r358} 252={r252} 435={r435}')

json.dump({str(k): v for k, v in gpos_map.items()}, open(os.path.join(OUT, 'germline_map.json'), 'w'))
print('\nwrote germline_map.json')
