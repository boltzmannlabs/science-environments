import json, hashlib
from pathlib import Path
B = Path("."); T = "task_009_trem2_scfv_design"
ok = []
# configs: exactly five keys
for r in ("run_001_antibmpnn_matched","run_002_igdesign_local","run_002_epitope_abgen","run_003_agcdr_backbone"):
    p = B / f"configs/{T}/{r}.json"
    if p.exists():
        d = json.load(open(p)); ok.append((f"cfg {r}", sorted(d.keys()) == ["llm_model","llm_version","time_budget","tokens_used","use_subagent"], sorted(d.keys())))
    else: ok.append((f"cfg {r}", False, "MISSING"))
# run_003 metrics fixed?
m = json.load(open(B / f"results/{T}/run_003_agcdr_backbone/metrics.json"))
ok.append(("r3 mutations_L fixed", all(len(s["mutations_L"]) in (10,11,12) for s in m["samples"].values()), [len(s["mutations_L"]) for s in m["samples"].values()]))
ok.append(("r3 erratum recorded", "erratum" in m, ""))
# standard results files r3
for f in ("run.json","report.md","candidates.csv","shortlist.csv","sequences.fasta","metrics.csv","benchmark_comparison.csv"):
    ok.append((f"r3 {f}", (B / f"results/{T}/run_003_agcdr_backbone/{f}").exists(), ""))
# epitope waiting package
for f in (f"results/{T}/run_002_epitope_abgen/run.json", f"results/{T}/run_002_epitope_abgen/report.md"):
    ok.append((f"epi {f.split('/')[-1]}", (B / f).exists(), ""))
ej = json.load(open(B / f"results/{T}/run_002_epitope_abgen/run.json"))
ok.append(("epi status", ej["status"] == "waiting_remote", ej["status"]))
ok.append(("epi docs tracked", "6afadc889de6b44b075def97" in json.dumps(ej) and "6afadb84239a6b9f38bf2fa9" in json.dumps(ej), ""))
# benchmark pkg
for f in ("comparison.md","figures/results_comparison.png","figures/workflow_results.png"):
    ok.append((f"bm {f}", (B / f"benchmark/monoclonal_antibody_design/{T}/{f}").exists(), ""))
# run.yaml hash links
for r in ("run_002_igdesign_local","run_002_epitope_abgen","run_003_agcdr_backbone"):
    y = (B / f"src/{T}/{r}/run.yaml").read_text()
    cfg = B / f"configs/{T}/{r}.json"
    h = hashlib.sha256(cfg.read_bytes()).hexdigest()
    ok.append((f"yaml {r} hash-link", h in y, ""))
# exactly two .md logs
for r in ("run_002_igdesign_local","run_002_epitope_abgen","run_003_agcdr_backbone"):
    files = sorted(p.name for p in (B / f"src/{T}/{r}/logs").iterdir() if p.suffix == ".md")
    ok.append((f"logs {r}", files == ["agent_scientist_log.md","execution_summary.md"], files))
# execution_records 4 files
for r in ("run_002_igdesign_local","run_002_epitope_abgen","run_003_agcdr_backbone"):
    files = sorted(p.name for p in (B / f"src/{T}/{r}/inputs/execution_records").iterdir())
    ok.append((f"execrec {r}", files == ["full_config.json","observable_events.jsonl","run_files.csv","tool_details.json"], files))
# history preserved
ok.append(("r3 history", (B / f"src/{T}/run_003_agcdr_backbone/inputs/history/antibmpnn_local_run4.log").exists(), ""))
ok.append(("r2 history", (B / f"src/{T}/run_002_igdesign_local/inputs/history/igdesign_run.log").exists(), ""))
# poller untouched
import subprocess
ps = subprocess.run(["ps","-p","1063972"], capture_output=True, text=True)
ok.append(("poller alive", "poll_epitope_abgen" in ps.stdout, ""))
fails = [o for o in ok if not o[1]]
for name, passed, detail in ok:
    print(("PASS" if passed else "FAIL"), name, detail if not passed else "")
print(f"\n{len(ok)-len(fails)}/{len(ok)} checks pass")
