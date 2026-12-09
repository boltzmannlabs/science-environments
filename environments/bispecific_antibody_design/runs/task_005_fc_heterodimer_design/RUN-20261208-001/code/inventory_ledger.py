#!/usr/bin/env python
"""RUN-20261208-001 task_005 Fc heterodimer design — structure inventory + mutation ledger.

Parses all staged/downloaded PDB files; builds per-chain observed residue maps
(author/EU numbering), SEQADV records, chain-role assignment (design chain A =
Fc-III-binding chain; design chain B = Fc-III-ablated chain carrying M252E/I253A/H435A
per Oakey et al. 2016 crystallization strategy), and classifies every substitution
relative to the 1L6X template and the published Table S3/S5/S6 design-mutation sets.

Outputs (under runs/.../RUN-20261208-001/analysis/):
  inventory.json          raw per-structure parse
  mutation_ledger.csv     every substitution with class + sidechain completeness
  published_sets.json     design mutation sets transcribed from supplement Tables S3/S5/S6 + main text
"""
import os, re, json, glob
from Bio.PDB import PDBParser
from Bio.SeqUtils import seq1
import pandas as pd

RUN = '/home/boltzmann10/new_agent_scienece_env/new_new_sci_env/environments/bispecific_antibody_design/runs/task_005_fc_heterodimer_design/RUN-20261208-001'
OUT = os.path.join(RUN, 'analysis')
os.makedirs(OUT, exist_ok=True)

DIRS = [os.path.join(RUN, 'inputs'), os.path.join(RUN, 'inputs', 'source_structures')]

# ---- published ground truth (supplement-01.txt Tables S3/S5/S6 + main text) ----
# Table S3: design -> PDB, chA/chB mutation lists (column split ambiguous in extraction;
# chain roles resolved from coordinates below).
TABLE_S3 = {
    '2.9':     {'pdb': '5DJX', 'res': 2.25, 'rmsd_1l6x': 0.30, 'rmsd_model': 0.24,
                'muts': ['K370E', 'L368M', 'E357A', 'S364G']},
    '5.1':     {'pdb': '5DJD', 'res': 2.3,  'rmsd_1l6x': 0.28, 'rmsd_model': 0.28,
                'muts': ['T366V', 'Y407F']},
    '6.1':     {'pdb': '5DJ6', 'res': 2.0,  'rmsd_1l6x': 0.23, 'rmsd_model': 0.24,
                'muts': ['Y407A', 'F405W', 'T366M']},
    '7.4':     {'pdb': '5DJ2', 'res': 2.56, 'rmsd_1l6x': 0.24, 'rmsd_model': 0.24,
                'muts': ['Y407A', 'T366V', 'K409V']},
    '7.7':     {'pdb': '5DJ8', 'res': 2.4,  'rmsd_1l6x': 0.29, 'rmsd_model': 0.28,
                'muts': ['Y407A', 'D399M', 'T366V', 'K409I']},
    '7.8':     {'pdb': '5DJZ', 'res': 1.9,  'rmsd_1l6x': 0.32, 'rmsd_model': 0.31,
                'muts': ['Y407A', 'D399M', 'T366V', 'K409V']},
    '8.1':     {'pdb': '5DJC', 'res': 2.1,  'rmsd_1l6x': 0.28, 'rmsd_model': 0.26,
                'muts': ['Y407A', 'T366V', 'L368V', 'K409F']},
    '9.1':     {'pdb': '5DJA', 'res': 2.9,  'rmsd_1l6x': 0.33, 'rmsd_model': 0.33,
                'muts': ['Y407M', 'T366I']},
    '11.2':    {'pdb': '5DJ0', 'res': 2.28, 'rmsd_1l6x': 0.28, 'rmsd_model': 0.28,
                'muts': ['Y349S', 'K370Y', 'E357D', 'S364Q']},
    '20.8':    {'pdb': '5DJY', 'res': 2.15, 'rmsd_1l6x': 0.30, 'rmsd_model': 0.26,
                'muts': ['Y349S', 'K370Y', 'T366V', 'K409V', 'E357D', 'S364Q', 'Y407A']},
    '20.8.34': {'pdb': '5DK0', 'res': 2.3,  'rmsd_1l6x': 0.33, 'rmsd_model': None,
                'muts': ['Y349S', 'K370Y', 'T366M', 'K409V', 'E356G', 'E357D', 'S364Q', 'Y407A']},
    'DD-KK':   {'pdb': '5DK2', 'res': 2.6,  'rmsd_1l6x': 0.27, 'rmsd_model': None,
                'muts': ['K409D', 'K392D', 'D399K', 'E356K']},
    'KH':      {'pdb': '5DI8', 'res': 1.8,  'rmsd_1l6x': 0.24, 'rmsd_model': None,
                'muts': ['T366W', 'T366S', 'L368V', 'Y407A']},  # verify vs SEQADV (KH classically T366S/L368A/Y407V + T366W knob)
}
# round-2 additions derived from main text (20.8 + rational mutations):
TABLE_S3['20.8.37'] = {'pdb': None, 'res': None, 'rmsd_1l6x': None, 'rmsd_model': None,
    'muts': ['Y349S', 'K370Y', 'T366M', 'K409V', 'E357D', 'S364R', 'Y407A'],
    'derived': '20.8 + A_T366M + B_S364R (main text); homodimer crystals 5DVL (chain A) / 5DVM (chain B)'}
