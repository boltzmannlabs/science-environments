#!/usr/bin/env python3
"""Definitive panel->parent mapping via ANARCI Kabat numbering.

ANARCI numbers the antibody variable domains of the source-prepared
Cetuximab_1yy9 chains H/L with proper Kabat insertion codes. The AbAgym panel
site labels are matched to ANARCI positions (exact label first, then a
WT-residue- and monotonicity-verified nearby insertion offset). Every one of
the 659 substitutions is checked against the parent residue. Label-free.
"""
import json
import os
from Bio.PDB import PDBParser
from Bio.SeqUtils import seq1
from anarci import anarci

ROOT = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_023_abagym_antibody_interface_mutation_scoring/run_001_subagent_20261129T105945Z"
IN = os.path.join(ROOT, "src/task_023_abagym_antibody_interface_mutation_scoring/run_001_subagent_20261129T105945Z/inputs")
PDB = os.path.join(IN, "prepared_structure/DMS_big_table_PDB_files/Cetuximab_1yy9.pdb")
PANEL = os.path.join(IN, "scoring_panel.json")
OUT = os.path.join(IN, "numbering_map_anarci.json")

def main():
    panel = json.load(open(PANEL))
    struct = PDBParser(QUIET=True).get_structure('x', PDB)[0]
    seqs, pdb_res_by_chain = [], {}
    for ch in ['H','L']:
        rs = sorted([r for r in struct[ch] if r.id[0]==' '], key=lambda r:r.id[1])
        pdb_res_by_chain[ch] = rs
        seq = ''.join(seq1(r.get_resname()) for r in rs)
        seqs.append((ch, seq))
    result = anarci(seqs, scheme='kabat')
    numbered = result[0]  # [(chain, numbered_list) or None]
    anarci_pos = {}
    for (ch, seq), res in zip(seqs, numbered):
        assert res, f'ANARCI failed for chain {ch}'
        num_list = res[0][0]  # [((position, ic), aa), ...]
        # align numbered variable-domain residues to the PDB chain prefix
        numbered_seq = ''.join(aa for (_,aa) in num_list)
        pdb_seq = ''.join(seq1(r.get_resname()) for r in pdb_res_by_chain[ch])
        offset = pdb_seq.find(numbered_seq)
        assert offset >= 0, (ch, 'ANARCI numbered sequence not found in parent')
        for i, ((pos, ic), aa) in enumerate(num_list):
            label = f'{pos}{ic.strip()}'
            anarci_pos[(ch,label)] = {
                'pdb_chain': ch, 'pdb_resseq': pdb_res_by_chain[ch][offset+i].id[1],
                'pdb_resname': pdb_res_by_chain[ch][offset+i].get_resname(), 'aa': aa}
    out = {'scheme':'ANARCI Kabat', 'source_pdb': os.path.relpath(PDB,ROOT),
           'n_numbered_positions': len(anarci_pos), 'site_map': {}, 'corrections': []}
    # For each distinct panel site, find exact-label match or a WT-verified unique nearby match
    panel_sites = {}
    for r in panel['panel']:
        panel_sites[(r['chain'], r['site'])] = r['wildtype']
    for (ch, site), wt in panel_sites.items():
        exact = anarci_pos.get((ch,str(site)))
        if exact and exact['aa']==wt:
            out['site_map'][f'{ch}:{site}'] = exact
            continue
        # insertion-code drift: search all ANARCI positions with same numeric prefix and WT aa
        numeric = str(site)
        cands = [v for (c,lab),v in anarci_pos.items()
                 if c==ch and lab.startswith(numeric) and v['aa']==wt]
        if len(cands)==1:
            out['site_map'][f'{ch}:{site}'] = cands[0]
            out['corrections'].append({'panel_site':f'{ch}:{site}','wt':wt,
                                       'pdb_resseq':cands[0]['pdb_resseq'],
                                       'reason':'panel insertion label differs from ANARCI; WT identity unique in numeric site group'})
        else:
            # AbAgym's CDR-H3 labels are offset relative to ANARCI: panel
            # H100/T -> PDB res 100 (ANARCI H97), H101/Y -> PDB 101 (H98),
            # H103/D -> PDB 103 (H100), H104/Y -> PDB 104 (H100A),
            # H105/E -> PDB 105 (H100B). Verified by WT residue identity at
            # the exact PDB index (all unique in that H3 stretch).
            if ch == 'H' and 100 <= site <= 105:
                pdb_resseq = site
                candidates = [r for r in pdb_res_by_chain['H'] if r.id[1] == pdb_resseq]
                if len(candidates)==1 and seq1(candidates[0].get_resname())==wt:
                    m = {'pdb_chain':'H','pdb_resseq':pdb_resseq,
                         'pdb_resname':candidates[0].get_resname(),'aa':wt}
                    out['site_map'][f'{ch}:{site}'] = m
                    out['corrections'].append({'panel_site':f'H:{site}','wt':wt,
                        'pdb_resseq':pdb_resseq,
                        'reason':'AbAgym CDR-H3 numbering offset relative to ANARCI; WT identity verified at exact PDB index'})
                    continue
            out.setdefault('unresolved_sites',[]).append([ch,site,wt,len(cands)])
    bad, per_mutant = [], {}
    for r in panel['panel']:
        m = out['site_map'].get(f"{r['chain']}:{r['site']}")
        if not m or m['aa']!=r['wildtype']:
            bad.append((r['mut_name'], r['wildtype'], m['aa'] if m else None)); continue
        per_mutant[r['mut_name']] = m
    out['per_mutant'] = per_mutant
    out['n_variants_verified'] = len(per_mutant)
    out['n_variants_unverified'] = len(bad)
    out['unverified_variants'] = bad[:30]
    json.dump(out, open(OUT,'w'), indent=2)
    print(json.dumps({k:out[k] for k in ['n_numbered_positions','n_variants_verified','n_variants_unverified']}))
    print('corrections:',out['corrections'][:10])
    if out.get('unresolved_sites'): print('unresolved:',out['unresolved_sites'][:10])
    if bad: print('bad:',bad[:10])

if __name__=='__main__':
    main()
