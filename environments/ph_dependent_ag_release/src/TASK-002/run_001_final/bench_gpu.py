#!/usr/bin/env python3
"""Benchmark OpenMM CUDA speed: clean PDBFixer build + explicit ions + solvate."""
import time
import openmm as mm
import openmm.unit as u
from openmm.app import PDBFile, ForceField, Modeller, HBonds, PME
from pdbfixer import PDBFixer
RUN = "<original execution environment>/task_002_cd3_antibody_ph_dependent_conformational_clusters/run_20261125T095500Z"
t0=time.time()
fx=PDBFixer(filename=RUN+"/inputs/parent_HL.pdb")
fx.findMissingResidues(); fx.findNonstandardResidues(); fx.replaceNonstandardResidues()
fx.removeHeterogens(True)
fx.findMissingAtoms(); fx.addMissingAtoms()
import openmmforcefields, os as _os
IONFF = _os.path.join(_os.path.dirname(openmmforcefields.__file__), 'ffxml/amber/ions/ionsjc_tip3p.xml')
ff=ForceField('amber14-all.xml','tip3p.xml',IONFF)
m=Modeller(fx.topology,fx.positions)
m.addHydrogens(ff,pH=7.4)
m.addSolvent(ff,model='tip3p',padding=1.5*u.nanometer,ionicStrength=0*u.molar)
resnames=set(r.name for r in m.topology.residues())
print("resnames",sorted(resnames),flush=True)
sysm=ff.createSystem(m.topology,nonbondedMethod=PME,nonbondedCutoff=1.0*u.nanometer,
                     constraints=HBonds,rigidWater=True,removeCMMotion=True)
print("built",sysm.getNumParticles(),"particles in %.1fs"%(time.time()-t0),flush=True)
for name in ['CUDA','OpenCL']:
    try:
        p=mm.Platform.getPlatformByName(name)
        if name=='CUDA': p.setPropertyDefaultValue('Precision','mixed')
        integ=mm.LangevinIntegrator(300*u.kelvin,1/u.picosecond,0.002*u.picoseconds)
        ctx=mm.Context(sysm,integ,p)
        ctx.setPositions(m.positions)
        mm.LocalEnergyMinimizer.minimize(ctx,100)
        t1=time.time(); integ.step(1000); dt=time.time()-t1
        e=ctx.getState(getEnergy=True).getPotentialEnergy()
        print(name,"1000 steps in %.2fs -> %.1f ns/day; E=%s"%(dt, (2e-3*1000/dt)*86400, e),flush=True)
    except Exception as ex:
        print(name,"FAIL",str(ex)[:300],flush=True)
