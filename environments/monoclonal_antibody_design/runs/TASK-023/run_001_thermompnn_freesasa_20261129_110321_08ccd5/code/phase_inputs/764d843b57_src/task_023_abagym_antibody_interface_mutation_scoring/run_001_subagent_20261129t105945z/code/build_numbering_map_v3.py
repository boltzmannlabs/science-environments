#!/usr/bin/env python3
"""Map panel Kabat-style sites to PDB residues via monotonic global alignment.

Builds the panel's implied parent sequence from WT substitution residues at
consecutive site labels, aligns it to the source-prepared PDB chain with
Bio.Align.PairwiseAligner (global, BLOSUM62), then maps every panel site to a
PDB residue by alignment column. Every substitution is verified against the
parent residue at that aligned position. Label-free.
"""
import json
import os
from collections import defaultdict
from Bio import Align
from Bio.Align import substitution_matrices
from Bio.PDB import PDBParser

ROOT = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_023_abagym_antibody_interface_mutation_scoring/run_001_subagent_20261129T105945Z"
IN = os.path.join(ROOT, "src/task_023_abagym_antibody_interface_mutation_scoring/run_001_subagent_20261129T105945Z/inputs")
PDB = os.path.join(IN, "prepared_structure/DMS_big_table_PDB_files/Cetuximab_1yy9.pdb")
PANEL = os.path.join(IN, "scoring_panel.json")
OUT = os.path.join(IN, "numbering_map_v3.json")
AA3 = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H',
       'ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W',
       'TYR':'Y','VAL':'V'}

def main():
    panel = json.load(open(PANEL))
    structure = PDBParser(QUIET=True).get_structure('cetuximab_1yy9', PDB)[0]
    aligner = Align.PairwiseAligner()
    aligner.mode = 'global'
    aligner.substitution_matrix = substitution_matrices.load('BLOSUM62')
    aligner.open_gap_score = -10
    aligner.extend_gap_score = -0.5
    out = {'source_pdb': os.path.relpath(PDB, ROOT),
           'scheme': 'pairwise-global-alignment of panel implied parent to source-prepared chain',
           'chain_alignments': {}, 'site_map': {}, 'per_mutant': {}}
    for ch in ['H','L']:
        pdb_res = sorted([r for r in structure[ch] if r.id[0]==' '], key=lambda r:r.id[1])
        pdb_seq = ''.join(AA3.get(r.get_resname(),'X') for r in pdb_res)
        # Build a sparse "parent" string: WT residue at each site label, in order,
        # using 'X' filler so alignment preserves relative ordering.
        sites = sorted({(r['site']) for r in panel['panel'] if r['chain']==ch})
        wt_by_site = {}
        for r in panel['panel']:
            if r['chain']==ch: wt_by_site[r['site']]=r['wildtype']
        parent = ''.join(wt_by_site[s] for s in sites)
        aln = aligner.align(pdb_seq, parent)[0]
        # alignment object: aligned[0] = pdb indices, aligned[1] = parent indices
        pdb_idx, par_idx = aln.aligned
        site_to_pdb = {}
        for (ps,pe),(qs,qe) in zip(pdb_idx,par_idx):
            for k in range(qe-qs):
                site_to_pdb[sites[qs+k]] = pdb_res[ps+k]
        out['chain_alignments'][ch] = {
            'pdb_length': len(pdb_seq), 'parent_site_count': len(sites),
            'alignment_score': float(aln.score),
            'n_sites_aligned': len(site_to_pdb),
            'site_labels': sites,
            'mapped_pdb_resseq': {str(s): site_to_pdb[s].id[1] for s in sites if s in site_to_pdb},
        }
        for s,pdb_r in site_to_pdb.items():
            out['site_map'][f'{ch}:{s}'] = {'pdb_chain':ch,'pdb_resseq':pdb_r.id[1],
                                           'pdb_resname':pdb_r.get_resname(),'aa':AA3.get(pdb_r.get_resname(),'X')}
    bad=[]
    for r in panel['panel']:
        key=f"{r['chain']}:{r['site']}"
        m=out['site_map'].get(key)
        if not m or m['aa']!=r['wildtype']:
            bad.append((r['mut_name'],r['wildtype'],m['aa'] if m else None)); continue
        out['per_mutant'][r['mut_name']]=m
    out['n_variants_verified']=len(out['per_mutant'])
    out['n_variants_unverified']=len(bad)
    out['unverified_variants']=bad[:30]
    for ch in ['H','L']:
        print(ch,out['chain_alignments'][ch]['alignment_score'],out['chain_alignments'][ch]['mapped_pdb_resseq'])
    json.dump(out,open(OUT,'w'),indent=2)
    print(json.dumps({'n_verified':out['n_variants_verified'],'n_unverified':out['n_variants_unverified'],'bad_examples':bad[:5]}))

if __name__=='__main__':
    main()
