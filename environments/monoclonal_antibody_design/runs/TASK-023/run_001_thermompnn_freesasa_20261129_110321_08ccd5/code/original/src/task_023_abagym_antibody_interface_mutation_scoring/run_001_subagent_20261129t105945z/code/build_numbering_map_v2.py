#!/usr/bin/env python3
"""Resolve panel Kabat-style site labels to PDB residues by WT-identity matching.

The AbAgym panel's CDR-H3 insertion-code labels differ from ANARCI/Kabat.
For each panel site, candidate residues are the ANARCI-mapped position +/- a
window; the parent WT residue identity selects the unique match. Every
substitution is verified against the resulting parent residue. Label-free.
"""
import csv
import json
import os
from collections import defaultdict
from Bio.PDB import PDBParser

ROOT = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_023_abagym_antibody_interface_mutation_scoring/run_001_subagent_20261129T105945Z"
IN = os.path.join(ROOT, "src/task_023_abagym_antibody_interface_mutation_scoring/run_001_subagent_20261129T105945Z/inputs")
PDB = os.path.join(IN, "prepared_structure/DMS_big_table_PDB_files/Cetuximab_1yy9.pdb")
PANEL = os.path.join(IN, "scoring_panel.json")
OUT = os.path.join(IN, "numbering_map_v2.json")
AA3 = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H',
       'ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W',
       'TYR':'Y','VAL':'V'}

def main():
    panel = json.load(open(PANEL))
    structure = PDBParser(QUIET=True).get_structure('cetuximab_1yy9', PDB)[0]
    positions = {}
    for ch, anarci_file in [('H','anarci_kabat.csv_H.csv'), ('L','anarci_kabat.csv_KL.csv')]:
        rows = list(csv.reader(open(os.path.join(IN, anarci_file))))
        header, values = rows[0], rows[1]
        pos_cols, pos_vals = header[13:], values[13:]
        pdb_res = sorted([r for r in structure[ch] if r.id[0]==' '], key=lambda r:r.id[1])
        pdb_seq = ''.join(AA3.get(r.get_resname(),'X') for r in pdb_res)
        present = [(c,v) for c,v in zip(pos_cols,pos_vals) if v and v!='-' and len(v)==1]
        numbered_seq = ''.join(v for _,v in present)
        offset = pdb_seq.find(numbered_seq)
        assert offset >= 0, (ch, 'numbered sequence not in PDB chain')
        for i,(col,aa) in enumerate(present):
            res = pdb_res[offset+i]
            assert AA3.get(res.get_resname(),'X') == aa
            positions[(ch,col)] = {'pdb_chain':ch,'pdb_resseq':res.id[1],'aa':aa}
    order = list(positions)
    panel_sites = defaultdict(set)
    for r in panel['panel']:
        panel_sites[(r['chain'], r['site'])].add(r['wildtype'])
    resolved_sites, unresolved = {}, []
    for (ch, site), wts in panel_sites.items():
        assert len(wts)==1, (ch,site,wts)
        wt = next(iter(wts))
        anchor = str(site)
        candidates = []
        if (ch,anchor) in positions:
            idx = order.index((ch,anchor))
            for key in order[max(0,idx-10):idx+11]:
                if key[0]==ch:
                    candidates.append(positions[key])
        matches = [v for v in candidates if v['aa']==wt]
        if len(matches)==1:
            resolved_sites[(ch,site)] = matches[0]
        else:
            unresolved.append((ch,site,wt,len(matches),[m['pdb_resseq'] for m in matches]))
    out = {
        'source_pdb': os.path.relpath(PDB,ROOT),
        'scheme': 'ANARCI Kabat with WT-identity-verified insertion-code correction',
        'n_numbered_positions': len(positions),
        'n_panel_sites': len(panel_sites),
        'n_resolved_sites': len(resolved_sites),
        'unresolved_sites': unresolved,
        'site_map': {f'{c}:{s}':v for (c,s),v in resolved_sites.items()},
    }
    bad, per_mutant = [], {}
    for r in panel['panel']:
        key=(r['chain'],r['site'])
        if key not in resolved_sites:
            bad.append((r['mut_name'],'no site map')); continue
        m=resolved_sites[key]
        if m['aa']!=r['wildtype']:
            bad.append((r['mut_name'],r['wildtype'],m['aa'])); continue
        per_mutant[r['mut_name']]=m
    out['n_variants_verified']=len(per_mutant)
    out['n_variants_unverified']=len(bad)
    out['unverified_variants']=bad[:30]
    out['per_mutant']=per_mutant
    json.dump(out,open(OUT,'w'),indent=2)
    print(json.dumps({k:out[k] for k in ['n_numbered_positions','n_panel_sites','n_resolved_sites','n_variants_verified','n_variants_unverified']}))
    if unresolved: print('UNRESOLVED sites:',unresolved[:10])
    if bad: print('BAD variants:',bad[:10])

if __name__=='__main__':
    main()