# Table S5 chain assignment for 20.8.1 (= 20.8 + A_F405W), left col = chain A:
TABLE_S5_20_8_1 = {'A': ['Y349S', 'K370Y', 'E357D', 'F405W'], 'B': ['T366V', 'K409V', 'S364Q', 'Y407A']}
# Table S6 homodimers:
TABLE_S6 = {
    '7.7_chainB':   {'pdb': '5DVK', 'res': 2.6},
    '20.8.37_chainA': {'pdb': '5DVL', 'res': 1.9},
    '20.8.37_chainB': {'pdb': '5DVM', 'res': 2.95},
    'DD-KK_chainB': {'pdb': '5DVN', 'res': 2.5},
    'DD-KK_chainB_noFcIII': {'pdb': '5DVO', 'res': 2.5},
}
CRYSTAL_STRATEGY_ABLOATION = {252: 'E', 253: 'A', 435: 'A'}  # M252E I253A H435A on design chain B
INTERFACE_WINDOWS = [(346, 357), (364, 368), (390, 397), (405, 409)]  # EU, source Supplemental Methods
DESIGN_PERMITTED = [347, 349, 351, 355, 356, 357, 364, 366, 368, 370, 392, 394, 397, 399, 401, 403, 405, 407, 409]
SIDECHAIN_OPT_ONLY = [352, 353, 395]

def three2one(r):
    try:
        return seq1(r.get_resname())
    except Exception:
        return 'X'

parser = PDBParser(QUIET=True)
inventory = {}
rows = []

pdb_paths = {}
for d in DIRS:
    for p in sorted(glob.glob(os.path.join(d, '*.pdb'))):
        pid = os.path.basename(p)[:-4].upper()
        pdb_paths[pid] = p

print(f'found {len(pdb_paths)} PDB files: {sorted(pdb_paths)}')
expected = ['1L6X'] + [v['pdb'] for v in TABLE_S3.values() if v['pdb']] + [v['pdb'] for v in TABLE_S6.values()]
missing = [e for e in expected if e not in pdb_paths]
print('MISSING:', missing if missing else 'none')

def parse_title(path):
    t = []
    with open(path) as f:
        for line in f:
            if line.startswith('TITLE'):
                t.append(line[10:].strip())
            elif t and (line.startswith('COMPND') or line.startswith('SOURCE') or line.startswith('AUTHOR') or line.startswith('JRNL') or line.startswith('REMARK')):
                break
    return ' '.join(t)

def parse_records(path, prefix):
    out = []
    with open(path) as f:
        for line in f:
            if line.startswith(prefix):
                out.append(line.rstrip())
    return out

for pid, path in sorted(pdb_paths.items()):
    struct = parser.get_structure(pid, path)
    model = list(struct)[0]
    chains = {}
    for ch in model:
        std = [r for r in ch if r.id[0] == ' ']
        het = [r for r in ch if r.id[0] != ' ']
        if not std and not het:
            continue
        pos_map = {}   # auth seqnum -> residue name (first altloc/lowest)
        atomset = {}   # auth seqnum -> set of atom names (std residues only)
        for r in std:
            num = r.id[1]
            pos_map[num] = r.get_resname()
            atomset[num] = set(a.get_id() for a in r)
        chains[ch.id] = {
            'n_std': len(std), 'n_het': len(het),
            'het_names': sorted(set(r.get_resname() for r in het)),
            'first': min(pos_map) if pos_map else None,
            'last': max(pos_map) if pos_map else None,
            'seq': ''.join(three2one(r) for r in std),
            'pos_map': {str(k): v for k, v in pos_map.items()},
            'atomsets': {str(k): sorted(v) for k, v in atomset.items()},
        }
    inventory[pid] = {
        'path': path,
        'title': parse_title(path),
        'n_chains': len(chains),
        'chain_ids': sorted(chains.keys()),
        'chains': chains,
        'seqadv': parse_records(path, 'SEQADV'),
        'het_recs': parse_records(path, 'HET ')[:30],
        'link_recs': parse_records(path, 'LINK'),
    }
    # compact print
    chs = []
    for cid, c in sorted(chains.items()):
        chs.append(f"{cid}:{c['n_std']}aa[{c['first']}-{c['last']}]het{c['n_het']}")
    print(f"{pid} | {inventory[pid]['title'][:95]} | chains: {' '.join(chs)}")

# ---- template (1L6X) position maps ----
tmpl = inventory.get('1L6X')
template_chains = {}
if tmpl:
    for cid, c in tmpl['chains'].items():
        template_chains[cid] = {int(k): v for k, v in c['pos_map'].items()}
print('\n1L6X chain residue counts:', {cid: len(m) for cid, m in template_chains.items()})

# germline reference from P01857 (context only)
germ = ''
fa = os.path.join(RUN, 'inputs', 'source_structures', 'P01857.fasta')
if os.path.exists(fa):
    with open(fa) as f:
        germ = ''.join(l.strip() for l in f if not l.startswith('>'))
print('P01857 len:', len(germ))

json.dump(inventory, open(os.path.join(OUT, 'inventory.json'), 'w'), indent=1)
json.dump({'table_s3': TABLE_S3, 'table_s5_20_8_1': TABLE_S5_20_8_1, 'table_s6': TABLE_S6,
           'crystal_strategy_ablation': {str(k): v for k, v in CRYSTAL_STRATEGY_ABLOATION.items()},
           'interface_windows_eu': INTERFACE_WINDOWS, 'design_permitted': DESIGN_PERMITTED,
           'sidechain_opt_only': SIDECHAIN_OPT_ONLY,
           'source': 'Oakey et al. 2016 Structure, PMC4866497, supplement-01.txt Tables S1-S7 + main text'},
          open(os.path.join(OUT, 'published_sets.json'), 'w'), indent=1)
print('\nwrote inventory.json + published_sets.json')
