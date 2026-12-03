#!/usr/bin/env python3
"""PREP-00: build paired scoring panel from the UNLABELED frozen panel only.

Reads panel_unlabeled.csv, raw_download/4zfg_hla.pdb and parent_sequences.json.
Never reads evaluation_labels_QUARANTINED.csv or any binding_score column.
Writes inputs/panel_paired_for_scoring.csv and inputs/metadata_scoring.json.
"""
import json, os, sys
from collections import Counter
import pandas as pd
from Bio.PDB import PDBParser

BASE = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
IN = os.path.join(BASE, 'inputs')
RAW = os.path.join(IN, 'raw_download')

panel = pd.read_csv(os.path.join(IN, 'panel_unlabeled.csv'))
parents = json.load(open(os.path.join(IN, 'parent_sequences.json')))
h0, l0 = parents['parent_heavy_chain'], parents['parent_light_chain']
bg = parents['lc_background_heavy_chain']

def diff(a, b):
    return [(i, x, y) for i, (x, y) in enumerate(zip(a, b)) if x != y]

# Template chain sequences from 4ZFG PDB (CA atoms, unique residues, insertion-aware id)
struct = PDBParser(QUIET=True).get_structure('4zfg', os.path.join(RAW, '4zfg_hla.pdb'))[0]
chain_seq = {}
for ch in ('H', 'L', 'A'):
    residues = sorted([r for r in struct[ch] if r.id[0] == ' ' and r.has_id('CA')], key=lambda r: (r.id[1], r.id[2]))
    chain_seq[ch] = ''.join(Bio3to1(r.get_resname()) for r in residues) if False else None

from Bio.Data import IUPACData
three_to_one = IUPACData.protein_letters_3to1_extended
for ch in ('H', 'L', 'A'):
    residues = sorted([r for r in struct[ch] if r.id[0] == ' ' and r.has_id('CA')], key=lambda r: (r.id[1], r.id[2]))
    chain_seq[ch] = ''.join(three_to_one.get(r.get_resname().capitalize(), 'X') for r in residues)

tmpl_h, tmpl_l = chain_seq['H'], chain_seq['L']
assert len(tmpl_h) == len(h0) == 215, (len(tmpl_h), len(h0))
assert len(tmpl_l) == len(l0) == 213, (len(tmpl_l), len(l0))
assert tmpl_l == l0, '4ZFG chain L must equal panel parent light'
hd = diff(h0, tmpl_h)
assert hd == [(52, 'L', 'P'), (56, 'C', 'Y')], hd  # 0-based 52/56 == residues 53/57

rows = []
excluded = []
for r in panel.itertuples(index=False):
    H, L = r.heavy_chain_seq, r.light_chain_seq
    # build full paired construct (WT fill-in for the unmutated chain)
    if L == l0:
        full_h, full_l = H, l0
    elif H == bg or True:  # light mutants (paired or L_only) use their own heavy
        full_h, full_l = H, L
    # CONSTANT-OFFSET INVARIANT: differences from the WT PARENT must equal the
    # declared mutation count; any further difference vs the TEMPLATE may occur
    # only at the two offset positions (52,56 = residues 53,57), where the
    # template carries P/Y and the panel parent carries L/C.  A mutation at
    # one of those positions legitimately replaces the offset residue.
    dh_parent = diff(h0, full_h)
    dl_parent = diff(l0, full_l)
    dh_template = diff(tmpl_h, full_h)
    dl_template = diff(tmpl_l, full_l)
    offset_positions = {52, 56}
    extra_template_positions = {i for i, a, b in dh_template} - {i for i, a, b in dh_parent}
    counts_ok = (len(dh_parent) == r.heavy_mutations_vs_parent and
                 len(dl_parent) == r.light_mutations_vs_parent)
    numbering_ok = extra_template_positions.issubset(offset_positions) and len(dl_template) == len(dl_parent)
    ok = counts_ok and numbering_ok
    status = 'ok' if ok else 'excluded_numbering_mismatch'
    if status != 'ok':
        excluded.append({'candidate_id': r.row_id, 'reason': status,
                         'dh_template': dh_template[:20], 'dl_template': dl_template[:20],
                         'dh_parent': dh_parent[:20], 'dl_parent': dl_parent[:20]})
    rows.append({'candidate_id': r.row_id, 'construct_class': r.variant_class,
                 'heavy_chain_seq': full_h, 'light_chain_seq': full_l,
                 'source_heavy_mutations': len(dh_parent),
                 'source_light_mutations': len(dl_parent),
                 'template_heavy_diff_count': len(dh_template), 'template_light_diff_count': len(dl_template),
                 'mapping_status': status})

out = pd.DataFrame(rows)
out.to_csv(os.path.join(IN, 'panel_paired_for_scoring.csv'), index=False)
json.dump(excluded, open(os.path.join(IN, 'panel_mapping_exclusions.json'), 'w'), indent=2)

meta = {'5a12_ang2': {
    'pdb': '4zfg_hla',
    'pdb_path': os.path.join(RAW, '4zfg_hla.pdb'),
    'heavy_chain': 'H', 'light_chain': 'L', 'antigen_chains': ['A'],
    'affinity_data': [os.path.join(IN, 'panel_paired_for_scoring.csv')],
    'receptor_chains': ['A'], 'ligand_chains': ['H', 'L'],
    'chain_order': ['H', 'L', 'A'], 'epitope_chain': 'A', 'paratope_chain': 'H'}}
json.dump(meta, open(os.path.join(IN, 'metadata_scoring.json'), 'w'), indent=2)

summary = {'rows': len(out), 'classes': out.construct_class.value_counts().to_dict(),
           'mapping_ok': int((out.mapping_status == 'ok').sum()),
           'excluded': len(excluded),
           'template_heavy_len': len(tmpl_h), 'template_light_len': len(tmpl_l),
           'template_antigen_len': len(chain_seq['A']),
           'template_heavy_seq': tmpl_h, 'template_light_seq': tmpl_l}
json.dump(summary, open(os.path.join(IN, 'prep_summary.json'), 'w'), indent=2)
print(json.dumps(summary, indent=2))
if excluded:
    print('FIRST EXCLUSIONS', json.dumps(excluded[:5], indent=2)[:2000])
    sys.exit(2)
