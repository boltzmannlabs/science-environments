#!/usr/bin/env python3
"""Durable, locked local queue with capacity admission and cumulative budgets.
Queue completion is not enzyme qualification or completion of missing EVB work.
"""
import argparse,json,os,time,hashlib,fcntl,shutil,subprocess,signal
from pathlib import Path
from datetime import datetime,timezone
import psutil
from capacity_runner import run_command,resource_blockers,can_reserve,native_log_complete

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--plan',type=Path,required=True);args=ap.parse_args()
 plan=json.loads(args.plan.read_text());root=Path(plan['output_dir']);root.mkdir(parents=True,exist_ok=True)
 lock=(root/'.queue.lock').open('a');fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
 digest=hashlib.sha256(args.plan.read_bytes()).hexdigest();state_file=root/'state.json'
 if not state_file.exists() and plan.get('inherit_state_path'):
  previous_path=Path(plan['inherit_state_path']);previous_bytes=previous_path.read_bytes();inherited=json.loads(previous_bytes)
  assert inherited['task_id']==plan['task_id'],'Different scientific task'
  assert not inherited.get('active_invocation'),'Prior invocation remains unreconciled'
  assert inherited['status'] not in ['running','starting','waiting_for_capacity_or_dependencies'],'Prior worker must finish its checkpoint handoff'
  inherited['inherited_from']={'path':str(previous_path),'sha256':hashlib.sha256(previous_bytes).hexdigest(),'prior_plan_sha256':inherited['plan_sha256']}
  inherited['plan_sha256']=digest;inherited['format_version']='task006_capacity_queue_2.1';inherited['status']='continuation_initialized';inherited.pop('worker_finished_utc',None)
  state_file.write_text(json.dumps(inherited,indent=2)+'\n')
 state=json.loads(state_file.read_text()) if state_file.exists() else {'format_version':'task006_capacity_queue_2.0','task_id':plan['task_id'],'plan_sha256':digest,'completed_job_ids':[],'failed_jobs':{},'invocations':[],'budget_debit':dict(plan['prior_debit']),'measured_new_CPU_seconds':0,'new_GPU_wall_debit_seconds':0,'new_active_seconds':0,'status':'starting','pipeline_complete':False}
 assert state['plan_sha256']==digest,'Plan changed; use an explicit versioned continuation'
 if state.get('active_invocation'):
  raise RuntimeError('Interrupted invocation must be reconciled before queue resumption; no duplicate launch')
 for p,h in plan.get('code_hashes',{}).items():assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==h,'Frozen code changed'
 state['worker_pid']=os.getpid();state['worker_started_utc']=datetime.now(timezone.utc).isoformat();stop=[False]
 signal.signal(signal.SIGTERM,lambda *_:stop.__setitem__(0,True));signal.signal(signal.SIGINT,lambda *_:stop.__setitem__(0,True))
 baseline_active=state['budget_debit']['active_seconds'];baseline_new_active=state['new_active_seconds'];start=time.monotonic()
 while not stop[0]:
  elapsed=time.monotonic()-start;state['budget_debit']['active_seconds']=baseline_active+elapsed;state['new_active_seconds']=baseline_new_active+elapsed
  remaining=plan['limits']['active_seconds']-state['budget_debit']['active_seconds']
  if remaining<10:state['status']='paused_budget_limit';break
  pending=[j for j in plan['jobs'] if j['id'] not in state['completed_job_ids'] and j['id'] not in state['failed_jobs']]
  if not pending:state['status']='queue_completed';break
  sample={'timestamp_utc':datetime.now(timezone.utc).isoformat(),'idle_cores':len(os.sched_getaffinity(0))*(1-psutil.cpu_percent(interval=0.25)/100),'available_ram_bytes':psutil.virtual_memory().available,'free_disk_bytes':shutil.disk_usage(root).free,'gpus':[]}
  try:
   p=subprocess.run(['nvidia-smi','--query-gpu=memory.free,utilization.gpu','--format=csv,noheader,nounits'],capture_output=True,text=True,timeout=5)
   if p.returncode==0:
    for line in p.stdout.splitlines():a,b=line.split(',');sample['gpus'].append({'free_MiB':int(a.strip()),'utilization_percent':int(b.strip())})
  except (OSError,ValueError,subprocess.TimeoutExpired):sample['gpu_probe_error']=True
  state['last_resources']=sample
  with (root/'resource_history.jsonl').open('a') as f:f.write(json.dumps(sample)+'\n')
  selected=None;reasons={}
  # A partially executed GPU task rotates behind untouched CPU work.
  pending.sort(key=lambda j:sum(x['job_id']==j['id'] for x in state['invocations']))
  for job in pending:
   blocks=resource_blockers(sample,job['need'])
   for dep in job.get('depends_on',[]):
    if dep not in state['completed_job_ids']:blocks.append('dependency:'+dep)
   timeout=min(job['timeout_seconds'],int(remaining)-5)
   cost={'active_seconds':timeout,'cpu_core_hours':timeout*job['need'].get('cpu_cores',1)/3600,'gpu_hours':timeout/3600 if job['need'].get('gpu') else 0}
   if not can_reserve(state['budget_debit'],cost,plan['limits']):blocks.append('budget_reservation')
   reasons[job['id']]=blocks
   if not blocks:selected=(job,timeout);break
  if selected is None:
   state['status']='waiting_for_capacity_or_dependencies';state['wait_reasons']=reasons
   if all('budget_reservation' in b or any(x.startswith('dependency:') and x.split(':',1)[1] in state['failed_jobs'] for x in b) for b in reasons.values()):state['status']='paused_budget_or_failed_dependency';break
   state_file.write_text(json.dumps(state,indent=2)+'\n');time.sleep(min(15,max(0,remaining-5)));continue
  job,timeout=selected
  for p,h in job.get('input_hashes',{}).items():assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==h,'Scientific input changed'
  index=len(state['invocations'])+1;inv=root/'invocations'/f'{index:04d}_{job["id"]}';inv.mkdir(parents=True,exist_ok=False)
  cwd=Path(job['cwd']);cwd.mkdir(parents=True,exist_ok=True)
  # All command logs belong to immutable invocation directories, not scientific output folders.
  command=[x.replace('{INVOCATION}',str(inv)).replace('{MAX_SECONDS}',str(max(1,timeout-10))) for x in job['command']]
  state['status']='running';state['active_invocation']={'job_id':job['id'],'directory':str(inv),'command':command,'receipt':str(inv/'receipt.json')};state_file.write_text(json.dumps(state,indent=2)+'\n')
  # Commands use absolute scientific inputs/outputs; run in the immutable invocation cwd.
  receipt=run_command(command,inv,job['need'],lambda:sample,timeout,inv/'receipt.json')
  state['measured_new_CPU_seconds']+=receipt.get('CPU_seconds',0);state['budget_debit']['cpu_core_hours']+=receipt.get('CPU_seconds',0)/3600
  if job['need'].get('gpu'):
   state['new_GPU_wall_debit_seconds']+=receipt.get('elapsed_seconds',0);state['budget_debit']['gpu_hours']+=receipt.get('elapsed_seconds',0)/3600
  completed=receipt['status']=='completed';partial=False;validation={}
  if completed and job['kind']=='amber_minimization':
   import parmed,numpy as np
   output=Path(job['native_output']);completed=native_log_complete(output.read_text(),'amber')
   if completed:
    model=parmed.load_file(job['topology'],xyz=job['restart']);completed=bool(np.isfinite(model.coordinates).all());validation={'finite_coordinates':completed,'atom_count':len(model.atoms),'restart_sha256':hashlib.sha256(Path(job['restart']).read_bytes()).hexdigest()}
  elif completed and job['kind']=='openmm_classical':
   result=json.loads(Path(job['native_state']).read_text());validation={'status':result['status'],'phase_name':result.get('phase_name'),'phase_step':result['phase_step'],'production_steps_completed':result['production_steps_completed'],'native_state':job['native_state']};partial=result['status']=='paused_checkpoint';completed=result['status']=='classical_replica_completed' or partial
  receipt['native_validation']=validation;receipt['job_id']=job['id'];receipt['scientific_scope']=job.get('scope','support');receipt['partial_checkpoint']=partial
  (inv/'reviewed_receipt.json').write_text(json.dumps(receipt,indent=2)+'\n');state['invocations'].append({'job_id':job['id'],'receipt':str(inv/'reviewed_receipt.json'),'status':receipt['status'],'partial_checkpoint':partial,'validation':validation})
  state.pop('active_invocation',None)
  if not completed:state['failed_jobs'][job['id']]={'receipt':str(inv/'reviewed_receipt.json'),'reason':'Transport or native output validation failed; preserve attempt; no automatic unchanged retry'}
  elif not partial:state['completed_job_ids'].append(job['id'])
  state_file.write_text(json.dumps(state,indent=2)+'\n');print(json.dumps(state['invocations'][-1]),flush=True)
 state['budget_debit']['active_seconds']=baseline_active+time.monotonic()-start;state['new_active_seconds']=baseline_new_active+time.monotonic()-start
 if stop[0]:state['status']='paused_user_signal'
 state['worker_finished_utc']=datetime.now(timezone.utc).isoformat();state_file.write_text(json.dumps(state,indent=2)+'\n');print(json.dumps({'status':state['status'],'completed_job_ids':state['completed_job_ids'],'failed_jobs':state['failed_jobs'],'budget_debit':state['budget_debit']}),flush=True)

if __name__=='__main__':main()
