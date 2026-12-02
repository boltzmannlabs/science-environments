import csv
R1="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/results/task_014_fxi_igdesign_cdr_redesign/run_001_antibmpnn_fixed_backbone"
rows=list(csv.DictReader(open(f"{R1}/candidates.csv")))
for scope,pfx in (("hcdr3","t014r001_hcdr3"),("hcdr123","t014r001_hcdr123")):
    sub=[r for r in rows if r["candidate_id"].startswith(pfx)]
    n=len(sub); tot=sum(int(r["n_occurrences"]) for r in sub)
    unweighted=sum(float(r["designed_scope_aar"]) for r in sub)/n
    weighted=sum(float(r["designed_scope_aar"])*int(r["n_occurrences"]) for r in sub)/tot
    print(f"{scope}: unique={n} occurrences_total={tot} unweighted_mean={unweighted:.4f} weighted_mean={weighted:.4f}")
