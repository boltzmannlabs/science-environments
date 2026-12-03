#!/usr/bin/env python3
"""WF2: in-complex relative solvent accessibility (RSA) baseline.

Label-free. Uses FreeSASA Shrake-Rupley on ALL heavy atoms of the prepared
complex with element-derived radii (robust to the source PDB's nonstandard atom
names). RSA = residue SASA / Miller maximum ASA. Predicted disruptive score
= -RSA. Position ties are expected and reported.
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
ELEMENT_RADIUS = {'C':1.70,'N':1.55,'O':1.52,'S':1.80,'H':1.20,'P':1.80}

def sha256(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        for b in iter(lambda:f.read(65536),b''): h.update(b)
    return h.hexdigest()

def main():
    panel=json.load(open(os.path.join(IN,'scoring_panel.json')))
    nmap=json.load(open(os.path.join(IN,'numbering_map_anarci.json')))
    st=PDBParser(QUIET=True).get_structure('x',PDB)[0]
    coords, radii, owner = [], [], []
    for chain in st:
        for res in chain:
            if res.id[0]!=' ': continue
            for atom in res:
                if atom.element in ('H',): continue
                r=ELEMENT_RADIUS.get(atom.element)
                if not r: continue
                coords.extend([float(atom.coord[0]),float(atom.coord[1]),float(atom.coord[2])])
                radii.append(r)
                owner.append((chain.id,int(res.id[1])))
    result=freesasa.calcCoord(coords,radii)
    res_area={}
    for (ch,resseq),a in zip(owner,[result.atomArea(j) for j in range(len(owner))]):
        res_area[(ch,resseq)]=res_area.get((ch,resseq),0.0)+float(a)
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
         'tool':'freesasa.calcCoord Shrake-Rupley on full complex, element radii, Miller max ASA',
         'structure':os.path.relpath(PDB,ROOT),'structure_sha256':sha256(PDB),
         'panel_sha256':sha256(os.path.join(IN,'scoring_panel.json')),
         'generated_at_utc':datetime.now(timezone.utc).isoformat(timespec='seconds'),
         'score_direction':'predicted_disruptive_score = -RSA; buried (low RSA) more disruptive; position ties expected',
         'n_requested':len(panel['panel']),'n_scored':len(scores),'n_failed':len(failures),
         'n_atoms':len(radii),'n_residues_with_area':len(res_area),
         'scores':scores,'failures':failures}
    p=os.path.join(RAW,'WF2_rsa_scores.json')
    json.dump(out,open(p,'w'),indent=2)
    print(json.dumps({'out':p,'sha256':sha256(p),'n_scored':len(scores),'n_failed':len(failures),
                      'n_atoms':len(radii),'n_residues_with_area':len(res_area)}))

if __name__=='__main__':
    main()
