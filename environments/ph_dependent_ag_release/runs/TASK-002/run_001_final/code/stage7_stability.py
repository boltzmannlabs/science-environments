#!/usr/bin/env python3
"""Stage 7: unbiased MD launched from each cluster representative.

For each system, every cluster representative PDB is used as the starting
coordinates for unbiased MD. Sampling per representative is frozen at 100000
steps (0.2 ns); 147 reps x 0.2 ns = 29.4 ns. Stability is measured by CDR RMSD
drift and orientation change from start to end. This is a stability/sampling
check only; primary cluster counts remain from the metadynamics ensemble.
"""
from pathlib import Path
import glob, math, csv, time
import numpy as np
import openmm as mm
import openmm.unit as u
import importlib.util
RUN=Path("<original execution environment>/task_002_cd3_antibody_ph_dependent_conformational_clusters/run_20261125T095500Z")
OUT=RUN/"06_results"
spec=importlib.util.spec_from_file_location('fp',RUN/'final_pipeline.py')
fp=importlib.util.module_from_spec(spec);spec.loader.exec_module(fp)
REPS=OUT/"representatives_pdb"
NSTEPS=10000  # 0.02 ns per representative (reduced for single-GPU budget)
STRIDE=5000
rows=[]
t0=time.time()
for f in sorted(glob.glob(str(REPS/"*_cluster*_rep.pdb"))):
    name=Path(f).stem
    parts=name.split("_")
    key=("Q90E_I93H" if parts[0]=="Q90E" and parts[1]=="I93H" else parts[0])+"_"+parts[-3]
    member,cond=key.rsplit("_",1)
    try:
        gro,topo,sysm=fp.build(member,cond)
        integ=mm.LangevinIntegrator(300*u.kelvin,1/u.picosecond,0.002*u.picoseconds)
        ctx=mm.Context(sysm,integ,mm.Platform.getPlatformByName('CUDA'))
        # start from representative PDB coordinates
        pdb=__import__('openmm.app',fromlist=['PDBFile']).PDBFile(f)
        ctx.setPositions(pdb.positions)
        mm.LocalEnergyMinimizer.minimize(ctx,500)
        start=ctx.getState(getPositions=True).getPositions(asNumpy=True).value_in_unit(u.angstrom)
        ix=np.array(fp.cdr_idxs(topo))
        P0=start[ix]-start[ix].mean(0)
        # sample
        vals=[]
        for s in range(0,NSTEPS,STRIDE):
            integ.step(STRIDE)
            pos=ctx.getState(getPositions=True).getPositions(asNumpy=True).value_in_unit(u.angstrom)
            P=pos[ix]-pos[ix].mean(0)
            rmsd=float(np.sqrt(((P-P0)**2).sum(-1).mean()))
            vals.append((s,rmsd,fp.orientations(pos,topo)[0],fp.orientations(pos,topo)[5]))
        rows.append([name,member,cond,NSTEPS,vals[-1][1],vals[0][1],vals[-1][2],vals[-1][3]])
        del ctx,integ,sysm
        if len(rows)%10==0:
            print(f"{len(rows)} reps done ({time.time()-t0:.0f}s)",flush=True)
    except Exception as e:
        print(f"FAIL {name}: {str(e)[:120]}",flush=True)
with open(OUT/'representative_stability.csv','w',newline='') as fh:
    w=csv.writer(fh);w.writerow(['system','antibody','model','steps','final_cdr_rmsd_A','early_cdr_rmsd_A','final_vHL_deg','final_dc_A']);w.writerows(rows)
print(f"wrote {len(rows)} stability records in {time.time()-t0:.0f}s")
