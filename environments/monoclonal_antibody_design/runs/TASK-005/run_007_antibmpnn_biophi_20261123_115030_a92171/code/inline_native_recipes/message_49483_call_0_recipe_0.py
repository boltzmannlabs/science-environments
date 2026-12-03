import json, csv, hashlib, shutil
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
ENV = Path("/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design")
TID = "task_005_gal3bp_glycan_aware_interface_refinement"; RID = "run_003_antibmpnn_e1matched"
# 1) fix comparison.md H-bond column (EVR-R003-004) from canonical tc02_v2
chem = {r["arm"]: r for r in csv.DictReader(open(ROOT/"raw/tc02_v2/summary_v2.csv"))}
cmp_file = ENV/"benchmark/monoclonal_antibody_design"/TID/"comparison.md"
t = cmp_file.read_text()
old_col = "| CTRL-REF | reference | 838 | 35 | 5 | -17.2 | 0.30 | 5/5 | 5.86 A | no |"
def fixrow(arm, role):
    c = chem[arm]
    m = json.load(open(ROOT/"results/metrics.json"))["arms"][arm]
    md = m.get("md", {})
    return f"| {arm} | {role} | {c['contacts_le5A']} | {c['E1_contacts_le5A']} | {c['hbonds']} | {m['prodigy_dG_kcal_mol']} | {m['rank1_iptm']} | {sum(1 for v in m['afm_modes'].values() if v=='on-E1/template')}/5 | {md.get('max_irmsd_over_replicas_A')} A | {'yes' if md.get('all_replicas_within_5A') else 'no'} |"
new_rows = [fixrow("CTRL-REF","reference"), fixrow("CTRL-MUT1","published control")] + [fixrow(a,"candidate") for a in ["G3BP-F1-02","G3BP-F1-15","G3BP-F1-33","G3BP-F1-34","G3BP-F1-37"]]
# replace the 7 run_003 table rows
lines = t.split("\n")
out_lines = []
ri = iter(new_rows)
for l in lines:
    if l.startswith("| CTRL-REF | reference | 838 |") or l.startswith("| CTRL-MUT1 | published control |") or (l.startswith("| G3BP-F1-") and "candidate" in l):
        out_lines.append(next(ri))
    else:
        out_lines.append(l)
t2 = "\n".join(out_lines)
t2 = t2.replace("(H-bonds are disclosed stochastic across reruns", "(H-bond counts from the canonical tc02_v2 summary; H-bonds are disclosed stochastic across reruns")
cmp_file.write_text(t2)
print("comparison.md H-bond column fixed")
# 2) re-sync environment results package
res = ENV/"results"/TID/RID
for f in ["designed_sequences.fasta","shortlist.csv","metrics.json","benchmark_comparison.csv","report.md"]:
    shutil.copy(ROOT/"results"/f, res/f)
shutil.copy(ROOT/"results/designed_sequences.fasta", res/"sequences.fasta")
# regenerate metrics.csv & candidates.csv with germline
metrics = json.load(open(ROOT/"results/metrics.json"))
with open(res/"metrics.csv","w",newline="") as f:
    w = csv.writer(f); w.writerow(["arm","metric","value","units"])
    for arm, mm in metrics["arms"].items():
        for k in ["contacts_le5A","E1_contacts_le5A","hbonds","salt_bridges","severe_clashes_lt2A","rank1_iptm","sasa_E1_in_complex_A2","dsasa_E1_mean_A2","dsasa_global_sum_A2","prodigy_dG_kcal_mol"]:
            w.writerow([arm,k,mm[k],""])
        g = mm.get("germline", {})
        w.writerow([arm,"VH_v_identity",g.get("VH_v_identity"),"fraction"]); w.writerow([arm,"VL_v_identity",g.get("VL_v_identity"),"fraction"])
        if mm.get("md"):
            w.writerow([arm,"md_max_irmsd_A",mm["md"]["max_irmsd_over_replicas_A"],""]); w.writerow([arm,"md_all_replicas_le5A",mm["md"]["all_replicas_within_5A"],""])
# 3) re-hash edge-case note
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
edge = json.load(open(ROOT/"raw/ledger_edge_case_canonical_deliverables.json"))
edge["deliverable_sha256_after_review_corrections"] = {p: sha(ROOT/p) for p in ["results/designed_sequences.fasta","results/shortlist.csv","results/metrics.json","results/benchmark_comparison.csv","results/report.md"]}
json.dump(edge, open(ROOT/"raw/ledger_edge_case_canonical_deliverables.json","w"), indent=1)
shutil.copy(ROOT/"raw/ledger_edge_case_canonical_deliverables.json", res/"raw/ledger_edge_case_canonical_deliverables.json")
shutil.copy(ROOT/"raw/seqq_v4/germline_calls.json", res/"raw/seqq_v4/germline_calls.json") if (res/"raw/seqq_v3").exists() else None
(res/"raw/seqq_v4").mkdir(parents=True, exist_ok=True)
shutil.copy(ROOT/"raw/seqq_v4/germline_calls.json", res/"raw/seqq_v4/germline_calls.json")
(res/"raw/tc04/persistence_arrays.json").parent.mkdir(parents=True, exist_ok=True)
shutil.copy(ROOT/"raw/tc04/persistence_arrays.json", res/"raw/tc04/persistence_arrays.json")
print(json.dumps(edge["deliverable_sha256_after_review_corrections"], indent=1))