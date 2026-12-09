#!/usr/bin/env python
"""Part 4 (clean): definitive mutation ledger with SEQADV-validated classes
(designA/designB/ablation/base_variant/template), sidechain completeness,
crystal chi1/chi2 dihedrals for every design-mutation instance, cross-structure
consistency at shared positions, and the round-1 non-Ala/Gly subset analysis."""
import os, json
import numpy as np
import pandas as pd
from Bio.PDB import PDBParser

RUN = '/home/boltzmann10/new_agent_scienece_env/new_new_sci_env/environments/bispecific_antibody_design/runs/task_005_fc_heterodimer_design/RUN-20261208-001'
OUT = os.path.join(RUN, 'analysis')
INP = os.path.join(RUN, 'inputs')
SS = os.path.join(INP, 'source_structures')
inv = json.load(open(os.path.join(OUT, 'inventory.json')))

THREE2ONE = {'ALA': 'A', 'ARG': 'R', 'ASN': 'N', 'ASP': 'D', 'CYS': 'C', 'GLN': 'Q', 'GLU': 'E',
             'GLY': 'G', 'HIS': 'H', 'ILE': 'I', 'LEU': 'L', 'LYS': 'K', 'MET': 'M', 'PHE': 'F',
             'PRO': 'P', 'SER': 'S', 'THR': 'T', 'TRP': 'W', 'TYR': 'Y', 'VAL': 'V'}
ONE2THREE = {v: k for k, v in THREE2ONE.items()}

# design mutation sets, chain-split from PDB TITLEs (verified vs SEQADV + coordinates)
DESIGN_INFO = {
    '5DJX': dict(design='2.9',  A=['L368M', 'K370E'],        B=['E357A', 'S364G'],        rnd=1, files=[INP, SS]),
    '5DJD': dict(design='5.1',  A=['T366V'],                 B=['Y407F'],                 rnd=1, files=[INP, SS]),
    '5DJ6': dict(design='6.1',  A=['F405W', 'Y407A'],        B=['T366M'],                 rnd=1, files=[INP, SS]),
    '5DJ2': dict(design='7.4',  A=['Y407A'],                 B=['T366V', 'K409V'],        rnd=1, files=[INP, SS]),
    '5DJ8': dict(design='7.7',  A=['Y407A', 'D399M'],        B=['T366V', 'K409I'],        rnd=1, files=[INP, SS]),
    '5DJZ': dict(design='7.8',  A=['Y407A', 'D399M'],        B=['T366V', 'K409V'],        rnd=1, files=[INP, SS]),
    '5DJC': dict(design='8.1',  A=['L368V', 'Y407A'],        B=['T366V', 'K409F'],        rnd=1, files=[INP, SS]),
    '5DJA': dict(design='9.1',  A=['Y407M'],                 B=['T366I'],                 rnd=1, files=[INP, SS]),
    '5DJ0': dict(design='11.2', A=['Y349S', 'K370Y'],        B=['E357D', 'S364Q'],        rnd=1, files=[INP, SS]),
    '5DJY': dict(design='20.8', A=['Y349S', 'T366V', 'K370Y', 'K409V'], B=['E357D', 'S364Q', 'Y407A'], rnd=2, files=[INP, SS]),
    '5DK0': dict(design='20.8.34', A=['Y349S', 'T366M', 'K370Y', 'K409V'], B=['E356G', 'E357D', 'S364Q', 'Y407A'], rnd=2, files=[INP, SS]),
    '5DK2': dict(design='DD-KK', A=['E356K', 'D399K'],       B=['K392D', 'K409D'],        rnd='pub', files=[SS]),
    '5DI8': dict(design='KH',   A=['T366W'],                 B=['T366S', 'L368A', 'Y407V'], rnd='pub', files=[SS]),
    '5DVK': dict(design='7.7B-homodimer', A=[], B=['T366V', 'K409I'], rnd='homodimer', files=[SS]),
    '5DVL': dict(design='20.8.37A-homodimer', A=['Y349S', 'T366M', 'K370Y', 'K409V'], B=[], rnd='homodimer', files=[SS]),
    '5DVM': dict(design='20.8.37B-homodimer', A=[], B=['E357D', 'S364R', 'Y407A'], rnd='homodimer', files=[SS]),
    '5DVN': dict(design='DDKK-B-homodimer', A=[], B=['K392D', 'K409D'], rnd='homodimer', files=[SS]),
    '5DVO': dict(design='DDKK-B-homodimer-noFcIII', A=[], B=['K392D', 'K409D'], rnd='homodimer', files=[SS]),
}
ABLATION = {252: 'E', 253: 'A', 435: 'A'}
BASE_VARIANT = {356: 'E', 358: 'M'}

