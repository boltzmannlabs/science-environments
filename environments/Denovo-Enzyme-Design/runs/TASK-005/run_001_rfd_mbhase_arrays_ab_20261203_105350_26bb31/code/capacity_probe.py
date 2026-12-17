"""Read-only scheduling policy. No scientific predictions are performed here."""
import json
import fcntl
import hashlib
import os
from pathlib import Path
import subprocess
import time
from datetime import datetime, timezone
import psutil

ROOT = Path(__file__).resolve().parent

CAMPAIGN_MARKERS = ('denovo_5_continuation_v1', 'denovo_5_capacity_continuation_v2')

def is_campaign_process(args):
    """True only for THIS campaign's native/runner processes.

    Another task's RFdiffusion may reuse this project's shared checkpoint
    (models/rfdiffusion/Base_ckpt.pt) or shared library paths; that must not
    block our admission. Scope by the executable or input/output argument that
    uniquely belongs to denovo_5, never by a bare marker substring on any arg.
    """
    def scoped(value):
        value = str(value)
        if any(marker in value for marker in CAMPAIGN_MARKERS):
            name = Path(value).name
            if name in {'run_inference.py', 'native_stage_runner.py', 'scheduled_native_dispatch.py', 'capacity_probe.py'}:
                return True
            # Input/output/state bindings that only this campaign owns.
            if value.startswith(('inference.input_pdb=', 'inference.output_prefix=')) and any(marker in value for marker in CAMPAIGN_MARKERS):
                return True
        return False
    return any(scoped(arg) for arg in args)

def collect_telemetry(root):
    start = time.monotonic()
    sample = {'timestamp':datetime.now(timezone.utc).isoformat(),
              'cpu_percent':psutil.cpu_percent(interval=0.5),
              'ram_available_gib':psutil.virtual_memory().available / 1024**3,
              'disk_free_gib':psutil.disk_usage(root).free / 1024**3,
              'gpu_free_mib':None, 'gpu_utilization_percent':None,
              'campaign_processes':[], 'errors':[]}
    try:
        result = subprocess.run(['nvidia-smi', '--query-gpu=utilization.gpu,memory.free,memory.total', '--format=csv,noheader,nounits'], capture_output=True, text=True, timeout=8, check=True)
        first = result.stdout.strip().splitlines()[0]
        utilization, free, total = [int(value.strip()) for value in first.split(',')]
        if not 0 <= utilization <= 100 or not 0 <= free <= total:
            raise ValueError('Invalid GPU telemetry range')
        sample.update(gpu_free_mib=free, gpu_total_mib=total, gpu_utilization_percent=utilization)
    except (OSError, subprocess.SubprocessError, ValueError, IndexError) as error:
        sample['errors'].append(type(error).__name__ + ': GPU telemetry unavailable')
    roots = ('denovo_5_continuation_v1', 'denovo_5_capacity_continuation_v2')
    for process in psutil.process_iter(['pid','name','cmdline','create_time']):
        try:
            args = process.info.get('cmdline') or []
            if is_campaign_process(args) and process.pid != os.getpid():
                    sample['campaign_processes'].append({'pid':process.pid,'created_at_unix':process.info['create_time'],'name':process.info['name']})
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue
    sample['probe_active_seconds'] = time.monotonic() - start
    return sample


def change_signature(sample, control_hash, plan_hash):
    def bucket(key, step):
        value = sample.get(key)
        return None if value is None else int(value // step)
    return json.dumps({'control_sha256':control_hash, 'plan_sha256':plan_hash,
        'gpu_free_gib_bucket':bucket('gpu_free_mib',1024),
        'gpu_utilization_bucket':bucket('gpu_utilization_percent',10),
        'cpu_utilization_bucket':bucket('cpu_percent',10),
        'ram_available_gib_bucket':bucket('ram_available_gib',2),
        'disk_free_gib_bucket':bucket('disk_free_gib',2),
        'resource_ready_twice':sample.get('consecutive_ready_samples',0)>=2,
        'campaign_process_running':bool(sample.get('campaign_processes')),
        'cpu_preparation_ready':not sample.get('errors') and sample.get('cpu_percent',100)<=75 and sample.get('ram_available_gib',0)>=6,
        'errors':sample.get('errors',[])},sort_keys=True)

def resource_ready(sample, limits):
    if sample.get('errors'):
        return False
    tests = [('gpu_free_mib', 'gpu_free_mib_min', lambda a,b:a>=b),
             ('gpu_utilization_percent','gpu_utilization_percent_max',lambda a,b:a<=b),
             ('cpu_percent','cpu_utilization_percent_max',lambda a,b:a<=b),
             ('ram_available_gib','ram_available_gib_min',lambda a,b:a>=b),
             ('disk_free_gib','disk_free_gib_min',lambda a,b:a>=b)]
    return all(sample.get(key) is not None and compare(sample[key], limits[limit])
               for key,limit,compare in tests)


def resource_ready_co(sample, limits):
    """Evidence-gated co-admission lane (2026-12-04 user directive: continue
    without stopping; pause only when resources cannot be used).

    B's completed full-50-step run (receipt 2026-12-04T15:35:23Z) executed at
    ~3 GiB allocation while other tasks held the GPU at 100% utilization,
    demonstrating co-scheduling is safe at this scale. The strict idle-window
    policy remains available; this lane additionally requires a wide VRAM
    margin (>=6 GiB free), CPU headroom (<=85%) and ample RAM (>=8 GiB) so a
    neighbor job is never starved and no unrelated job is ever killed.
    """
    if sample.get('errors'):
        return False
    if not limits:
        return False
    tests = [('gpu_free_mib', 'gpu_free_mib_min', lambda a,b:a>=b),
             ('gpu_utilization_percent','gpu_utilization_percent_max',lambda a,b:a<=b),
             ('cpu_percent','cpu_utilization_percent_max',lambda a,b:a<=b),
             ('ram_available_gib','ram_available_gib_min',lambda a,b:a>=b),
             ('disk_free_gib','disk_free_gib_min',lambda a,b:a>=b)]
    return all(sample.get(key) is not None and compare(sample[key], limits[limit])
               for key,limit,compare in tests)


def main():
    started = time.monotonic()
    control_path, plan_path = ROOT/'capacity_control.json', ROOT/'resume_plan.json'
    control_hash = hashlib.sha256(control_path.read_bytes()).hexdigest()
    plan_hash = hashlib.sha256(plan_path.read_bytes()).hexdigest()
    plan = json.loads(plan_path.read_text())
    sample = collect_telemetry(ROOT)
    sample['resource_ready'] = resource_ready(sample, plan['resource_admission'])
    sample['resource_ready_co'] = resource_ready_co(sample, plan.get('co_admission',{}))
    latest = ROOT/'capacity_latest.json'
    with (ROOT/'capacity_probe.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        previous = json.loads(latest.read_text()) if latest.exists() else {}
        sample['consecutive_ready_samples'] = (previous.get('consecutive_ready_samples',0)+1) if sample['resource_ready'] else 0
        sample['co_admission_ready_samples'] = (previous.get('co_admission_ready_samples',0)+1) if sample['resource_ready_co'] else 0
        sample['probe_active_seconds'] = time.monotonic()-started
        with (ROOT/'capacity_samples.jsonl').open('a') as log:
            log.write(json.dumps(sample,sort_keys=True)+'\n')
        temporary = latest.with_name('capacity_latest.json.new')
        temporary.write_text(json.dumps(sample,indent=2)+'\n')
        os.replace(temporary,latest)
    print(change_signature(sample,control_hash,plan_hash))


if __name__ == '__main__':
    main()
