#!/usr/bin/env python3
"""Task-local resource and checkpoint admission helpers (version 2)."""
import json,os,time,subprocess,resource
from pathlib import Path


def run_command(command,cwd,need,probe,timeout,receipt_path):
 cwd=Path(cwd);receipt_path=Path(receipt_path)
 if receipt_path.exists():raise FileExistsError('Existing invocation receipt; reconcile rather than repeat')
 sample=probe();blocked=resource_blockers(sample,need)
 receipt={'command':command,'cwd':str(cwd),'resource_sample_before':sample,'blockers':blocked}
 if blocked:
  receipt['status']='waiting_for_resources'
  receipt_path.write_text(json.dumps(receipt,indent=2)+'\n');return receipt
 started=time.monotonic();u=resource.getrusage(resource.RUSAGE_CHILDREN)
 receipt.update(status='running',started_unix=time.time())
 with (cwd/'stdout.log').open('x') as out:
  p=subprocess.Popen(command,cwd=cwd,stdout=out,stderr=subprocess.STDOUT,start_new_session=True,env={**os.environ,'OMP_NUM_THREADS':str(need.get('cpu_cores',1)),'OPENBLAS_NUM_THREADS':'1'})
  receipt['pid']=p.pid;receipt_path.write_text(json.dumps(receipt,indent=2)+'\n')
  try:code=p.wait(timeout=timeout);timed=False
  except subprocess.TimeoutExpired:
   import signal
   os.killpg(p.pid,signal.SIGTERM)
   try:p.wait(timeout=5)
   except subprocess.TimeoutExpired:os.killpg(p.pid,signal.SIGKILL);p.wait()
   code=p.returncode;timed=True
 v=resource.getrusage(resource.RUSAGE_CHILDREN)
 receipt.update(status='completed' if code==0 and not timed else 'failed',exit_code=code,timed_out=timed,elapsed_seconds=time.monotonic()-started,CPU_seconds=v.ru_utime+v.ru_stime-u.ru_utime-u.ru_stime)
 receipt_path.write_text(json.dumps(receipt,indent=2)+'\n');return receipt


def native_log_complete(text,kind):
 lowered=text.lower()
 if any(s in lowered for s in ('abnormal termination','fatal','nan','terminated abnormally')):return False
 if kind=='q6':return 'terminated normally' in lowered
 if kind=='amber':return 'repeated linmin failure' not in lowered and 'final results' in lowered and 'timings' in lowered
 raise ValueError('Unknown native output kind')


def can_reserve(usage,cost,limits):
 return all(usage.get(k,0)+cost.get(k,0)<=v for k,v in limits.items())


def resource_blockers(sample,need):
 blockers=[]
 if sample.get('idle_cores',0)<need.get('cpu_cores',1):blockers.append('cpu_capacity')
 if sample.get('available_ram_bytes',0)<need.get('ram_bytes',0):blockers.append('ram_capacity')
 if sample.get('free_disk_bytes',0)<need.get('disk_bytes',0):blockers.append('disk_capacity')
 if need.get('gpu') and not any(g.get('free_MiB',0)>=need['gpu_free_MiB'] and g.get('utilization_percent',101)<=need['gpu_max_utilization_percent'] for g in sample.get('gpus',[])):
  blockers.append('gpu_capacity')
 return blockers