def parse_mut(m):
    wt, pos, mt = m[0], int(m[1:-1]), m[-1]
    return wt, pos, mt

# ---------- chi definitions: chi1=(N,CA,CB,CX), chi2=(CA,CB,CX,CY) ----------
CHI_DEFS = {
    'PHE': (['N', 'CA', 'CB', 'CG'], ['CA', 'CB', 'CG', 'CD1']),
    'TYR': (['N', 'CA', 'CB', 'CG'], ['CA', 'CB', 'CG', 'CD1']),
    'TRP': (['N', 'CA', 'CB', 'CG'], ['CA', 'CB', 'CG', 'CD1']),
    'HIS': (['N', 'CA', 'CB', 'CG'], ['CA', 'CB', 'CG', 'ND1']),
    'ASP': (['N', 'CA', 'CB', 'CG'], ['CA', 'CB', 'CG', 'OD1']),
    'ASN': (['N', 'CA', 'CB', 'CG'], ['CA', 'CB', 'CG', 'OD1']),
    'THR': (['N', 'CA', 'CB', 'OG1'], ['CA', 'CB', 'OG1', 'CG2']),
    'SER': (['N', 'CA', 'CB', 'OG'], []),
    'CYS': (['N', 'CA', 'CB', 'SG'], []),
    'VAL': (['N', 'CA', 'CB', 'CG1'], []),
    'ILE': (['N', 'CA', 'CB', 'CG1'], ['CA', 'CB', 'CG1', 'CD1']),
    'LEU': (['N', 'CA', 'CB', 'CG'], ['CA', 'CB', 'CG', 'CD1']),
    'MET': (['N', 'CA', 'CB', 'CG'], ['CA', 'CB', 'CG', 'SD']),
    'LYS': (['N', 'CA', 'CB', 'CG'], ['CA', 'CB', 'CG', 'CD']),
    'GLU': (['N', 'CA', 'CB', 'CG'], ['CA', 'CB', 'CG', 'CD']),
    'GLN': (['N', 'CA', 'CB', 'CG'], ['CA', 'CB', 'CG', 'CD']),
    'ARG': (['N', 'CA', 'CB', 'CG'], ['CA', 'CB', 'CG', 'CD']),
    'ALA': ([], []), 'GLY': ([], []), 'PRO': (['N', 'CA', 'CB', 'CG'], ['CA', 'CB', 'CG', 'CD']),
}

def dihedral(p0, p1, p2, p3):
    b0 = p0 - p1
    b1 = p2 - p1
    b2 = p3 - p2
    b1n = b1 / np.linalg.norm(b1)
    v = b0 - np.dot(b0, b1n) * b1n
    w = b2 - np.dot(b2, b1n) * b1n
    x = np.dot(v, w)
    y = np.dot(np.cross(b1n, v), w)
    return np.degrees(np.arctan2(y, x))

def chi_values(res, resname):
    """return (chi1, chi2) in degrees; None if atoms missing"""
    d1, d2 = CHI_DEFS.get(resname, ([], []))
    out = []
    for atoms in (d1, d2):
        if not atoms:
            out.append(None)
            continue
        try:
            pts = [res[a].coord for a in atoms]
        except KeyError:
            out.append(None)
            continue
        out.append(round(float(dihedral(*pts)), 1))
    return out[0], out[1]

# ---------- template ----------
template = {int(k): (THREE2ONE[v] if v in THREE2ONE else v)
            for k, v in inv['1L6X']['chains']['A']['pos_map'].items()}

