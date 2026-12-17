#!/usr/bin/env python3
"""Checkpointable classical condition; bounded invocations retain full targets."""
METHOD_DEVIATIONS='OpenMM LangevinMiddleIntegrator and MonteCarloBarostat replace the reference Amber Langevin/Berendsen implementation; this is a separately labeled local condition, not exact published-protocol reproduction. Second restrained minimization uses OpenMM L-BFGS. Unbound uses an extra chloride for electroneutrality. All source identities, full equilibration durations and production targets are preserved.'
def schedule():
 return [
  {'name':'heat','steps':1000000,'dt_fs':1,'restraint_kcal_mol_A2':100,'selection':'protein','npt':False},
  {'name':'npt100','steps':1000000,'dt_fs':1,'restraint_kcal_mol_A2':100,'selection':'protein','npt':True},
  {'name':'npt10','steps':1000000,'dt_fs':1,'restraint_kcal_mol_A2':10,'selection':'protein','npt':True},
  {'name':'backbone10','steps':1000000,'dt_fs':1,'restraint_kcal_mol_A2':10,'selection':'backbone','npt':True,'minimize_before':True},
  {'name':'backbone1','steps':1000000,'dt_fs':1,'restraint_kcal_mol_A2':1,'selection':'backbone','npt':True},
  {'name':'backbone01','steps':1000000,'dt_fs':1,'restraint_kcal_mol_A2':0.1,'selection':'backbone','npt':True},
  {'name':'unrestrained_equilibration','steps':1000000,'dt_fs':1,'restraint_kcal_mol_A2':0,'selection':'none','npt':True},
  {'name':'production','steps':250000000,'dt_fs':4,'restraint_kcal_mol_A2':0,'selection':'none','npt':True}]


