import csv, hashlib, json
from pathlib import Path
B = Path("."); T = "task_009_trem2_scfv_design"
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
r = "run_002_epitope_abgen"
src = B / f"src/{T}/{r}"
# 1) re-pin scientific hash in yaml
y = (src / "run.yaml").read_text()
import re
new = sha(B / f"results/{T}/{r}/run.json")
y = re.sub(r"(scientific:\n    path: [^\n]+\n    sha256: )[0-9a-f]{64}", r"\g<1>" + new, y)
(src / "run.yaml").write_text(y)
# 2) refresh epi inventory (run.yaml changed; skip run_files.csv itself; mutable rows unpinned)
csvp = src / "inputs/execution_records/run_files.csv"
MUT = {"inputs/execution_records/polling_logs/poller_v2.log": "append-only live poller log (v2 poller active); size/hash not fixed until poller exits"}
rows = ["path,role,bytes,sha256,mutable"]
for p in sorted(src.rglob("*")):
    if not p.is_file() or p == csvp: continue
    rel = p.relative_to(src).as_posix()
    role = ("code" if rel.startswith("code/") else "history" if "history/" in rel else
            "polling_evidence" if "polling_logs/" in rel else "input" if rel.startswith("inputs/") else
            "log" if rel.startswith("logs/") else "output" if rel.startswith("outputs") else "meta")
    mut = MUT.get(rel, "append-only monitoring evidence while run is waiting_remote" if rel == "inputs/execution_records/observable_events.jsonl" else "")
    rows.append(f"{rel},{role},{p.stat().st_size},{'' if mut else sha(p)},{mut}")
csvp.write_text("\n".join(rows) + "\n")
# 3) verify with CORRECT csv parsing
ok = True
for row in csv.DictReader(open(csvp)):
    p = src / row["path"]
    if not p.exists(): ok = False; print("missing", row["path"]); continue
    if p.stat().st_size != int(row["bytes"]): ok = False; print("size", row["path"])
    if not row["mutable"] and row["sha256"] and sha(p) != row["sha256"]: ok = False; print("hash", row["path"])
print("epi inventory current:", ok)
print("epi yaml sci-hash repinned:", new[:16], "| dual:", sha(B / f"results/{T}/{r}/run.json") in y and sha(B / f"configs/{T}/{r}.json") in y)
# mutable labeling check with actual strings
txt = csvp.read_text()
print("mutable labeled:", "append-only live poller log" in txt and "polling_evidence" in txt)
# also re-verify other 3 inventories with correct parser
for r2 in ("run_001_antibmpnn_matched", "run_002_igdesign_local", "run_003_agcdr_backbone"):
    s2 = B / f"src/{T}/{r2}"; bad = []
    for row in csv.DictReader(open(s2 / "inputs/execution_records/run_files.csv")):
        p = s2 / row["path"]
        if not p.exists(): bad.append((row["path"], "missing")); continue
        if p.stat().st_size != int(row["bytes"]): bad.append((row["path"], "size")); continue
        if not row["mutable"] and row["sha256"] and sha(p) != row["sha256"]: bad.append((row["path"], "hash"))
    print(r2, "inventory current:", not bad, bad[:2])
