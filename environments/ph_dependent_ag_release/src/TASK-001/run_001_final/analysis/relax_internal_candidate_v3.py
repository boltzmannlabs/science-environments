"""Alternative bounded static repair: restrained vacuum minimization, no MD."""
import json,time,random,numpy as np
from pathlib import Path
from openmm import unit,Platform,VerletIntegrator,Context,CustomExternalForce,LocalEnergyMinimizer,XmlSerializer
from openmm.app import PDBFile,Modeller,ForceField,NoCutoff,HBonds
ROOT=Path(__file__).resolve().parents[1]
D=ROOT/'prepared'/'internal_relaxed_v3';D.mkdir(exist_ok=True)
start=time.monotonic();random.seed(42821);np.random.seed(42821)
print('Stage: loading preparation candidate',flush=True)
p=PDBFile(str(ROOT/'prepared/internal_coordinate_repair_v3/W1_internal_rebuilt_heavy_atoms.pdb'))
ff=ForceField('amber14-all.xml')
m=Modeller(p.topology,p.positions)
print('Stage: adding temporary fixed-state hydrogens on CPU',flush=True)
selected=m.addHydrogens(ff,pH=7.0,platform=Platform.getPlatformByName('CPU'))
with (D/'W1_before_min_with_H.pdb').open('w') as h:PDBFile.writeFile(m.topology,m.positions,h,keepIds=True)
print('Stage: building restrained vacuum model',flush=True)
system=ff.createSystem(m.topology,nonbondedMethod=NoCutoff,constraints=HBonds)
original=PDBFile(str(ROOT/'inputs/parent_HL.pdb'))
obs={(a.residue.chain.id,a.residue.id,a.name) for a in original.topology.atoms() if a.name in ('N','CA','C','O')}
f=CustomExternalForce('0.5*k*((x-x0)^2+(y-y0)^2+(z-z0)^2)');f.addGlobalParameter('k',10000.0)
for n in ['x0','y0','z0']:f.addPerParticleParameter(n)
xyz=m.positions.value_in_unit(unit.nanometer)
for a in m.topology.atoms():
    if (a.residue.chain.id,a.residue.id,a.name) in obs:f.addParticle(a.index,list(xyz[a.index]))
system.addForce(f)
(D/'preparation_system.xml').write_text(XmlSerializer.serialize(system))
integrator=VerletIntegrator(0.002*unit.picoseconds)
ctx=Context(system,integrator,Platform.getPlatformByName('CPU'),{'Threads':'4'});ctx.setPositions(m.positions)
e0=ctx.getState(getEnergy=True).getPotentialEnergy().value_in_unit(unit.kilojoule_per_mole)
print(f'Stage: static minimization, maximum 500 iterations; initial energy {e0}',flush=True)
LocalEnergyMinimizer.minimize(ctx,50*unit.kilojoule_per_mole/unit.nanometer,500)
st=ctx.getState(getEnergy=True,getPositions=True)
e1=st.getPotentialEnergy().value_in_unit(unit.kilojoule_per_mole)
assert np.isfinite(e1)
with (D/'W1_static_refined_with_H.pdb').open('w') as h:PDBFile.writeFile(m.topology,st.getPositions(),h,keepIds=True)
heavy=Modeller(m.topology,st.getPositions());heavy.delete([a for a in heavy.topology.atoms() if a.element.symbol=='H'])
with (D/'W1_static_refined_heavy_atoms.pdb').open('w') as h:PDBFile.writeFile(heavy.topology,heavy.positions,h,keepIds=True)
result={'status':'STATIC_REPAIR_EXECUTED_NOT_MD','method':'Amber14-all vacuum NoCutoff, HBonds constraints, observed-backbone positional restraints','k_restraint_kJ_mol_nm2':10000,'iteration_cap':500,'tolerance_kJ_mol_nm':50,'random_seed_for_preparation':42821,'temporary_hydrogen_assignment_pH':7.0,'selected_temporary_variants':[{'chain':r.chain.id,'polymer_position':r.id,'resname':r.name,'variant':v} for r,v in zip(m.topology.residues(),selected) if v is not None],'initial_preparation_energy_kJ_mol':e0,'final_preparation_energy_kJ_mol':e1,'energy_is_physical_objective':False,'energy_note':'Vacuum and restraint energies are repair diagnostics, not PMF, pH preference or binding energies. Iteration cap does not establish convergence.','elapsed_seconds':time.monotonic()-start,'dynamics_steps':0,'production_ready':False,'solvent':'None; this alternative only repairs static geometry; not a production physical model'}
(D/'static_repair_log.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2),flush=True)
