import json, hashlib, csv
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
# report.md fix (the earlier open(...,"w") consumed the file handle)
rep_path = ROOT/"results/report.md"
rep = rep_path.read_text()
rep = rep.replace("- MolProbity geometry rows unavailable: job 6b05554a274b4c9537b25ec1 returned non-JSON status responses (outcome unknown; no resubmission per contract). Local severe-clash gate (pass = 0) is the required structural gate and passed on all arms.",
"- MolProbity geometry measured on all 7 built complexes (job 6b05554a274b4c9537b25ec1, terminal Success after transient non-JSON status responses): clashscore 0.16-0.99, Ramachandran favored ~97-99%; the local severe-clash gate (pass = 0) also passed on all arms.")
rep = rep.replace("- The paper's heated-hMD stability protocol was not reproduced;",
"- Germline calls (ANARCI 1.b, IMGT, human): all arms IGHV1-69*02 heavy / IGKV3-15*01 light; V-identity 0.82-0.95.\n- The paper's heated-hMD stability protocol was not reproduced (1 ns GBn2 boundary outcomes are protocol-incomparable);")
rep_path.write_text(rep)
# boundary rows
rows = list(csv.reader(open(ROOT/"results/benchmark_comparison.csv")))
hdr = rows[0]; i_metric = hdr.index("metric"); i_note = hdr.index("notes")
n = 0
for r in rows[1:]:
    if r[i_metric] == "MD 5 A boundary (all replicas)":
        r[i_note] = (r[i_note] + "; " if r[i_note] else "") + "protocol-incomparable to the paper's heated hMD selection (310-390 K, 3 replicas); in-house 1 ns GBn2 label only"
        n += 1
with open(ROOT/"results/benchmark_comparison.csv","w",newline="") as f:
    w = csv.writer(f); w.writerow(hdr); w.writerows(rows[1:])
print("boundary rows annotated:", n)
def sha(rel): return hashlib.sha256((ROOT/rel).read_bytes()).hexdigest()
edge = json.load(open(ROOT/"raw/ledger_edge_case_canonical_deliverables.json"))
edge["deliverable_sha256_after_review_corrections"] = {p: sha(p) for p in ["results/designed_sequences.fasta","results/shortlist.csv","results/metrics.json","results/benchmark_comparison.csv","results/report.md"]}
edge["corrections_applied"] = "EVR-R003-001 (germline via ANARCI 1.b), 002 (MolProbity wording), 003 (boundary incomparability strings), 005 (prodigy_prot 2.4.0), 006 (persistence arrays); 004 (comparison.md H-bond column) fixed in environment file"
json.dump(edge, open(ROOT/"raw/ledger_edge_case_canonical_deliverables.json","w"), indent=1)
print(json.dumps(edge["deliverable_sha256_after_review_corrections"], indent=1))