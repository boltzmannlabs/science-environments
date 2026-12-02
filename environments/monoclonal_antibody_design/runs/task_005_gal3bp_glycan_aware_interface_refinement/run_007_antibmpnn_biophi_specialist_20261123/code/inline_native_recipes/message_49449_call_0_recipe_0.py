import json, hashlib
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
json.dump({"version": "prodigy_prot 2.4.0 (dist-info; anaconda base local CLI)", "note": "reviewer finding EVR-R003-005"}, open(ROOT/"raw/tc05_v3/prodigy_version.json","w"))
# Now apply remaining corrections:
# (002) stale MolProbity wording in metrics.json + report.md
m = json.load(open(ROOT/"results/metrics.json"))
m["provenance"]["molprobity_job"] = "6b05554a274b4c9537b25ec1 (terminal Success; earlier non-JSON status responses transient): clashscore 0.16-0.99, Rama favored ~97-99% on all 7 structures (measurement_only)"
m["provenance"]["prodigy_version"] = "prodigy_prot 2.4.0"
germ = json.load(open(ROOT/"raw/seqq_v4/germline_calls.json"))
m["germline_calls"] = germ
# (001) EP-SEQ-03 in arms
for arm in m["arms"]:
    gh = germ.get(f"{arm}_VH", {}); gl = germ.get(f"{arm}_VL", {})
    m["arms"][arm]["germline"] = {"VH_v_gene": gh.get("v_gene"), "VH_v_identity": gh.get("v_identity"), "VL_v_gene": gl.get("v_gene"), "VL_v_identity": gl.get("v_identity"), "caller": "ANARCI 1.b imgt --assign_germline --use_species human"}
m["per_contact_persistence"] = {"note": "arrays in raw/tc04/persistence_arrays.json (reconstructed analysis-only from retained npz)", "file": "raw/tc04/persistence_arrays.json"}
json.dump(m, open(ROOT/"results/metrics.json","w"), indent=1)
rep = open(ROOT/"results/report.md").read()
rep = rep.replace("- MolProbity geometry rows unavailable: job 6b05554a274b4c9537b25ec1 returned non-JSON status responses (outcome unknown; no resubmission per contract). Local severe-clash gate (pass = 0) is the required structural gate and passed on all arms.",
"- MolProbity geometry measured on all 7 built complexes (job 6b05554a274b4c9537b25ec1, terminal Success after transient non-JSON status responses): clashscore 0.16-0.99, Ramachandran favored ~97-99%; the local severe-clash gate (pass = 0) also passed on all arms.")
rep = rep.replace("- The paper's heated-hMD stability protocol was not reproduced;",
"- Germline calls (ANARCI 1.b, IMGT, human): all arms IGHV1-69*02 heavy / IGKV3-15*01 light; V-identity 0.82-0.95 (candidates 0.82-0.95 vs reference 0.82/0.92).\n- The paper's heated-hMD stability protocol was not reproduced (1 ns GBn2 boundary outcomes are protocol-incomparable);")
open(ROOT/"results/report.md","w").write_text(rep)
# (003) add incomparability to the 7 MD boundary rows in benchmark CSV
import csv
rows = list(csv.reader(open(ROOT/"results/benchmark_comparison.csv")))
hdr = rows[0]; i_metric = hdr.index("metric"); i_note = hdr.index("notes")
n = 0
for r in rows[1:]:
    if r[i_metric] == "MD 5 A boundary (all replicas)":
        r[i_note] = (r[i_note] + "; " if r[i_note] else "") + "protocol-incomparable to the paper's heated hMD selection (310-390 K, 3 replicas); in-house 1 ns GBn2 label only"
        n += 1
with open(ROOT/"results/benchmark_comparison.csv","w",newline="") as f:
    w = csv.writer(f); w.writerow(hdr); w.writerows(rows[1:])
print(f"boundary rows annotated: {n}")
def sha(rel): return hashlib.sha256((ROOT/rel).read_bytes()).hexdigest()
edge = json.load(open(ROOT/"raw/ledger_edge_case_canonical_deliverables.json"))
edge["deliverable_sha256_after_review_corrections"] = {p: sha(p) for p in ["results/designed_sequences.fasta","results/shortlist.csv","results/metrics.json","results/benchmark_comparison.csv","results/report.md"]}
edge["corrections_applied"] = "EVR-R003-001 (germline via ANARCI), 002 (MolProbity wording), 003 (boundary incomparability strings), 005 (prodigy version), 006 (persistence arrays); 004 (comparison.md H-bond column) fixed in environment file"
json.dump(edge, open(ROOT/"raw/ledger_edge_case_canonical_deliverables.json","w"), indent=1)
print(json.dumps(edge["deliverable_sha256_after_review_corrections"], indent=1))