parser = PDBParser(QUIET=True)
rows = []
for pid, info in DESIGN_INFO.items():
    path = None
    for d in info['files']:
        p = os.path.join(d, pid + '.pdb')
        if os.path.exists(p):
            path = p
            break
    if path is None:
        print(f'!! {pid}: file not found')
        continue
    struct = parser.get_structure(pid, path)
    model = list(struct)[0]
    A_set = {parse_mut(m) for m in info['A']}
    B_set = {parse_mut(m) for m in info['B']}
    # chain composition diagnostic
    cd = []
    for chain in model:
        op = [r.id[1] for r in chain if r.id[0] == ' ' and r.resname in THREE2ONE]
        if op:
            cd.append(f"{chain.id}:n={len(op)},rng={min(op)}-{max(op)}")
    print(f'{pid}: ' + ' | '.join(cd))
    # key-position observations (ablation 252/253/435, base 356/358)
    kp = {}
    for chain in model:
        for res in chain:
            if res.id[0] == ' ' and res.resname in THREE2ONE and res.id[1] in (252, 253, 356, 358, 435):
                kp.setdefault(chain.id, {})[res.id[1]] = THREE2ONE[res.resname]
    print(f'{pid} key-pos obs: {kp}')
    for chain in model:
        cid = chain.id
        # collect observed standard residues with author numbering
        obs = {}
        for res in chain:
            if res.id[0] != ' ':
                continue
            rn = res.resname
            if rn not in THREE2ONE:
                continue
            pos = res.id[1]
            obs[pos] = res
        if not obs or max(obs) < 330 or len(obs) < 50:
            continue  # not an Fc CH2-CH3 chain (fragments, peptides, tags)
        for pos, res in sorted(obs.items()):
            t = template.get(pos)
            if t is None:
                continue
            one = THREE2ONE[res.resname]
            if one == template[pos]:
                cls = 'template'
            else:
                trip = (t[0], pos, one)
                if trip in A_set:
                    cls = 'designA'
                elif trip in B_set:
                    cls = 'designB'
                elif pos in ABLATION and one == ABLATION[pos]:
                    cls = 'ablation'
                elif pos in BASE_VARIANT and one == BASE_VARIANT[pos]:
                    cls = 'base_variant'
                else:
                    cls = 'UNEXPLAINED'
            mut = f'{t}{pos}{one}' if cls != 'template' else ''
            chi1 = chi2 = None
            if cls in ('designA', 'designB', 'ablation', 'base_variant'):
                c1, c2 = chi_values(res, res.resname)
                chi1, chi2 = c1, c2
            rows.append(dict(struct=pid, design=info['design'], rnd=info['rnd'], pdb_chain=cid,
                             pos=pos, template_res=t, mut=mut, cls=cls,
                             chi1=chi1, chi2=chi2))

led = pd.DataFrame(rows)
led.to_csv(os.path.join(OUT, 'mutation_ledger.csv'), index=False)

print('=== class counts per structure ===')
print(led[led.cls != 'template'].groupby(['struct', 'cls']).size().unstack(fill_value=0).to_string())
unx = led[led.cls == 'UNEXPLAINED']
print(f'\nUNEXPLAINED rows: {len(unx)}')
if len(unx):
    print(unx.to_string(index=False))

print('\n=== design mutations with chi (all structures) ===')
dm = led[led.cls.isin(['designA', 'designB'])].copy()
print(dm[['struct', 'design', 'pdb_chain', 'pos', 'mut', 'cls', 'chi1', 'chi2']].to_string(index=False))
dm.to_csv(os.path.join(OUT, 'design_chi_table.csv'), index=False)

# ---------- round-1 non-Ala/Gly subset ----------
r1 = dm[dm.rnd == 1]
nonag = r1[~r1.mut.str[-1].isin(['A', 'G'])]
print(f'\nround-1 design mutations: {len(r1)} instances; non-Ala/Gly: {len(nonag)}')
print(f'unique non-Ala/Gly (pos,mut): {nonag[["pos", "mut"]].drop_duplicates().shape[0]}')
print(nonag[['struct', 'design', 'pdb_chain', 'pos', 'mut', 'chi1', 'chi2']].to_string(index=False))
n_chi1 = nonag.chi1.notna().sum()
n_chi2 = nonag.chi2.notna().sum()
print(f'non-Ala/Gly with chi1 computable: {n_chi1}; with chi2: {n_chi2}')

# cross-structure consistency at shared (pos,mut)
print('\n=== chi consistency at shared mutations across crystals ===')
for (pos, mut), g in nonag.groupby(['pos', 'mut']):
    if len(g) >= 2:
        import itertools
        def circ_spread(vals):
            if len(vals) < 2:
                return None
            d = [min(abs(a - b) % 360, 360 - abs(a - b) % 360)
                 for a, b in itertools.combinations(vals, 2)]
            return round(max(d), 1)
        vals1 = g.chi1.dropna().tolist()
        vals2 = g.chi2.dropna().tolist()
        spread1 = circ_spread(vals1)
        spread2 = circ_spread(vals2)
        structs = g.struct.tolist()
        print(f'{mut}: n={len(g)} structs={structs} chi1={vals1} spread={spread1} chi2={vals2} spread2={spread2}')

json.dump({'round1_design_instances': int(len(r1)),
           'round1_nonag_instances': int(len(nonag)),
           'round1_nonag_unique': int(nonag[['pos', 'mut']].drop_duplicates().shape[0]),
           'round1_nonag_chi1_computable': int(n_chi1),
           'round1_nonag_chi2_computable': int(n_chi2)},
          open(os.path.join(OUT, 'subset_analysis.json'), 'w'), indent=1)
print('\nwrote mutation_ledger.csv, design_chi_table.csv, subset_analysis.json')
