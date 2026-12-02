import json, os, hashlib, csv
ENV="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
T="task_015_il36r_igdesign_cdr_redesign"
def sha(p):
    h=hashlib.sha256()
    with open(p,"rb") as f:
        for c in iter(lambda: f.read(65536), b""): h.update(c)
    return h.hexdigest()
RUNS=["run_001_igdesign_hcdr3_native_reconstruction","run_002_igdesign_hcdr123_native_reconstruction","run_003_antibmpnn_hcdr3_redesign","run_004_antibmpnn_hcdr123_redesign","run_005_boltz2_fv_structural_consistency"]
fails=[]
def chk(cond,msg):
    print(("PASS " if cond else "FAIL ")+msg)
    if not cond: fails.append(msg)

for rid in RUNS:
    src=f"{ENV}/src/{T}/{rid}"; res=f"{ENV}/results/{T}/{rid}"
    # results
    chk(os.path.isfile(f"{res}/run.json"), f"{rid}: results/run.json")
    chk(os.path.isfile(f"{res}/report.md"), f"{rid}: results/report.md")
    rj=json.load(open(f"{res}/run.json")); chk(rj["status"]=="completed", f"{rid}: run.json status completed")
    # logs exactly two
    logs=sorted(os.listdir(f"{src}/logs"))
    chk(logs==["agent_scientist_log.md","execution_summary.md"], f"{rid}: logs exactly 2 files ({logs})")
    # configs 5 keys
    cfg=json.load(open(f"{ENV}/configs/{T}/{rid}.json"))
    chk(sorted(cfg)==["llm_model","llm_version","time_budget","tokens_used","use_subagent"], f"{rid}: config exactly 5 keys")
    chk(cfg["llm_model"]=="glm" and cfg["llm_version"]=="5.3" and cfg["use_subagent"] is False, f"{rid}: config values")
    # run.yaml hashes
    ry=json.load(open(f"{src}/run.yaml"))
    chk(ry["config"]["sha256"]==sha(f"{res}/run.json"), f"{rid}: run.yaml run.json hash current")
    chk(ry["agent_config"]["sha256"]==sha(f"{ENV}/configs/{T}/{rid}.json"), f"{rid}: run.yaml config hash current")
    # execution_records
    er=f"{src}/inputs/execution_records"
    need=["full_config.json","tool_details.json","run_files.csv","observable_events.jsonl"]
    have=set(os.listdir(er))
    chk(all(n in have for n in need), f"{rid}: execution_records has {need}")
    chk(sha(f"{er}/full_config.json")==rj["evidence"]["full_config_sha256"], f"{rid}: full_config sha matches run.json")
    # workflow.md
    chk(os.path.isfile(f"{src}/workflow.md"), f"{rid}: src/workflow.md")
    # usage basis present
    chk("usage_basis" in rj["evidence"], f"{rid}: usage basis recorded")

# benchmark folder
bm=f"{ENV}/benchmark/monoclonal_antibody_design/{T}"
chk(sorted(os.listdir(bm))==["comparison.md","figures","reference.md"], f"benchmark dir: exactly reference.md, comparison.md, figures/ ({sorted(os.listdir(bm))})")
chk(sorted(os.listdir(f"{bm}/figures"))==["results_comparison.png","workflow_results.png"], "figures: exactly 2 PNGs")
cmp_txt=open(f"{bm}/comparison.md").read()
chk("](figures/results_comparison.png)" in cmp_txt, "comparison.md embeds results_comparison.png")
chk("](figures/workflow_results.png)" in cmp_txt, "comparison.md embeds workflow_results.png")
chk(cmp_txt.count("results_comparison.png")==1 and cmp_txt.count("workflow_results.png")==1, "each figure embedded exactly once")

# bundle files
B=f"{ENV}/results/{T}/il36r_results"
need=["designed_sequences.fasta","shortlist.csv","metrics.json","benchmark_comparison.csv","report.md","CHECKSUMS"]
have=set(os.listdir(B))
chk(all(n in have for n in need), f"bundle complete ({sorted(have)})")
# CHECKSUMS verify
ok=True
for line in open(f"{B}/CHECKSUMS"):
    h,n=line.split()
    if sha(f"{B}/{n}")!=h: ok=False; print("  checksum mismatch:",n)
chk(ok,"bundle CHECKSUMS all match")
# fasta sanity
fasta=open(f"{B}/designed_sequences.fasta").read()
chk(fasta.count(">")==26, f"fasta has 26 records (2 ref + 24 cand) ({fasta.count('>')})")
# shortlist
sl=list(csv.DictReader(open(f"{B}/shortlist.csv")))
chk(len(sl)==12 and [int(r["rank"]) for r in sl]==list(range(1,13)), "shortlist 12 ranked rows")
# numbers cross-check vs metrics.json
mj=json.load(open(f"{B}/metrics.json"))
r1=json.load(open(f"{ENV}/results/{T}/run_001_igdesign_hcdr3_native_reconstruction/raw/hcdr3_100_aar.json"))
chk(mj["native_recovery"]["run_001_igdesign_hcdr3_best100_aar"]==r1["per_cdr_aar"]["hcdr3"], "metrics.json AAR matches raw")
b2=json.load(open(f"{ENV}/results/{T}/run_005_boltz2_fv_structural_consistency/boltz2_metrics.json"))["members"]
best=[c for c in mj["structural_consistency_boltz2"].items() if c[1]["rank"]==1][0]
chk(abs(best[1]["scrmsd_A_vs_6u6u"]["fv_all"]-b2[best[0]]["scrmsd_A_frame_aligned_vs_6u6u"]["fv_all"])<1e-9, "metrics.json best Fv matches raw analysis")

print("\n=== "+("ALL CHECKS PASSED" if not fails else f"{len(fails)} FAILURES: "+str(fails))+" ===")
