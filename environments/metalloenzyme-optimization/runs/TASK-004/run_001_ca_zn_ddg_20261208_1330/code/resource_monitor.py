#!/usr/bin/env python3
"""TASK-004 resource monitor v2 (replaces broken bash version).
Polls CPU%, load, RAM, disk, GPU util + VRAM every POLL seconds; appends to logs/resources.csv.
Also writes logs/resource_state.json with a busy/idle verdict for the pause/resume gate.
"""
import csv, json, os, re, subprocess, sys, time, datetime

RUN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOG = os.path.join(RUN, 'logs', 'resources.csv')
STATE = os.path.join(RUN, 'logs', 'resource_state.json')
POLL = int(os.sys.argv[1]) if len(os.sys.argv) > 1 else 30

# Gate thresholds (user: pause when busy, resume when free)
BUSY_CPU_PCT = 85.0      # total CPU utilisation above this = busy
BUSY_LOAD_PER_CORE = 1.5 # load1 per core above this = busy
BUSY_GPU_UTIL = 70.0     # GPU util % above this = busy
BUSY_VRAM_PCT = 70.0     # VRAM used % above this = busy
MIN_RAM_AVAIL_GB = 8.0   # less available RAM than this = busy

def sh(cmd):
    try:
        return subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=25).stdout
    except Exception:
        return ''

def cpu_pct():
    # two samples of /proc/stat (avoids top locale parsing bugs)
    def snap():
        with open('/proc/stat') as f:
            parts = f.readline().split()[1:]
        vals = list(map(int, parts))
        idle = vals[3] + (vals[4] if len(vals) > 4 else 0)
        return idle, sum(vals)
    i1, t1 = snap(); time.sleep(1.0); i2, t2 = snap()
    dt = t2 - t1
    return 100.0 * (1 - (i2 - i1) / dt) if dt > 0 else 0.0

def loadavg():
    try:
        return os.getloadavg()[0]
    except OSError:
        return 0.0

def mem():
    out = sh("free -g | awk '/^Mem:/{print $3, $7}'").split()
    if len(out) == 2:
        return float(out[0]), float(out[1])
    return None, None

def disk_free_gb():
    st = os.statvfs(RUN)
    return st.f_bavail * st.f_frsize / 1e9

def gpu():
    out = sh("nvidia-smi --query-gpu=utilization.gpu,memory.used,memory.total --format=csv,noheader,nounits").strip()
    if not out:
        return None, None, None
    u, m, t = [float(x) for x in out.split(',')]
    return u, m, t

def ncores():
    return os.cpu_count() or 1

def main():
    if not os.path.exists(LOG):
        with open(LOG, 'w', newline='') as f:
            csv.writer(f).writerow(['timestamp_iso', 'cpu_pct', 'load1', 'load1_per_core', 'mem_used_gb',
                                    'mem_avail_gb', 'disk_free_gb', 'gpu_util_pct', 'gpu_mem_used_mib', 'gpu_mem_total_mib'])
    nc = ncores()
    while True:
        ts = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')
        c = cpu_pct(); l = loadavg(); mu, ma = mem(); df = disk_free_gb(); gu, gm, gt = gpu()
        lpc = l / nc if nc else 0
        busy_reasons = []
        if c > BUSY_CPU_PCT: busy_reasons.append(f'cpu={c:.0f}%')
        if lpc > BUSY_LOAD_PER_CORE: busy_reasons.append(f'load/core={lpc:.2f}')
        if ma is not None and ma < MIN_RAM_AVAIL_GB: busy_reasons.append(f'ram_avail={ma:.0f}GB')
        if gu is not None and gu > BUSY_GPU_UTIL: busy_reasons.append(f'gpu={gu:.0f}%')
        if gm is not None and gt and gm / gt * 100 > BUSY_VRAM_PCT: busy_reasons.append(f'vram={gm/gt*100:.0f}%')
        state = 'busy' if busy_reasons else 'idle'
        with open(LOG, 'a', newline='') as f:
            csv.writer(f).writerow([ts, f'{c:.1f}', f'{l:.2f}', f'{lpc:.2f}',
                                    ma if ma is None else f'{mu:.0f}', f'{ma:.0f}' if ma is not None else 'NA',
                                    f'{df:.0f}', gu, gm, gt])
        with open(STATE, 'w') as f:
            json.dump({'ts': ts, 'state': state, 'busy_reasons': busy_reasons,
                       'cpu_pct': round(c, 1), 'load1': round(l, 2), 'load1_per_core': round(lpc, 2),
                       'mem_avail_gb': ma, 'gpu_util_pct': gu, 'gpu_mem_used_mib': gm, 'gpu_mem_total_mib': gt,
                       'thresholds': {'cpu_pct': BUSY_CPU_PCT, 'load_per_core': BUSY_LOAD_PER_CORE,
                                      'gpu_util': BUSY_GPU_UTIL, 'vram_pct': BUSY_VRAM_PCT,
                                      'min_ram_avail_gb': MIN_RAM_AVAIL_GB}}, f, indent=1)
        time.sleep(POLL)

if __name__ == '__main__':
    main()