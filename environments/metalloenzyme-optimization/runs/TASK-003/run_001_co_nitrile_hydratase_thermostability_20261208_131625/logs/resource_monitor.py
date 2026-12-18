# Resource telemetry daemon for TASK-003: samples CPU, GPU, VRAM, RAM every 30 s.
import csv, json, os, subprocess, time, datetime

RUN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TELEM = os.path.join(RUN, "telemetry")
os.makedirs(TELEM, exist_ok=True)
CSV_PATH = os.path.join(TELEM, "resources.csv")
STATE_PATH = os.path.join(TELEM, "status.json")

# CPU busy threshold and GPU thresholds (percent)
CPU_BUSY = 85.0
GPU_BUSY = 80.0
VRAM_BUSY_MIB = 11000.0

new = not os.path.exists(CSV_PATH)
f = open(CSV_PATH, "a", newline="")
w = csv.writer(f)
if new:
    w.writerow(["utc", "cpu_pct", "gpu_util_pct", "vram_used_mib", "vram_total_mib", "ram_used_gb", "ram_total_gb", "load1"])

def nvidia():
    try:
        out = subprocess.check_output(
            ["nvidia-smi", "--query-gpu=utilization.gpu,memory.used,memory.total",
             "--format=csv,noheader,nounits"], timeout=15).decode()
        parts = [p.strip() for p in out.strip().split("\n")[0].split(",")]
        return float(parts[0]), float(parts[1]), float(parts[2])
    except Exception:
        return None, None, None

while True:
    ts = datetime.datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ")
    try:
        cpu = float(subprocess.check_output(["bash", "-c",
            "top -bn2 -d0.5 | grep '%Cpu' | tail -1 | sed 's/.*, *\\([0-9.]*\\) *id.*/\\1/'"]).decode().strip())
        cpu_used = round(100.0 - cpu, 1)
    except Exception:
        cpu_used = None
    gpu_u, vram_u, vram_t = nvidia()
    mem = os.popen("free -g | awk '/^Mem:/{print $3, $2}'").read().split()
    ram_u = float(mem[0]) if mem else None
    ram_t = float(mem[1]) if mem else None
    try:
        load1 = float(os.getloadavg()[0])
    except Exception:
        load1 = None
    w.writerow([ts, cpu_used, gpu_u, vram_u, vram_t, ram_u, ram_t, load1])
    f.flush()
    busy = []
    if cpu_used is not None and cpu_used >= CPU_BUSY: busy.append("cpu")
    if gpu_u is not None and gpu_u >= GPU_BUSY: busy.append("gpu")
    if vram_u is not None and vram_t is not None and vram_u >= VRAM_BUSY_MIB: busy.append("vram")
    json.dump({"utc": ts, "busy": busy, "cpu_pct": cpu_used, "gpu_util": gpu_u,
               "vram_used_mib": vram_u, "vram_total_mib": vram_t,
               "ram_used_gb": ram_u, "ram_total_gb": ram_t, "load1": load1},
              open(STATE_PATH, "w"), indent=1)
    time.sleep(30)
