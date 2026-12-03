import csv, hashlib, json, re
from pathlib import Path
B = Path("/home/boltzmann10/science-environments/environments/antibody_design")
T = "task_009_trem2_scfv_design"; RUN = "run_003_epitope_abgen_local"
SRC = B / f"src/{T}/{RUN}"; RES = B / f"results/{T}/{RUN}"
ER = SRC / "inputs/execution_records"
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()

rj = json.loads((RES/"run.json").read_text())
# (1) recognized snapshot keys: string alias + sha256 key
ev = rj["evidence"]
fc_sha = sha(ER/"full_config.json")
ev.pop("full_config", None)
ev["full_config"] = "@src/inputs/execution_records/full_config.json"
ev["full_config_sha256"] = fc_sha
# (2) clean alias + separate note
al = rj["artifact_links"]
al["excluded_lane"] = "@src/outputs/local_run1"
al["excluded_lane_note"] = "first local execution preserved as wrong-mask deviation (imgt frame binding); not active results"
(RES/"run.json").write_text(json.dumps(rj, indent=1) + "\n")

# re-pin yaml scientific hash after run.json edit
run_sha = sha(RES/"run.json")
yml = (SRC/"run.yaml").read_text()
yml = re.sub(r"sha256: [0-9a-f]{64}(?=\n  agent_settings)", "sha256: " + run_sha, yml, count=1)
(SRC/"run.yaml").write_text(yml)

# (3) inventory: @results aliases are per-run-root relative
inv = list(csv.DictReader(open(ER/"run_files.csv")))
prefix = f"@results/{T}/{RUN}/"
for row in inv:
    if row["path"].startswith(prefix):
        row["path"] = "@results/" + row["path"][len(prefix):]
    # refresh hashes for files we just changed
    if row["path"] == "run.yaml":
        row["sha256"] = sha(SRC/"run.yaml"); row["bytes"] = str((SRC/"run.yaml").stat().st_size)
    if row["path"] == "@results/run.json":
        row["sha256"] = run_sha; row["bytes"] = str((RES/"run.json").stat().st_size)
with open(ER/"run_files.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["path","role","bytes","sha256","mutable"])
    w.writeheader(); w.writerows(inv)
print("fixed: evidence keys ->", list(ev.keys())[:4], "| yaml repinned", run_sha[:12])
# sample of fixed inventory paths
print([r["path"] for r in inv if r["path"].startswith("@results/")][:6])
