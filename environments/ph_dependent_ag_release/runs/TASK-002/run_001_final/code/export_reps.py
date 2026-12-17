#!/usr/bin/env python3
"""Export all cluster representatives (.npy) as PDB with matching topology."""
from pathlib import Path
import glob
import numpy as np
import openmm.unit as u
import openmm.app as app
RUN=Path("<original execution environment>/task_002_cd3_antibody_ph_dependent_conformational_clusters/run_20261125T095500Z")
OUT=RUN/"06_results"/"representatives_pdb"; OUT.mkdir(parents=True,exist_ok=True)
topcache={}
def topo_for(key):
    if key not in topcache:
        g=app.GromacsGroFile(str(RUN/"07_systems"/key/"ions.gro"))
        top=app.Topology(); ch={}
        for i,rid in enumerate(g.residueIds):
            rn=g.residueNames[i]
            c='H' if (rn not in ('SOL','HOH','NA','CL','Na+','Cl-') and int(rid)>=212) else ('L' if rn not in ('SOL','HOH','NA','CL','Na+','Cl-') else 'W')
            if c not in ch: ch[c]=top.addChain(c)
            r=top.addResidue(rn,ch[c],str(rid))
            el=g.elements[i] if i<len(g.elements) else app.element.carbon
            top.addAtom(g.atomNames[i],el,r,str(i+1))
        topcache[key]=top
    return topcache[key]
count=0
for f in sorted(glob.glob(str(OUT.parent/"*_cluster*_rep.npy"))):
    name=Path(f).stem                      # e.g. parent_ph74_cluster1_rep
    parts=name.split("_")
    key=("Q90E_I93H" if parts[0]=="Q90E" and parts[1]=="I93H" else parts[0])+"_"+parts[-3]  # pH tag
    pos=np.load(f)*u.angstrom
    top=topo_for(key)
    if len(pos)!=top.getNumAtoms():
        print("SKIP",name,"atoms",len(pos),"vs",top.getNumAtoms()); continue
    with open(OUT/f"{name}.pdb","w") as fh:
        app.PDBFile.writeFile(top,pos,fh)
    count+=1
print(f"wrote {count} representative PDB files to {OUT}")
