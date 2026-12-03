import csv, hashlib, json, re
from pathlib import Path
B = Path("/home/boltzmann10/science-environments/environments/antibody_design")
T = "task_009_trem2_scfv_design"
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()

# 1) new local config: proper nested usage (honest estimate + basis)
new_cfg = {
  "use_subagent": False,
  "llm_model": "glm",
  "llm_version": "5.3",
  "tokens_used": {
    "input_output": "~80000",
    "cache_reads": "~400000",
    "basis": "session GLM usage attributed to this continuation segment, 2026-11-16 20:45-22:40Z (approximate)"
  },
  "time_budget": {"minutes": 115}
}
(B/f"configs/{T}/run_003_epitope_abgen_local.json").write_text(json.dumps(new_cfg, indent=2) + "\n")

# 2) three old configs: move basis out of tokens_used into run.json evidence
RUNS = ["run_002_epitope_abgen", "run_002_igdesign_local", "run_003_agcdr_backbone"]
for run in RUNS:
    cfg_p = B/f"configs/{T}/{run}.json"
    cfg = json.loads(cfg_p.read_text())
    basis = cfg["tokens_used"].pop("basis", None)
    cfg_p.write_text(json.dumps(cfg, indent=2) + "\n")
    rj_p = B/f"results/{T}/{run}/run.json"
    rj = json.loads(rj_p.read_text())
    ev = rj.setdefault("evidence", {})
    if basis and not any("basis" in str(v) for v in ev.values()):
        ev["agent_usage_basis"] = basis + " (moved from config per guide lines 83-84 shape)"
        rj_p.write_text(json.dumps(rj, indent=1) + "\n")
    # 3) refresh run.yaml hashes (scientific may have changed if run.json edited; agent always)
    src_yaml = B/f"src/{T}/{run}/run.yaml"
    yml = src_yaml.read_text()
    yml = re.sub(r"sha256: [0-9a-f]{64}(?=\n  agent_settings)", "sha256: " + sha(rj_p), yml, count=1)
    yml = re.sub(r"(agent_settings:\n(?:.*\n)*?\s+sha256: )[0-9a-f]{64}", lambda m: m.group(1) + sha(cfg_p), yml, count=1)
    src_yaml.write_text(yml)
    # refresh inventory rows for this run
    inv_p = B/f"src/{T}/{run}/inputs/execution_records/run_files.csv"
    if inv_p.exists():
        rows = list(csv.DictReader(open(inv_p)))
        for r in rows:
            if r["path"].endswith("run.yaml") or r["path"] == "run.yaml":
                r["sha256"] = sha(src_yaml); r["bytes"] = str(src_yaml.stat().st_size)
            if r["path"].endswith(f"configs/{T}/{run}.json") or r["path"].endswith(f"{run}.json"):
                r["sha256"] = sha(cfg_p); r["bytes"] = str(cfg_p.stat().st_size)
            if r["path"].endswith("run.json") and r["path"].startswith("@"):
                r["sha256"] = sha(rj_p); r["bytes"] = str(rj_p.stat().st_size)
        with open(inv_p, "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=rows[0].keys()); w.writeheader(); w.writerows(rows)
    print(run, "config+yaml+inventory refreshed")

# 4) new run yaml + inventory refresh
run = "run_003_epitope_abgen_local"
src_yaml = B/f"src/{T}/{run}/run.yaml"
rj_p = B/f"results/{T}/{run}/run.json"
cfg_p = B/f"configs/{T}/{run}.json"
yml = src_yaml.read_text()
yml = re.sub(r"(agent_settings:\n(?:.*\n)*?\s+sha256: )[0-9a-f]{64}", lambda m: m.group(1) + sha(cfg_p), yml, count=1)
src_yaml.write_text(yml)
inv_p = B/f"src/{T}/{run}/inputs/execution_records/run_files.csv"
rows = list(csv.DictReader(open(inv_p)))
for r in rows:
    if r["path"] == "run.yaml":
        r["sha256"] = sha(src_yaml); r["bytes"] = str(src_yaml.stat().st_size)
    if r["path"].endswith("run_003_epitope_abgen_local.json"):
        r["sha256"] = sha(cfg_p); r["bytes"] = str(cfg_p.stat().st_size)
with open(inv_p, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=rows[0].keys()); w.writeheader(); w.writerows(rows)
print("new local run config shape fixed; yaml+inventory refreshed")
