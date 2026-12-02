import csv, hashlib, json, re
from pathlib import Path
B = Path("/home/boltzmann10/science-environments/environments/antibody_design")
T = "task_009_trem2_scfv_design"
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()

# --- new config: exact two keys; basis -> run.json evidence ---
cfg_p = B/f"configs/{T}/run_003_epitope_abgen_local.json"
cfg = json.loads(cfg_p.read_text())
basis = cfg["tokens_used"].pop("basis")
cfg_p.write_text(json.dumps(cfg, indent=2) + "\n")
rj_p = B/f"results/{T}/run_003_epitope_abgen_local/run.json"
rj = json.loads(rj_p.read_text())
rj["evidence"]["agent_usage_basis"] = basis
rj_p.write_text(json.dumps(rj, indent=1) + "\n")

# --- new run: repin both yaml hashes + refresh inventory (incl stale metrics row) ---
src_yaml = B/f"src/{T}/run_003_epitope_abgen_local/run.yaml"
yml = src_yaml.read_text()
yml = re.sub(r"sha256: [0-9a-f]{64}(?=\n  agent_settings)", "sha256: " + sha(rj_p), yml, count=1)
m = re.search(r'agent_settings:\n(?:.*\n)*?\s+sha256: ([0-9a-f]{64})', yml)
yml = yml.replace(m.group(1), sha(cfg_p), 1)
src_yaml.write_text(yml)
inv_p = B/f"src/{T}/run_003_epitope_abgen_local/inputs/execution_records/run_files.csv"
rows = list(csv.DictReader(open(inv_p)))
met = B/f"results/{T}/run_003_epitope_abgen_local/raw/metrics_native_definitions.json"
for r in rows:
    if r["path"] == "run.yaml":
        r["sha256"] = sha(src_yaml); r["bytes"] = str(src_yaml.stat().st_size)
    if r["path"].endswith("run_003_epitope_abgen_local.json"):
        r["sha256"] = sha(cfg_p); r["bytes"] = str(cfg_p.stat().st_size)
    if r["path"] == "@results/run.json":
        r["sha256"] = sha(rj_p); r["bytes"] = str(rj_p.stat().st_size)
    if r["path"] == "@results/raw/metrics_native_definitions.json":
        r["sha256"] = sha(met); r["bytes"] = str(met.stat().st_size)
with open(inv_p, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=rows[0].keys()); w.writeheader(); w.writerows(rows)

# --- three old runs: fix inline agent_settings sha (config bytes changed when basis removed) ---
for run in ("run_002_epitope_abgen","run_002_igdesign_local","run_003_agcdr_backbone"):
    cfg_p = B/f"configs/{T}/{run}.json"; src_yaml = B/f"src/{T}/{run}/run.yaml"
    yml = src_yaml.read_text()
    m = re.search(r'agent_settings: \{[^\n]*"sha256": "([0-9a-f]{64})"', yml)
    yml = yml.replace(m.group(1), sha(cfg_p), 1)
    src_yaml.write_text(yml)
    inv_p = B/f"src/{T}/{run}/inputs/execution_records/run_files.csv"
    rows = list(csv.DictReader(open(inv_p)))
    for r in rows:
        if r["path"] == "run.yaml":
            r["sha256"] = sha(src_yaml); r["bytes"] = str(src_yaml.stat().st_size)
        if r["path"].endswith(f"{run}.json"):
            r["sha256"] = sha(cfg_p); r["bytes"] = str(cfg_p.stat().st_size)
    with open(inv_p, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=rows[0].keys()); w.writeheader(); w.writerows(rows)
    print(run, "agent sha fixed")
print("done")
