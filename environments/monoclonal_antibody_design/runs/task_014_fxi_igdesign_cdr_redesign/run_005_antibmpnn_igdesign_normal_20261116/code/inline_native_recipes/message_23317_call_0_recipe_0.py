import csv, json
R1="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/results/task_014_fxi_igdesign_cdr_redesign/run_001_antibmpnn_fixed_backbone"
rows=list(csv.DictReader(open(f"{R1}/metrics.csv")))
ev=[r for r in rows if r.get("status")=="evaluated"]
print("metrics.csv rows:", len(rows), "evaluated:", len(ev))
cols=[c for c in rows[0] if "aar" in c.lower()]
print("aar-ish cols:", cols)
for c in cols:
    h3=[float(r[c]) for r in ev if r["candidate_id"].startswith("t014r001_hcdr3")]
    h123=[float(r[c]) for r in ev if r["candidate_id"].startswith("t014r001_hcdr123")]
    if h3 and h123:
        print(f"evaluated-only mean ({c}): {sum(h3)/len(h3):.4f} / {sum(h123)/len(h123):.4f}")