def main():
 import argparse,json,hashlib,time,os,signal,fcntl
 from pathlib import Path
 import openmm as mm
 from openmm import app,unit
 import numpy as np
 ap=argparse.ArgumentParser();ap.add_argument('--system-dir',type=Path,required=True);ap.add_argument('--output-dir',type=Path,required=True);ap.add_argument('--platform',choices=['CPU','OpenCL'],default='OpenCL');ap.add_argument('--diagnostic-steps',type=int,default=0);ap.add_argument('--max-new-steps',type=int,default=0);ap.add_argument('--max-seconds',type=float,required=True);ap.add_argument('--replicate',type=int,default=1)
 args=ap.parse_args();d=args.system_dir;out=args.output_dir;out.mkdir(parents=True,exist_ok=True)
 lock=(out/'.execution.lock').open('a');fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
 start=time.monotonic();stop=[False];signal.signal(signal.SIGTERM,lambda *_:stop.__setitem__(0,True));signal.signal(signal.SIGINT,lambda *_:stop.__setitem__(0,True))
 h=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
 input_p=d/'minimization_v2/minimize.rst7';source=app.AmberInpcrdFile(str(input_p));identity={'source_topology_sha256':h(d/'system.prmtop'),'source_coordinates_sha256':h(input_p),'source_hmr_topology_sha256':h(d/'system_hmr.prmtop')}
 meta=out/'state.json';old=json.loads(meta.read_text()) if meta.exists() else None
 if old:
  assert all(old[k]==v for k,v in identity.items()),'Input identities changed'
  assert old['platform']==args.platform,'Binary checkpoint requires the same backend'
  assert old['replicate']==args.replicate,'Replica identity changed'
  assert old['OpenMM_version']==mm.__version__,'Backend version changed'
  assert old['full_schedule']==schedule(),'Scientific schedule changed'
  if old['status']=='classical_replica_completed':print(json.dumps(old));return
  assert not args.diagnostic_steps,'Diagnostics use a separate new output directory'
 state=old or {'format_version':'task006_openmm_classical_2.0','status':'initializing','system_id':d.parent.name,'replicate':args.replicate,'phase_index':0,'phase_step':0,'completed_stages':[],'production_steps_completed':0,'platform':args.platform,'OpenMM_version':mm.__version__,'method_deviations':METHOD_DEVIATIONS,'full_schedule':schedule(),'cumulative_context_wall_seconds':0,'steps_total':0,**identity}
 state['pid']=os.getpid();new_steps=0
 seed=420006+int(hashlib.sha256(d.parent.name.encode()).hexdigest()[:6],16)*10+args.replicate
 props={'Threads':'2'} if args.platform=='CPU' else {'Precision':'mixed','DeviceIndex':'0'}
 xyz=source.positions.value_in_unit(unit.nanometer)
 while state['phase_index']<len(schedule()):
  phase=schedule()[state['phase_index']];stage_index=state['phase_index']
  if stop[0] or time.monotonic()-start>=args.max_seconds-5:break
  topfile=d/('system_hmr.prmtop' if phase['name']=='production' else 'system.prmtop');top=app.AmberPrmtopFile(str(topfile))
  system=top.createSystem(nonbondedMethod=app.PME,nonbondedCutoff=0.8*unit.nanometer,constraints=app.HBonds,rigidWater=True,ewaldErrorTolerance=1e-5)
  force=mm.CustomExternalForce('k*periodicdistance(x,y,z,x0,y0,z0)^2');force.addGlobalParameter('k',phase['restraint_kcal_mol_A2']*418.4)
  for key in ['x0','y0','z0']:force.addPerParticleParameter(key)
  for atom in top.topology.atoms():
   selected=atom.residue.index<256 and (phase['selection']=='protein' or phase['selection']=='backbone' and atom.name in ['N','CA','C','O'])
   if selected:force.addParticle(atom.index,list(xyz[atom.index]))
  system.addForce(force)
  if phase['npt']:
   barostat=mm.MonteCarloBarostat(1*unit.atmosphere,300*unit.kelvin,25);barostat.setRandomNumberSeed(seed+stage_index);system.addForce(barostat)
  temperature=50 if phase['name']=='heat' and not state['phase_step'] else 300
  integrator=mm.LangevinMiddleIntegrator(temperature*unit.kelvin,1/unit.picosecond,phase['dt_fs']*unit.femtosecond);integrator.setRandomNumberSeed(seed+stage_index);integrator.setConstraintTolerance(1e-5)
  simulation=app.Simulation(top.topology,system,integrator,mm.Platform.getPlatformByName(args.platform),props)
  phase_binary=out/(phase['name']+'.chk')
  if state['phase_step'] and phase_binary.exists():
   assert h(phase_binary)==state['checkpoint_binary_sha256'],'Checkpoint changed'
   simulation.loadCheckpoint(str(phase_binary));assert simulation.currentStep==state['phase_step']
  elif (out/'checkpoint.xml').exists() and state['phase_index']:
   previous=mm.XmlSerializer.deserialize((out/'checkpoint.xml').read_text());simulation.context.setPeriodicBoxVectors(*previous.getPeriodicBoxVectors());simulation.context.setPositions(previous.getPositions());simulation.context.setVelocities(previous.getVelocities());simulation.context.setTime(previous.getTime());simulation.context.applyConstraints(1e-5)
  else:
   simulation.context.setPeriodicBoxVectors(*source.boxVectors);simulation.context.setPositions(source.positions);simulation.context.applyConstraints(1e-5);simulation.context.setVelocitiesToTemperature(50*unit.kelvin,seed)
  if phase.get('minimize_before') and not state['phase_step']:simulation.minimizeEnergy(tolerance=10*unit.kilojoule_per_mole/unit.nanometer,maxIterations=1000)
  interval=100000 if phase['name']=='production' else 10000
  trajectory=out/(phase['name']+'.dcd');simulation.reporters.append(app.DCDReporter(str(trajectory),interval,append=trajectory.exists() and state['phase_step']>0))
  context_started=time.monotonic();state['status']='running';state['phase_name']=phase['name'];meta.write_text(json.dumps(state,indent=2)+'\n')
  target=min(phase['steps'],state['phase_step']+args.diagnostic_steps) if args.diagnostic_steps else phase['steps']
  while state['phase_step']<target:
   if stop[0] or time.monotonic()-start>=args.max_seconds-5 or args.max_new_steps and new_steps>=args.max_new_steps:break
   count=min(1000,target-state['phase_step'])
   if args.max_new_steps:count=min(count,args.max_new_steps-new_steps)
   if phase['name']=='heat':integrator.setTemperature((50+250*min(state['phase_step']/100000,1))*unit.kelvin)
   simulation.step(count);state['phase_step']+=count;state['steps_total']+=count;new_steps+=count
   checkpoint=simulation.context.getState(getPositions=True,getVelocities=True,getEnergy=True,getParameters=True)
   assert np.isfinite(checkpoint.getPositions(asNumpy=True).value_in_unit(unit.nanometer)).all(),'Nonfinite coordinates'
   energy=checkpoint.getPotentialEnergy().value_in_unit(unit.kilojoule_per_mole);assert np.isfinite(energy),'Nonfinite energy'
   pending=out/'checkpoint.xml.pending';pending.write_text(mm.XmlSerializer.serialize(checkpoint));os.replace(pending,out/'checkpoint.xml')
   pending=out/(phase['name']+'.chk.pending');simulation.saveCheckpoint(str(pending));os.replace(pending,phase_binary)
   state['checkpoint_binary_sha256']=h(phase_binary);state['checkpoint_sha256']=h(out/'checkpoint.xml');state['potential_energy_kJ_per_mol']=energy
   state['steps_this_invocation']=new_steps;state['elapsed_seconds_this_invocation']=time.monotonic()-start;state['diagnostic_time_ps']=new_steps*phase['dt_fs']/1000 if args.diagnostic_steps else None
   if phase['name']=='production':state['production_steps_completed']=state['phase_step']
   state['status']='running';pending=out/'state.json.pending';pending.write_text(json.dumps(state,indent=2)+'\n');os.replace(pending,meta)
  state['cumulative_context_wall_seconds']+=time.monotonic()-context_started
  if args.diagnostic_steps:state['status']='diagnostic_completed'
  elif state['phase_step']==phase['steps']:
   state['completed_stages'].append(phase['name']);state['phase_index']+=1;state['phase_step']=0;state['status']='stage_completed'
  else:state['status']='paused_checkpoint'
  simulation.reporters.clear();del simulation,integrator,system
  state['steps_this_invocation']=new_steps;state['elapsed_seconds_this_invocation']=time.monotonic()-start;state['seed']=seed
  meta.write_text(json.dumps(state,indent=2)+'\n')
  if state['status'] in ['diagnostic_completed','paused_checkpoint'] or args.max_new_steps and new_steps>=args.max_new_steps:break
 if state['phase_index']==len(schedule()):state['status']='classical_replica_completed'
 elif state['status'] in ['initializing','stage_completed','running']:state['status']='paused_checkpoint'
 state['steps_this_invocation']=new_steps;state['elapsed_seconds_this_invocation']=time.monotonic()-start
 meta.write_text(json.dumps(state,indent=2)+'\n');print(json.dumps(state,indent=2))

if __name__=='__main__':main()
