"""Prepare and minimize ten fixed-state systems, with zero MD steps.
Native force-field/topology/coordinates are retained. Never treats minimization
as an ensemble or a substitute for constant-pH MD/metadynamics.
"""
from pathlib import Path
import argparse,csv,datetime,hashlib,json,os,random,sys,time,traceback
import numpy as np
import openmm as mm
from openmm import unit as u
from openmm.app import PDBFile,Modeller,ForceField,PME,HBonds,element
B=Path('.');RUN='run_002_nonmd'
S=B/'src/TASK-002'/RUN;R=B/'runs/TASK-002'/RUN;O=B/'results/TASK-002'/RUN;C=B/'config/tasks/TASK-002'/RUN
PLATFORM=mm.Platform.getPlatformByName('OpenCL');PROPS={'Precision':'double','DeviceIndex':'0'}
FF=ForceField('amber14/protein.ff14SB.xml','amber14/tip3p.xml')
MEMBERS=['parent','T89D','Q90E','I93H','Q90E_I93H']
base={('L',61):'GLU',('L',166):'GLU',('L',194):'HIS',('H',10):'GLU',('H',154):'GLU',('H',170):'HIS'}
extra={'parent':{},'T89D':{('L',95):'ASP'},'Q90E':{('L',96):'GLU'},'I93H':{('L',99):'HIS'},'Q90E_I93H':{('L',96):'GLU',('L',99):'HIS'}}
labels={('L',61):'L55',('L',166):'L161',('L',194):'L189',('H',10):'H10',('H',154):'H152',('H',170):'H168',('L',95):'L89',('L',96):'L90',('L',99):'L93'}

