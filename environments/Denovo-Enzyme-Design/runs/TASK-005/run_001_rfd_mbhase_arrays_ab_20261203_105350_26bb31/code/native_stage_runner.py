"""Bounded dispatch support. Predictions remain native, unmodified RFdiffusion."""
import argparse
from datetime import datetime, timezone
import fcntl
import hashlib
import json
import os
from pathlib import Path
import resource
import signal
import subprocess
import sys
import time
import psutil
from capacity_probe import collect_telemetry, resource_ready, resource_ready_co

ROOT = Path(__file__).resolve().parent

def execute_logged(command, output, environment, timeout_seconds, purpose):
    output.mkdir(parents=True, exist_ok=True)
    invocation = {'argv':command,'purpose':purpose,'started_at':datetime.now(timezone.utc).isoformat(),'timeout_seconds':timeout_seconds,'worker_pid':os.getpid()}
    (output/'invocation.json').write_text(json.dumps(invocation,indent=2)+'\n')
    started = time.monotonic()
    before = resource.getrusage(resource.RUSAGE_CHILDREN)
    with (output/'stdout_stderr.log').open('w') as stream:
        process = subprocess.Popen(command, stdout=stream, stderr=subprocess.STDOUT, env=environment, cwd=ROOT, start_new_session=True)
        (output/'process.json').write_text(json.dumps({'pid':process.pid,'created_at_unix':psutil.Process(process.pid).create_time(),'worker_pid':os.getpid(),'argv':command},indent=2)+'\n')
        timed_out = False
        try:
            code = process.wait(timeout=timeout_seconds)
        except subprocess.TimeoutExpired:
            timed_out = True
            os.killpg(process.pid, signal.SIGTERM)
            try:
                code = process.wait(timeout=10)
            except subprocess.TimeoutExpired:
                os.killpg(process.pid, signal.SIGKILL)
                code = process.wait()
        except BaseException:
            if process.poll() is None:
                os.killpg(process.pid,signal.SIGTERM)
                process.wait(timeout=10)
            raise
    after = resource.getrusage(resource.RUSAGE_CHILDREN)
    receipt = {'exit_code':code,'timed_out':timed_out,'purpose':purpose,'finished_at':datetime.now(timezone.utc).isoformat(),'elapsed_seconds':time.monotonic()-started,'cpu_seconds':after.ru_utime+after.ru_stime-before.ru_utime-before.ru_stime,'stdout_stderr_path':str(output/'stdout_stderr.log'),'process_record':str(output/'process.json')}
    (output/'receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
    return receipt

def build_launch(original, destination):
    """Redirect output and drop null-valued model/diffuser/preprocess overrides.

    RFdiffusion's assemble_config_from_chk re-applies every override from
    HydraConfig for categories model/diffuser/preprocess via
    mytype(value.split('=')[1]); a literal null value raises
    TypeError: NoneType takes no arguments (array A attempt 1, receipt in
    array_A/scaffold_initial_01_failed_partial_T_null_v1/). Omitting those
    null-valued config overrides lets the checkpoint defaults apply, which
    matches the successful array B invocation (which carries no nulls).
    All other arguments — seed, 50-step schedule, contigs, masks, motifs,
    checkpoint, potentials — pass through unchanged.
    """
    stripped=[]
    for item in original:
        if item.startswith('inference.output_prefix='):
            stripped.append('inference.output_prefix='+str(destination))
            continue
        category=item.split('.')[0]
        if item.endswith('=null') and category in ('model','diffuser','preprocess','inference','contigmap'):
            continue
        stripped.append(item)
    return stripped


def admission(array="B"):
    control=json.loads((ROOT/'capacity_control.json').read_text())
    plan_path=ROOT/('resume_plan_A.json' if array=='A' else 'resume_plan.json')
    plan=json.loads(plan_path.read_text())
    grant=json.loads(Path(control['grant_path']).read_text())['additional_allowance']
    sample=collect_telemetry(ROOT)
    report={'scientific_job_started':False,'status':'paused_capacity','sample':sample,'array':array,'plan_path':str(plan_path)}
    if control['status'] in {'completed','cancelled','budget_exhausted','blocked_access'}:
        return dict(report,status='stopped')
    active=control.get('active_job')
    if active:
        try:
            process=psutil.Process(active['pid'])
            alive=abs(process.create_time()-active['created_at_unix'])<0.01 and process.is_running()
        except (psutil.NoSuchProcess,psutil.AccessDenied):
            alive=False
        return dict(report,status='already_running' if alive else 'reconciliation_required')
    if sample['campaign_processes']:
        return dict(report,status='already_running')
    if control.get('stage_state',{}).get(array+'_scaffold')=='native_sample_completed_unreviewed':
        return dict(report,status='stopped',reason=array+' native output exists; prepare dependent sequence stage instead of restarting')
    usage=control.get('additional_usage',{})
    timeout=plan['wall_timeout_seconds']
    if usage.get('active_seconds',0)+timeout>grant['active_seconds'] or usage.get('gpu_device_hours',0)+timeout/3600>grant['gpu_device_hours'] or usage.get('cpu_core_hours',0)>=grant['cpu_core_hours']:
        return dict(report,status='blocked_budget')
    latest_path=ROOT/'capacity_latest.json'
    latest=json.loads(latest_path.read_text()) if latest_path.exists() else {}
    timestamp=latest.get('timestamp')
    fresh=bool(timestamp) and (datetime.now(timezone.utc)-datetime.fromisoformat(timestamp)).total_seconds()<=600
    if fresh and latest.get('consecutive_ready_samples',0)>=2 and resource_ready(sample,plan['resource_admission']):
        report['status']='ready'
    elif fresh and resource_ready_co(sample, plan.get('co_admission',{})) and latest.get('co_admission_ready_samples',0)>=2:
        report['status']='ready_co'
    return report


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    modes=parser.add_mutually_exclusive_group(required=True)
    modes.add_argument('--check',action='store_true')
    modes.add_argument('--run-a',action='store_true')
    modes.add_argument('--run-b',action='store_true')
    modes.add_argument('--verify-route',action='store_true')
    parser.add_argument('--array',choices=['A','B'],default='B',help='Array for read-only capacity checks')
    options=parser.parse_args()
    if options.verify_route:
        output=ROOT/'durable_route_verification'
        receipt=execute_logged([sys.executable,'-c','import os; print("SOFTWARE_ROUTE_CHECK_ONLY", os.getpid())'],output,dict(os.environ),5,'software_route_verification_not_prediction')
        print(json.dumps(receipt,sort_keys=True))
        return 0 if receipt['exit_code']==0 else 1
    if options.check:
        print(json.dumps(admission(options.array),sort_keys=True))
        return 0
    array='A' if options.run_a else 'B'
    with (ROOT/'campaign_execution.lock').open('a') as lock:
        try:
            fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        except BlockingIOError:
            print(json.dumps({'scientific_job_started':False,'status':'already_running'}))
            return 0
        report=admission(array)
        if report['status'] not in ('ready','ready_co'):
            print(json.dumps(report,sort_keys=True))
            return 0
        control=json.loads((ROOT/'capacity_control.json').read_text())
        plan=json.loads((ROOT/('resume_plan_A.json' if array=='A' else 'resume_plan.json')).read_text())
        invocation_path=Path(plan['source_invocation_path'])
        if hashlib.sha256(invocation_path.read_bytes()).hexdigest()!=plan['source_invocation_sha256']:
            raise ValueError('Frozen source invocation changed; do not dispatch')
        for record in plan['runtime_source_hashes'].values():
            if hashlib.sha256(Path(record['path']).read_bytes()).hexdigest()!=record['sha256']:
                raise ValueError('Pinned runtime/checkpoint changed; do not dispatch')
        attempts=control.get(array+'_additional_native_starts',0)
        if attempts>=3:
            print(json.dumps({'scientific_job_started':False,'status':'stopped','reason':'Bounded additional startup allowance exhausted'}))
            return 0
        directory_name=('scaffold_initial_' if array=='A' else 'scaffold_full_restart_')+f'{attempts+1:02d}'
        output=ROOT/('array_'+array)/directory_name
        output.mkdir(parents=True,exist_ok=False)
        original=json.loads(invocation_path.read_text())['argv']
        command=build_launch(original,output/('denovo_5_'+array))
        executable=Path(command[0])
        site=executable.parent.parent/'lib/python3.9/site-packages'
        environment=dict(os.environ)
        binding=json.loads(Path(plan['launch_environment_path']).read_text())
        for key in binding['unset']:
            environment.pop(key,None)
        environment.update(binding['set'])
        environment.update({'CUDA_VISIBLE_DEVICES':'0','DGLBACKEND':'pytorch','OMP_NUM_THREADS':'2','OPENBLAS_NUM_THREADS':'2','MKL_NUM_THREADS':'2','HYDRA_FULL_ERROR':'1','WANDB_MODE':'disabled'})
        # Exact process-scoped library search path is hashed in the launch plan.
        assert environment['LD_LIBRARY_PATH'] == binding['set']['LD_LIBRARY_PATH']
        framework=subprocess.run([str(executable),'-c','import torch; print(torch.cuda.is_available()); assert torch.cuda.is_available(), "CUDA framework unavailable"'],env=environment,capture_output=True,text=True,timeout=30)
        (output/'cuda_startup_check.log').write_text(framework.stdout+framework.stderr)
        if framework.returncode:
            print(json.dumps({'scientific_job_started':False,'status':'paused_capacity','reason':'Actual CUDA framework startup failed'}))
            return 0
        control['active_job']={'pid':os.getpid(),'created_at_unix':psutil.Process().create_time(),'purpose':array+'_initial_RFdiffusion_full_schedule','output':str(output),'started_at':datetime.now(timezone.utc).isoformat()}
        control[array+'_additional_native_starts']=attempts+1
        control['status']='running_local_scaffold'
        temporary=ROOT/'capacity_control.json.new'
        temporary.write_text(json.dumps(control,indent=2)+'\n')
        os.replace(temporary,ROOT/'capacity_control.json')
        receipt=execute_logged(command,output,environment,plan['wall_timeout_seconds'],'native_RFdiffusion_'+array+'_initial_full_50_step')
        expected=[output/('denovo_5_'+array+'_42.pdb'),output/('denovo_5_'+array+'_42.trb')]
        complete=receipt['exit_code']==0 and not receipt['timed_out'] and all(p.exists() and p.stat().st_size>0 for p in expected)
        receipt['native_primary_outputs_present']=complete
        receipt['scientific_validation']='Native completion only; sequence design and all requested independent assessments remain required.'
        receipt['gpu_device_hours_upper_bound']=receipt['elapsed_seconds']/3600
        receipt['output_hashes']=[{'path':str(p),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p in expected if p.exists()]
        (output/'receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
        control=json.loads((ROOT/'capacity_control.json').read_text())
        usage=control['additional_usage']
        usage['active_seconds']+=receipt['elapsed_seconds']
        usage['cpu_core_hours']+=receipt['cpu_seconds']/3600
        usage['gpu_device_hours']+=receipt['gpu_device_hours_upper_bound']
        control['active_job']=None
        control['last_native_receipt']=str(output/'receipt.json')
        control['stage_state'][array+'_scaffold']='native_sample_completed_unreviewed' if complete else 'native_attempt_failed_review_before_retry'
        control['status']='awaiting_sequence_preparation' if complete else 'paused_for_failure_review'
        temporary.write_text(json.dumps(control,indent=2)+'\n')
        os.replace(temporary,ROOT/'capacity_control.json')
        with (ROOT/'action_history.jsonl').open('a') as history:
            history.write(json.dumps({'timestamp':datetime.now(timezone.utc).isoformat(),'action':'native_'+array+'_attempt_finished','receipt':str(output/'receipt.json'),'native_output_present':complete})+'\n')
        print(json.dumps(receipt,sort_keys=True))
        return 0 if complete else 1


if __name__=='__main__':
    raise SystemExit(main())
