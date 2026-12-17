"""Recover interrupted static output writes without repeating minimization."""
from pathlib import Path
import datetime,hashlib,json,os,shutil
import numpy as np
import openmm as mm
from openmm import unit as u
from openmm.app import PDBFile,Modeller
B=Path('.');R=B/'runs/TASK-002/run_002_nonmd';D=R/'systems_v3_centered/parent_ph50'
A=R/'logs/interruption_20261204';A.mkdir(parents=True,exist_ok=True)
def sha(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def atomic(p,text):
 tmp=p.with_name(p.name+'.writing')
 with tmp.open('w') as f:f.write(text);f.flush();os.fsync(f.fileno())
 os.replace(tmp,p)
 fd=os.open(str(p.parent),os.O_DIRECTORY);os.fsync(fd);os.close(fd)
# Save all empty remnants byte-for-byte before replacing only empty output metadata.
empty=[]
for root in [R/'prepared',R/'systems_v3_centered']:
 for p in root.rglob('*'):
  if p.is_file() and p.stat().st_size==0:
   dest=A/p.relative_to(R);dest.parent.mkdir(parents=True,exist_ok=True)
   if not dest.exists():shutil.copy2(p,dest)
   empty.append({'original':str(p),'preserved_copy':str(dest),'sha256':sha(p)})
record={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'event':'Resumed after orphaned tool command and process loss; no scientific process was found running','empty_artifacts_preserved':empty,'repeat_policy':'Do not repeat completed parent minimizations. Rebuild only missing/unrecoverable hydration/setup artifacts for other members, recording their interrupted attempts.'}
atomic(A/'interruption_record.json',json.dumps(record,indent=2)+'\n')
assert (D/'verification.json').stat().st_size==0
solv=PDBFile(str(D/'solvated_minimized.pdb'));initial=PDBFile(str(D/'solvated_initial.pdb'))
system=mm.XmlSerializer.deserialize((D/'system_preparation.xml').read_text())
assert solv.topology.getNumAtoms()==system.getNumParticles()
reg=json.loads((D/'charge_registry.json').read_text());nres=len(reg)
residues=list(solv.topology.residues());protein_res=residues[:nres];protein_atoms=[a for r in protein_res for a in r.atoms()];np_protein=len(protein_atoms)
assert protein_res[-1].name in ['NH2','NHE']
nb=next(f for f in system.getForces() if isinstance(f,mm.NonbondedForce))
protein_charge=float(sum(nb.getParticleParameters(i)[0].value_in_unit(u.elementary_charge) for i in range(np_protein)));total_charge=float(sum(nb.getParticleParameters(i)[0].value_in_unit(u.elementary_charge) for i in range(system.getNumParticles())))
assert abs(protein_charge-14)<1e-4 and abs(total_charge)<1e-4
platform=mm.Platform.getPlatformByName('OpenCL');integ=mm.VerletIntegrator(.002*u.picoseconds);ctx=mm.Context(system,integ,platform,{'Precision':'mixed','DeviceIndex':'0'})
ctx.setPositions(solv.positions);before=np.asarray(solv.positions.value_in_unit(u.nanometer));ctx.applyConstraints(1e-6)
state=ctx.getState(getPositions=True,getEnergy=True,getForces=True);pos=state.getPositions(asNumpy=True).value_in_unit(u.nanometer)
assert ctx.getStepCount()==0 and state.getTime().value_in_unit(u.picosecond)==0 and np.isfinite(pos).all()
energy=float(state.getPotentialEnergy().value_in_unit(u.kilojoule_per_mole));assert np.isfinite(energy)
state_path=D/'minimized_state_recovered_from_PDB.xml';atomic(state_path,mm.XmlSerializer.serialize(state))
mod=Modeller(solv.topology,pos*u.nanometer);mod.delete([a for a in solv.topology.atoms() if a.index>=np_protein])
protein_path=D/'protein_minimized_recovered.pdb';tmp=protein_path.with_name(protein_path.name+'.writing')
with tmp.open('w') as f:PDBFile.writeFile(mod.topology,mod.positions,f,keepIds=True);f.flush();os.fsync(f.fileno())
os.replace(tmp,protein_path)
caps=[r for r in mod.topology.residues() if r.name in ['NH2','NHE']];assert len(caps)==2
assert all(sorted(a.element.symbol for a in r.atoms())==['H','H','N'] for r in caps)
ss=[(a.residue.chain.id,a.residue.id,z.residue.chain.id,z.residue.id,float(np.linalg.norm(pos[a.index]-pos[z.index])*10)) for a,z in solv.topology.bonds() if a.name==z.name=='SG'];assert len(ss)==4
lengths=np.diag(np.asarray(initial.topology.getPeriodicBoxVectors().value_in_unit(u.nanometer)));initial_pos=np.asarray(initial.positions.value_in_unit(u.nanometer));clearance=float(np.minimum(initial_pos[:np_protein],lengths-initial_pos[:np_protein]).min());assert clearance>=1.5-1e-6
output={'member':'parent','condition':'ph50','status':'STATIC_MINIMIZATION_COORDINATES_RECOVERED_NOT_EQUILIBRATED','atoms':system.getNumParticles(),'protein_atoms':np_protein,'water_residues':sum(r.name=='HOH' for r in solv.topology.residues()),'protein_charge_e':protein_charge,'total_charge_e':total_charge,'box_lengths_nm':lengths.tolist(),'initial_minimum_clearance_nm':clearance,'initial_energy_after_constraint_projection_kJ_mol':None,'final_preparation_energy_kJ_mol':energy,'energy_interpretation':'Single-point reevaluation of saved minimized PDB after constraint projection. Rounded-coordinate recovery, not the missing original full-precision state. Not a free/binding energy or pH preference.','max_force_kJ_mol_nm':float(np.linalg.norm(state.getForces(asNumpy=True).value_in_unit(u.kilojoule_per_mole/u.nanometer),axis=1).max()),'full_minimization_convergence_asserted':False,'minimization_iteration_cap':100,'minimization_elapsed_s':None,'disulfide_distances_A':ss,'NHE_caps':len(caps),'new_MD_steps':0,'context_time_ps':0.,'platform':{k:platform.getPropertyValue(ctx,k) for k in platform.getPropertyNames()},'protein_coordinate_path':str(protein_path),'state_path':str(state_path),'source_minimized_PDB_sha256':sha(D/'solvated_minimized.pdb'),'recovery_constraint_projection_max_atom_displacement_nm':float(np.linalg.norm(pos-before,axis=1).max()),'recovery':'Original minimization is not repeated. Full-precision XML/protein/verification writes were empty after interruption. Preserve them and recover a static state from complete minimized PDB; initial energy and elapsed time remain null.'}
atomic(D/'verification.json',json.dumps(output,indent=2)+'\n')
print(json.dumps(output,indent=2))
