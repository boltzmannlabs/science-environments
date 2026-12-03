#!/usr/bin/env python3
"""WF2: position-only relative solvent accessibility (RSA) baseline.

Label-free. Computes FreeSASA relative accessibility of the wild-type residue
in the prepared cetuximab/EGFR complex at each mutated antibody position.
Predicted disruptive score = -RSA (buried positions more disruptive).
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
# Miller maximum ASA values (A^2) used by freesasa for relative accessibility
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
    structure=PDBParser(QUIET=True).get_structure('x',PDB)[0]
    # Per-residue accessibility via calcCoord with atom radii (see below).
    scores,failures={},{}
    # Build atom-slice per target residue using Biopython coordinates + freesasa.calcCoord with selector
    from Bio.PDB import PDBParser as PP
    st=PP(QUIET=True).get_structure('x',PDB)[0]
    for r in panel['panel']:
        m=nmap['per_mutant'][r['mut_name']]
        ch,resseq=m['pdb_chain'],m['pdb_resseq']
        target=st[ch][(' ',resseq,' ')]
        atoms=[a for a in target if a.element!='H']
        coords=[[a.coord[0],a.coord[1],a.coord[2]] for a in atoms]
        radii=[freesasa.Classifier().radius(a.get_name(), target.get_resname()) for a in atoms]
        try:
            area=freesasa.calcCoord(coords,radii).totalArea()
            rsa=area/MAX_ASA[m['aa']]
            scores[r['mut_name']]={'mut_name':r['mut_name'],'chain':ch,'pdb_resseq':resseq,
                'wildtype':m['aa'],'wildtype_rsa':float(rsa),
                'predicted_disruptive_score':float(-rsa)}
        except Exception as e:
            failures[r['mut_name']]=str(e)[:200]
    out={'workflow_id':'WF2_rsa_accessibility','tool':'freesasa per-residue SASA / Miller max ASA',
         'structure':os.path.relpath(PDB,ROOT),'structure_sha256':sha256(PDB),
         'panel_sha256':sha256(os.path.join(IN,'scoring_panel.json')),
         'generated_at_utc':datetime.now(timezone.utc).isoformat(timespec='seconds'),
         'score_direction':'predicted_disruptive_score = -RSA; lower RSA = more buried = more disruptive',
         'n_requested':len(panel['panel']),'n_scored':len(scores),'n_failed':len(failures),
         'scores':scores,'failures':failures}
    p=os.path.join(RAW,'WF2_rsa_scores.json')
    json.dump(out,open(p,'w'),indent=2)
    print(json.dumps({'out':p,'sha256':sha256(p),'n_scored':len(scores),'n_failed':len(failures)}))

if __name__=='__main__':
    main()
