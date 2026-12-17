"""Static preparation adaptation only: temporary fixed protonation, NOT CpH MD."""
import json,time
from pathlib import Path
from openmm import unit, Platform, VerletIntegrator, Context, CustomExternalForce, LocalEnergyMinimizer
from openmm.app import PDBFile, Modeller, ForceField, NoCutoff, HBonds
ROOT=Path(__file__).resolve().parents[1];D=ROOT/'prepared'/'pdbfixer_candidate'
start=time.monotonic();p=PDBFile(str(D/'W1_repaired_heavy_atoms.pdb'))
ff=ForceField('amber14-all.xml','implicit/gbn2.xml')
m=Modeller(p.topology,p.positions)
# Temporary preparation-only assignment. Do not use these states as production CpH assignments.
m.addHydrogens(ff,pH=7.0,platform=Platform.getPlatformByName('CPU'))
system=ff.createSystem(m.topology,nonbondedMethod=NoCutoff,constraints=HBonds)
original=PDBFile(str(ROOT/'inputs'/'parent_HL.pdb'))
observed_backbone={(a.residue.chain.id,a.residue.id,a.name) for a in original.topology.atoms() if a.name in ('N','CA','C','O')}
restraint=CustomExternalForce('0.5*k*((x-x0)^2+(y-y0)^2+(z-z0)^2)')
restraint.addGlobalParameter('k',1000.0)
for key in ('x0','y0','z0'):restraint.addPerParticleParameter(key)
pos=m.positions.value_in_unit(unit.nanometer)
for a in m.topology.atoms():
    if (a.residue.chain.id,a.residue.id,a.name) in observed_backbone:
        restraint.addParticle(a.index,list(pos[a.index]))
system.addForce(restraint)
integrator=VerletIntegrator(0.002*unit.picoseconds)
context=Context(system,integrator,Platform.getPlatformByName('CPU'),{'Threads':'4'})
context.setPositions(m.positions)
e0=context.getState(getEnergy=True).getPotentialEnergy().value_in_unit(unit.kilojoule_per_mole)
LocalEnergyMinimizer.minimize(context,10.0*unit.kilojoule_per_mole/unit.nanometer,1000)
state=context.getState(getEnergy=True,getPositions=True)
e1=state.getPotentialEnergy().value_in_unit(unit.kilojoule_per_mole)
# Save full and heavy-only candidate, never overwrite earlier candidate.
with (D/'W1_static_refined_with_H.pdb').open('w') as h:PDBFile.writeFile(m.topology,state.getPositions(),h,keepIds=True)
heavy=Modeller(m.topology,state.getPositions());heavy.delete([a for a in heavy.topology.atoms() if a.element and a.element.symbol=='H'])
with (D/'W1_static_refined_heavy_atoms.pdb').open('w') as h:PDBFile.writeFile(heavy.topology,heavy.positions,h,keepIds=True)
result={'status':'STATIC_REFINEMENT_ONLY','physical_model':'amber14-all.xml + implicit/gbn2.xml','temporary_addHydrogens_pH':7.0,'protonation_note':'Temporary fixed-state assignment for static repair only; not production protonation or pH-dependent evidence','restraint_k_kJ_mol_nm2':1000.0,'restrained_selection':'Observed parent N,CA,C,O atoms','max_minimizer_iterations':1000,'tolerance_kJ_mol_nm':10.0,'initial_energy_kJ_mol':e0,'final_energy_kJ_mol':e1,'energy_note':'Preparation diagnostics only; NOT conformational PMF or binding free energy','elapsed_seconds':time.monotonic()-start,'dynamics_steps':0,'production_ready':False}
(D/'static_refinement_log.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
