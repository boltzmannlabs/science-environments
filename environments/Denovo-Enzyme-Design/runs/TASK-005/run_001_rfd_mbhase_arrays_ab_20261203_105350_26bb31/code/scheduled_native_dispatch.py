"""Task-specific scheduler hook for user-authorized capacity-admitted native stages."""
import fcntl
import hashlib
import json
import os
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
import psutil
from native_stage_runner import admission

ROOT=Path(__file__).resolve().parent

def select_next_array(control,reports):
    if control.get('status') in {'completed','cancelled','budget_exhausted','blocked_access'} or control.get('active_job'):
        return None
    for array in ('B','A'):
        stage=control.get('stage_state',{}).get(array+'_scaffold','')
        if stage=='native_sample_completed_unreviewed' or 'review_before_retry' in stage:
            continue
        if array=='A' and control.get('stage_state',{}).get('A_readiness')!='accepted_current_runtime_v4':
            continue
        if reports.get(array,{}).get('status') in ('ready','ready_co'):
            return array
    return None


def dispatch_once():
    """Run once per scheduled tick. No polling loop; no speculative model starts."""
    with (ROOT/'scheduled_dispatch.lock').open('a') as lock:
        try:
            fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        except BlockingIOError:
            return {'status':'dispatcher_already_running','scientific_job_started':False}
        control=json.loads((ROOT/'capacity_control.json').read_text())
        reports={array:admission(array) for array in ('B','A')}
        statuses={array:report['status'] for array,report in reports.items()}
        array=select_next_array(control,reports)
        if array is None:
            return {'status':'no_eligible_native_scaffold','array_status':statuses,'scientific_job_started':False}
        binding=control.get('native_dispatch_binding',{})
        for filename,key in [('native_stage_runner.py','stage_runner_sha256'),('scheduled_native_dispatch.py','scheduler_script_sha256')]:
            if hashlib.sha256((ROOT/filename).read_bytes()).hexdigest()!=binding.get(key):
                return {'status':'blocked_dispatcher_integrity','scientific_job_started':False,'file':filename}
        plan=json.loads(Path(reports[array]['plan_path']).read_text())
        grant=json.loads(Path(control['grant_path']).read_text())['additional_allowance']
        usage=control['additional_usage']
        # Reserve the host CPU ceiling for the entire bounded stage, conservatively.
        cpu_ceiling=len(os.sched_getaffinity(0))
        if usage.get('cpu_core_hours',0)+plan['wall_timeout_seconds']*cpu_ceiling/3600>grant['cpu_core_hours']:
            return {'status':'blocked_cpu_budget_reservation','scientific_job_started':False,'array':array}
        started=datetime.now(timezone.utc)
        log=ROOT/('scheduled_native_'+array+'_'+started.strftime('%Y%m%dT%H%M%S%fZ')+'.log')
        command=[sys.executable,str(ROOT/'native_stage_runner.py'),'--run-'+array.lower()]
        with log.open('x') as stream:
            process=subprocess.Popen(command,cwd=ROOT,stdout=stream,stderr=subprocess.STDOUT,env=dict(os.environ),start_new_session=True)
        receipt={'timestamp':started.isoformat(),'status':'dispatch_requested','array':array,'pid':process.pid,'created_at_unix':psutil.Process(process.pid).create_time(),'argv':command,'log':str(log),'scientific_job_started':None,'meaning':'Durable task-specific native worker dispatched. Model startup not yet confirmed; inspect worker control/raw log. Worker independently rechecks resources, frozen hashes, grant and campaign lock before loading a model.'}
        with (ROOT/'scheduled_dispatch_events.jsonl').open('a') as events:
            events.write(json.dumps(receipt,sort_keys=True)+'\n')
        return receipt


if __name__=='__main__':
    started=time.monotonic()
    report=dispatch_once()
    report['hook_elapsed_seconds']=time.monotonic()-started
    report['timestamp']=datetime.now(timezone.utc).isoformat()
    temporary=ROOT/'scheduled_dispatch_latest.json.new'
    temporary.write_text(json.dumps(report,indent=2)+'\n')
    os.replace(temporary,ROOT/'scheduled_dispatch_latest.json')
    print(json.dumps(report,sort_keys=True))
