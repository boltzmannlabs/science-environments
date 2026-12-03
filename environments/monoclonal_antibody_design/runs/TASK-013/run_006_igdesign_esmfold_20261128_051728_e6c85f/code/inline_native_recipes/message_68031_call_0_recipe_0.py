import csv, json, hashlib
from pathlib import Path
RUN=Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z")
OUT=RUN/"results/c5_results"
# report.md read-back
rep=(OUT/"report.md").read_text()
print("report mentions AAR 0.4667:", "0.4667" in rep, "| pool max 0.6667:", "0.6667" in rep, "| scRMSD 0.263:", "0.263" in rep)
print("report states no experimental claim:", "no experimental affinity" in rep.lower() or "do not establish" in rep.lower())
# metrics.json provenance
m=json.load(open(OUT/"metrics.json"))
print("metrics tasks/run:",m["task_id"],m["run_id"])
print("metrics input hashes present:",all("sha256" in v for v in m["inputs"].values()))
print("metrics generation receipts:",len(m["generation"]["receipts"]),"total samples:",m["generation"]["total_samples"])
print("release-scoped note present:",any("source-reported" in x.lower() for x in m["limitations"]))
# benchmark comparison rows and scopes
bc=list(csv.DictReader(open(OUT/"benchmark_comparison.csv")))
print("benchmark row types/counts:",{t:sum(1 for r in bc if r["row_type"]==t) for t in {r["row_type"] for r in bc}})
print("released predictors:",[r["predictor"] for r in bc if r["row_type"]=="published_reference_positive_control"])
# shortlist read back
sl=list(csv.DictReader(open(OUT/"shortlist.csv")))
print("shortlist:",[(r["rank"],r["candidate_id"],r["native_hcdr3_aar"],r["esmf_fv_scrmsd_A"]) for r in sl])
print("all exclusion reasons blank (all included):",all(not r["exclusion_reason"] for r in sl))
# protected region recheck from FASTA
fa={}
for rec in open(OUT/"designed_sequences.fasta").read().split(">")[1:]:
    h,s=rec.splitlines()[0],"".join(rec.splitlines()[1:]); fa[h]=s
refvh=fa["native_reference|Eculizumab|VH|mask=none"]; refvl=fa["native_reference|Eculizumab|VL|protected"]
allowed=set(range(25,33))|set(range(50,58))|set(range(96,111))
ok=True
for h,s in fa.items():
    if "|VH|" in h and "native_reference" not in h:
        if any(i not in allowed and s[i]!=refvh[i] for i in range(122)): ok=False
    if "|VL|" in h and s!=refvl: ok=False
print("FASTA protected-region recheck:",ok)
