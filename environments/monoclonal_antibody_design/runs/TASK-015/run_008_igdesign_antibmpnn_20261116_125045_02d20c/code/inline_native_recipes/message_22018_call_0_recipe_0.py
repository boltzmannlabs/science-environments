import csv, json
ENV="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
T="task_015_il36r_igdesign_cdr_redesign"
for run in ["run_003_antibmpnn_hcdr3_redesign","run_004_antibmpnn_hcdr123_redesign"]:
    m=list(csv.DictReader(open(f"{ENV}/results/{T}/{run}/raw/antibmpnn_generation_metrics.csv")))
    b=max(m,key=lambda r:float(r["score"]))
    print(run, "best sample", b["sample"], "score", b["score"], "seq_recovery", b["seq_recovery"])
    rj=json.load(open(f"{ENV}/results/{T}/{run}/run.json"))
    print("  run.json summary:", rj["outcome"]["summary"])
