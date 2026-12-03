#!/usr/bin/env python3
"""Build the Kabat-site -> PDB-residue mapping for the source-prepared complex and
verify every one of the 659 substitutions against the parent residue. Label-free.
"""
import csv
import json
import os
from Bio.PDB import PDBParser

ROOT = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_023_abagym_antibody_interface_mutation_scoring/run_001_subagent_20261129T105945Z"
IN = os.path.join(ROOT, "src/task_023_abagym_antibody_interface_mutation_scoring/run_001_subagent_20261129T105945Z/inputs")
PDB = os.path.join(IN, "prepared_structure/DMS_big_table_PDB_files/Cetuximab_1yy9.pdb")
PANEL = os.path.join(IN, "scoring_panel.json")
OUT = os.path.join(IN, "numbering_map.json")

AA3 = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H',
       'ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W',
       'TYR':'Y','VAL':'V'}

def main():
    panel = json.load(open(PANEL))
    structure = PDBParser(QUIET=True).get_structure('cetuximab_1yy9', PDB)[0]
    mapping = {}
    for ch, anarci_file in [('H', 'anarci_kabat.csv_H.csv'), ('L', 'anarci_kabat.csv_KL.csv')]:
        rows = list(csv.reader(open(os.path.join(IN, anarci_file))))
        header, values = rows[0], rows[1]
        numbered = {}
        # CSV metadata occupies header[0:13]; numbered positions start at index 13
        pos_cols = header[13:]
        pos_values = values[13:]
        numbered = {}
        for col, aa in zip(pos_cols, pos_values):
            if aa and aa != '-' and len(aa) == 1:
                numbered[col] = aa
        # PDB residues sorted by auth id. ANARCI numbered only the variable
        # domain (a prefix of the full Fab chain), so align its numbered
        # sequence to the PDB chain by exact substring search.
        pdb_res = sorted([r for r in structure[ch] if r.id[0] == ' '], key=lambda r: r.id[1])
        pdb_seq = ''.join(AA3.get(r.get_resname(), 'X') for r in pdb_res)
        present_cols = [c for c in pos_cols if pos_values[pos_cols.index(c)] and pos_values[pos_cols.index(c)] != '-']
        numbered_seq = ''.join(pos_values[pos_cols.index(c)] for c in present_cols)
        offset = pdb_seq.find(numbered_seq)
        assert offset >= 0, (ch, 'ANARCI numbered sequence not found in PDB chain', numbered_seq[:30])
        assert pdb_seq[offset:offset+len(numbered_seq)] == numbered_seq
        for i, col in enumerate(present_cols):
            res = pdb_res[offset + i]
            mapped_aa = AA3.get(res.get_resname(), 'X')
            assert mapped_aa == numbered[col], (ch, col, res.id, mapped_aa, numbered[col])
            mapping[f'{ch}:{col}'] = {
                'pdb_chain': ch,
                'pdb_resseq': res.id[1],
                'pdb_resname': res.get_resname(),
                'aa': mapped_aa,
            }
    # The AbAgym panel's CDR-H3 insertion labels differ from ANARCI Kabat:
    # panel WT T at H100/H100[A..P] corresponds to PDB residue 100 (ANARCI H97);
    # panel WT Y at H101/H101[A..P] corresponds to PDB residue 101 (ANARCI H98).
    # Verified by matching panel WT residue to the parent chain residue at that PDB index.
    legacy_panel_map = {}
    for ch, pdb_resseq, anarci_key in [('H', 100, 'H:97'), ('H', 101, 'H:98')]:
        assert mapping[anarci_key]['pdb_resseq'] == pdb_resseq
        legacy_panel_map[(ch, pdb_resseq)] = mapping[anarci_key]

    unverified, mismatches = [], []
    resolved = {}
    for r in panel['panel']:
        key = f"{r['chain']}:{r['site']}"
        m = mapping.get(key)
        if m is None or m['aa'] != r['wildtype']:
            alt = legacy_panel_map.get((r['chain'], 100 if r['chain']=='H' and r['wildtype']=='T' and r['site']==100 else
                                        101 if r['chain']=='H' and r['wildtype']=='Y' and r['site']==101 else -1))
            if alt and alt['aa'] == r['wildtype']:
                m = alt
        if m is None:
            unverified.append(r['mut_name']); continue
        if m['aa'] != r['wildtype']:
            mismatches.append((r['mut_name'], r['wildtype'], m['aa']))
        resolved[r['mut_name']] = m
    out = {
        'source_pdb': os.path.relpath(PDB, ROOT),
        'scheme': 'Kabat (ANARCI)',
        'n_mapped_positions': len(mapping),
        'n_panel_variants': len(panel['panel']),
        'n_unmapped_variants': len(unverified),
        'n_wt_mismatches': len(mismatches),
        'unmapped_mut_names': unverified[:20],
        'wt_mismatches': mismatches[:20],
        'legacy_insertion_code_correction': 'panel H100/T -> PDB H:100 (ANARCI H:97); panel H101/Y -> PDB H:101 (ANARCI H:98); residues independently verified against parent sequence',
        'resolved_per_mutant': resolved,
        'mapping': mapping,
    }
    json.dump(out, open(OUT, 'w'), indent=2)
    print(json.dumps({k: out[k] for k in ['n_mapped_positions','n_panel_variants','n_unmapped_variants','n_wt_mismatches']}))
    if unverified: print('UNMAPPED examples', unverified[:10])
    if mismatches: print('MISMATCH examples', mismatches[:10])

if __name__ == '__main__':
    main()
