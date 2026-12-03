import csv, json, hashlib
from pathlib import Path
RUN=Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z")
OUT=RUN/"results/c5_results"
# verify FASTA records
fa=open(OUT/"designed_sequences.fasta").read().split(">")
recs=[r for r in fa if r.strip()]
print("FASTA records:",len(recs))
for r in recs:
    h=r.splitlines()[0]; s="".join(r.splitlines()[1:]); print(" ",h,"len",len(s))
# shortlist
sl=list(csv.DictReader(open(OUT/"shortlist.csv")))
print("Shortlist rows:",len(sl),"ranks",[r["rank"] for r in sl],"unique IDs",len(set(r["candidate_id"] for r in sl)))
# metrics
m=json.load(open(OUT/"metrics.json"))
print("metrics total_samples:",m["generation"]["total_samples"],"protected:",m["protected_region_verification"])
# benchmark comparison
bc=list(csv.DictReader(open(OUT/"benchmark_comparison.csv")))
print("benchmark rows:",len(bc),"types",{r["row_type"] for r in bc})
print("required deliverables present:",all((OUT/f).exists() for f in ["designed_sequences.fasta","shortlist.csv","metrics.json","benchmark_comparison.csv","report.md"]))
