import json, subprocess
# final sanity: bundle deliverables vs spec requirements
REQ = ["designed_sequences.fasta", "shortlist.csv", "metrics.json", "benchmark_comparison.csv",
       "report.md", "reference_comparison.csv"]
B = "/home/boltzmann10/science-environments/environments/antibody_design/results/task_009_trem2_scfv_design/run_001_antibmpnn_matched/trem2_results"
missing = [f for f in REQ if not __import__("os").path.exists(f"{B}/{f}")]
print("spec-required files missing:", missing or "none — all present")

# shortlist sanity
import csv
rows = list(csv.DictReader(open(f"{B}/shortlist.csv")))
print("shortlist rows:", len(rows))
for r in rows:
    print(f"  rank {r['rank']}: {r['candidate_id']} iptm {r['iptm']} status {r['status']} {r['exclusion_reason']}")

# fasta sanity
n = 0
for ln in open(f"{B}/designed_sequences.fasta"):
    if ln.startswith(">"):
        n += 1
print("fasta records:", n, "(1 reference + 4 candidates)")
