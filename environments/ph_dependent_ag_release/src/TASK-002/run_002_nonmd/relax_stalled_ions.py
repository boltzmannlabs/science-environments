"""Static ion-only then full minimization of a diagnosed stalled case; no MD."""
from pathlib import Path
import json,os,time
import numpy as np
import openmm as mm
from openmm import unit as u
from openmm.app import PDBFile,Modeller
B=Path('.');R=B/'runs/TASK-002/run_002_nonmd';src=R/'systems_v6_isosteric_double/Q90E_ph74';D=R/'systems_v8_ion_relaxation/Q90E_ph74';D.mkdir(parents=True,exist_ok=False)
system=mm.XmlSerializer.deserialize((src/'system_preparation.xml').read_text());saved=mm.XmlSerializer.deserialize((src/'minimized_state.xml').read_text());pdb=PDBFile(str(src/'solvated_minimized.pdb'));atoms=list(pdb.topology.atoms());pos=saved.getPositions(asNumpy=True).value_in_unit(u.nanometer)
ion_ids=[a.index for a in atoms if a.residue.name in ['NA','CL']];assert ion_ids
ions=set(ion_ids);fixed=np.array([a.index for a in atoms if a.index not in ions])
pre=mm.XmlSerializer.deserialize(mm.XmlSerializer.serialize(system))
for i in range(pre.getNumConstraints()-1,-1,-1):pre.removeConstraint(i)
for i in fixed:pre.setParticleMass(int(i),0)
platform=mm.Platform.getPlatformByName('OpenCL');props={'Precision':'mixed','DeviceIndex':'0'}
integ=mm.VerletIntegrator(.002*u.picoseconds);ctx=mm.Context(pre,integ,platform,props);ctx.setPositions(pos*u.nanometer)
native_initial=ctx.getState(getPositions=True).getPositions(asNumpy=True).value_in_unit(u.nanometer)
e0=float(ctx.getState(getEnergy=True).getPotentialEnergy().value_in_unit(u.kilojoule_per_mole));t=time.monotonic();mm.LocalEnergyMinimizer.minimize(ctx,100,200)
s=ctx.getState(getPositions=True,getEnergy=True);ion_pos=s.getPositions(asNumpy=True).value_in_unit(u.nanometer);fixed_displacement=float(np.linalg.norm(ion_pos[fixed]-native_initial[fixed],axis=1).max());assert fixed_displacement<1e-10
pre_e=float(s.getPotentialEnergy().value_in_unit(u.kilojoule_per_mole));assert ctx.getStepCount()==0
(D/'ion_only_state.xml').write_text(mm.XmlSerializer.serialize(s));del ctx,integ
integ=mm.VerletIntegrator(.002*u.picoseconds);ctx=mm.Context(system,integ,platform,props);ctx.setPositions(ion_pos*u.nanometer);ctx.applyConstraints(1e-6);mm.LocalEnergyMinimizer.minimize(ctx,100,100)
state=ctx.getState(getPositions=True,getEnergy=True,getForces=True);out=state.getPositions(asNumpy=True).value_in_unit(u.nanometer);energy=float(state.getPotentialEnergy().value_in_unit(u.kilojoule_per_mole));assert np.isfinite(out).all() and np.isfinite(energy) and ctx.getStepCount()==0
(D/'system_preparation.xml').write_text(mm.XmlSerializer.serialize(system));(D/'minimized_state.xml').write_text(mm.XmlSerializer.serialize(state))
with (D/'solvated_minimized.pdb').open('w') as f:PDBFile.writeFile(pdb.topology,out*u.nanometer,f,keepIds=True)
nprotein=json.loads((src/'verification.json').read_text())['protein_atoms'];mod=Modeller(pdb.topology,out*u.nanometer);mod.delete([a for a in pdb.topology.atoms() if a.index>=nprotein])
with (D/'protein_minimized.pdb').open('w') as f:PDBFile.writeFile(mod.topology,mod.positions,f,keepIds=True)
record=json.loads((src/'verification.json').read_text());record.update(source_verification=str(src/'verification.json'),status='STATIC_ION_RELAXATION_AND_MINIMIZATION_EXECUTED_NOT_EQUILIBRATED',source_energy_kJ_mol=e0,ion_only_final_energy_kJ_mol=pre_e,final_preparation_energy_kJ_mol=energy,max_force_kJ_mol_nm=float(np.linalg.norm(state.getForces(asNumpy=True).value_in_unit(u.kilojoule_per_mole/u.nanometer),axis=1).max()),new_MD_steps=0,context_time_ps=0.,additional_ion_only_iterations_cap=200,additional_full_minimization_iterations_cap=100,fixed_nonion_displacement_nm=fixed_displacement,full_minimization_convergence_asserted=False,adaptation='The prior stalled case had a 1.8047-A periodic Cl--water-O contact. Minimize only ions with all nonions frozen, without constraints in the frozen diagnostic copy, then restore the original full physical system/constraints/masses and minimize. All source artifacts retained. Supplemental treatment is not a matched ensemble or a reason to rank variants.',platform={k:platform.getPropertyValue(ctx,k) for k in platform.getPropertyNames()},minimization_elapsed_s=time.monotonic()-t)
record['disulfide_distances_A']=[(a.residue.chain.id,a.residue.id,z.residue.chain.id,z.residue.id,float(np.linalg.norm(out[a.index]-out[z.index])*10)) for a,z in mod.topology.bonds() if a.name==z.name=='SG']
record['energy_change_kJ_mol']=energy-e0
record['initial_energy_after_constraint_projection_kJ_mol']=e0
(D/'verification.json').write_text(json.dumps(record,indent=2)+'\n');print(json.dumps(record,indent=2))
