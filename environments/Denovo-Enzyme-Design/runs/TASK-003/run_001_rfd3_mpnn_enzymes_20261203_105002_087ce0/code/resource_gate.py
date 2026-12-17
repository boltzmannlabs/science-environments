"""Run an owned command only when its resource reservation fits.

Queue waiting is logged. Never kills, suspends or changes unrelated jobs.
Mid-command pausing is not attempted because native models lack checkpoints
and SIGSTOP does not release their GPU allocations. Pause/resume occurs at
command/stage boundaries; actual running jobs retain their full logs.
"""
from __future__ import annotations
import argparse,json,os,subprocess,sys,time,fcntl
from pathlib import Path
from datetime import datetime,timezone
import psutil

def snapshot():
    cpu=psutil.cpu_percent(interval=1)
    affinity=len(os.sched_getaffinity(0))
    result={'utc':datetime.now(timezone.utc).isoformat(),'cpu_percent':cpu,'cpu_affinity':affinity,'estimated_idle_cores':affinity*(1-cpu/100),'available_ram_gib':psutil.virtual_memory().available/2**30}
    try:
        r=subprocess.run(['nvidia-smi','--query-gpu=memory.free,utilization.gpu','--format=csv,noheader,nounits'],capture_output=True,text=True,timeout=10)
        if r.returncode==0:
            free,util=r.stdout.splitlines()[0].split(',');result.update(gpu_free_mib=float(free),gpu_utilization_percent=float(util))
        else: result['gpu_error']=r.stderr.strip()
    except (OSError,subprocess.TimeoutExpired) as e:result['gpu_error']=str(e)
    return result

def eligible(s,cores,ram,gpu):
    return (s['available_ram_gib']>=ram and s['estimated_idle_cores']>=cores and
            (not gpu or (s.get('gpu_free_mib',0)>=gpu and s.get('gpu_utilization_percent',100)<=10)))

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--cores',type=float,default=1);ap.add_argument('--ram-gib',type=float,default=2);ap.add_argument('--gpu-mib',type=float,default=0);ap.add_argument('--interval',type=int,default=30);ap.add_argument('--max-wait-seconds',type=int,default=86400);ap.add_argument('--timeout-seconds',type=int,default=14400);ap.add_argument('--output',required=True,type=Path);ap.add_argument('--probe-only',action='store_true');ap.add_argument('command',nargs=argparse.REMAINDER);a=ap.parse_args()
    a.output.mkdir(parents=True,exist_ok=True)
    with (a.output/'reservation.lock').open('a') as lock:
        try:fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        except BlockingIOError:print('Reservation already owned',file=sys.stderr);return 2
        t=time.monotonic();previous=None;stable=0
        while True:
            s=snapshot();ready=eligible(s,a.cores,a.ram_gib,a.gpu_mib);stable=stable+1 if ready else 0
            s.update(event='resource_ready' if ready else 'waiting_for_resources',requirements={'cores':a.cores,'ram_gib':a.ram_gib,'gpu_mib':a.gpu_mib},stable_checks=stable)
            with (a.output/'resources.jsonl').open('a') as f:f.write(json.dumps(s)+'\n')
            (a.output/'latest_resources.json').write_text(json.dumps(s,indent=2)+'\n')
            if a.probe_only:print(json.dumps(s,indent=2));return 0
            if s['event']!=previous:print(json.dumps(s),flush=True);previous=s['event']
            if stable>=2:break
            if time.monotonic()-t>=a.max_wait_seconds:print('Resource queue wait limit reached; no command dispatched',flush=True);return 75
            time.sleep(a.interval)
        cmd=a.command[1:] if a.command[:1]==['--'] else a.command
        if not cmd:raise ValueError('A command is required')
        invocation={'command':cmd,'cwd':os.getcwd(),'queue_wait_seconds':time.monotonic()-t,'started_utc':datetime.now(timezone.utc).isoformat(),'timeout_seconds':a.timeout_seconds}
        (a.output/'invocation.json').write_text(json.dumps(invocation,indent=2)+'\n')
        start=time.monotonic()
        import resource
        before=resource.getrusage(resource.RUSAGE_CHILDREN)
        with (a.output/'stdout.log').open('xb') as out,(a.output/'stderr.log').open('xb') as err:
            proc=subprocess.Popen(cmd,stdout=out,stderr=err)
            while proc.poll() is None:
                current=snapshot();current.update(event='command_running',owned_pid=proc.pid,active_seconds=time.monotonic()-start)
                with (a.output/'resources.jsonl').open('a') as f:f.write(json.dumps(current)+'\n')
                (a.output/'latest_resources.json').write_text(json.dumps(current,indent=2)+'\n')
                if time.monotonic()-start>a.timeout_seconds:
                    proc.terminate()
                    try:proc.wait(timeout=60)
                    except subprocess.TimeoutExpired:proc.kill();proc.wait()
                    code=124
                    break
                time.sleep(a.interval)
            else:code=proc.returncode
        after=resource.getrusage(resource.RUSAGE_CHILDREN)
        receipt={'returncode':code,'active_seconds':time.monotonic()-start,'queue_wait_seconds':invocation['queue_wait_seconds'],'waited_child_cpu_seconds':(after.ru_utime+after.ru_stime)-(before.ru_utime+before.ru_stime),'finished_utc':datetime.now(timezone.utc).isoformat(),'scope':'Owned local command only; remote GPU/service usage not inferred'}
        (a.output/'receipt.json').write_text(json.dumps(receipt,indent=2)+'\n');print(json.dumps(receipt),flush=True)
        return code
if __name__=='__main__':raise SystemExit(main())
