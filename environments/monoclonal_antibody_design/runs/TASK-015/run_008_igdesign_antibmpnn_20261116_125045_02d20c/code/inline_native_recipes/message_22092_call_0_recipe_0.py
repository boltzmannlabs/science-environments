import json, hashlib
def sha(p):  # correct: one open handle, chunked reads
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(65536), b""):
            h.update(c)
    return h.hexdigest()
ENV="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
T="task_015_il36r_igdesign_cdr_redesign"
RUNS=["run_001_igdesign_hcdr3_native_reconstruction","run_002_igdesign_hcdr123_native_reconstruction","run_003_antibmpnn_hcdr3_redesign","run_004_antibmpnn_hcdr123_redesign","run_005_boltz2_fv_structural_consistency"]
allok=True
for rid in RUNS:
    ry=json.load(open(f"{ENV}/src/{T}/{rid}/run.yaml"))
    ok1=ry["config"]["sha256"]==sha(f"{ENV}/results/{T}/{rid}/run.json")
    ok2=ry["agent_config"]["sha256"]==sha(f"{ENV}/configs/{T}/{rid}.json")
    rj=json.load(open(f"{ENV}/results/{T}/{rid}/run.json"))
    ok3=rj["evidence"]["full_config_sha256"]==sha(f"{ENV}/src/{T}/{rid}/inputs/execution_records/full_config.json")
    ok4="0.7115" in open(f"{ENV}/results/{T}/run_004_antibmpnn_hcdr123_redesign/report.md").read() if rid.startswith("run_004") else True
    ok4=("0.8013" not in open(f"{ENV}/results/{T}/run_004_antibmpnn_hcdr123_redesign/report.md").read()) if rid.startswith("run_004") else True
    allok &= ok1 and ok2 and ok3 and ok4
    print(f"{rid}: run.yaml/run.json={ok1} run.yaml/config={ok2} full_config={ok3} report-fix={ok4}")
print("ALL HASHES CURRENT" if allok else "MISMATCH FOUND")
