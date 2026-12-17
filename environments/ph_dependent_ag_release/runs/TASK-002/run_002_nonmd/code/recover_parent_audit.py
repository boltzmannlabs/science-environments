"""Recover only post-minimization audit; never repeat completed minimization."""
from pathlib import Path
import json,hashlib,datetime
import numpy as np
import openmm as mm
from openmm import unit as u
from openmm.app import PDBFile
B=Path('.');R=B/'runs/TASK-002/run_002_nonmd';D=R/'systems_v3_centered/parent_ph74'
assert not (D/'verification.json').exists()
state=mm.XmlSerializer.deserialize((D/'minimized_state.xml').read_text());system=mm.XmlSerializer.deserialize((D/'system_preparation.xml').read_text())
p=PDBFile(str(D/'protein_minimized.pdb'));start=PDBFile(str(D/'solvated_initial.pdb'))
caps=[r for r in p.topology.residues() if r.name in ['NH2','NHE']];assert len(caps)==2
assert all(sorted(a.element.symbol for a in r.atoms())==['H','H','N'] for r in caps)
np_protein=p.topology.getNumAtoms();nb=next(f for f in system.getForces() if isinstance(f,mm.NonbondedForce))
charge=float(sum(nb.getParticleParameters(i)[0].value_in_unit(u.elementary_charge) for i in range(np_protein)));total=float(sum(nb.getParticleParameters(i)[0].value_in_unit(u.elementary_charge) for i in range(system.getNumParticles())));assert abs(total)<1e-4
pos=state.getPositions(asNumpy=True).value_in_unit(u.nanometer);energy=float(state.getPotentialEnergy().value_in_unit(u.kilojoule_per_mole))
lengths=np.diag(np.asarray(start.topology.getPeriodicBoxVectors().value_in_unit(u.nanometer)))
init=np.asarray(start.positions.value_in_unit(u.nanometer));clearance=float(np.minimum(init[:np_protein],lengths-init[:np_protein]).min());assert clearance>=1.5
sg=[(a.residue.chain.id,a.residue.id,z.residue.chain.id,z.residue.id,float(np.linalg.norm(pos[a.index]-pos[z.index])*10)) for a,z in p.topology.bonds() if a.name==z.name=='SG'];assert len(sg)==4
assert np.isfinite(pos).all() and np.isfinite(energy)
assert state.getTime().value_in_unit(u.picosecond)==0
platform=mm.Platform.getPlatformByName('OpenCL');integrator=mm.VerletIntegrator(.002*u.picoseconds);ctx=mm.Context(system,integrator,platform,{'Precision':'mixed','DeviceIndex':'0'});ctx.setState(state);assert ctx.getStepCount()==0
forces=ctx.getState(getForces=True).getForces(asNumpy=True).value_in_unit(u.kilojoule_per_mole/u.nanometer)
record={'member':'parent','condition':'ph74','status':'STATIC_MINIMIZATION_EXECUTED_NOT_EQUILIBRATED','atoms':system.getNumParticles(),'protein_atoms':np_protein,'water_residues':sum(r.name=='HOH' for r in start.topology.residues()),'protein_charge_e':charge,'total_charge_e':total,'box_lengths_nm':lengths.tolist(),'initial_minimum_clearance_nm':clearance,'initial_energy_after_constraint_projection_kJ_mol':None,'final_preparation_energy_kJ_mol':energy,'energy_interpretation':'Restrained preparation energy only, not a binding/free energy or condition preference.','max_force_kJ_mol_nm':float(np.linalg.norm(forces,axis=1).max()),'full_minimization_convergence_asserted':False,'minimization_iteration_cap':100,'minimization_elapsed_s':None,'disulfide_distances_A':sg,'NHE_caps':len(caps),'native_cap_residue_name':'NH2 (OpenMM PDB alias of NHE template)','new_MD_steps':ctx.getStepCount(),'context_time_ps':0.,'platform':{k:platform.getPropertyValue(ctx,k) for k in platform.getPropertyNames()},'recovery':'The minimizer and native state/coordinate writes completed before a post-processing assertion rejected the NH2 naming alias. Validate actual N/H/H cap chemistry and zero charge. Original failure retained; minimization was not repeated. Initial energy/timing were not saved before the assertion and remain null rather than invented.'}
(D/'verification.json').write_text(json.dumps(record,indent=2)+'\n');print(json.dumps(record,indent=2))
