#!/usr/bin/env python3
"""
Resource-aware controller for TASK-005 pH-dependent antibody complex MD.

User directive (2026-12-08): monitor CPU, GPU and VRAM; pause compute-heavy
stages when they are busy and resume when they are free.

The controller is a gate: it blocks a stage from launching (or suspends a
running mdrun) while CPU/GPU/VRAM pressure exceeds the frozen thresholds,
and releases it when resources are free again. It never alters scientific
content; it only schedules execution.

Usage:
    python3 resource_controller.py gate      # block until resources free, then exit 0
    python3 resource_controller.py status    # one-shot snapshot
    python3 resource_controller.py supervise --cmd "gmx mdrun ..." \
            --log supervise.log              # run cmd, pause/resume on pressure

Thresholds (frozen): see THRESHOLDS below.
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
import time

# Frozen resource thresholds. Tunable but recorded here for reproducibility.
THRESHOLDS = {
    "cpu_busy_pct": 85.0,        # system CPU busy percent above which we pause
    "gpu_busy_pct": 85.0,        # GPU utilization percent above which we pause
    "vram_busy_pct": 85.0,       # VRAM used fraction above which we pause
    "mem_available_gb_min": 2.0, # minimum available system RAM to proceed
    "poll_interval_s": 10.0,
    "consecutive_free_samples": 2,  # require N free samples before resuming
}


def _run(cmd):
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
        return r.returncode, r.stdout, r.stderr
    except Exception as e:
        return -1, "", str(e)


def cpu_busy_pct():
    # Read /proc/stat twice for an accurate busy percent over a short window.
    def sample():
        with open("/proc/stat") as f:
            for line in f:
                if line.startswith("cpu "):
                    p = line.split()
                    vals = list(map(int, p[1:8]))
                    idle = vals[3] + vals[4]
                    total = sum(vals)
                    return idle, total
        return 0, 0
    i1, t1 = sample()
    time.sleep(1.0)
    i2, t2 = sample()
    dt = t2 - t1
    if dt <= 0:
        return 0.0
    di = i2 - i1
    busy = 100.0 * (1.0 - di / dt)
    return max(0.0, min(100.0, busy))


def mem_available_gb():
    try:
        with open("/proc/meminfo") as f:
            for line in f:
                if line.startswith("MemAvailable:"):
                    return int(line.split()[1]) / (1024 ** 2)
    except Exception:
        pass
    return 0.0


def gpu_snapshot():
    """Return (busy_pct, vram_used_pct, vram_used_mb, vram_total_mb) or None."""
    if not shutil.which("nvidia-smi"):
        return None
    rc, out, _ = _run([
        "nvidia-smi",
        "--query-gpu=utilization.gpu,memory.used,memory.total",
        "--format=csv,noheader,nounits",
    ])
    if rc != 0 or not out.strip():
        return None
    busy_sum = used_sum = total_sum = 0.0
    n = 0
    for line in out.strip().splitlines():
        parts = [p.strip() for p in line.split(",")]
        if len(parts) < 3:
            continue
        busy_sum += float(parts[0])
        used_sum += float(parts[1])
        total_sum += float(parts[2])
        n += 1
    if n == 0:
        return None
    busy = busy_sum / n
    vram_pct = 100.0 * used_sum / total_sum if total_sum else 0.0
    return busy, vram_pct, used_sum, total_sum


def snapshot():
    s = {
        "timestamp": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "cpu_busy_pct": round(cpu_busy_pct(), 1),
        "mem_available_gb": round(mem_available_gb(), 2),
    }
    g = gpu_snapshot()
    if g is None:
        s["gpu_busy_pct"] = None
        s["vram_busy_pct"] = None
        s["vram_used_mb"] = None
        s["vram_total_mb"] = None
    else:
        s["gpu_busy_pct"] = round(g[0], 1)
        s["vram_busy_pct"] = round(g[1], 1)
        s["vram_used_mb"] = round(g[2], 1)
        s["vram_total_mb"] = round(g[3], 1)
    return s


def is_free(s):
    if s["cpu_busy_pct"] > THRESHOLDS["cpu_busy_pct"]:
        return False
    if s["mem_available_gb"] < THRESHOLDS["mem_available_gb_min"]:
        return False
    if s["gpu_busy_pct"] is not None and s["gpu_busy_pct"] > THRESHOLDS["gpu_busy_pct"]:
        return False
    if s["vram_busy_pct"] is not None and s["vram_busy_pct"] > THRESHOLDS["vram_busy_pct"]:
        return False
    return True


def gate(log=None, max_wait_s=None):
    """Block until resources are free (consecutive samples), then return True."""
    t0 = time.time()
    free_streak = 0
    while True:
        s = snapshot()
        free = is_free(s)
        free_streak = free_streak + 1 if free else 0
        msg = f"[gate] {json.dumps(s)} free={free} streak={free_streak}"
        if log:
            with open(log, "a") as f:
                f.write(msg + "\n")
        print(msg, flush=True)
        if free_streak >= THRESHOLDS["consecutive_free_samples"]:
            return True
        if max_wait_s and time.time() - t0 > max_wait_s:
            print("[gate] max wait exceeded; proceeding anyway", flush=True)
            return True
        time.sleep(THRESHOLDS["poll_interval_s"])


def supervise(cmd, log):
    """Run cmd; if a heavy stage is requested, gate first. mdrun pause/resume
    is handled by the caller via SIGSTOP/SIGCONT on resource pressure."""
    with open(log, "a") as f:
        f.write(f"[supervise] launching: {cmd}\n")
    gate(log=log)
    proc = subprocess.Popen(cmd, shell=True, stdout=subprocess.PIPE,
                            stderr=subprocess.STDOUT, text=True)
    # Monitor the child; pause it if resources become busy, resume when free.
    paused = False
    while proc.poll() is None:
        s = snapshot()
        if not is_free(s) and not paused:
            try:
                os.kill(proc.pid, 19)  # SIGSTOP
                paused = True
                with open(log, "a") as f:
                    f.write(f"[supervise] PAUSED pid={proc.pid} {json.dumps(s)}\n")
            except Exception:
                pass
        elif is_free(s) and paused:
            try:
                os.kill(proc.pid, 18)  # SIGCONT
                paused = False
                with open(log, "a") as f:
                    f.write(f"[supervise] RESUMED pid={proc.pid}\n")
            except Exception:
                pass
        time.sleep(THRESHOLDS["poll_interval_s"])
    out = proc.stdout.read() if proc.stdout else ""
    with open(log, "a") as f:
        f.write(f"[supervise] exit={proc.returncode}\n{out}\n")
    return proc.returncode


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="mode", required=True)
    sub.add_parser("status")
    g = sub.add_parser("gate")
    g.add_argument("--log")
    g.add_argument("--max-wait-s", type=float)
    sv = sub.add_parser("supervise")
    sv.add_argument("--cmd", required=True)
    sv.add_argument("--log", required=True)
    a = ap.parse_args()

    if a.mode == "status":
        print(json.dumps(snapshot(), indent=2))
    elif a.mode == "gate":
        sys.exit(0 if gate(log=a.log, max_wait_s=a.max_wait_s) else 1)
    elif a.mode == "supervise":
        sys.exit(supervise(a.cmd, a.log))


if __name__ == "__main__":
    main()