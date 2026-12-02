import hashlib, json, re, subprocess
from pathlib import Path
B = Path("."); T = "task_009_trem2_scfv_design"
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
ok = []
RUNS = ["run_001_antibmpnn_matched", "run_002_igdesign_local", "run_002_epitope_abgen", "run_003_agcdr_backbone"]
# 1. run.yaml dual hash + non-self-referencing scientific path
for r in RUNS:
    y = (B / f"src/{T}/{r}/run.yaml").read_text()
    hs = re.findall(r"([0-9a-f]{64})", y)
    ok.append((f"{r} yaml dual-hash", sha(B / f"results/{T}/{r}/run.json") in hs and sha(B / f"configs/{T}/{r}.json") in hs, ""))
    ok.append((f"{r} yaml sci-path not @results/self", "path: ../../../results/" in y and '"@results/' not in y, ""))
# 2. scientific contract fields
NEED = ["identity", "status", "lineage", "paths", "preparation", "stages", "tools", "outcome", "artifact_links", "evidence"]
for r in RUNS:
    j = json.load(open(B / f"results/{T}/{r}/run.json"))
    keys = list(j.keys())
    has = all(any(k in keys for k in (f,)) or f in json.dumps(j)[:200000] for f in ["task_id", "run_id", "status", "lineage", "paths", "preparation"])
    struct = all(k in j for k in ("task_id", "run_id", "workflow_id", "status", "lineage", "paths", "preparation", "stages", "outcome", "artifact_links", "evidence"))
    ok.append((f"{r} run.json contract", struct, keys if not struct else ""))
    # evidence full_config + sha
    ev = j["evidence"]
    fcp = "src" if "full_config" not in ev else None
    hasfc = any("full_config" in str(v) for v in ev.values()) or "original_config" in ev
    shas = re.findall(r"([0-9a-f]{64})", json.dumps(ev))
    realfc = sha(B / f"src/{T}/{r}/inputs/execution_records/full_config.json")
    ok.append((f"{r} evidence full_config+sha", hasfc and realfc in shas, (list(ev.keys()), shas[:2]) if not (hasfc and realfc in shas) else ""))
    # stages have tools with records
    st_ok = all("tools" in s for s in j["stages"]) and all("tool" in t for s in j["stages"] for t in s.get("tools", []))
    ok.append((f"{r} stages->tools shape", st_ok, ""))
# 3. epi paths env-root-relative
ej = json.load(open(B / f"results/{T}/run_002_epitope_abgen/run.json"))
ok.append(("epi paths env-root-relative", ej["paths"]["src"] == f"src/{T}/run_002_epitope_abgen" and ej["paths"]["results"] == f"results/{T}/run_002_epitope_abgen", ej["paths"]))
ok.append(("epi artifact_links", len(ej.get("artifact_links", {})) >= 4, ""))
ok.append(("epi no @src/task self-prefix", "@src/inputs" in json.dumps(ej["evidence"]), ""))
# 4. run_001 yaml truth
y1 = (B / f"src/{T}/run_001_antibmpnn_matched/run.yaml").read_text()
ok.append(("r1 yaml status completed+counts", "status: completed" in y1 and "generated: 40" in y1 and "shortlist: 3" in y1, ""))
ok.append(("r1 events populated", sum(1 for _ in open(B / f"src/{T}/run_001_antibmpnn_matched/inputs/execution_records/observable_events.jsonl")) >= 7, ""))
# 5. inventories current (re-hash non-mutable)
for r in RUNS:
    src = B / f"src/{T}/{r}"
    bad = []
    for line in (src / "inputs/execution_records/run_files.csv").read_text().splitlines()[1:]:
        parts = line.rsplit(",", 3)
        rel, size, h, mut = parts[0], int(parts[1]), parts[2], parts[3]
        p = src / rel
        if not p.exists(): bad.append((rel, "missing")); continue
        if p.stat().st_size != size: bad.append((rel, "size")); continue
        if not mut and h and sha(p) != h: bad.append((rel, "hash"))
    ok.append((f"{r} inventory current", not bad, bad[:3]))
# 6. mutable labeling
csv_e = (B / f"src/{T}/run_002_epitope_abgen/inputs/execution_records/run_files.csv").read_text()
ok.append(("poller log marked mutable w/ reason", "poller_v2.log" in csv_e and "live append-only poller log" in csv_e and "polling_evidence" in csv_e, ""))
# 7. poller still live
ps = subprocess.run(["ps", "aux"], capture_output=True, text=True).stdout
ok.append(("poller 2248314 live", "poll_epitope_abgen_v2" in ps, ""))
# 8. figure updated
im = (B / f"benchmark/monoclonal_antibody_design/{T}/figures/workflow_results.png").stat().st_size
ok.append(("workflow figure regenerated", im > 100000, im))
fails = [o for o in ok if not o[1]]
for n, p_, d in ok: print(("PASS" if p_ else "FAIL"), n, d if not p_ else "")
print(f"\n{len(ok)-len(fails)}/{len(ok)}")
