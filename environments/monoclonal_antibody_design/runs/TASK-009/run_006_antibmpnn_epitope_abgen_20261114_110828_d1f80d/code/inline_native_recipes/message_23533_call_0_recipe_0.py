import hashlib, json
from pathlib import Path
B = Path("."); T = "task_009_trem2_scfv_design"
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
MUT = {
    "inputs/execution_records/polling_logs/poller_v2.log": "append-only live poller log (v2 poller active); size/hash not fixed until poller exits",
    "inputs/execution_records/observable_events.jsonl": "append-only monitoring/audit evidence while run is waiting_remote or under audit",
}
for run_id in ("run_002_igdesign_local", "run_003_agcdr_backbone", "run_002_epitope_abgen"):
    src = B / f"src/{T}/{run_id}"
    csvp = src / "inputs/execution_records/run_files.csv"
    rows = ["path,role,bytes,sha256,mutable"]
    for p in sorted(src.rglob("*")):
        if not p.is_file() or p == csvp: continue
        rel = p.relative_to(src).as_posix()
        role = ("code" if rel.startswith("code/") else "history" if "history/" in rel else
                "polling_evidence" if "polling_logs/" in rel else "input" if rel.startswith("inputs/") else
                "log" if rel.startswith("logs/") else "output" if rel.startswith("outputs") else "meta")
        mut = MUT.get(rel, "")
        rows.append(f"{rel},{role},{p.stat().st_size},{'' if mut else sha(p)},{mut}")
    csvp.write_text("\n".join(rows) + "\n")
    print(run_id, "inventory refreshed AFTER yaml re-pin")
