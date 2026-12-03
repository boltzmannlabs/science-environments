#!/usr/bin/env python3
"""Add PD-1 antigen chain C to the already-verified cleaned VH/VL complexes."""
import os, csv, hashlib, datetime, json
from Bio.PDB import MMCIFParser, PDBParser
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_021_abdesign_antibody_binding_retention/run_002_cleanledger_20261129T113300Z"
SRC=os.path.join(ROOT,"src/task_021_abdesign_antibody_binding_retention/run_001_subagent_20261129T105945Z")
ST=os.path.join(SRC,"inputs/structures")
AA1={'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
wt=list(csv.DictReader(open(os.path.join(SRC,"inputs/original/datasets_wt.csv"))))
report={}
for pdb in ('5GGS','6XKR'):
    base=os.path.join(ST,f"{pdb}_HV_LV_v2.pdb")
    lines=[l for l in open(base) if l.startswith('ATOM')]
    struct=next(iter(MMCIFParser(QUIET=True).get_structure('r',os.path.join(ST,f"{pdb}.cif"))))
    antseq=[r for r in wt if r.get('dataset')=='AbDesign' and r.get('pdb_name')==pdb][0]['antigen_sequence']
    best=None
    for ch in struct:
        if ch.id in ('A','B'): continue
        seq=''.join(AA1.get(r.resname,'X') for r in ch if r.id[0]==' ')
        if len(seq)<50: continue
        ident=sum(a==b for a,b in zip(seq,antseq))/max(len(seq),len(antseq))
        if best is None or ident>best[0]: best=(ident,ch.id,len(seq))
    if best is None or best[0]<0.5: raise RuntimeError(f'{pdb}: antigen chain not found: {best}')
    ident,acid,alen=best
    ant=next(ch for ch in struct if ch.id==acid)
    n=len(lines); out=list(lines)
    added=0
    for res in ant:
        if res.id[0]!=' ': continue
        for atom in res:
            if atom.element.upper() in ('H','D'): continue
            n+=1; added+=1
            x,y,z=atom.coord
            prefix=f"ATOM  {n:5d} {atom.get_name():<4s}{res.resname:>3s}"
            line=prefix+'  C'+f"{added:4d}    {x:8.3f}{y:8.3f}{z:8.3f}{1.0:6.2f}{20.0:6.2f}          {atom.element:>2s}"
            assert line[21]=='C'
            out.append(line)
    path=os.path.join(ST,f"{pdb}_VH_VL_PD1.pdb")
    open(path,'w').write('\n'.join(out)+'\nTER\nEND\n')
    report[pdb]={'antigen_source_chain':acid,'antigen_identity':round(ident,4),'antigen_atoms':added,
                 'path':path,'sha256':hashlib.sha256(open(path,'rb').read()).hexdigest()}
json.dump({'created_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'complexes':report},
          open(os.path.join(SRC,'inputs/antigen_complex_build.json'),'w'),indent=2)
print(report)
