import json, csv
aar = json.load(open("results/$T/aar_evaluation.json"))
rows = []
for key, label in [("run_002_hcdr3_1shot","hcdr3 1-shot"),("run_002_hcdr3_100","hcdr3 best-of-100"),
                   ("run_002_hcdr123_1shot","hcdr123 1-shot"),("run_002_hcdr123_100","hcdr123 best-of-100")]:
    v = aar[key]
    for cdr in ["HCDR1","HCDR2","HCDR3"]:
        if v.get(cdr):
            rows.append({"scope_budget": label, "cdr": cdr, "n": v["n"],
                         "mean_aar": v[cdr]["mean_aar"], "max_aar": v[cdr]["max_aar"],
                         "n_full_recovery": v[cdr]["n_full_recovery"]})
# benchmark comparator rows
for key, label in [("benchmark_hcdr3","released HCDR3-only IF row"),("benchmark_hcdr123","released HCDR123 IF row")]:
    v = aar[key]
    for cdr in ["HCDR1","HCDR2","HCDR3"]:
        if v.get(cdr):
            rows.append({"scope_budget": label, "cdr": cdr, "n": v["n"],
                         "mean_aar": v[cdr]["mean_aar"], "max_aar": v[cdr]["max_aar"], "n_full_recovery": ""})
with open("$R2/aar_table.csv","w",newline="") as f:
    w = csv.DictWriter(f, fieldnames=["scope_budget","cdr","n","mean_aar","max_aar","n_full_recovery"])
    w.writeheader(); w.writerows(rows)
print("aar_table.csv:", len(rows), "rows")
