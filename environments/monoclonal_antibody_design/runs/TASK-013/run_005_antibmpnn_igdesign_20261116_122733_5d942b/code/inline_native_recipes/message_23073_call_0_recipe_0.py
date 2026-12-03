import json, hashlib, os, csv
ok = []
def sha(p): return hashlib.sha256(open(p,"rb").read()).hexdigest()
# 1. run.json validity + hash chains
for run, cfg in [("run_001_antibmpnn_matched","run_001_antibmpnn_matched"),("run_002_igdesign_reconstruction","run_002_igdesign_reconstruction")]:
    rj = json.load(open(f"results/$T/{run}/run.json"))
    assert rj["status"] == "completed"
    cfg_sha = sha(f"configs/$T/{cfg}.json")
    assert rj["evidence"]["original_config_sha256"] == cfg_sha, run
    yml = open(f"src/$T/{run}/run.yaml").read()
    assert cfg_sha in yml, f"run.yaml config hash missing {run}"
    assert sha(f"results/$T/{run}/run.json") in yml, f"run.yaml run.json hash missing {run}"
    ok.append(f"{run}: run.json valid, config+run.json hashes chain into run.yaml")
# 2. inventories match disk
for run in ["run_001_antibmpnn_matched","run_002_igdesign_reconstruction"]:
    for inv in [f"src/$T/{run}/inputs/saved_artifacts.csv", f"src/$T/{run}/inputs/execution_records/run_files.csv"]:
        rows = list(csv.DictReader(open(inv)))
        for r in rows:
            assert os.path.isfile(r["path"]), r["path"]
            assert sha(r["path"]) == r["sha256"], r["path"]
        ok.append(f"{run}: {inv.split('/')[-1]} {len(rows)} entries all hash-verified")
# 3. logs exactly two per run
for run in ["run_001_antibmpnn_matched","run_002_igdesign_reconstruction"]:
    logs = sorted(os.listdir(f"src/$T/{run}/logs"))
    assert logs == ["agent_scientist_log.md","execution_summary.md"], logs
    ok.append(f"{run}: exactly two logs")
# 4. benchmark folder contents
b = f"benchmark/monoclonal_antibody_design/$T"
files = sorted(os.listdir(b)) + sorted("figures/"+f for f in os.listdir(f"{b}/figures"))
assert files == ["comparison.md","figures","figures/results_comparison.png","figures/workflow_results.png","reference.md"] or set(files) == {"comparison.md","figures","figures/results_comparison.png","figures/workflow_results.png","reference.md"}, files
ok.append(f"benchmark folder: comparison.md + reference.md + exactly 2 PNGs")
# 5. deviation preserved separately
dev = json.load(open(f"src/$T/run_001_antibmpnn_matched/inputs/submitted_requests/boltz2/ig_hcdr3_s031_deviation/excluded_deviation_record.json"))
assert dev["vh_diffs_vs_intended"] == [{"position_0based": 98, "deviation": "Y", "intended": "W"}]
assert dev["corrected_by"].startswith("doc 6afb4636c3dde753301b1c12")
ok.append("s031 deviation preserved separately with corrected replacement recorded")
# 6. selected candidates identity vs shortlist
sel = json.load(open(f"results/$T/selected_candidates.json"))
short = list(csv.DictReader(open(f"results/$T/run_001_antibmpnn_matched/shortlist.csv")))
assert set(s["candidate_id"] for s in sel) == set(r["candidate_id"] for r in short)
ok.append(f"{len(sel)} candidates consistent between selected_candidates.json and shortlist.csv")
print("ALL PACKAGE CHECKS PASS:")
for o in ok: print(" -", o)
