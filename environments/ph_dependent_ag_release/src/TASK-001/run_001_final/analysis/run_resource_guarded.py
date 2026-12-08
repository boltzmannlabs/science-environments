"""Foreground command runner with capacity-based pause/resume and durable logs."""
import argparse,subprocess,time,os,signal,json,datetime
from pathlib import Path
import psutil
p=argparse.ArgumentParser();p.add_argument('--log',required=True);p.add_argument('--seconds',type=int,default=1200);p.add_argument('command',nargs=argparse.REMAINDER);a=p.parse_args();cmd=a.command
if cmd and cmd[0]=='--':cmd=cmd[1:]
assert cmd
log=Path(a.log);log.parent.mkdir(parents=True,exist_ok=True);eventpath=log.with_suffix(log.suffix+'.resources.jsonl')
def snapshot():
    ram=psutil.virtual_memory();gpu=[]
    try:
        out=subprocess.run(['nvidia-smi','--query-gpu=memory.free','--format=csv,noheader,nounits'],capture_output=True,text=True,timeout=5)
        if out.returncode==0:gpu=[int(x.strip()) for x in out.stdout.splitlines() if x.strip()]
    except (FileNotFoundError,subprocess.TimeoutExpired):pass
    return {'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'RAM_available_GiB':ram.available/1024**3,'CPU_used_percent':psutil.cpu_percent(interval=.2),'GPU_free_MiB':gpu}
start=time.monotonic();paused=False;events=[];proc=None
with log.open('w') as f,eventpath.open('w') as ef:
    try:
        while True:
            s=snapshot();ef.write(json.dumps(s)+'\n');ef.flush()
            tight=s['RAM_available_GiB']<3 or s['CPU_used_percent']>98 or any(v<512 for v in s['GPU_free_MiB'])
            ready=s['RAM_available_GiB']>5 and s['CPU_used_percent']<90 and all(v>1024 for v in s['GPU_free_MiB'])
            if proc is None and not tight:
                proc=subprocess.Popen(cmd,stdout=f,stderr=subprocess.STDOUT,start_new_session=True);print('STARTED',proc.pid,cmd,flush=True)
            elif proc is not None and proc.poll() is None:
                if tight and not paused:os.killpg(proc.pid,signal.SIGSTOP);paused=True;events.append({**s,'action':'PAUSED'});print('PAUSED_FOR_CAPACITY',flush=True)
                elif paused and ready:os.killpg(proc.pid,signal.SIGCONT);paused=False;events.append({**s,'action':'RESUMED'});print('RESUMED',flush=True)
            if proc is not None and proc.poll() is not None:break
            if time.monotonic()-start>a.seconds:raise TimeoutError('Bounded command runtime exceeded')
            time.sleep(5)
    finally:
        if proc is not None and proc.poll() is None:
            os.killpg(proc.pid,signal.SIGCONT);os.killpg(proc.pid,signal.SIGTERM)
            try:proc.wait(timeout=10)
            except subprocess.TimeoutExpired:os.killpg(proc.pid,signal.SIGKILL);proc.wait()
result={'command':cmd,'returncode':proc.returncode,'elapsed_seconds':time.monotonic()-start,'events':events,'log':str(log),'resource_log':str(eventpath)}
log.with_suffix(log.suffix+'.execution.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2));raise SystemExit(proc.returncode)
