#!/usr/bin/env python
"""Part 2: mutation ledger, design-chain role assignment, 20-mutation subset check,
sidechain completeness + chi computability, 1L6X symmetry/assembly inspection."""
import os, json, re, glob
import pandas as pd
import numpy as np

RUN = '/home/boltzmann10/new_agent_scienece_env/new_new_sci_env/environments/bispecific_antibody_design/runs/task_005_fc_heterodimer_design/RUN-20261208-001'
OUT = os.path.join(RUN, 'analysis')
inv = json.load(open(os.path.join(OUT, 'inventory.json')))
pub = json.load(open(os.path.join(OUT, 'published_sets.json')))

# corrected KH row from 5DI8 title (T366W knob + T366S/L368A/Y407V hole)
pub['table_s3']['KH']['muts'] = ['T366W', 'T366S', 'L368A', 'Y407V']

# design -> structure mapping with chain-group split from PDB TITLEs (authoritative,
# cross-checked against main text + Table S5/S6)
DESIGN_INFO = {
    '5DJX': dict(design='2.9',  A=['L368M', 'K370E'],        B=['E357A', 'S364G'],        round=1),
    '5DJD': dict(design='5.1',  A=['T366V'],                 B=['Y407F'],                 round=1),
    '5DJ6': dict(design='6.1',  A=['F405W', 'Y407A'],        B=['T366M'],                 round=1),
    '5DJ2': dict(design='7.4',  A=['Y407A'],                 B=['T366V', 'K409V'],        round=1),
    '5DJ8': dict(design='7.7',  A=['Y407A', 'D399M'],        B=['T366V', 'K409I'],        round=1),
    '5DJZ': dict(design='7.8',  A=['Y407A', 'D399M'],        B=['T366V', 'K409V'],        round=1),
    '5DJC': dict(design='8.1',  A=['L368V', 'Y407A'],        B=['T366V', 'K409F'],        round=1),
    '5DJA': dict(design='9.1',  A=['Y407M'],                 B=['T366I'],                 round=1),
    '5DJ0': dict(design='11.2', A=['Y349S', 'K370Y'],        B=['E357D', 'S364Q'],        round=1),
    '5DJY': dict(design='20.8', A=['Y349S', 'T366V', 'K370Y', 'K409V'], B=['E357D', 'S364Q', 'Y407A'], round=2),
    '5DK0': dict(design='20.8.34', A=['Y349S', 'T366M', 'K370Y', 'K409V'], B=['E356G', 'E357D', 'S364Q', 'Y407A'], round=2),
    '5DK2': dict(design='DD-KK', A=['E356K', 'D399K'],       B=['K392D', 'K409D'],        round='published'),
    '5DI8': dict(design='KH',   A=['T366W'],                 B=['T366S', 'L368A', 'Y407V'], round='published'),
    '5DVK': dict(design='7.7-B-homodimer', A=None, B=['T366V', 'K409I'], round='homodimer-ctl'),
    '5DVL': dict(design='20.8.37-A-homodimer', A=['Y349S', 'T366M', 'K370Y', 'K409V'], B=None, round='homodimer-ctl'),
    '5DVM': dict(design='20.8.37-B-homodimer', A=None, B=['E357D', 'S364R', 'Y407A'], round='homodimer-ctl'),
    '5DVN': dict(design='DD-KK-B-homodimer', A=None, B=['K392D', 'K409D'], round='homodimer-ctl'),
    '5DVO': dict(design='DD-KK-B-homodimer-noFcIII', A=None, B=['K392D', 'K409D'], round='homodimer-ctl'),
}
ABLATION = {252: 'E', 253: 'A', 435: 'A'}
FC3_LEN = 13  # Fc-III peptide chains are 13 aa numbered 1-13

def mut_parse(m):
    wt, pos, mt = m[0], int(m[1:-1]), m[-1]
    return wt, pos, mt

# --- template map from 1L6X chain A ---
t1 = inv['1L6X']['chains']['A']['pos_map']
template = {int(k): v for k, v in t1.items()}
print(f"1L6X chain A: {len(template)} residues, range {min(template)}-{max(template)}")

