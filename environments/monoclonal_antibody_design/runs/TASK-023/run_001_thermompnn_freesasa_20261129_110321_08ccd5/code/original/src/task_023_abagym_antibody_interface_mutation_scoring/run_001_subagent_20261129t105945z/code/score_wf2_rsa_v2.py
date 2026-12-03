#!/usr/bin/env python3
"""WF2: position-only relative solvent accessibility (RSA) baseline, in-complex.

Label-free. Uses freesasa.calcBioPDB on the full prepared complex so each
antibody residue's SASA reflects its actual interface context. RSA = SASA /
Miller maximum ASA for the wild-type residue type. Predicted disruptive score
= -RSA (more buried => more disruptive). Ties by position are expected.
"""
import json
import os
import hashlib
from datetime import datetime, timezone
import freesasa
from Bio.PDB import PDBParser

ROOT = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_023_abagym_antibody_interface_mutation_scoring/run_001_subagent_20261129T105945Z"
IN = os.path.join(ROOT, "src/task_023_abagym_antibody_interface_mutation_scoring/run_001_subagent_20261129T105945Z/inputs")
PDB = os.path.join(IN, "prepared_structure/DMS_big_table_PDB_files/Cetuximab_1yy9.pdb")
RAW = os.path.join(ROOT, "results/task_023_abagym_antibody_interface_mutation_scoring/run_001_subagent_20261129T105945Z/raw")
MAX_ASA = {'A':121,'R':265,'N':187,'D':187,'C':148,'Q':198,'E':223,'G':97,'H':216,
           'I':195,'L':191,'K':236,'M':203,'F':228,'P':154,'S':143,'T':163,'W':249,'Y':236,'V':165}

def sha256(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        for b in iter(lambda:f.read(65536),b''): h.update(b)
    return h.hexdigest()

def main():
    panel=json.load(open(os.path.join(IN,'scoring_panel.json')))
    nmap=json.load(open(os.path.join(IN,'numbering_map_anarci.json')))
    whole=PDBParser(QUIET=True).get_structure('x',PDB)
    st=whole[0]
    result=freesasa.calcBioPDB(whole)
    # Map (chain, resseq) -> in-complex total SASA
    res_area={}
    for chain in st:
        for res in chain:
            if res.id[0]!=' ': continue
            try:
                area=result.residueArea(chain.id, res.id[1], res.id[2]).total
                res_area[(chain.id,int(res.id[1]))] = float(area)
            except Exception as e:
                pass
    scores,failures={},{}
    for r in panel['panel']:
        m=nmap['per_mutant'][r['mut_name']]
        ch,resseq=m['pdb_chain'],m['pdb_resseq']
        area=res_area.get((ch,resseq))
        if area is None:
            failures[r['mut_name']]='residue SASA unavailable'; continue
        rsa=area/MAX_ASA[m['aa']]
        scores[r['mut_name']]={'mut_name':r['mut_name'],'chain':ch,'pdb_resseq':resseq,
            'wildtype':m['aa'],'in_complex_sasa_angstrom2':area,
            'wildtype_rsa':float(rsa),'predicted_disruptive_score':float(-rsa)}
    out={'workflow_id':'WF2_rsa_accessibility',
         'tool':'freesasa.calcBioPDB (Shrake-Rupley, in-complex) / Miller max ASA',
         'structure':os.path.relpath(PDB,ROOT),'structure_sha256':sha256(PDB),
         'panel_sha256':sha256(os.path.join(IN,'scoring_panel.json')),
         'generated_at_utc':datetime.now(timezone.utc).isoformat(timespec='seconds'),
         'score_direction':'predicted_disruptive_score = -RSA; buried (low RSA) more disruptive; position ties expected',
         'n_requested':len(panel['panel']),'n_scored':len(scores),'n_failed':len(failures),
         'scores':scores,'failures':failures}
    p=os.path.join(RAW,'WF2_rsa_scores.json')
    json.dump(out,open(p,'w'),indent=2)
    print(json.dumps({'out':p,'sha256':sha256(p),'n_scored':len(scores),'n_failed':len(failures),
                      'n_residues_with_area':len(res_area)}))

if __name__=='__main__':
    main()
