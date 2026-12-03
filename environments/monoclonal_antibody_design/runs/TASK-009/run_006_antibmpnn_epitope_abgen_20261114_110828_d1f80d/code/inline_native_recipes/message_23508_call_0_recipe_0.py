# final re-audit: the 6 previously failing/uncertain checks, correct parsers
import csv, hashlib, json, re, subprocess
from pathlib import Path
B = Path("."); T = "task_009_trem2_scfv_design"
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
RUNS = ["run_001_antibmpnn_matched", "run_002_igdesign_local", "run_002_epitope_abgen", "run_003_agcdr_backbone"]
ok = []
for r in RUNS:
    y = (B / f"src/{T}/{r}/run.yaml").read_text()
    hs = re.findall(r"([0-9a-f]{64})", y)
    ok.append((f"{r} yaml dual-hash", sha(B / f"results/{T}/{r}/run.json") in hs and sha(B / f"configs/{T}/{r}.json") in hs))
    s = B / f"src/{T}/{r}"; bad = []
    for row in csv.DictReader(open(s / "inputs/execution_records/run_files.csv")):
        p = s / row["path"]
        if not p.exists() or p.stat().st_size != int(row["bytes"]): bad.append(row["path"])
        elif not row["mutable"] and row["sha256"] and sha(p) != row["sha256"]: bad.append(row["path"])
    ok.append((f"{r} inventory current", not bad, bad[:2]))
csv_e = (B / f"src/{T}/run_002_epitope_abgen/inputs/execution_records/run_files.csv").read_text()
ok.append(("mutable poller row labeled+unpinned", "poller_v2.log" in csv_e and "append-only live poller log" in csv_e, ""))
ps = subprocess.run(["ps", "aux"], capture_output=True, text=True).stdout
ok.append(("poller 2248314 live", "poll_epitope_abgen_v2" in ps, ""))
# epi run.json mutable metadata still true
ej = json.load(open(B / f"results/{T}/run_002_epitope_abgen/run.json"))
ok.append(("epi mutable_files recorded", "poller_v2.log" in json.dumps(ej["evidence"].get("mutable_files", {})), ""))
fails = [o for o in ok if not o[1]]
for n, p_, *d in ok: print(("PASS" if p_ else "FAIL"), n, d[0] if d and not p_ else "")
print(f"{len(ok)-len(fails)}/{len(ok)}")