rows = []
per_struct = {}
for pid, info in DESIGN_INFO.items():
    s = inv[pid]
    # Fc chains = std residues >= 100 in CH2-CH3 range; Fc-III = 13aa numbered 1-13
    fc_chains, fc3_chains, other = [], [], []
    for cid, c in s['chains'].items():
        if c['n_std'] == 0:
            other.append(cid); continue
        pos = [int(k) for k in c['pos_map']]
        if c['n_std'] == FC3_LEN and min(pos) <= 20:
            fc3_chains.append(cid)
        elif max(pos) > 330 and c['n_std'] >= 50:
            fc_chains.append(cid)
        elif max(pos) > 330:
            other.append(cid + '(fc_fragment)')
        else:
            other.append(cid)
    per_struct[pid] = dict(design=info['design'], round=info['round'],
                           fc_chains=sorted(fc_chains), fc3_chains=sorted(fc3_chains), other=sorted(other))
    # For each Fc chain: substitutions vs template
    for cid in sorted(fc_chains):
        c = s['chains'][cid]
        pm = {int(k): v for k, v in c['pos_map'].items()}
        subs = []
        for pos, rn in sorted(pm.items()):
            t = template.get(pos)
            if t is None:
                continue  # not in template window -> cannot compare (note separately)
            if rn != t:
                subs.append((pos, t, rn))
        # design-mutation match
        A_set = {mut_parse(m) for m in (info['A'] or [])}
        B_set = {mut_parse(m) for m in (info['B'] or [])}
        abl = {pos: rn for pos, rn in ABLATION.items()}
        matched = []
        for pos, t, rn in subs:
            tag = None
            one = {'ALA': 'A', 'ARG': 'R', 'ASN': 'N', 'ASP': 'D', 'CYS': 'C', 'GLN': 'Q', 'GLU': 'E',
                   'GLY': 'G', 'HIS': 'H', 'ILE': 'I', 'LEU': 'L', 'LYS': 'K', 'MET': 'M', 'PHE': 'F',
                   'PRO': 'P', 'SER': 'S', 'THR': 'T', 'TRP': 'W', 'TYR': 'Y', 'VAL': 'V'}.get(rn, 'X')
            mut_str = f"{t}{pos}{one}"
            if (t, pos, one) in A_set: tag = 'designA'
            elif (t, pos, one) in B_set: tag = 'designB'
            elif pos in abl and rn == abl[pos] and cid in fc_chains: tag = 'ablation'
            else: tag = 'UNEXPLAINED'
            matched.append(dict(struct=pid, design=info['design'], pdb_chain=cid, pos=pos,
                                template_res=t, obs_res=rn, one=one, mut=mut_str, cls=tag))
        for m in matched:
            rows.append(m)

led = pd.DataFrame(rows)
print('\n--- substitution classes per structure ---')
print(led.groupby(['struct', 'cls']).size().unstack(fill_value=0).to_string())
print('\nUNEXPLAINED substitutions:')
print(led[led.cls == 'UNEXPLAINED'].to_string(index=False))

led.to_csv(os.path.join(OUT, 'mutation_ledger_raw.csv'), index=False)
json.dump(per_struct, open(os.path.join(OUT, 'chain_roles.json'), 'w'), indent=1)

# --- sidechain completeness + chi computability for every substitution ---
CHI2_ATOMS = {  # residue -> (chi1 atoms, chi2 atoms) relative to N,CA,CB
    'PHE': (['CB'], ['CG', 'CD1', 'CD2']), 'TYR': (['CB'], ['CG', 'CD1', 'CD2']),
    'TRP': (['CB'], ['CG', 'CD1', 'NE1']), 'HIS': (['CB'], ['CG', 'ND1', 'CD2']),
    'ASP': (['CB'], ['CG', 'OD1', 'OD2']), 'ASN': (['CB'], ['CG', 'OD1', 'ND2']),
    'ILE': (['CB', 'CG1'], ['CG2', 'CD1']), 'LEU': (['CB', 'CG'], ['CD1', 'CD2']),
    'LYS': (['CB', 'CG', 'CD'], ['CE', 'NZ']), 'GLU': (['CB', 'CG', 'CD'], ['OE1', 'OE2']),
    'GLN': (['CB', 'CG', 'CD'], ['OE1', 'NE2']), 'MET': (['CB', 'CG'], ['SD', 'CE']),
    'ARG': (['CB', 'CG', 'CD'], ['NE', 'CZ']), 'SER': (['CB'], []), 'THR': (['CB', 'OG1'], []),
    'VAL': (['CB'], []), 'ALA': (['CB'], []), 'CYS': (['CB'], []),
}
def chi_complete(atoms, resname):
    need1, need2 = CHI2_ATOMS.get(resname, ([], []))
    have1 = all(a in atoms for a in need1) if need1 else True
    have2 = all(a in atoms for a in need2) if need2 else True
    return have1, have2

comp_rows = []
for _, r in led[led.cls.isin(['designA', 'designB', 'ablation'])].iterrows():
    atoms = set(inv[r['struct']]['chains'][r['pdb_chain']]['atomsets'].get(str(r['pos']), []))
    h1, h2 = chi_complete(atoms, r['obs_res'])
    comp_rows.append(dict(struct=r['struct'], chain=r['pdb_chain'], pos=r['pos'], mut=r['mut'],
                          cls=r['cls'], chi1_complete=h1, chi2_complete=h2))
comp = pd.DataFrame(comp_rows)
print('\n--- sidechain completeness of design mutations ---')
print(comp.to_string(index=False))
comp.to_csv(os.path.join(OUT, 'sidechain_completeness.csv'), index=False)

# --- 20-mutation subset: round-1, non-Ala/non-Gly design mutations ---
r1 = comp[comp.struct.isin([p for p, i in DESIGN_INFO.items() if i['round'] == 1]) & comp.cls.isin(['designA', 'designB'])]
nonag = r1[~r1.mut.str.contains('A$|G$')]
print(f"\nround-1 non-Ala/Gly design mutations: {len(nonag)}")
print(nonag.to_string(index=False))
print(f"  with chi1+chi2 complete: {len(nonag[nonag.chi1_complete & nonag.chi2_complete])}")
print(f"  with chi1 complete: {len(nonag[nonag.chi1_complete])}")
json.dump({'nonag_list': nonag.to_dict('records'),
           'count_nonag': int(len(nonag)),
           'count_chi_complete': int(len(nonag[nonag.chi1_complete & nonag.chi2_complete]))},
          open(os.path.join(OUT, 'subset20_check.json'), 'w'), indent=1)
