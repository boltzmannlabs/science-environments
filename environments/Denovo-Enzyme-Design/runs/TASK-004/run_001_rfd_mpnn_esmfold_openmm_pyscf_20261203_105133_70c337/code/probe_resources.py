#!/usr/bin/env python3
"""Read-only host capacity sampling; never starts or signals a workload."""
from pathlib import Path
import fcntl
import hashlib
import json
import math
import os
import shutil
import subprocess
import time
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parent
CONTROL = ROOT / 'pipeline_control.json'


def change_signal(sample, control_sha):
    """Coarse wake-up buckets only, not scientific admission thresholds."""
    cpu = sample.get('cpu', {})
    def bucket(value, width):
        return None if value is None else int(value // width)
    return {'control_sha256': control_sha,
            'cpu_pressure_bucket_25pct': bucket(cpu.get('utilization_percent'), 25),
            'effective_cpu_cores': cpu.get('effective_cores'),
            'available_ram_bucket_4GiB': bucket(sample.get('memory', {}).get('available_bytes'), 4 * 1024**3),
            'free_disk_bucket_5GiB': bucket(sample.get('disk', {}).get('free_bytes'), 5 * 1024**3),
            'gpus': [{'uuid': g['uuid'], 'free_memory_bucket_2GiB': bucket(g.get('free_mib'), 2048),
                      'utilization_bucket_25pct': bucket(g.get('utilization_percent'), 25)} for g in sample.get('gpus', [])],
            'probe_errors': sample.get('errors', [])}


def measure():
    started = time.process_time()
    errors = []
    def cpu_ticks():
        values = list(map(int, Path('/proc/stat').read_text().splitlines()[0].split()[1:]))
        # guest/guest_nice already included in user/nice, so omit them.
        return sum(values[:8]), values[3] + values[4]
    cpu = {'effective_cores': len(os.sched_getaffinity(0)), 'utilization_percent': None}
    try:
        a, idle_a = cpu_ticks()
        time.sleep(0.25)
        b, idle_b = cpu_ticks()
        if b > a:
            cpu['utilization_percent'] = round(100 * (1 - (idle_b - idle_a) / (b - a)), 2)
        cpu['load_average'] = os.getloadavg()
        for directory in [Path('/sys/fs/cgroup'), Path('/sys/fs/cgroup' + next((s.split(':',2)[2] for s in Path('/proc/self/cgroup').read_text().splitlines() if s.startswith('0::')), ''))]:
            quota_file = directory / 'cpu.max'
            if quota_file.exists():
                quota, period = quota_file.read_text().split()
                cpu['cgroup_cpu_max'] = [quota, period]
                if quota != 'max':
                    cpu['effective_cores'] = min(cpu['effective_cores'], int(quota) / int(period))
                break
    except (OSError, ValueError, IndexError):
        errors.append('cpu_probe_failed')
    memory = {}
    try:
        info = {line.split(':')[0]: int(line.split()[1]) * 1024 for line in Path('/proc/meminfo').read_text().splitlines()}
        memory = {'available_bytes': info['MemAvailable'], 'total_bytes': info['MemTotal'], 'scope': 'host RAM; cgroup reported separately when available'}
        for name in ['memory.max', 'memory.current']:
            p = Path('/sys/fs/cgroup') / name
            if p.exists():
                memory[name] = p.read_text().strip()
    except (OSError, ValueError, KeyError):
        errors.append('memory_probe_failed')
    disk = {}
    try:
        usage = shutil.disk_usage(ROOT)
        disk = {'total_bytes': usage.total, 'free_bytes': usage.free}
    except OSError:
        errors.append('disk_probe_failed')
    gpus = []
    try:
        result = subprocess.run(['nvidia-smi', '--query-gpu=uuid,name,memory.total,memory.free,utilization.gpu', '--format=csv,noheader,nounits'], capture_output=True, text=True, timeout=8, check=True)
        for line in result.stdout.splitlines():
            uid, name, total, free, utilization = [part.strip() for part in line.split(',')]
            gpus.append({'uuid': uid, 'name': name, 'total_mib': int(total), 'free_mib': int(free), 'utilization_percent': int(utilization)})
    except (OSError, subprocess.SubprocessError, ValueError):
        errors.append('gpu_probe_failed_or_unavailable')
    return {'timestamp': datetime.now(timezone.utc).isoformat(), 'cpu': cpu, 'memory': memory,
            'disk': disk, 'gpus': gpus, 'errors': errors,
            'probe_cpu_seconds': time.process_time() - started,
            'scope': 'Observations only; no exclusive reservation or model-specific readiness is inferred.'}


def main():
    ROOT.mkdir(parents=True, exist_ok=True)
    with (ROOT / '.probe.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        sample = measure()
        sample['controller_state_sha256'] = None
        state_hash = 'state-unconfigured'
        config_hash = 'config-unconfigured'
        control_bytes = CONTROL.read_bytes() if CONTROL.exists() else b'no-control'
        control = json.loads(control_bytes) if CONTROL.exists() else {}
        for key, dest in [('latest_continuation', 'state'), ('protflow_config', 'config')]:
            path = Path(control.get(key, '/does-not-exist'))
            if dest == 'state':
                path = path / 'state.json'
            if path.is_file():
                digest = hashlib.sha256(path.read_bytes()).hexdigest()
                if dest == 'state':
                    state_hash = digest
                    sample['controller_state_sha256'] = digest
                else:
                    config_hash = digest
        gate_hash = hashlib.sha256(control_bytes + state_hash.encode() + config_hash.encode()).hexdigest()
        with (ROOT / 'resource_history.jsonl').open('a') as history:
            history.write(json.dumps(sample, sort_keys=True) + '\n')
        temporary = ROOT / 'latest_resources.json.tmp'
        temporary.write_text(json.dumps(sample, indent=2) + '\n')
        os.replace(temporary, ROOT / 'latest_resources.json')
        print(json.dumps(change_signal(sample, gate_hash), sort_keys=True))

if __name__ == '__main__':
    main()
