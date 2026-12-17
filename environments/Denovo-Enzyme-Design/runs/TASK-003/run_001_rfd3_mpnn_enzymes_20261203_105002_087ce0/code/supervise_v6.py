"""Durable resource-aware controller stage supervisor for TASK-003."""
from __future__ import annotations
import json,os,subprocess,sys,time,fcntl
from pathlib import Path
from datetime import datetime,timezone

ROOT=Path(__file__).resolve().parent
PROJECT=ROOT.parents[4]
CONTROL=ROOT/'controller'
PY=PROJECT/'.venv-task003/bin/python'
RESOURCE_PY=ROOT.parent/'.venv_rfd3/bin/python'
GATE=ROOT.parent/'resource_gate.py'

def status(obj):
    obj={'updated_utc':datetime.now(timezone.utc).isoformat(),**obj}
    tmp=ROOT/'monitor_status.json.tmp';tmp.write_text(json.dumps(obj,indent=2)+'\n');tmp.replace(ROOT/'monitor_status.json')
    with (ROOT/'supervisor_events.jsonl').open('a') as f:f.write(json.dumps(obj)+'\n')
    print(json.dumps(obj),flush=True)

def main():
    with (ROOT/'supervisor.lock').open('a') as lock:
        try:fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        except BlockingIOError:raise SystemExit('A supervisor already owns this continuation')
        invocation=0
        while True:
            state=json.loads((CONTROL/'state.json').read_text())
            if state['status'] not in {'READY','RUNNING'}:
                status({'state':'controller_terminal','controller_status':state['status'],'report_path':str(CONTROL/'report.json'),'message':'Controller evidence retained. No success is inferred from exit code or partial stage outputs.'})
                return
            active=[k for k,v in state['stages'].items() if v['status'] not in {'accepted','accepted_sequence_only'}]
            stage=active[0] if active else 'evaluate'
            if stage in {'prepare','generate','fold','catalytic_states','chemistry'}:cores,ram=4,12
            else:cores,ram=2,6
            invocation+=1
            folder=ROOT/'monitor_runs'/f'{invocation:03d}_{stage}'
            # Unique attempts preserve receipts across supervisor restarts.
            while folder.exists():invocation+=1;folder=ROOT/'monitor_runs'/f'{invocation:03d}_{stage}'
            folder.mkdir(parents=True)
            status({'state':'waiting_or_running_stage','stage':stage,'resource_log':str(folder/'resources.jsonl'),'controller_state':str(CONTROL/'state.json'),'pause_policy':'Queue at safe stage/command boundaries; never SIGSTOP GPU jobs or unrelated work.'})
            cmd=[str(RESOURCE_PY),str(GATE),'--cores',str(cores),'--ram-gib',str(ram),'--interval','30','--max-wait-seconds','604800','--timeout-seconds',str(int(state['policy']['active_seconds'])+1200),'--output',str(folder),'--',str(PY),str(CONTROL/'environment_snapshot/scripts/run.py'),'run','--run-dir',str(CONTROL),'--max-stages','1']
            start=time.monotonic()
            result=subprocess.run(cmd,cwd=PROJECT)
            if result.returncode:
                status({'state':'supervisor_error','stage':stage,'returncode':result.returncode,'resource_log':str(folder),'elapsed_seconds':time.monotonic()-start,'message':'No automatic duplicate scientific dispatch. Inspect durable receipt and controller state.'})
                return
            state=json.loads((CONTROL/'state.json').read_text())
            if state['status']=='READY':
                status({'state':'checkpoint_completed','stage':stage,'next':'Recheck resources before next stage','usage':state['usage']})
                continue
            status({'state':'controller_terminal','controller_status':state['status'],'report_path':str(CONTROL/'report.json'),'usage':state['usage'],'message':'No background process claims a completed pipeline unless all task artifacts are verified.'})
            return
if __name__=='__main__':main()