def sha(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def atomic_text(p,text):
 tmp=p.with_name(p.name+'.writing')
 with tmp.open('w') as f:f.write(text);f.flush();os.fsync(f.fileno())
 os.replace(tmp,p)
 fd=os.open(str(p.parent),os.O_DIRECTORY);os.fsync(fd);os.close(fd)
def dump(p,obj):atomic_text(p,json.dumps(obj,indent=2)+'\n')
def writepdb(p,top,pos):
 tmp=p.with_name(p.name+'.writing')
 with tmp.open('w') as f:PDBFile.writeFile(top,pos,f,keepIds=True);f.flush();os.fsync(f.fileno())
 os.replace(tmp,p)
 fd=os.open(str(p.parent),os.O_DIRECTORY);os.fsync(fd);os.close(fd)
policy={'scope':'Non-MD solvated fixed-state preparation/minimization; not parental titration or equilibrium sampling','force_field':'OpenMM amber14/protein.ff14SB.xml','water':'amber14/tip3p.xml (TIP3P, not SPC)','temperature_K':300,'future_pressure_bar':1.01325,'timestep_fs_if_dynamics_were_run':2,'new_MD_steps':0,'hydrogen_constraints':'HBonds','nonbonded':'PME, cutoff 1.0 nm','box':'Matched orthorhombic vectors per member from the union bounds of both hydrogenated states plus 3.4 nm. Apply one common rigid translation to center both states before solvation; require initial clearance at least 1.5 nm. Original coordinates preserved.','ions':'0.15 M NaCl with neutralizing ions; native TIP3P ion parameters','protonation':'Six task sites plus introduced sites are imposed GLH/ASH/HIP at acidic label and GLU/ASP/HIE at physiological label; all other histidines HIE and other protonation assignments fixed using the same 7.4 hydrogen-building call. Imposed labels are not sampled titration.','minimization':'At most 100 L-BFGS iterations, tolerance 100 kJ/mol/nm, periodic-distance restraints on all protein backbone N/CA/C/O with k=1000 kJ/mol/nm^2; preparation only, not a full convergence assertion','minimization_restraints':'Stored explicitly in system_preparation.xml; not a released production Hamiltonian. Barostat is configured but never steps.','platform':'OpenCL double, NVIDIA RTX 3060','seeds':'Hydrogen construction 73291; solvent/ion placement 73291 plus member index*10 plus condition index','safety':'No integrator.step, Simulation.step or energy-to-affinity conversion occurs; context time and step count must remain zero.','numerical_adaptation':'Use double precision for this atom-repair branch. A mixed-precision trial returned a finite 0.2602 kJ/mol increase for a roughly -975841 kJ/mol whole-system energy and triggered an unjustified absolute-energy assertion before output writes. Retain the failed evidence; report actual energy descent as a diagnostic, not a pass/fail gate; no original restart tolerance or physical parameter changed.','isosteric_reconstruction':'Correct modeled GLU L96 OE2 by mapping deposited GLN NE2, without changing other heavy coordinates. Same 100-iteration minimization budget and physical model; old failed branches retained.','adaptation':'Initial clearance check incorrectly assumed that deposited coordinates were centered in the periodic box. Retain original failed attempt, then explicitly translate copies into a declared centered box; do not alter thresholds or source geometry.'}
if not (C/'nonmd_physical_protocol_v6_isosteric_double.json').exists():dump(C/'nonmd_physical_protocol_v6_isosteric_double.json',policy)
else:assert json.loads((C/'nonmd_physical_protocol_v6_isosteric_double.json').read_text())==policy

def hydrogenate(member,condition):
 d=R/'prepared_isosteric'/member;dest=d/(condition+'_hydrogenated.pdb')
 if dest.exists() and dest.stat().st_size:return PDBFile(str(dest))
 if dest.exists():assert (R/'logs/interruption_20261204'/dest.relative_to(R)).exists(),'Preserve interrupted zero-length output before rebuilding hydration'
 source=PDBFile(str(d/'capped_heavy.pdb'));mod=Modeller(source.topology,source.positions)
 imposed={**base,**extra[member]};variants=[];registry=[]
 for res in mod.topology.residues():
  key=(res.chain.id,int(res.id));variant='HIE' if res.name=='HIS' else None
  if key in imposed:
   assert res.name==imposed[key],(key,res.name,imposed[key])
   if imposed[key]=='HIS':variant='HIP' if condition=='ph50' else 'HIE'
   elif condition=='ph50':variant={'ASP':'ASH','GLU':'GLH'}[imposed[key]]
  variants.append(variant)
  registry.append({'member':member,'condition':condition,'chain':res.chain.id,'coordinate_number':res.id,'residue':res.name,'task_label':labels.get(key,''),'variant_requested':variant,'imposed_site':key in imposed,'introduced_site':key in extra[member]})
 random.seed(73291);np.random.seed(73291)
 selected=mod.addHydrogens(FF,pH=7.4,variants=variants,platform=PLATFORM)
 assert len(selected)==len(registry)
 for rec,value in zip(registry,selected):rec['native_selected_variant']=value
 writepdb(dest,mod.topology,mod.positions);dump(d/(condition+'_hydrogen_registry.json'),registry)
 return PDBFile(str(dest))

def prepare(member,condition,a,b,member_index):
 d=R/'systems_v6_isosteric_double'/f'{member}_{condition}';d.mkdir(parents=True,exist_ok=True)
 if (d/'verification.json').exists():return json.loads((d/'verification.json').read_text())
 assert not (d/'attempt_started.json').exists(),f'Unresolved existing attempt must be diagnosed before replay: {d}'
 dump(d/'attempt_started.json',{'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'new_MD_steps':0})
 try:
  source=a if condition=='ph74' else b;mod=Modeller(source.topology,source.positions)
  np_protein=mod.topology.getNumAtoms()
  pa=np.asarray(a.positions.value_in_unit(u.nanometer),dtype=float);pb=np.asarray(b.positions.value_in_unit(u.nanometer),dtype=float)
  low=np.minimum(pa.min(axis=0),pb.min(axis=0));high=np.maximum(pa.max(axis=0),pb.max(axis=0));lengths=high-low+3.4
  translation=.5*lengths-.5*(low+high)
  mod.positions=(np.asarray(source.positions.value_in_unit(u.nanometer),dtype=float)+translation)*u.nanometer
  box=tuple(mm.Vec3(*(np.eye(3)[j]*lengths[j]))*u.nanometer for j in range(3))
  random.seed(73291+member_index*10+(condition=='ph50'));np.random.seed(73291+member_index*10+(condition=='ph50'))
  mod.addSolvent(FF,model='tip3p',boxVectors=box,ionicStrength=.15*u.molar,positiveIon='Na+',negativeIon='Cl-',neutralize=True)
  initial=np.asarray(mod.positions.value_in_unit(u.nanometer),dtype=float);clearance=float(np.minimum(initial[:np_protein],lengths-initial[:np_protein]).min())
  assert clearance>=1.5-1e-6,(member,condition,clearance)
  system=FF.createSystem(mod.topology,nonbondedMethod=PME,nonbondedCutoff=1.0*u.nanometer,constraints=HBonds,rigidWater=True,removeCMMotion=True)
  nb=next(f for f in system.getForces() if isinstance(f,mm.NonbondedForce))
  protein_charge=float(sum(nb.getParticleParameters(i)[0].value_in_unit(u.elementary_charge) for i in range(np_protein)))
  total_charge=float(sum(nb.getParticleParameters(i)[0].value_in_unit(u.elementary_charge) for i in range(system.getNumParticles())))
  assert abs(total_charge)<1e-4,total_charge
  reg=json.loads((R/'prepared_isosteric'/member/(condition+'_hydrogen_registry.json')).read_text())
  atom_by_res={}
  for res in list(mod.topology.residues())[:len(reg)]:atom_by_res[(res.chain.id,res.id)]=list(res.atoms())
  for rec in reg:
   rec['native_residue_partial_charge_sum_e']=float(sum(nb.getParticleParameters(a.index)[0].value_in_unit(u.elementary_charge) for a in atom_by_res[(rec['chain'],rec['coordinate_number'])]))
   if rec['imposed_site']:
    expected=0 if condition=='ph50' and rec['residue'] in ['ASP','GLU'] else 1 if condition=='ph50' and rec['residue']=='HIS' else -1 if rec['residue'] in ['ASP','GLU'] else 0
    assert abs(rec['native_residue_partial_charge_sum_e']-expected)<1e-4,rec
  dump(d/'charge_registry.json',reg);dump(d/'coordinate_translation.json',{'translation_nm':translation.tolist(),'rigid_translation_only':True,'source_coordinates_unchanged':True})
  # Periodic restraints avoid wrapped-reference artifacts. No state evolution.
  restraint=mm.CustomExternalForce('0.5*k*periodicdistance(x,y,z,x0,y0,z0)^2');restraint.addGlobalParameter('k',1000)
  for key in ['x0','y0','z0']:restraint.addPerParticleParameter(key)
  for atom in mod.topology.atoms():
   if atom.index<np_protein and atom.name in ['N','CA','C','O']:restraint.addParticle(atom.index,initial[atom.index].tolist())
  system.addForce(restraint);system.addForce(mm.MonteCarloBarostat(1.01325*u.bar,300*u.kelvin,25))
  writepdb(d/'solvated_initial.pdb',mod.topology,mod.positions)
  atomic_text(d/'system_preparation.xml',mm.XmlSerializer.serialize(system))
  integ=mm.VerletIntegrator(.002*u.picoseconds);ctx=mm.Context(system,integ,PLATFORM,PROPS);ctx.setPositions(mod.positions)
  ctx.applyConstraints(1e-6)
  before=ctx.getState(getEnergy=True).getPotentialEnergy().value_in_unit(u.kilojoule_per_mole)
  start=time.monotonic();mm.LocalEnergyMinimizer.minimize(ctx,100,100);elapsed=time.monotonic()-start
  state=ctx.getState(getPositions=True,getEnergy=True,getForces=True);pos=state.getPositions(asNumpy=True).value_in_unit(u.nanometer);energy=state.getPotentialEnergy().value_in_unit(u.kilojoule_per_mole)
  assert np.isfinite(pos).all() and np.isfinite(energy),(before,energy)
  assert state.getTime().value_in_unit(u.picosecond)==0 and ctx.getStepCount()==0
  maxforce=float(np.linalg.norm(state.getForces(asNumpy=True).value_in_unit(u.kilojoule_per_mole/u.nanometer),axis=1).max())
  writepdb(d/'solvated_minimized.pdb',mod.topology,pos*u.nanometer)
  atomic_text(d/'minimized_state.xml',mm.XmlSerializer.serialize(state))
  delete=[atom for atom in mod.topology.atoms() if atom.index>=np_protein]
  protein=Modeller(mod.topology,pos*u.nanometer);protein.delete(delete)
  writepdb(d/'protein_minimized.pdb',protein.topology,protein.positions)
  sg=[(a.residue.chain.id,a.residue.id,z.residue.chain.id,z.residue.id,float(np.linalg.norm(pos[a.index]-pos[z.index])*10)) for a,z in mod.topology.bonds() if a.name==z.name=='SG'];assert len(sg)==4
  caps=[res for res in protein.topology.residues() if res.name in ['NHE','NH2']];assert len(caps)==2
  assert all(sorted(a.element.symbol for a in res.atoms())==['H','H','N'] for res in caps)
  record={'member':member,'condition':condition,'status':'STATIC_MINIMIZATION_EXECUTED_NOT_EQUILIBRATED','atoms':system.getNumParticles(),'protein_atoms':np_protein,'water_residues':sum(res.name=='HOH' for res in mod.topology.residues()),'protein_charge_e':protein_charge,'total_charge_e':total_charge,'box_lengths_nm':lengths.tolist(),'initial_minimum_clearance_nm':clearance,'initial_energy_after_constraint_projection_kJ_mol':float(before),'final_preparation_energy_kJ_mol':float(energy),'energy_interpretation':'Restrained solvated preparation energy only; not affinity, binding energy, free energy or a pH preference. Systems differ in composition/proton count.','max_force_kJ_mol_nm':maxforce,'energy_change_kJ_mol':float(energy-before),'energy_descent_observed':bool(energy<before),'full_minimization_convergence_asserted':False,'minimization_iteration_cap':100,'minimization_elapsed_s':elapsed,'disulfide_distances_A':sg,'NHE_caps':len(caps),'new_MD_steps':ctx.getStepCount(),'context_time_ps':float(state.getTime().value_in_unit(u.picosecond)),'platform':{key:PLATFORM.getPropertyValue(ctx,key) for key in PLATFORM.getPropertyNames()},'input_hydrogenated_sha256':sha(R/'prepared_isosteric'/member/(condition+'_hydrogenated.pdb'))}
  dump(d/'verification.json',record);del ctx,integ,system
  print(json.dumps(record),flush=True);return record
 except Exception:
  (d/'failure_traceback.log').write_text(traceback.format_exc());raise

def main():
 parser=argparse.ArgumentParser();parser.add_argument('--member',choices=MEMBERS);args=parser.parse_args()
 for i,member in enumerate(MEMBERS):
  if member not in ['Q90E','Q90E_I93H']:continue
  if args.member and args.member!=member:continue
  a=hydrogenate(member,'ph74');b=hydrogenate(member,'ph50')
  records=[prepare(member,c,a,b,i) for c in ['ph74','ph50']]
  charge_difference=records[1]['protein_charge_e']-records[0]['protein_charge_e'];expected=6+len(extra[member]);assert abs(charge_difference-expected)<1e-4,(member,charge_difference,expected)
  print(json.dumps({'member':member,'verified_acidic_minus_physiological_formal_charge_e':charge_difference,'expected_task_imposed_difference_e':expected}),flush=True)
if __name__=='__main__':main()
